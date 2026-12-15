---
name: estudio-local
description: Monta y usa tu estudio de IA gratis en tu propia PC con modelos abiertos (ComfyUI, WanGP, Wan 2.2, Qwen-Image, Z-Image, InfiniteTalk, Chatterbox, Kokoro), sin pagar Higgsfield. Úsala si preguntas "¿lo puedo hacer gratis?", "¿mi PC sirve?", "instala ComfyUI", "sin Higgsfield", "en local", "qué modelo uso con mi tarjeta", "cómo exporto el flujo", o cuando el agente necesita un flujo de ComfyUI que todavía no existe. También dice cuándo conviene pagar por uso en vez de generar en local.
license: MIT
---
<!-- Starbots Creative Studio · edición Starbots · Copyright (c) 2026 Starbots (Luis Rendón) · MIT -->

# Estudio local: imagen, video y avatar sin suscripción

Las otras skills dicen **qué** hacer. Esta deja tu máquina lista para hacerlo **gratis**: revisa si tu PC da, instala ComfyUI, elige el modelo según tu tarjeta, exporta los flujos que usa el agente y te dice cuándo sale mejor pagar por uso. La ejecución (qué herramienta para cada intención) está en `skills/proveedores/references/local.md`.

Lo que no cambia: las reglas del agente sobre personas reales, consentimiento, menores, figuras públicas y testimonios valen igual en local. Que el modelo corra en tu PC no las relaja.

## Cuándo se activa

- La persona pregunta si puede generar gratis, si su PC sirve, cómo instalar ComfyUI o qué modelo usar.
- No hay proveedor de pago conectado y la persona quiere generar, no solo recibir prompts.
- El agente va a la ruta local y falta un flujo en `flujos/`.

## 1. ¿Tu PC da? (un comando)

Desde la carpeta del plugin, en una terminal (Windows: PowerShell; macOS: Terminal):

```bash
python scripts/doctor.py
```

No instala ni descarga nada. Dice tu GPU y su VRAM, RAM, disco libre, si hay ffmpeg y Pillow, si ComfyUI está abierto y un nivel:

| Nivel | Qué tienes | Qué te conviene |
|---|---|---|
| `local-pro` | GPU NVIDIA de 16 GB o más | Imagen, video y avatar en tu PC |
| `local-ligero` | NVIDIA de 6 a 15 GB, o Mac con Apple Silicon | Imagen en local; video corto con modelos ligeros o WanGP; avatar mejor por uso |
| `por-uso` | Sin GPU dedicada, o menos de 6 GB | Los mismos modelos en un host que cobra solo lo que generas |

Los umbrales son orientativos (de este plugin, no de los fabricantes). La VRAM oficial de cada modelo, cuando existe, está en `skills/proveedores/references/modelos-abiertos.md`.

## 2. Instala lo necesario

Paso a paso en `references/instalar.md`:

- **ComfyUI Desktop** (Windows y macOS con Apple Silicon): la vía más simple. O la **versión portable** en Windows.
- **WanGP**, si tu tarjeta es modesta (anuncia modelos desde 4 GB de VRAM) o prefieres una app de pestañas en vez de nodos.
- **ffmpeg** y **Pillow**, para la marca de agua y para montar piezas.
- Voz: **Kokoro** o **Chatterbox** con `pip`, si vas a hacer voz en off o avatar.

El agente no instala programas ni descarga modelos por su cuenta: te dice el paso y lo haces tú (son descargas de varios GB y entran en tu disco).

## 3. Elige el modelo según tu tarjeta

| Quieres | `local-pro` | `local-ligero` | Sin GPU |
|---|---|---|---|
| Imagen nueva | Qwen-Image-2512 o Z-Image Turbo | Z-Image Turbo (fp8 o GGUF si no cabe) | Por uso |
| Editar con la foto real (producto, persona) | Qwen-Image-Edit-2511 | Qwen-Image-Edit-2511 en GGUF, o por uso | Por uso |
| Quitar fondo | rembg con BiRefNet | rembg con BiRefNet | rembg en CPU |
| Escalar imagen | Upscale con modelo 4x | Upscale con modelo 4x | Por uso |
| Video desde imagen | Wan 2.2 I2V-A14B (fp8) o TI2V-5B | Wan 2.2 TI2V-5B a 480p, o WanGP | Por uso |
| Video con audio sincronizado | LTX-2.x (mira su licencia) | Por uso | Por uso |
| Persona hablando con un audio | InfiniteTalk o Wan 2.2 S2V | InfiniteTalk en WanGP (modo de poca VRAM) o por uso | Por uso |
| Labios sobre un video existente | MuseTalk o LatentSync | MuseTalk | Por uso |
| Voz en off | Kokoro o Chatterbox | Kokoro o Chatterbox | Kokoro en CPU |

Antes de un trabajo comercial, la **licencia** manda más que la calidad: revisa la fila del modelo en `modelos-abiertos.md` (hay modelos que no permiten uso comercial, o que lo limitan por ingresos o por país).

## 4. Prepara los flujos que usa el agente

El agente corre ComfyUI con `scripts/comfy.py`, que necesita un flujo **en formato API** por intención, con los nodos clave marcados en el título (`[prompt]`, `[imagen]`, `[seed]`…). Se hace una vez por flujo:

1. Abre la plantilla oficial en ComfyUI y córrela una vez a mano (descarga sus modelos).
2. Marca los nodos.
3. Exporta con **Export (API)** y guárdalo en `flujos/` con el nombre que espera el agente (`imagen-generar.json`, `imagen-editar.json`, `video-desde-imagen.json`…).
4. Comprueba: `python scripts/comfy.py flujos/<archivo>.json --inspeccionar`.

Detalle, nombres de archivo y marcadores en `references/flujos-api.md`.

## 5. Escribe prompts para modelos abiertos

Los bloques de `direccion-de-arte` sirven igual. Cambian algunos detalles (inglés suele rendir mejor, el negativo no siempre cuenta, el movimiento se describe distinto): `references/prompts-abiertos.md`.

## 6. Genera, revisa y marca

1. El agente escribe el prompt a un archivo y llama a `comfy.py` con las rutas de entrada y la carpeta de trabajo.
2. Revisa el resultado como siempre (fidelidad del producto, manos, texto, cara).
3. Al entregar, `scripts/marca_agua.py` pone el símbolo de Starbots abajo a la derecha (o tu logo, o nada si lo apagaste en `marca.json`).

## 7. ¿Local o pagar por uso?

Regla corta: **local** si `doctor.py` dice `local-pro` (o `local-ligero` para imagen) y no hay prisa; **por uso** si no hay GPU, si el video es largo y tu tarjeta tardaría horas, si necesitas muchas variantes ya, o si el modelo no cabe. **Premium** (Higgsfield, Magnific, OpenAI) cuando la intención no tiene ruta abierta fiable: reemplazar un producto dentro del mismo video, reencuadrar inventando bordes, identidad entrenada, predicción de rendimiento. Criterios completos en `references/cuando-pagar.md`.

## Qué no hace esta skill

- No instala nada, no descarga modelos ni cambia ajustes de ComfyUI o WanGP por su cuenta: te dice cómo.
- No recomienda versiones "sin censura" de ninguna app.
- No promete tiempos: dependen de tu GPU, la resolución y los cuadros.
