#!/usr/bin/env python3
"""Divide un workflow Markdown por secciones y etapas, con reconstrucción exacta.

Uso:
  python dividir_workflow.py split WORKFLOW_V2_DIRECTOR_OPERADOR.md WORKFLOW_MODULAR_V2
  python dividir_workflow.py check WORKFLOW_V2_DIRECTOR_OPERADOR.md WORKFLOW_MODULAR_V2

No modifica el workflow de origen. La salida conserva fragmentos exactos y un
manifest.json que permite rearmar el texto en su orden original.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re
import shutil
import sys


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def heading_blocks(text: str):
    """Devuelve los bloques H1 fuera de fences, conservando bytes/texto exacto."""
    lines = text.splitlines(keepends=True)
    offsets = []
    pos = 0
    in_fence = False
    fence_char = None
    for line in lines:
        stripped = line.lstrip()
        fence = re.match(r'(```+|~~~+)', stripped)
        if fence:
            mark = fence.group(1)[0]
            if not in_fence:
                in_fence, fence_char = True, mark
            elif mark == fence_char:
                in_fence, fence_char = False, None
        elif not in_fence and re.match(r'^# ', line):
            offsets.append(pos)
        pos += len(line)
    if not offsets:
        raise ValueError('No se encontraron encabezados H1 Markdown fuera de bloques de código.')
    blocks = []
    starts = [0] + offsets[1:]
    # El primer H1 normalmente está al inicio; si hay preámbulo, se conserva con él.
    for i, start in enumerate(starts):
        end = starts[i + 1] if i + 1 < len(starts) else len(text)
        blocks.append(text[start:end])
    return blocks


def split_stage_block(block: str):
    lines = block.splitlines(keepends=True)
    offsets = []
    pos = 0
    in_fence = False
    fence_char = None
    for line in lines:
        stripped = line.lstrip()
        fence = re.match(r'(```+|~~~+)', stripped)
        if fence:
            mark = fence.group(1)[0]
            if not in_fence:
                in_fence, fence_char = True, mark
            elif mark == fence_char:
                in_fence, fence_char = False, None
        elif not in_fence:
            m = re.match(r'^## ETAPA\s+(\d+)\b', line)
            if m:
                offsets.append((pos, int(m.group(1))))
        pos += len(line)
    if [n for _, n in offsets] != list(range(11)):
        raise ValueError('La sección de workflow debe contener ETAPA 0 hasta ETAPA 10 en orden.')
    chunks = []
    # Encabezado e introducción de la sección 8 pertenecen a etapa_00.
    first_pos = offsets[0][0]
    preface = block[:first_pos]
    for i, (start, stage) in enumerate(offsets):
        end = offsets[i + 1][0] if i + 1 < len(offsets) else len(block)
        chunk = block[start:end]
        if stage == 0:
            chunk = preface + chunk
        chunks.append((stage, chunk))
    return chunks


def classify(block: str, index: int):
    first = next((ln for ln in block.splitlines() if ln.startswith('# ')), '#')
    if first.startswith('# WORKFLOW V2') or first.startswith('# PROMPT MAESTRO'):
        return ('reglas_globales/00_portada.md', block)
    m = re.match(r'^#\s+(\d+(?:\.\d+)?)\.?\s*(.*)$', first)
    if not m:
        raise ValueError(f'Encabezado no reconocido: {first}')
    sec = m.group(1)
    if sec == '8':
        return ('__stages__', block)
    if sec == '6':
        return ('operador/REGLAS_CONTROL_VISUAL.md', block)
    if sec == '9':
        return ('titulos_miniaturas.md', block)
    if sec == '10':
        return ('metadata_creditos.md', block)
    names = {
        '0.1': '01_lectura_documentos.md',
        '1': '02_identidad_mision.md',
        '2': '03_arquitectura_responsabilidades.md',
        '3': '04_jerarquia_instrucciones.md',
        '4': '05_configuracion_inicial.md',
        '5': '06_organizacion_carpetas.md',
        '7': '07_proteccion_proyecto.md',
        '11': '08_registro_progreso.md',
        '12': '09_manejo_errores.md',
        '13': '10_uso_modelos_creditos.md',
        '14': '11_seguridad_privacidad.md',
        '15': '12_condiciones_finalizacion.md',
        '16': '13_instruccion_inicio.md',
    }
    if sec not in names:
        raise ValueError(f'Sección no asignada: {first}')
    return ('reglas_globales/' + names[sec], block)


def split(source: Path, outdir: Path):
    raw = source.read_bytes()
    text = raw.decode('utf-8')
    blocks = heading_blocks(text)
    outdir.mkdir(parents=True, exist_ok=True)
    # No borrar datos ajenos a la herramienta: se requiere un destino vacío o de su propiedad.
    expected_marker = outdir / '.workflow_modular_generated'
    if any(outdir.iterdir()) and not expected_marker.exists():
        raise FileExistsError(f'El destino no está vacío y no contiene el marcador de esta herramienta: {outdir}')
    if expected_marker.exists():
        for child in list(outdir.iterdir()):
            if child.is_dir(): shutil.rmtree(child)
            elif child.name != expected_marker.name: child.unlink()
    seq = []
    global_files = []
    stage_files = {}
    for i, block in enumerate(blocks):
        dest, content = classify(block, i)
        if dest == '__stages__':
            for number, chunk in split_stage_block(content):
                rel = f'etapa_{number:02d}.md'
                target = outdir / rel
                target.write_text(chunk, encoding='utf-8', newline='')
                seq.append(rel); stage_files[str(number)] = rel
            continue
        target = (outdir / dest).resolve()
        if outdir.resolve() not in target.parents:
            raise ValueError(f'Ruta de destino fuera del módulo: {dest}')
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding='utf-8', newline='')
        rel = target.relative_to(outdir.resolve()).as_posix()
        seq.append(rel)
        if rel.startswith('reglas_globales/'): global_files.append(rel)
    # El bloque visual se conserva como fragmento canónico dentro del módulo.
    marker = outdir / '.workflow_modular_generated'
    marker.write_text('Generado por 06_HERRAMIENTAS/dividir_workflow.py\n', encoding='utf-8')
    operator_control = (outdir / 'operador/REGLAS_CONTROL_VISUAL.md').resolve()
    if not operator_control.is_file():
        raise FileNotFoundError('No se creó el fragmento de control visual del Operador.')
    rel_control = operator_control.relative_to(outdir.resolve()).as_posix()
    # Se conserva una sola copia canónica dentro del módulo; no duplicar en 07_OPERADOR.
    manifest = {
        'source_name': source.name,
        'source_sha256': sha(raw),
        'encoding': 'UTF-8',
        'sequence': seq,
        'global_files': global_files,
        'stage_files': stage_files,
        'operator_control_file': rel_control,
        'note': 'Los fragmentos son copias exactas; los resúmenes/indexes no sustituyen reglas del workflow.',
    }
    (outdir / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    check(source, outdir)
    return manifest


def check(source: Path, outdir: Path):
    manifest = json.loads((outdir / 'manifest.json').read_text(encoding='utf-8'))
    chunks = []
    for rel in manifest['sequence']:
        chunks.append((outdir / rel).read_bytes())
    rebuilt = b''.join(chunks)
    original = source.read_bytes()
    if rebuilt != original:
        raise AssertionError(f'Reconstrucción distinta: source={sha(original)} rebuilt={sha(rebuilt)}')
    return {'exact_match': True, 'source_sha256': sha(original), 'rebuilt_sha256': sha(rebuilt), 'bytes': len(original), 'segments': len(chunks)}


def main():
    ap = argparse.ArgumentParser(description='Dividir o reconstruir el workflow preservando el orden y contenido exactos.')
    sub = ap.add_subparsers(dest='cmd', required=True)
    sp = sub.add_parser('split'); sp.add_argument('source', type=Path); sp.add_argument('outdir', type=Path)
    cp = sub.add_parser('check'); cp.add_argument('source', type=Path); cp.add_argument('outdir', type=Path)
    args = ap.parse_args()
    try:
        if args.cmd == 'split':
            m = split(args.source, args.outdir)
            result = check(args.source, args.outdir)
            print(json.dumps({'status':'ok', **result}, ensure_ascii=False))
        else:
            print(json.dumps({'status':'ok', **check(args.source, args.outdir)}, ensure_ascii=False))
    except Exception as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        raise SystemExit(1)

if __name__ == '__main__':
    main()
