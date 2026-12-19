**English** · [日本語](README.ja.md) · [Español](README.es.md) · [Português](README.pt.md) · [한국어](README.ko.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

<img src="docs/media/logo.png" width="96" alt="kukkiri logo">

# kukkiri

Restore mosaic-censored video. kukkiri finds the pixelated areas in every frame, follows them through the scene and
rebuilds what is under them, then writes the result back into the original video with its sound. It streams the
video, so a two-hour film needs no more memory than a two-minute clip.

It also works the other way: [`kukkiri add-mosaic`](#add-mosaics) adds a block mosaic over the areas that are
normally censored.

> **Community fork — Windows x64 NVIDIA release 1.3.0.** This repository is based on upstream
> [kukkiri](https://github.com/treehog2/kukkiri) (0.19.3) and adds resumable processing in the app, more interface
> languages and other improvements. All original credit belongs to the upstream authors; see [Credit](#credit).

[![Demo video preview: pixelated video being restored](docs/media/mosaic_restore.webp)](docs/media/mosaic_restore.mp4)

*Demo video: click the preview to play [`mosaic_restore.mp4`](docs/media/mosaic_restore.mp4) (3 seconds).*

## What's new in 1.3.0

**Pause, stop or exit midway — then pick up where you left off.** Your progress is no longer lost when a restore is
interrupted:

- **Pause** temporarily suspends the current restore; click **Resume** to carry on right away.
- **Stop** ends the current run and keeps the parts already finished. Click **Start** again, now or later, to
  continue from the last completed part instead of starting over.
- **Close the app while restoring** and choose **Keep progress and quit**. The next time you open kukkiri, your
  queued videos are still there and the interrupted one is marked **Paused: press Start to carry on**.
- Progress is saved in `<output>.kukkiri-job` at part boundaries (parts are about 3 minutes; 10 minutes when
  kiyo-ltx runs in passes), so resuming continues from the last completed part. A clip shorter than one part has no
  earlier checkpoint and starts that part again.

Also in this release:

- **Cleaner shutdown on Windows.** Stopping or closing a restore also ends the ffmpeg and part-worker processes it
  started, so no stray process keeps running or locks the output files.
- **More interface languages.** 日本語, Español and Português (Portugal) are available alongside English, 한국어,
  简体中文 and 繁體中文.
- **lada-ltx checkpoints.** kiyo-ltx can load `lada-ltx` checkpoints with ConvRot int8 transformer weights.
- **No online update checks or announcements.** This build does not contact GitHub or Hugging Face for update
  notifications when it starts.

## Requirements

- **For the Windows release:** Windows 10 or 11 (64-bit), an NVIDIA GTX 16-series / RTX 20-series or newer GPU
  (compute capability 7.5+) with at least 6 GB of memory, and NVIDIA driver 580 or newer.
- **Disk space:** about 15 GB for the extracted app, plus models (about 450 MB for kiyo-v4 or about 17 GB for
  kiyo-ltx), your outputs, and temporary job files (up to about twice the size of the output on its disk).
- **Source installs (Linux / macOS):** Python 3.10+ and `ffmpeg` on the `PATH`; kiyo-ltx needs an NVIDIA GPU of the
  class above. On Windows, use the release above rather than pip: a working pip setup needs NVIDIA's package index,
  PyTorch's CUDA 13 builds, ffmpeg on the `PATH` and the CUDA 12 runtime next to PyNvVideoCodec, all of which the
  release already includes.

## Install

### Windows (64-bit, NVIDIA)

The release is a ready-to-run portable folder. It needs no installer and no separate Python or ffmpeg setup.

1. Open the [v1.3.0 release](https://github.com/weimeng1978-create/kukkiri/releases/tag/v1.3.0) and download all
   nine files into **one folder**:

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

   The download is about 18.6 GB (17.3 GiB) in total. Every part is required, and they must stay together in the
   same folder. `SHA256SUMS.txt`, with SHA-256 checksums for all nine files, is attached to the same release.

2. Extract `kukkiri_x64_nvidia_1.3.0.zip` with [7-Zip](https://www.7-zip.org/) or WinRAR. Keep the `.z01`–`.z08`
   files in the folder while extracting; Windows' built-in zip extractor cannot join split archives. For example,
   choose **Extract to "kukkiri_x64_nvidia_1.3.0\\"**.
3. Open the extracted `kukkiri` folder and run `kukkiri.exe`. A `kukkiri` subfolder sits next to it and contains the
   app, Python, ffmpeg and its other files; keep the two together and do not run the files inside the subfolder
   directly.
4. No admin rights are needed. If Windows SmartScreen shows a warning for the new launcher, click **More info**,
   then **Run anyway**.

On first use, the app asks before downloading the model weights; see [Models](#models). The optional Windows guide
with screenshots and tips is [docs/windows.md](docs/windows.md) (inherited from upstream; see the note at the top
about installer screenshots).

To use the command line from the extracted release:

```
kukkiri\kukkiri\kukkiri.cmd restore "D:\Videos\input.mp4"
```

Run it from the extracted folder that contains `kukkiri.exe`, or give the full path to `kukkiri.cmd`.

### Linux (from source)

```
git clone https://github.com/weimeng1978-create/kukkiri && cd kukkiri
./install.sh            # add --gui for the desktop app
```

Or build the included Dockerfile (NVIDIA Container Toolkit and driver 580 or newer):

```
docker build -t kukkiri .
docker run --rm --gpus all -v "$PWD:/data" -v "$PWD/weights:/weights" -e KUKKIRI_LOG_DIR=/data/logs \
    kukkiri restore /data/input.mp4 -o /data/restored.mp4 --weights /weights
```

Details, the desktop app, several GPUs and memory settings: [Linux guide](docs/linux.md).

### Mac (Apple Silicon, experimental)

```
brew install ffmpeg
git clone https://github.com/weimeng1978-create/kukkiri && cd kukkiri
python3 -m venv .venv && source .venv/bin/activate    # Python 3.10 or newer
pip install .
kukkiri restore input.mp4
```

- `restore` with kiyo-v4 and `add-mosaic` work; kiyo-ltx and VR need an NVIDIA GPU.
- A 2-minute 720p film takes about 2 minutes on a high-end chip; smaller chips will be slower.
- It uses about 3 GB of memory at 1080p and 9 GB at 4K; `--max-1080p` lowers that.

### ComfyUI

The upstream [ComfyUI-kukkiri](https://github.com/treehog2/ComfyUI-kukkiri) adds Kukkiri Mosaic Restore and Kukkiri
Mosaic Add nodes (they run an installed kukkiri), plus a core-nodes workflow for the kiyo-ltx LoRA alone. It is an
upstream project and is not maintained in this repository.

## Models

| | kiyo-v4 (default) | kiyo-ltx-v1.2 |
|---|---|---|
| Best for | speed | the clearest detail on larger mosaics |
| GPU memory | 6 GB or more (videos above 1080p are restored at 1080p below 8 GB) | 8 GB or more (slower below 32 GB) |
| First-use download | about 450 MB | about 17 GB |
| Speed on a high-end GPU | a 2-minute 720p film in about 20 seconds | a 10-second 1080p clip in about 45 seconds, including loading the model |

Smaller GPUs are slower. The weights are downloaded on first use ([where they go](docs/weights.md)), and the first run
on a machine takes a few extra minutes to prepare the GPU. kiyo-ltx sends small mosaics to kiyo and the larger ones to
Lightricks' LTX-2.5 video model, fine-tuned to restore mosaics; its memory modes, system memory needs and licence are
in [docs/kiyo-ltx.md](docs/kiyo-ltx.md). The earlier `kiyo-ltx-v1.1` and `kiyo-ltx-v1` are still available.

## Usage

```
kukkiri restore input.mp4 -o restored.mp4
kukkiri restore input.mp4 --model kiyo-ltx-v1.2
kukkiri restore movies/ extra.mkv -o restored/                       # several files and folders, one after another
kukkiri restore input.mp4 -o section.mp4 --start 37:45 --duration 30   # only part (mp4: from the keyframe before)
```

Without `-o` the result goes next to the input as `<name>.kukkiri-<model>.mp4`. Before restoring, kukkiri samples the
file and skips it when there is nothing to restore (already uncensored or already processed). In a batch, a file that
is declined or fails is reported and the rest go on; earlier kukkiri outputs in those folders are left out. Inputs the
GPU decoder cannot read directly (AVI, WMV, MPEG-TS, ...) are converted to MP4 first.

Subtitles are kept. Image subtitles (e.g. Blu-ray) need an `.mkv` output: `-o restored.mkv`.

The output can be played while it is written (`<name>.part`, renamed when done; in the app, **Watch** opens it in VLC,
except with kiyo-ltx on smaller GPUs, where it restores in passes and writes the video only in the last one; see
[kiyo-ltx](docs/kiyo-ltx.md)).

**Interrupting a restore:** in the app, every restore is resumable. Finished parts stay in an
`<output>.kukkiri-job` folder next to the output until the video is done. **Pause** suspends the current restore and
**Resume** carries on; **Stop** ends the run and **Start** continues from the last completed part; quitting with
**Keep progress and quit** brings the queue back, paused, on the next launch. On the command line (NVIDIA GPU), a
video of 15 minutes or more is restored in parts and, if interrupted, the same command carries on from the last
finished part; on smaller GPUs kiyo-ltx running in passes splits videos of 45 minutes or more the same way. The job
folder needs up to about twice the output's size on the output's disk, and `--restart` starts an interrupted restore
over instead of resuming it. On smaller GPUs kiyo-ltx also needs temporary files: about 22 GB per hour of video
(`KUKKIRI_SPLIT=1`: about half, in parts, slower).

| Option | |
|---|---|
| `--model` | `kiyo-v4` (default), `kiyo-ltx-v1.2`, `kiyo-ltx-v1.1`, `kiyo-ltx-v1` or `kiyo-v3` |
| `--sensitivity high` / `low` | `high` also finds faint or small mosaics (and may touch things that are not mosaics), `low` makes fewer false finds |
| `--max-1080p` | restore sources above 1080p (4K) at 1080p: faster, smaller files |
| `--ltx-strength 0.7` | kiyo-ltx: how strongly its restoration training applies (default 1.0; 0.7 to 1.2 recommended). Lower invents less detail but restores less firmly |
| `--keep-fps` | kiyo-ltx: keep sources above 30 fps at their full rate (about twice as slow; by default 59.94 becomes 29.97) |
| `--full-frame` | kiyo-ltx: redraw the whole picture, for mosaics that are not found otherwise (see Limitations) |
| `--vr sbs` | side-by-side 180° VR video ([details](docs/vr.md)) |
| `--patch` | also write a small patch file; `kukkiri apply` rebuilds the restored video from it and the original, no GPU needed (alpha, [details](docs/patches.md)) |
| `--codec hevc` | HEVC output: about a third smaller at the same quality (`h264`, the default, plays everywhere) |
| `--quality smaller` / `higher` | Output size and quality: `same` (the default) is about the source's bitrate, `smaller` about 0.7x (a little softer), `higher` about 1.5x |
| `--gpu 1` | restore on another NVIDIA GPU (numbered as `nvidia-smi` lists them) |
| `--gpus 0,1` / `all` | split each video across several NVIDIA GPUs |
| `--restart` | start an interrupted restore over instead of resuming it |
| `--previews` | also write up to three watermarked before/after clips |
| `--skip-check` | restore even if the input looks uncensored |
| `kukkiri check` | test the GPU, driver, disk, model files and ffmpeg |

## Add mosaics

```
kukkiri add-mosaic input.mp4
```

Adds a block mosaic (blocks of about a 36th of the frame height, on a grid fixed to the frame) over the areas
that are normally censored, written next to the input as `<name>.kukkiri-mosaic.mp4` (or to `-o`). `--block` sets the
block size in pixels; `--sensitivity high` misses fewer. Subtitles are kept. It needs only the kiyo-v4 weights. It is
best effort: a frame the detector misses for longer than a few frames stays uncensored, so check the result before
relying on it.

## Limitations

- Pixelated faces are recognised and left as they are; kukkiri never restores them.
- Content another tool has already "decensored" into smooth shapes cannot be recovered; the input check declines it.
- The restored detail is generated, not recovered.
- `--full-frame` is slow and needs a high-VRAM GPU, so leave it off for ordinary censored video. It also redraws faces
  and areas without a mosaic: do not use it to try to identify real people. A 5-second clip takes about 40 seconds on
  a high-end GPU.
- Resuming continues from the last completed part. Work done in a part that was still in progress is not kept; that
  part starts again.

How kukkiri works: [docs/how-it-works.md](docs/how-it-works.md).

## Help

- **Restored areas look odd or misshapen (kiyo-ltx):** lower the kiyo-ltx strength, for example to 0.7 (Advanced in the
  app, `--ltx-strength 0.7` on the command line). Lower values invent less detail but restore less firmly.
- **Some mosaic is left, often faint or in dark scenes:** set the detection sensitivity to High (Advanced, or
  `--sensitivity high`).
- **The models do not download (no access to huggingface.co):** set a mirror, e.g. `HF_ENDPOINT=https://hf-mirror.com`
  (Windows: `setx HF_ENDPOINT https://hf-mirror.com`, then restart kukkiri), or download the model's folder from
  [Hugging Face](https://huggingface.co/treehog/kukkiri/tree/main) by hand into one folder and use it as the Weights
  folder (`--weights`).
- **Windows, "ran out of system memory" with kiyo-ltx:** close other programs and let Windows manage the page file
  size.

Bugs and questions about this fork: [Issues](https://github.com/weimeng1978-create/kukkiri/issues). Please include the
log (the app's **Save log**, or the run's log file). Every run keeps one in `%LOCALAPPDATA%\kukkiri\logs` (Windows)
or `~/.cache/kukkiri/logs` (the last 30). It lists your GPU, RAM and versions. kukkiri replaces your user folder,
video names and their folders in it, but please read the log before posting it and remove anything you would rather
keep private. For the upstream project, see [treehog2/kukkiri](https://github.com/treehog2/kukkiri).

## License

Copyright (c) 2026 kukkiri authors. The code is licensed under the GNU General Public License v3.0 only
(`LICENSE`); the vendored BasicVSR++ code keeps its Apache-2.0 license (`licenses/APACHE-2.0.txt`). Third-party
components and their licenses are listed in `NOTICE.md`. The model weights are released under the same license.
`LICENSE-EXCEPTION.md` grants an additional permission to combine kukkiri with NVIDIA's CUDA, TensorRT and Video
Codec SDK libraries. The kiyo-ltx weights are not GPL: they are a derivative of Lightricks' LTX-2.x, under the LTX-2.x
Community License ([details](docs/kiyo-ltx.md#licence)). The kukkiri name and logo are not covered by the license;
see `CONTRIBUTING.md`.

## Credit

kukkiri was created and is maintained by the upstream authors at
**[treehog2/kukkiri](https://github.com/treehog2/kukkiri)**. This repository is a fork based on upstream 0.19.3
(commit `3ce5555`): the restoration pipeline, models, documentation and screenshots come from that project. All
original credit belongs to the upstream authors and contributors. Upstream also publishes its own installers, source
and support channels; this fork's only published build is the release on this repository.

## Acknowledgements

- [treehog2/kukkiri](https://github.com/treehog2/kukkiri), the upstream project this fork is based on
- [Lada](https://github.com/ladaapp/lada), for showing what open mosaic restoration can do
- [BasicVSR++](https://arxiv.org/abs/2104.13371) (Chan et al., CVPR 2022), via OpenMMLab's
  [MMagic](https://github.com/open-mmlab/mmagic): the restoration network
- Roboflow's [RF-DETR](https://github.com/roboflow/rf-detr): the detector
- Lightricks' [LTX-2](https://github.com/Lightricks/LTX-2): the video diffusion model behind kiyo-ltx
- Special thanks to testers: secretsecret
