#!/usr/bin/env python3
"""Inventario técnico no destructivo de 05_MUSICA/ y 06_SFX/ en un episodio explícito."""
from pathlib import Path
import argparse
import csv
import json
import shutil
import subprocess
import sys

FIELDS = ["carpeta", "archivo", "duracion_s", "codec", "sample_rate", "canales", "channel_layout"]

def probe(path):
    result = subprocess.run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)], text=True, capture_output=True)
    if result.returncode:
        return {"error": result.stderr.strip()}
    data = json.loads(result.stdout)
    audio = next((s for s in data.get("streams", []) if s.get("codec_type") == "audio"), {})
    if not audio:
        return {"error": "No se encontró stream de audio."}
    return {"duracion_s": data.get("format", {}).get("duration", ""), "codec": audio.get("codec_name", ""), "sample_rate": audio.get("sample_rate", ""), "canales": audio.get("channels", ""), "channel_layout": audio.get("channel_layout", "")}

def main():
    ap = argparse.ArgumentParser(description="Inventariar audio sin modificar fuentes; requiere una carpeta de episodio explícita.")
    ap.add_argument("--episode", type=Path, required=True, help="Carpeta de episodio que contiene 05_MUSICA/ y 06_SFX/.")
    ap.add_argument("--output", type=Path, help="Por defecto: <episodio>/12_METADATA_Y_CREDITOS/inventario_audio.csv.")
    ap.add_argument("--overwrite", action="store_true", help="Permite reemplazar explícitamente el CSV de salida.")
    args = ap.parse_args()
    if not shutil.which("ffprobe"):
        raise RuntimeError("No se encontró ffprobe en PATH.")
    base = args.episode.expanduser().resolve()
    if not base.is_dir():
        raise FileNotFoundError(base)
    out = (args.output or (base / "12_METADATA_Y_CREDITOS/inventario_audio.csv")).expanduser().resolve()
    if out.exists() and not args.overwrite:
        raise FileExistsError(f"La salida ya existe: {out}; usa --overwrite después de revisar el destino.")
    rows = []
    for folder in ("05_MUSICA", "06_SFX"):
        directory = base / folder
        if not directory.is_dir():
            continue
        for media in sorted(directory.rglob("*")):
            if not media.is_file() or media.suffix.lower() not in {".mp3", ".wav", ".m4a", ".aac", ".flac", ".ogg", ".opus", ".mp4", ".mov"}:
                continue
            measured = probe(media)
            if "error" in measured:
                rows.append({"carpeta": folder, "archivo": media.name, "duracion_s": "", "codec": "ERROR", "sample_rate": "", "canales": "", "channel_layout": measured["error"]})
            else:
                rows.append({"carpeta": folder, "archivo": media.name, **measured})
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader(); writer.writerows(rows)
    print(f"Inventariados {len(rows)} archivos de audio; episodio={base.name}; salida={out.name}")

if __name__ == "__main__":
    try: main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr); raise SystemExit(1)
