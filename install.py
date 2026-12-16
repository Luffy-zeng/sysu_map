"""Set up the SYSU South Campus V44 models. Python 3.9+, standard library only."""
import argparse
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

TAG = "sysu-south-v0.44.0-preview"
SOURCE = "4403470a50df27ad307470e67ce1b628e54e858f"
RELEASE = "https://github.com/luffyzfy/sysu_map/releases/download/" + TAG + "/"
SOUTH = "SYSU_South.blend"
RELIEF = "SYSU_Relief.blend"
FILES = {
    SOUTH: (1774178538, "747a27660fd76064988f87199c7f59d37dbec3306d3334fc6013732778a7a191"),
    RELIEF: (24832454, "3b5a7e620f92c3411723405a7b0d6b578c24f068ab4d5313b14b904b4fbbd711"),
}
BLOCK = 1024 * 1024


def digest(path):
    sha = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(4 * BLOCK), b""):
            sha.update(block)
    return sha.hexdigest()


def valid(path, name):
    size, expected = FILES[name]
    return path.is_file() and path.stat().st_size == size and digest(path) == expected


def check_path(path):
    if path.is_symlink() or (hasattr(path, "is_junction") and path.is_junction()):
        raise ValueError(f"Use a regular path instead of a link: {path}")


def download(name, partial):
    size = FILES[name][0]
    for attempt in range(5):
        start = partial.stat().st_size if partial.exists() else 0
        if start == size:
            return
        if start > size:
            raise ValueError(f"Unexpected partial file, move it aside before retrying: {partial}")
        req = urllib.request.Request(RELEASE + name, headers={
            "User-Agent": "sysu-map-v44-installer/1",
            "Accept-Encoding": "identity",
        })
        if start:
            req.add_header("Range", f"bytes={start}-")
        print(f"Downloading {name} from byte {start} of {size}", flush=True)
        try:
            with urllib.request.urlopen(req, timeout=90) as response:
                if response.status == 206:
                    match = re.fullmatch(r"bytes (\d+)-(\d+)/(\d+)",
                                         response.headers.get("Content-Range", ""))
                    if not match or tuple(map(int, match.groups())) != (start, size - 1, size):
                        raise ValueError("Unexpected Content-Range")
                elif response.status == 200:
                    start = 0  # Server ignored Range. Restart only the installer-owned partial.
                else:
                    raise ValueError(f"Unexpected HTTP status {response.status}")
                length = response.headers.get("Content-Length")
                if length is not None and int(length) != size - start:
                    raise ValueError("Unexpected size from GitHub")
                done = start
                with partial.open("ab" if start else "wb") as out:
                    while True:
                        block = response.read(BLOCK)
                        if not block:
                            break
                        if done + len(block) > size:
                            raise ValueError(f"Too many bytes for {name}")
                        out.write(block)
                        done += len(block)
                        if done // (64 * BLOCK) > (done - len(block)) // (64 * BLOCK):
                            print(f"{name} {100 * done / size:.0f}%", flush=True)
                if done == size:
                    return
                raise ConnectionError(f"Short read at {done} bytes")
        except (urllib.error.URLError, http.client.HTTPException, ConnectionError, TimeoutError) as e:
            if attempt == 4:
                raise RuntimeError(f"Download interrupted for {name}. Run again to resume.") from e
            print(f"Retrying {name} ({type(e).__name__})", flush=True)
            time.sleep(2 ** attempt)


def obtain(folder, name, cache):
    target = folder / name
    partial = folder / (name + ".part")
    check_path(target)
    check_path(partial)
    if target.exists():
        if not valid(target, name):
            raise ValueError(f"Existing model differs. Preserved {target}. Use a new --dest.")
        print(f"Verified existing {name}", flush=True)
        return target
    if cache and valid(cache / name, name):
        print(f"Using verified copy of {name}", flush=True)
        shutil.copyfile(cache / name, partial)
    else:
        download(name, partial)
    if not valid(partial, name):
        raise ValueError(f"SHA-256 mismatch. Move {partial} aside and retry.")
    if target.exists():
        raise FileExistsError(target)
    partial.rename(target)
    return target


def windows_installs():
    import winreg
    uninstall = r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall"
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, uninstall) as root:
            for i in range(winreg.QueryInfoKey(root)[0]):
                try:
                    with winreg.OpenKey(root, winreg.EnumKey(root, i)) as key:
                        name = winreg.QueryValueEx(key, "DisplayName")[0]
                        if name == "Blender" or name.startswith("Blender "):
                            location = winreg.QueryValueEx(key, "InstallLocation")[0]
                            if location and Path(location).is_absolute():
                                yield Path(location) / "blender.exe"
                except OSError:
                    continue
    except OSError:
        return


def find_blender(given):
    if given:
        options = [Path(given).expanduser()]
    else:
        options = []
        if shutil.which("blender"):
            options.append(Path(shutil.which("blender")))
        if sys.platform == "win32":
            options.extend(p for p in windows_installs() if p.is_file())
            home = Path(os.environ.get("ProgramFiles", r"C:\Program Files"))
            options.extend(sorted(home.glob("Blender Foundation/Blender */blender.exe"), reverse=True))
        elif sys.platform == "darwin":
            options.append(Path("/Applications/Blender.app/Contents/MacOS/Blender"))
        # A bundled Python lives under <Blender>/<version>/python/bin.
        parents = Path(sys.executable).resolve().parents
        if len(parents) > 3 and parents[1].name == "python":
            options.append(parents[3] / ("blender.exe" if os.name == "nt" else "blender"))
    for exe in options:
        if exe.is_file() and exe.name.lower() in ("blender", "blender.exe"):
            return exe.resolve()
    return None


def inspect_in_blender(model, output):
    import bpy
    scene = bpy.context.scene
    data = bpy.data
    if Path(data.filepath).resolve() != model.resolve():
        raise ValueError("Blender did not open the requested file")
    cameras = sorted((obj for obj in scene.objects if obj.type == "CAMERA"), key=lambda obj: obj.name)
    packed = sum(bool(image.packed_file) for image in data.images)
    if data.libraries or any(bpy.utils.blend_paths(absolute=False, packed=False)):
        raise ValueError("Unexpected external dependencies")
    expected = ("I · 校训", 131, 82) if model.name == SOUTH else ("正射", 1, 0)
    if not scene.camera or (scene.camera.name, len(cameras), packed) != expected:
        raise ValueError(f"Unexpected scene contents in {model.name}")
    if model.name == SOUTH and scene.get("馆门与南门") != 44:
        raise ValueError("Missing V44 scene marker")
    settings = scene.render
    camera_info = []
    for obj in cameras:
        cam = obj.data
        camera_info.append({
            "name": obj.name, "type": cam.type, "lens_mm": cam.lens,
            "ortho_scale": cam.ortho_scale, "shift": [cam.shift_x, cam.shift_y],
            "matrix_world": [list(row) for row in obj.matrix_world],
            "properties": {key: obj[key] for key in ("输出高宽比", "图册曝光", "日光方位参数",
                           "晴空色调", "江岸晴空", "西区晴空") if key in obj},
        })
    info = {
        "blender_version": bpy.app.version_string, "scene": scene.name,
        "mesh_objects": sum(o.type == "MESH" for o in scene.objects),
        "packed_images": packed, "default_camera": scene.camera.name,
        "engine": settings.engine, "resolution": [settings.resolution_x, settings.resolution_y],
        "resolution_percentage": settings.resolution_percentage,
        "exposure": scene.view_settings.exposure, "view_transform": scene.view_settings.view_transform,
        "cameras": camera_info,
    }
    output.write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")


def install():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, default=Path.cwd() / TAG, help="Project directory")
    parser.add_argument("--cache", type=Path, help="Reuse matching .blend files from this folder")
    parser.add_argument("--blender", help="Path to the Blender executable")
    parser.add_argument("--open", action="store_true", help="Open the verified campus in Blender")
    args = parser.parse_args()
    base = args.dest.expanduser().resolve()
    project = base / "project.json"
    check_path(project)
    if project.exists():
        existing = json.loads(project.read_text(encoding="utf-8"))
        if not isinstance(existing, dict) or existing.get("sysu_map") != TAG:
            raise ValueError(f"Unrelated project.json found. Choose another --dest: {base}")
    models = base / "models"
    for path in (models, base / "work", base / "renders"):
        check_path(path)
        path.mkdir(parents=True, exist_ok=True)
    needed = 0
    for name, (size, _) in FILES.items():
        target = models / name
        partial = models / (name + ".part")
        check_path(target)
        check_path(partial)
        if not target.exists():
            needed += max(0, size - (partial.stat().st_size if partial.exists() else 0))
    if shutil.disk_usage(base).free < needed:
        raise OSError(f"Insufficient free space in {base}")
    cache = args.cache.expanduser().resolve() if args.cache else None
    blender = find_blender(args.blender)
    if args.blender and not blender:
        raise ValueError("Check the --blender executable path")
    config = {
        "sysu_map": TAG, "source_commit": SOURCE, "status": "files_verified",
        "blender": str(blender) if blender else None, "recommended_blender": "5.3.0",
        "entry": "models/" + SOUTH, "work": "work", "renders": "renders", "models": {},
    }
    for name, (size, sha) in FILES.items():
        path = obtain(models, name, cache)
        config["models"][name] = {"path": path.relative_to(base).as_posix(),
                                  "bytes": size, "sha256": sha, "url": RELEASE + name}
    # Keep the last good manifest until every requested Blender check has passed.
    with tempfile.TemporaryDirectory(prefix=".sysu-", dir=base) as scratch:
        if blender:
            for name, meta in config["models"].items():
                result = Path(scratch) / (name + ".json")
                subprocess.run([str(blender), "--background", "--factory-startup",
                                "--disable-autoexec", "--python-exit-code", "1",
                                str(models / name), "--python", str(Path(__file__).resolve()),
                                "--", "sysu-probe", str(models / name), str(result)], check=True)
                meta.update(json.loads(result.read_text(encoding="utf-8")))
            config["status"] = "ready"
        manifest = Path(scratch) / "project.json"
        manifest.write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        manifest.replace(project)
    print(f"{config['status']}: {project}", flush=True)
    if not blender:
        print("Blender not found. Re-run with --blender PATH to inspect both models.", file=sys.stderr)
        return 2
    if args.open:
        subprocess.Popen([str(blender), "--disable-autoexec", str(models / SOUTH),
                          "--render-output", str(base / "renders" / "campus_####")])
    return 0


if __name__ == "__main__":
    if sys.argv[-4:-2] == ["--", "sysu-probe"]:
        inspect_in_blender(Path(sys.argv[-2]), Path(sys.argv[-1]))
    else:
        try:
            sys.exit(install())
        except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as exc:
            sys.exit(f"Setup failed: {exc}")
