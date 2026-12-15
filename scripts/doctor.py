#!/usr/bin/env python3
# starbots-creative-studio — edición Starbots · https://github.com/Lu1Startbots/starbots-creative-studio
# Copyright (c) 2026 Starbots (Luis Rendón) · MIT
"""Revisa tu máquina y te dice qué ruta de generación te conviene.

Mira, sin instalar ni descargar nada:
  - sistema operativo, procesador y RAM
  - GPU NVIDIA y su VRAM (con nvidia-smi), o Apple Silicon (memoria unificada)
  - espacio libre en disco
  - ffmpeg (para la marca de agua en video y para montar piezas)
  - Pillow (para la marca de agua en imágenes)
  - ComfyUI corriendo en 127.0.0.1:8188 o 127.0.0.1:8000
  - si existen las variables de hosting por uso (FAL_KEY, REPLICATE_API_TOKEN,
    RUNWARE_API_KEY), solo si existen: nunca imprime su valor

Y recomienda un nivel:
  local-pro    GPU NVIDIA con 16 GB de VRAM o más: imagen, video y avatar en tu PC
  local-ligero GPU NVIDIA de 6 a 15 GB, o Mac Apple Silicon: imagen en local;
               video corto con modelos ligeros o con WanGP; avatar mejor por uso
  por-uso      sin GPU dedicada o con menos de 6 GB: los mismos modelos abiertos,
               pagando solo lo que generas en un host (fal, Replicate, Runware…)

Los umbrales son orientativos: cada modelo y cada cuantización cambian la cuenta.
Uso:
  python scripts/doctor.py           informe legible
  python scripts/doctor.py --json    el mismo informe en JSON
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
import urllib.request

COMFY_CANDIDATOS = ("http://127.0.0.1:8188", "http://127.0.0.1:8000")
VARIABLES_POR_USO = ("FAL_KEY", "REPLICATE_API_TOKEN", "RUNWARE_API_KEY")


def correr(cmd: list[str], timeout: float = 8.0) -> str | None:
    """Corre un comando sin shell y devuelve su salida, o None si falla."""
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if r.returncode != 0:
        return None
    return r.stdout.strip()


def ram_gb() -> float | None:
    sistema = platform.system()
    try:
        if sistema == "Windows":
            import ctypes

            class MEMORYSTATUSEX(ctypes.Structure):
                _fields_ = [
                    ("dwLength", ctypes.c_ulong),
                    ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong),
                    ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong),
                    ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong),
                    ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
                ]

            estado = MEMORYSTATUSEX()
            estado.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(estado)):
                return estado.ullTotalPhys / 1024**3
        elif sistema == "Darwin":
            salida = correr(["sysctl", "-n", "hw.memsize"])
            if salida:
                return int(salida) / 1024**3
        else:
            with open("/proc/meminfo", encoding="utf-8") as f:
                for linea in f:
                    if linea.startswith("MemTotal:"):
                        return int(linea.split()[1]) / 1024**2
    except Exception:
        return None
    return None


def gpus_nvidia() -> list[dict]:
    salida = correr([
        "nvidia-smi",
        "--query-gpu=name,memory.total,driver_version",
        "--format=csv,noheader,nounits",
    ])
    if not salida:
        return []
    gpus = []
    for linea in salida.splitlines():
        partes = [p.strip() for p in linea.split(",")]
        if len(partes) >= 2:
            try:
                vram = round(float(partes[1]) / 1024, 1)
            except ValueError:
                vram = None
            gpus.append({
                "nombre": partes[0],
                "vram_gb": vram,
                "driver": partes[2] if len(partes) > 2 else None,
            })
    return gpus


def otras_gpus_windows() -> list[str]:
    """Nombres de adaptadores de video en Windows (solo informativo)."""
    if platform.system() != "Windows":
        return []
    salida = correr([
        "powershell", "-NoProfile", "-Command",
        "Get-CimInstance Win32_VideoController | Select-Object -ExpandProperty Name",
    ])
    return [l.strip() for l in (salida or "").splitlines() if l.strip()]


def apple_silicon() -> dict | None:
    if platform.system() != "Darwin" or platform.machine() != "arm64":
        return None
    chip = correr(["sysctl", "-n", "machdep.cpu.brand_string"]) or "Apple Silicon"
    return {"chip": chip}


def ffmpeg_info() -> dict:
    ruta = shutil.which("ffmpeg")
    if not ruta:
        return {"instalado": False}
    version = correr(["ffmpeg", "-hide_banner", "-version"])
    primera = version.splitlines()[0].split(" Copyright")[0] if version else ""
    return {"instalado": True, "version": primera, "ffprobe": bool(shutil.which("ffprobe"))}


def pillow_info() -> dict:
    try:
        import PIL  # noqa: F401
        from PIL import features
        return {"instalado": True, "version": PIL.__version__, "webp": bool(features.check("webp"))}
    except Exception:
        return {"instalado": False}


def comfyui_info() -> dict:
    for base in COMFY_CANDIDATOS:
        try:
            with urllib.request.urlopen(base + "/system_stats", timeout=1.5) as r:
                datos = json.loads(r.read().decode("utf-8"))
        except Exception:
            continue
        sistema = datos.get("system", {})
        dispositivos = [
            {
                "nombre": d.get("name"),
                "tipo": d.get("type"),
                "vram_gb": round(d.get("vram_total", 0) / 1024**3, 1) if d.get("vram_total") else None,
            }
            for d in datos.get("devices", [])
        ]
        return {
            "corriendo": True,
            "servidor": base,
            "version": sistema.get("comfyui_version"),
            "dispositivos": dispositivos,
        }
    return {"corriendo": False, "probado": list(COMFY_CANDIDATOS)}


def disco_libre_gb(ruta: str) -> float | None:
    try:
        return round(shutil.disk_usage(ruta).free / 1024**3, 1)
    except OSError:
        return None


def recomendar(nvidia: list[dict], apple: dict | None, ram: float | None) -> dict:
    vram = max((g["vram_gb"] or 0) for g in nvidia) if nvidia else 0
    if vram >= 16:
        return {
            "nivel": "local-pro",
            "por_que": f"GPU NVIDIA con {vram} GB de VRAM.",
            "imagen": "Z-Image Turbo o Qwen-Image-2512 para generar; Qwen-Image-Edit-2511 para editar con la foto real.",
            "video": "Wan 2.2 (I2V-A14B o TI2V-5B) en ComfyUI; con 24 GB o más, 720p con menos apuros.",
            "avatar": "InfiniteTalk o Wan 2.2 S2V (foto + audio = video hablado); voz con Chatterbox o Kokoro.",
        }
    if vram >= 6:
        return {
            "nivel": "local-ligero",
            "por_que": f"GPU NVIDIA con {vram} GB de VRAM.",
            "imagen": "Z-Image Turbo (rápido, pocos pasos). Versiones cuantizadas (GGUF/fp8) si no cabe.",
            "video": "Wan 2.2 TI2V-5B a 480p o WanGP, que está hecho para GPU modestas. Clips cortos.",
            "avatar": "MuseTalk para sincronizar labios en local; InfiniteTalk mejor por uso.",
        }
    if apple:
        return {
            "nivel": "local-ligero",
            "por_que": f"{apple['chip']} con {round(ram or 0)} GB de memoria unificada.",
            "imagen": "Z-Image Turbo en ComfyUI Desktop para macOS (más lento que con NVIDIA).",
            "video": "Mejor por uso: los modelos de video abiertos rinden mucho más con CUDA.",
            "avatar": "Por uso (InfiniteTalk en un host). Voz local con Kokoro o Chatterbox.",
        }
    return {
        "nivel": "por-uso",
        "por_que": "No hay GPU NVIDIA con 6 GB o más (o no se detectó).",
        "imagen": "Z-Image Turbo o Qwen-Image en un host por uso (fal, Replicate, Runware).",
        "video": "Wan 2.2 o LTX-2.x en un host por uso: pagas solo lo que generas.",
        "avatar": "InfiniteTalk por uso. Voz: Kokoro corre bien en CPU, gratis.",
    }


def informe() -> dict:
    ram = ram_gb()
    nvidia = gpus_nvidia()
    apple = apple_silicon()
    return {
        "sistema": {
            "so": f"{platform.system()} {platform.release()}",
            "arquitectura": platform.machine(),
            "python": platform.python_version(),
            "ram_gb": round(ram, 1) if ram else None,
            "disco_libre_gb": disco_libre_gb(os.getcwd()),
        },
        "gpu": {
            "nvidia": nvidia,
            "apple_silicon": apple,
            "otras": [] if nvidia else otras_gpus_windows(),
        },
        "herramientas": {
            "ffmpeg": ffmpeg_info(),
            "pillow": pillow_info(),
            "comfyui": comfyui_info(),
        },
        "por_uso": {v: bool(os.environ.get(v)) for v in VARIABLES_POR_USO},
        "recomendacion": recomendar(nvidia, apple, ram),
    }


def si_no(valor: bool) -> str:
    return "sí" if valor else "no"


def imprimir(datos: dict) -> None:
    s, g, h = datos["sistema"], datos["gpu"], datos["herramientas"]
    print("Starbots Creative Studio · doctor\n")
    print(f"Sistema      {s['so']} ({s['arquitectura']}) · Python {s['python']}")
    print(f"RAM          {s['ram_gb'] or '?'} GB · disco libre aquí: {s['disco_libre_gb'] or '?'} GB")
    if g["nvidia"]:
        for gpu in g["nvidia"]:
            print(f"GPU          {gpu['nombre']} · {gpu['vram_gb']} GB VRAM · driver {gpu['driver']}")
    elif g["apple_silicon"]:
        print(f"GPU          {g['apple_silicon']['chip']} (memoria unificada)")
    elif g["otras"]:
        print(f"GPU          sin NVIDIA detectada · adaptadores: {', '.join(g['otras'])}")
    else:
        print("GPU          sin GPU NVIDIA detectada")

    ff = h["ffmpeg"]
    print(f"ffmpeg       {ff['version'] if ff['instalado'] else 'no instalado (hace falta para la marca de agua en video)'}")
    pil = h["pillow"]
    print(f"Pillow       {('sí, ' + pil['version']) if pil['instalado'] else 'no instalado (pip install pillow, para la marca de agua en imágenes)'}")
    cf = h["comfyui"]
    if cf["corriendo"]:
        print(f"ComfyUI      corriendo en {cf['servidor']} · versión {cf.get('version') or '?'}")
    else:
        print("ComfyUI      no está corriendo en 8188 ni en 8000 (ábrelo si vas a generar en local)")
    vars_txt = ", ".join(f"{k}: {si_no(v)}" for k, v in datos["por_uso"].items())
    print(f"Por uso      {vars_txt}")

    r = datos["recomendacion"]
    print(f"\nNivel recomendado: {r['nivel']}  ({r['por_que']})")
    print(f"  Imagen  {r['imagen']}")
    print(f"  Video   {r['video']}")
    print(f"  Avatar  {r['avatar']}")
    print("\nOrientativo: revisa la licencia de cada modelo antes de uso comercial")
    print("(skills/proveedores/references/modelos-abiertos.md).")


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(
        description="Revisa tu máquina (GPU, VRAM, RAM, ffmpeg, ComfyUI) y recomienda la ruta de generación: local-pro, local-ligero o por-uso.",
    )
    parser.add_argument("--json", action="store_true", help="devuelve el informe en JSON")
    args = parser.parse_args()
    datos = informe()
    if args.json:
        json.dump(datos, sys.stdout, ensure_ascii=False, indent=2)
        print()
    else:
        imprimir(datos)
    return 0


if __name__ == "__main__":
    sys.exit(main())
