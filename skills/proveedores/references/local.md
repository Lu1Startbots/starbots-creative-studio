# Local y abierto (sin Higgsfield)

Cómo se ejecuta cada intención con **modelos abiertos**: en tu PC con ComfyUI (o WanGP), o en un host que cobra solo lo que generas. Es la ruta para quien no quiere o no puede pagar una suscripción: imagen fotorrealista, video y avatar que habla, con pesos descargables. Añadido en la edición Starbots; documentación leída el **2026-12-15**.

Clave de proveedor: **`local`** (también cubre el modo "por uso", porque corre los mismos modelos).

**En corto:** fuerte en imagen (generar y editar con la foto real), video desde imagen, avatar que habla con un audio y voz en español. Débil, o sin flujo guiado, en reemplazo de objetos en video, reencuadre generativo, identidad entrenada y análisis. Qué modelo, cuánta VRAM y qué licencia: `modelos-abiertos.md`, en esta misma carpeta. Cómo instalar y preparar los flujos: skill `estudio-local`.

## Detección

| Vía | Cómo se detecta |
|---|---|
| Script | `python scripts/doctor.py --json` (desde la raíz del plugin): GPU y VRAM, ffmpeg, Pillow, ComfyUI corriendo y nivel recomendado (`local-pro`, `local-ligero`, `por-uso`). No instala ni descarga nada |
| ComfyUI | Responde `GET /system_stats` en `http://127.0.0.1:8188` (portable o instalación manual) o en `http://127.0.0.1:8000` (puerto de ComfyUI Desktop). `doctor.py` y `comfy.py` prueban los dos |
| Flujos | Archivos `.json` exportados en formato API dentro de `flujos/` en la carpeta de trabajo de la persona (ver "Flujos" abajo). Sin flujo no se puede generar esa intención en local |
| MCP | Patrón amplio: `mcp__.*([Cc]omfy\|[Ww]an[Gg][Pp]).*__`. WanGP anuncia un servidor MCP en su README; no se probó su lista de herramientas: si aparece, léele el esquema antes de usarlo |
| CLI | `command -v comfy` (comfy-cli, opcional: sirve para bajar plantillas con `comfy templates`). Para generar no hace falta |
| Por uso | `[ -n "$FAL_KEY" ] && echo sí` (fal, nombre oficial), `[ -n "$REPLICATE_API_TOKEN" ] && echo sí` (Replicate, nombre oficial), `[ -n "$RUNWARE_API_KEY" ] && echo sí` (Runware: **convención de este plugin**, sin verificar). Nunca imprimas el valor |

### Llamar a ComfyUI sin pegar el prompt en el comando

Mismo principio que en los otros proveedores: el prompt va a un archivo con heredoc entre comillas, y el script lo lee de ahí.

```bash
cat > /ruta/abs/trabajo/<carpeta>/prompt.txt <<'EOF'
…el prompt, tal cual…
EOF

python /ruta/abs/al/plugin/scripts/comfy.py /ruta/abs/flujos/imagen-editar.json \
  --prompt-archivo /ruta/abs/trabajo/<carpeta>/prompt.txt \
  --imagen /ruta/abs/entrada/producto.png \
  --seed azar --ancho 1080 --alto 1350 \
  --salida /ruta/abs/trabajo/<carpeta>
```

- Antes de la primera vez con un flujo: `comfy.py <flujo> --inspeccionar` dice qué nodos tienen marcador y qué campo tocaría, sin generar.
- Las imágenes y audios se suben a la carpeta `input` de **ese** ComfyUI (por defecto, tu máquina). Si `--servidor` apunta a otra máquina, el script avisa.
- El resultado se descarga a `--salida`, junto con `comfy-<id>.json` (flujo, semilla, archivos; sin el texto del prompt, que ya está en `prompts.md`).
- Si tarda más que `--espera` (30 min por defecto), el trabajo sigue en la cola de ComfyUI: se recoge después de su carpeta `output`.

### Por uso

Los hosts tienen su SDK o API propia y su catálogo cambia seguido; este plugin no trae un cliente para cada uno. Si la persona elige por uso: busca el modelo en el catálogo del host (`modelos-abiertos.md` dice cuáles lo tienen), lee la página del modelo y llama con el patrón seguro de `nuevo-proveedor.md` (prompt en archivo, `jq --arg`, llave solo desde la variable en el header). No inventes el id del modelo en el host: cópialo de su página.

## Flujos

Un flujo por intención, exportado por la persona desde una **plantilla oficial** de ComfyUI (navegador de plantillas, o `comfy templates`) y con los nodos marcados por título. Nombres que usa el agente:

| Archivo en `flujos/` | Intención | Plantilla de partida (nombre aproximado en el navegador de ComfyUI) |
|---|---|---|
| `imagen-generar.json` | `imagen.generar` | Z-Image Turbo, o Qwen-Image |
| `imagen-editar.json` | `imagen.editar`, `identidad.referencia` | Qwen-Image-Edit (2511) |
| `imagen-escalar.json` | `imagen.escalar` | Upscale con modelo (Load Upscale Model + Upscale Image (using Model)) |
| `imagen-expandir.json` | `imagen.expandir` | Outpainting (Pad Image for Outpainting) |
| `video-desde-imagen.json` | `video.desde_imagen` | Wan 2.2 imagen a video (14B o 5B) |
| `video-desde-texto.json` | `video.desde_texto` | Wan 2.2 texto a video (14B o 5B) |
| `video-copiar-movimiento.json` | `video.copiar_movimiento` | Wan 2.2 Animate |
| `avatar-hablar.json` | `video.ugc`, avatar con voz | Wan 2.2 S2V (foto + audio), o InfiniteTalk vía WanGP o nodos de Kijai |

Marcadores en el título del nodo: `[prompt]`, `[negativo]`, `[seed]`, `[imagen]`, `[imagen2]`…, `[audio]`, `[ancho]`, `[alto]`, `[frames]`; si el campo tiene otro nombre, `[prompt:campo]`. Paso a paso en `skills/estudio-local/references/flujos-api.md`.

Si falta el flujo de una intención: dilo, explica en dos líneas cómo exportarlo, y ofrece la ruta por uso o el proveedor de pago para esa pieza. No improvises un JSON de ComfyUI a mano.

## Tabla intención → herramienta

| Intención | En local (ComfyUI / WanGP / herramienta) | Por uso | Notas |
|---|---|---|---|
| `media.subir` | `comfy.py --imagen / --audio / --archivo` sube a `POST /upload/image` | Subida del host o URL pública que la persona ya tenga | Nada se sube a un tercero en la ruta local |
| `imagen.generar` | `imagen-generar.json` (Z-Image Turbo o Qwen-Image-2512) | fal / Replicate (Z-Image Turbo, Qwen-Image) | Z-Image Turbo: 8 pasos, fotorrealista. Qwen-Image: texto largo dentro de la imagen |
| `imagen.editar` | `imagen-editar.json` (Qwen-Image-Edit-2511) con `[imagen]`, `[imagen2]`… | fal / Replicate (Qwen-Image-Edit) | Producto real: la foto entra como referencia. Compara siempre contra el producto real |
| `imagen.quitar_fondo` | [rembg](https://github.com/danielgatis/rembg) (MIT): `rembg i entrada.png salida.png`; modelo BiRefNet (MIT) para bordes finos | Hosts con BiRefNet | **Recorta**, no regenera. RMBG-2.0 de BRIA es CC BY-NC 4.0 (no comercial): no se usa por defecto |
| `imagen.expandir` | `imagen-expandir.json` (Pad Image for Outpainting + modelo de inpaint) | Host con outpainting | Aproximado con Qwen-Image-Edit poniendo la imagen en un lienzo mayor: puede retocar el original |
| `imagen.escalar` | `imagen-escalar.json` con un modelo 4x (p. ej. Real-ESRGAN, BSD-3) | Host con upscale | Escala sin regenerar; no inventa detalle |
| `imagen.reiluminar` | Aproximado: `imagen-editar.json` con la luz nueva en el prompt | — | Regenera: riesgo para etiqueta y forma. IC-Light (Apache-2.0) existe pero su integración actual en ComfyUI no se verificó. Para producto real, Magnific |
| `video.desde_imagen` | `video-desde-imagen.json` (Wan 2.2 I2V-A14B o TI2V-5B) con `[imagen]`, `[prompt]`, `[frames]`; o WanGP | fal / Replicate (Wan 2.2), Runware (LTX-2.x) | La ruta principal para animar producto o personaje |
| `video.desde_texto` | `video-desde-texto.json` (Wan 2.2 T2V-A14B o TI2V-5B); LTX-2.x si hace falta audio | fal / Replicate / Runware | LTX-2.x: licencia con umbral de ingresos (ver `modelos-abiertos.md`) |
| `video.copiar_movimiento` | `video-copiar-movimiento.json` (Wan 2.2 Animate): personaje + video de movimiento | Host con Wan 2.2 Animate | Para **personas o personajes**. El video de referencia es de la persona o con permiso |
| `video.reemplazar_objeto` | **Sin ruta fiable en local.** Wan 2.2 Animate reemplaza personajes, no productos | — | Aproximación: editar un cuadro con `imagen.editar` y volver a animarlo con `video.desde_imagen`. Si tiene que ser el mismo video, deriva a Higgsfield |
| `video.reencuadrar` | Recorte con ffmpeg (no generativo: pierde bordes) | — | Reencuadre que **inventa** bordes: deriva a Higgsfield |
| `video.escalar` | SeedVR2 (Apache-2.0) con el nodo [ComfyUI-SeedVR2_VideoUpscaler](https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler) (Apache-2.0) | Host con SeedVR2 | Pesado en VRAM; sin cifra oficial |
| `identidad.entrenada` | **No soportado** en este plugin | — | Entrenar un LoRA es posible con herramientas aparte, pero no se automatiza aquí. Deriva a Higgsfield (Soul) |
| `identidad.referencia` | Imagen ancla guardada en `marca/avatar/` y pasada como `[imagen]` en cada llamada (Qwen-Image-Edit-2511 para imagen; Wan 2.2 I2V, S2V o InfiniteTalk para video) | Igual, en el host | Consistencia buena en Qwen-Image-Edit-2511 según su ficha; para series largas, revisa cara a cara |
| `voz.crear` | Chatterbox: clona con un audio corto de referencia (`audio_prompt_path`) | — | **Solo con la voz de quien la presta y con su permiso** (regla del agente). Kokoro no clona |
| `voz.hablar` | Kokoro (`lang_code='e'`, voces `ef_dora`, `em_alex`, `em_santa`; corre en CPU) o Chatterbox Multilingual (`language_id="es"`) | Hosts con Chatterbox o Kokoro | Prueba el acento antes de una serie: hay packs es-mx-latam y es-es de Chatterbox |
| `voz.doblar` | Aproximado en cuatro pasos: transcribir (Whisper, MIT) → traducir (el agente) → `voz.hablar` con la voz propia → labios con MuseTalk, LatentSync o InfiniteTalk | — | Más trabajo que un doblaje guiado; dilo antes |
| `video.ugc` | Sin flujo guiado: `identidad.referencia` + `voz.hablar` + `avatar-hablar.json` (foto + audio → persona hablando) | Host con InfiniteTalk o Wan 2.2 S2V | Ver capacidad 7 |
| `analisis.video` | Aproximado: ffmpeg saca un cuadro por cambio de escena (`-vf "select='gt(scene,0.3)'" -fps_mode vfr`) y el agente los mira | — | Sin modelo de análisis dedicado |
| `analisis.prediccion` | **No soportado** | — | No hay modelo abierto fiable. No se inventa una cifra; deriva a Higgsfield |
| `costo.consultar` | No hay costo por llamada: el costo es tiempo de GPU y luz | Precio en la página del modelo en el host | Ver Costo informativo |

## No soportado

| Intención | A dónde derivar |
|---|---|
| `identidad.entrenada` | Higgsfield (Soul). En local, `identidad.referencia` con una buena imagen ancla cubre la mayoría de casos |
| `analisis.prediccion` | Higgsfield. Sin proveedor, no hay predicción: se dice así |
| `video.reemplazar_objeto` (mismo video, otro producto) | Higgsfield. Aproximación local: editar un cuadro y reanimarlo (es otro video, no el mismo) |
| `video.reencuadrar` generativo | Higgsfield. En local solo recorte |

"Aproximado" en la tabla significa que se llega al resultado con otra intención y con riesgo para la fidelidad: dilo a la persona antes de generar.

## En `marca/avatar.json`

Clave de proveedor: `"local"`. No hay identidad guardada en un servidor ni entrenamiento: la `referencia` es la ruta (relativa a la carpeta de trabajo) de la imagen ancla, y la voz es el nombre de una voz de Kokoro o la ruta del audio de referencia para Chatterbox.

```json
{
  "identidades": {
    "local": {
      "referencia": {
        "id": "marca/avatar/ancla.png",
        "nombreEnProveedor": "imagen ancla en el nodo [imagen]",
        "modelosCompatibles": ["qwen-image-edit-2511", "wan2.2-i2v-a14b", "wan2.2-s2v-14b", "infinitetalk"],
        "estado": "lista",
        "creadoEn": "2026-12-15T12:00:00Z"
      }
    }
  },
  "voces": {
    "local": {
      "id": "marca/avatar/voz-referencia.wav",
      "tipo": "chatterbox-referencia",
      "esVozPropia": true,
      "nota": "Clonada con permiso explícito de quien presta la voz"
    }
  }
}
```

- Voz de fábrica de Kokoro: `{ "id": "ef_dora", "tipo": "kokoro", "esVozPropia": false }`.
- La imagen ancla y el audio de referencia viven en `marca/avatar/`, que el `.gitignore` del plugin ya excluye (carpeta `marca/`).
- Para video, la imagen ancla entra como `[imagen]`; para imagen, como `[imagen]` o `[imagen2]` junto a la escena.

## Capacidades especiales

| # | Pregunta | En local |
|---|---|---|
| 1 | ¿Flujo guiado de fotografía de producto? | **No.** Se hace con `imagen-editar.json` (Qwen-Image-Edit-2511) y las recetas de `producto` |
| 2 | ¿Reemplazo de objeto en video? | **No** de forma fiable (ver No soportado) |
| 3 | ¿Plantillas o presets de movimiento? | **No** como presets con nombre. El movimiento va en el prompt (bloque de cámara y acción de `direccion-de-arte`) o se copia de un video con Wan 2.2 Animate |
| 4 | Proporciones y límites | Imagen: el tamaño se pide directo con `--ancho` y `--alto` (cada modelo prefiere múltiplos de 16 o de 32; usa los tamaños de la plantilla como guía). Video Wan 2.2: 480p o 720p y duración en cuadros (`--frames`); los clips largos se encadenan. Reencuadre de video: solo recorte |
| 5 | ¿`imagen.escalar` pide ancho/alto de origen? | No: el modelo escala por un factor fijo (2x o 4x según el modelo) |
| 6 | ¿Ruta de copiar movimiento mantenida? | Wan 2.2 Animate (y Animate-2), plantilla oficial de ComfyUI. LivePortrait sirve para gestos de un retrato, con la nota de licencia de InsightFace |
| 7 | ¿Flujo guiado de UGC y de hoja de personaje? | **No** guiado. UGC = imagen ancla + voz + `avatar-hablar.json`. Hoja de personaje = varias llamadas a `imagen-editar.json` con la misma ancla (frente, perfil, tres cuartos) |
| 8 | ¿Flujo para multiplicar un video propio? | **No.** Se multiplica cambiando prompt y semilla sobre el mismo flujo |

## Costo informativo

- **Local:** no hay costo por generación ni saldo. Lo que cuesta es tiempo (de segundos en imagen a muchos minutos en video, según GPU) y electricidad. Dilo así en `costo.md`: "local, sin costo por llamada".
- **Por uso:** cada host cobra por imagen, por segundo de video o por segundo de GPU. El precio está en la página de cada modelo; no lo escribas de memoria. Saldo y consumo: en el panel del host.
- **Qué mueve el tiempo (local) o el precio (por uso):** resolución, cuadros, pasos de muestreo y tamaño del modelo (14B contra 5B).
- No hay cupos gratuitos que proteger en local. En un host, si la persona tiene créditos de prueba, no los gastes sin que lo diga (regla 3).

## Particularidades

- **Primera corrida lenta:** cada plantilla descarga sus modelos la primera vez (varios GB). Avisa antes y deja que la persona lo haga desde ComfyUI; el agente no descarga modelos por su cuenta.
- **Sin memoria suficiente** (error de "out of memory"): baja resolución o cuadros, usa la variante fp8 o GGUF, o pasa ese trabajo a por uso. No reintentes igual.
- **El JSON de la interfaz no sirve:** tiene que ser el de **Export (API)**. `comfy.py` lo detecta y lo dice.
- **Licencias:** antes de entregar trabajo comercial, mira la fila del modelo en `modelos-abiertos.md`. Ojo con Qwen-Image-2.1 (no comercial), FLUX.2 [dev] (no comercial), LTX-2.x (umbral de ingresos) y HunyuanVideo 1.5 (no vale en UE, Reino Unido ni Corea del Sur).
- **Apps de terceros:** no se recomiendan forks que se anuncian como "sin censura" o "sin restricciones". Las reglas del agente (consentimiento, menores, figuras públicas) valen igual en local.
- **Nada en este plugin borra modelos, ni cambia ajustes de ComfyUI o de WanGP.** Si hace falta, se le explica a la persona cómo hacerlo.
- **Marca de agua:** las piezas finales pasan por `scripts/marca_agua.py` (activa por defecto; se apaga en `marca.json` o con `--desactivar`).

## Fuentes

- https://docs.comfy.org — instalación de Comfy Desktop, nodos `Load Upscale Model`, `Upscale Image (using Model)`, `Pad Image for Outpainting`, `LoadAudio`, tutoriales de Wan 2.2 (I2V, S2V, Animate) y rutas del servidor (`/prompt`, `/upload/image`, `/history`, `/view`, `/system_stats`). Consultado 2026-12-15.
- https://github.com/Comfy-Org/ComfyUI — licencia GPL-3.0. Consultado 2026-12-15.
- https://github.com/deepbeepmeep/WanGP — requisitos mínimos, modelos incluidos, licencia WanGP Community License 2.0. Consultado 2026-12-15.
- https://github.com/danielgatis/rembg (MIT), https://github.com/ZhengPeng7/BiRefNet (MIT), https://huggingface.co/briaai/RMBG-2.0 (CC BY-NC 4.0), https://github.com/xinntao/Real-ESRGAN (BSD-3), https://github.com/ByteDance-Seed/SeedVR y SeedVR2 (Apache-2.0), https://github.com/lllyasviel/IC-Light (Apache-2.0), https://github.com/openai/whisper (MIT). Consultado 2026-12-15.
- Fichas y licencias de los modelos: ver Fuentes en `modelos-abiertos.md`.

**Sin verificar:** herramientas del MCP de WanGP; nombre oficial de la variable de Runware; integración actual de IC-Light en ComfyUI; que la subida de audio por `/upload/image` funcione igual en todas las versiones de ComfyUI (es la ruta que usa su interfaz, y `comfy.py` se probó contra un servidor simulado, no contra un ComfyUI real); nombres exactos de las plantillas en el navegador, que cambian entre versiones.
