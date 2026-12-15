# Vocabulario de intenciones

Este es el contrato entre las skills de oficio y la capa de proveedores. Las skills de oficio hablan solo con estas palabras; cada archivo de proveedor (`higgsfield.md`, `magnific.md`, `openai.md`, `local.md`, o uno nuevo hecho con `nuevo-proveedor.md`) dice, por intención, qué herramienta usa, con qué parámetros clave, o que no la soporta.

Si un archivo de proveedor o una skill contradicen esta lista, manda esta lista.

## Intenciones

| Intención | Qué hace |
|---|---|
| `media.subir` | Meter un archivo local o una URL al proveedor y obtener un identificador |
| `imagen.generar` | Texto → imagen |
| `imagen.editar` | Imagen(es) de referencia + texto → imagen (producto real, cambio de escena) |
| `imagen.quitar_fondo` | Recorte sobre transparente |
| `imagen.expandir` | Outpaint / cambiar proporción sin recortar |
| `imagen.escalar` | Upscale a 2K/4K |
| `imagen.reiluminar` | Cambiar la luz de una imagen existente |
| `video.desde_imagen` | Imagen de arranque + prompt de movimiento → video |
| `video.desde_texto` | Texto → video |
| `video.copiar_movimiento` | Imagen(es) + video de referencia → mismo movimiento |
| `video.reemplazar_objeto` | Video propio + imagen de tu producto → mismo video con tu producto. El video de origen es de la persona, nunca el de la competencia |
| `video.reencuadrar` | Cambiar la proporción de un video existente |
| `video.escalar` | Upscale de video |
| `identidad.entrenada` | Identidad entrenada de una persona (varias fotos, tarda) |
| `identidad.referencia` | Referencia guardada reutilizable (una imagen, al momento, varios sujetos) |
| `voz.crear` | Clonar la voz de quien la presta |
| `voz.hablar` | Texto → audio con una voz |
| `voz.doblar` | Doblar un video a otro idioma |
| `video.ugc` | Flujo guiado de video tipo UGC, si el proveedor lo tiene |
| `analisis.video` | Desglose por escenas de un video |
| `analisis.prediccion` | Predicción de rendimiento/viralidad |
| `costo.consultar` | Estimar el costo sin generar (solo informativo) |

## Capacidades especiales

No son intenciones: son preguntas que cambian **cómo** se ejecuta una intención en un proveedor. Cada archivo de proveedor las contesta en su sección "Capacidades especiales", con este número y en este orden, para que una skill de oficio pueda preguntar "¿el proveedor tiene la capacidad 4?" sin leer el archivo entero.

| # | Pregunta | Quién la usa |
|---|---|---|
| 1 | ¿Hay flujo guiado de fotografía de producto? | `producto` |
| 2 | ¿Hay reemplazo de objeto en video (`video.reemplazar_objeto`)? | `producto`, `clonar-anuncio` |
| 3 | ¿Hay plantillas o presets de movimiento? | `animar` |
| 4 | ¿Qué proporciones y límites tienen `video.reencuadrar` e `imagen.expandir`? (p. ej. si existe 4:5, duración máxima) | `animar`, `producto` |
| 5 | ¿`imagen.escalar` pide ancho y alto de la imagen de origen? | `producto`, `direccion-de-arte` |
| 6 | ¿Qué ruta de `video.copiar_movimiento` está mantenida y cuál es antigua? | `animar` |
| 7 | ¿Hay flujo guiado de UGC y de hoja de personaje? (con sus nombres) | `ugc`, `avatar` |
| 8 | ¿Hay flujo para multiplicar un video propio en versiones? (con su nombre) | `ugc`, `clonar-anuncio` |

Si la respuesta es "no", el archivo dice a quién derivar o cómo se aproxima con otras intenciones.

## Tres rutas por intención (edición Starbots)

Para cada intención hay, casi siempre, tres maneras de llegar: **gratis en tu PC** con modelos abiertos, **barata por uso** con esos mismos modelos en la GPU de un host, y **premium** con un proveedor de suscripción o créditos. El agente elige según lo que haya conectado y lo que pida la persona ("sin pagar", "sin Higgsfield", "lo mejor posible"). Detalle de cada ruta local en `local.md`; modelos, VRAM y licencias en `modelos-abiertos.md`.

**Nivel** es el que da `python scripts/doctor.py`: `local-pro` (GPU NVIDIA de 16 GB o más), `local-ligero` (6 a 15 GB, o Mac Apple Silicon) o `por-uso`. Son umbrales orientativos de este plugin, no cifras de los fabricantes; la VRAM oficial, cuando existe, está en `modelos-abiertos.md`.

| Intención | Gratis en tu PC (local) | Nivel mínimo orientativo | Licencia de la ruta local | Barata por uso | Premium |
|---|---|---|---|---|---|
| `imagen.generar` | Z-Image Turbo; Qwen-Image-2512 | `local-ligero` (Z-Image Turbo "cabe en 16 GB" según su ficha; menos con fp8/GGUF) | [Apache-2.0](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo) · [Apache-2.0](https://huggingface.co/Qwen/Qwen-Image-2512) | fal, Replicate | Higgsfield u OpenAI |
| `imagen.editar` | Qwen-Image-Edit-2511 | `local-pro` (con fp8/GGUF, `local-ligero`) | [Apache-2.0](https://huggingface.co/Qwen/Qwen-Image-Edit-2511) | fal, Replicate | Higgsfield u OpenAI |
| `imagen.quitar_fondo` | rembg con BiRefNet | CPU | [MIT](https://github.com/danielgatis/rembg) · [MIT](https://github.com/ZhengPeng7/BiRefNet) | Hosts con BiRefNet | Magnific o Higgsfield |
| `imagen.expandir` | ComfyUI Pad Image for Outpainting | `local-ligero` | Según el modelo de inpaint que uses | Host con outpainting | Higgsfield |
| `imagen.escalar` | ComfyUI Upscale Image (using Model) con Real-ESRGAN | `local-ligero` | [BSD-3](https://github.com/xinntao/Real-ESRGAN) | Host con upscale | Magnific |
| `imagen.reiluminar` | Aproximado con Qwen-Image-Edit-2511 | `local-pro` | [Apache-2.0](https://huggingface.co/Qwen/Qwen-Image-Edit-2511) | — | Magnific |
| `video.desde_imagen` | Wan 2.2 I2V-A14B o TI2V-5B; WanGP en GPU modestas | `local-pro` (WanGP anuncia modelos desde 4 GB) | [Apache-2.0](https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B) | fal, Replicate (Wan 2.2); Runware (LTX-2.x) | Higgsfield |
| `video.desde_texto` | Wan 2.2 T2V-A14B o TI2V-5B; LTX-2.x con audio | `local-pro` | [Apache-2.0](https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B) · [LTX-2.x Community](https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x) (umbral US$10 M) | fal, Replicate, Runware | Higgsfield |
| `video.copiar_movimiento` | Wan 2.2 Animate | `local-pro` | [Apache-2.0](https://huggingface.co/Wan-AI/Wan2.2-Animate-14B) | Host con Wan 2.2 Animate | Higgsfield |
| `video.reemplazar_objeto` | Sin ruta fiable (aproximación: editar un cuadro y reanimar) | — | — | — | Higgsfield |
| `video.reencuadrar` | Solo recorte con ffmpeg | CPU | ffmpeg (herramienta externa) | — | Higgsfield |
| `video.escalar` | SeedVR2 en ComfyUI | `local-pro` | [Apache-2.0](https://github.com/ByteDance-Seed/SeedVR) | Host con SeedVR2 | Higgsfield |
| `identidad.entrenada` | No soportado en este plugin | — | — | — | Higgsfield |
| `identidad.referencia` | Imagen ancla + Qwen-Image-Edit-2511 / Wan 2.2 / InfiniteTalk | Según el modelo | Apache-2.0 | Igual, en el host | Higgsfield |
| `voz.crear` | Chatterbox (con permiso de quien presta la voz) | `local-ligero` (también CPU, más lento) | [MIT](https://github.com/resemble-ai/chatterbox) | Hosts con Chatterbox | Higgsfield |
| `voz.hablar` | Kokoro-82M; Chatterbox Multilingual | CPU | [Apache-2.0](https://huggingface.co/hexgrad/Kokoro-82M) · [MIT](https://github.com/resemble-ai/chatterbox) | Hosts con Kokoro o Chatterbox | Higgsfield, OpenAI, Magnific |
| `voz.doblar` | Aproximado: Whisper → traducción → voz → labios (MuseTalk, LatentSync, InfiniteTalk) | `local-pro` | [MIT](https://github.com/openai/whisper) + la de cada modelo | — | Higgsfield |
| `video.ugc` | Imagen ancla + voz + InfiniteTalk o Wan 2.2 S2V | `local-pro` (InfiniteTalk tiene modo de poca VRAM) | [Apache-2.0](https://github.com/MeiGen-AI/InfiniteTalk) · [Apache-2.0](https://huggingface.co/Wan-AI/Wan2.2-S2V-14B) | Host con InfiniteTalk o Wan 2.2 S2V | Higgsfield |
| `analisis.video` | Aproximado: cuadros por escena con ffmpeg y lectura del agente | CPU | ffmpeg (herramienta externa) | — | Higgsfield |
| `analisis.prediccion` | No soportado | — | — | — | Higgsfield |
| `costo.consultar` | Sin costo por llamada (tiempo y luz) | — | — | Precio en la página del modelo | Ver `costos.md` |

Antes de entregar trabajo comercial con una ruta local o por uso, revisa la fila del modelo en `modelos-abiertos.md`: hay modelos abiertos que **no** permiten uso comercial (Qwen-Image-2.1, FLUX.2 [dev]) o que lo limitan por ingresos o por región (LTX-2.x, HunyuanVideo 1.5).
