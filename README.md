# Kit de biblias y workflow modular — v3.1

## Antes de iniciar un proyecto

1. Leé `00_MASTER/MASTER_INDEX.md` y `00_MASTER/AGENT_DIRECTOR_INSTRUCTIONS.md`; el Director debe cargar las instrucciones fusionadas en todos los perfiles.
2. Confirmá el modelo/configuración solo con la autora; `config/modelo.txt.ejemplo` no contiene secretos.
3. No ejecutes acciones visuales hasta que `config/operador_autorizado.json` esté completo y tenga `estado=autorizado`; la plantilla inicia `no_registrado`.
4. Copiá `proyectos/_PLANTILLA_EPISODIO/` a `proyectos/<episodio>/` y completá estado/progreso sin registrar aprobaciones que no ocurrieron.
5. Cargá el workflow desde `05_WORKFLOW/WORKFLOW_V2_DIRECTOR_OPERADOR.md`; para contexto modular seguí perfiles y límites descritos en `06_HERRAMIENTAS/README.md`.
6. Revisá pendientes generales y los de `proyectos/<episodio>/PENDIENTES_DE_LA_AUTORA.md`.
7. Mantené medios, créditos, `recursos.csv`, estado, progreso, bitácora y pendientes dentro de la carpeta del episodio.

## Estructura y alcance

`proyectos/nauru/` conserva estado, mediciones y datos operativos específicos. Las guías globales retienen solo observaciones de estilo; la procedencia, pendientes y registro del episodio están en esa carpeta.

Este kit es documental y contiene utilidades CLI; no contiene los medios ni el `.drp` del proyecto Nauru. Ese `.drp` se entregó únicamente como referencia de análisis y su timeline no se modifica. Las acciones de UI requieren registro autorizado, receta y capturas/versiones locales. No se realizaron pruebas de DaVinci, Canva ni Animate My Maps, ni auditoría legal de licencias/derechos o verificación factual de la narración.

## Pruebas y cambios

- Pruebas/salidas reales: `RESULTADOS_PRUEBAS.md`; repetir batería sintética con `python3 09_PRUEBAS/ejecutar_pruebas_v3_1.py`.
- Diff del workflow para aprobación de la autora: `WORKFLOW_V2_V3_1.diff`.
- Cambios v3.1, incluida la ubicación de cada regla fusionada: `CHANGELOG_V3_1.md`.
- Historia v3 y alcance de construcción: `CHANGELOG_V3.md` y `BUILD_NOTES.md`.
- Verificación estructural: `06_HERRAMIENTAS/verificar_kit.py`.

## Interfaz web JARVIS

Se incluye una interfaz web conversacional para el Director audiovisual. Para publicarla en Netlify, configurá `OPENAI_API_KEY` como variable de entorno secreta (y opcionalmente `JARVIS_ACCESS_CODE`) y seguí `NETLIFY_DEPLOY.md`. Esta interfaz no ejecuta acciones de escritorio: el Operador continúa sujeto a registro y autorización reales.
