# Prompts para modelos abiertos

Los 11 bloques de `direccion-de-arte` sirven igual: sujeto, escena, luz, cámara, estilo, lo que no cambia. Lo que sigue son los ajustes que cambian con modelos abiertos. Fuentes: fichas oficiales y README de cada modelo (2026-12-15).

## Generales

- **Idioma:** escribe el prompt en **inglés** salvo que la ficha diga que el modelo entiende bien el español. Qwen-Image y Z-Image anuncian buen texto en inglés y chino dentro de la imagen; para letras en español, mejor imagen limpia y texto encima (regla de oficio).
- **Una idea por frase.** Sujeto → acción → escena → luz → cámara → estilo, en frases cortas.
- **Semilla:** guarda la que funcionó (`comfy-<id>.json` la registra). Para variar, cambia la semilla antes que el prompt; para corregir, cambia el prompt y deja la semilla.
- **Pocas y revisa:** dos o tres variantes, elige, y sigue desde la buena.

## Imagen

**Z-Image Turbo.** Funciona con 8 pasos y sin guía (su ficha usa `guidance_scale=0.0` en el modelo Turbo), así que el **prompt negativo prácticamente no cuenta**: lo que no quieres se evita describiendo bien lo que sí quieres. Prompts descriptivos y concretos, como una ficha de fotografía.

**Qwen-Image-2512.** Bueno con texto largo y legible dentro de la imagen. Pon el texto exacto entre comillas dentro del prompt.

**Qwen-Image-Edit-2511 (editar con la foto real).** Instrucción directa sobre lo que cambia y lo que se queda:

> Place the product from image 1 on a light concrete surface, soft side light from the left, shallow depth of field. Keep the label, shape, colors and proportions of the product exactly as in image 1.

- Nombra las imágenes por orden ("image 1", "image 2") si pasas varias.
- Repite al final lo que **no** debe cambiar (etiqueta, forma, cara).
- Compara siempre contra el producto real antes de entregar.

## Video (Wan 2.2)

Wan 2.2 se entrenó con etiquetas de luz, composición, contraste y color, así que responde bien a lenguaje de cine:

- **Imagen a video:** describe **solo el movimiento** y la cámara; lo que se ve ya está en la imagen. "The camera slowly dollies in while the bottle rotates a quarter turn; condensation drops roll down the glass; soft studio light."
- **Texto a video:** sujeto, acción, escena, luz, plano y movimiento de cámara, en ese orden.
- **Duración:** se pide en cuadros (`--frames`); segundos = cuadros ÷ fps de la plantilla (TI2V-5B sale a 24 fps). Unos segundos por clip. Clips largos: encadena varios o usa un host por uso.
- **Producto:** movimientos simples (giro, acercamiento, luz que pasa). Los movimientos complejos deforman etiquetas.

## Avatar y voz

- **Persona hablando (InfiniteTalk, Wan 2.2 S2V):** imagen ancla de frente, bien iluminada, boca visible; audio limpio, sin música. El prompt describe gesto y encuadre ("medium shot, natural head movements, friendly expression"), no lo que dice: eso lo pone el audio.
- **Voz (Kokoro, Chatterbox):** el texto es el guion tal cual. Puntuación = pausas. Escribe los números como se dicen ("veinte por ciento").
- **Clonar voz (Chatterbox):** 10 segundos de audio limpio de quien presta la voz, con su permiso.

## Lo que no se escribe

- Nombres de personas reales, marcas ajenas o estilos de artistas vivos para copiarlos.
- Términos que buscan saltarse los filtros del modelo. Las reglas del agente valen igual en local.
