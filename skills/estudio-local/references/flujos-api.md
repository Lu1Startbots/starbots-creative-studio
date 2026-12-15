# Flujos de ComfyUI en formato API

`scripts/comfy.py` no dibuja flujos: corre los que tú exportas desde una plantilla oficial de ComfyUI. Así el flujo siempre es el que el equipo de ComfyUI mantiene para ese modelo, y el agente solo cambia prompt, semilla, imágenes y tamaño.

## Una vez por flujo

1. **Abre la plantilla.** En ComfyUI, menú **Plantillas / Templates** (o `comfy templates ls` y `comfy templates fetch` si usas comfy-cli). Busca el modelo: Z-Image, Qwen-Image, Qwen-Image-Edit, Wan 2.2, Wan 2.2 S2V, Wan 2.2 Animate…
2. **Córrela una vez a mano.** Descarga los modelos que falten y confirma que sale algo. Si da "out of memory", elige la variante fp8 o GGUF que ofrezca la plantilla o baja el tamaño.
3. **Marca los nodos.** Clic derecho sobre el nodo → **Title** (o doble clic en el título) y añade el marcador al nombre, por ejemplo `Positivo [prompt]`:

   | Marcador | Nodo típico | Campo que cambia |
   |---|---|---|
   | `[prompt]` | Codificador de texto positivo (CLIP Text Encode o el del modelo) | `text` / `prompt` |
   | `[negativo]` | Codificador de texto negativo | `text` / `prompt` |
   | `[seed]` | KSampler o el nodo de ruido | `seed` / `noise_seed` |
   | `[imagen]`, `[imagen2]`… | Load Image (uno por imagen, en el orden de `--imagen`) | `image` |
   | `[audio]` | Load Audio | `audio` |
   | `[ancho]`, `[alto]` | Nodo de latente vacío o de tamaño | `width`, `height` |
   | `[frames]` | Nodo de latente de video | `length` (o `frames`, `num_frames`) |

   Si el campo se llama distinto, dilo en el marcador: `[prompt:positive_prompt]`. Un nodo puede llevar dos marcadores (`Tamaño [ancho] [alto]`).
4. **Exporta en formato API.** Menú **Workflow → Export (API)** (en versiones antiguas, File → Export Workflow (API)). El JSON normal ("Save" o "Export") **no** sirve: es el de la interfaz.
5. **Guárdalo en `flujos/`** de tu carpeta de trabajo con el nombre que usa el agente.
6. **Compruébalo sin generar:**

   ```bash
   python scripts/comfy.py flujos/imagen-editar.json --inspeccionar
   ```

   Lista cada nodo marcado y el campo que tocaría. Si falta un marcador o el campo no se reconoce, lo dice.

## Nombres que espera el agente

| Archivo | Intención | Marcadores mínimos |
|---|---|---|
| `imagen-generar.json` | `imagen.generar` | `[prompt]`, `[seed]`, `[ancho]`, `[alto]` |
| `imagen-editar.json` | `imagen.editar`, `identidad.referencia` | `[prompt]`, `[imagen]` (y `[imagen2]`… si la plantilla acepta varias), `[seed]` |
| `imagen-escalar.json` | `imagen.escalar` | `[imagen]` |
| `imagen-expandir.json` | `imagen.expandir` | `[imagen]`, `[prompt]` |
| `video-desde-imagen.json` | `video.desde_imagen` | `[prompt]`, `[imagen]`, `[seed]`, `[frames]` |
| `video-desde-texto.json` | `video.desde_texto` | `[prompt]`, `[seed]`, `[frames]` |
| `video-copiar-movimiento.json` | `video.copiar_movimiento` | `[imagen]` y el video de movimiento con `--archivo NODO.campo=ruta` |
| `avatar-hablar.json` | `video.ugc`, avatar con voz | `[imagen]`, `[audio]`, `[prompt]` |

Para entradas que no son imagen ni audio (por ejemplo el video de referencia de Wan 2.2 Animate), `comfy.py` las sube con `--archivo <id-nodo>.<campo>=<ruta>`. El id del nodo lo ves con `--inspeccionar` o en el propio JSON.

## Qué hace `comfy.py` con el flujo

1. Lee el JSON y comprueba que sea formato API.
2. Pone el texto de `--prompt-archivo` y `--negativo-archivo`, la semilla (`--seed 42` o `--seed azar`), el tamaño y los cuadros en los nodos marcados.
3. Sube imágenes y audios a la carpeta `input` de ComfyUI (`POST /upload/image`) y pone el nombre devuelto en el nodo.
4. Encola con `POST /prompt`, espera con `GET /history/<id>` y baja las salidas con `GET /view` a `--salida`.
5. Deja `comfy-<id>.json` con flujo, servidor, semilla y archivos (sin el texto del prompt).

Errores típicos:

| Mensaje | Qué pasa |
|---|---|
| "Ese JSON es el flujo de la interfaz" | Exportaste con Save/Export normal. Usa **Export (API)** |
| "No encontré ComfyUI" | No está abierto, o usa otro puerto: `--servidor http://127.0.0.1:<puerto>` |
| `HTTP 400 … nodo N (…)` | ComfyUI rechazó el flujo: falta un modelo, un nodo personalizado o un valor no válido. El mensaje dice qué nodo |
| "Terminó, pero el flujo no guardó salidas" | Al flujo le falta un nodo Save Image o Save Video |

## Nodos personalizados

Algunas rutas (InfiniteTalk con los nodos de Kijai, SeedVR2) necesitan nodos de la comunidad que se instalan con ComfyUI Manager. Instálalos tú desde la interfaz y solo de repositorios conocidos; el agente no instala nodos.
