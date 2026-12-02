#!/usr/bin/env python3
"""Batería reproducible v3.1: sólo medios sintéticos; no usa el material de Nauru ni abre DaVinci."""
from pathlib import Path
import csv
import json
import shlex
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
RUN = Path('/tmp/kit_v3_1_validation')
REPORT = ROOT / 'RESULTADOS_PRUEBAS.md'
records = []

def record(label, argv, *, expect=0):
    args = [str(x) for x in argv]
    p = subprocess.run(args, cwd=ROOT, text=True, capture_output=True)
    output = (p.stdout + (('\n[stderr]\n' + p.stderr) if p.stderr else '')).strip()
    records.append((label, shlex.join(args), p.returncode, output))
    if p.returncode != expect:
        raise RuntimeError(f'{label}: exit {p.returncode}, esperado {expect}: {output}')
    return output


def main():
    if RUN.exists():
        shutil.rmtree(RUN)
    RUN.mkdir(parents=True)
    # Clean, deterministic synthetic audiovisual input.
    media = RUN / 'sintetico_1s.mp4'
    record('Crear medio sintético (video negro + tono)', [
        'ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
        '-f', 'lavfi', '-i', 'color=c=black:s=320x180:r=30:d=1',
        '-f', 'lavfi', '-i', 'sine=frequency=440:sample_rate=48000:duration=1',
        '-shortest', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac', str(media)
    ])

    tool = ROOT / '06_HERRAMIENTAS'
    # Default selection, specialized profiles, startup modules, and a single resource row.
    for name, cmd in [
        ('perfil parte por defecto', [sys.executable, tool/'construir_contexto.py', 'parte4', '--output-size-only']),
        ('perfil etapa por defecto', [sys.executable, tool/'construir_contexto.py', 'etapa2', '--output-size-only']),
        ('perfil de parte al inicio de proyecto', [sys.executable, tool/'construir_contexto.py', 'parte4', '--inicio-de-proyecto', '--output-size-only']),
        ('perfil miniaturas aislado', [sys.executable, tool/'construir_contexto.py', '--perfil', 'miniaturas', '--output-size-only']),
        ('perfil metadatos aislado', [sys.executable, tool/'construir_contexto.py', '--perfil', 'metadatos', '--output-size-only']),
    ]:
        record(name, cmd)

    with (ROOT/'proyectos/nauru/recursos.csv').open(encoding='utf-8-sig', newline='') as f:
        first_resource = next(csv.DictReader(f))['archivo_o_recurso']
    out = record('Consulta selectiva de un recurso', [sys.executable, tool/'construir_contexto.py', '--perfil', 'metadatos', '--project', 'proyectos/nauru', '--resource', first_resource])
    if first_resource not in out:
        raise RuntimeError('El perfil de metadatos no encontró el recurso solicitado.')
    records.append(('Aserción: el recurso exacto aparece en el perfil', 'assert <nombre exacto del CSV> in stdout', 0, first_resource))

    # The zoom test generates and analyses its own 1920x1080 / 150-frame fixture.
    record('Zoom suave, prueba sintética de 150 cuadros', [sys.executable, tool/'prueba_zoom_subpixel.py'])
    record('Diagnóstico técnico del medio sintético', [sys.executable, tool/'analisis_tecnico.py', media, '--black-min', '0.1', '--silence-min', '0.1', '--json-out', RUN/'diagnostico.json'])

    # EDL generator smoke test with one video and one audio event, separate outputs.
    cuts = RUN/'cortes.json'
    cuts.write_text(json.dumps({'tracks': [
        {'id':'V1', 'kind':'video', 'clips':[{'file':media.name, 'source_in_s':0, 'source_out_s':0.5, 'record_in_s':0, 'record_out_s':0.5}]},
        {'id':'A1', 'kind':'audio', 'clips':[{'file':media.name, 'source_in_s':0, 'source_out_s':0.5, 'record_in_s':0, 'record_out_s':0.5}]},
    ]}, indent=2), encoding='utf-8')
    record('Generar EDLs sintéticos separados por pista', [sys.executable, tool/'generar_archivo_de_edicion.py', cuts, RUN/'sintetico', '--fps', '30', '--start-tc', '01:00:00:00', '--title', 'PRUEBA V3.1'])
    for name in ('sintetico_V1.edl', 'sintetico_A1.edl'):
        p=RUN/name
        if not p.is_file() or 'not imported or tested in DaVinci Resolve' not in p.read_text(encoding='utf-8'):
            raise RuntimeError(f'EDL ausente o sin nota de límite: {name}')
    records.append(('Aserción: dos EDL separados y con nota de límite', 'assert EDL V1 and A1 exist; DaVinci remains untested', 0, 'V1: presente; A1: presente; ambos señalan que no se importaron ni probaron en DaVinci.'))

    # Register against a temporary copy of the blank episode template.
    ep = RUN/'episodio'; ep.mkdir()
    temp_csv = ep/'recursos.csv'
    shutil.copy2(ROOT/'proyectos/_PLANTILLA_EPISODIO/recursos.csv', temp_csv)
    record('Registrar un recurso sintético con defaults seguros', [sys.executable, tool/'registrar_recurso.py', '--csv', temp_csv, '--file', media.name, '--type', 'video', '--source', 'medio sintético de prueba', '--usage-declared', 'prueba temporal'])
    with temp_csv.open(encoding='utf-8-sig', newline='') as f:
        row=next(csv.DictReader(f))
    if row['uso_declarado_por_autora'] != 'prueba temporal' or row['licencia_verificada'] != 'no':
        raise RuntimeError('El registro sintético no mantuvo la declaración o el default de licencia.')
    records.append(('Aserción: uso declarado y licencia por defecto', 'assert declared value preserved and license_verified=no', 0, f"uso_declarado_por_autora={row['uso_declarado_por_autora']}; licencia_verificada={row['licencia_verificada']}"))

    # Exact modular reconstruction and full structural suite.
    record('Reconstrucción exacta del workflow', [sys.executable, tool/'dividir_workflow.py', 'check', ROOT/'05_WORKFLOW/WORKFLOW_V2_DIRECTOR_OPERADOR.md', ROOT/'05_WORKFLOW/WORKFLOW_MODULAR_V2'])
    record('Verificador estructural integral v3.1', [sys.executable, tool/'verificar_kit.py'])

    lines = [
        '# RESULTADOS_PRUEBAS — kit v3.1',
        '',
        '## Alcance y método',
        '',
        'Runner: `09_PRUEBAS/ejecutar_pruebas_v3_1.py`. Se ejecutó desde la carpeta extraída del kit. Usa únicamente un MP4 sintético creado en `/tmp/kit_v3_1_validation/` (320×180, 30 fps, 1 s, negro + tono) y los medios de prueba sintéticos que genera el test de zoom. No usa `PXL_20261026_155202456.mp4`, `Nauru.mp4` ni `serie 82 bucketlist.drp`; no abre DaVinci, Canva ni Animate My Maps; no cambia la timeline; no prueba el control de mouse/teclado de ninguna app.',
        '',
        'Cada bloque incluye comando y salida capturada en esta ejecución. Los perfiles se prueban también dentro de `verificar_kit.py`; las recetas de UI permanecen pendientes de capturas/versiones locales.',
        '',
        '## Pruebas ejecutadas y salidas',
        ''
    ]
    for idx, (label, command, code, output) in enumerate(records, 1):
        lines += [f'### P{idx:02d} — {label}', '', f'**Salida (exit {code}):**', '', '```text', output or '[sin salida]', '```', '']
    lines += [
        '## Migración del CSV',
        '',
        'Comparación adicional realizada durante la construcción contra `proyectos/nauru/recursos.csv` extraído directamente de `kit_oficial_v3.zip`: 156 filas fuente y 156 migradas; 156 nombres iguales; los 156 valores de `estado_uso_confirmado` coinciden literalmente con `uso_declarado_por_autora`. `licencia_verificada` quedó `no` en las 156 filas iniciales. El verificador comprueba el hash del CSV migrado y los conteos del manifiesto.',
        '',
        '## Medición de perfiles',
        '',
        'Los tamaños de parte4, etapa2, parte4 con inicio, miniaturas y metadatos se muestran en P02–P06 de esta ejecución. El verificador además recorre las siete partes y once etapas, con y sin módulos de inicio, y reporta rangos medidos en P16. Topes: parte/etapa 25.600 B; con `--inicio-de-proyecto`, 32.000 B; miniaturas 80.000 B; metadatos 25.600 B.',
        '',
        '## Límites no validados',
        '',
        '- Sin captura ni automatización de DaVinci/Canva/Animate My Maps: los pasos de UI de las 30 recetas visuales no fueron ejecutados ni confirmados; siguen marcados pendientes.',
        '- El import de EDL no se probó en DaVinci. La unión descrita en la receta es conceptual y queda pendiente de observar la versión/UI de la autora.',
        '- El zoom sintético valida suavidad geométrica en el test definido; no valida encuadre, nitidez ni estética sobre material real.',
        '- No se verificaron factualidad narrativa, licencias, derechos, disponibilidad de música ni la configuración de divulgación final en YouTube Studio.',
        '',
        '## Últimas órdenes reproducibles',
        '',
        'Desde la raíz del kit:',
        '',
        '```bash',
        'python3 09_PRUEBAS/ejecutar_pruebas_v3_1.py',
        'python3 06_HERRAMIENTAS/verificar_kit.py',
        'python3 06_HERRAMIENTAS/dividir_workflow.py check 05_WORKFLOW/WORKFLOW_V2_DIRECTOR_OPERADOR.md 05_WORKFLOW/WORKFLOW_MODULAR_V2',
        '```',
        '',
        'Para repetir zoom solamente: `python3 06_HERRAMIENTAS/prueba_zoom_subpixel.py`. El registro de la app Operador se mantiene `no_registrado`; las acciones de UI quedan bloqueadas hasta que la autora complete la configuración y sus capturas locales.',
        ''
    ]
    REPORT.write_text('\n'.join(lines), encoding='utf-8')
    print(f'PASS: {len(records)} pruebas/grupos ejecutados; informe actualizado: {REPORT.name}')
    print(f'RUN_DIR={RUN}')
    print(f'REPORT_BYTES={REPORT.stat().st_size}')

if __name__ == '__main__':
    main()
