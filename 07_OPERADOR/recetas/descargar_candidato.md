# RECETA: descargar_candidato

## PRECONDICIONES
La app debe estar registrada en `config/operador_autorizado.json`, con `estado=autorizado`, campos completos y capacidades compatibles con esta acción; si falta el registro, está `no_registrado` o no coincide equipo/versión/capacidad, no actúes. La receta visual queda **PENDIENTE (capturas de la autora)** hasta disponer de capturas recientes y versión local. Confirmá aplicación/ventana, alcance y autorización específica; no inventes controles, coordenadas ni atajos.

## ENTRADAS
Candidato, licencia verificada, atribución, destino de episodio y autorización explícita.

## PASOS
1. Confirmá que el pedido está autorizado, que la ventana/proyecto/destino coinciden y que no hay datos sensibles expuestos.
2. **PENDIENTE (capturas de la autora):** faltan capturas propias, versión local y atajos/controles comprobados para esta interfaz. No inventes menús, coordenadas, atajos ni clicks. No ejecutes la parte visual hasta completar este requisito.
3. PENDIENTE (capturas de la autora): flujo de descarga; checksum y procedencia al finalizar.
4. Comprobá el resultado y guardá la evidencia únicamente en la ruta aprobada. No amplíes la acción a otros clips, archivos o proyectos.

## ÉXITO SE VE ASÍ
El archivo descargado coincide con el recurso aprobado, la URL/fuente y su carpeta de episodio están registradas.

## SI FALLA
No evadas login, límite, pago o restricción; detenerse si la licencia no permite el uso previsto. Después de dos intentos fallidos, detenete, registrá el mensaje exacto y devolvé `necesita_ayuda`; no improvises otra interfaz.

## ESTADO
PENDIENTE (capturas de la autora) para los pasos de interfaz; las reglas de alcance, seguridad y verificación de esta receta sí son aplicables.
