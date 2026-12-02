# RECETA: reproducir_preview

## PRECONDICIONES
La app debe estar registrada en `config/operador_autorizado.json`, con `estado=autorizado`, campos completos y capacidades compatibles con esta acción; si falta el registro, está `no_registrado` o no coincide equipo/versión/capacidad, no actúes. La receta visual queda **PENDIENTE (capturas de la autora)** hasta disponer de capturas recientes y versión local. Confirmá aplicación/ventana, alcance y autorización específica; no inventes controles, coordenadas ni atajos.

## ENTRADAS
Proyecto/archivo, in/out o duración solicitada.

## PASOS
1. Confirmá que el pedido está autorizado, que la ventana/proyecto/destino coinciden y que no hay datos sensibles expuestos.
2. **PENDIENTE (capturas de la autora):** faltan capturas propias, versión local y atajos/controles comprobados para esta interfaz. No inventes menús, coordenadas, atajos ni clicks. No ejecutes la parte visual hasta completar este requisito.
3. Reproducir solo el rango aprobado y devolver observación con timecodes.
4. Comprobá el resultado y guardá la evidencia únicamente en la ruta aprobada. No amplíes la acción a otros clips, archivos o proyectos.

## ÉXITO SE VE ASÍ
Se observa y escucha el inicio y final definidos; se registra cualquier defecto como observación, no como cambio.

## SI FALLA
Si no se puede confirmar el rango o hay un medio ausente, detener la revisión y reportar el límite. Después de dos intentos fallidos, detenete, registrá el mensaje exacto y devolvé `necesita_ayuda`; no improvises otra interfaz.

## ESTADO
PENDIENTE (capturas de la autora) para los pasos de interfaz; las reglas de alcance, seguridad y verificación de esta receta sí son aplicables.
