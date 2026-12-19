[English](README.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português](README.pt.md) · [한국어](README.ko.md) · **简体中文** · [繁體中文](README.zh-TW.md)

<img src="docs/media/logo.png" width="96" alt="kukkiri logo">

# kukkiri

还原被打上马赛克的视频。kukkiri 会在每一帧中找到像素化区域，在整个场景中持续跟踪并重建其下的内容，然后把
结果连同声音一起写回原视频。它流式处理视频，因此两小时的电影占用的内存和两分钟的片段差不多。

它也可以反过来用：[`kukkiri add-mosaic`](#添加马赛克) 会在通常会被打码的区域加上方块马赛克。

> **社区分支——Windows x64 NVIDIA 1.3.0 版。** 本仓库基于上游
> [kukkiri](https://github.com/treehog2/kukkiri)（0.19.3），增加了应用内可恢复的处理、更多界面语言等
> 改进。所有原创成果均归上游作者所有；另见[致谢](#致谢)。

[![演示视频预览：正在被还原的像素化视频](docs/media/mosaic_restore.webp)](docs/media/mosaic_restore.mp4)

*演示视频：点击预览播放 [`mosaic_restore.mp4`](docs/media/mosaic_restore.mp4)（3 秒）。*

## 1.3.0 版新内容

**处理到一半时，你可以暂停、停止或退出，稍后再接着处理。** 还原中断后，进度不再丢失：

- **暂停**会暂时停下当前的还原；点击**继续**即可立刻接着处理。
- **停止**会结束当前运行，并保留已完成的片段。再次点击**开始**（可以马上，也可以之后），它会从最后
  完成的片段继续，而不是从头开始。
- **在还原过程中关闭应用**时，选择**保留进度并退出**。下次打开 kukkiri 时，队列中的视频仍在，被中断的
  视频会标记为 **已暂停：按“开始”继续**。
- 进度按片段边界保存在 `<output>.kukkiri-job` 中（每个片段约 3 分钟；kiyo-ltx 多轮处理时为 10 分钟），
  恢复时会从最后完成的片段继续。比一个片段还短的视频没有中途检查点，需要重新处理该片段。

本版其他改动：

- **更干净的 Windows 退出。** 停止或关闭还原时，也会结束它启动的 ffmpeg 和片段工作进程，不会再有残留
  进程继续运行或占用输出文件。
- **新增界面语言。** 在 English、한국어、简体中文、繁體中文之外，新增 日本語、Español、
  Português (Portugal)。
- **lada-ltx 检查点。** kiyo-ltx 可以加载带有 ConvRot int8 转换器权重的 `lada-ltx` 检查点。
- **不再检查在线更新或公告。** 此版本启动时不会为了更新通知而连接 GitHub 或 Hugging Face。

## 运行要求

- **Windows 版：** Windows 10 或 11（64 位），NVIDIA GeForce GTX 16 系列 / RTX 20 系列或更新的 GPU
  （计算能力 7.5 及以上），至少 6 GB 显存，NVIDIA 驱动 580 或更新版本。
- **磁盘空间：** 解压后的应用约 15 GB，另加模型（kiyo-v4 约 450 MB，kiyo-ltx 约 17 GB）、输出文件以及
  临时工作文件（输出所在磁盘上最多约为输出大小的 2 倍）。
- **从源码安装（Linux / macOS）：** Python 3.10 或更新版本，以及位于 `PATH` 中的 `ffmpeg`；kiyo-ltx
  需要上述级别的 NVIDIA GPU。在 Windows 上请使用发布的版本而不是 pip：用 pip 安装需要 NVIDIA 软件包
  索引、PyTorch 的 CUDA 13 构建、`PATH` 中的 ffmpeg，以及放在 PyNvVideoCodec 旁边的 CUDA 12 运行时，
  而发布版本已经包含所有这些。

## 安装

### Windows（64 位，NVIDIA）

发布版本是可直接运行的便携文件夹，不需要安装程序，也不需要另外安装 Python 或 ffmpeg。

1. 打开 [v1.3.0 发布页](https://github.com/weimeng1978-create/kukkiri/releases/tag/v1.3.0)，将全部九个
   文件下载到**同一个文件夹**：

   ```
   kukkiri_x64_nvidia_1.3.0.z01
   kukkiri_x64_nvidia_1.3.0.z02
   kukkiri_x64_nvidia_1.3.0.z03
   kukkiri_x64_nvidia_1.3.0.z04
   kukkiri_x64_nvidia_1.3.0.z05
   kukkiri_x64_nvidia_1.3.0.z06
   kukkiri_x64_nvidia_1.3.0.z07
   kukkiri_x64_nvidia_1.3.0.z08
   kukkiri_x64_nvidia_1.3.0.zip
   ```

   下载总量约 18.6 GB（17.3 GiB）。所有分卷缺一不可，并且必须放在同一文件夹中。同一发布页还附有
   `SHA256SUMS.txt`，列出全部九个文件的 SHA-256 校验值。

2. 用 [7-Zip](https://www.7-zip.org/) 或 WinRAR 解压 `kukkiri_x64_nvidia_1.3.0.zip`。解压时请将
   `.z01`–`.z08` 保留在同一文件夹中；Windows 自带的 ZIP 解压无法合并分卷。例如选择
   **解压到 “kukkiri_x64_nvidia_1.3.0\”**。
3. 打开解压出的 `kukkiri` 文件夹并运行 `kukkiri.exe`。旁边还有一个 `kukkiri` 子文件夹，里面是应用本体、
   Python、ffmpeg 以及其余文件；请将两者放在一起，不要直接运行子文件夹中的文件。
4. 不需要管理员权限。如果 Windows SmartScreen 对新的启动程序发出警告，请点击**更多信息**
   （More info），然后点击**仍要运行**（Run anyway）。

首次使用时，应用会先询问，再下载模型权重；参见[模型](#模型)。可选的 Windows 图文指南见
[docs/windows.md](docs/windows.md)（沿用自上游；关于安装程序截图，请阅读该文档开头的说明）。

在解压后的版本中使用命令行：

```
kukkiri\kukkiri\kukkiri.cmd restore "D:\Videos\input.mp4"
```

请从包含 `kukkiri.exe` 的解压文件夹运行，或写出 `kukkiri.cmd` 的完整路径。

### Linux（从源码安装）

```
git clone https://github.com/weimeng1978-create/kukkiri && cd kukkiri
./install.sh            # 要同时安装桌面应用，加上 --gui
```

也可以构建附带的 Dockerfile（需要 NVIDIA Container Toolkit 和驱动 580 或更新版本）：

```
docker build -t kukkiri .
docker run --rm --gpus all -v "$PWD:/data" -v "$PWD/weights:/weights" -e KUKKIRI_LOG_DIR=/data/logs \
    kukkiri restore /data/input.mp4 -o /data/restored.mp4 --weights /weights
```

详细说明、桌面应用、多 GPU 和内存设置：[Linux 指南](docs/linux.md)。

### Mac（Apple Silicon，实验性）

```
brew install ffmpeg
git clone https://github.com/weimeng1978-create/kukkiri && cd kukkiri
python3 -m venv .venv && source .venv/bin/activate    # Python 3.10 或更新版本
pip install .
kukkiri restore input.mp4
```

- `restore`（使用 kiyo-v4）和 `add-mosaic` 可以运行；kiyo-ltx 和 VR 需要 NVIDIA GPU。
- 2 分钟的 720p 视频在高配芯片上约需 2 分钟；较弱的芯片会更慢。
- 1080p 时占用约 3 GB 内存，4K 时约 9 GB；`--max-1080p` 可以降低占用。

### ComfyUI

上游项目 [ComfyUI-kukkiri](https://github.com/treehog2/ComfyUI-kukkiri) 提供 Kukkiri Mosaic Restore 和
Kukkiri Mosaic Add 节点（会运行已安装的 kukkiri），以及单独使用 kiyo-ltx LoRA 的核心节点工作流。它是
上游项目，本仓库不维护。

## 模型

| | kiyo-v4（默认） | kiyo-ltx-v1.2 |
|---|---|---|
| 最适合 | 速度 | 大块马赛克下最锐利的细节 |
| 显存 | 6 GB 及以上（不足 8 GB 时，超过 1080p 的视频会以 1080p 还原） | 8 GB 及以上（不足 32 GB 时较慢） |
| 首次使用下载 | 约 450 MB | 约 17 GB |
| 高端 GPU 速度 | 2 分钟 720p 视频约 20 秒 | 10 秒 1080p 片段约 45 秒（含加载模型） |

GPU 越小越慢。权重在首次使用时下载（[保存位置](docs/weights.md)），在一台机器上第一次运行时还会多花
几分钟准备 GPU。kiyo-ltx 会把小块马赛克交给 kiyo，把大块马赛克交给 Lightricks 的 LTX-2.5 视频模型
（已针对马赛克还原微调）；它的内存模式、系统内存要求和许可证见 [docs/kiyo-ltx.md](docs/kiyo-ltx.md)。
旧版 `kiyo-ltx-v1.1` 和 `kiyo-ltx-v1` 仍可使用。

## 用法

```
kukkiri restore input.mp4 -o restored.mp4
kukkiri restore input.mp4 --model kiyo-ltx-v1.2
kukkiri restore movies/ extra.mkv -o restored/                        # 依次处理多个文件或文件夹
kukkiri restore input.mp4 -o section.mp4 --start 37:45 --duration 30  # 只处理一段（mp4 会从前一个关键帧开始）
```

省略 `-o` 时，结果保存在输入文件旁边，文件名为 `<name>.kukkiri-<model>.mp4`。还原前 kukkiri 会先对文件
采样，如果没有需要还原的内容（已经是无码的，或已经处理过）就跳过。批量处理时，被跳过或失败的文件会得到
报告，其余文件继续处理；文件夹里以前由 kukkiri 生成的输出会被排除。GPU 解码器无法直接读取的输入
（AVI、WMV、MPEG-TS 等）会先转换为 MP4。

字幕会保留。图形字幕（例如 Blu-ray）需要输出 `.mkv`：`-o restored.mkv`。

输出在写入过程中就可以播放（`<name>.part`，完成后重命名；在应用中**观看**会用 VLC 打开）。但在较小的
GPU 上用 kiyo-ltx 时例外：它分多轮还原，只在最后一轮写出视频，详见 [kiyo-ltx](docs/kiyo-ltx.md)。

**中断还原：** 在应用中，所有还原都可以恢复。完成的片段会留在输出旁边的 `<output>.kukkiri-job` 文件夹
中，直到视频处理完毕。**暂停**会暂停当前还原，**继续**则接着处理；**停止**会结束运行，**开始**会从最后
完成的片段继续；用**保留进度并退出**退出后，下次启动时队列会以暂停状态恢复。在命令行（NVIDIA GPU）中，
15 分钟及以上的视频会分段还原，如果被中断，重新运行同一条命令会从最后完成的片段继续；在较小的 GPU 上，
kiyo-ltx 多轮运行时，45 分钟及以上的视频也会这样分段。工作文件夹在输出磁盘上最多需要约两倍于输出大小的
空间，`--restart` 会重新开始中断的还原而不是接着处理。在较小的 GPU 上，kiyo-ltx 还需要临时文件：每小时
视频约 22 GB（`KUKKIRI_SPLIT=1` 时约减半，但会分段并变慢）。

| 选项 | 说明 |
|---|---|
| `--model` | `kiyo-v4`（默认）、`kiyo-ltx-v1.2`、`kiyo-ltx-v1.1`、`kiyo-ltx-v1` 或 `kiyo-v3` |
| `--sensitivity high` / `low` | `high` 也能找到淡或小的马赛克（可能会碰到不是马赛克的区域）；`low` 误报更少 |
| `--max-1080p` | 将超过 1080p 的片源（4K）以 1080p 还原：更快，文件也更小 |
| `--ltx-strength 0.7` | kiyo-ltx：还原训练的作用强度（默认 1.0，建议 0.7 到 1.2）。数值越低，生成的细节越少，还原力度也越弱 |
| `--keep-fps` | kiyo-ltx：让超过 30 fps 的片源保持原始帧率（约慢一倍；默认会把 59.94 变成 29.97） |
| `--full-frame` | kiyo-ltx：重新绘制整个画面，用于其他方式找不到马赛克的情况（见限制） |
| `--vr sbs` | 并排 180° VR 视频（[详情](docs/vr.md)） |
| `--patch` | 同时写入一个小型补丁文件；`kukkiri apply` 可用它和原视频重建还原后的视频，无需 GPU（alpha，[详情](docs/patches.md)） |
| `--codec hevc` | HEVC 输出：相同画质下约小三成（默认的 `h264` 在任何地方都能播放） |
| `--quality smaller` / `higher` | 输出大小和画质：`same`（默认）约为片源码率，`smaller` 约为 0.7 倍（稍柔和），`higher` 约为 1.5 倍 |
| `--gpu 1` | 用另一块 NVIDIA GPU 还原（编号与 `nvidia-smi` 中一致） |
| `--gpus 0,1` / `all` | 将每个视频分摊到多块 NVIDIA GPU 上处理 |
| `--restart` | 重新开始中断的还原，而不是接着处理 |
| `--previews` | 另外写入最多三个带水印的前后对比片段 |
| `--skip-check` | 即使输入看起来没有马赛克也执行还原 |
| `kukkiri check` | 检查 GPU、驱动、磁盘、模型文件和 ffmpeg |

## 添加马赛克

```
kukkiri add-mosaic input.mp4
```

在通常会被打码的区域加上方块马赛克（方块约为画面高度的 1/36，网格固定于画面），并保存到输入旁边，文件名
为 `<name>.kukkiri-mosaic.mp4`（或 `-o` 指定的位置）。`--block` 以像素为单位设置方块大小；
`--sensitivity high` 漏检更少。字幕会保留。只需要 kiyo-v4 的权重。这是尽力而为的处理：检测器超过几帧
没有找到的画面会保持无码，因此使用前请先检查结果。

## 限制

- 像素化的脸会被识别并保持原样；kukkiri 绝不会还原人脸。
- 其他工具已经“去码”成平滑形状的内容无法恢复；输入检查会拒绝这类文件。
- 还原出的细节是生成的，不是找回的。
- `--full-frame` 很慢，而且需要大显存的 GPU，普通打码视频请保持关闭。它也会重绘没有马赛克的脸和区域；
  不要用它来试图识别真实人物。5 秒的片段在高端 GPU 上也要约 40 秒。
- 恢复会从最后完成的片段继续。尚未完成的片段中的工作不会保留，该片段会重新处理。

kukkiri 的工作原理：[docs/how-it-works.md](docs/how-it-works.md)。

## 帮助

- **还原后的区域看起来奇怪或变形（kiyo-ltx）：** 降低 kiyo-ltx 强度，例如 0.7（应用中的**高级**，命令行
  为 `--ltx-strength 0.7`）。数值越低生成的细节越少，但还原力度也越弱。
- **仍有马赛克残留，通常是淡的或暗场景：** 将检测灵敏度设为**高**（**高级**，或 `--sensitivity high`）。
- **模型无法下载（无法访问 huggingface.co）：** 设置镜像，例如 `HF_ENDPOINT=https://hf-mirror.com`
  （Windows：`setx HF_ENDPOINT https://hf-mirror.com`，然后重启 kukkiri），或者从
  [Hugging Face](https://huggingface.co/treehog/kukkiri/tree/main) 手动把模型文件夹下载到一个文件夹中，
  并将其作为**模型文件夹**（`--weights`）。
- **Windows 上使用 kiyo-ltx 时提示“系统内存不足”：** 关闭其他程序，并让 Windows 自动管理页面文件大小。

本分支的 bug 和问题请提交到 [Issues](https://github.com/weimeng1978-create/kukkiri/issues)。请附上日志
（应用中的**保存日志**，或运行日志文件）。每次运行都会把一个日志保存到 `%LOCALAPPDATA%\kukkiri\logs`
（Windows）或 `~/.cache/kukkiri/logs`（最近 30 个）。日志中会记录 GPU、内存和版本等信息。kukkiri 会替换
日志中的用户文件夹、视频名称及其文件夹，但发布前请先阅读日志，并删掉你不愿公开的内容。上游项目请见
[treehog2/kukkiri](https://github.com/treehog2/kukkiri)。

## 许可证

Copyright (c) 2026 kukkiri authors. 代码采用 GNU General Public License v3.0 only（`LICENSE`）许可；附带的
BasicVSR++ 代码保留其 Apache-2.0 许可（`licenses/APACHE-2.0.txt`）。第三方组件及其许可证列在 `NOTICE.md`
中。模型权重也以相同许可证发布。`LICENSE-EXCEPTION.md` 额外允许将 kukkiri 与 NVIDIA 的 CUDA、TensorRT 和
Video Codec SDK 库结合使用。kiyo-ltx 的权重不是 GPL：它们衍生自 Lightricks 的 LTX-2.x，遵循 LTX-2.x
Community License（[详情](docs/kiyo-ltx.md#licence)）。kukkiri 的名称和标志不在许可证范围内；参见
`CONTRIBUTING.md`。

## 致谢

kukkiri 由上游作者在 **[treehog2/kukkiri](https://github.com/treehog2/kukkiri)** 创建和维护。本仓库是基于
上游 0.19.3（提交 `3ce5555`）的分支，还原流程、模型、文档和截图都来自该项目。所有原创成果均归上游作者和
贡献者所有。上游也发布自己的安装程序、源码和支持渠道；本分支发布的构建只有本仓库的发布版本。

## 鸣谢

- [treehog2/kukkiri](https://github.com/treehog2/kukkiri)：本分支所基于的上游项目
- [Lada](https://github.com/ladaapp/lada)：展示了开放的马赛克还原能做到什么
- [BasicVSR++](https://arxiv.org/abs/2104.13371)（Chan 等，CVPR 2022），经 OpenMMLab 的
  [MMagic](https://github.com/open-mmlab/mmagic)：还原网络
- Roboflow 的 [RF-DETR](https://github.com/roboflow/rf-detr)：检测器
- Lightricks 的 [LTX-2](https://github.com/Lightricks/LTX-2)：kiyo-ltx 背后的视频扩散模型
- 特别感谢测试者 secretsecret
