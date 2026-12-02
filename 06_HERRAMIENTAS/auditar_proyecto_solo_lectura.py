#!/usr/bin/env python3
"""Audita en solo lectura el contenedor ZIP de un .drp, sin abrir ni alterar la timeline."""
from pathlib import Path
import argparse
import hashlib
import json
import sys
import zipfile

def main():
    ap = argparse.ArgumentParser(description="Comprobar contenedor y CRC de un .drp sin modificarlo ni validar una edición dentro de DaVinci.")
    ap.add_argument("project", type=Path, help="Ruta al .drp que se autorizó revisar en modo solo lectura.")
    args = ap.parse_args()
    src = args.project.expanduser().resolve()
    if not src.is_file():
        raise FileNotFoundError(src)
    if src.suffix.lower() != ".drp":
        raise ValueError("La entrada debe tener extensión .drp.")
    raw = src.read_bytes()
    if not zipfile.is_zipfile(src):
        raise ValueError("El archivo no se reconoce como contenedor ZIP .drp; no se escribió ni alteró nada.")
    with zipfile.ZipFile(src, "r") as archive:
        bad = archive.testzip()
        members = [{"ruta": item.filename, "bytes_descomprimidos": item.file_size} for item in archive.infolist()]
    report = {
        "archivo": src.name,
        "sha256": hashlib.sha256(raw).hexdigest(),
        "bytes": len(raw),
        "contenedor_zip": True,
        "integridad_crc": "PASS" if bad is None else f"FAIL: {bad}",
        "miembros": members,
        "alcance": "solo contenedor y CRC; no confirma edición, media enlazada, versión ni estado de timeline en DaVinci",
        "modificado": False
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if bad is not None:
        raise SystemExit(1)

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
