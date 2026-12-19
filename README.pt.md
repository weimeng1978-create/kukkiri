[English](README.md) · [日本語](README.ja.md) · [Español](README.es.md) · **Português** · [한국어](README.ko.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

<img src="docs/media/logo.png" width="96" alt="kukkiri logo">

# kukkiri

Restaura vídeos censurados com mosaico. O kukkiri encontra as zonas pixelizadas em cada fotograma, acompanha-as ao
longo da cena e reconstrói o que está por baixo; depois escreve o resultado no vídeo original com o seu som. Processa
o vídeo em streaming, por isso um filme de duas horas não precisa de mais memória do que um clipe de dois minutos.

Também funciona ao contrário: [`kukkiri add-mosaic`](#adicionar-mosaicos) adiciona um mosaico de blocos sobre as zonas
que costumam ser censuradas.

> **Fork da comunidade — versão 1.3.0 para Windows x64 NVIDIA.** Este repositório baseia-se no
> [kukkiri](https://github.com/treehog2/kukkiri) original (0.19.3) e acrescenta processamento retomável na app, mais
> idiomas da interface e outras melhorias. Todo o crédito original pertence aos autores originais; consulte
> [Créditos](#créditos).

[![Pré-visualização do vídeo de demonstração: um vídeo pixelizado a ser restaurado](docs/media/mosaic_restore.webp)](docs/media/mosaic_restore.mp4)

*Vídeo de demonstração: clique na pré-visualização para reproduzir [`mosaic_restore.mp4`](docs/media/mosaic_restore.mp4)
(3 segundos).*

## Novidades da versão 1.3.0

**Pause, pare ou saia a meio do processo — e retome onde ficou.** O seu progresso já não se perde quando um restauro
é interrompido:

- **Pausa** suspende temporariamente o restauro atual; carregue em **Retomar** para continuar de imediato.
- **Parar** termina a execução atual e guarda as partes já concluídas. Carregue novamente em **Iniciar** (agora ou
  mais tarde) para continuar a partir da última parte concluída em vez de começar de novo.
- **Feche a app enquanto restaura** e escolha **Manter o progresso e sair**. Da próxima vez que abrir o kukkiri, os
  vídeos na fila continuam lá e o interrompido aparece marcado como
  **Em pausa: carregue em Iniciar para continuar**.
- O progresso é guardado em `<output>.kukkiri-job` nos limites de cada parte (as partes duram cerca de 3 minutos;
  10 minutos quando o kiyo-ltx funciona por passagens), pelo que ao retomar continua a partir da última parte
  concluída. Um clipe mais curto do que uma parte não tem ponto de controlo anterior e essa parte recomeça.

Também nesta versão:

- **Encerramento mais limpo no Windows.** Parar ou fechar um restauro também termina os processos do ffmpeg e dos
  trabalhadores de partes que iniciou, para que nenhum processo solto continue em execução ou bloqueie os ficheiros
  de saída.
- **Mais idiomas na interface.** 日本語, Español e Português (Portugal) estão disponíveis juntamente com English,
  한국어, 简体中文 e 繁體中文.
- **Pontos de controlo lada-ltx.** O kiyo-ltx pode carregar pontos de controlo `lada-ltx` com pesos de transformador
  ConvRot int8.
- **Sem verificações de atualizações nem anúncios online.** Esta compilação não contacta o GitHub nem o Hugging Face
  para notificações de atualização ao arrancar.

## Requisitos

- **Para a versão Windows:** Windows 10 ou 11 (64 bits), uma GPU NVIDIA GTX série 16 / RTX série 20 ou mais recente
  (capacidade de cálculo 7.5 ou superior) com pelo menos 6 GB de memória, e o controlador NVIDIA 580 ou mais recente.
- **Espaço em disco:** cerca de 15 GB para a app extraída, mais os modelos (cerca de 450 MB para o kiyo-v4 ou cerca
  de 17 GB para o kiyo-ltx), os seus resultados e os ficheiros temporários de trabalho (até cerca do dobro do tamanho
  do resultado no respetivo disco).
- **Instalação a partir do código-fonte (Linux / macOS):** Python 3.10 ou mais recente e `ffmpeg` no `PATH`; o
  kiyo-ltx precisa de uma GPU NVIDIA da classe indicada acima. No Windows, use a versão publicada em vez do pip: uma
  instalação com pip precisa do índice de pacotes da NVIDIA, compilações CUDA 13 do PyTorch, ffmpeg no `PATH` e o
  runtime CUDA 12 ao lado do PyNvVideoCodec, tudo o que a versão publicada já inclui.

## Instalação

### Windows (64 bits, NVIDIA)

A versão publicada é uma pasta portátil pronta a usar. Não precisa de instalador nem de configurar Python ou ffmpeg
em separado.

1. Abra a [versão v1.3.0](https://github.com/weimeng1978-create/kukkiri/releases/tag/v1.3.0) e transfira os nove
   ficheiros para **uma única pasta**:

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

   O download ocupa cerca de 18,6 GB (17,3 GiB) no total. Todas as partes são necessárias e têm de ficar juntas na
   mesma pasta. O `SHA256SUMS.txt`, com as somas de verificação SHA-256 dos nove ficheiros, é anexado na mesma
   versão.

2. Extraia `kukkiri_x64_nvidia_1.3.0.zip` com [7-Zip](https://www.7-zip.org/) ou WinRAR. Mantenha os ficheiros
   `.z01`–`.z08` na pasta durante a extração; o extrator integrado do Windows não consegue juntar ficheiros
   divididos. Por exemplo, escolha **Extrair para "kukkiri_x64_nvidia_1.3.0\\"**.
3. Abra a pasta `kukkiri` extraída e execute `kukkiri.exe`. Ao lado existe uma subpasta `kukkiri` que contém a app,
   o Python, o ffmpeg e os restantes ficheiros; mantenha-os juntos e não execute diretamente os ficheiros da
   subpasta.
4. Não são necessários privilégios de administrador. Se o Windows SmartScreen mostrar um aviso para o novo iniciador,
   clique em **Mais informações** e depois em **Executar mesmo assim**.

Na primeira utilização, a app pergunta antes de transferir os pesos do modelo; consulte [Modelos](#modelos). O guia
opcional do Windows com capturas de ecrã e dicas é [docs/windows.md](docs/windows.md) (herdado do projeto original;
veja a nota no início sobre as capturas do instalador).

Para usar a linha de comandos a partir da versão extraída:

```
kukkiri\kukkiri\kukkiri.cmd restore "D:\Videos\input.mp4"
```

Execute-o a partir da pasta extraída que contém `kukkiri.exe` ou indique o caminho completo para `kukkiri.cmd`.

### Linux (a partir do código-fonte)

```
git clone https://github.com/weimeng1978-create/kukkiri && cd kukkiri
./install.sh            # acrescente --gui para a app de ambiente de trabalho
```

Ou compile o Dockerfile incluído (NVIDIA Container Toolkit e controlador 580 ou mais recente):

```
docker build -t kukkiri .
docker run --rm --gpus all -v "$PWD:/data" -v "$PWD/weights:/weights" -e KUKKIRI_LOG_DIR=/data/logs \
    kukkiri restore /data/input.mp4 -o /data/restored.mp4 --weights /weights
```

Detalhes, a app de ambiente de trabalho, várias GPUs e definições de memória: [Guia do Linux](docs/linux.md).

### Mac (Apple Silicon, experimental)

```
brew install ffmpeg
git clone https://github.com/weimeng1978-create/kukkiri && cd kukkiri
python3 -m venv .venv && source .venv/bin/activate    # Python 3.10 ou mais recente
pip install .
kukkiri restore input.mp4
```

- `restore` com kiyo-v4 e `add-mosaic` funcionam; o kiyo-ltx e o VR precisam de uma GPU NVIDIA.
- Um vídeo de 2 minutos em 720p demora cerca de 2 minutos num chip de topo; chips mais pequenos serão mais lentos.
- Usa cerca de 3 GB de memória a 1080p e 9 GB a 4K; `--max-1080p` reduz esse valor.

### ComfyUI

O projeto original [ComfyUI-kukkiri](https://github.com/treehog2/ComfyUI-kukkiri) acrescenta os nós Kukkiri Mosaic
Restore e Kukkiri Mosaic Add (executam um kukkiri instalado), além de um fluxo de trabalho com nós principais para o
LoRA do kiyo-ltx isoladamente. É um projeto original e não é mantido neste repositório.

## Modelos

| | kiyo-v4 (predefinido) | kiyo-ltx-v1.2 |
|---|---|---|
| Melhor para | velocidade | o detalhe mais nítido em mosaicos grandes |
| Memória da GPU | 6 GB ou mais (vídeos acima de 1080p são restaurados a 1080p abaixo de 8 GB) | 8 GB ou mais (mais lento abaixo de 32 GB) |
| Transferência na primeira utilização | cerca de 450 MB | cerca de 17 GB |
| Velocidade numa GPU de topo | um vídeo de 2 minutos em 720p em cerca de 20 segundos | um clipe de 10 segundos em 1080p em cerca de 45 segundos, incluindo o carregamento do modelo |

GPUs mais pequenas são mais lentas. Os pesos são transferidos na primeira utilização ([onde ficam guardados](docs/weights.md)),
e a primeira execução num computador demora mais alguns minutos a preparar a GPU. O kiyo-ltx envia os mosaicos pequenos
para o kiyo e os maiores para o modelo de vídeo LTX-2.5 da Lightricks, afinado para restaurar mosaicos; os modos de
memória, os requisitos de memória do sistema e a licença estão em [docs/kiyo-ltx.md](docs/kiyo-ltx.md). As versões
anteriores `kiyo-ltx-v1.1` e `kiyo-ltx-v1` continuam disponíveis.

## Utilização

```
kukkiri restore input.mp4 -o restored.mp4
kukkiri restore input.mp4 --model kiyo-ltx-v1.2
kukkiri restore movies/ extra.mkv -o restored/                        # vários ficheiros e pastas, um após outro
kukkiri restore input.mp4 -o section.mp4 --start 37:45 --duration 30  # só uma parte (mp4: desde o fotograma-chave anterior)
```

Sem `-o`, o resultado é guardado ao lado do ficheiro de entrada como `<name>.kukkiri-<model>.mp4`. Antes de restaurar,
o kukkiri testa uma amostra do ficheiro e ignora-o quando não há nada para restaurar (já está sem censura ou já foi
processado). Num lote, um ficheiro recusado ou que falhe é comunicado e os restantes continuam; os resultados
anteriores do kukkiri nessas pastas são deixados de fora. Entradas que o descodificador da GPU não consegue ler
diretamente (AVI, WMV, MPEG-TS, ...) são primeiro convertidas para MP4.

As legendas são mantidas. As legendas de imagem (por exemplo, Blu-ray) precisam de uma saída `.mkv`:
`-o restored.mkv`.

O resultado pode ser reproduzido enquanto está a ser escrito (`<name>.part`, renomeado no fim; na app, **Ver** abre-o
no VLC, exceto com o kiyo-ltx em GPUs mais pequenas, em que restaura por passagens e só escreve o vídeo na última;
consulte [kiyo-ltx](docs/kiyo-ltx.md)).

**Interromper um restauro:** na app, todos os restauros podem ser retomados. As partes concluídas ficam numa pasta
`<output>.kukkiri-job` ao lado do resultado até o vídeo terminar. **Pausa** suspende o restauro atual e **Retomar**
continua; **Parar** termina a execução e **Iniciar** continua a partir da última parte concluída; sair com **Manter o
progresso e sair** traz a fila de volta, em pausa, no arranque seguinte. Na linha de comandos (GPU NVIDIA), um vídeo
de 15 minutos ou mais é restaurado por partes e, se for interrompido, o mesmo comando continua a partir da última parte
concluída; em GPUs mais pequenas, o kiyo-ltx por passagens divide da mesma forma vídeos de 45 minutos ou mais. A pasta
de trabalho precisa de até cerca do dobro do tamanho do resultado no disco de saída, e `--restart` recomeça um restauro
interrompido em vez de o retomar. Em GPUs mais pequenas, o kiyo-ltx também precisa de ficheiros temporários: cerca de
22 GB por hora de vídeo (`KUKKIRI_SPLIT=1`: cerca de metade, por partes, mais lento).

| Opção | |
|---|---|
| `--model` | `kiyo-v4` (predefinido), `kiyo-ltx-v1.2`, `kiyo-ltx-v1.1`, `kiyo-ltx-v1` ou `kiyo-v3` |
| `--sensitivity high` / `low` | `high` também encontra mosaicos ténues ou pequenos (e pode tocar em zonas que não são mosaicos), `low` produz menos falsos positivos |
| `--max-1080p` | restaura fontes acima de 1080p (4K) a 1080p: mais rápido e ficheiros mais pequenos |
| `--ltx-strength 0.7` | kiyo-ltx: com que força aplica o seu treino de restauro (predefinição 1.0; recomenda-se 0.7 a 1.2). Valores mais baixos inventam menos detalhe mas restauram com menos firmeza |
| `--keep-fps` | kiyo-ltx: mantém fontes acima de 30 fps à taxa completa (cerca do dobro do tempo; por predefinição 59,94 passa a 29,97) |
| `--full-frame` | kiyo-ltx: redesenha a imagem inteira, para mosaicos que não são encontrados de outra forma (ver Limitações) |
| `--vr sbs` | vídeo VR 180° lado a lado ([detalhes](docs/vr.md)) |
| `--patch` | escreve também um pequeno ficheiro de patch; `kukkiri apply` reconstrói o vídeo restaurado a partir dele e do original, sem GPU (alfa, [detalhes](docs/patches.md)) |
| `--codec hevc` | saída HEVC: cerca de um terço mais pequena com a mesma qualidade (`h264`, a predefinição, reproduz-se em todo o lado) |
| `--quality smaller` / `higher` | Tamanho e qualidade da saída: `same` (a predefinição) fica próximo do bitrate da fonte, `smaller` cerca de 0,7x (um pouco mais suave), `higher` cerca de 1,5x |
| `--gpu 1` | restaura noutra GPU NVIDIA (numeradas como o `nvidia-smi` as lista) |
| `--gpus 0,1` / `all` | divide cada vídeo por várias GPUs NVIDIA |
| `--restart` | recomeça um restauro interrompido em vez de o retomar |
| `--previews` | escreve também até três clipes de antes/depois com marca de água |
| `--skip-check` | restaura mesmo que a entrada pareça não censurada |
| `kukkiri check` | testa a GPU, o controlador, o disco, os ficheiros dos modelos e o ffmpeg |

## Adicionar mosaicos

```
kukkiri add-mosaic input.mp4
```

Adiciona um mosaico de blocos (blocos de cerca de 1/36 da altura do fotograma, numa grelha fixa ao fotograma) sobre
as zonas que normalmente são censuradas, guardado ao lado da entrada como `<name>.kukkiri-mosaic.mp4` (ou em `-o`).
`--block` define o tamanho do bloco em píxeis; `--sensitivity high` falha menos. As legendas são mantidas. Só precisa
dos pesos do kiyo-v4. É feito da melhor forma possível: um fotograma que o detetor não encontra durante mais do que
alguns fotogramas fica sem censura, por isso verifique o resultado antes de confiar nele.

## Limitações

- Os rostos pixelizados são reconhecidos e deixados como estão; o kukkiri nunca os restaura.
- Conteúdo que outra ferramenta já "descensurou" para formas suaves não pode ser recuperado; a verificação da entrada
  recusa-o.
- O detalhe restaurado é gerado, não recuperado.
- `--full-frame` é lento e precisa de uma GPU com muita VRAM, por isso deixe-o desligado para vídeos censurados normais.
  Também redesenha rostos e zonas sem mosaico: não o use para tentar identificar pessoas reais. Um clipe de 5 segundos
  demora cerca de 40 segundos numa GPU de topo.
- Retomar continua a partir da última parte concluída. O trabalho feito numa parte que ainda estava em curso não é
  guardado; essa parte recomeça.

Como funciona o kukkiri: [docs/how-it-works.md](docs/how-it-works.md).

## Ajuda

- **Zonas restauradas com aspeto estranho ou deformado (kiyo-ltx):** baixe a intensidade do kiyo-ltx, por exemplo para
  0.7 (**Avançado** na app, `--ltx-strength 0.7` na linha de comandos). Valores mais baixos inventam menos detalhe mas
  restauram com menos firmeza.
- **Fica algum mosaico, muitas vezes ténue ou em cenas escuras:** coloque a sensibilidade de deteção em **Alta**
  (**Avançado**, ou `--sensitivity high`).
- **Os modelos não são transferidos (sem acesso a huggingface.co):** defina um espelho, por exemplo
  `HF_ENDPOINT=https://hf-mirror.com` (Windows: `setx HF_ENDPOINT https://hf-mirror.com`, depois reinicie o kukkiri),
  ou transfira manualmente a pasta do modelo a partir do
  [Hugging Face](https://huggingface.co/treehog/kukkiri/tree/main) para uma pasta e use-a como **Pasta de pesos**
  (`--weights`).
- **Windows, "ficou sem memória do sistema" com o kiyo-ltx:** feche outros programas e deixe o Windows gerir o tamanho
  do ficheiro de paginação.

Erros e perguntas sobre este fork: [Issues](https://github.com/weimeng1978-create/kukkiri/issues). Inclua o registo
(o **Guardar registo** da app ou o ficheiro de registo da execução). Cada execução guarda um em
`%LOCALAPPDATA%\kukkiri\logs` (Windows) ou `~/.cache/kukkiri/logs` (os últimos 30). Indica a sua GPU, RAM e versões. O
kukkiri substitui a sua pasta de utilizador, os nomes dos vídeos e as respetivas pastas, mas leia o registo antes de o
publicar e remova o que preferir manter privado. Para o projeto original, consulte
[treehog2/kukkiri](https://github.com/treehog2/kukkiri).

## Licença

Copyright (c) 2026 kukkiri authors. O código está licenciado ao abrigo da GNU General Public License v3.0 only
(`LICENSE`); o código do BasicVSR++ incluído mantém a licença Apache-2.0 (`licenses/APACHE-2.0.txt`). Os componentes de
terceiros e as respetivas licenças estão listados em `NOTICE.md`. Os pesos dos modelos são publicados ao abrigo da mesma
licença. O `LICENSE-EXCEPTION.md` concede uma permissão adicional para combinar o kukkiri com as bibliotecas CUDA,
TensorRT e Video Codec SDK da NVIDIA. Os pesos do kiyo-ltx não são GPL: derivam do LTX-2.x da Lightricks, ao abrigo da
licença comunitária LTX-2.x ([detalhes](docs/kiyo-ltx.md#licence)). O nome e o logótipo do kukkiri não estão abrangidos
pela licença; consulte o `CONTRIBUTING.md`.

## Créditos

O kukkiri foi criado e é mantido pelos autores originais em
**[treehog2/kukkiri](https://github.com/treehog2/kukkiri)**. Este repositório é um fork baseado na versão original
0.19.3 (commit `3ce5555`): o processo de restauro, os modelos, a documentação e as capturas de ecrã vêm desse projeto.
Todo o crédito original pertence aos autores e colaboradores originais. O projeto original também publica os seus
próprios instaladores, código-fonte e canais de suporte; a única compilação publicada por este fork é a versão deste
repositório.

## Agradecimentos

- [treehog2/kukkiri](https://github.com/treehog2/kukkiri), o projeto original em que este fork se baseia
- [Lada](https://github.com/ladaapp/lada), por mostrar o que o restauro aberto de mosaicos pode fazer
- [BasicVSR++](https://arxiv.org/abs/2104.13371) (Chan et al., CVPR 2022), através do
  [MMagic](https://github.com/open-mmlab/mmagic) da OpenMMLab: a rede de restauro
- [RF-DETR](https://github.com/roboflow/rf-detr) da Roboflow: o detetor
- [LTX-2](https://github.com/Lightricks/LTX-2) da Lightricks: o modelo de difusão de vídeo por trás do kiyo-ltx
- Um agradecimento especial aos testadores: secretsecret
