# Configuración

`modelo.txt.ejemplo` contiene solo campos de ejemplo; completá proveedor/modelos y límites con datos confirmados. No guardes claves, tokens, contraseñas ni cookies aquí.

## Herramienta de control visual autorizada

`operador_autorizado.json` registra la app Operador autorizada por la autora: `nombre`, `version`, `equipo`, `capacidades`, `fecha_de_autorizacion` y `estado`. La plantilla inicia con `estado: "no_registrado"` y campos vacíos: en ese estado el Operador no ejecuta ninguna acción visual.

Solo después de completar el registro, confirmar que corresponde al equipo y a la app activos, enumerar capacidades aprobadas y cambiar explícitamente el estado a `autorizado`, queda permitido el flujo de captura de pantalla + modelo + mouse/teclado de esa app, limitado a esas capacidades y a las recetas aprobadas. No se infieren permisos ni se amplían capacidades por una orden aislada. Para suspender, usá `estado: "suspendido"`. Fecha en formato ISO `AAAA-MM-DD`.

El registro es una condición necesaria del control; las capturas locales/versiones y la autorización específica para cada edición siguen siendo necesarias. No simules control con navegador, shell ni capturas del host.
