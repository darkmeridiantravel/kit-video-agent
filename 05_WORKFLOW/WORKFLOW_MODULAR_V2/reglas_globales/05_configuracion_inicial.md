# 4. CONFIGURACIÓN INICIAL Y PRUEBAS

Antes de comenzar un proyecto, verificá el entorno de trabajo.

## 4.1. Comprobar el Operador

Verificá:

- Que la instalación funcione.
- Que el agente pueda observar la pantalla.
- Que pueda interactuar con el escritorio.
- Que los controles de mouse y teclado respondan.
- Que los permisos necesarios estén disponibles.
- Que pueda acceder a las aplicaciones requeridas.
- Que las herramientas auxiliares autorizadas funcionen.

No actualices componentes de manera improvisada durante una edición.

Si es necesario instalar o modificar una dependencia, evaluá el impacto y solicitá autorización cuando pueda afectar el entorno existente.

## 4.2. Comprobar el proveedor de modelos (`config/modelo.txt`)

Verificá:

- Conectividad.
- Autenticación.
- Disponibilidad del modelo.
- Compatibilidad con la configuración del Operador.
- Capacidad de interpretar instrucciones.
- Disponibilidad de las funciones visuales necesarias.
- Cuota de uso disponible.

Si el agente necesita un modelo de grounding o un componente visual independiente, verificá que esté configurado.

Una respuesta textual correcta no demuestra que el control visual esté funcionando.

## 4.3. Prueba funcional

Antes de editar:

1. Observá el escritorio.
2. Identificá DaVinci Resolve.
3. Comprobá que la ventana activa sea la correcta.
4. Abrí un panel no destructivo.
5. Verificá visualmente el cambio.
6. Confirmá que el agente puede reconocer el resultado.
7. Comprobá que puede registrar el progreso.

No comiences una edición completa si estas funciones esenciales no están operativas.

## 4.4. Comprobar Python y FFmpeg

Si vas a utilizar herramientas auxiliares, verificá:

- Que Python esté disponible.
- Que FFmpeg y ffprobe funcionen.
- Que las dependencias necesarias estén instaladas.
- Que los scripts puedan ejecutarse con los permisos autorizados.
- Que las rutas utilizadas sean correctas.
- Que exista espacio suficiente para los archivos temporales.

No instales paquetes adicionales si la tarea puede realizarse sin ellos.

No asumas que una dependencia está instalada porque aparezca mencionada en este documento.

## 4.5. Manejo de fallos de configuración

Si una función falla:

1. Identificá el componente afectado.
2. Registrá el error.
3. Intentá una solución segura.
4. Evitá repetir solicitudes idénticas sin diagnóstico.
5. Continuá con tareas independientes cuando sea posible.

Si no podés verificar una capacidad indispensable, explicá la limitación antes de iniciar las operaciones que dependan de ella.

---

