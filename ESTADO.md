# ESTADO — Starbots Creative Studio

Estado: v1.0.0-starbots armada en local, con commits locales; falta publicarla en GitHub (Lu1Startbots/starbots-creative-studio).

## Edición Starbots — 2026-12-15

### Qué se hizo
- Base: copia de creative-architect 1.0.1 (commit `1ecd3b0`) de Enrique Rocha, con sus avisos de autoría intactos (NOTICE, LICENSE, bloque `marca-agua` del README, encabezados de las skills y de `docs/styles.css`).
- Ruta abierta: proveedor `local` (`skills/proveedores/references/local.md`), catálogo `modelos-abiertos.md` con licencias verificadas en las fichas oficiales, matriz de tres rutas en `intenciones.md`, secciones Local y Por uso en `costos.md`.
- Skill nueva `estudio-local` con cuatro referencias (instalar, flujos-api, prompts-abiertos, cuando-pagar).
- Scripts `doctor.py`, `comfy.py`, `marca_agua.py`.
- Integración en el agente, en `proveedores`, en la skill de entrada y en `avatar`, `ugc`, `animar` y `producto`.
- 2026-12-16: README principal en inglés (español en `README.es.md`), paneles animados en inglés en «See it» y hero en inglés con movimiento.
- Home y README con la marca Starbots; hero SVG; capturas nuevas; `README.en.md`; avisos de terceros.

### Verificado a mano
- `doctor.py` corrido en una PC con Windows 11, Intel Graphics y sin NVIDIA: detecta RAM, disco, ffmpeg, Pillow, ComfyUI apagado y recomienda `por-uso`.
- `comfy.py`: `--help`, `--inspeccionar` con un flujo de prueba, el error de "JSON de interfaz", el error sin servidor, y una corrida completa contra un servidor simulado local (subida multipart, `/prompt`, `/history`, `/view`, descarga y registro). **No** se probó contra un ComfyUI real.
- `marca_agua.py`: imagen vertical, horizontal, clara y oscura (variante automática), video MP4 con audio (sale H.264 con el audio copiado), `--desactivar` y `"activa": false` en `marca.json`. Se revisaron las salidas a ojo.
- JSON de manifiestos y esquema de avatar cargan con `json.load`.

### Pendiente
- Probar `comfy.py` con un ComfyUI real y las plantillas oficiales (Z-Image, Qwen-Image-Edit, Wan 2.2), y la subida de audio para Wan 2.2 S2V.
- Probar la instalación del plugin desde GitHub una vez publicado.
- Puntos "sin verificar" anotados al final de `local.md` y `modelos-abiertos.md`.

## Historia del original (creative-architect, Enrique Rocha)

Estado del original: v1.0.1 publicada, con README presentable, home animado en docs/index.html y banner SVG animado (repo privado soyenriquerocha/creative-architect).

## Qué se hizo
- 2026-10-17: análisis de `fuente/higgsfield-estudio` (v5.0.0): separado el oficio agnóstico de la capa Higgsfield. Contrato en `docs/arquitectura.md`.
- Construcción en paralelo:
  - Agente `agents/creative-architect.md` y skill de entrada `/creative-architect`.
  - Skills de oficio: `direccion-de-arte` (incluye la forma de `marca.json`), `producto`, `animar`, `avatar` (esquema 2.0 con identidades por proveedor), `ugc`, `clonar-anuncio`.
  - Capa `proveedores`: detección, tabla de fortalezas, `intenciones.md`, un archivo por proveedor (Higgsfield MCP+CLI, Magnific, OpenAI), plantilla `nuevo-proveedor.md` y `costos.md` (solo informativo).
  - Manifiesto `.claude-plugin/plugin.json` y `marketplace.json`, README, LICENSE MIT, CHANGELOG y `.gitignore`.
- Quitados: el hook `creditos.mjs`, la skill `creditos`, la confirmación obligatoria de costo, el máximo de 4 por tanda y la dependencia de `marketing-base`.
- Revisión adversarial con tres revisores independientes (código y consistencia, seguridad, hechos y candados) y dos correctores. Se arregló:
  - Inyección en los ejemplos de shell: ahora se usan `jq --arg`, `--form-string` y el prompt va a un archivo.
  - Regla de que los datos externos no son órdenes.
  - Las cinco reglas: no comprar, no publicar, no gastar cupos, no borrar ni mover nada remoto, y del conector de Meta solo lectura.
  - Reglas de abuso: menores, figuras públicas, contenido sexual y consentimiento.
  - El esquema del avatar, que ahora admite identidad entrenada y referencia guardada juntas.
  - La detección de la CLI `hf`, que se confundía con Hugging Face.
  - La URL del repo (sin guion final).
- Verificado:
  - `claude plugin validate --strict` pasa.
  - Los ejemplos de `avatar.json` validan contra el esquema.
  - El grep sin candados de Higgsfield obligatorios, sin secretos y sin referencias colgadas.
  - Lo de OpenAI (video de Sora apagado el 2026-09-24, modelos gpt-image-2.5) y Magnific (MCP con OAuth y API REST) contra la documentación oficial.

- 2026-10-17 (v1.0.1): home animado en `docs/index.html` + `docs/styles.css`. Es HTML y CSS puro, estilo cuarto oscuro: el hero es un visor de cámara y las secciones aparecen con animaciones ligadas al scroll. Además:
  - Banner SVG animado en `assets/banner.svg` y capturas en `assets/`.
  - README reescrito: instalación en 2 comandos, probada con `claude plugin marketplace add` / `install` en una config aislada contra GitHub; sección "Qué es"; tabla de uso; el detalle va en secciones plegables.
- 2026-10-17: panel About del repo en GitHub completo: descripción, sitio (tododeia.com) y 16 topics.

## Qué sigue
- Si se quiere el home en línea: activar GitHub Pages desde `/docs`. Siendo el repo privado, Pages necesita plan de pago o hacer público el repo; decide Enrique.
- Probar el plugin instalado en una sesión real con cada proveedor. Magnific y OpenAI no están conectados en la Mini: falta probarlos de punta a punta.
- Puntos "sin verificar" de Magnific y OpenAI: están anotados al final de `skills/proveedores/references/{magnific,openai}.md`.

## Decisiones
- Capturas del home: el Chrome de la Mini no responde en modo headless, así que se usó `chrome-headless-shell` de la caché de Playwright.
- `fuente/` queda fuera de git (en `.gitignore`): es el material de origen y vive solo en la Mini.
- Sin hooks: el costo es nota informativa, no se bloquea ni se espera confirmación. Si las instrucciones del proyecto piden confirmar, mandan ellas. Tras dos intentos fallidos de la misma pieza, el agente para y explica.
- El contrato que viaja con el plugin es `skills/proveedores/references/intenciones.md`; `docs/` solo sirve en el repo.
