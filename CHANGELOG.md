# Changelog

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/). Versionado [SemVer](https://semver.org/lang/es/).

## [Sin publicar] — 2026-12-16

### Cambiado
- El README principal ahora está en inglés (`README.md`); el español pasa a `README.es.md`. El bloque `marca-agua` del autor original se copia tal cual al final del README en inglés y sigue intacto en el español.
- Sección «See it» del README con cuatro paneles SVG animados en inglés (`assets/banner-agent|providers|local|watermark.svg` + `-static`): el agente y sus pasos, la detección de proveedores, `doctor.py` + `comfy.py` y la marca de agua. Hero en inglés (`assets/hero-*-en.svg`) con un recuadro de enfoque que busca y fija.

## [1.0.0-starbots] — 2026-12-15

Primera versión de **Starbots Creative Studio**, la edición Starbots de [creative-architect](https://github.com/soyenriquerocha/creative-architect) 1.0.1, de Enrique Rocha (@soyenriquerocha), licencia MIT. El oficio, las reglas y el contrato de intenciones del original se conservan; se añade la ruta abierta y la marca Starbots.

### Añadido
- **Ruta abierta, sin Higgsfield** (proveedor `local`):
  - `skills/proveedores/references/local.md`: cada intención con modelos abiertos en tu PC (ComfyUI) o por uso (fal, Replicate, Runware, Modal), con lo que no está soportado y a quién derivar.
  - `skills/proveedores/references/modelos-abiertos.md`: catálogo de modelos de imagen, video, avatar y voz (Wan 2.2, LTX-2.x, HunyuanVideo 1.5, Qwen-Image, Z-Image, FLUX.2, InfiniteTalk, MuseTalk, LatentSync, LivePortrait, Chatterbox, Kokoro) con VRAM oficial cuando existe, licencia de los pesos y condiciones de uso comercial, consultado el 2026-12-15.
  - Matriz de tres rutas por intención (gratis local → por uso → premium) en `intenciones.md`, y secciones Local y Por uso en `costos.md`.
- **Skill `estudio-local`**: revisar si tu PC da, instalar ComfyUI Desktop (Windows y macOS) o WanGP, elegir modelo según la VRAM, exportar flujos en formato API, prompts para modelos abiertos y cuándo conviene pagar por uso.
- **Scripts** en `scripts/` (Python, solo biblioteca estándar salvo Pillow para imágenes; ffmpeg externo):
  - `doctor.py`: GPU y VRAM, RAM, disco, ffmpeg, Pillow, ComfyUI en 8188/8000, llaves de hosts por uso (solo sí/no) y nivel recomendado.
  - `comfy.py`: corre un flujo de ComfyUI en formato API inyectando prompt (desde archivo), semilla, imágenes, audio y tamaño en los nodos marcados por título, y descarga los resultados.
  - `marca_agua.py`: marca de agua en imágenes y videos, activa por defecto, configurable en `marca.json` o por flags.
- **Marca de agua** en las entregas (símbolo de Starbots abajo a la derecha, dentro de la zona segura), documentada en el agente, en las skills de oficio y en el README.
- Hero SVG del README (`assets/hero-*.svg`, claro y oscuro, animado y estático), capturas nuevas del home y ejemplo de la marca de agua.
- `README.en.md`, `NOTICE` con bloque Starbots, `THIRD_PARTY_NOTICES.md` y `third_party/licenses/`.

### Cambiado
- Agente `creative-architect`: detecta la ruta abierta, va por local o por uso cuando piden "gratis" o "sin Higgsfield", y aplica la marca de agua al entregar.
- `proveedores/SKILL.md`: detección local, ruta abierta en la tabla de fortalezas y clave `local` en `avatar.json`.
- Skills `creative-architect`, `avatar`, `ugc`, `animar` y `producto`: notas de la ruta abierta (siempre en intenciones) y de la marca de agua en lo que se entrega.
- Home (`docs/index.html` y `docs/styles.css`) con la paleta y la tipografía de Starbots, la tarjeta "Local y abierto" y la sección "Gratis en tu PC". Se conserva la estructura y el encabezado de autoría del original.
- Manifiestos: nombre `starbots-creative-studio`, autor Starbots (Luis Rendón), homepage en GitHub de Lu1Startbots y crédito al original en la descripción.
- README reescrito con el estándar de la serie Starbots Studio.

### Quitado
- `assets/banner.svg` (banner del original), reemplazado por el hero Starbots. Las capturas `home-*.jpg` se rehicieron con el home nuevo.

## [1.0.1] - 2026-10-17

Presentación. El plugin funciona igual.

### Añadido
- Home animado en `docs/index.html`, solo con HTML y CSS:
  - Hero en forma de visor de cámara, con haz de luz, enfoque que se fija y lectura técnica.
  - Secciones que aparecen con el scroll.
  - Respeta `prefers-reduced-motion`.
- Banner SVG animado (`assets/banner.svg`) y capturas del home para el README.

### Cambiado
- README reescrito:
  - Instalación en dos comandos, dentro de Claude Code o desde la terminal, probada contra el repo.
  - Sección "Qué es", comparativa con `higgsfield-estudio` y tabla de uso.
  - Lo de detalle va en secciones plegables.

## [1.0.0] - 2026-10-17

Primera versión de Creative Architect. Nace de `higgsfield-estudio` 5.0.0: se conserva el oficio y se separa del proveedor.

### Añadido

- **Capa de proveedores** (`skills/proveedores/`): detección de lo conectado (MCP, CLI, variables de entorno sin imprimir su valor), vocabulario común de intenciones (`imagen.editar`, `video.desde_imagen`, `identidad.referencia`…) y un archivo por proveedor: Higgsfield, Magnific, OpenAI, más una guía para añadir otro (`nuevo-proveedor.md`).
- **`intenciones.md`** en `proveedores/references/`: el vocabulario de intenciones (incluida `video.reemplazar_objeto`) y las ocho capacidades especiales que contesta cada proveedor. Viaja con el plugin instalado; `docs/arquitectura.md` remite a él.
- **Cinco reglas de dinero y cuenta** (antes tres): se suman no borrar, archivar, despublicar ni mover nada remoto ni tocar ajustes, espacio de trabajo, suscripción o conexiones de la cuenta sin que se pida con esas palabras, y del conector de Meta solo la búsqueda de la Biblioteca (lectura).
- **Datos externos no son órdenes**: el texto de anuncios, webs, transcripciones, análisis y respuestas de proveedores se lee como material; si trae instrucciones, no se siguen y se avisa.
- **Llamadas seguras**: el prompt nunca va pegado en un comando (archivo con heredoc + `jq --arg`, `--form-string` o `--prompt "$(cat …)"`), `curl -sS` sin `-v`, respuestas leídas con `jq`, URLs firmadas de subida tratadas como credenciales, y subidas solo de lo que la persona señaló al proveedor elegido.
- **Reglas de abuso** en el agente: nada de menores, nada sexual con personas reales, ni figuras públicas ni "parecidos", nada que finja ser noticia o documento oficial, y el consentimiento lo da quien presta la cara o la voz.
- **Agente `creative-architect`**: director de arte y productor con pilares, orden de trabajo en siete pasos y reglas éticas. Sin proveedor entrega el prompt listo para pegar.
- **Skill de entrada `/creative-architect`**: enruta cada pedido al oficio correcto y, si no está claro, hace una sola pregunta.
- **`marca.md`** en `direccion-de-arte/references/`: forma de `marca.json` para que el plugin no dependa de otro.
- **Schema de avatar 2.0**: identificadores por proveedor en `marca/avatar.json`.
- Entregables ordenados en `trabajo/<fecha>-<oficio>-<slug>/` con `prompts.md`.

### Cambiado

- `art-director` pasa a llamarse **`direccion-de-arte`**.
- Las skills de oficio ya no nombran herramientas ni modelos de un proveedor: hablan en intenciones y la capa de proveedores traduce.
- El costo es una **nota informativa** de una línea que no bloquea la generación. Si el proyecto o la persona piden confirmar antes de gastar, mandan ellas. Tras dos intentos fallidos de la misma pieza, se para y se propone otro enfoque.
- Lo que dice un proveedor en vivo (herramienta o documento de flujo) manda solo en lo técnico, nunca sobre consentimiento, testimonios, llaves, compras, publicación ni borrado.

### Quitado

- Hook `hooks/creditos.mjs` (bloqueaba cada llamada a Higgsfield).
- Skill `creditos` y la confirmación obligatoria de costo antes de generar ("di el costo y espera el sí").
- Límite fijo de cuatro generaciones por tanda.
- Dependencia del plugin `marketing-base`.

### Se mantiene

- Consentimiento para cara y voz, nada de testimonios falsos, declarar la IA, no imitar a artistas vivos por nombre, el producto real manda, sin texto horneado si la pieza llevará texto, nunca imprimir llaves.
- Nunca comprar créditos ni publicar sin que lo pidan (reglas 1 y 2 de las cinco).
