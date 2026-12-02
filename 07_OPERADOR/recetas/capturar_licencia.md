# RECETA: capturar_licencia

## PRECONDICIONES
La app debe estar registrada en `config/operador_autorizado.json`, con `estado=autorizado`, campos completos y capacidades compatibles con esta acción; si falta el registro, está `no_registrado` o no coincide equipo/versión/capacidad, no actúes. La receta visual queda **PENDIENTE (capturas de la autora)** hasta disponer de capturas recientes y versión local. Confirmá aplicación/ventana, alcance y autorización específica; no inventes controles, coordenadas ni atajos.

## ENTRADAS
Página fuente exacta, nombre de recurso y ruta aprobada para evidencia.

## PASOS
1. Confirmá que el pedido está autorizado, que la ventana/proyecto/destino coinciden y que no hay datos sensibles expuestos.
2. **PENDIENTE (capturas de la autora):** faltan capturas propias, versión local y atajos/controles comprobados para esta interfaz. No inventes menús, coordenadas, atajos ni clicks. No ejecutes la parte visual hasta completar este requisito.
3. PENDIENTE (capturas de la autora): captura local; completar campos comprobables y marcar el resto PENDIENTE.
4. Comprobá el resultado y guardá la evidencia únicamente en la ruta aprobada. No amplíes la acción a otros clips, archivos o proyectos.

## ÉXITO SE VE ASÍ
Se guarda evidencia que muestra URL, autor/creador, licencia, atribución exigida y fecha o los datos que falten.

## SI FALLA
No conviertas un resultado de búsqueda o nombre de archivo en prueba; si no hay licencia clara, no descargues/incorpores. Después de dos intentos fallidos, detenete, registrá el mensaje exacto y devolvé `necesita_ayuda`; no improvises otra interfaz.

## ESTADO
PENDIENTE (capturas de la autora) para los pasos de interfaz; las reglas de alcance, seguridad y verificación de esta receta sí son aplicables.
