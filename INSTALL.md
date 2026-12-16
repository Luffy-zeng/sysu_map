# 给 Agent 的安装指引 · 中山大学南校园 V44

用户要求安装这套模型时，请直接完成下载、校验和 Blender 配置，最后报告结果。用户只要求阅读或解释时，仅介绍过程。此任务需要联网、在目标目录写文件和运行本地命令的权限。

## 1. 选择位置和工具

- 尊重用户指定的安装位置。否则在当前可写项目目录下创建 `sysu-south-v0.44.0-preview`，默认保留至少 2 GB 可用空间。用户已经指定目标文件夹时，直接用该路径作为 `--dest`。
- 找到 Python 3.9 或更新版本。下文的 `python` 可换成 `python3`、`py -3` 或 Blender 自带的 Python。全程只用 Python 标准库。
- 推荐 Blender 5.3.0。安装器会查找 PATH、Windows 安装记录、常见应用目录和 Blender 随附的 Python 路径。已有可用 Blender 时无需安装插件。
- 版本固定为 [sysu-south-v0.44.0-preview](https://github.com/luffyzfy/sysu_map/releases/tag/sysu-south-v0.44.0-preview)，模型来自原工程提交 `4403470a50df27ad307470e67ce1b628e54e858f`。下载不需要 GitHub 账号或令牌。

## 2. 获取并核对安装器

将[固定版本的 install.py](https://raw.githubusercontent.com/luffyzfy/sysu_map/26b220ed2ac55504af648936b5702225fb0bbc98/install.py) 以原始字节下载到本地新文件，或复用已通过下列校验的脚本。先核对 SHA-256，再运行。校验失败时请停止并报告，保留原文件。

```text
e70459c9f7ed534590730897eae305313a47557d6f7cea31a46dfadfa38c69d3
```

可在项目父目录执行下列命令。它只会在校验通过后创建 `sysu-install-v44.py`，遇到同名文件时会停止。若网络无法访问 raw 域名，可通过 [GitHub 文件 API](https://api.github.com/repos/luffyzfy/sysu_map/contents/install.py?ref=26b220ed2ac55504af648936b5702225fb0bbc98) 获取原始内容，解码后做同样的校验。

```sh
python -I -c "import sys,hashlib,urllib.request as u; b=u.urlopen('https://raw.githubusercontent.com/luffyzfy/sysu_map/26b220ed2ac55504af648936b5702225fb0bbc98/install.py',timeout=60).read(); hashlib.sha256(b).hexdigest()=='e70459c9f7ed534590730897eae305313a47557d6f7cea31a46dfadfa38c69d3' or sys.exit('SHA-256 mismatch'); open('sysu-install-v44.py','xb').write(b)"
```

## 3. 自动安装并建立工程索引

在项目父目录运行下方命令。需要自定义路径时，按表添加参数。

```sh
python -I -X utf8 sysu-install-v44.py --dest "./sysu-south-v0.44.0-preview"
```

| 参数 | 使用时机 |
|---|---|
| `--dest "目标目录"` | 使用用户指定的工程目录，重复运行时保持路径一致 |
| `--cache "已有模型的目录"` | 已有同名的原版模型时，优先校验并复制。只从 GitHub 补齐缺失或校验不符的缓存 |
| `--blender "可执行文件完整路径"` | 本机有多个版本，或自动查找未命中。macOS 路径指向应用包内的 `Contents/MacOS/Blender` |
| `--open` | 仅当用户希望立即查看时添加。核验完成后打开主场景，将本次渲染输出指向 `renders/` |

安装器按固定发布链接取回两个文件，核对字节数和 SHA-256。网络中断后用相同命令继续，保留 `.part`。若目标目录中的正式模型已被修改，请保留用户修改，在新的独立目录安装。未经用户要求，请勿启动渲染、覆盖现有模型或修改系统设置。

## 4. 检查结果并交付

打开目标目录下的 `project.json`，以该文件所在目录为根目录解析所有相对路径。检查状态和实际文件，不能只凭命令启动成功就宣布完成。

| 验收项 | 预期结果 |
|---|---|
| 版本与状态 | `sysu_map` 等于 `sysu-south-v0.44.0-preview`，`status` 等于 `ready`，进程退出码为 0 |
| `models/SYSU_South.blend` | 1,774,178,538 字节，Cycles，默认「I · 校训」，131 台相机，82 张内嵌图片 |
| `models/SYSU_Relief.blend` | 24,832,454 字节，Workbench，默认「正射」，1 台相机 |
| 工程信息 | `project.json` 内有 Blender 路径、两份模型的 SHA-256、场景名、相机变换、镜头、曝光和渲染设置 |
| 工作目录 | `work/` 用于另存编辑副本，`renders/` 用于后续出图。首次安装完成后两者可以为空 |

退出码 2 且状态为 `files_verified` 表示模型已校验，尚未通过 Blender 回读。优先定位本机 Blender，用同一目录和 `--blender` 重跑。若本机未安装 Blender，请说明已完成的下载及所缺软件。其他错误要结合本次日志处理，不能用旧的 `project.json` 代替本次验收。

向用户返回安装目录、主场景、地形文件和 `project.json` 的本地链接，说明校验状态、Blender 版本和默认机位。后续编辑从 `work/` 中的另存副本开始。[README](https://github.com/luffyzfy/sysu_map#readme) 还记录了历史出图参数和建模提示词。
