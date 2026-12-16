<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/hero-dark-static.svg">
    <source media="(prefers-color-scheme: light) and (prefers-reduced-motion: reduce)" srcset="assets/hero-light-static.svg">
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
    <img alt="Starbots Creative Studio: imagen, video y avatares con IA, gratis en tu PC o con tu proveedor" src="assets/hero-dark.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://code.claude.com/docs/en/plugins"><img src="https://img.shields.io/badge/Claude_Code-plugin-7016EF?style=for-the-badge&labelColor=050307" alt="Plugin para Claude Code"></a>
  <a href="skills/estudio-local/SKILL.md"><img src="https://img.shields.io/badge/motor-ComfyUI_%C2%B7_modelos_abiertos-A252FA?style=for-the-badge&labelColor=050307" alt="Motor: ComfyUI y modelos abiertos"></a>
  <a href="#inicio-rápido"><img src="https://img.shields.io/badge/SO-Windows_%C2%B7_macOS-7016EF?style=for-the-badge&labelColor=050307" alt="Windows y macOS"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licencia-MIT-A252FA?style=for-the-badge&labelColor=050307" alt="Licencia MIT"></a>
  <a href="README.md"><img src="https://img.shields.io/badge/Espa%C3%B1ol_%C2%B7_English-7016EF?style=for-the-badge&labelColor=050307" alt="Español y English"></a>
</p>

<h3 align="center">Decide la imagen antes de escribirla. Y genérala sin pagar suscripción.</h3>

Starbots Creative Studio es un director de arte y productor de imagen y video con IA que vive dentro de Claude Code. Hace fotos de producto con tu producto real, avatares de marca con la misma cara y la misma voz, videos UGC, animaciones y anuncios con estructura probada. Genera **gratis en tu PC** con modelos abiertos (ComfyUI con Wan 2.2, Qwen-Image, Z-Image, InfiniteTalk), **por uso** con esos mismos modelos en la GPU de otro, o en **Higgsfield, Magnific y OpenAI** si ya los pagas. Cada pieza sale con la marca de agua de Starbots, que cambias por tu logo o apagas.

> Basado en [creative-architect](https://github.com/soyenriquerocha/creative-architect) de Enrique Rocha (@soyenriquerocha), licencia MIT. El oficio, las reglas y la capa de proveedores son suyos; esta edición añade la ruta abierta, los scripts y la marca Starbots.

<p align="center">
  <b><a href="#qué-hay-de-nuevo-en-la-edición-starbots">Novedades</a></b> ·
  <b><a href="#así-se-ve">Así se ve</a></b> ·
  <b><a href="#inicio-rápido">Inicio rápido</a></b> ·
  <b><a href="#qué-hace">Qué hace</a></b> ·
  <b><a href="#skills-y-comandos">Skills</a></b> ·
  <b><a href="#requisitos-y-costos">Requisitos</a></b> ·
  <b><a href="#marca-de-agua">Marca de agua</a></b> ·
  <b><a href="#preguntas-frecuentes">FAQ</a></b> ·
  <b><a href="README.md">English</a></b>
</p>

## Qué hay de nuevo en la edición Starbots

| | creative-architect 1.0.1 (original) | **Starbots Creative Studio 1.0.0-starbots** |
|---|---|---|
| Proveedores | Higgsfield, Magnific, OpenAI o el que añadas | Lo mismo **más `local`**: modelos abiertos en tu PC o por uso |
| Sin suscripción | Te entrega el prompt para pegar | Genera en tu GPU con ComfyUI (`comfy.py`), o paga solo lo que generas en fal, Replicate o Runware |
| Saber si tu PC da | — | `scripts/doctor.py`: GPU, VRAM, ComfyUI y nivel recomendado |
| Correr ComfyUI desde el agente | — | `scripts/comfy.py`: flujos oficiales en formato API, prompt desde archivo |
| Modelos y licencias | — | Catálogo con VRAM oficial y uso comercial de cada modelo, verificado el 2026-12-15 |
| Instalar y elegir modelo | — | Skill `/estudio-local`: ComfyUI Desktop, WanGP, modelo por VRAM, cuándo pagar |
| Marca de agua | — | `scripts/marca_agua.py`, activa por defecto, configurable |
| Idiomas del README | Español | Español e inglés |
| Home | Ámbar sobre negro | Paleta y tipografía Starbots, con la sección "Gratis en tu PC" |

## Así se ve

<p align="center">
  <a href="docs/index.html"><img src="assets/home-hero.jpg" alt="Home de Starbots Creative Studio: visor de cámara con el título Creative Studio" width="100%"></a>
</p>

<p align="center">
  <img src="assets/home-secciones.jpg" alt="El agente, las nueve skills y la tarjeta de Estudio local" width="49%">
  <img src="assets/home-proveedores.jpg" alt="Proveedores: Local y abierto, Higgsfield, Magnific, OpenAI y el tuyo" width="49%">
</p>

<p align="center">
  <img src="assets/ejemplo-marca-agua.jpg" alt="Dos imágenes de prueba marcadas con scripts/marca_agua.py: símbolo blanco sobre fondo oscuro y violeta sobre fondo claro" width="70%"><br>
  <sub>Dos imágenes de prueba marcadas con <code>scripts/marca_agua.py</code>: el símbolo sale blanco sobre fondo oscuro y violeta sobre fondo claro.</sub>
</p>

El home vive en [`docs/index.html`](docs/index.html): HTML y CSS, sin JavaScript. Ábrelo en tu navegador.

## Inicio rápido

### 1. Instala el plugin (dentro de Claude Code)

En el chat de Claude Code, en Windows o en macOS:

```text
/plugin marketplace add Lu1Startbots/starbots-creative-studio
/plugin install starbots-creative-studio@starbots-creative-studio
```

<details>
<summary>O desde una terminal</summary>

<br>

**Windows** (PowerShell: tecla Windows, escribe "PowerShell", Enter):

```powershell
claude plugin marketplace add Lu1Startbots/starbots-creative-studio
claude plugin install starbots-creative-studio@starbots-creative-studio
```

**macOS** (Terminal: Cmd + Espacio, "Terminal"):

```bash
claude plugin marketplace add Lu1Startbots/starbots-creative-studio
claude plugin install starbots-creative-studio@starbots-creative-studio
```

</details>

### 2. Mira si tu PC da para hacerlo gratis (terminal, en la carpeta del plugin)

**Windows** (PowerShell):

```powershell
python scripts/doctor.py
```

**macOS** (Terminal):

```bash
python3 scripts/doctor.py
```

No instala ni descarga nada. Te dice tu GPU y su VRAM, si ComfyUI está abierto y un nivel: `local-pro`, `local-ligero` o `por-uso`. Si te da `local`, sigue la guía de [`/estudio-local`](skills/estudio-local/SKILL.md) para instalar ComfyUI Desktop y exportar los flujos. Si te da `por-uso`, no necesitas instalar nada pesado.

### 3. Pide tu primera pieza (dentro de Claude Code)

```text
/creative-architect fotos de mi crema para un anuncio de Meta en 4:5, que se vea premium, gratis en mi PC
```

Si Claude Code te muestra la skill con prefijo, es `/starbots-creative-studio:creative-architect`. Sin ningún proveedor ni GPU, igual recibes el prompt por bloques listo para pegar.

<details>
<summary><b>Conectar un proveedor de pago</b> (opcional)</summary>

<br>

| Proveedor | Cómo se conecta |
|---|---|
| **Higgsfield** | Conector de Higgsfield en claude.ai, o la CLI `higgsfield` y `higgsfield auth login` |
| **Magnific** | `claude mcp add --transport http magnific https://mcp.magnific.com` (entras por OAuth). Para reiluminar o expandir por API: `MAGNIFIC_API_KEY` |
| **OpenAI** | `OPENAI_API_KEY` en tu entorno o tu gestor de secretos |
| **Por uso** | Cuenta en fal o Replicate y su llave como `FAL_KEY` o `REPLICATE_API_TOKEN` |

Las llaves viven en tu entorno, nunca en el repo. El plugin solo comprueba que existan y jamás las imprime.

</details>

## Qué hace

Antes de generar decide lo que un buen fotógrafo decide antes de disparar: **qué sensación** tiene que dar la imagen, **dónde mira primero** el ojo y **qué no** puede aparecer. Escribe el prompt en once bloques (concepto, sujeto, composición, luz, fondo, materiales, lente, paleta, estilo, calidad, qué evitar), genera con lo que tengas, revisa el resultado contra tu producto real y te entrega la pieza con el prompt que funcionó.

```text
pedido
  │
  ├─ 1. proveedores   ¿qué hay? GPU y ComfyUI (doctor.py) · MCP · CLI · variables de entorno
  ├─ 2. marca         marca.json y marca/avatar.json si existen
  ├─ 3. oficio        direccion-de-arte · producto · avatar · ugc · animar · clonar-anuncio · estudio-local
  ├─ 4. prompt        decide (sensación, foco del ojo, qué NO) y escribe por bloques
  ├─ 5. genera        intención → local (comfy.py) · por uso · premium, con nota de costo
  ├─ 6. revisa        antipatrones + fidelidad al producto real
  └─ 7. entrega       trabajo/<fecha>-<oficio>-<slug>/ con prompts.md y copia con marca de agua
```

**La ruta gratis, por intención** (detalle y licencias en [`intenciones.md`](skills/proveedores/references/intenciones.md) y [`modelos-abiertos.md`](skills/proveedores/references/modelos-abiertos.md)):

| Quieres | Gratis en tu PC | Por uso | Premium |
|---|---|---|---|
| Foto de producto con la foto real | Qwen-Image-Edit-2511 | fal, Replicate | Higgsfield, OpenAI |
| Imagen nueva fotorrealista | Z-Image Turbo, Qwen-Image-2512 | fal, Replicate | Higgsfield, OpenAI |
| Quitar fondo / escalar | rembg + BiRefNet / Real-ESRGAN | Hosts con esos modelos | Magnific, Higgsfield |
| Video desde imagen | Wan 2.2 (o WanGP en GPU modestas) | fal, Replicate, Runware | Higgsfield |
| Persona hablando con tu audio | InfiniteTalk, Wan 2.2 S2V | Hosts con esos modelos | Higgsfield |
| Voz en off en español | Kokoro (incluso en CPU), Chatterbox | — | Higgsfield, OpenAI |
| Cambiar el producto dentro del mismo video | Sin ruta abierta fiable | — | Higgsfield |

## Skills y comandos

| Pieza | Para qué |
|---|---|
| **Agente `creative-architect`** | Detecta lo que tienes (incluida tu GPU), lee tu marca, enruta, escribe, genera, revisa y entrega con marca de agua |
| `/creative-architect` | Entrada única: te manda al oficio correcto o te pregunta una sola cosa |
| `/direccion-de-arte` | El prompt en once bloques: luz y lente, antipatrones, ancla de fidelidad, forma de `marca.json` |
| `/producto` | De la foto del celular a la de catálogo, sin inventar el producto |
| `/avatar` | La misma cara y la misma voz en todos tus videos, con consentimiento |
| `/ugc` | Review, unboxing, try-on, tutorial: brief, gancho y honestidad |
| `/animar` | Describe el movimiento, no la escena, y lo deja en el formato de la red |
| `/clonar-anuncio` | Biblioteca de Anuncios de Meta, ficha de estructura y tu guion encima |
| `/proveedores` | Qué tienes conectado y cómo se dice cada intención en cada proveedor, incluido `local` |
| `/estudio-local` · **nuevo** | ¿Tu PC da? ComfyUI, WanGP, modelo según VRAM, flujos en formato API, cuándo pagar por uso |

| Script · **nuevo** | Qué hace | Necesita |
|---|---|---|
| [`scripts/doctor.py`](scripts/doctor.py) | Revisa GPU, VRAM, RAM, disco, ffmpeg, Pillow, ComfyUI (8188 y 8000) y recomienda nivel | Python 3 (probado con 3.12) |
| [`scripts/comfy.py`](scripts/comfy.py) | Corre un flujo de ComfyUI en formato API: prompt desde archivo, semilla, imágenes, audio, tamaño; descarga resultados | Python 3 (probado con 3.12), ComfyUI abierto |
| [`scripts/marca_agua.py`](scripts/marca_agua.py) | Marca de agua en imágenes y videos, sin tocar el original | Pillow; ffmpeg para video |

Todos tienen `--help`. Solo usan la biblioteca estándar de Python, más Pillow para imágenes; ffmpeg va aparte. `doctor.py` y `marca_agua.py` se probaron en Windows 11; `comfy.py` se probó contra un servidor de ComfyUI simulado y su prueba con ComfyUI real está pendiente (ver [`ESTADO.md`](ESTADO.md)).

## Requisitos y costos

| Ruta | Necesitas | Cuánto cuesta |
|---|---|---|
| **Solo prompts** | Claude Code | Nada extra |
| **Gratis en tu PC** | GPU NVIDIA (16 GB o más para video y avatar; desde 6 GB para imagen) o Mac con Apple Silicon para imagen; ComfyUI Desktop o portable; espacio para modelos (decenas de GB) | Sin costo por llamada: tiempo de GPU y luz |
| **Por uso** | Cuenta en fal, Replicate o Runware | Pagas por imagen, segundo de video o segundo de GPU, según el host |
| **Premium** | Higgsfield, Magnific u OpenAI | Según tu plan o créditos |

Los niveles de VRAM son orientativos (de este plugin); la VRAM oficial de cada modelo, cuando existe, está en el catálogo. **Licencias:** no todo modelo abierto permite uso comercial. Qwen-Image-2.1 y FLUX.2 [dev] no lo permiten sin licencia aparte; LTX-2.x pide licencia paga desde US$10 M de ingresos anuales; HunyuanVideo 1.5 no vale en la UE, Reino Unido ni Corea del Sur. Revisa la fila del modelo antes de entregar trabajo comercial.

**Costo como nota, no candado.** Si el proveedor deja consultar el costo sin generar, el agente lo dice en una línea y sigue. No hay hooks. Si una pieza falla dos veces, para y te propone otro enfoque. Sin tablas de precios: cambian sin avisar.

<details>
<summary><b>Lo que nunca hace</b></summary>

<br>

1. Comprar créditos, planes o recargas por ti.
2. Publicar en redes o sitios si no lo pediste.
3. Gastar tus cupos gratuitos o ilimitados sin que lo digas.
4. Borrar, archivar, despublicar ni mover nada remoto, ni cambiar ajustes de tu cuenta, si no lo pediste con esas palabras.
5. Tocar tus campañas de Meta: del conector de Meta solo usa la búsqueda de la Biblioteca (lectura).

Además: nunca imprime ni guarda tus llaves; nunca pega el texto de un prompt dentro de un comando; no instala programas ni descarga modelos por su cuenta; solo entrena caras y clona voces de quien las presta (nunca de menores); no genera figuras públicas ni contenido sexual de personas reales; no inventa testimonios; no recomienda versiones "sin censura" de ninguna app. Las reglas valen igual en local.

</details>

## Marca de agua

Las piezas finales salen con el símbolo de Starbots pequeño (9% del lado corto), con opacidad 0.6, abajo a la derecha y dentro de la zona segura. En verticales 9:16 sube por encima del texto del pie y se aleja de la columna de botones de Reels y TikTok. El original sin marca se queda al lado: la copia marcada va en `con-marca/` o con sufijo `-marca`.

**Cambiarla por tu logo** (PNG con transparencia) o **apagarla**: en el `marca.json` de tu proyecto.

```json
{
  "marcaDeAgua": {
    "activa": true,
    "logo": "marca/mi-logo.png",
    "variante": "auto",
    "posicion": "abajo-derecha",
    "opacidad": 0.6,
    "escala": 0.09
  }
}
```

Con `"activa": false` no se marca nada. También por comando:

```bash
python scripts/marca_agua.py trabajo/x/packshot-01.png trabajo/x/video.mp4 --salida trabajo/x/con-marca
python scripts/marca_agua.py trabajo/x/foto.jpg --logo marca/mi-logo.png --posicion abajo-izquierda
python scripts/marca_agua.py trabajo/x/foto.jpg --desactivar
```

`variante` elige el símbolo de Starbots: `auto` (en imágenes, blanco sobre fondo oscuro y violeta sobre claro; en video, blanco), `blanco` o `violeta`. O simplemente dile al agente "sin marca de agua".

## Estructura del repo

```text
starbots-creative-studio/
├── .claude-plugin/            plugin.json · marketplace.json
├── agents/creative-architect.md
├── skills/
│   ├── creative-architect/    entrada: /creative-architect
│   ├── direccion-de-arte/     bloques, luz-y-lente, antipatrones, marca
│   ├── producto/ avatar/ ugc/ animar/ clonar-anuncio/
│   ├── proveedores/           intenciones, higgsfield, magnific, openai, local, modelos-abiertos, costos
│   └── estudio-local/         instalar, flujos-api, prompts-abiertos, cuando-pagar   (nuevo)
├── scripts/                   doctor.py · comfy.py · marca_agua.py                  (nuevo)
├── assets/                    hero-*.svg, capturas, ejemplo de marca de agua, brand/
├── docs/                      index.html · styles.css · arquitectura.md
├── third_party/licenses/      licencia del original
├── README.md (inglés) · README.es.md · CHANGELOG.md · ESTADO.md
└── LICENSE · NOTICE · THIRD_PARTY_NOTICES.md
```

En tu proyecto, el plugin usa `marca.json`, `marca/avatar.json`, `entrada/` para tus archivos, `flujos/` para los flujos de ComfyUI y `trabajo/` para lo que entrega.

## Preguntas frecuentes

<details>
<summary><b>¿De verdad puedo hacer imagen y video sin pagar Higgsfield?</b></summary>

<br>

Sí, si tu PC tiene una GPU que da (corre `doctor.py`). Los modelos abiertos de hoy (Wan 2.2 para video, Qwen-Image y Z-Image para imagen, InfiniteTalk para avatar que habla) corren en ComfyUI sin suscripción. Lo que pagas es luz y tiempo. Sin GPU, los mismos modelos se pagan por uso, sin suscripción. Lo que no tiene ruta abierta fiable (cambiar el producto dentro del mismo video, identidad entrenada, predicción de rendimiento) te lo dice antes.

</details>

<details>
<summary><b>¿Qué tarjeta necesito?</b></summary>

<br>

Orientativo: imagen desde 6 GB de VRAM con modelos cuantizados; video y avatar con comodidad desde 16 GB (24 GB mejor). WanGP anuncia algunos modelos desde 4 GB. En Mac con Apple Silicon, imagen sí; video mejor por uso. La cifra oficial de cada modelo, cuando la hay, está en el catálogo.

</details>

<details>
<summary><b>¿Puedo vender lo que genero con modelos abiertos?</b></summary>

<br>

Depende del modelo, no del plugin. Wan 2.2, Qwen-Image-2512, Qwen-Image-Edit-2511, Z-Image, InfiniteTalk, Chatterbox y Kokoro son Apache-2.0 o MIT. Otros no permiten uso comercial o lo limitan (Qwen-Image-2.1, FLUX.2 [dev], LTX-2.x por ingresos, HunyuanVideo 1.5 por país). Está todo en [`modelos-abiertos.md`](skills/proveedores/references/modelos-abiertos.md) con el enlace a cada licencia.

</details>

<details>
<summary><b>¿El agente instala ComfyUI o descarga modelos por mí?</b></summary>

<br>

No. Te dice el paso exacto y lo haces tú: son instaladores y descargas de varios GB en tu disco. Tampoco instala nodos de la comunidad ni cambia ajustes de ComfyUI.

</details>

<details>
<summary><b>¿Por qué tengo que exportar los flujos de ComfyUI?</b></summary>

<br>

Para que el flujo sea siempre el oficial que mantiene el equipo de ComfyUI para cada modelo, no uno inventado. Lo haces una vez por flujo: abres la plantilla, marcas los nodos clave en el título (`[prompt]`, `[imagen]`, `[seed]`) y usas **Export (API)**. Paso a paso en [`flujos-api.md`](skills/estudio-local/references/flujos-api.md).

</details>

<details>
<summary><b>¿Cómo quito la marca de agua o pongo la mía?</b></summary>

<br>

En `marca.json`: `"marcaDeAgua": {"activa": false}` para quitarla, o `"logo": "marca/mi-logo.png"` para la tuya. También con `--desactivar` o `--logo` en `scripts/marca_agua.py`, o diciéndoselo al agente. Ver [Marca de agua](#marca-de-agua).

</details>

<details>
<summary><b>¿Sirve si ya pago Higgsfield, Magnific u OpenAI?</b></summary>

<br>

Sí, igual que el original: el agente elige por intención el que mejor lo hace. La ruta abierta se suma, no reemplaza. Puedes pedir "hazlo con Higgsfield" o "hazlo en mi PC".

</details>

<details>
<summary><b>¿Qué pasa con mis llaves y mis archivos?</b></summary>

<br>

Las llaves viven en tu entorno y el plugin solo comprueba que existan. En la ruta local, tus imágenes y audios solo van a tu propio ComfyUI. Con un proveedor, solo se sube lo que señalaste para ese trabajo.

</details>

## Créditos y licencias

- **[creative-architect](https://github.com/soyenriquerocha/creative-architect)** de **Enrique Rocha (@soyenriquerocha)** · [tododeia.com](https://tododeia.com), licencia MIT. Es la base de todo este repo: el agente, el oficio (bloques, luz y lente, antipatrones, ancla de fidelidad, recetas, brief, ganchos), las reglas y la capa de proveedores. A su vez nace de `higgsfield-estudio` v5.0.0, del mismo autor. Su aviso está en [`NOTICE`](NOTICE) y su licencia en [`third_party/licenses/`](third_party/licenses/soyenriquerocha-creative-architect.txt).
- **Edición Starbots** (ruta abierta, `estudio-local`, scripts, marca de agua, diseño): Starbots (Luis Rendón), MIT.
- Herramientas y modelos que se usan sin incluirse (ComfyUI, WanGP, ffmpeg, Pillow, Wan 2.2, Qwen-Image, Z-Image, InfiniteTalk, Chatterbox, Kokoro y más), con su licencia: [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

## La serie Starbots Studio

| Repo | Qué hace |
|---|---|
| [starbots-video-editor](https://github.com/Lu1Startbots/starbots-video-editor) | Editor de reels con tu estilo entrenado |
| [starbots-motion-studio](https://github.com/Lu1Startbots/starbots-motion-studio) | Motion graphics de marca, todo local |
| **starbots-creative-studio** (este) | Imagen, video y avatares con IA, gratis en tu PC o con tu proveedor |

## Licencia

[MIT](LICENSE). Copyright (c) 2026 Enrique Rocha (@soyenriquerocha) y Copyright (c) 2026 Starbots (Luis Rendón).

<br>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/starbots-lockup-purple-white-160.png">
    <img alt="Starbots" src="assets/brand/starbots-lockup-purple-black-160.png" height="40">
  </picture>
  <br>
  <sub>Hecho por <b>Starbots</b> · <a href="https://starbots.dev">starbots.dev</a></sub>
</p>

<!-- marca-agua:inicio -->

---

<sub>Hecho por **Enrique Rocha (@soyenriquerocha)** · [tododeia.com](https://www.tododeia.com)⁠​‌‌​​‌​‌​‌‌‌​​‌​​​‌​‌‌​‌​​‌‌​​‌‌​​‌‌​​‌​​​‌‌‌​​​​‌‌​​​‌​​‌‌​​‌​​​​‌‌​‌‌‌​‌‌​​‌​‌​​‌‌​‌​‌⁠</sub>
<!-- marca-agua:fin -->
