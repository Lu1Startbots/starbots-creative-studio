<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/hero-dark-en-static.svg">
    <source media="(prefers-color-scheme: light) and (prefers-reduced-motion: reduce)" srcset="assets/hero-light-en-static.svg">
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark-en.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-light-en.svg">
    <img alt="Starbots Creative Studio: AI images, video and avatars, free on your PC or with your provider" src="assets/hero-dark-en.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://code.claude.com/docs/en/plugins"><img src="https://img.shields.io/badge/Claude_Code-plugin-7016EF?style=for-the-badge&labelColor=050307" alt="Claude Code plugin"></a>
  <a href="skills/estudio-local/SKILL.md"><img src="https://img.shields.io/badge/engine-ComfyUI_%C2%B7_open_models-A252FA?style=for-the-badge&labelColor=050307" alt="Engine: ComfyUI and open models"></a>
  <a href="#quick-start"><img src="https://img.shields.io/badge/OS-Windows_%C2%B7_macOS-7016EF?style=for-the-badge&labelColor=050307" alt="Windows and macOS"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-A252FA?style=for-the-badge&labelColor=050307" alt="MIT license"></a>
  <a href="README.es.md"><img src="https://img.shields.io/badge/Espa%C3%B1ol_%C2%B7_English-7016EF?style=for-the-badge&labelColor=050307" alt="Spanish and English"></a>
</p>

<h3 align="center">Decide the image before you write it. And generate it without a subscription.</h3>

Starbots Creative Studio is an AI art director and image/video producer that lives inside Claude Code. It makes product photos from your real product, brand avatars with the same face and voice, UGC videos, animations and ads with a proven structure. It generates **for free on your PC** with open models (ComfyUI with Wan 2.2, Qwen-Image, Z-Image, InfiniteTalk), **pay-per-use** with those same models on someone else's GPU, or on **Higgsfield, Magnific and OpenAI** if you already pay for them. Every piece ships with the Starbots watermark, which you can swap for your own logo or turn off.

> Based on [creative-architect](https://github.com/soyenriquerocha/creative-architect) by Enrique Rocha (@soyenriquerocha), MIT license. The craft, the rules and the provider layer are his; this edition adds the open route, the scripts and the Starbots brand.

The plugin itself speaks Spanish (skills, agent and prompts are written in Spanish); it understands requests in English too.

<p align="center">
  <b><a href="#whats-new-in-the-starbots-edition">What's new</a></b> ·
  <b><a href="#see-it">See it</a></b> ·
  <b><a href="#quick-start">Quick start</a></b> ·
  <b><a href="#what-it-does">What it does</a></b> ·
  <b><a href="#skills-and-commands">Skills</a></b> ·
  <b><a href="#requirements-and-costs">Requirements</a></b> ·
  <b><a href="#watermark">Watermark</a></b> ·
  <b><a href="#faq">FAQ</a></b> ·
  <b><a href="README.es.md">Español</a></b>
</p>

## What's new in the Starbots edition

| | creative-architect 1.0.1 (original) | **Starbots Creative Studio 1.0.0-starbots** |
|---|---|---|
| Providers | Higgsfield, Magnific, OpenAI or one you add | The same **plus `local`**: open models on your PC or pay-per-use |
| No subscription | Gives you the prompt to paste | Generates on your GPU with ComfyUI (`comfy.py`), or pay only for what you generate on fal, Replicate or Runware |
| Is my PC good enough? | — | `scripts/doctor.py`: GPU, VRAM, ComfyUI and a recommended tier |
| Run ComfyUI from the agent | — | `scripts/comfy.py`: official workflows in API format, prompt read from a file |
| Models and licenses | — | Catalog with official VRAM and commercial-use terms for each model, checked on 2026-12-15 |
| Install and pick a model | — | `/estudio-local` skill: ComfyUI Desktop, WanGP, model by VRAM, when to pay per use |
| Watermark | — | `scripts/marca_agua.py`, on by default, configurable |
| README languages | Spanish | Spanish and English |
| Landing page | Amber on black | Starbots palette and type, with a "Free on your PC" section |

## See it

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-agent-static.svg">
  <img alt="You ask in plain words; the agent detects, reads your brand, picks the skill, writes the prompt, generates, reviews and delivers a watermarked 9:16 ad" src="assets/banner-agent.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-providers-static.svg">
  <img alt="A scan over five providers: Local and open is free, Higgsfield and OpenAI are detected, Magnific is not set and Yours is a template; keys are never printed" src="assets/banner-providers.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-local-static.svg">
  <img alt="doctor.py reports your GPU, ComfyUI and a recommended tier; comfy.py generates a clip in ComfyUI that goes from noise to a sharp frame" src="assets/banner-local.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-watermark-static.svg">
  <img alt="The white Starbots symbol lands on a dark 9:16 video and the violet one on a light photo; changing the corner slides the mark across" src="assets/banner-watermark.svg" width="100%">
</picture>

There is also a landing page in [`docs/index.html`](docs/index.html): HTML and CSS, no JavaScript. Open it in your browser.

## Quick start

### 1. Install the plugin (inside Claude Code)

In the Claude Code chat, on Windows or macOS:

```text
/plugin marketplace add Lu1Startbots/starbots-creative-studio
/plugin install starbots-creative-studio@starbots-creative-studio
```

<details>
<summary>Or from a terminal</summary>

<br>

**Windows** (PowerShell: Windows key, type "PowerShell", Enter):

```powershell
claude plugin marketplace add Lu1Startbots/starbots-creative-studio
claude plugin install starbots-creative-studio@starbots-creative-studio
```

**macOS** (Terminal: Cmd + Space, "Terminal"):

```bash
claude plugin marketplace add Lu1Startbots/starbots-creative-studio
claude plugin install starbots-creative-studio@starbots-creative-studio
```

</details>

### 2. Check whether your PC can do it for free (terminal, in the plugin folder)

**Windows** (PowerShell):

```powershell
python scripts/doctor.py
```

**macOS** (Terminal):

```bash
python3 scripts/doctor.py
```

It installs and downloads nothing. It reports your GPU and its VRAM, whether ComfyUI is running, and a tier: `local-pro`, `local-ligero` (light local) or `por-uso` (pay-per-use). If you get a local tier, follow the [`/estudio-local`](skills/estudio-local/SKILL.md) guide to install ComfyUI Desktop and export the workflows. If you get `por-uso`, you don't need to install anything heavy.

### 3. Ask for your first piece (inside Claude Code)

```text
/creative-architect product photos of my face cream for a Meta ad in 4:5, premium look, free on my PC
```

If Claude Code shows the skill with a prefix, it is `/starbots-creative-studio:creative-architect`. With no provider and no GPU you still get the block-structured prompt, ready to paste.

<details>
<summary><b>Connect a paid provider</b> (optional)</summary>

<br>

| Provider | How to connect |
|---|---|
| **Higgsfield** | Higgsfield connector on claude.ai, or the `higgsfield` CLI and `higgsfield auth login` |
| **Magnific** | `claude mcp add --transport http magnific https://mcp.magnific.com` (OAuth sign-in). For relight or expand via API: `MAGNIFIC_API_KEY` |
| **OpenAI** | `OPENAI_API_KEY` in your environment or secrets manager |
| **Pay-per-use** | An account on fal or Replicate and its key as `FAL_KEY` or `REPLICATE_API_TOKEN` |

Keys live in your environment, never in the repo. The plugin only checks that they exist and never prints them.

</details>

## What it does

Before generating, it decides what a good photographer decides before shooting: **what feeling** the image must give, **where the eye looks first** and **what must not** appear. It writes the prompt in eleven blocks (concept, subject, composition, light, background, materials, lens, palette, style, quality, what to avoid), generates with whatever you have, checks the result against your real product and delivers the piece together with the prompt that worked.

```text
request
  │
  ├─ 1. providers     what's there? GPU and ComfyUI (doctor.py) · MCP · CLI · environment variables
  ├─ 2. brand         marca.json and marca/avatar.json if present
  ├─ 3. craft         direccion-de-arte · producto · avatar · ugc · animar · clonar-anuncio · estudio-local
  ├─ 4. prompt        decide (feeling, eye focus, what NOT) and write in blocks
  ├─ 5. generate      intent → local (comfy.py) · pay-per-use · premium, with a cost note
  ├─ 6. review        anti-patterns + fidelity to the real product
  └─ 7. deliver       trabajo/<date>-<craft>-<slug>/ with prompts.md and a watermarked copy
```

**The free route, by intent** (details and licenses in [`intenciones.md`](skills/proveedores/references/intenciones.md) and [`modelos-abiertos.md`](skills/proveedores/references/modelos-abiertos.md)):

| You want | Free on your PC | Pay-per-use | Premium |
|---|---|---|---|
| Product photo from the real photo | Qwen-Image-Edit-2511 | fal, Replicate | Higgsfield, OpenAI |
| New photorealistic image | Z-Image Turbo, Qwen-Image-2512 | fal, Replicate | Higgsfield, OpenAI |
| Remove background / upscale | rembg + BiRefNet / Real-ESRGAN | Hosts with those models | Magnific, Higgsfield |
| Video from an image | Wan 2.2 (or WanGP on modest GPUs) | fal, Replicate, Runware | Higgsfield |
| A person speaking your audio | InfiniteTalk, Wan 2.2 S2V | Hosts with those models | Higgsfield |
| Spanish voice-over | Kokoro (even on CPU), Chatterbox | — | Higgsfield, OpenAI |
| Swap the product inside the same video | No reliable open route | — | Higgsfield |

## Skills and commands

| Piece | What for |
|---|---|
| **Agent `creative-architect`** | Detects what you have (including your GPU), reads your brand, routes, writes, generates, reviews and delivers with a watermark |
| `/creative-architect` | Single entry point: sends you to the right craft or asks you one thing |
| `/direccion-de-arte` | Art direction: the eleven-block prompt, light and lens, anti-patterns, fidelity anchor, `marca.json` shape |
| `/producto` | Product: from a phone photo to a catalog shot, without inventing the product |
| `/avatar` | Avatar: the same face and voice in all your videos, with consent |
| `/ugc` | UGC: review, unboxing, try-on, tutorial; brief, hook and honesty |
| `/animar` | Animate: describe the motion, not the scene, and deliver it in the network's format |
| `/clonar-anuncio` | Clone an ad: Meta Ad Library, structure sheet and your script on top |
| `/proveedores` | Providers: what you have connected and how each intent maps to each provider, including `local` |
| `/estudio-local` · **new** | Local studio: is your PC enough? ComfyUI, WanGP, model by VRAM, API-format workflows, when to pay per use |

| Script · **new** | What it does | Needs |
|---|---|---|
| [`scripts/doctor.py`](scripts/doctor.py) | Checks GPU, VRAM, RAM, disk, ffmpeg, Pillow, ComfyUI (8188 and 8000) and recommends a tier | Python 3 (tested with 3.12) |
| [`scripts/comfy.py`](scripts/comfy.py) | Runs a ComfyUI workflow in API format: prompt from a file, seed, images, audio, size; downloads results | Python 3 (tested with 3.12), ComfyUI running |
| [`scripts/marca_agua.py`](scripts/marca_agua.py) | Watermarks images and videos without touching the original | Pillow; ffmpeg for video |

All of them have `--help` (in Spanish). They only use the Python standard library, plus Pillow for images; ffmpeg is separate. `doctor.py` and `marca_agua.py` were tested on Windows 11; `comfy.py` was tested against a mock ComfyUI server and its test against a real ComfyUI is still pending (see [`ESTADO.md`](ESTADO.md)).

## Requirements and costs

| Route | You need | What it costs |
|---|---|---|
| **Prompts only** | Claude Code | Nothing extra |
| **Free on your PC** | NVIDIA GPU (16 GB or more for video and avatar; from 6 GB for images) or an Apple Silicon Mac for images; ComfyUI Desktop or portable; disk space for models (tens of GB) | No per-call cost: GPU time and electricity |
| **Pay-per-use** | An account on fal, Replicate or Runware | Per image, per second of video or per GPU second, depending on the host |
| **Premium** | Higgsfield, Magnific or OpenAI | Your plan or credits |

The VRAM tiers are this plugin's rough guide; each model's official VRAM, when published, is in the catalog. **Licenses:** not every open model allows commercial use. Qwen-Image-2.1 and FLUX.2 [dev] don't without a separate license; LTX-2.x requires a paid license above US$10M in annual revenue; HunyuanVideo 1.5 does not apply in the EU, the UK or South Korea. Check the model's row before delivering commercial work.

**Cost is a note, not a gate.** If the provider lets you check the cost without generating, the agent says it in one line and moves on. No hooks. If a piece fails twice, it stops and proposes another approach. No price tables: prices change without notice.

<details>
<summary><b>What it never does</b></summary>

<br>

1. Buy credits, plans or top-ups for you.
2. Publish to social networks or sites unless you asked.
3. Spend your free or unlimited quotas without you saying so.
4. Delete, archive, unpublish or move anything remote, or change your account settings, unless you asked in those words.
5. Touch your Meta campaigns: from the Meta connector it only uses the Ad Library search (read-only).

Also: it never prints or stores your keys; never pastes a prompt's text inside a command; does not install programs or download models on its own; only trains faces and clones voices of the person lending them (never minors); does not generate public figures or sexual content of real people; does not invent testimonials; does not recommend "uncensored" versions of any app. The rules apply locally too.

</details>

## Watermark

Final pieces ship with a small Starbots symbol (9% of the short side), at 0.6 opacity, bottom right and inside the safe zone. On 9:16 verticals it moves above the caption area and away from the Reels/TikTok button column. The unmarked original stays next to it: the marked copy goes into `con-marca/` or gets a `-marca` suffix.

**Swap it for your logo** (PNG with transparency) or **turn it off** in your project's `marca.json`:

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

With `"activa": false` nothing is marked. From the command line too:

```bash
python scripts/marca_agua.py trabajo/x/packshot-01.png trabajo/x/video.mp4 --salida trabajo/x/con-marca
python scripts/marca_agua.py trabajo/x/foto.jpg --logo marca/mi-logo.png --posicion abajo-izquierda
python scripts/marca_agua.py trabajo/x/foto.jpg --desactivar
```

`variante` picks the Starbots symbol: `auto` (on images, white on dark backgrounds and violet on light ones; on video, white), `blanco` (white) or `violeta` (violet). Or just tell the agent "no watermark".

## Repository layout

```text
starbots-creative-studio/
├── .claude-plugin/            plugin.json · marketplace.json
├── agents/creative-architect.md
├── skills/
│   ├── creative-architect/    entry point: /creative-architect
│   ├── direccion-de-arte/     blocks, light and lens, anti-patterns, brand
│   ├── producto/ avatar/ ugc/ animar/ clonar-anuncio/
│   ├── proveedores/           intents, higgsfield, magnific, openai, local, open models, costs
│   └── estudio-local/         install, API workflows, open-model prompts, when to pay   (new)
├── scripts/                   doctor.py · comfy.py · marca_agua.py                     (new)
├── assets/                    hero and animated banners (SVG), screenshots, brand/
├── docs/                      index.html · styles.css · arquitectura.md
├── third_party/licenses/      original project's license
├── README.md (English) · README.es.md · CHANGELOG.md · ESTADO.md
└── LICENSE · NOTICE · THIRD_PARTY_NOTICES.md
```

In your project the plugin uses `marca.json`, `marca/avatar.json`, `entrada/` for your files, `flujos/` for ComfyUI workflows and `trabajo/` for deliverables.

## FAQ

<details>
<summary><b>Can I really do images and video without paying for Higgsfield?</b></summary>

<br>

Yes, if your PC has a capable GPU (run `doctor.py`). Today's open models (Wan 2.2 for video, Qwen-Image and Z-Image for images, InfiniteTalk for talking avatars) run in ComfyUI with no subscription. You pay in electricity and time. Without a GPU, the same models are pay-per-use, still no subscription. Whatever has no reliable open route (swapping the product inside the same video, trained identity, performance prediction) is flagged before you start.

</details>

<details>
<summary><b>Which graphics card do I need?</b></summary>

<br>

Rough guide: images from 6 GB of VRAM with quantized models; video and avatars comfortably from 16 GB (24 GB is better). WanGP advertises some models from 4 GB. On Apple Silicon Macs, images yes; video is better pay-per-use. Each model's official figure, when published, is in the catalog.

</details>

<details>
<summary><b>Can I sell what I generate with open models?</b></summary>

<br>

It depends on the model, not on the plugin. Wan 2.2, Qwen-Image-2512, Qwen-Image-Edit-2511, Z-Image, InfiniteTalk, Chatterbox and Kokoro are Apache-2.0 or MIT. Others forbid or limit commercial use (Qwen-Image-2.1, FLUX.2 [dev], LTX-2.x by revenue, HunyuanVideo 1.5 by country). It's all in [`modelos-abiertos.md`](skills/proveedores/references/modelos-abiertos.md) with a link to each license.

</details>

<details>
<summary><b>Does the agent install ComfyUI or download models for me?</b></summary>

<br>

No. It tells you the exact step and you do it: these are installers and multi-GB downloads on your disk. It doesn't install community nodes or change ComfyUI settings either.

</details>

<details>
<summary><b>Why do I have to export ComfyUI workflows?</b></summary>

<br>

So the workflow is always the official one the ComfyUI team maintains for each model, never an invented one. You do it once per workflow: open the template, tag the key nodes in their titles (`[prompt]`, `[imagen]`, `[seed]`) and use **Export (API)**. Step by step in [`flujos-api.md`](skills/estudio-local/references/flujos-api.md).

</details>

<details>
<summary><b>How do I remove the watermark or use mine?</b></summary>

<br>

In `marca.json`: `"marcaDeAgua": {"activa": false}` to remove it, or `"logo": "marca/mi-logo.png"` for yours. Also `--desactivar` or `--logo` in `scripts/marca_agua.py`, or just tell the agent. See [Watermark](#watermark).

</details>

<details>
<summary><b>Is it useful if I already pay for Higgsfield, Magnific or OpenAI?</b></summary>

<br>

Yes, just like the original: the agent picks the best one per intent. The open route adds to them, it doesn't replace them. Ask "do it with Higgsfield" or "do it on my PC".

</details>

<details>
<summary><b>What happens to my keys and files?</b></summary>

<br>

Keys live in your environment and the plugin only checks that they exist. On the local route, your images and audio only go to your own ComfyUI. With a provider, only what you pointed at for that job is uploaded.

</details>

## Credits and licenses

- **[creative-architect](https://github.com/soyenriquerocha/creative-architect)** by **Enrique Rocha (@soyenriquerocha)** · [tododeia.com](https://tododeia.com), MIT license. It is the base of this whole repo: the agent, the craft (blocks, light and lens, anti-patterns, fidelity anchor, recipes, brief, hooks), the rules and the provider layer. It grew out of `higgsfield-estudio` v5.0.0 by the same author. His notice is in [`NOTICE`](NOTICE) and his license in [`third_party/licenses/`](third_party/licenses/soyenriquerocha-creative-architect.txt).
- **Starbots edition** (open route, `estudio-local`, scripts, watermark, design): Starbots (Luis Rendón), MIT.
- Tools and models that are used but not included (ComfyUI, WanGP, ffmpeg, Pillow, Wan 2.2, Qwen-Image, Z-Image, InfiniteTalk, Chatterbox, Kokoro and more), with their licenses: [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

## The Starbots Studio series

| Repo | What it does |
|---|---|
| [starbots-video-editor](https://github.com/Lu1Startbots/starbots-video-editor) | Reel editor with your trained style |
| [starbots-motion-studio](https://github.com/Lu1Startbots/starbots-motion-studio) | Brand motion graphics, fully local |
| **starbots-creative-studio** (this one) | AI images, video and avatars, free on your PC or with your provider |

## License

[MIT](LICENSE). Copyright (c) 2026 Enrique Rocha (@soyenriquerocha) and Copyright (c) 2026 Starbots (Luis Rendón).

<br>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/starbots-lockup-purple-white-160.png">
    <img alt="Starbots" src="assets/brand/starbots-lockup-purple-black-160.png" height="40">
  </picture>
  <br>
  <sub>Made by <b>Starbots</b> · <a href="https://starbots.dev">starbots.dev</a></sub>
</p>

<!-- marca-agua:inicio -->

---

<sub>Hecho por **Enrique Rocha (@soyenriquerocha)** · [tododeia.com](https://www.tododeia.com)⁠​‌‌​​‌​‌​‌‌‌​​‌​​​‌​‌‌​‌​​‌‌​​‌‌​​‌‌​​‌​​​‌‌‌​​​​‌‌​​​‌​​‌‌​​‌​​​​‌‌​‌‌‌​‌‌​​‌​‌​​‌‌​‌​‌⁠</sub>
<!-- marca-agua:fin -->
