# RECETA: importar_timeline_desde_archivo

## PRECONDICIONES
La app Operador debe estar registrada en `config/operador_autorizado.json` con `estado=autorizado`, identidad/equipo y capacidad de importación coincidentes; `no_registrado` bloquea la acción. La receta queda **PENDIENTE (capturas de la autora)** hasta recibir capturas/versiones locales. El parámetro obligatorio es `modo=auditoria_solo_lectura` o `modo=edicion`; falta de modo o de autorización específica también bloquea la acción.

## ENTRADAS
EDL(s) revisado(s), FPS/timecode, `modo`, copia independiente con respaldo y autorización de edición.

## PASOS
1. Verificá el registro, modo, proyecto destino, FPS/timecode y respaldo. 2. **PENDIENTE (capturas de la autora):** no ejecutes importación hasta documentar interfaz local. 3. `auditoria_solo_lectura`: inspeccioná el/los EDL sin importarlos. `edicion`: importá cada EDL aprobado solo en la copia. El resultado esperado es varias timelines, una por EDL. **Unión conceptual pendiente:** crear una timeline maestra vacía y pasar los eventos de cada timeline importada a las pistas destino acordadas, alineando el timecode inicial y verificando sincronía, in/out y conteo de cuadros. No ejecutes ni describas botones/atajos concretos hasta obtener capturas y versión local de DaVinci. FCPXML u OTIO quedan como alternativas futuras, no implementadas ni probadas. 4. Verificá conteo, nombres y pistas de cada timeline; preservá el proyecto de referencia.

## ÉXITO SE VE ASÍ
En auditoría no se modifica proyecto; en edición, cada EDL queda como timeline independiente en la copia. La unión no se declara hecha hasta documentar y aprobar la receta local.

## SI FALLA
Detenete si se propone reemplazar la timeline de referencia, si FPS/timecode no coinciden o el programa intenta combinar/reasignar sin instrucción. No supongas pasos para unir EDL.

## ESTADO
PENDIENTE (capturas de la autora) para los pasos de interfaz; las reglas de alcance, seguridad y verificación de esta receta sí son aplicables.
