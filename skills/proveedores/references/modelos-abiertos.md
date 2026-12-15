# Modelos abiertos: qué usar, cuánto pide y qué permite su licencia

Catálogo de la ruta **sin Higgsfield**: modelos con pesos descargables que corren en tu PC (ComfyUI, WanGP) o en un host que cobra solo lo que generas. Lo lee `local.md` (en esta misma carpeta) para elegir el modelo de cada intención.

Consultado el **2026-12-15** en las fichas oficiales de Hugging Face (campo `license` de su API), los README de cada repositorio y el texto de cada licencia. Los modelos salen seguido: si la persona pide "lo último", revisa la ficha antes de recomendar.

**Dos licencias por modelo.** El código (el repo de GitHub) y los **pesos** (lo que descargas de Hugging Face) pueden tener licencias distintas. Para saber si puedes vender lo que generas, manda la licencia de los **pesos**. Si un host por uso corre el modelo, sus términos se suman a los del modelo.

**VRAM.** Solo se escriben cifras que da la fuente oficial. En ComfyUI y WanGP las versiones cuantizadas (fp8, GGUF) y la descarga a RAM bajan mucho lo que piden; la cifra real depende de la versión, la resolución y los cuadros. Si no cabe: baja resolución o cuadros, usa la variante cuantizada o pasa a por uso. `scripts/doctor.py` te dice dónde estás.

## Imagen

| Modelo | Para qué | VRAM (fuente oficial) | Licencia de los pesos | ¿Uso comercial? |
|---|---|---|---|---|
| [Z-Image Turbo](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo) (Tongyi-MAI) | Generar fotorrealista en 8 pasos; texto legible en inglés y chino | "Cabe con holgura en 16 GB" | Apache-2.0 | Sí |
| [Z-Image](https://huggingface.co/Tongyi-MAI/Z-Image) | La base sin destilar: más control, más pasos, para ajustar con LoRA | Sin cifra oficial | Apache-2.0 | Sí |
| [Qwen-Image-2512](https://huggingface.co/Qwen/Qwen-Image-2512) | Generar con texto largo y legible dentro de la imagen | Sin cifra oficial (modelo grande: usa fp8 o GGUF en ComfyUI) | Apache-2.0 | Sí |
| [Qwen-Image-Edit-2511](https://huggingface.co/Qwen/Qwen-Image-Edit-2511) | **Editar con la foto real** (producto, persona); mejor consistencia de personaje y de grupos que 2509 | Sin cifra oficial | Apache-2.0 | Sí |
| [Qwen-Image-2.1](https://huggingface.co/Qwen/Qwen-Image-2.1) y 2.1 Turbo | La versión más nueva de Qwen-Image | Sin cifra oficial | `qwen-research` | **No**: solo investigación o evaluación; lo comercial pide licencia aparte a Qwen |
| [FLUX.2 [klein] 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B) | FLUX ligero | Sin cifra oficial | Apache-2.0 | Sí |
| [FLUX.2 [dev]](https://huggingface.co/black-forest-labs/FLUX.2-dev) y [klein] 9B | FLUX de más calidad | Sin cifra oficial | FLUX Non-Commercial | **No** sin licencia comercial de Black Forest Labs |

Para producto real, **Qwen-Image-Edit-2511** es la primera opción: recibe la foto como referencia (y varias imágenes a la vez), igual que `imagen.editar` en los proveedores de pago.

## Video

| Modelo | Para qué | VRAM (fuente oficial) | Licencia de los pesos | ¿Uso comercial? |
|---|---|---|---|---|
| [Wan 2.2 TI2V-5B](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B) | Texto o imagen → video 720p a 24 fps, rápido | "Al menos 24 GB (p. ej. RTX 4090)" con las opciones de ahorro del script oficial | Apache-2.0 | Sí |
| [Wan 2.2 I2V-A14B](https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B) / [T2V-A14B](https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B) | Imagen o texto → video, 480p y 720p, más calidad | "Al menos 80 GB" con el script oficial; en ComfyUI con fp8/GGUF y descarga a RAM corre en GPUs de consumo (sin cifra oficial) | Apache-2.0 | Sí |
| [Wan 2.2 Animate-14B](https://huggingface.co/Wan-AI/Wan2.2-Animate-14B) y [Animate-2](https://huggingface.co/Wan-AI/Wan2.2-Animate-2-14B) | Animar un personaje con el movimiento y la expresión de un video de referencia, o reemplazar al personaje de un video | Sin cifra oficial | Apache-2.0 | Sí |
| [LTX-2.x](https://github.com/Lightricks/LTX-2) (LTX-2, 2.3, 2.5) | Video **con audio sincronizado** | Sin cifra oficial | [LTX-2.x Community License](https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x) | Sí si tu empresa (con sus afiliadas) factura **menos de US$10 millones al año**; por encima, licencia paga con Lightricks |
| [HunyuanVideo 1.5](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5) | Movimiento cinematográfico, modelo ligero | Sin cifra oficial | [Tencent Hunyuan Community](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5/blob/master/LICENSE) | **No vale en la Unión Europea, Reino Unido ni Corea del Sur** (ni sus resultados); más de 100 millones de usuarios activos al mes pide licencia aparte |

## Avatar y labios

| Modelo | Para qué | Licencia | ¿Uso comercial? |
|---|---|---|---|
| [InfiniteTalk](https://github.com/MeiGen-AI/InfiniteTalk) (MeiGen-AI) | Foto o video + audio → persona hablando, con cabeza, cuerpo y expresión; sin límite de largo; 480p y 720p; tiene modo de poca VRAM, ComfyUI y WanGP | Pesos Apache-2.0 (sobre Wan 2.1 I2V 14B, Apache-2.0) | Sí |
| [Wan 2.2 S2V-14B](https://huggingface.co/Wan-AI/Wan2.2-S2V-14B) | Foto + audio → video hablado o cantado, más cinematográfico | Apache-2.0 | Sí |
| [MuseTalk 1.5](https://github.com/TMElyralab/MuseTalk) | Sincronizar labios sobre un video que ya existe, rápido (tiempo real) | Código y modelo MIT | Sí, con matiz: los modelos auxiliares (whisper, sd-vae, dwpose, S3FD) traen su licencia, y el README pide consultar al dueño del dataset HDTF para comercializar |
| [LatentSync 1.6](https://github.com/bytedance/LatentSync) (ByteDance) | Labios de alta calidad sobre video existente | Código Apache-2.0; pesos OpenRAIL++ | Sí, respetando las restricciones de uso de OpenRAIL++ |
| [LivePortrait](https://github.com/KlingAIResearch/LivePortrait) | Animar un retrato copiando los gestos de **otro video** (no usa audio) | Código y pesos MIT | Con cuidado: los detectores de InsightFace que usa son **solo para investigación no comercial**. Para uso comercial, la variante con MediaPipe ([ComfyUI-LivePortraitKJ](https://github.com/kijai/ComfyUI-LivePortraitKJ)) |

## Voz

| Modelo | Para qué | Licencia | ¿Uso comercial? |
|---|---|---|---|
| [Chatterbox](https://github.com/resemble-ai/chatterbox) (Resemble AI): Multilingual V3 y packs [es-mx-latam](https://huggingface.co/ResembleAI/Chatterbox-Multilingual-es-mx-latam) y es-es | Voz en off y **clonación de voz** con un audio corto de referencia (solo de quien la presta) | MIT | Sí |
| [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) | Voz en off ligera, **corre en CPU**; voces en español `ef_dora`, `em_alex`, `em_santa` | Apache-2.0 | Sí. No clona voces |

## Apps para correrlos

| App | Qué es | Licencia | Notas |
|---|---|---|---|
| [ComfyUI](https://github.com/Comfy-Org/ComfyUI) (Desktop o portable) | Motor de nodos con plantillas oficiales para Wan 2.2, Qwen-Image, Z-Image y más | GPL-3.0 | Se instala aparte y se **usa**; este plugin no incluye su código. Windows 10+ (x64/ARM64), macOS 13+ con Apple Silicon, Linux |
| [WanGP](https://github.com/deepbeepmeep/WanGP) | App "para GPU modestas": video, imagen, voz; algunos modelos desde **4 GB de VRAM y 8 GB de RAM** (según su README); incluye InfiniteTalk | WanGP Community License 2.0 | Gratis, también en empresa; puedes vender lo que generas (pide crédito cuando vendes una salida); no puedes revenderlo ni ofrecerlo como SaaS/API pagada sin licencia. Windows y Linux |
| [open-higgsfield](https://github.com/TechBeme/open-higgsfield) (TechBeme) | Estudio web self-hosted con una barra de prompt y galería, sobre tus cuentas de Magnific, Google, Vertex, Vercel AI Gateway, ToAPIs o Runware | MIT | No genera en local: pagas por uso a esos proveedores |

## Hosting por uso (sin GPU)

Los mismos modelos abiertos, corriendo en la GPU de otro, y pagas por imagen, por segundo de video o por segundo de GPU. Sirve cuando `doctor.py` dice `por-uso`, o para un video largo que en tu PC tardaría horas.

| Host | Cómo | Variable (solo se comprueba que exista) |
|---|---|---|
| [fal](https://fal.ai) | API y SDK; catálogo con Wan 2.2, Z-Image Turbo, Qwen-Image y más | `FAL_KEY` |
| [Replicate](https://replicate.com) | API; versiones optimizadas de Wan 2.2 ("fast") y muchos modelos abiertos | `REPLICATE_API_TOKEN` |
| [Runware](https://runware.ai) | API; lista LTX-2 y LTX-2.3 entre otros | `RUNWARE_API_KEY` (convención de este plugin: confirma el nombre en su documentación) |
| [Modal](https://modal.com) | Corres **tu** ComfyUI en una GPU que se paga por segundo | Se autentica con su CLI (`modal token`), sin variable |

Sin tabla de precios, igual que en `costos.md`: cambian sin avisar. Antes de un lote grande, mira el precio del modelo en la página del host.

## Fuentes

- API pública de Hugging Face (`/api/models/<id>`, campo `cardData.license`) para cada modelo de las tablas — 2026-12-15.
- README de Wan 2.2 (VRAM de TI2V-5B y A14B, integración con ComfyUI), ficha de Z-Image Turbo (16 GB), ficha y licencia de Qwen-Image-2.1 (Qwen Research License, no comercial), fichas de Qwen-Image-Edit-2511 — 2026-12-15.
- `LICENSE-2_x` de Lightricks/LTX-2 (umbral de US$10 000 000 de ingresos anuales), `LICENSE` de HunyuanVideo-1.5 (territorio sin UE, Reino Unido ni Corea del Sur; 100 M de usuarios activos), `LICENSE.txt` de WanGP (Community License 2.0) — 2026-12-15.
- README de InfiniteTalk, MuseTalk (licencia y datasets), LivePortrait y de InsightFace (modelos solo para investigación no comercial), Chatterbox y Kokoro — 2026-12-15.
- Documentación de ComfyUI (docs.comfy.org): requisitos de Comfy Desktop y rutas del servidor — 2026-12-15.

**Sin verificar:** cifras de VRAM que no da la fuente oficial (por eso no se escriben); el nombre oficial de la variable de Runware; precios de cada host.
