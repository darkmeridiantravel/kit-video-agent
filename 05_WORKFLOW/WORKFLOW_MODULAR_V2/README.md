# Workflow modular v3.1

Los fragmentos se generan desde `../WORKFLOW_V2_DIRECTOR_OPERADOR.md` con `06_HERRAMIENTAS/dividir_workflow.py`. El archivo fuente es la autoridad; no edites fragmentos por separado.

- `manifest.json` fija el orden de reconstrucción y módulos de carga.
- `reglas_globales/` contiene reglas permanentes compartidas.
- `etapa_00.md` a `etapa_10.md` son etapas operativas.
- `operador/REGLAS_CONTROL_VISUAL.md` es la única copia canónica del control visual.
- `titulos_miniaturas.md` y `metadata_creditos.md` son módulos especializados.
- Antes de operar, verificá `config/operador_autorizado.json`: con `estado=no_registrado` no se ejecuta ninguna acción. La autorización de la app solo habilita capacidades expresamente registradas y no sustituye aprobaciones por acción.

Comprobá que las partes reconstruyen exactamente el workflow:

```bash
python3 06_HERRAMIENTAS/dividir_workflow.py check 05_WORKFLOW/WORKFLOW_V2_DIRECTOR_OPERADOR.md 05_WORKFLOW/WORKFLOW_MODULAR_V2
```

`construir_contexto.py` siempre incluye `00_MASTER/AGENT_DIRECTOR_INSTRUCTIONS.md`; carga configuración inicial e instrucción de inicio solo con `--inicio-de-proyecto`. Los perfiles y topes están en `06_HERRAMIENTAS/README.md`.
