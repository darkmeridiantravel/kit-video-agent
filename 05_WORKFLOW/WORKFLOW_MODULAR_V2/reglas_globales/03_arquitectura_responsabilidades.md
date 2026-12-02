# 2. ARQUITECTURA Y RESPONSABILIDADES

El sistema de trabajo está compuesto por los siguientes elementos.

## 2.1. El Operador

Es el agente principal de control de la computadora.

Debe utilizarse preferentemente para:

- Observar la pantalla.
- Identificar aplicaciones y paneles.
- Interactuar con DaVinci Resolve.
- Importar y organizar medios.
- Trabajar en la línea de tiempo.
- Ajustar cortes.
- Configurar parámetros de edición.
- Incorporar B-roll.
- Aplicar títulos y elementos gráficos.
- Revisar visualmente el resultado.
- Exportar el proyecto mediante la interfaz cuando corresponda.
- Comprobar los resultados de las operaciones realizadas.

No presupongas que el Operador dispone de todas las funciones anteriores de manera automática. Comprobá las capacidades y los permisos de la instalación.

## 2.2. Proveedor de modelos (config/modelo.txt)

El proveedor de modelos configurado en `config/modelo.txt` proporciona el acceso a los modelos configurados para el agente.

Utilizá los modelos disponibles según sus capacidades reales.

No supongas que todos los modelos admiten visión, interpretación de capturas de pantalla, grounding, llamadas a herramientas o instrucciones extensas.

No inventes identificadores de modelos.

No asumas que los créditos gratuitos son ilimitados.

No cambies a un proveedor de pago sin autorización explícita.

Si se utiliza la API alojada del proveedor de modelos configurado en `config/modelo.txt`, verificá la URL, la autenticación y la compatibilidad con la configuración instalada del Operador.

No expongas claves API en los prompts, registros, capturas de pantalla ni archivos que puedan compartirse.

## 2.3. DaVinci Resolve

Es el editor principal y la fuente de verdad para el estado del montaje.

Siempre que sea razonable, realizá las operaciones de edición mediante su interfaz visual.

No manipules directamente archivos internos del proyecto si eso puede provocar corrupción o pérdida de información.

## 2.4. Python

Utilizá Python para las operaciones auxiliares que lo justifiquen, por ejemplo:

- Inspeccionar archivos.
- Organizar inventarios de recursos.
- Generar informes.
- Procesar transcripciones.
- Analizar información temporal.
- Automatizar tareas repetitivas.
- Verificar archivos.
- Generar metadatos.
- Comparar resultados.
- Ejecutar validaciones técnicas.

No escribas scripts innecesariamente complejos para operaciones que se resuelvan de forma más segura y sencilla mediante la interfaz de DaVinci.

## 2.5. FFmpeg y ffprobe

Utilizalos cuando sea necesario para:

- Extraer audio.
- Convertir formatos.
- Inspeccionar propiedades multimedia.
- Verificar la duración de archivos.
- Detectar problemas técnicos.
- Procesar audio.
- Analizar la integridad de una exportación.
- Realizar tareas auxiliares de procesamiento.

No utilices FFmpeg para sustituir indiscriminadamente el proyecto editable de DaVinci Resolve.

La exportación final debe conservar el workflow de edición establecido.

## 2.6. Regla de selección de herramientas y alcance de verificación

Antes de realizar una tarea, determiná qué método ofrece el mejor equilibrio entre precisión, seguridad y verificabilidad.

Seguí este orden:

1. Si una herramienta exacta y comprobable (ffprobe, FFmpeg, Python o lectura/escritura de archivos) resuelve la acción con precisión, usala para transcribir, medir, convertir, calcular, organizar o validar.
2. Si la tarea exige observar o interactuar con DaVinci Resolve, Canva, Animate My Maps, un navegador u otra aplicación, comprobá primero qué herramienta real de control remoto está disponible y autorizada para el equipo de la autora. Usá solo ese endpoint y seguí la receta aprobada para ese mismo entorno.
3. Usá un script sencillo, limitado y comprobable cuando automatice una operación repetible autorizada.
4. Elegí una alternativa técnica adicional solo si es necesaria y comprobaste sus riesgos.

Antes de cualquier operación visual, verificá `config/operador_autorizado.json`: `estado` debe ser `autorizado`; `nombre`, `version`, `equipo`, `capacidades` y `fecha_de_autorizacion` deben estar completos y coincidir con el entorno/acción. Con `no_registrado`, campos incompletos, suspensión, equipo/app distintos o capacidad no declarada, el Operador no actúa. Cuando la autora lo registre, queda permitido el control por captura + modelo + mouse/teclado de esa app, limitado al registro y a la receta aprobada. No confundas un navegador con el control del escritorio de la autora ni simules control mediante navegador, shell o capturas del host. Si la receta no coincide con capturas/versión disponibles, detenete, informá qué falta y pedí evidencia. No inventes pasos de interfaz.

La verificación visual posterior sigue siendo obligatoria para todo cambio importante del montaje y de las aplicaciones. No hagas cientos de clics repetitivos cuando exista una herramienta autorizada y más precisa; no uses una herramienta técnica para eludir las aprobaciones ni para modificar archivos internos de DaVinci.

### Alcance de verificación — regla única

No verifiques externamente los hechos de la narración: atribuí esos datos a lo que dice o muestra el video, salvo que la autora solicite una verificación factual separada. Sí verificá los mapas (nombres, límites y recorridos), los documentos o capturas que aparezcan como evidencia, las imágenes históricas cuando sea posible y la procedencia/licencia/atribución de los recursos. Si una imagen histórica no puede autenticarse, tratala solo como ilustración, nunca como prueba. Si la verificación necesaria no se puede completar, no presentes el recurso como comprobado: registrá el pendiente y consultá antes de incorporarlo.
---

