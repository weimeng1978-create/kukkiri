[English](README.md) · **日本語** · [Español](README.es.md) · [Português](README.pt.md) · [한국어](README.ko.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

<img src="docs/media/logo.png" width="96" alt="kukkiri logo">

# kukkiri

モザイク処理された動画を復元します。kukkiri はすべてのフレームからピクセル化された領域を見つけ、シーン全体を通して追跡し、その下にある内容を再構築して、音声付きの元の動画に書き戻します。動画をストリーミング処理するため、2 時間の映画でも 2 分のクリップと同じくらいのメモリしか使いません。

逆の使い方もできます。[`kukkiri add-mosaic`](#モザイクを追加する) は、通常モザイクがかけられる領域にブロックモザイクを追加します。

> **コミュニティフォーク — Windows x64 NVIDIA 版リリース 1.3.0。** このリポジトリは上流の
> [kukkiri](https://github.com/treehog2/kukkiri)（0.19.3）を基にしており、アプリでの復元の中断・再開、
> 対応インターフェース言語の追加などの改良を加えています。元の成果はすべて上流の作者に帰属します。
> [クレジット](#クレジット)もご覧ください。

[![デモ動画のプレビュー：復元されていくピクセル化された動画](docs/media/mosaic_restore.webp)](docs/media/mosaic_restore.mp4)

*デモ動画：プレビューをクリックすると [`mosaic_restore.mp4`](docs/media/mosaic_restore.mp4)（3 秒）が再生されます。*

## 1.3.0 の新機能

**途中で一時停止・停止・終了しても、続きから再開できます。** 復元が中断されても進行状況が失われなくなりました。

- **一時停止** は現在の復元を一時的に止めます。**再開** を押すとすぐに続きから再開します。
- **停止** は現在の実行を終了し、すでに完了したパーツを保持します。**開始** をもう一度押すと（その場でも、
  後からでも）最初からではなく最後に完了したパーツから続行します。
- **復元中にアプリを閉じる** ときは **進捗を残して終了** を選びます。次に kukkiri を起動すると、キュー内の
  動画はそのまま残っており、中断した動画には **一時停止中: 開始を押すと続きから再開** と表示されます。
- 進行状況は `<output>.kukkiri-job` にパーツの区切りごとに保存されます（パーツは約 3 分、kiyo-ltx が
  複数パスで実行される場合は 10 分）。再開時は最後に完了したパーツから続きます。1 パーツより短いクリップには
  途中のチェックポイントがないため、そのパーツは最初からやり直しになります。

このリリースのその他の変更：

- **Windows での終了処理を改善。** 復元を停止またはアプリを閉じると、開始した ffmpeg やパーツワーカーの
  プロセスも終了するため、プロセスが残って実行中になったり出力ファイルをロックしたりすることがなくなります。
- **対応インターフェース言語の追加。** 日本語、Español、Português (Portugal) が、English、한국어、
  简体中文、繁體中文 に加わりました。
- **lada-ltx チェックポイント。** kiyo-ltx は ConvRot int8 トランスフォーマーの重みを持つ `lada-ltx`
  チェックポイントを読み込めます。
- **オンラインの更新確認とお知らせなし。** このビルドは起動時に更新通知のために GitHub や Hugging Face に
  接続しません。

## 動作環境

- **Windows 版の場合：** Windows 10 または 11（64 ビット）、NVIDIA GeForce GTX 16 シリーズ / RTX 20 シリーズ
  以降の GPU（Compute Capability 7.5 以上）で 6 GB 以上のメモリ、NVIDIA ドライバー 580 以降。
- **ディスク容量：** 展開後のアプリに約 15 GB、さらにモデル（kiyo-v4 は約 450 MB、kiyo-ltx は約 17 GB）、
  出力ファイル、一時ジョブファイル（出力先ディスクに出力サイズの約 2 倍）が必要です。
- **ソースからのインストール（Linux / macOS）：** Python 3.10 以降と `PATH` の通った `ffmpeg`。kiyo-ltx には
  上記クラスの NVIDIA GPU が必要です。Windows では pip より上記リリースを使ってください。pip で動かすには
  NVIDIA のパッケージインデックス、PyTorch の CUDA 13 ビルド、`PATH` の ffmpeg、PyNvVideoCodec の隣に置く
  CUDA 12 ランタイムが必要で、リリースにはそれらがすべて含まれています。

## インストール

### Windows（64 ビット、NVIDIA）

リリースはすぐに実行できるポータブルフォルダーです。インストーラーや別途の Python・ffmpeg のセットアップは
不要です。

1. [v1.3.0 リリース](https://github.com/weimeng1978-create/kukkiri/releases/tag/v1.3.0) を開き、9 つのファイルを
   すべて **1 つのフォルダー** にダウンロードします：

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

   合計で約 18.6 GB（17.3 GiB）です。すべてのパーツが必要で、同じフォルダーにまとめて置く必要があります。
   9 ファイルすべての SHA-256 チェックサムを記載した `SHA256SUMS.txt` も同じリリースに添付されています。

2. [7-Zip](https://www.7-zip.org/) または WinRAR で `kukkiri_x64_nvidia_1.3.0.zip` を展開します。展開中は
   `.z01`～`.z08` を同じフォルダーに置いたままにしてください。Windows 標準の ZIP 展開機能は分割アーカイブを
   結合できません。たとえば **"kukkiri_x64_nvidia_1.3.0\" に展開** を選びます。
3. 展開された `kukkiri` フォルダーを開き、`kukkiri.exe` を実行します。隣には `kukkiri` サブフォルダーがあり、
   アプリ本体、Python、ffmpeg などが入っています。2 つは一緒に保管し、サブフォルダー内のファイルを直接
   実行しないでください。
4. 管理者権限は不要です。Windows SmartScreen が新しいランチャーについて警告を表示した場合は、
   **詳細情報**（More info）をクリックしてから **実行**（Run anyway）をクリックします。

初回利用時、モデルの重みをダウンロードする前に確認があります。[モデル](#モデル)を参照してください。
スクリーンショット付きの任意の Windows ガイドは [docs/windows.md](docs/windows.md) です（上流から引き継いだ
もので、インストーラーのスクリーンショットについては冒頭の注記を参照してください）。

展開したリリースでコマンドラインを使うには：

```
kukkiri\kukkiri\kukkiri.cmd restore "D:\Videos\input.mp4"
```

`kukkiri.exe` がある展開先フォルダーから実行するか、`kukkiri.cmd` のフルパスを指定してください。

### Linux（ソースから）

```
git clone https://github.com/weimeng1978-create/kukkiri && cd kukkiri
./install.sh            # デスクトップアプリも入れるには --gui を付ける
```

Dockerfile をビルドして使うこともできます（NVIDIA Container Toolkit とドライバー 580 以降が必要）：

```
docker build -t kukkiri .
docker run --rm --gpus all -v "$PWD:/data" -v "$PWD/weights:/weights" -e KUKKIRI_LOG_DIR=/data/logs \
    kukkiri restore /data/input.mp4 -o /data/restored.mp4 --weights /weights
```

詳しい説明、デスクトップアプリ、複数 GPU、メモリ設定：[Linux ガイド](docs/linux.md)。

### Mac（Apple Silicon、実験的）

```
brew install ffmpeg
git clone https://github.com/weimeng1978-create/kukkiri && cd kukkiri
python3 -m venv .venv && source .venv/bin/activate    # Python 3.10 以降
pip install .
kukkiri restore input.mp4
```

- kiyo-v4 での `restore` と `add-mosaic` は動作します。kiyo-ltx と VR には NVIDIA GPU が必要です。
- 2 分の 720p 動画はハイエンドチップで約 2 分かかります。小型チップではさらに遅くなります。
- メモリ使用量は 1080p で約 3 GB、4K で約 9 GB です。`--max-1080p` で減らせます。

### ComfyUI

上流の [ComfyUI-kukkiri](https://github.com/treehog2/ComfyUI-kukkiri) は、Kukkiri Mosaic Restore ノードと
Kukkiri Mosaic Add ノード（インストール済みの kukkiri を実行します）に加え、kiyo-ltx LoRA 単体用の
コアノードワークフローを追加します。上流のプロジェクトであり、このリポジトリでは保守していません。

## モデル

| | kiyo-v4（デフォルト） | kiyo-ltx-v1.2 |
|---|---|---|
| 最適な用途 | 速度 | 大きなモザイクで最も鮮明なディテール |
| GPU メモリ | 6 GB 以上（8 GB 未満では 1080p を超える動画は 1080p で復元） | 8 GB 以上（32 GB 未満では遅くなる） |
| 初回ダウンロード | 約 450 MB | 約 17 GB |
| ハイエンド GPU での速度 | 2 分の 720p 動画を約 20 秒 | 10 秒の 1080p クリップをモデルの読み込み込みで約 45 秒 |

GPU が小さいほど遅くなります。重みは初回利用時にダウンロードされ（[保存場所](docs/weights.md)）、その
マシンでの初回実行時には GPU を準備するために数分余分にかかります。kiyo-ltx は小さなモザイクを kiyo に、
大きなモザイクを Lightricks の LTX-2.5 動画モデル（モザイク復元用にファインチューニング済み）に送ります。
メモリモード、システムメモリ要件、ライセンスについては [docs/kiyo-ltx.md](docs/kiyo-ltx.md) を参照して
ください。以前の `kiyo-ltx-v1.1` と `kiyo-ltx-v1` も引き続き利用できます。

## 使い方

```
kukkiri restore input.mp4 -o restored.mp4
kukkiri restore input.mp4 --model kiyo-ltx-v1.2
kukkiri restore movies/ extra.mkv -o restored/                        # 複数のファイルやフォルダーを順番に処理
kukkiri restore input.mp4 -o section.mp4 --start 37:45 --duration 30  # 一部だけ（mp4 は直前のキーフレームから）
```

`-o` を省略すると、結果は入力ファイルの隣に `<name>.kukkiri-<model>.mp4` として保存されます。復元前に
kukkiri はファイルをサンプリングし、復元するものがない場合（すでに無修正、または処理済み）はスキップします。
バッチ処理では、見送られたファイルや失敗したファイルは報告され、残りは続行されます。フォルダー内の以前の
kukkiri の出力は除外されます。GPU デコーダーが直接読み込めない入力（AVI、WMV、MPEG-TS など）は、先に
MP4 に変換されます。

字幕は保持されます。画像字幕（Blu-ray など）は `.mkv` 出力が必要です：`-o restored.mkv`。

出力は書き込み中でも再生できます（`<name>.part`、完了時に名前変更。アプリでは **視聴** が VLC で開きます）。
ただし、小さい GPU で kiyo-ltx を使う場合は複数パスで復元し、最終パスでのみ動画を書き出すため異なります
（[kiyo-ltx](docs/kiyo-ltx.md) を参照）。

**復元の中断：** アプリでは、すべての復元を中断・再開できます。完了したパーツは動画が終わるまで出力ファイルの
隣の `<output>.kukkiri-job` フォルダーに残ります。**一時停止** で現在の復元を止め、**再開** で続行します。
**停止** で実行を終了し、**開始** で最後に完了したパーツから続行します。**進捗を残して終了** で終了すると、
次回起動時にキューが一時停止状態で戻ります。コマンドライン（NVIDIA GPU）では、15 分以上の動画はパーツに
分けて復元され、中断しても同じコマンドを再実行すると最後に完了したパーツから続行します。小さい GPU で
kiyo-ltx が複数パスで動く場合は、45 分以上の動画が同様に分割されます。ジョブフォルダーは出力先ディスクに
出力サイズの最大約 2 倍の空き容量を必要とします。`--restart` は再開せずに最初からやり直します。小さい GPU の
kiyo-ltx では一時ファイルも必要です：動画 1 時間あたり約 22 GB（`KUKKIRI_SPLIT=1` で約半分、パーツ分割され
遅くなります）。

| オプション | 説明 |
|---|---|
| `--model` | `kiyo-v4`（デフォルト）、`kiyo-ltx-v1.2`、`kiyo-ltx-v1.1`、`kiyo-ltx-v1`、`kiyo-v3` |
| `--sensitivity high` / `low` | `high` は薄いモザイクや小さなモザイクも見つけます（モザイクでない部分に触れることもあります）。`low` は誤検出を減らします |
| `--max-1080p` | 1080p を超えるソース（4K）を 1080p で復元：高速でファイルも小さくなります |
| `--ltx-strength 0.7` | kiyo-ltx：復元トレーニングをどの程度強く適用するか（デフォルト 1.0、推奨範囲 0.7～1.2）。値を下げるほど細部を作り込まず、復元も弱くなります |
| `--keep-fps` | kiyo-ltx：30 fps を超えるソースを元のフレームレートのまま保持します（約 2 倍遅くなります。デフォルトでは 59.94 は 29.97 になります） |
| `--full-frame` | kiyo-ltx：モザイクがどうしても見つからない場合に、画面全体を描き直します（制限事項を参照） |
| `--vr sbs` | サイドバイサイドの 180° VR 動画（[詳細](docs/vr.md)） |
| `--patch` | 小さなパッチファイルも書き出します。`kukkiri apply` でパッチと元動画から復元済み動画を再構築できます（GPU 不要、アルファ版、[詳細](docs/patches.md)） |
| `--codec hevc` | HEVC 出力：同じ画質で約 3 分の 1 小さくなります（デフォルトの `h264` はどこでも再生可能） |
| `--quality smaller` / `higher` | 出力サイズと画質：`same`（デフォルト）は元動画とほぼ同じビットレート、`smaller` は約 0.7 倍（少し柔らかめ）、`higher` は約 1.5 倍 |
| `--gpu 1` | 別の NVIDIA GPU で復元します（`nvidia-smi` の番号順） |
| `--gpus 0,1` / `all` | 1 本の動画を複数の NVIDIA GPU に分割して処理します |
| `--restart` | 中断した復元を再開せず、最初からやり直します |
| `--previews` | 透かし入りの前後比較クリップを最大 3 本書き出します |
| `--skip-check` | 入力が無修正に見えても復元を実行します |
| `kukkiri check` | GPU、ドライバー、ディスク、モデルファイル、ffmpeg を診断します |

## モザイクを追加する

```
kukkiri add-mosaic input.mp4
```

通常モザイクがかけられる領域に、ブロックモザイク（フレームの高さの約 36 分の 1 のブロック、フレームに固定
されたグリッド）を追加し、入力の隣に `<name>.kukkiri-mosaic.mp4`（または `-o` で指定した場所）として保存
します。`--block` でブロックサイズをピクセル単位で指定します。`--sensitivity high` は見逃しを減らします。
字幕は保持されます。必要なのは kiyo-v4 の重みだけです。ベストエフォート方式のため、検出器が数フレームより
長く見逃したフレームは無修正のまま残ります。結果を確認してから利用してください。

## 制限事項

- ピクセル化された顔は認識され、そのまま残されます。kukkiri が顔を復元することはありません。
- 他のツールがすでに滑らかな形へ「無修正化」した内容は復元できません。入力チェックで見送られます。
- 復元されたディテールは、取り戻されたものではなく生成されたものです。
- `--full-frame` は遅く、VRAM の多い GPU が必要なため、通常のモザイク動画ではオフにしてください。
  モザイクのない顔や領域も描き直します。実在の人物を特定しようとして使わないでください。5 秒のクリップで
  ハイエンド GPU でも約 40 秒かかります。
- 再開は最後に完了したパーツから続きます。進行中だったパーツの作業は保持されず、そのパーツは最初から
  やり直しになります。

kukkiri の仕組み：[docs/how-it-works.md](docs/how-it-works.md)。

## ヘルプ

- **復元された領域が不自然・歪んで見える場合（kiyo-ltx）：** kiyo-ltx の強度を下げます（例：0.7。アプリでは
  **詳細設定**、コマンドラインでは `--ltx-strength 0.7`）。値を下げるほど作り出す細部は減りますが、復元は
  弱くなります。
- **モザイクが残る場合（特に薄いものや暗いシーン）：** 検出感度を **高** に設定します（**詳細設定**、または
  `--sensitivity high`）。
- **モデルをダウンロードできない場合（huggingface.co に接続できない）：** ミラーを設定します（例：
  `HF_ENDPOINT=https://hf-mirror.com`。Windows では `setx HF_ENDPOINT https://hf-mirror.com` を実行して
  kukkiri を再起動）。または [Hugging Face](https://huggingface.co/treehog/kukkiri/tree/main) からモデルの
  フォルダーを手動で 1 つのフォルダーにダウンロードし、**重みフォルダー**（`--weights`）として指定します。
- **Windows で kiyo-ltx 使用時に「システムメモリが不足しました」と表示される場合：** 他のプログラムを閉じ、
  ページファイルのサイズを Windows に任せてください。

このフォークの不具合や質問は [Issues](https://github.com/weimeng1978-create/kukkiri/issues) へ。ログ（アプリの
**ログを保存**、または実行時のログファイル）を添えてください。実行ごとに `%LOCALAPPDATA%\kukkiri\logs`
（Windows）または `~/.cache/kukkiri/logs`（直近 30 件）にログが保存されます。GPU、RAM、バージョンなどが
記録されています。kukkiri はログ内のユーザーフォルダー、動画名、そのフォルダーを置換しますが、投稿前に
ログを読み、公開したくない情報があれば削除してください。上流プロジェクトについては
[treehog2/kukkiri](https://github.com/treehog2/kukkiri) を参照してください。

## ライセンス

Copyright (c) 2026 kukkiri authors. コードは GNU General Public License v3.0 only（`LICENSE`）でライセンス
されています。同梱の BasicVSR++ コードは Apache-2.0 ライセンス（`licenses/APACHE-2.0.txt`）を維持しています。
サードパーティのコンポーネントとそのライセンスは `NOTICE.md` に記載されています。モデルの重みも同じ
ライセンスで公開されています。`LICENSE-EXCEPTION.md` は、kukkiri を NVIDIA の CUDA、TensorRT、Video Codec
SDK ライブラリと組み合わせるための追加許可を付与します。kiyo-ltx の重みは GPL ではなく、Lightricks の
LTX-2.x の派生品であり、LTX-2.x Community License に従います（[詳細](docs/kiyo-ltx.md#licence)）。kukkiri の
名称とロゴはライセンスの対象外です。`CONTRIBUTING.md` を参照してください。

## クレジット

kukkiri は上流の作者たちによって **[treehog2/kukkiri](https://github.com/treehog2/kukkiri)** で制作・維持されて
います。このリポジトリは上流 0.19.3（コミット `3ce5555`）を基にしたフォークであり、復元パイプライン、モデル、
ドキュメント、スクリーンショットはそのプロジェクトによるものです。元の成果はすべて上流の作者と
コントリビューターに帰属します。上流も独自のインストーラー、ソース、サポート窓口を公開しています。このフォーク
で公開しているビルドは、このリポジトリのリリースのみです。

## 謝辞

- [treehog2/kukkiri](https://github.com/treehog2/kukkiri)：このフォークの基になった上流プロジェクト
- [Lada](https://github.com/ladaapp/lada)：オープンなモザイク復元で何ができるかを示したこと
- [BasicVSR++](https://arxiv.org/abs/2104.13371)（Chan ら、CVPR 2022）、OpenMMLab の
  [MMagic](https://github.com/open-mmlab/mmagic) 経由：復元ネットワーク
- Roboflow の [RF-DETR](https://github.com/roboflow/rf-detr)：検出器
- Lightricks の [LTX-2](https://github.com/Lightricks/LTX-2)：kiyo-ltx を支える動画拡散モデル
- テストに協力してくれた secretsecret に感謝
