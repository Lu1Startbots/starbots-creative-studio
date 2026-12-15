#!/usr/bin/env python3
# starbots-creative-studio — edición Starbots · https://github.com/Lu1Startbots/starbots-creative-studio
# Copyright (c) 2026 Starbots (Luis Rendón) · MIT
"""Corre un flujo de ComfyUI exportado en formato API, sin abrir la interfaz.

Cómo se prepara el flujo (una sola vez):
  1. En ComfyUI abre una plantilla oficial (menú Plantillas / Templates), por
     ejemplo Wan 2.2 imagen a video, Z-Image Turbo o Qwen-Image-Edit, y córrela
     una vez a mano para que descargue sus modelos.
  2. Renombra los nodos que quieres controlar desde fuera poniendo un marcador
     en su título (clic derecho > Title):
        [prompt]     el texto positivo        (campo text / prompt)
        [negativo]   el texto negativo        (campo text / prompt)
        [seed]       la semilla               (campo seed / noise_seed)
        [imagen]     una imagen de entrada    (nodo Load Image, campo image)
        [imagen2]…   más imágenes, en orden de --imagen
        [audio]      un audio de entrada      (nodo Load Audio, campo audio)
        [ancho] [alto] [frames]   tamaño y duración (width / height / length)
     Si el campo se llama distinto, dilo en el marcador: [prompt:positive_prompt].
  3. Menú Workflow > Export (API). Ese .json es el que recibe este script.

Ejemplos:
  python scripts/comfy.py flujos/wan22-i2v.json --inspeccionar
  python scripts/comfy.py flujos/zimage.json --prompt-archivo trabajo/x/prompt.txt \\
      --seed azar --ancho 1080 --alto 1350 --salida trabajo/x
  python scripts/comfy.py flujos/wan22-i2v.json --prompt-archivo trabajo/x/movimiento.txt \\
      --imagen trabajo/x/packshot-01.png --frames 81 --salida trabajo/x

Seguridad: el prompt se lee siempre de un archivo (--prompt-archivo), nunca va
pegado en el comando. Las imágenes y audios solo se suben al servidor ComfyUI
que indiques (por defecto tu propia máquina). Solo usa la biblioteca estándar.
"""
from __future__ import annotations

import argparse
import json
import mimetypes
import random
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path

SERVIDORES_LOCALES = ("http://127.0.0.1:8188", "http://127.0.0.1:8000")
MARCADOR = re.compile(r"\[([a-zA-Z]+)(\d*)(?::([A-Za-z0-9_]+))?\]")

# Campo que se toca por cada marcador, en orden de preferencia.
CAMPOS = {
    "prompt": ("text", "prompt", "positive_prompt", "text_g", "string", "value"),
    "negativo": ("text", "prompt", "negative_prompt", "text_g", "string", "value"),
    "seed": ("seed", "noise_seed"),
    "imagen": ("image",),
    "audio": ("audio", "audio_file"),
    "ancho": ("width",),
    "alto": ("height",),
    "frames": ("length", "frames", "num_frames", "frame_count", "video_length"),
}


class ErrorComfy(Exception):
    pass


# ---------------------------------------------------------------- HTTP

def pedir(url: str, datos: bytes | None = None, cabeceras: dict | None = None, timeout: float = 60) -> bytes:
    req = urllib.request.Request(url, data=datos, headers=cabeceras or {})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        cuerpo = e.read().decode("utf-8", "replace")
        raise ErrorComfy(f"HTTP {e.code} en {urllib.parse.urlparse(url).path}: {resumir_error(cuerpo)}") from None
    except urllib.error.URLError as e:
        raise ErrorComfy(f"No se pudo conectar con {url}: {e.reason}") from None


def resumir_error(cuerpo: str) -> str:
    """Saca el mensaje útil de un error de /prompt sin volcar el JSON entero."""
    try:
        datos = json.loads(cuerpo)
    except json.JSONDecodeError:
        return cuerpo[:300]
    partes = []
    error = datos.get("error")
    if isinstance(error, dict):
        partes.append(error.get("message", ""))
        if error.get("details"):
            partes.append(str(error["details"])[:200])
    for nodo, info in (datos.get("node_errors") or {}).items():
        clase = info.get("class_type", "?")
        for err in info.get("errors", [])[:3]:
            partes.append(f"nodo {nodo} ({clase}): {err.get('message', '')} {err.get('details', '')}".strip())
    return " | ".join(p for p in partes if p) or cuerpo[:300]


def encontrar_servidor(preferido: str | None) -> str:
    candidatos = [preferido.rstrip("/")] if preferido else list(SERVIDORES_LOCALES)
    for base in candidatos:
        try:
            pedir(base + "/system_stats", timeout=3)
            return base
        except ErrorComfy:
            continue
    raise ErrorComfy(
        "No encontré ComfyUI en " + ", ".join(candidatos)
        + ". Ábrelo (ComfyUI Desktop o el portable) o indica --servidor http://host:puerto."
    )


def subir(base: str, ruta: Path) -> str:
    """Sube un archivo a la carpeta input de ComfyUI y devuelve el nombre a usar en el nodo."""
    if not ruta.is_file():
        raise ErrorComfy(f"No existe el archivo {ruta}")
    limite = "----starbots" + uuid.uuid4().hex
    tipo = mimetypes.guess_type(ruta.name)[0] or "application/octet-stream"
    nombre = ruta.name.replace('"', "")
    cuerpo = b"".join([
        f"--{limite}\r\n".encode(),
        f'Content-Disposition: form-data; name="image"; filename="{nombre}"\r\n'.encode(),
        f"Content-Type: {tipo}\r\n\r\n".encode(),
        ruta.read_bytes(),
        f"\r\n--{limite}\r\n".encode(),
        b'Content-Disposition: form-data; name="type"\r\n\r\ninput',
        f"\r\n--{limite}\r\n".encode(),
        b'Content-Disposition: form-data; name="overwrite"\r\n\r\nfalse',
        f"\r\n--{limite}--\r\n".encode(),
    ])
    resp = json.loads(pedir(
        base + "/upload/image", cuerpo,
        {"Content-Type": f"multipart/form-data; boundary={limite}"}, timeout=300,
    ))
    nombre_srv = resp.get("name")
    if not nombre_srv:
        raise ErrorComfy(f"ComfyUI no devolvió el nombre del archivo subido ({ruta.name}).")
    sub = resp.get("subfolder") or ""
    return f"{sub}/{nombre_srv}" if sub else nombre_srv


# ---------------------------------------------------------------- flujo

def cargar_flujo(ruta: Path) -> dict:
    try:
        flujo = json.loads(ruta.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        raise ErrorComfy(f"No pude leer el flujo {ruta}: {e}") from None
    if "nodes" in flujo and "links" in flujo:
        raise ErrorComfy(
            "Ese JSON es el flujo de la interfaz, no el formato API. "
            "En ComfyUI usa Workflow > Export (API) y pasa ese archivo."
        )
    if not all(isinstance(v, dict) and "class_type" in v for v in flujo.values()):
        raise ErrorComfy("El JSON no parece un flujo de ComfyUI en formato API.")
    return flujo


def nodos_marcados(flujo: dict) -> list[tuple[str, str, int, str | None]]:
    """(id_nodo, marcador, indice, campo_explicito) por cada marcador en los títulos."""
    hallados = []
    for nid, nodo in flujo.items():
        titulo = (nodo.get("_meta") or {}).get("title", "")
        for m in MARCADOR.finditer(titulo):
            nombre = m.group(1).lower()
            if nombre in CAMPOS:
                hallados.append((nid, nombre, int(m.group(2) or 1), m.group(3)))
    return hallados


def campo_para(nodo: dict, marcador: str, explicito: str | None) -> str:
    entradas = nodo.get("inputs", {})
    if explicito:
        if explicito not in entradas:
            raise ErrorComfy(f"El nodo '{titulo_de(nodo)}' no tiene el campo '{explicito}'.")
        return explicito
    for campo in CAMPOS[marcador]:
        if campo in entradas and not isinstance(entradas[campo], list):
            return campo
    libres = [k for k, v in entradas.items() if not isinstance(v, list)]
    raise ErrorComfy(
        f"No sé qué campo tocar en '{titulo_de(nodo)}' para [{marcador}]. "
        f"Campos editables: {', '.join(libres) or 'ninguno'}. Usa [{marcador}:campo] en el título."
    )


def titulo_de(nodo: dict) -> str:
    return (nodo.get("_meta") or {}).get("title") or nodo.get("class_type", "?")


def convertir(valor: str):
    for tipo in (int, float):
        try:
            return tipo(valor)
        except ValueError:
            pass
    if valor.lower() in ("true", "false"):
        return valor.lower() == "true"
    return valor


def aplicar(flujo: dict, args, base: str | None) -> dict:
    """Aplica los valores a los nodos marcados. Con base=None no sube nada (inspección)."""
    resumen = {}
    imagenes = [Path(p) for p in (args.imagen or [])]
    valores_texto = {}
    if args.prompt_archivo:
        valores_texto["prompt"] = Path(args.prompt_archivo).read_text(encoding="utf-8").strip()
    if args.negativo_archivo:
        valores_texto["negativo"] = Path(args.negativo_archivo).read_text(encoding="utf-8").strip()

    seed = None
    if args.seed is not None:
        seed = random.randint(0, 2**48) if args.seed == "azar" else int(args.seed)

    for nid, marcador, indice, explicito in nodos_marcados(flujo):
        nodo = flujo[nid]
        campo = campo_para(nodo, marcador, explicito)
        valor = None
        if marcador in valores_texto:
            valor = valores_texto[marcador]
        elif marcador == "seed" and seed is not None:
            valor = seed
        elif marcador == "imagen" and len(imagenes) >= indice:
            ruta = imagenes[indice - 1]
            valor = subir(base, ruta) if base else f"<se subiría {ruta.name}>"
        elif marcador == "audio" and args.audio:
            ruta = Path(args.audio)
            valor = subir(base, ruta) if base else f"<se subiría {ruta.name}>"
        elif marcador == "ancho" and args.ancho:
            valor = args.ancho
        elif marcador == "alto" and args.alto:
            valor = args.alto
        elif marcador == "frames" and args.frames:
            valor = args.frames
        if valor is None:
            continue
        nodo["inputs"][campo] = valor
        muestra = valor if not isinstance(valor, str) or len(valor) < 60 else valor[:57] + "…"
        resumen[f"{nid} {titulo_de(nodo)}.{campo}"] = muestra

    for asignacion in args.set or []:
        clave, _, valor = asignacion.partition("=")
        nid, _, campo = clave.partition(".")
        if nid not in flujo or not campo or not _:
            raise ErrorComfy(f"--set mal formado: {asignacion} (usa NODO.campo=valor)")
        flujo[nid]["inputs"][campo] = convertir(valor)
        resumen[f"{nid} {titulo_de(flujo[nid])}.{campo}"] = flujo[nid]["inputs"][campo]

    for asignacion in args.archivo or []:
        clave, _, ruta = asignacion.partition("=")
        nid, _, campo = clave.partition(".")
        if nid not in flujo or not campo or not ruta:
            raise ErrorComfy(f"--archivo mal formado: {asignacion} (usa NODO.campo=ruta)")
        valor = subir(base, Path(ruta)) if base else f"<se subiría {Path(ruta).name}>"
        flujo[nid]["inputs"][campo] = valor
        resumen[f"{nid} {titulo_de(flujo[nid])}.{campo}"] = valor

    return {"cambios": resumen, "seed": seed}


# ---------------------------------------------------------------- ejecución

def encolar(base: str, flujo: dict) -> str:
    prompt_id = str(uuid.uuid4())
    cuerpo = json.dumps({"prompt": flujo, "client_id": str(uuid.uuid4()), "prompt_id": prompt_id}).encode("utf-8")
    resp = json.loads(pedir(base + "/prompt", cuerpo, {"Content-Type": "application/json"}))
    if resp.get("node_errors"):
        raise ErrorComfy("ComfyUI rechazó el flujo: " + resumir_error(json.dumps(resp)))
    return resp.get("prompt_id", prompt_id)


def esperar(base: str, prompt_id: str, limite_s: int) -> dict:
    inicio = time.time()
    ultimo_aviso = 0.0
    while True:
        historia = json.loads(pedir(f"{base}/history/{prompt_id}"))
        if prompt_id in historia:
            entrada = historia[prompt_id]
            estado = entrada.get("status") or {}
            if estado.get("status_str") == "error":
                mensajes = [m[1].get("exception_message", "") for m in estado.get("messages", [])
                            if isinstance(m, list) and len(m) > 1 and m[0] == "execution_error"]
                raise ErrorComfy("La ejecución falló en ComfyUI: " + (" | ".join(mensajes) or "sin detalle"))
            if estado.get("completed", True):
                return entrada
        transcurrido = time.time() - inicio
        if transcurrido > limite_s:
            raise ErrorComfy(
                f"Pasaron {limite_s} s y no terminó. Sigue en la cola de ComfyUI; "
                f"recoge el resultado después desde su carpeta output (prompt_id {prompt_id})."
            )
        if transcurrido - ultimo_aviso >= 30:
            print(f"  … generando ({int(transcurrido)} s)", file=sys.stderr)
            ultimo_aviso = transcurrido
        time.sleep(2)


def descargar(base: str, entrada: dict, salida: Path, incluir_temp: bool) -> list[Path]:
    salida.mkdir(parents=True, exist_ok=True)
    guardados = []
    for nid, resultado in (entrada.get("outputs") or {}).items():
        for valor in resultado.values():
            if not isinstance(valor, list):
                continue
            for item in valor:
                if not isinstance(item, dict) or "filename" not in item:
                    continue
                if item.get("type") == "temp" and not incluir_temp:
                    continue
                params = urllib.parse.urlencode({
                    "filename": item["filename"],
                    "subfolder": item.get("subfolder", ""),
                    "type": item.get("type", "output"),
                })
                datos = pedir(f"{base}/view?{params}", timeout=600)
                destino = salida / Path(item["filename"]).name
                n = 1
                while destino.exists():
                    destino = salida / f"{Path(item['filename']).stem}-{n}{Path(item['filename']).suffix}"
                    n += 1
                destino.write_bytes(datos)
                guardados.append(destino)
    return guardados


# ---------------------------------------------------------------- CLI

def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
        sys.stderr.reconfigure(errors="replace")
    p = argparse.ArgumentParser(
        description="Corre un flujo de ComfyUI (formato API) inyectando prompt, semilla, imágenes y tamaño en los nodos marcados por título ([prompt], [negativo], [seed], [imagen], [audio], [ancho], [alto], [frames]).",
        epilog="El prompt va siempre en un archivo. Detalle y ejemplos: skills/estudio-local/SKILL.md",
    )
    p.add_argument("flujo", help="flujo exportado con Workflow > Export (API)")
    p.add_argument("--prompt-archivo", help="archivo de texto con el prompt positivo")
    p.add_argument("--negativo-archivo", help="archivo de texto con el prompt negativo")
    p.add_argument("--seed", help="número, o 'azar' para una semilla nueva")
    p.add_argument("--imagen", action="append", help="imagen de entrada (repetible: [imagen], [imagen2]…)")
    p.add_argument("--audio", help="audio de entrada para el nodo [audio]")
    p.add_argument("--ancho", type=int, help="ancho en píxeles para el nodo [ancho]")
    p.add_argument("--alto", type=int, help="alto en píxeles para el nodo [alto]")
    p.add_argument("--frames", type=int, help="cantidad de cuadros para el nodo [frames]")
    p.add_argument("--set", action="append", metavar="NODO.campo=valor", help="cambia cualquier campo por id de nodo (repetible)")
    p.add_argument("--archivo", action="append", metavar="NODO.campo=ruta", help="sube un archivo y lo pone en ese campo (repetible)")
    p.add_argument("--salida", default="salida", help="carpeta donde guardar los resultados (defecto: salida)")
    p.add_argument("--servidor", help="URL de ComfyUI; por defecto prueba 127.0.0.1:8188 y 127.0.0.1:8000")
    p.add_argument("--espera", type=int, default=1800, help="segundos máximos de espera (defecto 1800)")
    p.add_argument("--incluir-temp", action="store_true", help="descarga también las vistas previas temporales")
    p.add_argument("--inspeccionar", action="store_true", help="solo muestra los nodos marcados y lo que cambiaría; no genera")
    args = p.parse_args()

    try:
        flujo = cargar_flujo(Path(args.flujo))
        marcados = nodos_marcados(flujo)
        if args.inspeccionar:
            print(f"Flujo: {args.flujo} · {len(flujo)} nodos")
            if not marcados:
                print("Ningún nodo tiene marcador en el título. Renombra los que quieras controlar: [prompt], [seed], [imagen]…")
            for nid, marcador, indice, explicito in marcados:
                nodo = flujo[nid]
                try:
                    campo = campo_para(nodo, marcador, explicito)
                except ErrorComfy as e:
                    campo = f"? ({e})"
                etiqueta = marcador + (str(indice) if indice > 1 else "")
                print(f"  [{etiqueta}] nodo {nid} · {nodo['class_type']} · '{titulo_de(nodo)}' → {campo}")
            cambios = aplicar(flujo, args, None)["cambios"]
            if cambios:
                print("Con estos argumentos se cambiaría:")
                for k, v in cambios.items():
                    print(f"  {k} = {v}")
            return 0

        if not marcados and not args.set and not args.archivo:
            print("Aviso: el flujo no tiene nodos marcados; se corre tal cual.", file=sys.stderr)
        base = encontrar_servidor(args.servidor)
        host = urllib.parse.urlparse(base).hostname
        if host not in ("127.0.0.1", "localhost", "::1"):
            print(f"Aviso: {base} no es tu máquina; las imágenes y audios se suben a ese servidor.", file=sys.stderr)
        info = aplicar(flujo, args, base)
        print(f"ComfyUI: {base}")
        for k, v in info["cambios"].items():
            print(f"  {k} = {v}")
        prompt_id = encolar(base, flujo)
        print(f"En cola: {prompt_id}")
        entrada = esperar(base, prompt_id, args.espera)
        salida = Path(args.salida)
        archivos = descargar(base, entrada, salida, args.incluir_temp)
        registro = {
            "flujo": Path(args.flujo).name,
            "servidor": base,
            "prompt_id": prompt_id,
            "seed": info["seed"],
            "cambios": {k: v for k, v in info["cambios"].items() if not k.endswith((".text", ".prompt"))},
            "archivos": [a.name for a in archivos],
            "fecha": time.strftime("%Y-%m-%dT%H:%M:%S"),
        }
        (salida / f"comfy-{prompt_id[:8]}.json").write_text(json.dumps(registro, ensure_ascii=False, indent=2), encoding="utf-8")
        if not archivos:
            print("Terminó, pero el flujo no guardó salidas (¿falta un nodo Save Image / Save Video?).")
            return 1
        print("Listo:")
        for a in archivos:
            print(f"  {a}")
        return 0
    except ErrorComfy as e:
        print(f"Error: {e}", file=sys.stderr)
        return 2
    except OSError as e:
        print(f"Error de archivo: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
