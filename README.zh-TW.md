[English](README.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português](README.pt.md) · [한국어](README.ko.md) · [简体中文](README.zh-CN.md) · **繁體中文**

<img src="docs/media/logo.png" width="96" alt="kukkiri logo">

# kukkiri

還原被打上馬賽克的影片。kukkiri 會在每個影格中找出像素化的區域，在整個場景中持續追蹤，並重建其下的內容，
然後把結果連同聲音一起寫回原始影片。它以串流方式處理影片，因此兩小時的電影佔用的記憶體和兩分鐘的片段差不
多。

它也可以反過來用：[`kukkiri add-mosaic`](#新增馬賽克) 會在通常會被上馬賽克的區域加上方塊馬賽克。

> **社群分支——Windows x64 NVIDIA 1.3.0 版。** 本儲存庫以上游
> [kukkiri](https://github.com/treehog2/kukkiri)（0.19.3）為基礎，新增了應用程式內可續傳的處理、更多介面
> 語言等改進。所有原創成果均歸上游作者所有；另見[致謝](#致謝)。

[![示範影片預覽：正在被還原的像素化影片](docs/media/mosaic_restore.webp)](docs/media/mosaic_restore.mp4)

*示範影片：點擊預覽播放 [`mosaic_restore.mp4`](docs/media/mosaic_restore.mp4)（3 秒）。*

## 1.3.0 版新內容

**處理到一半時，你可以暫停、停止或結束程式，稍後再接著處理。** 還原中斷後，進度不再遺失：

- **暫停**會暫時停下目前的還原；按下**繼續**即可立刻接著處理。
- **停止**會結束目前的執行，並保留已完成的片段。再次按下**開始**（可以馬上，也可以之後），它會從最後
  完成的片段繼續，而不是從頭開始。
- **在還原過程中關閉應用程式**時，選擇**保留進度並結束**。下次開啟 kukkiri 時，佇列中的影片仍在，被中斷
  的影片會標示為 **已暫停：按「開始」繼續**。
- 進度會依片段邊界儲存在 `<output>.kukkiri-job` 中（每個片段約 3 分鐘；kiyo-ltx 多輪處理時為
  10 分鐘），繼續時會從最後完成的片段接著處理。比一個片段還短的影片沒有中途檢查點，需要重新處理該片段。

本版其他變更：

- **更乾淨的 Windows 結束流程。** 停止或關閉還原時，也會結束它啟動的 ffmpeg 和片段工作程序，不會再有
  殘留程序繼續執行或佔用輸出檔案。
- **新增介面語言。** 在 English、한국어、简体中文、繁體中文之外，新增 日本語、Español、
  Português (Portugal)。
- **lada-ltx 檢查點。** kiyo-ltx 可以載入帶有 ConvRot int8 轉換器權重的 `lada-ltx` 檢查點。
- **不再檢查線上更新或公告。** 此版本啟動時不會為了更新通知而連線到 GitHub 或 Hugging Face。

## 系統需求

- **Windows 版：** Windows 10 或 11（64 位元），NVIDIA GeForce GTX 16 系列 / RTX 20 系列或更新的 GPU
  （運算能力 7.5 以上），至少 6 GB 顯示記憶體，NVIDIA 驅動程式 580 或更新版本。
- **磁碟空間：** 解壓縮後的應用程式約 15 GB，另加模型（kiyo-v4 約 450 MB，kiyo-ltx 約 17 GB）、輸出
  檔案以及暫存工作檔案（輸出所在磁碟上最多約為輸出大小的 2 倍）。
- **從原始碼安裝（Linux / macOS）：** Python 3.10 或更新版本，以及位於 `PATH` 中的 `ffmpeg`；kiyo-ltx
  需要上述等級的 NVIDIA GPU。在 Windows 上請使用發佈的版本而不是 pip：用 pip 安裝需要 NVIDIA 套件索引、
  PyTorch 的 CUDA 13 建置、`PATH` 中的 ffmpeg，以及放在 PyNvVideoCodec 旁邊的 CUDA 12 執行階段，而發佈
  版本已經包含所有這些。

## 安裝

### Windows（64 位元，NVIDIA）

發佈版本是可直接執行的可攜式資料夾，不需要安裝程式，也不需要另外安裝 Python 或 ffmpeg。

1. 開啟 [v1.3.0 發佈頁](https://github.com/weimeng1978-create/kukkiri/releases/tag/v1.3.0)，將全部九個
   檔案下載到**同一個資料夾**：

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

   下載總量約 18.6 GB（17.3 GiB）。所有分割檔缺一不可，而且必須放在同一個資料夾中。同一發佈頁也附有
   `SHA256SUMS.txt`，列出全部九個檔案的 SHA-256 檢查碼。

2. 用 [7-Zip](https://www.7-zip.org/) 或 WinRAR 解壓縮 `kukkiri_x64_nvidia_1.3.0.zip`。解壓縮時請將
   `.z01`–`.z08` 保留在同一個資料夾中；Windows 內建的 ZIP 解壓縮無法合併分割檔。例如選擇
   **解壓縮到「kukkiri_x64_nvidia_1.3.0\」**。
3. 開啟解壓縮後的 `kukkiri` 資料夾並執行 `kukkiri.exe`。旁邊還有一個 `kukkiri` 子資料夾，裡面是應用程式
   本體、Python、ffmpeg 以及其餘檔案；請將兩者放在一起，不要直接執行子資料夾中的檔案。
4. 不需要系統管理員權限。如果 Windows SmartScreen 對新的啟動程式發出警告，請按一下**更多資訊**
   （More info），然後按一下**仍要執行**（Run anyway）。

首次使用時，應用程式會先詢問，再下載模型權重；參見[模型](#模型)。可選的 Windows 圖文指南見
[docs/windows.md](docs/windows.md)（沿用自上游；關於安裝程式截圖，請閱讀該文件開頭的說明）。

在解壓縮後的版本中使用命令列：

```
kukkiri\kukkiri\kukkiri.cmd restore "D:\Videos\input.mp4"
```

請從包含 `kukkiri.exe` 的解壓縮資料夾執行，或寫出 `kukkiri.cmd` 的完整路徑。

### Linux（從原始碼安裝）

```
git clone https://github.com/weimeng1978-create/kukkiri && cd kukkiri
./install.sh            # 要同時安裝桌面應用程式，加上 --gui
```

也可以建置隨附的 Dockerfile（需要 NVIDIA Container Toolkit 和驅動程式 580 或更新版本）：

```
docker build -t kukkiri .
docker run --rm --gpus all -v "$PWD:/data" -v "$PWD/weights:/weights" -e KUKKIRI_LOG_DIR=/data/logs \
    kukkiri restore /data/input.mp4 -o /data/restored.mp4 --weights /weights
```

詳細說明、桌面應用程式、多 GPU 和記憶體設定：[Linux 指南](docs/linux.md)。

### Mac（Apple Silicon，實驗性）

```
brew install ffmpeg
git clone https://github.com/weimeng1978-create/kukkiri && cd kukkiri
python3 -m venv .venv && source .venv/bin/activate    # Python 3.10 或更新版本
pip install .
kukkiri restore input.mp4
```

- `restore`（使用 kiyo-v4）和 `add-mosaic` 可以執行；kiyo-ltx 和 VR 需要 NVIDIA GPU。
- 2 分鐘的 720p 影片在高階晶片上約需 2 分鐘；較弱的晶片會更慢。
- 1080p 時佔用約 3 GB 記憶體，4K 時約 9 GB；`--max-1080p` 可以降低佔用。

### ComfyUI

上游專案 [ComfyUI-kukkiri](https://github.com/treehog2/ComfyUI-kukkiri) 提供 Kukkiri Mosaic Restore 和
Kukkiri Mosaic Add 節點（會執行已安裝的 kukkiri），以及單獨使用 kiyo-ltx LoRA 的核心節點工作流程。它是
上游專案，本儲存庫不維護。

## 模型

| | kiyo-v4（預設） | kiyo-ltx-v1.2 |
|---|---|---|
| 最適合 | 速度 | 大塊馬賽克下最銳利的細節 |
| 顯示記憶體 | 6 GB 以上（不足 8 GB 時，超過 1080p 的影片會以 1080p 還原） | 8 GB 以上（不足 32 GB 時較慢） |
| 首次使用下載 | 約 450 MB | 約 17 GB |
| 高階 GPU 速度 | 2 分鐘 720p 影片約 20 秒 | 10 秒 1080p 片段約 45 秒（含載入模型） |

GPU 越小越慢。權重會在首次使用時下載（[儲存位置](docs/weights.md)），在一部電腦上第一次執行時還會多花
幾分鐘準備 GPU。kiyo-ltx 會把小塊馬賽克交給 kiyo，把大塊馬賽克交給 Lightricks 的 LTX-2.5 影片模型（已
針對馬賽克還原微調）；它的記憶體模式、系統記憶體需求和授權見 [docs/kiyo-ltx.md](docs/kiyo-ltx.md)。舊版
`kiyo-ltx-v1.1` 和 `kiyo-ltx-v1` 仍可使用。

## 用法

```
kukkiri restore input.mp4 -o restored.mp4
kukkiri restore input.mp4 --model kiyo-ltx-v1.2
kukkiri restore movies/ extra.mkv -o restored/                        # 依序處理多個檔案或資料夾
kukkiri restore input.mp4 -o section.mp4 --start 37:45 --duration 30  # 只處理一段（mp4 會從前一個關鍵影格開始）
```

省略 `-o` 時，結果會儲存在輸入檔案旁邊，檔名為 `<name>.kukkiri-<model>.mp4`。還原前 kukkiri 會先對
檔案取樣，如果沒有需要還原的內容（已經是無碼的，或已經處理過）就跳過。批次處理時，被跳過或失敗的檔案會
得到報告，其餘檔案繼續處理；資料夾裡以前由 kukkiri 產生的輸出會被排除。GPU 解碼器無法直接讀取的輸入
（AVI、WMV、MPEG-TS 等）會先轉換為 MP4。

字幕會保留。圖形字幕（例如 Blu-ray）需要輸出 `.mkv`：`-o restored.mkv`。

輸出在寫入過程中就可以播放（`<name>.part`，完成後重新命名；在應用程式中**觀看**會用 VLC 開啟）。但在較小
的 GPU 上使用 kiyo-ltx 時例外：它分多輪還原，只在最後一輪寫出影片，詳見 [kiyo-ltx](docs/kiyo-ltx.md)。

**中斷還原：** 在應用程式中，所有還原都可以繼續。完成的片段會留在輸出旁邊的 `<output>.kukkiri-job`
資料夾中，直到影片處理完畢。**暫停**會暫停目前的還原，**繼續**則接著處理；**停止**會結束執行，**開始**
會從最後完成的片段繼續；用**保留進度並結束**結束程式後，下次啟動時佇列會以暫停狀態恢復。在命令列
（NVIDIA GPU）中，15 分鐘以上的影片會分段還原，如果被中斷，重新執行同一條命令會從最後完成的片段繼續；
在較小的 GPU 上，kiyo-ltx 多輪執行時，45 分鐘以上的影片也會這樣分段。工作資料夾在輸出磁碟上最多需要約
兩倍於輸出大小的空間，`--restart` 會重新開始中斷的還原而不是接著處理。在較小的 GPU 上，kiyo-ltx 還需要
暫存檔案：每小時影片約 22 GB（`KUKKIRI_SPLIT=1` 時約減半，但會分段並變慢）。

| 選項 | 說明 |
|---|---|
| `--model` | `kiyo-v4`（預設）、`kiyo-ltx-v1.2`、`kiyo-ltx-v1.1`、`kiyo-ltx-v1` 或 `kiyo-v3` |
| `--sensitivity high` / `low` | `high` 也能找到淡或小的馬賽克（可能會碰到不是馬賽克的區域）；`low` 誤報較少 |
| `--max-1080p` | 將超過 1080p 的來源（4K）以 1080p 還原：更快，檔案也更小 |
| `--ltx-strength 0.7` | kiyo-ltx：還原訓練的作用強度（預設 1.0，建議 0.7 到 1.2）。數值越低，產生的細節越少，還原力度也越弱 |
| `--keep-fps` | kiyo-ltx：讓超過 30 fps 的來源保持原始影格率（約慢一倍；預設會把 59.94 變成 29.97） |
| `--full-frame` | kiyo-ltx：重新繪製整個畫面，用於其他方式找不到馬賽克的情況（見限制） |
| `--vr sbs` | 並排 180° VR 影片（[詳情](docs/vr.md)） |
| `--patch` | 同時寫入一個小型修補檔；`kukkiri apply` 可用它和原始影片重建還原後的影片，無需 GPU（alpha，[詳情](docs/patches.md)） |
| `--codec hevc` | HEVC 輸出：相同畫質下約小三成（預設的 `h264` 在任何地方都能播放） |
| `--quality smaller` / `higher` | 輸出大小和畫質：`same`（預設）約為來源位元率，`smaller` 約為 0.7 倍（稍柔和），`higher` 約為 1.5 倍 |
| `--gpu 1` | 用另一塊 NVIDIA GPU 還原（編號與 `nvidia-smi` 中一致） |
| `--gpus 0,1` / `all` | 將每部影片分攤到多塊 NVIDIA GPU 上處理 |
| `--restart` | 重新開始中斷的還原，而不是接著處理 |
| `--previews` | 另外寫入最多三個帶浮水印的前後對比片段 |
| `--skip-check` | 即使輸入看起來沒有馬賽克也執行還原 |
| `kukkiri check` | 檢查 GPU、驅動程式、磁碟、模型檔案和 ffmpeg |

## 新增馬賽克

```
kukkiri add-mosaic input.mp4
```

在通常會被上馬賽克的區域加上方塊馬賽克（方塊約為畫面高度的 1/36，網格固定於畫面），並儲存到輸入旁邊，
檔名為 `<name>.kukkiri-mosaic.mp4`（或 `-o` 指定的位置）。`--block` 以像素為單位設定方塊大小；
`--sensitivity high` 漏檢較少。字幕會保留。只需要 kiyo-v4 的權重。這是盡力而為的處理：偵測器超過幾個
影格沒有找到的畫面會保持無碼，因此使用前請先檢查結果。

## 限制

- 像素化的臉會被辨識並保持原樣；kukkiri 絕不會還原人臉。
- 其他工具已經「去碼」成平滑形狀的內容無法恢復；輸入檢查會拒絕這類檔案。
- 還原出的細節是產生的，不是找回的。
- `--full-frame` 很慢，而且需要大顯示記憶體的 GPU，一般上馬賽克的影片請保持關閉。它也會重繪沒有馬賽克的
  臉和區域；不要用它來試圖辨識真實人物。5 秒的片段在高階 GPU 上也要約 40 秒。
- 繼續會從最後完成的片段接著處理。尚未完成的片段中的工作不會保留，該片段會重新處理。

kukkiri 的運作方式：[docs/how-it-works.md](docs/how-it-works.md)。

## 說明

- **還原後的區域看起來奇怪或變形（kiyo-ltx）：** 降低 kiyo-ltx 強度，例如 0.7（應用程式中的**進階**，
  命令列為 `--ltx-strength 0.7`）。數值越低產生的細節越少，但還原力度也越弱。
- **仍有馬賽克殘留，通常是淡的或暗場景：** 將偵測靈敏度設為**高**（**進階**，或 `--sensitivity high`）。
- **模型無法下載（無法連線到 huggingface.co）：** 設定鏡像，例如 `HF_ENDPOINT=https://hf-mirror.com`
  （Windows：`setx HF_ENDPOINT https://hf-mirror.com`，然後重新啟動 kukkiri），或者從
  [Hugging Face](https://huggingface.co/treehog/kukkiri/tree/main) 手動把模型資料夾下載到一個資料夾中，
  並將其作為**模型資料夾**（`--weights`）。
- **Windows 上使用 kiyo-ltx 時顯示「系統記憶體不足」：** 關閉其他程式，並讓 Windows 自動管理分頁檔大小。

本分支的錯誤和問題請回報到 [Issues](https://github.com/weimeng1978-create/kukkiri/issues)。請附上日誌
（應用程式中的**儲存日誌**，或執行日誌檔案）。每次執行都會把一個日誌儲存到 `%LOCALAPPDATA%\kukkiri\logs`
（Windows）或 `~/.cache/kukkiri/logs`（最近 30 個）。日誌中會記錄 GPU、記憶體和版本等資訊。kukkiri 會替換
日誌中的使用者資料夾、影片名稱及其資料夾，但發佈前請先閱讀日誌，並刪掉你不願公開的內容。上游專案請見
[treehog2/kukkiri](https://github.com/treehog2/kukkiri)。

## 授權

Copyright (c) 2026 kukkiri authors. 程式碼採用 GNU General Public License v3.0 only（`LICENSE`）授權；
隨附的 BasicVSR++ 程式碼保留其 Apache-2.0 授權（`licenses/APACHE-2.0.txt`）。第三方元件及其授權列在
`NOTICE.md` 中。模型權重也以相同授權發佈。`LICENSE-EXCEPTION.md` 額外允許將 kukkiri 與 NVIDIA 的 CUDA、
TensorRT 和 Video Codec SDK 程式庫結合使用。kiyo-ltx 的權重不是 GPL：它們衍生自 Lightricks 的 LTX-2.x，
遵循 LTX-2.x Community License（[詳情](docs/kiyo-ltx.md#licence)）。kukkiri 的名稱和標誌不在授權範圍內；
參見 `CONTRIBUTING.md`。

## 致謝

kukkiri 由上游作者在 **[treehog2/kukkiri](https://github.com/treehog2/kukkiri)** 建立和維護。本儲存庫是
以上游 0.19.3（提交 `3ce5555`）為基礎的分支，還原流程、模型、文件和截圖都來自該專案。所有原創成果均歸
上游作者和貢獻者所有。上游也發佈自己的安裝程式、原始碼和支援管道；本分支發佈的建置只有本儲存庫的發佈
版本。

## 謝誌

- [treehog2/kukkiri](https://github.com/treehog2/kukkiri)：本分支所基於的上游專案
- [Lada](https://github.com/ladaapp/lada)：展示了開放的馬賽克還原能做到什麼
- [BasicVSR++](https://arxiv.org/abs/2104.13371)（Chan 等，CVPR 2022），經 OpenMMLab 的
  [MMagic](https://github.com/open-mmlab/mmagic)：還原網路
- Roboflow 的 [RF-DETR](https://github.com/roboflow/rf-detr)：偵測器
- Lightricks 的 [LTX-2](https://github.com/Lightricks/LTX-2)：kiyo-ltx 背後的影片擴散模型
- 特別感謝測試者 secretsecret
