# RECETA: mover_clip

## PRECONDICIONES
La app debe figurar en `config/operador_autorizado.json` con `estado=autorizado`, identidad completa y capacidad compatible. Si el estado es `no_registrado` o la app/capacidad no coincide, no actúes. Esta acción de UI queda **PENDIENTE (capturas de la autora)** hasta disponer de capturas recientes y versión local. Requiere orden única, alcance exacto, copia de edición con respaldo y autorización específica para todo cambio/escritura.

## ENTRADAS
Identidad inequívoca del clip; origen/destino (pista y timecode); alcance de ripple; copia y respaldo.

## PASOS
1. Comprobá la app/equipo/capacidad registrados, la ventana activa, la receta y la aprobación específica; en caso de duda, no edites.
2. **PENDIENTE (capturas de la autora):** no ejecutes pasos de interfaz hasta documentar controles/atajos locales. No inventes clicks, menús, coordenadas ni versiones.
3. Mové únicamente el clip identificado al destino indicado. No ripplees ni desplaces clips vecinos salvo aprobación expresa.
4. Compará antes/después y registrá evidencia solo en la ruta autorizada. Si el resultado no coincide exactamente, detenete y no guardes.

## ÉXITO SE VE ASÍ
El clip queda en destino y el resto de la timeline coincide con el estado previo fuera del cambio autorizado.

## SI FALLA
Ante recurso, pista, destino, diálogo o alcance ambiguo, detenete sin ampliar la acción. No sobrescribas, publiques ni exportes. Conservá el mensaje/captura y pedí decisión de la autora; no repitas una operación a ciegas.

## ESTADO
PENDIENTE (capturas de la autora) para cualquier interacción visual. Las condiciones de seguridad, alcance y verificación son aplicables; esta receta no afirma haber sido probada en DaVinci.
