#!/usr/bin/env python3
# starbots-creative-studio — edición Starbots · https://github.com/Lu1Startbots/starbots-creative-studio
# Copyright (c) 2026 Starbots (Luis Rendón) · MIT
"""Pone la marca de agua en las piezas terminadas (imágenes y videos).

Por defecto es el símbolo de Starbots, pequeño, con opacidad 0.6, en la
esquina inferior derecha y dentro de la zona segura: blanco sobre fondos
oscuros y violeta sobre fondos claros (en imágenes se decide solo; en video
es blanco salvo que pidas --variante violeta). Nunca pisa el
original: escribe una copia con sufijo -marca (o en --salida).

Se apaga o se cambia por tu logo de tres formas (manda la primera que exista):
  1. Flags: --desactivar, --logo, --variante, --posicion, --opacidad, --escala, --margen
  2. marca.json del proyecto, bloque "marcaDeAgua":
        "marcaDeAgua": {
          "activa": true,
          "logo": "marca/mi-logo.png",
          "variante": "auto",
          "posicion": "abajo-derecha",
          "opacidad": 0.6,
          "escala": 0.09
        }
     (con "activa": false no se marca nada)
  3. Los valores por defecto de arriba.

Imágenes: png, jpg, jpeg, webp (necesita Pillow: pip install pillow).
Videos: mp4, mov, m4v, mkv, webm (necesita ffmpeg y ffprobe; la salida es mp4
H.264 y el audio se copia tal cual).

En verticales (9:16 y parecidos) la marca se mete en la zona segura de
Reels/TikTok/Shorts: por encima del texto del pie y a la izquierda de la
columna de botones.

Ejemplos:
  python scripts/marca_agua.py trabajo/x/packshot-01.png
  python scripts/marca_agua.py trabajo/x/*.png trabajo/x/video.mp4 --salida trabajo/x/con-marca
  python scripts/marca_agua.py trabajo/x/video.mp4 --logo marca/logo-blanco.png --posicion abajo-izquierda
  python scripts/marca_agua.py trabajo/x/foto.jpg --config marca.json
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
LOGO_BLANCO = RAIZ / "assets" / "brand" / "starbots-symbol-white-512.png"
LOGO_VIOLETA = RAIZ / "assets" / "brand" / "starbots-symbol-purple-512.png"
IMAGENES = {".png", ".jpg", ".jpeg", ".webp"}
VIDEOS = {".mp4", ".mov", ".m4v", ".mkv", ".webm"}
POSICIONES = ("abajo-derecha", "abajo-izquierda", "arriba-derecha", "arriba-izquierda")
VARIANTES = ("auto", "blanco", "violeta")
DEFECTOS = {"activa": True, "logo": None, "variante": "auto", "posicion": "abajo-derecha", "opacidad": 0.6, "escala": 0.09, "margen": 0.045}


class ErrorMarca(Exception):
    pass


def leer_config(ruta: Path | None) -> dict:
    """Lee el bloque marcaDeAgua de marca.json (si existe)."""
    candidatos = [ruta] if ruta else [Path("marca.json")]
    for c in candidatos:
        if c and c.is_file():
            try:
                datos = json.loads(c.read_text(encoding="utf-8"))
            except json.JSONDecodeError as e:
                raise ErrorMarca(f"{c} no es JSON válido: {e}") from None
            bloque = datos.get("marcaDeAgua") or {}
            if not isinstance(bloque, dict):
                raise ErrorMarca(f"'marcaDeAgua' en {c} tiene que ser un objeto.")
            if bloque.get("logo"):
                logo = Path(bloque["logo"])
                bloque["logo"] = str(logo if logo.is_absolute() else (c.parent / logo))
            return bloque
    return {}


def ajustes(args) -> dict:
    final = dict(DEFECTOS)
    final.update({k: v for k, v in leer_config(Path(args.config) if args.config else None).items() if k in DEFECTOS})
    for clave in ("logo", "variante", "posicion", "opacidad", "escala", "margen"):
        valor = getattr(args, clave)
        if valor is not None:
            final[clave] = valor
    if args.desactivar:
        final["activa"] = False
    final["logo"] = Path(final["logo"]) if final["logo"] else None
    if final["variante"] not in VARIANTES:
        raise ErrorMarca(f"variante '{final['variante']}' no válida; usa: {', '.join(VARIANTES)}")
    if final["posicion"] not in POSICIONES:
        raise ErrorMarca(f"posición '{final['posicion']}' no válida; usa: {', '.join(POSICIONES)}")
    if not 0 < float(final["opacidad"]) <= 1:
        raise ErrorMarca("la opacidad va de 0 (excluido) a 1")
    if not 0 < float(final["escala"]) < 0.5:
        raise ErrorMarca("la escala es la fracción del lado corto, entre 0 y 0.5 (p. ej. 0.09)")
    for logo in ([final["logo"]] if final["logo"] else [LOGO_BLANCO, LOGO_VIOLETA]):
        if not logo.is_file():
            raise ErrorMarca(f"no encuentro el logo {logo}")
    return final


def elegir_logo(cfg: dict, fondo_claro: bool | None) -> Path:
    """Tu logo si lo diste; si no, el símbolo Starbots blanco o violeta."""
    if cfg["logo"]:
        return cfg["logo"]
    if cfg["variante"] == "violeta" or (cfg["variante"] == "auto" and fondo_claro):
        return LOGO_VIOLETA
    return LOGO_BLANCO


def geometria(ancho: int, alto: int, cfg: dict, logo_ancho: int, logo_alto: int) -> tuple[int, int, int, int]:
    """Tamaño del logo y su posición (x, y) dentro de la zona segura."""
    corto = min(ancho, alto)
    lado = max(16, round(corto * float(cfg["escala"])))
    if logo_ancho >= logo_alto:
        w, h = lado, max(1, round(lado * logo_alto / logo_ancho))
    else:
        w, h = max(1, round(lado * logo_ancho / logo_alto)), lado
    margen = round(corto * float(cfg["margen"]))
    vertical = alto / ancho >= 1.6
    margen_x = round(ancho * 0.17) if vertical else margen   # a la izquierda de la columna de botones
    margen_y = round(alto * 0.22) if vertical else margen    # por encima del texto del pie
    margen_y_arriba = round(alto * 0.12) if vertical else margen  # por debajo de la cabecera de la app
    pos = cfg["posicion"]
    x = ancho - w - margen_x if pos.endswith("derecha") else (margen if not vertical else round(ancho * 0.05))
    y = alto - h - margen_y if pos.startswith("abajo") else margen_y_arriba
    return w, h, max(0, x), max(0, y)


def destino_para(origen: Path, salida: Path | None, extension: str | None = None) -> Path:
    ext = extension or origen.suffix
    if salida:
        salida.mkdir(parents=True, exist_ok=True)
        destino = salida / f"{origen.stem}{ext}"
    else:
        destino = origen.with_name(f"{origen.stem}-marca{ext}")
    if destino.resolve() == origen.resolve():
        destino = destino.with_name(f"{origen.stem}-marca{ext}")
    return destino


def marcar_imagen(origen: Path, destino: Path, cfg: dict) -> None:
    try:
        from PIL import Image, ImageStat
    except ImportError:
        raise ErrorMarca("para imágenes hace falta Pillow: pip install pillow") from None
    with Image.open(origen) as base_original:
        base = base_original.convert("RGBA")
    with Image.open(elegir_logo(cfg, None) if cfg["logo"] else LOGO_BLANCO) as l:
        tam_logo = l.size
    w, h, x, y = geometria(base.width, base.height, cfg, *tam_logo)
    zona = base.crop((x, y, x + w, y + h)).convert("L")
    brillo = ImageStat.Stat(zona).mean[0]
    with Image.open(elegir_logo(cfg, brillo > 170)) as logo_original:
        logo = logo_original.convert("RGBA")
    logo = logo.resize((w, h), Image.LANCZOS)
    alfa = logo.getchannel("A").point(lambda a: round(a * float(cfg["opacidad"])))
    logo.putalpha(alfa)
    capa = Image.new("RGBA", base.size, (0, 0, 0, 0))
    capa.alpha_composite(logo, (x, y))
    resultado = Image.alpha_composite(base, capa)
    if destino.suffix.lower() in (".jpg", ".jpeg"):
        resultado.convert("RGB").save(destino, quality=95, subsampling=0)
    elif destino.suffix.lower() == ".webp":
        resultado.save(destino, quality=95)
    else:
        resultado.save(destino)


def medidas_video(origen: Path) -> tuple[int, int]:
    if not shutil.which("ffprobe"):
        raise ErrorMarca("para videos hacen falta ffmpeg y ffprobe en el PATH")
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
         "stream=width,height:stream_side_data=rotation", "-of", "json", str(origen)],
        capture_output=True, text=True,
    )
    if r.returncode != 0:
        raise ErrorMarca(f"ffprobe no pudo leer {origen.name}")
    stream = (json.loads(r.stdout).get("streams") or [{}])[0]
    ancho, alto = int(stream.get("width", 0)), int(stream.get("height", 0))
    rotacion = 0
    for dato in stream.get("side_data_list", []) or []:
        if "rotation" in dato:
            rotacion = abs(int(dato["rotation"]))
    if rotacion in (90, 270):
        ancho, alto = alto, ancho
    if not ancho or not alto:
        raise ErrorMarca(f"no pude leer el tamaño de {origen.name}")
    return ancho, alto


def marcar_video(origen: Path, destino: Path, cfg: dict) -> None:
    if not shutil.which("ffmpeg"):
        raise ErrorMarca("para videos hace falta ffmpeg en el PATH")
    logo_ruta = elegir_logo(cfg, False)  # en video, "auto" usa el blanco; pide --variante violeta si el fondo es claro
    try:
        from PIL import Image
        with Image.open(logo_ruta) as l:
            logo_ancho, logo_alto = l.size
    except Exception:
        logo_ancho = logo_alto = 1
    ancho, alto = medidas_video(origen)
    w, h, x, y = geometria(ancho, alto, cfg, logo_ancho, logo_alto)
    filtro = (
        f"[1:v]scale={w}:{h},format=rgba,colorchannelmixer=aa={float(cfg['opacidad']):.3f}[marca];"
        f"[0:v][marca]overlay={x}:{y}:format=auto,format=yuv420p[v]"
    )
    cmd = [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-i", str(origen), "-i", str(logo_ruta),
        "-filter_complex", filtro, "-map", "[v]", "-map", "0:a?",
        "-c:v", "libx264", "-crf", "18", "-preset", "medium",
        "-c:a", "copy", "-movflags", "+faststart", str(destino),
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise ErrorMarca(f"ffmpeg falló con {origen.name}: {r.stderr.strip()[-300:]}")


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
        sys.stderr.reconfigure(errors="replace")
    p = argparse.ArgumentParser(
        description="Marca de agua Starbots (o tu logo) en imágenes y videos terminados. Activa por defecto; nunca pisa el original.",
        epilog="Para apagarla: --desactivar, o \"marcaDeAgua\": {\"activa\": false} en marca.json.",
    )
    p.add_argument("entradas", nargs="+", help="imágenes o videos a marcar")
    p.add_argument("--salida", help="carpeta para las copias marcadas (defecto: junto al original, con sufijo -marca)")
    p.add_argument("--config", help="marca.json con el bloque marcaDeAgua (defecto: ./marca.json si existe)")
    p.add_argument("--logo", help="tu logo (PNG con transparencia) en lugar del símbolo Starbots")
    p.add_argument("--variante", choices=VARIANTES, help="símbolo Starbots blanco, violeta, o auto (imágenes: violeta sobre fondo claro; videos: blanco)")
    p.add_argument("--posicion", choices=POSICIONES, help="esquina (defecto abajo-derecha)")
    p.add_argument("--opacidad", type=float, help="0-1 (defecto 0.6)")
    p.add_argument("--escala", type=float, help="tamaño como fracción del lado corto (defecto 0.09)")
    p.add_argument("--margen", type=float, help="margen como fracción del lado corto (defecto 0.045)")
    p.add_argument("--desactivar", action="store_true", help="no marca nada (útil para dejarlo explícito en un flujo)")
    args = p.parse_args()

    try:
        cfg = ajustes(args)
    except ErrorMarca as e:
        print(f"Error: {e}", file=sys.stderr)
        return 2
    if not cfg["activa"]:
        print("Marca de agua desactivada: no se tocó ningún archivo.")
        return 0

    salida = Path(args.salida) if args.salida else None
    errores = 0
    for entrada in args.entradas:
        origen = Path(entrada)
        ext = origen.suffix.lower()
        try:
            if not origen.is_file():
                raise ErrorMarca("no existe")
            if ext in IMAGENES:
                destino = destino_para(origen, salida)
                marcar_imagen(origen, destino, cfg)
            elif ext in VIDEOS:
                destino = destino_para(origen, salida, ".mp4")
                marcar_video(origen, destino, cfg)
            else:
                raise ErrorMarca(f"formato {ext or 'sin extensión'} no soportado")
            print(f"✓ {destino}")
        except ErrorMarca as e:
            errores += 1
            print(f"✗ {origen}: {e}", file=sys.stderr)
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
