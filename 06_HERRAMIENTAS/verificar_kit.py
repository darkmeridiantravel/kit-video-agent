#!/usr/bin/env python3
"""Verifica integridad y estructura del kit v3.1 sin abrir ni modificar medios."""
from pathlib import Path
import csv
import hashlib
import json
import re
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def parse_table_actions(text, heading):
    start = text.find(heading)
    if start < 0:
        raise AssertionError(f"Falta heading de tabla: {heading}")
    tail = text[start:]
    next_heading = re.search(r"\n## ", tail[3:])
    if next_heading:
        tail = tail[:next_heading.start()+3]
    return re.findall(r"\|\s*`([a-z0-9_]+)`\s*\|", tail)


def main():
    # JSON files parse and the preserved original kit matches its SHA-256 list.
    json_files = sorted(ROOT.rglob("*.json"))
    for path in json_files:
        json.loads(path.read_text(encoding="utf-8"))
    manifest_path = ROOT / "00_MASTER/ORIGINALES_SHA256.json"
    original_manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    for rel, expected in original_manifest.items():
        path = ROOT / "99_ORIGINALES_INTACTOS" / rel
        require(path.is_file() and sha(path.read_bytes()) == expected, f"Original ausente/modificado: {rel}")
    print(f"PASS originales: {len(original_manifest)} archivos con SHA-256 coincidente")
    instruction_manifest = json.loads((ROOT / "00_MASTER/INSTRUCCIONES_V3_SHA256.json").read_text(encoding="utf-8"))
    require(len(instruction_manifest) == 2, "El manifiesto debe cubrir las dos instrucciones v3 fusionadas.")
    for rel, expected in instruction_manifest.items():
        path = ROOT / rel
        require(path.is_file() and sha(path.read_bytes()) == expected, f"Instrucción fuente histórica ausente/modificada: {rel}")
    print("PASS instrucciones fuente: dos archivos v3 preservados con hashes coincidentes")

    # Guide v2 content may only be extended at the end; all seven original prefixes are exact.
    base_manifest = json.loads((ROOT / "00_MASTER/GUIAS_V2_BASE_SHA256.json").read_text(encoding="utf-8"))
    require(len(base_manifest) == 7, "El manifiesto debe cubrir exactamente siete guías.")
    for rel, record in base_manifest.items():
        data = (ROOT / rel).read_bytes()
        n = record["base_bytes"]
        require(len(data) >= n and sha(data[:n]) == record["base_sha256"], f"Se alteró el texto base de {rel}")
        if rel != "02_PARTES_DEL_VIDEO/PART_04_CULTURA.md":
            require(len(data) == n, f"Se agregó texto fuera de PART_04_CULTURA.md: {rel}")
    part4 = (ROOT / "02_PARTES_DEL_VIDEO/PART_04_CULTURA.md").read_text(encoding="utf-8")
    require("Nota v3 (agregada; no sustituye el texto anterior)" in part4, "Falta el único añadido autorizado a Cultura.")
    print("PASS siete guías: los siete prefijos v2 coinciden; solo Cultura tiene un añadido final")

    # Miniature/title bible must match its independent hash manifest.
    miniature_manifest_path = ROOT / "00_MASTER/MINIATURAS_SHA256.json"
    if miniature_manifest_path.exists():
        miniature_manifest = json.loads(miniature_manifest_path.read_text(encoding="utf-8"))
        for rel, expected in miniature_manifest.items():
            path = ROOT / rel
            require(path.is_file() and sha(path.read_bytes()) == expected, f"Miniatura/metadata protegida ausente o modificada: {rel}")
        print(f"PASS miniaturas/metadatos protegidos: {len(miniature_manifest)} hashes coincidentes")
    else:
        raise AssertionError("Falta 00_MASTER/MINIATURAS_SHA256.json")

    # Generic state template and Nauru's project-local scope constraints.
    template_state = json.loads((ROOT / "00_MASTER/PROJECT_STATE_TEMPLATE.json").read_text(encoding="utf-8"))
    required = {"approved_stages", "pending_approval", "section_approvals", "next_action", "scope_constraints", "author_decisions", "youtube_ai_disclosure"}
    require(required.issubset(template_state), "Faltan campos del estado genérico.")
    require(template_state["approved_stages"] == [] and template_state["pending_approval"] is None, "La plantilla no puede autoconfirmar aprobaciones.")
    operator_auth = json.loads((ROOT / "config/operador_autorizado.json").read_text(encoding="utf-8"))
    auth_fields = {"nombre", "version", "equipo", "capacidades", "fecha_de_autorizacion", "estado"}
    require(auth_fields.issubset(operator_auth), "Faltan campos del registro de app Operador.")
    require(operator_auth["estado"] == "no_registrado" and all(operator_auth[k] in (None, []) for k in ("nombre", "version", "equipo", "fecha_de_autorizacion")) and operator_auth["capacidades"] == [], "El Operador debe iniciar bloqueado: no_registrado y sin permisos.")
    instruction_file = (ROOT / "00_MASTER/AGENT_DIRECTOR_INSTRUCTIONS.md").read_text(encoding="utf-8")
    require("config/operador_autorizado.json" in instruction_file and "cargá estas instrucciones unificadas siempre" in instruction_file.lower(), "Las instrucciones fusionadas no definen carga permanente del Director.")
    for pointer in ("00_MASTER/AGENT_INSTRUCTIONS.md", "00_MASTER/DIRECTOR_INSTRUCTIONS.md"):
        pointer_text = (ROOT / pointer).read_text(encoding="utf-8")
        require("AGENT_DIRECTOR_INSTRUCTIONS.md" in pointer_text, f"El archivo reemplazado no redirige a instrucciones unificadas: {pointer}")
    nstate = json.loads((ROOT / "proyectos/nauru/estado.json").read_text(encoding="utf-8"))
    require(not nstate.get("approved_stages"), "Nauru no debe registrar aprobaciones no recibidas.")
    require(any(".drp" in item and "solo como referencia" in item and "no modificar" in item for item in nstate.get("scope_constraints", [])), "El alcance del .drp no está registrado en estado.json de Nauru.")
    require((ROOT / "proyectos/_PLANTILLA_EPISODIO/estado.json").is_file() and (ROOT / "proyectos/_PLANTILLA_EPISODIO/progreso.txt").is_file(), "Faltan estado/progreso de la plantilla de episodio.")
    expected_dirs = [f"{i:02d}_" for i in range(14)]
    template_dirs = {p.name for p in (ROOT / "proyectos/_PLANTILLA_EPISODIO").iterdir() if p.is_dir()}
    for prefix in expected_dirs:
        require(any(name.startswith(prefix) for name in template_dirs), f"Falta carpeta de plantilla con prefijo {prefix}.")
    print("PASS estado/configuración: JSON válido; autorizaciones vacías; app Operador no_registrado y reglas unificadas cargables")
    print("PASS proyectos: estado válido, aprobaciones vacías y .drp limitado por el estado de Nauru")

    # CSV v3 classification and ordered pending queue.
    resource_path = ROOT / "proyectos/nauru/recursos.csv"
    with resource_path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f); resource_fields = reader.fieldnames; resources = list(reader)
    required_fields = {"archivo_o_recurso", "tipo_recurso", "subtipo_audio", "contenido_ia", "parece_realista", "licencia_derechos", "atribucion_requerida", "uso_declarado_por_autora", "licencia_verificada"}
    require(required_fields.issubset(resource_fields or []) and "estado_uso_confirmado" not in (resource_fields or []), "Faltan campos o quedó el esquema v3 anterior en recursos.csv.")
    names = [r["archivo_o_recurso"] for r in resources]
    require(len(resources) == 156 and len(names) == len(set(names)), "El registro de Nauru no tiene 156 nombres únicos.")
    audio = [r for r in resources if r["tipo_recurso"] == "audio"]
    music = [r for r in audio if r["subtipo_audio"] == "música"]
    sfx = [r for r in audio if r["subtipo_audio"] == "SFX"]
    require((len(audio), len(music), len(sfx)) == (56, 14, 42), "Clasificación MP3 esperada: 56 audio, 14 música, 42 SFX.")
    require(all(r["parece_realista"] in {"sí", "no", "revisar"} for r in resources), "Valor no permitido en parece_realista.")
    require(all(r["contenido_ia"] in {"sí", "no", "revisar"} for r in resources), "Valor no permitido en contenido_ia.")
    require(all(r["licencia_verificada"] in {"sí", "no"} for r in resources), "Valor no permitido en licencia_verificada.")
    migration = json.loads((ROOT / "00_MASTER/RECURSOS_V3_1_MIGRATION.json").read_text(encoding="utf-8"))
    require(migration.get("rows") == len(resources) and migration.get("uso_declarado_por_autora_preserved_exactly") is True, "Falta la evidencia de migración literal del CSV v3.1.")
    require(migration.get("migrated_csv_sha256") == sha(resource_path.read_bytes()), "El CSV cambió después de la migración verificada.")
    require(migration.get("licencia_verificada_initial_values") == {"no": len(resources)}, "La migración no dejó licencia_verificada=no para todas las filas iniciales.")
    sb = [r for r in music if r["archivo_o_recurso"].lower().startswith("sb_")]
    require(len(sb) == 11 and all("PENDIENTE" in r["origen_declarado"] and "no lo prueba" in r["origen_declarado"] for r in sb), "Los 11 sb_* deben quedar como hipótesis pendientes, no origen probado.")
    unknown_tracks = [r for r in music if r["archivo_o_recurso"] in {"Meanwhile.mp3", "Effervescence.mp3", "WithinOurNature.mp3"}]
    require(len(unknown_tracks) == 3 and all("Desconocido" in r["origen_declarado"] for r in unknown_tracks), "Las tres pistas sin fuente deben seguir desconocidas.")
    sfx_pattern = [r for r in sfx if "patrón típico de Pixabay" in r["origen_declarado"]]
    require(len(sfx_pattern) == 42, "Los 42 SFX deben registrar el patrón de nombre solo como indicio.")
    template_csv = ROOT / "proyectos/_PLANTILLA_EPISODIO/recursos.csv"
    with template_csv.open(encoding="utf-8-sig", newline="") as f:
        tr = csv.DictReader(f); require(tr.fieldnames == resource_fields and list(tr) == [], "CSV de plantilla debe tener solo cabecera v3.")
    pending_path = ROOT / "proyectos/nauru/12_METADATA_Y_CREDITOS/PENDIENTES_RECURSOS.csv"
    with pending_path.open(encoding="utf-8-sig", newline="") as f:
        pr = csv.DictReader(f); pending = list(pr)
    require(len(pending) == 155, "La cola debe cubrir los 155 recursos distintos del crudo.")
    priorities = [int(r["prioridad"]) for r in pending]
    require(priorities == sorted(priorities) and set(priorities) == {1,2,3,4,5}, "La cola no está ordenada por las cinco prioridades de riesgo.")
    author_pending = (ROOT / "proyectos/nauru/PENDIENTES_DE_LA_AUTORA.md").read_text(encoding="utf-8")
    pending_topics = ["FPS del proyecto", "escala/resolución", "cada receta de DaVinci", "Canva", "Animate My Maps", "stock", "Prueba real del EDL", "zoom", "Objetivo de loudness", "56 MP3", "YouTube Studio", "Carpeta de música y SFX", "Título y miniatura", "Foto de identidad", "cuota real"]
    require(all(topic.casefold() in author_pending.casefold() for topic in pending_topics), "Los pendientes de autora no cubren todos los temas requeridos por F2.")
    pending_rows = [line for line in author_pending.splitlines() if line.startswith("| ") and "PENDIENTE (autora)" in line]
    require(pending_rows and all(len(line.split("|")) == 6 for line in pending_rows), "Cada pendiente debe tener qué, por qué, bloqueo y estado en una tabla de cuatro campos.")
    print("PASS recursos: 156 filas únicas; campos v3.1; uso declarado preservado y licencias iniciales no verificadas; 56 audio; 155 pendientes")
    print(f"PASS pendientes: {len(pending_rows)} filas con qué/por qué/bloqueo/estado y todos los temas de F2")

    # Operator catalog has exactly one same-named, complete recipe per row.
    operator_dir = ROOT / "07_OPERADOR"
    catalog = (operator_dir / "catalogo_acciones.md").read_text(encoding="utf-8")
    visual = parse_table_actions(catalog, "## Acciones visuales del Operador")
    cli = parse_table_actions(catalog, "## Herramientas CLI del Director")
    require(len(visual) == 30 and len(cli) == 12, f"Conteo de catálogo incorrecto: visual={len(visual)}, cli={len(cli)}")
    recipe_dir = operator_dir / "recetas"
    recipes = {p.stem for p in recipe_dir.glob("*.md")}
    require(recipes == set(visual) | set(cli), f"Recetas no corresponden exactamente al catálogo; faltan={sorted((set(visual)|set(cli))-recipes)}, sobran={sorted(recipes-(set(visual)|set(cli)))}")
    sections = ["## PRECONDICIONES", "## ENTRADAS", "## PASOS", "## ÉXITO SE VE ASÍ", "## SI FALLA", "## ESTADO"]
    for name in sorted(recipes):
        text = (recipe_dir / f"{name}.md").read_text(encoding="utf-8")
        require(all(section in text for section in sections), f"Receta incompleta: {name}")
    for name in visual:
        text = (recipe_dir / f"{name}.md").read_text(encoding="utf-8")
        require("PENDIENTE (capturas de la autora)" in text, f"UI sin estado pendiente: {name}")
        require("config/operador_autorizado.json" in text and "no_registrado" in text, f"Receta UI sin bloqueo por registro no autorizado: {name}")
    require("modo=auditoria_solo_lectura" in (recipe_dir / "abrir_proyecto.md").read_text(encoding="utf-8"), "Falta modo auditoría en abrir_proyecto.")
    require("modo=edicion" in (recipe_dir / "importar_timeline_desde_archivo.md").read_text(encoding="utf-8"), "Falta modo edición en importación.")
    import_recipe=(recipe_dir / "importar_timeline_desde_archivo.md").read_text(encoding="utf-8")
    require("una timeline" in import_recipe and "FCPXML" in import_recipe and "OTIO" in import_recipe, "La receta EDL no documenta timelines múltiples/unión pendiente/alternativas futuras.")
    controls = [p.relative_to(ROOT).as_posix() for p in ROOT.rglob("REGLAS_CONTROL_VISUAL.md")]
    require(controls == ["05_WORKFLOW/WORKFLOW_MODULAR_V2/operador/REGLAS_CONTROL_VISUAL.md"], f"Debe existir una sola copia canónica: {controls}")
    print("PASS catálogo/recetas: 30 acciones visuales + 12 CLI, 42 recetas completas; registro/no_registrado controlado; UI pendiente; una regla visual")

    # Workflow source, modular exactness, key agreements, diff and launch selections.
    wf_path = ROOT / "05_WORKFLOW/WORKFLOW_V2_DIRECTOR_OPERADOR.md"
    wf = wf_path.read_text(encoding="utf-8")
    require("## 1.1. El Director" in wf and "## 1.2. El Operador" in wf, "Falta separación Director/Operador en sección 1.")
    require("config/operador_autorizado.json" in wf and "no_registrado" in wf and "captura + modelo + mouse/teclado" in wf, "Falta autorización explícita/registro de control del Operador.")
    require("Elegí el método de trabajo según la regla de selección de herramientas de la sección 2.6" in wf, "Principio 1.1.3 no apunta a 2.6.")
    require("## 2.1. El Operador" in wf, "Título 2.1 no corregido.")
    require(wf.count("### Alcance de verificación — regla única") == 1, "El alcance de verificación debe definirse una sola vez.")
    require(wf.count("No verifiques externamente los hechos de la narración") == 1, "D2 debe delimitar una sola vez la verificación de la narración.")
    for scope_term in ["mapas (nombres, límites y recorridos)", "documentos o capturas", "imágenes históricas", "procedencia/licencia/atribución"]:
        require(scope_term in wf, f"El alcance único D2 no incluye: {scope_term}")
    require("no simules control" in wf.lower() and "navegador, shell o capturas del host" in wf.lower(), "Falta límite de no simular control visual.")
    require("### Checklist previo a publicar: contenido generado o alterado" in wf and "música generada con IA" in wf, "Falta checklist de Studio/IA.")
    diff_path = ROOT / "WORKFLOW_V2_V3_1.diff"
    require(diff_path.is_file() and diff_path.stat().st_size > 0, "Falta diff v3.1 para revisión de la autora.")
    checker = subprocess.run([sys.executable, str(ROOT / "06_HERRAMIENTAS/dividir_workflow.py"), "check", str(wf_path), str(ROOT / "05_WORKFLOW/WORKFLOW_MODULAR_V2")], text=True, capture_output=True)
    require(checker.returncode == 0, "El workflow modular no reconstruye exactamente: " + checker.stderr + checker.stdout)
    check_data = json.loads(checker.stdout)
    require(check_data.get("exact_match") is True, "La reconstrucción modular no es exacta.")
    print(f"PASS workflow: exact_match=true; {check_data['bytes']} bytes; diff de {diff_path.stat().st_size} bytes")

    # Default part/stage selection and specialized profiles always load the unified instructions.
    builder = ROOT / "06_HERRAMIENTAS/construir_contexto.py"
    def context_run(*args):
        result = subprocess.run([sys.executable, str(builder), *args], text=True, capture_output=True)
        require(result.returncode == 0, f"Falla constructor {' '.join(args)}: {result.stderr}")
        return result.stdout
    part_context = context_run("parte4")
    stage_context = context_run("etapa2")
    mini_context = context_run("--perfil", "miniaturas")
    meta_context = context_run("--perfil", "metadatos")
    require("PERFIL=parte" in part_context and "AGENT_DIRECTOR_INSTRUCTIONS.md" in part_context, "parte4 no selecciona parte o no carga instrucciones fusionadas.")
    require("PERFIL=etapa" in stage_context and "AGENT_DIRECTOR_INSTRUCTIONS.md" in stage_context, "etapa2 no selecciona etapa o no carga instrucciones fusionadas.")
    mini_docs = re.findall(r"DOCUMENTO: ([^\n]+)", mini_context)
    require(mini_docs == ["00_MASTER/AGENT_DIRECTOR_INSTRUCTIONS.md", "04_MINIATURAS_Y_METADATA/BIBLIA_MAESTRA_DE_MINIATURAS_Y_TITULOS.md"], "El perfil miniaturas carga corpus ajeno a su módulo.")
    require("AGENT_DIRECTOR_INSTRUCTIONS.md" in meta_context and "BIBLIA_MAESTRA" not in meta_context, "El perfil metadatos no es selectivo.")
    for profile_text, limit, name in [(part_context, 25600, "parte"), (stage_context, 25600, "etapa"), (mini_context, 80000, "miniaturas"), (meta_context, 25600, "metadatos")]:
        match = re.search(r"CONTEXTO_BYTES_UTF8=(\d+)", profile_text)
        require(match and int(match.group(1)) <= limit, f"El perfil {name} excede su límite propio.")
    part_startup = context_run("parte4", "--inicio-de-proyecto")
    startup_match = re.search(r"CONTEXTO_BYTES_UTF8=(\d+)", part_startup)
    require(startup_match and int(startup_match.group(1)) <= 32000 and "LIMITE=32000" in part_startup, "El límite de inicio de proyecto no coincide con lo documentado.")
    all_sizes = {"parte": [], "etapa": [], "parte_inicio": [], "etapa_inicio": []}
    for selection in [*(f"parte{i}" for i in range(1, 8)), *(f"etapa{i}" for i in range(11))]:
        kind = "parte" if selection.startswith("parte") else "etapa"
        for startup in (False, True):
            args = [selection, "--output-size-only"] + (["--inicio-de-proyecto"] if startup else [])
            raw = context_run(*args).strip()
            require(raw.isdigit(), f"El perfil {selection} no devuelve un tamaño numérico.")
            size = int(raw)
            key = f"{kind}_inicio" if startup else kind
            all_sizes[key].append(size)
            limit = 32000 if startup else 25600
            require(size <= limit, f"{selection} {'con' if startup else 'sin'} inicio excede {limit} B: {size} B.")
    resource_context = context_run("--perfil", "metadatos", "--project", "proyectos/nauru", "--resource", resources[0]["archivo_o_recurso"])
    require(resources[0]["archivo_o_recurso"] in resource_context and "RECURSO REGISTRADO:" in resource_context, "Metadatos no muestra una fila exacta por nombre.")
    print("PASS contexto: defaults y topes en las 7 partes/11 etapas, con/sin inicio; instrucciones siempre cargadas; perfiles especializados selectivos")
    print("MEDICIÓN contexto B: " + "; ".join(f"{k}={min(v)}–{max(v)}" for k, v in all_sizes.items()))

    # Startup-only modules must not leak into ordinary stage/part profiles.
    python_sources = sorted((ROOT / "06_HERRAMIENTAS").glob("*.py")) + [ROOT / "09_PRUEBAS/ejecutar_pruebas_v3_1.py"]
    for source in python_sources:
        source_text = source.read_text(encoding="utf-8")
        compile(source_text, str(source), "exec")
    print(f"PASS scripts Python: compilación en memoria válida en {len(python_sources)} scripts")
    # Check relative Markdown links. Links may resolve relative to the document or kit root.
    broken=[]
    for md in ROOT.rglob("*.md"):
        text=md.read_text(encoding="utf-8")
        for dest in re.findall(r"\]\(([^)]+)\)", text):
            dest=dest.strip().strip("<>").split("#",1)[0].split("?",1)[0]
            if not dest or re.match(r"^(https?://|mailto:|tel:)", dest, re.I) or dest.startswith("#"):
                continue
            target1=(md.parent/dest).resolve(); target2=(ROOT/dest).resolve()
            if not target1.exists() and not target2.exists():
                broken.append(f"{md.relative_to(ROOT)} -> {dest}")
    require(not broken, "Enlaces Markdown internos rotos: " + "; ".join(broken[:12]))
    # The old path is allowed only inside the protected guide base, paired with the v3 route addendum.
    stale="12_METADATA_Y_CREDITOS/recursos.csv"
    stale_hits=[]
    for p in ROOT.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in {".md", ".py", ".json", ".txt", ".csv"}:
            continue
        rel=p.relative_to(ROOT).as_posix()
        if rel.startswith("99_ORIGINALES_INTACTOS/") or rel.startswith("99_REFERENCIAS_HISTORICAS/") or rel in {"02_PARTES_DEL_VIDEO/PART_04_CULTURA.md", "WORKFLOW_V2.diff", "06_HERRAMIENTAS/verificar_kit.py"}:
            continue
        try: body=p.read_text(encoding="utf-8")
        except UnicodeDecodeError: continue
        if stale in body:
            stale_hits.append(rel)
    require(not stale_hits, "Rutas operativas antiguas a recursos.csv: " + ", ".join(stale_hits))
    retired_terms = ("Agent S3", "OpenLLM")
    retired_hits = []
    for p in ROOT.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in {".md", ".py", ".json", ".txt", ".csv", ".diff"}:
            continue
        rel = p.relative_to(ROOT).as_posix()
        if rel.startswith("99_REFERENCIAS_HISTORICAS/") or rel.startswith("99_ORIGINALES_INTACTOS/") or rel == "06_HERRAMIENTAS/verificar_kit.py":
            continue
        try: body = p.read_text(encoding="utf-8")
        except UnicodeDecodeError: continue
        if any(term.casefold() in body.casefold() for term in retired_terms):
            retired_hits.append(rel)
    require(not retired_hits, "Referencias a proveedores/herramientas retirados fuera del histórico: " + ", ".join(retired_hits))
    require("proyectos/nauru/recursos.csv" in part4, "Cultura no aclara la ruta v3 del registro Nauru.")
    require(not (ROOT / "12_METADATA_Y_CREDITOS/recursos.csv").exists(), "Inventario de recursos sigue duplicado en la raíz global.")
    require(not (ROOT / "12_METADATA_Y_CREDITOS/notas_audio.md").exists(), "Notas Nauru siguen duplicadas en la raíz global.")
    require((ROOT / "99_REFERENCIAS_HISTORICAS/PROMPT_MAESTRO_3_ADAPTADO_A_BIBLIAS_DEL_CANAL.md").is_file(), "Falta Prompt Maestro adaptado en histórico.")
    require((ROOT / "99_REFERENCIAS_HISTORICAS/PROMPT_MAESTRO_3_ORIGINAL.txt").is_file(), "Falta Prompt Maestro original en histórico.")
    require(not list((ROOT / "05_WORKFLOW").glob("PROMPT_MAESTRO_3_*")), "Hay Prompt Maestro antiguo en el workflow operativo.")
    print("PASS rutas/documentación: enlaces relativos íntegros; registros movidos; prompts históricos fuera del workflow")
    print("PASS referencias: sin proveedores/herramientas retirados fuera de las referencias históricas")

    # No media or credentials are shipped; authorized app registration remains possible.
    forbidden={".mp4", ".mov", ".drp", ".zip", ".wav", ".mp3", ".m4a", ".flac"}
    media=[p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file() and p.suffix.lower() in forbidden]
    require(not media, "El paquete contiene medios/proyecto que no deben incluirse: " + ", ".join(media[:10]))
    bytecode=[p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_dir() and p.name == "__pycache__" or p.is_file() and p.suffix.lower() == ".pyc"]
    require(not bytecode, "El paquete contiene artefactos temporales Python: " + ", ".join(bytecode[:10]))
    config=(ROOT/"config/modelo.txt.ejemplo").read_text(encoding="utf-8")
    require("API_KEY=" not in config and "sk-" not in config and "token=" not in config.lower(), "La configuración de ejemplo contiene un secreto aparente.")
    print("PASS alcance: sin medios/DRP/secretos; el registro de app autorizada permanece disponible")
    print("RESULTADO: PASS — verificaciones estructurales v3.1 completadas")

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
