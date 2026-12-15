# Instalar el estudio local

Cada bloque dice **dónde** se corre. Nada de esto lo hace el agente por su cuenta: son instaladores y descargas grandes que entran en tu disco. Comprobado en la documentación oficial el 2026-12-15; los instaladores cambian, así que si algo no coincide, manda la página oficial.

## 0. Antes de nada

En la carpeta del plugin:

- **Windows:** abre PowerShell (tecla Windows, escribe "PowerShell", Enter) y ve a la carpeta del plugin con `cd`.
- **macOS:** abre Terminal (Cmd + Espacio, "Terminal") y ve a la carpeta del plugin con `cd`.

```bash
python scripts/doctor.py
```

Si dice `por-uso`, puedes saltarte ComfyUI y WanGP: lee `cuando-pagar.md`.

## 1. ComfyUI Desktop (recomendado)

Página oficial: https://www.comfy.org/download · documentación: https://docs.comfy.org

Requisitos según su documentación:

| | Windows | macOS |
|---|---|---|
| Sistema | Windows 10 o posterior, x64 o ARM64 | macOS 13 o posterior, **Apple Silicon** (M1 o posterior) |
| GPU | NVIDIA recomendada | La del chip (Metal) |
| RAM | 8 GB mínimo, 16 GB recomendado | Igual |
| Disco | Unos 5 GB para la app, **más los modelos** (cada modelo de video pesa decenas de GB) | Igual |

Pasos:

1. Descarga el instalador de tu sistema desde la página oficial y ábrelo.
2. En el primer arranque elige la GPU y la carpeta de instalación. Por defecto los modelos, entradas y salidas quedan en `%LOCALAPPDATA%\Comfy-Desktop\ComfyUI-Shared\` (Windows) o `~/ComfyUI-Shared/` (macOS). Si tienes otro disco con más espacio, elígelo ahí.
3. Abre una plantilla (menú **Plantillas / Templates**), por ejemplo Z-Image Turbo, y dale a Ejecutar: te pedirá descargar los modelos que faltan.

Puerto: la Desktop antigua servía en `http://127.0.0.1:8000` y la actual lo conserva al migrar. `doctor.py` y `comfy.py` prueban `8000` y `8188`. Si usas otro, pásalo con `--servidor http://127.0.0.1:<puerto>`.

**Seguridad:** ComfyUI no tiene contraseña. No lo abras a la red (`--listen`) salvo que sepas lo que haces.

## 2. ComfyUI portable (Windows, alternativa)

Para quien prefiere una carpeta autocontenida:

1. Descarga el paquete que corresponda a tu tarjeta desde https://docs.comfy.org/installation/comfyui_portable_windows (NVIDIA moderna, NVIDIA serie 10, AMD).
2. Descomprímelo con 7-Zip.
3. Doble clic en `run_nvidia_gpu.bat`. Abre en `http://127.0.0.1:8188`.

Los modelos van en `ComfyUI_windows_portable/ComfyUI/models/`.

## 3. WanGP (GPU modestas)

Repositorio: https://github.com/deepbeepmeep/WanGP

- Según su README funciona "with as little as 4 GB of VRAM and 8 GB of RAM" para algunos modelos, en Windows y Linux con NVIDIA (y AMD RDNA2 a RDNA4).
- Trae, entre otros, Wan, InfiniteTalk, Qwen Image Edit, LTX y Hunyuan en una interfaz de pestañas.
- Instalación: el README ofrece instalador para Windows, scripts, Pinokio o instalación manual con `git clone`. Sigue la opción que el README marque como recomendada en ese momento.
- **Licencia (WanGP Community License 2.0):** gratis, también dentro de una empresa, y puedes vender lo que generas (te pide dar crédito a WanGP cuando vendes una salida). No puedes revender WanGP ni ofrecerlo como servicio o API de pago sin licencia aparte.

WanGP no tiene el API de ComfyUI: `comfy.py` no lo maneja. Con WanGP, el agente te entrega el prompt y los ajustes y tú generas en su interfaz.

## 4. ffmpeg y Pillow

Para la marca de agua y el montaje:

- **Windows (PowerShell):** `winget install Gyan.FFmpeg` y luego `python -m pip install pillow`.
- **macOS (Terminal):** `brew install ffmpeg` y luego `python3 -m pip install pillow`.

Vuelve a correr `python scripts/doctor.py` para confirmar.

## 5. Voz (opcional)

En una terminal con Python 3.10 o posterior (mejor en un entorno virtual):

- **Kokoro** (ligero, también en CPU): `pip install kokoro soundfile`. Para español usa `lang_code='e'` y una voz `ef_dora`, `em_alex` o `em_santa`. El README pide `espeak-ng` para algunos idiomas: en Windows, el instalador de espeak-ng; en macOS, `brew install espeak-ng`.
- **Chatterbox** (clona una voz con un audio corto; con GPU va mucho más rápido): `pip install chatterbox-tts`. Para español, el modelo multilingüe con `language_id="es"` o los packs `es-mx-latam` y `es-es` de Resemble AI.

Clonar una voz: **solo la de quien la presta, con su permiso**, igual que con cualquier proveedor.

## 6. Quitar fondo (opcional)

`pip install "rembg[cpu,cli]"` (o `rembg[gpu,cli]` con NVIDIA). Uso: `rembg i entrada.png salida.png`. La primera vez descarga su modelo.

## Problemas comunes

| Síntoma | Qué hacer |
|---|---|
| `doctor.py` no ve tu NVIDIA | Instala o actualiza el driver de NVIDIA; comprueba que `nvidia-smi` funciona en la terminal |
| "Out of memory" al generar | Baja resolución o cuadros, usa la variante fp8/GGUF del modelo, cierra otras apps que usen la GPU, o pasa ese trabajo a por uso |
| La plantilla pide modelos que no encuentras | Usa el botón de descarga de la propia plantilla; los enlaces vienen de la fuente oficial |
| `comfy.py` no encuentra ComfyUI | Ábrelo y mira el puerto en su ventana o ajustes; pásalo con `--servidor` |
