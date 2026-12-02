#!/usr/bin/env python3
"""Añade o actualiza una fila explícita en el CSV elegido por la autora."""
from pathlib import Path
import argparse
import csv
import os
import tempfile
import sys

FIELDS = ["archivo_o_recurso", "tipo_recurso", "subtipo_audio", "origen_declarado", "URL_fuente", "autor_o_creador", "licencia_derechos", "atribucion_requerida", "uso_declarado_por_autora", "licencia_verificada", "verificacion", "contenido_ia", "parece_realista", "nota"]
REALISMO = ("sí", "no", "revisar")
IA = ("sí", "no", "revisar")

def main():
    ap = argparse.ArgumentParser(description="Registra procedencia sin inferir campos ausentes; requiere un CSV de episodio explícito.")
    ap.add_argument("--csv", type=Path, required=True, help="Ruta exacta autorizada al recursos.csv del episodio.")
    ap.add_argument("--file", required=True)
    ap.add_argument("--type", default="")
    ap.add_argument("--audio-subtype", default="")
    ap.add_argument("--source", default="")
    ap.add_argument("--url", default="")
    ap.add_argument("--creator", default="")
    ap.add_argument("--license", default="")
    ap.add_argument("--attribution", default="")
    ap.add_argument("--usage-declared", default="no confirmado", help="Texto declarado por la autora; no equivale a verificación de licencia.")
    ap.add_argument("--use-confirmed", action="store_true", help="Compatibilidad: registra que la autora declaró uso válido, sin verificar licencia.")
    ap.add_argument("--license-verified", choices=("sí", "no"), default="no", help="Por defecto no; usar sí solo tras verificación documentada.")
    ap.add_argument("--verification", default="PENDIENTE (autora): no verificado")
    ap.add_argument("--ai-content", choices=IA, default="revisar")
    ap.add_argument("--realistic", choices=REALISMO, default="revisar")
    ap.add_argument("--note", default="")
    ap.add_argument("--update", action="store_true", help="Reemplaza explícitamente una fila del mismo nombre.")
    args = ap.parse_args()
    path = args.csv.expanduser().resolve()
    if not path.parent.is_dir():
        raise FileNotFoundError(f"La carpeta de episodio no existe: {path.parent}")
    old = []
    if path.exists():
        with path.open(encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != FIELDS:
                raise ValueError("Encabezados CSV no coinciden con el esquema v3.1.")
            old = list(reader)
    elif path.name != "recursos.csv":
        raise ValueError("La salida nueva debe llamarse recursos.csv.")
    exists = any(r.get("archivo_o_recurso") == args.file for r in old)
    if exists and not args.update:
        raise ValueError("El recurso ya está registrado; usa --update tras revisar la fila.")
    row = {
        "archivo_o_recurso": args.file, "tipo_recurso": args.type, "subtipo_audio": args.audio_subtype,
        "origen_declarado": args.source, "URL_fuente": args.url, "autor_o_creador": args.creator,
        "licencia_derechos": args.license, "atribucion_requerida": args.attribution,
        "uso_declarado_por_autora": "sí, uso válido declarado por autora" if args.use_confirmed else args.usage_declared,
        "licencia_verificada": args.license_verified,
        "verificacion": args.verification, "contenido_ia": args.ai_content,
        "parece_realista": args.realistic, "nota": args.note
    }
    if exists:
        old = [r for r in old if r.get("archivo_o_recurso") != args.file]
    old.append(row)
    fd, tmp = tempfile.mkstemp(prefix=path.name + ".", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8-sig", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader(); writer.writerows(old)
        os.replace(tmp, path)
    except Exception:
        try: os.unlink(tmp)
        except OSError: pass
        raise
    print(f"Recurso registrado: {args.file}; destino explícito: {path.name}; licencia_verificada={args.license_verified}; contenido_ia={args.ai_content}; parece_realista={args.realistic}")

if __name__ == "__main__":
    try: main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr); raise SystemExit(1)
