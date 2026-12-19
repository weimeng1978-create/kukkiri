[English](README.md) · [日本語](README.ja.md) · **Español** · [Português](README.pt.md) · [한국어](README.ko.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md)

<img src="docs/media/logo.png" width="96" alt="kukkiri logo">

# kukkiri

Restaura vídeo censurado con mosaico. kukkiri encuentra las zonas pixeladas en cada fotograma, las sigue a lo largo
de la escena y reconstruye lo que hay debajo; después escribe el resultado en el vídeo original con su sonido.
Procesa el vídeo en streaming, así que una película de dos horas no necesita más memoria que un clip de dos minutos.

También funciona al revés: [`kukkiri add-mosaic`](#añadir-mosaicos) añade un mosaico de bloques sobre las zonas que
suelen censurarse.

> **Fork comunitario — versión 1.3.0 para Windows x64 NVIDIA.** Este repositorio se basa en el
> [kukkiri](https://github.com/treehog2/kukkiri) original (0.19.3) y añade procesamiento reanudable en la app, más
> idiomas de interfaz y otras mejoras. Todo el crédito original corresponde a los autores originales; consulta
> [Créditos](#créditos).

[![Vista previa del vídeo de demostración: un vídeo pixelado que se restaura](docs/media/mosaic_restore.webp)](docs/media/mosaic_restore.mp4)

*Vídeo de demostración: haz clic en la vista previa para reproducir [`mosaic_restore.mp4`](docs/media/mosaic_restore.mp4)
(3 segundos).*

## Novedades de la versión 1.3.0

**Pausa, detén o sal del programa a mitad de camino y retoma donde lo dejaste.** Tu progreso ya no se pierde cuando
se interrumpe una restauración:

- **Pausar** suspende temporalmente la restauración actual; haz clic en **Reanudar** para continuar de inmediato.
- **Detener** termina la ejecución actual y conserva las partes ya completadas. Vuelve a pulsar **Iniciar** (ahora o
  más tarde) para continuar desde la última parte completada en lugar de empezar de cero.
- **Cierra la app mientras restaura** y elige **Conservar el progreso y salir**. La próxima vez que abras kukkiri,
  tus vídeos en cola seguirán ahí y el interrumpido aparecerá marcado como
  **En pausa: pulsa Iniciar para continuar**.
- El progreso se guarda en `<output>.kukkiri-job` al final de cada parte (las partes duran unos 3 minutos;
  10 minutos cuando kiyo-ltx funciona por pasadas), así que al reanudar se continúa desde la última parte completada.
  Un clip más corto que una parte no tiene punto de control anterior y vuelve a empezar esa parte.

También en esta versión:

- **Apagado más limpio en Windows.** Detener o cerrar una restauración también finaliza los procesos de ffmpeg y de
  los trabajadores de partes que inició, de modo que ningún proceso suelto sigue ejecutándose ni bloqueando los
  archivos de salida.
- **Más idiomas de interfaz.** 日本語, Español y Português (Portugal) están disponibles junto con English, 한국어,
  简体中文 y 繁體中文.
- **Puntos de control lada-ltx.** kiyo-ltx puede cargar puntos de control `lada-ltx` con pesos de transformador
  ConvRot int8.
- **Sin comprobaciones de actualizaciones ni anuncios en línea.** Esta compilación no se conecta a GitHub ni a
  Hugging Face para notificaciones de actualización al iniciarse.

## Requisitos

- **Para la versión de Windows:** Windows 10 u 11 (64 bits), una GPU NVIDIA GTX serie 16 / RTX serie 20 o más reciente
  (capacidad de cálculo 7.5 o superior) con al menos 6 GB de memoria, y el controlador NVIDIA 580 o posterior.
- **Espacio en disco:** unos 15 GB para la app descomprimida, más los modelos (unos 450 MB para kiyo-v4 o unos 17 GB
  para kiyo-ltx), tus resultados y los archivos temporales del trabajo (hasta aproximadamente el doble del tamaño de
  la salida en su disco).
- **Instalación desde el código fuente (Linux / macOS):** Python 3.10 o posterior y `ffmpeg` en el `PATH`; kiyo-ltx
  necesita una GPU NVIDIA de la clase indicada arriba. En Windows, usa la versión publicada en lugar de pip: una
  instalación con pip necesita el índice de paquetes de NVIDIA, compilaciones CUDA 13 de PyTorch, ffmpeg en el
  `PATH` y el runtime de CUDA 12 junto a PyNvVideoCodec, todo lo cual ya incluye la versión publicada.

## Instalación

### Windows (64 bits, NVIDIA)

La versión publicada es una carpeta portátil lista para usar. No necesita instalador ni configurar Python o ffmpeg
por separado.

1. Abre la [versión v1.3.0](https://github.com/weimeng1978-create/kukkiri/releases/tag/v1.3.0) y descarga los nueve
   archivos en **una sola carpeta**:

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

   La descarga ocupa unos 18,6 GB (17,3 GiB) en total. Hacen falta todas las partes y deben permanecer juntas en la
   misma carpeta. `SHA256SUMS.txt`, con las sumas de comprobación SHA-256 de los nueve archivos, se adjunta en la
   misma versión.

2. Descomprime `kukkiri_x64_nvidia_1.3.0.zip` con [7-Zip](https://www.7-zip.org/) o WinRAR. Mantén los archivos
   `.z01`–`.z08` en la carpeta durante la descompresión; el descompresor integrado de Windows no puede unir archivos
   divididos. Por ejemplo, elige **Extraer a "kukkiri_x64_nvidia_1.3.0\\"**.
3. Abre la carpeta `kukkiri` extraída y ejecuta `kukkiri.exe`. Junto a él hay una subcarpeta `kukkiri` que contiene
   la app, Python, ffmpeg y sus demás archivos; mantenlos juntos y no ejecutes directamente los archivos de la
   subcarpeta.
4. No se necesitan permisos de administrador. Si Windows SmartScreen muestra una advertencia para el nuevo iniciador,
   haz clic en **Más información** y luego en **Ejecutar de todas formas**.

En el primer uso, la app pregunta antes de descargar los pesos del modelo; consulta [Modelos](#modelos). La guía
opcional de Windows con capturas de pantalla y consejos es [docs/windows.md](docs/windows.md) (heredada del proyecto
original; consulta la nota del principio sobre las capturas del instalador).

Para usar la línea de comandos desde la versión extraída:

```
kukkiri\kukkiri\kukkiri.cmd restore "D:\Videos\input.mp4"
```

Ejecútalo desde la carpeta extraída que contiene `kukkiri.exe` o indica la ruta completa a `kukkiri.cmd`.

### Linux (desde el código fuente)

```
git clone https://github.com/weimeng1978-create/kukkiri && cd kukkiri
./install.sh            # añade --gui para la app de escritorio
```

O compila el Dockerfile incluido (NVIDIA Container Toolkit y controlador 580 o posterior):

```
docker build -t kukkiri .
docker run --rm --gpus all -v "$PWD:/data" -v "$PWD/weights:/weights" -e KUKKIRI_LOG_DIR=/data/logs \
    kukkiri restore /data/input.mp4 -o /data/restored.mp4 --weights /weights
```

Detalles, la app de escritorio, varias GPU y ajustes de memoria: [Guía de Linux](docs/linux.md).

### Mac (Apple Silicon, experimental)

```
brew install ffmpeg
git clone https://github.com/weimeng1978-create/kukkiri && cd kukkiri
python3 -m venv .venv && source .venv/bin/activate    # Python 3.10 o posterior
pip install .
kukkiri restore input.mp4
```

- `restore` con kiyo-v4 y `add-mosaic` funcionan; kiyo-ltx y VR necesitan una GPU NVIDIA.
- Un vídeo de 2 minutos en 720p tarda unos 2 minutos en un chip de gama alta; los chips más pequeños serán más lentos.
- Usa unos 3 GB de memoria a 1080p y 9 GB a 4K; `--max-1080p` reduce esa cifra.

### ComfyUI

El proyecto original [ComfyUI-kukkiri](https://github.com/treehog2/ComfyUI-kukkiri) añade los nodos Kukkiri Mosaic
Restore y Kukkiri Mosaic Add (ejecutan un kukkiri instalado), además de un flujo de trabajo con nodos principales para
el LoRA de kiyo-ltx por separado. Es un proyecto original y no se mantiene en este repositorio.

## Modelos

| | kiyo-v4 (predeterminado) | kiyo-ltx-v1.2 |
|---|---|---|
| Mejor para | velocidad | el detalle más nítido en mosaicos grandes |
| Memoria de GPU | 6 GB o más (los vídeos de más de 1080p se restauran a 1080p por debajo de 8 GB) | 8 GB o más (más lento por debajo de 32 GB) |
| Descarga en el primer uso | unos 450 MB | unos 17 GB |
| Velocidad en una GPU de gama alta | un vídeo de 2 minutos en 720p en unos 20 segundos | un clip de 10 segundos en 1080p en unos 45 segundos, incluida la carga del modelo |

Las GPU más pequeñas son más lentas. Los pesos se descargan en el primer uso ([dónde se guardan](docs/weights.md)), y
la primera ejecución en un equipo tarda unos minutos extra en preparar la GPU. kiyo-ltx envía los mosaicos pequeños a
kiyo y los grandes al modelo de vídeo LTX-2.5 de Lightricks, ajustado para restaurar mosaicos; sus modos de memoria,
requisitos de memoria del sistema y licencia están en [docs/kiyo-ltx.md](docs/kiyo-ltx.md). Las versiones anteriores
`kiyo-ltx-v1.1` y `kiyo-ltx-v1` siguen disponibles.

## Uso

```
kukkiri restore input.mp4 -o restored.mp4
kukkiri restore input.mp4 --model kiyo-ltx-v1.2
kukkiri restore movies/ extra.mkv -o restored/                        # varios archivos y carpetas, uno tras otro
kukkiri restore input.mp4 -o section.mp4 --start 37:45 --duration 30  # solo una parte (mp4: desde el fotograma clave anterior)
```

Sin `-o`, el resultado se guarda junto al archivo de entrada como `<name>.kukkiri-<model>.mp4`. Antes de restaurar,
kukkiri muestrea el archivo y lo omite si no hay nada que restaurar (ya está sin censura o ya se procesó). En un lote,
un archivo que se rechaza o falla se notifica y el resto continúa; los resultados anteriores de kukkiri en esas
carpetas se dejan fuera. Las entradas que el decodificador de la GPU no puede leer directamente (AVI, WMV, MPEG-TS,
...) se convierten primero a MP4.

Los subtítulos se conservan. Los subtítulos de imagen (p. ej., Blu-ray) necesitan una salida `.mkv`:
`-o restored.mkv`.

La salida se puede reproducir mientras se escribe (`<name>.part`, renombrado al terminar; en la app, **Ver** lo abre
en VLC, excepto con kiyo-ltx en GPU más pequeñas, donde restaura por pasadas y escribe el vídeo solo en la última;
consulta [kiyo-ltx](docs/kiyo-ltx.md)).

**Interrumpir una restauración:** en la app, todas las restauraciones se pueden reanudar. Las partes terminadas
permanecen en una carpeta `<output>.kukkiri-job` junto a la salida hasta que el vídeo termina. **Pausar** suspende la
restauración actual y **Reanudar** continúa; **Detener** termina la ejecución e **Iniciar** sigue desde la última parte
completada; salir con **Conservar el progreso y salir** recupera la cola, en pausa, en el siguiente arranque. En la
línea de comandos (GPU NVIDIA), un vídeo de 15 minutos o más se restaura por partes y, si se interrumpe, el mismo
comando continúa desde la última parte terminada; en GPU más pequeñas, kiyo-ltx por pasadas divide igualmente los
vídeos de 45 minutos o más. La carpeta de trabajo necesita hasta aproximadamente el doble del tamaño de la salida en
el disco de salida, y `--restart` empieza de nuevo una restauración interrumpida en lugar de reanudarla. En GPU más
pequeñas, kiyo-ltx también necesita archivos temporales: unos 22 GB por hora de vídeo (`KUKKIRI_SPLIT=1`:
aproximadamente la mitad, por partes, más lento).

| Opción | |
|---|---|
| `--model` | `kiyo-v4` (predeterminado), `kiyo-ltx-v1.2`, `kiyo-ltx-v1.1`, `kiyo-ltx-v1` o `kiyo-v3` |
| `--sensitivity high` / `low` | `high` también encuentra mosaicos tenues o pequeños (y puede tocar zonas que no son mosaicos); `low` produce menos falsos positivos |
| `--max-1080p` | restaura fuentes de más de 1080p (4K) a 1080p: más rápido y archivos más pequeños |
| `--ltx-strength 0.7` | kiyo-ltx: con qué fuerza se aplica su entrenamiento de restauración (predeterminado 1.0; se recomienda 0.7 a 1.2). Un valor menor inventa menos detalle pero restaura con menos firmeza |
| `--keep-fps` | kiyo-ltx: conserva las fuentes de más de 30 fps a su velocidad completa (aproximadamente el doble de lento; por defecto 59,94 pasa a 29,97) |
| `--full-frame` | kiyo-ltx: redibuja toda la imagen, para mosaicos que no se encuentran de otra forma (ver Limitaciones) |
| `--vr sbs` | vídeo VR 180° lado a lado ([detalles](docs/vr.md)) |
| `--patch` | escribe además un pequeño archivo de parche; `kukkiri apply` reconstruye el vídeo restaurado a partir de él y del original, sin GPU (alfa, [detalles](docs/patches.md)) |
| `--codec hevc` | salida HEVC: alrededor de un tercio más pequeña a la misma calidad (`h264`, el predeterminado, se reproduce en todas partes) |
| `--quality smaller` / `higher` | Tamaño y calidad de salida: `same` (predeterminado) es aproximadamente el bitrate de la fuente, `smaller` alrededor de 0,7x (algo más suave), `higher` alrededor de 1,5x |
| `--gpu 1` | restaura en otra GPU NVIDIA (numeradas como las muestra `nvidia-smi`) |
| `--gpus 0,1` / `all` | reparte cada vídeo entre varias GPU NVIDIA |
| `--restart` | empieza de nuevo una restauración interrumpida en lugar de reanudarla |
| `--previews` | escribe también hasta tres clips de antes/después con marca de agua |
| `--skip-check` | restaura aunque la entrada parezca no censurada |
| `kukkiri check` | comprueba la GPU, el controlador, el disco, los archivos del modelo y ffmpeg |

## Añadir mosaicos

```
kukkiri add-mosaic input.mp4
```

Añade un mosaico de bloques (bloques de aproximadamente 1/36 de la altura del fotograma, en una cuadrícula fija al
fotograma) sobre las zonas que normalmente se censuran, y lo guarda junto a la entrada como
`<name>.kukkiri-mosaic.mp4` (o en `-o`). `--block` fija el tamaño del bloque en píxeles; `--sensitivity high` falla
menos. Los subtítulos se conservan. Solo necesita los pesos de kiyo-v4. Es un proceso de mejor esfuerzo: un fotograma
que el detector no encuentra durante más de unos pocos fotogramas se queda sin censura, así que revisa el resultado
antes de fiarte de él.

## Limitaciones

- Las caras pixeladas se reconocen y se dejan tal como están; kukkiri nunca las restaura.
- El contenido que otra herramienta ya ha "descensurado" convirtiéndolo en formas suaves no se puede recuperar; la
  comprobación de entrada lo rechaza.
- El detalle restaurado es generado, no recuperado.
- `--full-frame` es lento y necesita una GPU con mucha VRAM, así que déjalo desactivado para vídeo censurado normal.
  También redibuja caras y zonas sin mosaico: no lo uses para intentar identificar a personas reales. Un clip de
  5 segundos tarda unos 40 segundos en una GPU de gama alta.
- Reanudar continúa desde la última parte completada. El trabajo hecho en una parte que aún estaba en curso no se
  conserva; esa parte vuelve a empezar.

Cómo funciona kukkiri: [docs/how-it-works.md](docs/how-it-works.md).

## Ayuda

- **Las zonas restauradas se ven raras o deformes (kiyo-ltx):** reduce la intensidad de kiyo-ltx, por ejemplo a 0.7
  (**Avanzado** en la app, `--ltx-strength 0.7` en la línea de comandos). Los valores más bajos inventan menos detalle
  pero restauran con menos firmeza.
- **Queda algo de mosaico, a menudo tenue o en escenas oscuras:** pon la sensibilidad de detección en **Alta**
  (**Avanzado**, o `--sensitivity high`).
- **Los modelos no se descargan (sin acceso a huggingface.co):** configura un espejo, p. ej.
  `HF_ENDPOINT=https://hf-mirror.com` (Windows: `setx HF_ENDPOINT https://hf-mirror.com`, luego reinicia kukkiri), o
  descarga a mano la carpeta del modelo desde
  [Hugging Face](https://huggingface.co/treehog/kukkiri/tree/main) en una carpeta y úsala como **Carpeta de pesos**
  (`--weights`).
- **Windows, "se agotó la memoria del sistema" con kiyo-ltx:** cierra otros programas y deja que Windows gestione el
  tamaño del archivo de paginación.

Errores y preguntas sobre este fork: [Issues](https://github.com/weimeng1978-create/kukkiri/issues). Incluye el
registro (el **Guardar registro** de la app o el archivo de registro de la ejecución). Cada ejecución guarda uno en
`%LOCALAPPDATA%\kukkiri\logs` (Windows) o `~/.cache/kukkiri/logs` (los últimos 30). En él figuran tu GPU, RAM y
versiones. kukkiri sustituye tu carpeta de usuario, los nombres de los vídeos y sus carpetas, pero lee el registro
antes de publicarlo y elimina lo que prefieras mantener en privado. Para el proyecto original, consulta
[treehog2/kukkiri](https://github.com/treehog2/kukkiri).

## Licencia

Copyright (c) 2026 kukkiri authors. El código se distribuye bajo la GNU General Public License v3.0 only (`LICENSE`);
el código de BasicVSR++ incluido mantiene su licencia Apache-2.0 (`licenses/APACHE-2.0.txt`). Los componentes de
terceros y sus licencias figuran en `NOTICE.md`. Los pesos de los modelos se publican bajo la misma licencia.
`LICENSE-EXCEPTION.md` concede un permiso adicional para combinar kukkiri con las bibliotecas CUDA, TensorRT y Video
Codec SDK de NVIDIA. Los pesos de kiyo-ltx no son GPL: derivan de LTX-2.x de Lightricks, bajo la licencia comunitaria
LTX-2.x ([detalles](docs/kiyo-ltx.md#licence)). El nombre y el logotipo de kukkiri no están cubiertos por la licencia;
consulta `CONTRIBUTING.md`.

## Créditos

kukkiri fue creado y es mantenido por los autores originales en
**[treehog2/kukkiri](https://github.com/treehog2/kukkiri)**. Este repositorio es un fork basado en la versión original
0.19.3 (commit `3ce5555`): el proceso de restauración, los modelos, la documentación y las capturas de pantalla
provienen de ese proyecto. Todo el crédito original corresponde a los autores y colaboradores originales. El proyecto
original también publica sus propios instaladores, código fuente y canales de soporte; la única compilación publicada
por este fork es la versión de este repositorio.

## Agradecimientos

- [treehog2/kukkiri](https://github.com/treehog2/kukkiri), el proyecto original en el que se basa este fork
- [Lada](https://github.com/ladaapp/lada), por demostrar lo que puede hacer la restauración abierta de mosaicos
- [BasicVSR++](https://arxiv.org/abs/2104.13371) (Chan et al., CVPR 2022), a través de
  [MMagic](https://github.com/open-mmlab/mmagic) de OpenMMLab: la red de restauración
- [RF-DETR](https://github.com/roboflow/rf-detr) de Roboflow: el detector
- [LTX-2](https://github.com/Lightricks/LTX-2) de Lightricks: el modelo de difusión de vídeo detrás de kiyo-ltx
- Gracias especiales a los probadores: secretsecret
