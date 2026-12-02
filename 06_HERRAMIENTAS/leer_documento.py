#!/usr/bin/env python3
"""Imprime un documento del kit como texto UTF-8, sin abrir una interfaz gráfica."""
from pathlib import Path
import argparse
import sys

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description="Leer un documento del kit directamente como texto.")
parser.add_argument("path", help="Ruta relativa al directorio raíz del kit, por ejemplo 02_PARTES_DEL_VIDEO/PART_01_HOOK.md")
args = parser.parse_args()
target = (ROOT / args.path).resolve()
if ROOT.resolve() not in target.parents:
    print("ERROR: la ruta debe permanecer dentro del directorio del kit.", file=sys.stderr)
    raise SystemExit(2)
if not target.is_file():
    print(f"ERROR: no existe el archivo: {target}", file=sys.stderr)
    raise SystemExit(1)
try:
    print(target.read_text(encoding="utf-8"))
except UnicodeDecodeError:
    print("ERROR: el archivo no es texto UTF-8 legible.", file=sys.stderr)
    raise SystemExit(3)
