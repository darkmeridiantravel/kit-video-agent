# RECETA: registrar_recurso

## PRECONDICIONES
Confirmá que el script figure en el catálogo, que `--help` corresponda a la versión local y que los argumentos/entradas estén identificados. Probá primero con un medio o documento sintético; usá rutas de salida explícitas y distintas de la fuente cuando corresponda, sin sobrescrituras implícitas.

## ENTRADAS
Ruta/argumentos que correspondan al script `06_HERRAMIENTAS/registrar_recurso.py`; medio o JSON de prueba sintético para validar; ruta de salida distinta de la entrada cuando el script escribe un archivo.

## PASOS
1. Confirmá el entorno, las rutas y que el medio/registro de entrada sea una copia de prueba autorizada.
2. Verificá las opciones con `--help` si cambió la versión del script; no añadas flags no documentados.
3. Ejecutá: `python3 06_HERRAMIENTAS/registrar_recurso.py --csv proyectos/nauru/recursos.csv --file "recurso.wav" --type audio --audio-subtype música --ai-content revisar --realistic no`
4. Revisá código de salida, mensajes, archivo creado y/o contenido; compará la fuente antes/después si la herramienta escribe una copia.
5. Para un proyecto de autora, usá una ruta de copia explícita y las aprobaciones exigidas. No importes un EDL en DaVinci hasta tener la prueba visual local.

## ÉXITO SE VE ASÍ
Requiere --csv explícito; no infiere fuente, licencia, IA ni realismo. La salida real coincide con el resultado esperado y el archivo fuente queda intacto.

## SI FALLA
Detenete ante error no explicado, ruta existente o formato no soportado. Conservá entrada/salida de prueba y mensaje completo; no fuerces una conversión ni sobrescribas sin autorización. Informá el límite y pedí la decisión de la autora.

## ESTADO
Utilidad de consola documentada; la prueba sintética registrada para esta versión se encuentra en `RESULTADOS_PRUEBAS.md`. No implica prueba de DaVinci, Canva, Animate My Maps ni del escritorio local.
