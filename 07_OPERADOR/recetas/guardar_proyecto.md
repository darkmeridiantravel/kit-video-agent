# RECETA: guardar_proyecto

## PRECONDICIONES
La app Operador debe estar registrada en `config/operador_autorizado.json` con `estado=autorizado`, identidad/equipo y capacidad de guardado coincidentes; `no_registrado` bloquea la acción. La receta queda **PENDIENTE (capturas de la autora)** hasta recibir capturas/versiones locales. El parámetro obligatorio es `modo=auditoria_solo_lectura` o `modo=edicion`; falta de modo o de autorización específica también bloquea la acción.

## ENTRADAS
Proyecto activo, `modo`, ruta/versión, copia y respaldo; aprobación expresa del guardado y destino.

## PASOS
1. Verificá registro, modo y autorización. 2. **PENDIENTE (capturas de la autora):** no ejecutes UI sin capturas/versiones locales. 3. `auditoria_solo_lectura`: no guardes ni escribas; reportá estado/cambios pendientes. `edicion`: solo guardá en copia/ruta aprobadas tras verificar respaldo. 4. Comprobá que la copia abre y que el original permanece intacto.

## ÉXITO SE VE ASÍ
Auditoría no escribe archivos. Edición guarda únicamente en destino autorizado; ruta/versión y respaldo se verifican.

## SI FALLA
Ante ruta, sobrescritura, versión o diálogo ambiguo, cancelá y preguntá. No guardes la referencia ni asumas que un permiso general autoriza esta escritura.

## ESTADO
PENDIENTE (capturas de la autora) para los pasos de interfaz; las reglas de alcance, seguridad y verificación de esta receta sí son aplicables.
