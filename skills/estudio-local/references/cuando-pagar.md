# Local, por uso o premium: cuándo conviene cada uno

Tres rutas, de más barata a más cara. No hay una mejor siempre: depende de tu GPU, de la prisa y de la intención.

## Gratis en tu PC (local)

Conviene cuando:

- `doctor.py` dice `local-pro`, o `local-ligero` y es imagen.
- Vas a hacer muchas piezas parecidas (cada una no cuesta nada).
- El material es privado y prefieres que no salga de tu máquina.
- No hay prisa: un video en tu GPU puede tardar muchos minutos.

No conviene cuando el modelo no cabe ni cuantizado, o cuando cada prueba tarda tanto que se te va la tarde.

## Barato por uso (fal, Replicate, Runware, Modal)

Los **mismos modelos abiertos** (Wan 2.2, Z-Image, Qwen-Image, LTX-2.x…) en la GPU de otro. Pagas por imagen, por segundo de video o por segundo de GPU, sin suscripción.

Conviene cuando:

- `doctor.py` dice `por-uso` (sin GPU o con poca VRAM).
- Es video largo o en 720p y tu tarjeta tardaría horas.
- Necesitas muchas variantes ya.
- Quieres probar un modelo antes de descargar decenas de GB.

Cómo: una cuenta en el host, su llave exportada en tu entorno (`FAL_KEY`, `REPLICATE_API_TOKEN`), y el agente llama con el patrón seguro (prompt en archivo, llave solo en el header). Mira el precio del modelo en la página del host antes de un lote grande; este plugin no escribe precios porque cambian.

Ojo: los términos del host se suman a la licencia del modelo.

## Premium (Higgsfield, Magnific, OpenAI)

Conviene cuando la intención **no tiene ruta abierta fiable**:

- Reemplazar tu producto dentro del **mismo** video (`video.reemplazar_objeto`).
- Reencuadrar un video inventando bordes (`video.reencuadrar` generativo).
- Identidad entrenada de una persona (`identidad.entrenada`).
- Predicción de rendimiento (`analisis.prediccion`) o análisis dedicado de video.
- Flujos guiados (UGC, fotografía de producto) cuando prefieres no armarlos a mano.

## Tabla rápida

| Situación | Ruta |
|---|---|
| Foto de producto con la foto real, tengo RTX de 16 GB o más | Local (Qwen-Image-Edit-2511) |
| Foto de producto, laptop sin GPU | Por uso |
| 30 variantes de un anuncio estático | Local si tienes GPU; si no, por uso |
| Video de 5 s desde un packshot, GPU de 8 GB | WanGP en local, o por uso si tarda demasiado |
| Video de 20 s a 720p | Por uso |
| Avatar que habla con mi audio, GPU de 24 GB | Local (InfiniteTalk o Wan 2.2 S2V) |
| Cambiar el producto dentro de un video que ya grabé | Premium |
| Voz en off en español | Local (Kokoro, incluso en CPU) |
| Uso comercial con un modelo de licencia no comercial | Ni local ni por uso: cambia de modelo |
