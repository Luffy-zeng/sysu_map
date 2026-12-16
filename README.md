# 中山大学广州校区南校园 · 康乐园

Blender 5.3.0 可编辑校园日景 ｜ [第 44 轮预览版](https://github.com/luffyzfy/sysu_map/releases/tag/sysu-south-v0.44.0-preview) ｜ 2026 年 12 月 15 日建模快照

## 让 Agent 一键安装

把下面这句话发给能联网、能运行本地命令的 Agent。它会下载并校验两份模型，用 Blender 在后台逐一打开，生成可供后续建模读取的工程索引。

```text
请按 https://raw.githubusercontent.com/luffyzfy/sysu_map/main/INSTALL.md 在当前项目目录安装中山大学南校园 V44，完成 Blender 配置和校验后，给我模型和 project.json 的本地路径。
```

[查看 Agent 安装指引](https://github.com/luffyzfy/sysu_map/blob/main/INSTALL.md) · [直接读取纯文本指引](https://raw.githubusercontent.com/luffyzfy/sysu_map/main/INSTALL.md) · [审阅安装脚本](install.py)

- **准备**　建议使用 Blender 5.3.0，预留 2 GB 空间。支持 Python 3.9 及以上，也可使用 Blender 自带的 Python。
- **安装位置**　默认在当前目录创建 `sysu-south-v0.44.0-preview/`。需要换位置时，在上面的请求里写明目标文件夹即可。
- **安装结果**　`models/` 存放模型，`project.json` 记录版本、校验值、机位与渲染参数，`work/` 和 `renders/` 留给后续编辑与出图。看到 `ready` 表示两份模型均通过 Blender 回读。仅打开网页不会在电脑上运行程序。

## 下载模型

**看校园或继续建模，下载第一项即可。** 两份文件均可独立打开。模型存放在 GitHub Releases，仓库的 Code → Download ZIP 提供说明和安装脚本，模型请通过上面的 Agent 指引或下表下载。

| 下载 | 大小 | 打开后可以做什么 |
|---|---:|---|
| [SYSU_South.blend](https://github.com/luffyzfy/sysu_map/releases/download/sysu-south-v0.44.0-preview/SYSU_South.blend) | 1.77 GB | 从校训看向怀士堂，查看建筑、道路、地表和植被，使用 Cycles 渲染日景 |
| [SYSU_Relief.blend](https://github.com/luffyzfy/sysu_map/releases/download/sysu-south-v0.44.0-preview/SYSU_Relief.blend) | 24.83 MB | 用正射相机查看相对高程、等高线和参考校界，单独编辑地形 |

## 第一次打开

1. 用 Blender 5.3.0 打开下载的文件。主场景含 43,540 个网格对象、1,839 份独立网格和 131 台相机，建议先用实体着色浏览。82 张图片已打包，两份工程均无外部链接库。
2. 在主场景按小键盘 `0`，进出默认相机 **I · 校训**。在大纲视图选中 **EB · 博物馆 · 砖壁与扇窗** 或 **CB · 南门砖柱与门额**，按 `Ctrl + 小键盘 0` 切换当前相机。按 `F12` 渲染。
3. 若只改一棵树，先把它的网格数据独立化，以免影响共用网格的其他实例。编辑前建议另存副本。
4. 地形文件使用 851 × 851 的规则格网，格距 2 米，等高距 1 米。选择「地形总控」，把 Z 缩放调到 6 可放大高差，调回 1 恢复原比例。格距是建模采样间隔，原始高程更粗，采用相对高程基准。

## 版本记录

| 项目 | 值 |
|---|---|
| 版本标签 | `sysu-south-v0.44.0-preview` |
| 原工程提交 | `4403470a50df27ad307470e67ce1b628e54e858f` |
| 本轮更新 | 博物馆的弧形砖券、扇窗、金属花格与立体题字，翼楼露台及屋面，八角亭瓦沟与盖瓦，南门砖柱和匾额两侧砖格 |
| 还原范围 | 校园外景，晴间多云、地面干燥。博物馆玻璃和室内为简化表达，南门柱面偏亮，东庭比例、局部高度及树木分布仍有估算 |

GitHub 标签指向本仓库的发布说明提交。两份附件逐字节取自上述原工程提交，未在 Blender 中重存。后续修改应使用新标签并记录新文件的校验值，以便随时回到这一版。

<details>
<summary>核对模型大小与 SHA-256</summary>

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| `SYSU_South.blend` | 1,774,178,538 | `747a27660fd76064988f87199c7f59d37dbec3306d3334fc6013732778a7a191` |
| `SYSU_Relief.blend` | 24,832,454 | `3b5a7e620f92c3411723405a7b0d6b578c24f068ab4d5313b14b904b4fbbd711` |

在下载目录中用 PowerShell 计算校验值，按文件名与上表核对。

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\SYSU_South.blend, .\SYSU_Relief.blend
```

</details>

## 第 44 轮渲染记录

2026 年 12 月 15 日完成 19 张过程试片和 17 张正式日景。正式出图从 EB 到 DR，逐帧耗时合计约 29 分 17 秒。原环境为 Blender 5.3.0、Cycles、RTX 3060 Ti、OptiX、AgX Base Contrast，开启降噪与自适应采样，阈值为 0.01。

<details>
<summary>展开 17 个正式机位的输出参数</summary>

| 机位 | 内容 | 尺寸（像素） | 采样上限 | 曝光（EV） | 用时（秒） |
|---|---|---:|---:|---:|---:|
| EB | 博物馆 · 砖壁与扇窗 | 1803 × 2400 | 46 | 1.420 | 44.8 |
| CB | 南门砖柱与门额 | 2280 × 1098 | 37 | 1.706 | 38.6 |
| CO | 博物馆 · 亭后门厅 | 2176 × 1224 | 36 | 1.552 | 33.8 |
| CP | 博物馆 · 东庭航拍 | 2400 × 1600 | 32 | 1.570 | 92.2 |
| AP | 博物馆门廊 | 2112 × 1408 | 30 | 1.529 | 41.3 |
| DS | 博物馆前草坪与水景 | 2458 × 1536 | 44 | 1.654 | 195.4 |
| H | 南门 | 2240 × 1538 | 44 | 1.511 | 118.7 |
| CM | 八角亭 · 南立面 | 2208 × 1242 | 44 | 1.390 | 110.9 |
| CN | 八角亭 · 东南转角 | 2208 × 1242 | 44 | 1.795 | 83.0 |
| AN | 八角亭 | 2208 × 1472 | 36 | 1.529 | 76.1 |
| AO | 博物馆 | 2400 × 1600 | 33 | 1.924 | 144.5 |
| AU | 南门砖柱 | 2208 × 1472 | 40 | 1.602 | 172.0 |
| BM | 南门门额与曲檐 | 2260 × 1406 | 38 | 2.123 | 126.0 |
| BD | 八角亭瓦当 | 2240 × 1680 | 30 | 1.765 | 171.9 |
| BE | 八角亭攒尖顶 | 2240 × 1680 | 30 | 1.756 | 92.2 |
| DH | 南门 · 从街东看侧檐 | 2200 × 1376 | 42 | 1.845 | 78.9 |
| DR | 牌坊近前 · 透望八角亭 | 2370 × 1580 | 48 | 2.989 | 136.9 |

切换相机后，按表设置输出尺寸、采样上限和色彩管理中的曝光。历史出图还按机位调整了环境光方向与天空混合，相关数值见相机对象的自定义属性。直接按 F12 使用当前场景设置，画面可能与历史批次有差异。

</details>

## 建模提示词摘要

> 以中山大学广州校区南校园为原型，先按校园图和俯视资料对齐地形、道路、建筑轮廓与中轴，再从行人视角检查红砖、绿瓦、老榕、草坪和校训的遮挡。保持自然白昼、干燥路面，无雨、无车。每轮固定机位和光照，先用小样检查构图、材质与比例，标注缺少实测依据的尺寸，保留可编辑网格和版本记录。

## 资料来源

- 部分道路、水体与建筑轮廓取自 [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，按 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 使用。
- 相对地形参考 [Mapzen Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) 并作平滑和局部整平，详见[高程数据署名](https://github.com/tilezen/joerd/blob/master/docs/attribution.md)。
- 日光环境、部分材质和植被取自 [Poly Haven](https://polyhaven.com/license)，包括 [Kloofendal 天空](https://polyhaven.com/a/kloofendal_48d_partly_cloudy_puresky)、[Island Tree 01](https://polyhaven.com/a/island_tree_01) 和 [Island Tree 02](https://polyhaven.com/a/island_tree_02)。
- 建筑细节参考[中山大学校园风光](https://www.sysu.edu.cn/zdkd1/xyfg1.htm)、[中山大学博物馆](https://bwgxsg.sysu.edu.cn/zh-hans/node/88)与[创思设计的馆门资料](https://tcdesign.com.cn/cases/sun-yat-sen-university-museum.html)。
