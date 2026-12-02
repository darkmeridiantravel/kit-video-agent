# RECETA: abrir_pagina

## PRECONDICIONES
La app debe estar registrada en `config/operador_autorizado.json`, con `estado=autorizado`, campos completos y capacidades compatibles con esta acción; si falta el registro, está `no_registrado` o no coincide equipo/versión/capacidad, no actúes. La receta visual queda **PENDIENTE (capturas de la autora)** hasta disponer de capturas recientes y versión local. Confirmá aplicación/ventana, alcance y autorización específica; no inventes controles, coordenadas ni atajos.

## ENTRADAS
URL completa, propósito, dominio permitido y permiso si requiere cuenta.

## PASOS
1. Confirmá que el pedido está autorizado, que la ventana/proyecto/destino coinciden y que no hay datos sensibles expuestos.
2. **PENDIENTE (capturas de la autora):** faltan capturas propias, versión local y atajos/controles comprobados para esta interfaz. No inventes menús, coordenadas, atajos ni clicks. No ejecutes la parte visual hasta completar este requisito.
3. Abrir URL confirmada y comprobar el dominio visible; no introducir credenciales.
4. Comprobá el resultado y guardá la evidencia únicamente en la ruta aprobada. No amplíes la acción a otros clips, archivos o proyectos.

## ÉXITO SE VE ASÍ
La página solicitada y su dominio exacto quedan visibles, sin alertas de seguridad ni formularios inesperados.

## SI FALLA
No continúes ante redirección inesperada, aviso de riesgo, login, permiso o pago; informá la URL observada. Después de dos intentos fallidos, detenete, registrá el mensaje exacto y devolvé `necesita_ayuda`; no improvises otra interfaz.

## ESTADO
PENDIENTE (capturas de la autora) para los pasos de interfaz; las reglas de alcance, seguridad y verificación de esta receta sí son aplicables.
