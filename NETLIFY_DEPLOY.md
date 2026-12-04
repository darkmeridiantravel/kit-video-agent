# Publicar JARVIS en Netlify

El repositorio ahora incluye una interfaz web conversacional y una función serverless. La interfaz se publica desde `web/`; la función privada queda en `netlify/functions/`.

## Configuración

Netlify debe estar conectado a este repositorio y a la rama `main`. `netlify.toml` fija la carpeta publicada en `web`, la carpeta de funciones y la ruta `/api/chat`. No hace falta un comando de build para esta versión estática.

## Variables de entorno

En Netlify, abrir **Project configuration → Environment variables** y agregar:

- `OPENAI_API_KEY`: clave de API de OpenAI. Guardarla como secreto de Netlify, nunca en GitHub ni en archivos del navegador.
- `OPENAI_MODEL`: opcional. Por defecto se usa `gpt-6.2-sol`.
- `JARVIS_ACCESS_CODE`: recomendado. Define un código privado para impedir que terceros usen la cuota de API.

La función usa por defecto el modelo `gpt-6.2-sol` de OpenAI. Después de cambiar variables, ejecutar un nuevo deploy para aplicarlas a las funciones.

## Prueba básica

1. Abrir la URL de producción del sitio.
2. Confirmar que aparece la interfaz de JARVIS y no la página 404 de Netlify.
3. Si se definió `JARVIS_ACCESS_CODE`, ingresarlo en el panel de acceso.
4. Enviar un mensaje de prueba.

## Alcance y seguridad

- La clave de OpenAI se usa únicamente desde la función serverless; nunca se expone al navegador.
- Las solicitudes usan la API Responses con `store: false`.
- La conversación solo permanece en la memoria de la pestaña y se borra al recargar o iniciar otro chat.
- Esta versión es un Director conversacional. No controla DaVinci, Canva, el escritorio ni archivos locales.
- `config/operador_autorizado.json` permanece en `no_registrado`. No modificarlo automáticamente: requiere el registro real del Operador, equipo, versión y capacidades autorizadas.

## Solución de problemas

- **404 en la raíz:** comprobar que el deploy tomó el último commit de `main` y que el publish directory es `web` (definido en `netlify.toml`).
- **404 en `/api/chat`:** verificar que Netlify detectó `netlify/functions/chat.js` y que el directorio de funciones es `netlify/functions`.
- **Falta OPENAI_API_KEY:** agregar la variable en Netlify y volver a desplegar.
- **401 de OpenAI:** verificar la clave guardada en Netlify.
- **429:** revisar límites y facturación de la API.
