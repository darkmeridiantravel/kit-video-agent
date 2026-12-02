# RECETA: abrir_proyecto

## PRECONDICIONES
La app Operador debe estar registrada en `config/operador_autorizado.json` con `estado=autorizado`, identidad/equipo/capacidad coincidentes; `no_registrado` bloquea la acción. La receta queda **PENDIENTE (capturas de la autora)** hasta recibir capturas/versiones locales. El parámetro obligatorio es `modo=auditoria_solo_lectura` o `modo=edicion`; falta de modo o de autorización específica también bloquea la acción.

## ENTRADAS
Ruta exacta; `modo`; archivo de estado/autorización; para edición: copia identificada, respaldo y aprobación específica.

## PASOS
1. Comprobá el registro y que `modo` sea explícito. 2. **PENDIENTE (capturas de la autora):** no abras hasta completar capturas/versiones y capacidad de la app. 3. En `auditoria_solo_lectura`, abrí el proyecto sin cambiar parámetros ni guardar. En `edicion`, abrí únicamente la copia tras comprobar su respaldo; cualquier guardado requiere autorización separada. 4. Confirmá nombre/ruta/ventana y anotá el modo.

## ÉXITO SE VE ASÍ
La ruta y el modo coinciden; auditoría no presenta cambios. En edición, se trabaja en la copia con respaldo y no se guarda sin autorización.

## SI FALLA
Si el modo falta/no es válido, aparece migración o escritura en auditoría, cerrá sin confirmar y detenete. No abras un archivo parecido ni toques el original.

## ESTADO
PENDIENTE (capturas de la autora) para los pasos de interfaz; las reglas de alcance, seguridad y verificación de esta receta sí son aplicables.
