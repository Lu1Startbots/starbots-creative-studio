# Avisos de terceros

Starbots Creative Studio es la edición Starbots de un proyecto MIT de otra persona. Este archivo dice qué se incorporó (código o texto que vive dentro de este repo), bajo qué licencia y dónde quedó, y aparte qué herramientas y modelos se **usan** sin incluirse.

Revisado el 2026-12-15.

## Incorporado en este repo

| Proyecto | Autor | Licencia | Versión / commit | Qué se tomó | Dónde quedó |
|---|---|---|---|---|---|
| [creative-architect](https://github.com/soyenriquerocha/creative-architect) | Enrique Rocha (@soyenriquerocha) · [tododeia.com](https://tododeia.com) | MIT | 1.0.1 · `1ecd3b0a268503eb99927deb838ae13f7c864c50` | El proyecto completo como base: agente, las ocho skills y sus referencias, esquema de avatar, home (`docs/`), arquitectura, CHANGELOG, ESTADO, `.gitignore`. Se conservan sus avisos (NOTICE, copyright en LICENSE, bloque `marca-agua` del README, encabezados de autoría en las skills y en `docs/styles.css`) | Todo el repo. Licencia copiada en [`third_party/licenses/soyenriquerocha-creative-architect.txt`](third_party/licenses/soyenriquerocha-creative-architect.txt) |

Archivos del original modificados en esta edición: `agents/creative-architect.md`, `skills/creative-architect/SKILL.md`, `skills/proveedores/SKILL.md`, `skills/proveedores/references/intenciones.md`, `skills/proveedores/references/costos.md`, `skills/avatar/SKILL.md`, `skills/ugc/SKILL.md`, `skills/animar/SKILL.md`, `skills/producto/SKILL.md`, `docs/index.html`, `docs/styles.css`, `docs/arquitectura.md`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `README.md` (ahora `README.es.md`), `LICENSE` (se añadió el segundo copyright), `NOTICE` (se añadió el bloque Starbots debajo del original), `CHANGELOG.md`, `ESTADO.md`, `.gitignore`, `assets/home-hero.jpg` y `assets/home-secciones.jpg` (capturas rehechas). Retirado: `assets/banner.svg`.

Archivos nuevos de esta edición (Copyright (c) 2026 Starbots (Luis Rendón), MIT): `skills/estudio-local/`, `skills/proveedores/references/local.md`, `skills/proveedores/references/modelos-abiertos.md`, `scripts/`, `assets/hero-*.svg`, `assets/banner-*.svg`, `assets/home-proveedores.jpg`, `assets/ejemplo-marca-agua.jpg`, `README.md` (inglés, antes `README.en.md`), `THIRD_PARTY_NOTICES.md`.

Los banners animados `assets/banner-*.svg` llevan el texto convertido a contornos de Inter (Rasmus Andersson) y JetBrains Mono (JetBrains), las dos con licencia SIL Open Font License 1.1. No se incluyen archivos de fuente. Su animación sigue el estilo de los banners del README de video-editor-architect de Enrique Rocha (MIT); el dibujo y el código son propios.

Los logos de `assets/brand/` y `docs/brand/` son de Starbots. Se pueden usar para identificar este proyecto; no se redibujan ni se recolorean.

No se copió código ni texto de ningún otro proyecto. Los nombres de modelos y herramientas de abajo aparecen como referencia, con enlace a su fuente.

## Herramientas externas que se usan, no se incluyen

Se instalan aparte, por decisión de quien usa el plugin, y cada una se rige por su licencia.

| Herramienta | Para qué | Licencia | Enlace |
|---|---|---|---|
| ComfyUI (Desktop, portable) | Motor de nodos donde corren los modelos abiertos | GPL-3.0 | https://github.com/Comfy-Org/ComfyUI |
| comfy-cli (opcional) | Bajar plantillas desde la terminal | GPL-3.0 | https://github.com/Comfy-Org/comfy-cli |
| WanGP | App de video e imagen para GPU modestas | WanGP Community License 2.0 (uso gratis, también en empresa; no revender ni ofrecer como servicio pagado) | https://github.com/deepbeepmeep/WanGP |
| ffmpeg | Marca de agua en video, cuadros por escena, recortes | LGPL o GPL según la compilación | https://ffmpeg.org/legal.html |
| Pillow | Marca de agua en imágenes | MIT-CMU (HPND) | https://github.com/python-pillow/Pillow |
| rembg | Quitar fondo | MIT | https://github.com/danielgatis/rembg |
| Kokoro (librería) | Voz en off | Apache-2.0 | https://github.com/hexgrad/kokoro |
| Chatterbox | Voz y clonación con permiso | MIT | https://github.com/resemble-ai/chatterbox |
| Whisper | Transcripción para doblaje aproximado | MIT | https://github.com/openai/whisper |
| ComfyUI-SeedVR2_VideoUpscaler | Escalar video en ComfyUI | Apache-2.0 | https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler |
| ComfyUI-WanVideoWrapper | Nodos de Wan e InfiniteTalk en ComfyUI | Apache-2.0 | https://github.com/kijai/ComfyUI-WanVideoWrapper |
| ComfyUI-LivePortraitKJ | LivePortrait con MediaPipe | MIT | https://github.com/kijai/ComfyUI-LivePortraitKJ |
| open-higgsfield (TechBeme) | Estudio web self-hosted sobre tus llaves (solo se enlaza) | MIT | https://github.com/TechBeme/open-higgsfield |
| Sora y Geist (fuentes del home) | Tipografía de `docs/index.html`, cargada desde Google Fonts | SIL OFL 1.1 | https://fonts.google.com/specimen/Sora · https://github.com/vercel/geist-font |
| Hosts por uso: fal, Replicate, Runware, Modal | Correr modelos abiertos sin GPU propia | Términos de cada servicio | https://fal.ai · https://replicate.com · https://runware.ai · https://modal.com |

### Modelos (pesos) que se recomiendan, no se incluyen

Cada modelo tiene la licencia de sus **pesos**, que puede ser distinta de la de su código y que manda sobre el uso comercial de lo que generas. La tabla completa, con enlaces oficiales y condiciones, está en [`skills/proveedores/references/modelos-abiertos.md`](skills/proveedores/references/modelos-abiertos.md). Resumen:

| Modelo | Licencia de los pesos | Nota |
|---|---|---|
| Wan 2.2 (TI2V-5B, I2V/T2V-A14B, S2V-14B, Animate) | Apache-2.0 | |
| Qwen-Image-2512, Qwen-Image-Edit-2511 | Apache-2.0 | |
| Qwen-Image-2.1 | Qwen Research License | No comercial sin licencia aparte |
| Z-Image, Z-Image Turbo | Apache-2.0 | |
| FLUX.2 [klein] 4B | Apache-2.0 | |
| FLUX.2 [dev], [klein] 9B | FLUX Non-Commercial | No comercial |
| LTX-2.x | LTX-2.x Community License | Licencia paga desde US$10 M de ingresos anuales |
| HunyuanVideo 1.5 | Tencent Hunyuan Community | No vale en UE, Reino Unido ni Corea del Sur |
| InfiniteTalk | Apache-2.0 | |
| MuseTalk | MIT (código y modelo) | Modelos auxiliares con su licencia; dataset HDTF: consultar para uso comercial |
| LatentSync 1.6 | OpenRAIL++ (pesos), Apache-2.0 (código) | Restricciones de uso de OpenRAIL++ |
| LivePortrait | MIT | Detectores de InsightFace solo para investigación no comercial |
| Chatterbox | MIT | |
| Kokoro-82M | Apache-2.0 | |
| Real-ESRGAN | BSD-3-Clause | |
| SeedVR2 | Apache-2.0 | |
| BiRefNet | MIT | |
| RMBG-2.0 (BRIA) | CC BY-NC 4.0 | No se recomienda por defecto: no comercial |
