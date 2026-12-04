# Workflows

- `WORKFLOW_V2_DIRECTOR_OPERADOR.md` es la fuente operativa autorizada.
- `WORKFLOW_MODULAR_V2/` contiene fragmentos exactos generados y un manifiesto para reconstruir el mismo texto.
- Los Prompt Maestro anteriores se trasladaron a `99_REFERENCIAS_HISTORICAS/`; no son operativos.
- La aplicación Director/Operador, el control visual y el puente DaVinci no se construyeron.

## Interfaz web JARVIS

El repositorio incluye una interfaz web conversacional en `web/` y una función serverless en `netlify/functions/chat.js`. Permite conversar con el Director y consultar el kit incluido en sus instrucciones; no es una app de control de escritorio ni reemplaza al Operador visual. Ver `NETLIFY_DEPLOY.md` para la configuración.
