#!/usr/bin/env python3
"""Construye contexto selectivo; siempre carga las instrucciones fusionadas del Director."""
from pathlib import Path
import argparse
import csv
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
MODULAR = ROOT / "05_WORKFLOW/WORKFLOW_MODULAR_V2"
V2 = ROOT / "05_WORKFLOW/WORKFLOW_V2_DIRECTOR_OPERADOR.md"
SUMMARY = ROOT / "00_MASTER/RESUMEN_REGLAS_AUTORALES.md"
INSTRUCTIONS = "00_MASTER/AGENT_DIRECTOR_INSTRUCTIONS.md"
PARTS = {f"parte{i}": f"02_PARTES_DEL_VIDEO/PART_{i:02d}_" + ["HOOK", "DATOS_BASICOS", "EXPERIENCIAS", "CULTURA", "PRECAUCIONES", "RECOMENDACIONES", "CONCLUSION"][i-1] + ".md" for i in range(1, 8)}
STAGE_MAP = {f"etapa{i}": f"etapa_{i:02d}.md" for i in range(11)}
COMPACT_BASE = [INSTRUCTIONS, "00_MASTER/RESUMEN_REGLAS_AUTORALES.md", "05_WORKFLOW/WORKFLOW_MODULAR_V2/operador/REGLAS_CONTROL_VISUAL.md"]
FULL_BASE = [INSTRUCTIONS, "00_MASTER/MASTER_INDEX.md", "00_MASTER/RESUMEN_REGLAS_AUTORALES.md", "05_WORKFLOW/WORKFLOW_MODULAR_V2/operador/REGLAS_CONTROL_VISUAL.md"]
STARTUP = ["05_WORKFLOW/WORKFLOW_MODULAR_V2/reglas_globales/05_configuracion_inicial.md", "05_WORKFLOW/WORKFLOW_MODULAR_V2/reglas_globales/13_instruccion_inicio.md"]
PROFILE_LIMITS = {"etapa": 25600, "parte": 25600, "miniaturas": 80000, "metadatos": 25600}


def safe_read(rel):
    p = (ROOT / rel).resolve()
    if ROOT.resolve() not in p.parents or not p.is_file():
        raise FileNotFoundError(f"Falta o queda fuera del kit: {rel}")
    return p.read_text(encoding="utf-8")


def resource_line(name, project):
    project_root = (ROOT / project).resolve()
    projects_root = (ROOT / "proyectos").resolve()
    if projects_root not in project_root.parents or not project_root.is_dir():
        raise ValueError("--project debe apuntar a una carpeta existente dentro de proyectos/.")
    path = project_root / "recursos.csv"
    if not path.is_file():
        raise FileNotFoundError(f"No existe {path.relative_to(ROOT)}")
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        found = [row for row in reader if row.get("archivo_o_recurso") == name]
    if not found:
        raise ValueError(f"No se encontró el recurso exacto {name!r}.")
    return "\t".join(found[0].keys()) + "\n" + "\t".join(found[0].values())


def main():
    p = argparse.ArgumentParser(description="Preparar contexto selectivo; parteN/etapaN eligen el perfil correspondiente por defecto.")
    p.add_argument("selection", nargs="?", help="etapa0–etapa10, parte1–parte7, audio, miniaturas o metadatos")
    p.add_argument("--perfil", choices=("minimo", "etapa", "parte", "miniaturas", "metadatos", "completo"), default=None)
    p.add_argument("--inicio-de-proyecto", action="store_true", help="Carga además 05_configuracion_inicial y 13_instruccion_inicio.")
    p.add_argument("--project", default="proyectos/nauru", help="Carpeta del episodio bajo proyectos/ (default: proyectos/nauru).")
    p.add_argument("--resource", help="En perfil metadatos, muestra la fila exacta de este recurso del episodio indicado.")
    p.add_argument("--output-size-only", action="store_true", help="Solo imprime los bytes UTF-8 del contexto.")
    args = p.parse_args()

    valid = set(STAGE_MAP) | set(PARTS) | {"audio", "miniaturas", "metadatos"}
    if args.selection and args.selection not in valid:
        p.error(f"Selección desconocida: {args.selection}")
    if args.perfil is None:
        if args.selection in PARTS: profile = "parte"
        elif args.selection in STAGE_MAP or args.selection == "audio": profile = "etapa"
        elif args.selection == "miniaturas": profile = "miniaturas"
        elif args.selection == "metadatos": profile = "metadatos"
        else: profile = "minimo"
    else:
        profile = args.perfil
    if profile == "minimo" and args.selection:
        p.error("El perfil minimo no lleva selección; quitá el argumento posicional.")
    if profile in {"etapa", "parte"} and not args.selection:
        p.error(f"El perfil {profile} requiere una selección.")
    if profile == "etapa" and args.selection not in set(STAGE_MAP) | {"audio", "miniaturas", "metadatos"}:
        p.error("El perfil etapa requiere etapa0–etapa10 o una selección auxiliar.")
    if profile == "parte" and args.selection not in set(PARTS):
        p.error("El perfil parte requiere parte1–parte7.")
    if profile == "miniaturas" and args.selection not in (None, "miniaturas"):
        p.error("El perfil miniaturas no carga otras selecciones.")
    if profile == "metadatos" and args.selection not in (None, "metadatos"):
        p.error("El perfil metadatos no carga otras selecciones.")
    if profile == "completo" and args.selection:
        p.error("El perfil completo no lleva selección: carga todo el corpus operativo.")
    if args.resource and profile != "metadatos":
        p.error("--resource solo se usa en el perfil metadatos.")

    if profile == "minimo": files = [INSTRUCTIONS]
    elif profile == "etapa":
        files = list(COMPACT_BASE)
        if args.selection in STAGE_MAP:
            files.append(f"05_WORKFLOW/WORKFLOW_MODULAR_V2/{STAGE_MAP[args.selection]}")
        elif args.selection == "audio":
            files += ["03_AUDIO/README_AUDIO.md", "proyectos/nauru/notas_audio.md", "05_WORKFLOW/WORKFLOW_MODULAR_V2/etapa_07.md"]
        elif args.selection == "miniaturas":
            files += ["04_MINIATURAS_Y_METADATA/BIBLIA_MAESTRA_DE_MINIATURAS_Y_TITULOS.md", "05_WORKFLOW/WORKFLOW_MODULAR_V2/titulos_miniaturas.md"]
        elif args.selection == "metadatos":
            files += ["12_METADATA_Y_CREDITOS/README.md", "05_WORKFLOW/WORKFLOW_MODULAR_V2/metadata_creditos.md"]
    elif profile == "parte": files = [*COMPACT_BASE, PARTS[args.selection]]
    elif profile == "miniaturas":
        # Solo reglas permanentes unificadas y la biblia de miniaturas: no carga el resto del corpus.
        files = [INSTRUCTIONS, "04_MINIATURAS_Y_METADATA/BIBLIA_MAESTRA_DE_MINIATURAS_Y_TITULOS.md"]
    elif profile == "metadatos":
        files = [INSTRUCTIONS, "12_METADATA_Y_CREDITOS/README.md", "05_WORKFLOW/WORKFLOW_MODULAR_V2/metadata_creditos.md", "proyectos/nauru/12_METADATA_Y_CREDITOS/README.md"]
    else:
        files = [*FULL_BASE,
            "01_ESTILO_GLOBAL/00_INDICE_Y_METODOLOGIA.md",
            *PARTS.values(), "03_AUDIO/README_AUDIO.md", "04_MINIATURAS_Y_METADATA/BIBLIA_MAESTRA_DE_MINIATURAS_Y_TITULOS.md",
            "05_WORKFLOW/WORKFLOW_V2_DIRECTOR_OPERADOR.md", "06_HERRAMIENTAS/README.md", "07_OPERADOR/README.md",
            "12_METADATA_Y_CREDITOS/README.md", "proyectos/nauru/notas_audio.md", "proyectos/nauru/recursos.csv",
            "proyectos/nauru/12_METADATA_Y_CREDITOS/PENDIENTES_RECURSOS.csv", *[f"05_WORKFLOW/WORKFLOW_MODULAR_V2/{x}" for x in STAGE_MAP.values()],
            "05_WORKFLOW/WORKFLOW_MODULAR_V2/titulos_miniaturas.md", "05_WORKFLOW/WORKFLOW_MODULAR_V2/metadata_creditos.md"]
    if args.inicio_de_proyecto:
        files.extend(STARTUP)

    seen, pieces = set(), []
    for rel in files:
        if rel in seen: continue
        seen.add(rel)
        pieces.append(f"\n\n{'='*24}\nDOCUMENTO: {rel}\n{'='*24}\n\n{safe_read(rel)}")
    if args.resource:
        pieces.append(f"\n\n{'='*24}\nRECURSO REGISTRADO: {args.resource}\n{'='*24}\n\n{resource_line(args.resource, args.project)}")
    context = "".join(pieces)
    size = len(context.encode("utf-8"))
    limit = 32000 if args.inicio_de_proyecto and profile in {"etapa", "parte"} else PROFILE_LIMITS.get(profile)
    if limit and size > limit:
        raise ValueError(f"El contexto {profile} supera su límite documentado de {limit} bytes: {size}.")
    if args.output_size_only: print(size)
    else:
        print(context)
        print(f"\n[CONTEXTO_BYTES_UTF8={size}; PERFIL={profile}; LIMITE={limit or 'sin límite específico'}; INICIO_DE_PROYECTO={'sí' if args.inicio_de_proyecto else 'no'}]")

if __name__ == "__main__":
    try: main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr); raise SystemExit(1)
