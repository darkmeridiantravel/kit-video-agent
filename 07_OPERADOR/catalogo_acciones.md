# Catálogo de acciones y herramientas

Cada orden visual contiene **una sola acción** y referencia una receta con el mismo nombre. La app Operador debe estar registrada en `config/operador_autorizado.json` con `estado=autorizado`, versión/equipo/capacidades coincidentes y capturas/versiones locales para la receta. Con `no_registrado`, no se ejecuta ninguna acción. El Director elige y verifica; el Operador solo ejecuta la acción aprobada.

## Acciones visuales del Operador

| Acción | Alcance permitido | Verificación observable |
|---|---|---|
| `abrir_proyecto` | Requiere `modo=auditoria_solo_lectura` (abre sin modificar) o `modo=edicion` (solo copia con respaldo; guardar requiere autorización). La app Operador debe estar registrada/autorizada. | Se ve la ruta/proyecto y modo exactos; en auditoría no hay cambios; en edición la copia y respaldo están identificados. |
| `abrir_pagina` | Abrir una URL exacta suministrada o previamente verificada, sin iniciar sesión ni conceder permisos por cuenta propia. | La página solicitada y su dominio exacto quedan visibles, sin alertas de seguridad ni formularios inesperados. |
| `ir_a_timecode` | Navegar al timecode indicado sin mover, cortar ni seleccionar clips para edición. | La reproducción o posición del cabezal corresponde al timecode solicitado, y el proyecto permanece sin cambios. |
| `importar_timeline_desde_archivo` | `modo=auditoria_solo_lectura` inspecciona EDL sin importarlo; `modo=edicion` importa en copia con respaldo y aprobación expresa. Un EDL genera una timeline; unirlas queda pendiente de capturas. | Auditoría registra EDL sin alterar proyecto; edición muestra cada timeline importada y mantiene fuente/respaldo intactos. |
| `reproducir_preview` | Reproducir el rango solicitado sin editarlo ni cambiar parámetros. | Se observa y escucha el inicio y final definidos; se registra cualquier defecto como observación, no como cambio. |
| `capturar_pantalla` | Guardar una captura del estado solicitado en una ruta temporal/aprobada sin exponer secretos. | El archivo existe, abre correctamente y muestra el estado solicitado sin datos sensibles. |
| `aplicar_look_guardado` | Aplicar un look/preset ya guardado y aprobado sobre un clip/copia identificada; no crear uno nuevo. | El clip objetivo muestra el look acordado y la captura permite comparar antes/después. |
| `copiar_atributos` | Copiar solo atributos listados entre clips origen/destino expresamente identificados. | Los atributos autorizados coinciden en el destino y no se alteraron otros clips. |
| `guardar_proyecto` | `modo=auditoria_solo_lectura` no guarda; `modo=edicion` solo guarda en copia con respaldo tras aprobación expresa y ruta autorizada. | Auditoría no crea/reescribe archivos; edición confirma ruta/versión y conserva el original y respaldo. |
| `exportar_con_preset` | Exportar un archivo de revisión con preset exacto aprobado; no subir ni publicar. | El archivo aparece en la ruta autorizada; ffprobe puede leer duración, resolución, fps y streams esperados. |
| `buscar_stock` | Buscar candidatos en dominios autorizados y preparar evidencia; no descargar ni seleccionar por cuenta propia. | Candidatos y URL/titular/licencia visibles o marcados desconocidos, sin afirmar licencia no leída. |
| `abrir_candidato` | Abrir un candidato concreto desde una URL registrada y revisar el dominio/página fuente. | La página pertenece al dominio esperado y corresponde al recurso mostrado; no se descarga. |
| `capturar_licencia` | Capturar y registrar la página exacta de licencia/atribución para el archivo exacto. | Se guarda evidencia que muestra URL, autor/creador, licencia, atribución exigida y fecha o los datos que falten. |
| `descargar_candidato` | Descargar solo el candidato con fuente/licencia/atribución registradas y permiso para descargar. | El archivo descargado coincide con el recurso aprobado, la URL/fuente y su carpeta de episodio están registradas. |
| `tarjeta_de_seccion` | Editar la tarjeta usando la plantilla Canva suministrada, texto/fondo aprobados y exportación a ruta de episodio. | MP4 exportado y legible con texto aprobado; duración revisada; la plantilla fuente queda intacta. |
| `mapa_de_pais` | Crear/actualizar el mapa del país solo con límites, nombre y datos contrastados según 2.6. | El mapa se reproduce con contorno/ubicación/nombre solicitados; no hay fronteras/rutas inventadas. |
| `mapa_de_ruta` | Crear/actualizar una ruta solo con origen, destino y trayecto comprobados. | La ruta coincide con datos y destinos aprobados; la animación no altera el recorrido. |
| `verificar_ventana_activa` | Confirmar qué aplicación/proyecto está al frente antes de una acción; no modificar nada. | La ventana activa corresponde exactamente a la aplicación/proyecto autorizado y queda evidencia segura. |
| `abrir_aplicacion` | Abrir una app del catálogo o la app Operador registrada/autorizada; ruta/versión deben coincidir con el registro o confirmación de la autora. | La ventana correcta se ve activa; no se ejecutaron instaladores ni actualizaciones. |
| `colocar_clip_en_timeline` | Colocar solo el clip y rango aprobados en pista/timecode indicados, en copia de edición con respaldo; no sustituir clips existentes sin orden expresa. | Se observa clip, pista, origen, posición y duración solicitados; la fuente y la copia-respaldo quedan intactas. |
| `mover_clip` | Mover un clip identificado a pista/timecode aprobados; no ripplear ni desplazar clips vecinos salvo autorización explícita. | El clip queda en destino; los clips vecinos/otras pistas no cambian fuera del alcance aprobado. |
| `recortar_clip` | Recortar solo el borde y duración identificados, en copia con respaldo; no eliminar contenido ni ripplear salvo indicación aprobada. | Se observan nuevos in/out y duración; clips vecinos y contenido fuera del alcance siguen iguales. |
| `aplicar_transicion_o_fundido` | Aplicar únicamente transición/tipo/duración aprobados entre clips identificados; no afectar audio/video global. | La transición/fundido se ve en el punto exacto, dura lo indicado y el preview no muestra cambios colaterales. |
| `ajustar_volumen` | Ajustar clip/pista, valor/unidad y rango aprobados; no normalizar, automatizar ni cambiar buses por inferencia. | El parámetro visible coincide con lo solicitado y el preview reproduce el rango sin clipping/alteraciones ajenas. |
| `insertar_audio_en_timeline` | Insertar música o SFX aprobado en archivo/rango/pista/timecode identificados y copia con respaldo; respetar licencia registrada. | El audio aparece en la pista/posición/rango solicitados y el preview permite comprobar sincronía; fuente intacta. |
| `insertar_tarjeta_en_timeline` | Insertar el render de tarjeta aprobado con texto/duración/rango indicados; no editar la plantilla fuente. | La tarjeta visible y legible ocupa la posición/duración aprobadas; la fuente del diseño queda intacta. |
| `aplicar_zoom_a_clip` | Aplicar únicamente el zoom/parámetros aprobados al clip identificado en copia con respaldo; no sustituye probar la utilidad CLI. | Preview del clip muestra el movimiento/encuadre aprobado sin cambiar otros clips ni la fuente. |
| `seleccionar_pista` | Seleccionar solo la pista identificada; no activar edición, cambiar mute/solo/lock ni alterar clips. | La pista objetivo queda resaltada y ninguna propiedad/clip cambió. |
| `deshacer_ultimo_cambio` | Deshacer una sola vez solo la última acción confirmada del Operador en la copia autorizada; nunca repetir a ciegas. | La evidencia antes/después confirma que se revirtió únicamente el último cambio previsto. |
| `guardar_version` | Crear una versión nueva en ruta aprobada, preservando copia previa y respaldo; requiere autorización expresa para escribir. | La versión nueva aparece con ruta/nombre confirmados; la previa y el respaldo siguen presentes e intactos. |

## Herramientas CLI del Director

| Acción/herramienta | Script | Alcance permitido |
|---|---|---|
| `analisis_tecnico` | `06_HERRAMIENTAS/analisis_tecnico.py` | ffprobe/FFmpeg sobre una copia o medio de prueba. Solo reporta; una detección automática no decide cortes. |
| `aplicar_zoom` | `06_HERRAMIENTAS/aplicar_zoom.py` | Usa entrada y salida distintas; el filtro scale eval=frame + crop centrado no cambia la fuente. |
| `auditar_proyecto_solo_lectura` | `06_HERRAMIENTAS/auditar_proyecto_solo_lectura.py` | Lee el contenedor ZIP/CRC del .drp; no confirma timeline, media enlazada ni compatibilidad DaVinci. |
| `construir_contexto` | `06_HERRAMIENTAS/construir_contexto.py` | Perfiles minimo|etapa|parte|miniaturas|metadatos|completo; el inicio solo se carga con --inicio-de-proyecto. |
| `dividir_workflow` | `06_HERRAMIENTAS/dividir_workflow.py` | Regenera/checkea fragmentos exactos; no edita el contenido fuera del workflow fuente. |
| `generar_archivo_de_edicion` | `06_HERRAMIENTAS/generar_archivo_de_edicion.py` | Produce un EDL por pista; admite audio; importación en DaVinci permanece PENDIENTE (autora). |
| `generar_resumen_reglas_autorales` | `06_HERRAMIENTAS/generar_resumen_reglas_autorales.py` | Extrae literalmente el bloque autoral, sin paráfrasis; requiere --overwrite para reemplazar. |
| `inventario_audio` | `06_HERRAMIENTAS/inventario_audio.py` | Lee 05_MUSICA/ y 06_SFX/ de un episodio indicado y escribe inventario técnico separado. |
| `leer_documento` | `06_HERRAMIENTAS/leer_documento.py` | Lee un archivo de texto dentro del kit; rechaza rutas fuera del kit. |
| `registrar_recurso` | `06_HERRAMIENTAS/registrar_recurso.py` | Requiere --csv explícito; no infiere fuente, licencia, IA ni realismo. |
| `verificar_kit` | `06_HERRAMIENTAS/verificar_kit.py` | Valida hashes, rutas, scripts, recetas, workflow y CSV; no verifica interfaces externas. |
| `prueba_zoom_subpixel` | `06_HERRAMIENTAS/prueba_zoom_subpixel.py` | Genera medio sintético de líneas a 1920x1080, 150 cuadros y 29.97 fps; falla si la desviación estándar contra la trayectoria ideal supera 0.15 px. |

No se incluyen acciones de borrar, publicar, pagar, instalar, enviar archivos a terceros, sobrescribir originales ni modificar un `.drp` fuera de autorización. Los pasos de interfaz siguen pendientes de capturas locales. Una receta nueva requiere revisión, prueba y aprobación antes de incorporarla al catálogo.
