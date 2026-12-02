# RECETA: aplicar_zoom_a_clip

## PRECONDICIONES
La app debe figurar en `config/operador_autorizado.json` con `estado=autorizado`, identidad completa y capacidad compatible. Si el estado es `no_registrado` o la app/capacidad no coincide, no actúes. Esta acción de UI queda **PENDIENTE (capturas de la autora)** hasta disponer de capturas recientes y versión local. Requiere orden única, alcance exacto, copia de edición con respaldo y autorización específica para todo cambio/escritura.

## ENTRADAS
Clip, encuadre, dirección, duración/valores de zoom aprobados, copia y respaldo; preview requerido.

## PASOS
1. Comprobá la app/equipo/capacidad registrados, la ventana activa, la receta y la aprobación específica; en caso de duda, no edites.
2. **PENDIENTE (capturas de la autora):** no ejecutes pasos de interfaz hasta documentar controles/atajos locales. No inventes clicks, menús, coordenadas ni versiones.
3. Aplicá solo el zoom autorizado al clip identificado. No afectes otros clips, transforms globales ni exportes/sobrescribas la fuente.
4. Compará antes/después y registrá evidencia solo en la ruta autorizada. Si el resultado no coincide exactamente, detenete y no guardes.

## ÉXITO SE VE ASÍ
Preview muestra movimiento/encuadre pedido en el rango correcto y los otros clips siguen iguales.

## SI FALLA
Ante recurso, pista, destino, diálogo o alcance ambiguo, detenete sin ampliar la acción. No sobrescribas, publiques ni exportes. Conservá el mensaje/captura y pedí decisión de la autora; no repitas una operación a ciegas.

## ESTADO
PENDIENTE (capturas de la autora) para cualquier interacción visual. Las condiciones de seguridad, alcance y verificación son aplicables; esta receta no afirma haber sido probada en DaVinci.
