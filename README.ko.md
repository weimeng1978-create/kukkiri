[English](README.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português](README.pt.md) · **한국어** · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

<img src="docs/media/logo.png" width="96" alt="kukkiri logo">

# kukkiri

모자이크로 검열된 동영상을 복원합니다. kukkiri는 모든 프레임에서 픽셀화된 영역을 찾아 장면 전체에 걸쳐 추적하고 그
아래에 있는 내용을 재구성한 뒤, 원본 동영상에 소리와 함께 결과를 다시 씁니다. 동영상을 스트리밍 방식으로 처리하므로
2시간짜리 영화도 2분짜리 클립과 같은 정도의 메모리만 사용합니다.

반대 방향으로도 쓸 수 있습니다. [`kukkiri add-mosaic`](#모자이크-추가)는 보통 검열되는 영역 위에 블록 모자이크를
추가합니다.

> **커뮤니티 포크 — Windows x64 NVIDIA 릴리스 1.3.0.** 이 저장소는 상류
> [kukkiri](https://github.com/treehog2/kukkiri)(0.19.3)를 기반으로 하며, 앱에서의 이어서 하기(재개), 인터페이스
> 언어 추가 등의 개선을 더했습니다. 모든 원래 공로는 상류 제작자에게 있습니다. [크레딧](#크레딧)도 참고하세요.

[![데모 동영상 미리보기: 복원되어 가는 픽셀화된 동영상](docs/media/mosaic_restore.webp)](docs/media/mosaic_restore.mp4)

*데모 동영상: 미리보기를 클릭하면 [`mosaic_restore.mp4`](docs/media/mosaic_restore.mp4)(3초)가 재생됩니다.*

## 1.3.0의 새로운 기능

**중간에 일시정지하거나 중지하거나 앱을 종료해도 나중에 이어서 할 수 있습니다.** 이제 복원이 중단되어도 진행 상황을
잃지 않습니다.

- **일시정지**는 현재 복원을 잠시 멈춥니다. **계속**을 누르면 바로 이어서 진행합니다.
- **중지**는 현재 실행을 끝내고 이미 완료된 파트를 보관합니다. 나중에(또는 바로) **시작**을 다시 누르면 처음부터가
  아니라 마지막으로 완료된 파트부터 이어서 진행합니다.
- **복원 중에 앱을 닫을 때**는 **진행 상황 유지 후 종료**를 선택하세요. 다음에 kukkiri를 열면 대기 중인 동영상이
  그대로 남아 있고, 중단된 동영상에는 **일시 중지됨: 시작을 누르면 이어서 진행**이라고 표시됩니다.
- 진행 상황은 `<output>.kukkiri-job`에 파트 경계마다 저장됩니다(파트는 약 3분, kiyo-ltx가 여러 패스로 실행될 때는
  10분). 따라서 이어서 할 때는 마지막으로 완료된 파트부터 계속합니다. 한 파트보다 짧은 클립은 중간 체크포인트가 없어
  해당 파트를 다시 시작합니다.

이 릴리스의 다른 변경 사항:

- **Windows 종료 처리 개선.** 복원을 중지하거나 앱을 닫으면 kukkiri가 시작한 ffmpeg와 파트 작업자 프로세스도 함께
  종료되므로, 남은 프로세스가 계속 실행되거나 출력 파일을 잠그지 않습니다.
- **인터페이스 언어 추가.** 日本語, Español, Português (Portugal)가 English, 한국어, 简体中文, 繁體中文에 더해졌습니다.
- **lada-ltx 체크포인트.** kiyo-ltx가 ConvRot int8 트랜스포머 가중치가 있는 `lada-ltx` 체크포인트를 불러올 수
  있습니다.
- **온라인 업데이트 확인 및 공지 없음.** 이 빌드는 시작할 때 업데이트 알림을 위해 GitHub나 Hugging Face에 연결하지
  않습니다.

## 요구 사항

- **Windows 릴리스:** Windows 10 또는 11(64비트), NVIDIA GeForce GTX 16 시리즈 / RTX 20 시리즈 이상 GPU(컴퓨트
  능력 7.5 이상), 6GB 이상의 메모리, NVIDIA 드라이버 580 이상.
- **디스크 공간:** 압축을 푼 앱용 약 15GB, 모델(kiyo-v4 약 450MB 또는 kiyo-ltx 약 17GB), 출력 파일, 임시 작업
  파일(출력 디스크에 출력 크기의 최대 약 2배)이 필요합니다.
- **소스 설치(Linux / macOS):** Python 3.10 이상과 `PATH`에 있는 `ffmpeg`가 필요합니다. kiyo-ltx에는 위와 같은
  등급의 NVIDIA GPU가 필요합니다. Windows에서는 pip 대신 위 릴리스를 사용하세요. pip로 설치하려면 NVIDIA 패키지
  인덱스, PyTorch의 CUDA 13 빌드, `PATH`의 ffmpeg, PyNvVideoCodec 옆의 CUDA 12 런타임이 필요한데, 릴리스에는 이
  모든 것이 포함되어 있습니다.

## 설치

### Windows(64비트, NVIDIA)

릴리스는 바로 실행할 수 있는 포터블 폴더입니다. 설치 프로그램이나 별도의 Python·ffmpeg 설정이 필요 없습니다.

1. [v1.3.0 릴리스](https://github.com/weimeng1978-create/kukkiri/releases/tag/v1.3.0)를 열고 아홉 개 파일을 모두
   **한 폴더**에 내려받습니다:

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

   전체 다운로드 크기는 약 18.6GB(17.3GiB)입니다. 모든 파트가 필요하며 같은 폴더에 함께 있어야 합니다. 아홉 파일의
   SHA-256 체크섬이 적힌 `SHA256SUMS.txt`도 같은 릴리스에 첨부되어 있습니다.

2. [7-Zip](https://www.7-zip.org/) 또는 WinRAR로 `kukkiri_x64_nvidia_1.3.0.zip`의 압축을 풉니다. 압축을 푸는
   동안 `.z01`~`.z08` 파일을 같은 폴더에 그대로 두세요. Windows 기본 ZIP 압축 해제 기능은 분할 압축 파일을 합칠 수
   없습니다. 예를 들어 **"kukkiri_x64_nvidia_1.3.0\\"에 압축 풀기**를 선택합니다.
3. 압축을 푼 `kukkiri` 폴더를 열고 `kukkiri.exe`를 실행합니다. 옆에 있는 `kukkiri` 하위 폴더에는 앱, Python,
   ffmpeg 및 기타 파일이 들어 있습니다. 두 폴더를 함께 보관하고 하위 폴더 안의 파일을 직접 실행하지 마세요.
4. 관리자 권한은 필요 없습니다. Windows SmartScreen이 새 실행 프로그램에 대해 경고하면 **추가 정보**를 클릭한 다음
   **실행**을 클릭합니다.

처음 사용할 때 모델 가중치를 내려받기 전에 앱이 먼저 묻습니다. [모델](#모델)을 참고하세요. 스크린샷과 팁이 있는
선택적 Windows 가이드는 [docs/windows.md](docs/windows.md)입니다(상류에서 가져온 문서이며, 설치 프로그램
스크린샷에 대해서는 문서 맨 위의 안내를 참고하세요).

압축을 푼 릴리스에서 명령줄을 사용하려면:

```
kukkiri\kukkiri\kukkiri.cmd restore "D:\Videos\input.mp4"
```

`kukkiri.exe`가 있는 압축 해제 폴더에서 실행하거나 `kukkiri.cmd`의 전체 경로를 지정하세요.

### Linux(소스에서 설치)

```
git clone https://github.com/weimeng1978-create/kukkiri && cd kukkiri
./install.sh            # 데스크톱 앱도 설치하려면 --gui 추가
```

또는 포함된 Dockerfile을 빌드할 수 있습니다(NVIDIA Container Toolkit 및 드라이버 580 이상 필요):

```
docker build -t kukkiri .
docker run --rm --gpus all -v "$PWD:/data" -v "$PWD/weights:/weights" -e KUKKIRI_LOG_DIR=/data/logs \
    kukkiri restore /data/input.mp4 -o /data/restored.mp4 --weights /weights
```

자세한 내용, 데스크톱 앱, 여러 GPU, 메모리 설정: [Linux 가이드](docs/linux.md).

### Mac(Apple Silicon, 실험적)

```
brew install ffmpeg
git clone https://github.com/weimeng1978-create/kukkiri && cd kukkiri
python3 -m venv .venv && source .venv/bin/activate    # Python 3.10 이상
pip install .
kukkiri restore input.mp4
```

- kiyo-v4의 `restore`와 `add-mosaic`는 작동합니다. kiyo-ltx와 VR에는 NVIDIA GPU가 필요합니다.
- 2분짜리 720p 영상은 최고급 칩에서 약 2분 걸립니다. 더 작은 칩은 더 느립니다.
- 1080p에서 약 3GB, 4K에서 약 9GB의 메모리를 사용합니다. `--max-1080p`로 줄일 수 있습니다.

### ComfyUI

상류의 [ComfyUI-kukkiri](https://github.com/treehog2/ComfyUI-kukkiri)는 Kukkiri Mosaic Restore 및 Kukkiri Mosaic Add
노드(설치된 kukkiri를 실행)와 kiyo-ltx LoRA만을 위한 코어 노드 워크플로를 추가합니다. 상류 프로젝트이며 이
저장소에서는 유지 관리하지 않습니다.

## 모델

| | kiyo-v4(기본값) | kiyo-ltx-v1.2 |
|---|---|---|
| 가장 적합한 용도 | 속도 | 큰 모자이크에서 가장 선명한 디테일 |
| GPU 메모리 | 6GB 이상(8GB 미만에서는 1080p를 넘는 영상이 1080p로 복원됨) | 8GB 이상(32GB 미만에서는 더 느림) |
| 첫 사용 시 다운로드 | 약 450MB | 약 17GB |
| 최고급 GPU에서의 속도 | 2분짜리 720p 영상 약 20초 | 10초짜리 1080p 클립 약 45초(모델 로딩 포함) |

GPU가 작을수록 더 느립니다. 가중치는 처음 사용할 때 내려받으며([저장 위치](docs/weights.md)), 한 컴퓨터에서 처음
실행할 때 GPU를 준비하는 데 몇 분이 더 걸립니다. kiyo-ltx는 작은 모자이크는 kiyo로, 큰 모자이크는 모자이크 복원용으로
미세 조정된 Lightricks의 LTX-2.5 동영상 모델로 보냅니다. 메모리 모드, 시스템 메모리 요구 사항, 라이선스는
[docs/kiyo-ltx.md](docs/kiyo-ltx.md)에 있습니다. 이전 `kiyo-ltx-v1.1`과 `kiyo-ltx-v1`도 계속 사용할 수 있습니다.

## 사용법

```
kukkiri restore input.mp4 -o restored.mp4
kukkiri restore input.mp4 --model kiyo-ltx-v1.2
kukkiri restore movies/ extra.mkv -o restored/                        # 여러 파일과 폴더를 차례로 처리
kukkiri restore input.mp4 -o section.mp4 --start 37:45 --duration 30  # 일부만(mp4: 앞의 키프레임부터)
```

`-o`를 생략하면 결과는 입력 옆에 `<name>.kukkiri-<model>.mp4`로 저장됩니다. 복원 전에 kukkiri는 파일을 샘플링해
복원할 것이 없으면(이미 무검열이거나 이미 처리됨) 건너뜁니다. 일괄 처리에서는 거절되거나 실패한 파일은 보고되고
나머지는 계속 진행됩니다. 해당 폴더의 이전 kukkiri 출력은 제외됩니다. GPU 디코더가 직접 읽을 수 없는 입력(AVI, WMV,
MPEG-TS 등)은 먼저 MP4로 변환됩니다.

자막은 유지됩니다. 이미지 자막(예: Blu-ray)은 `.mkv` 출력이 필요합니다: `-o restored.mkv`.

출력은 기록되는 동안에도 재생할 수 있습니다(`<name>.part`, 완료되면 이름이 바뀜. 앱에서는 **보기**가 VLC로 엽니다).
단, GPU가 작을 때 kiyo-ltx는 여러 패스로 복원하고 마지막 패스에서만 동영상을 기록하므로 다릅니다
([kiyo-ltx](docs/kiyo-ltx.md) 참고).

**복원 중단하기:** 앱에서는 모든 복원을 이어서 할 수 있습니다. 완료된 파트는 동영상이 끝날 때까지 출력 옆의
`<output>.kukkiri-job` 폴더에 남아 있습니다. **일시정지**는 현재 복원을 멈추고 **계속**으로 이어서 진행합니다.
**중지**는 실행을 끝내고 **시작**은 마지막으로 완료된 파트부터 계속합니다. **진행 상황 유지 후 종료**로 종료하면
다음 실행 시 대기열이 일시정지된 상태로 돌아옵니다. 명령줄(NVIDIA GPU)에서는 15분 이상의 동영상이 파트로 나뉘어
복원되며, 중단되면 같은 명령을 다시 실행할 때 마지막으로 완료된 파트부터 이어서 진행합니다. GPU가 작아 kiyo-ltx가
여러 패스로 실행되는 경우에는 45분 이상의 동영상이 같은 방식으로 나뉩니다. 작업 폴더에는 출력 디스크에 출력 크기의
최대 약 2배에 해당하는 공간이 필요하며, `--restart`는 이어서 하지 않고 처음부터 다시 시작합니다. GPU가 작을 때
kiyo-ltx는 임시 파일도 필요합니다: 동영상 1시간당 약 22GB(`KUKKIRI_SPLIT=1`: 약 절반, 파트로 나누어 더 느림).

| 옵션 | |
|---|---|
| `--model` | `kiyo-v4`(기본값), `kiyo-ltx-v1.2`, `kiyo-ltx-v1.1`, `kiyo-ltx-v1` 또는 `kiyo-v3` |
| `--sensitivity high` / `low` | `high`는 희미하거나 작은 모자이크도 찾습니다(모자이크가 아닌 부분을 건드릴 수 있음). `low`는 오탐을 줄입니다 |
| `--max-1080p` | 1080p를 넘는 원본(4K)을 1080p로 복원: 더 빠르고 파일이 작아짐 |
| `--ltx-strength 0.7` | kiyo-ltx: 복원 학습을 얼마나 강하게 적용할지(기본 1.0, 0.7~1.2 권장). 값을 낮추면 만들어 내는 디테일이 줄지만 더 약하게 복원합니다 |
| `--keep-fps` | kiyo-ltx: 30fps를 넘는 원본을 원래 프레임레이트로 유지(약 2배 느려짐. 기본적으로 59.94는 29.97이 됨) |
| `--full-frame` | kiyo-ltx: 다른 방법으로 찾지 못한 모자이크를 위해 화면 전체를 다시 그림(제한 사항 참고) |
| `--vr sbs` | 나란히 붙인 180° VR 동영상([자세히](docs/vr.md)) |
| `--patch` | 작은 패치 파일도 작성. `kukkiri apply`는 패치와 원본으로 복원된 동영상을 재구성하며 GPU가 필요 없음(알파, [자세히](docs/patches.md)) |
| `--codec hevc` | HEVC 출력: 같은 화질에서 약 1/3 더 작음(기본값 `h264`는 어디서나 재생됨) |
| `--quality smaller` / `higher` | 출력 크기와 화질: `same`(기본값)은 원본 비트레이트 정도, `smaller`는 약 0.7배(조금 부드러움), `higher`는 약 1.5배 |
| `--gpu 1` | 다른 NVIDIA GPU에서 복원(`nvidia-smi`가 나열하는 번호) |
| `--gpus 0,1` / `all` | 각 동영상을 여러 NVIDIA GPU로 나누어 처리 |
| `--restart` | 중단된 복원을 이어서 하지 않고 처음부터 다시 시작 |
| `--previews` | 워터마크가 들어간 전후 비교 클립을 최대 3개 작성 |
| `--skip-check` | 입력이 무검열로 보여도 복원 실행 |
| `kukkiri check` | GPU, 드라이버, 디스크, 모델 파일, ffmpeg 점검 |

## 모자이크 추가

```
kukkiri add-mosaic input.mp4
```

보통 검열되는 영역 위에 블록 모자이크(프레임 높이의 약 1/36 크기 블록, 프레임에 고정된 격자)를 추가해
`<name>.kukkiri-mosaic.mp4`(또는 `-o`)로 입력 옆에 저장합니다. `--block`은 블록 크기를 픽셀 단위로 정합니다.
`--sensitivity high`는 놓치는 경우를 줄입니다. 자막은 유지됩니다. kiyo-v4 가중치만 필요합니다. 최선을 다하는
방식이라 탐지기가 몇 프레임 넘게 놓친 프레임은 무검열 상태로 남으므로, 결과를 확인한 뒤 사용하세요.

## 제한 사항

- 픽셀화된 얼굴은 인식되어 그대로 둡니다. kukkiri는 얼굴을 복원하지 않습니다.
- 다른 도구가 이미 매끄러운 형태로 "모자이크 제거"한 내용은 복구할 수 없습니다. 입력 검사에서 거절됩니다.
- 복원된 디테일은 복구된 것이 아니라 생성된 것입니다.
- `--full-frame`은 느리고 VRAM이 많은 GPU가 필요하므로 일반 검열 동영상에서는 끄세요. 모자이크가 없는 얼굴과
  영역도 다시 그립니다. 실제 사람을 식별하려고 사용하지 마세요. 5초 클립도 최고급 GPU에서 약 40초 걸립니다.
- 이어서 하기는 마지막으로 완료된 파트부터 계속합니다. 아직 진행 중이던 파트의 작업은 보관되지 않으며 해당 파트는
  다시 시작합니다.

kukkiri의 작동 방식: [docs/how-it-works.md](docs/how-it-works.md).

## 도움말

- **복원된 영역이 이상하거나 일그러져 보임(kiyo-ltx):** kiyo-ltx 강도를 낮추세요(예: 0.7. 앱에서는 **고급**,
  명령줄에서는 `--ltx-strength 0.7`). 값을 낮추면 만들어 내는 디테일이 줄지만 더 약하게 복원합니다.
- **모자이크가 남음(흔히 희미하거나 어두운 장면):** 감지 민감도를 **높음**으로 설정하세요(**고급**, 또는
  `--sensitivity high`).
- **모델이 내려받아지지 않음(huggingface.co에 접속 불가):** 미러를 설정하세요. 예: `HF_ENDPOINT=https://hf-mirror.com`
  (Windows: `setx HF_ENDPOINT https://hf-mirror.com` 실행 후 kukkiri 재시작). 또는
  [Hugging Face](https://huggingface.co/treehog/kukkiri/tree/main)에서 모델 폴더를 직접 내려받아 한 폴더에 두고
  **모델 파일 폴더**(`--weights`)로 지정하세요.
- **Windows에서 kiyo-ltx 사용 시 "시스템 메모리가 부족합니다":** 다른 프로그램을 닫고 Windows가 페이지 파일 크기를
  관리하도록 두세요.

이 포크의 버그와 질문: [Issues](https://github.com/weimeng1978-create/kukkiri/issues). 로그(앱의 **로그 저장** 또는
실행 로그 파일)를 함께 올려 주세요. 실행할 때마다 `%LOCALAPPDATA%\kukkiri\logs`(Windows) 또는
`~/.cache/kukkiri/logs`(최근 30개)에 로그가 하나 남습니다. GPU, RAM, 버전 등이 기록됩니다. kukkiri는 로그에서
사용자 폴더, 동영상 이름과 폴더를 바꾸지만, 게시하기 전에 로그를 읽고 공개하고 싶지 않은 내용은 지우세요. 상류
프로젝트는 [treehog2/kukkiri](https://github.com/treehog2/kukkiri)를 참고하세요.

## 라이선스

Copyright (c) 2026 kukkiri authors. 코드는 GNU General Public License v3.0 only(`LICENSE`)로 라이선스됩니다. 포함된
BasicVSR++ 코드는 Apache-2.0 라이선스(`licenses/APACHE-2.0.txt`)를 유지합니다. 제3자 구성 요소와 라이선스는
`NOTICE.md`에 정리되어 있습니다. 모델 가중치도 같은 라이선스로 배포됩니다. `LICENSE-EXCEPTION.md`는 kukkiri를
NVIDIA의 CUDA, TensorRT, Video Codec SDK 라이브러리와 결합할 수 있는 추가 허가를 부여합니다. kiyo-ltx 가중치는 GPL이
아니며 Lightricks의 LTX-2.x에서 파생된 것으로 LTX-2.x Community License를 따릅니다
([자세히](docs/kiyo-ltx.md#licence)). kukkiri 이름과 로고는 라이선스에 포함되지 않습니다. `CONTRIBUTING.md`를
참고하세요.

## 크레딧

kukkiri는 상류 제작자들이 **[treehog2/kukkiri](https://github.com/treehog2/kukkiri)**에서 만들고 유지 관리합니다. 이
저장소는 상류 0.19.3(커밋 `3ce5555`)을 기반으로 한 포크이며, 복원 파이프라인, 모델, 문서, 스크린샷은 그 프로젝트에서
왔습니다. 모든 원래 공로는 상류 제작자와 기여자에게 있습니다. 상류에서도 자체 설치 프로그램, 소스, 지원 채널을
제공합니다. 이 포크가 게시하는 빌드는 이 저장소의 릴리스뿐입니다.

## 감사의 글

- [treehog2/kukkiri](https://github.com/treehog2/kukkiri): 이 포크의 기반이 된 상류 프로젝트
- [Lada](https://github.com/ladaapp/lada): 오픈 소스 모자이크 복원이 무엇을 할 수 있는지 보여 줌
- [BasicVSR++](https://arxiv.org/abs/2104.13371)(Chan et al., CVPR 2022), OpenMMLab의
  [MMagic](https://github.com/open-mmlab/mmagic) 경유: 복원 네트워크
- Roboflow의 [RF-DETR](https://github.com/roboflow/rf-detr): 탐지기
- Lightricks의 [LTX-2](https://github.com/Lightricks/LTX-2): kiyo-ltx 뒤에 있는 동영상 확산 모델
- 테스터 secretsecret에게 특별히 감사
