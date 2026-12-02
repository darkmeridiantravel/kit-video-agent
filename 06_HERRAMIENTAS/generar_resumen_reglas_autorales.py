#!/usr/bin/env python3
"""Extrae literalmente el bloque de reglas autorales confirmadas, sin resumir ni parafrasear."""
from pathlib import Path
import argparse
import hashlib
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "01_ESTILO_GLOBAL/00_INDICE_Y_METODOLOGIA.md"
DEFAULT = ROOT / "00_MASTER/RESUMEN_REGLAS_AUTORALES.md"
START = "## Reglas autorales confirmadas para nuevos montajes\n"
END = "\n## Registro transversal del caso Nauru"

def main():
    ap = argparse.ArgumentParser(description="Copiar exactamente el apartado de reglas autorales confirmadas.")
    ap.add_argument("--output", type=Path, default=DEFAULT)
    ap.add_argument("--overwrite", action="store_true")
    args = ap.parse_args()
    if not SOURCE.is_file():
        raise FileNotFoundError(SOURCE)
    text = SOURCE.read_text(encoding="utf-8")
    start = text.find(START)
    end = text.find(END, start + len(START)) if start >= 0 else -1
    if start < 0 or end < 0:
        raise ValueError("No se encontraron los marcadores de extracción literal; revisar el documento fuente sin inferir límites.")
    extracted = text[start:end].rstrip() + "\n"
    out = args.output.expanduser().resolve()
    if out.exists() and not args.overwrite:
        raise FileExistsError(f"La salida existe; usa --overwrite de forma explícita: {out}")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(extracted, encoding="utf-8")
    print(f"Resumen autoral extraído literalmente: {out.relative_to(ROOT)}")
    print(f"bytes={len(extracted.encode('utf-8'))}; sha256={hashlib.sha256(extracted.encode('utf-8')).hexdigest()}")

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
