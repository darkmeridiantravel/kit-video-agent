# MASTER_INDEX.md — índice del kit oficial v3.1

## Orden de prioridad
1. Instrucciones de la plataforma y de la autora.
2. `00_MASTER/AGENT_DIRECTOR_INSTRUCTIONS.md` (instrucciones permanentes unificadas; el Director las carga siempre).
3. `05_WORKFLOW/WORKFLOW_V2_DIRECTOR_OPERADOR.md` y sus fragmentos exactos en `05_WORKFLOW/WORKFLOW_MODULAR_V2/`.
4. `01_ESTILO_GLOBAL/00_INDICE_Y_METODOLOGIA.md`.
5. La guía de la parte actual en `02_PARTES_DEL_VIDEO/`.
6. `04_MINIATURAS_Y_METADATA/BIBLIA_MAESTRA_DE_MINIATURAS_Y_TITULOS.md` solo para títulos/miniaturas.
7. `03_AUDIO/README_AUDIO.md` y `proyectos/<episodio>/notas_audio.md` para el audio específico.
8. `07_OPERADOR/catalogo_acciones.md` y la receta con nombre idéntico para acciones visuales/CLI.
9. `config/operador_autorizado.json`: el estado por defecto es `no_registrado`; con ese estado el Operador no actúa.
10. `proyectos/<episodio>/estado.json`, `progreso.txt`, recursos, créditos y pendientes para el episodio activo.

Si dos reglas autorales se contradicen y el texto no define prioridad, detené esa decisión y preguntale a la autora.

## Navegación
- Instrucciones permanentes fusionadas y mapa de reglas fuente: `00_MASTER/AGENT_DIRECTOR_INSTRUCTIONS.md` y `CHANGELOG_V3_1.md`.
- Workflow completo: `05_WORKFLOW/WORKFLOW_V2_DIRECTOR_OPERADOR.md`.
- Workflow modular: `05_WORKFLOW/WORKFLOW_MODULAR_V2/manifest.json`; usá `construir_contexto.py` para perfil mínimo, etapa, parte, miniaturas, metadatos o completo.
- `parteN` elige `parte` y `etapaN` elige `etapa` por defecto. Los perfiles miniaturas y metadatos cargan solo su módulo especializado además de las instrucciones permanentes; revisar límites en `06_HERRAMIENTAS/README.md`.
- Configuración inicial/instrucción de inicio: se cargan únicamente con `--inicio-de-proyecto`.
- Miniaturas y títulos: `04_MINIATURAS_Y_METADATA/BIBLIA_MAESTRA_DE_MINIATURAS_Y_TITULOS.md`.
- Audio: `03_AUDIO/README_AUDIO.md`; registros puntuales viven por episodio.
- Plantilla de episodio: `proyectos/_PLANTILLA_EPISODIO/`; copiala con un nombre nuevo para iniciar un proyecto.
- Episodio Nauru: `proyectos/nauru/README.md`, `estado.json`, `progreso.txt`, `recursos.csv`, `notas_audio.md` y `12_METADATA_Y_CREDITOS/`.
- Configuración sin secretos y registro del Operador: `config/README.md`, `config/modelo.txt.ejemplo` y `config/operador_autorizado.json`.
- Recetas visuales: `07_OPERADOR/README.md`; pasos de UI pendientes de capturas/versiones. No operar mientras el registro del Operador esté `no_registrado`.
- Prompts anteriores: `99_REFERENCIAS_HISTORICAS/`; no son workflow operativo.
- Diferencias de workflow: `WORKFLOW_V2_V3_1.diff`; pruebas reproducibles: `09_PRUEBAS/ejecutar_pruebas_v3_1.py`; salidas/límites: `RESULTADOS_PRUEBAS.md`; notas: `BUILD_NOTES.md` y `CHANGELOG_V3_1.md`.

## Corpus actualizado
El índice de estilo registra 12 referencias: 11 previas y Nauru como caso comparativo entre crudo y montaje final. Las fechas/publicación de Nauru no están confirmadas por captura de Studio. Los conteos antiguos siguen señalando la base de 11 cuando así se indique.
