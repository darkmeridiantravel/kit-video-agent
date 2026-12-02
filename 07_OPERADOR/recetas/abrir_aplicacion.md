# RECETA: abrir_aplicacion

## PRECONDICIONES
La app debe figurar en el catálogo o ser la app Operador registrada en `config/operador_autorizado.json`; para esta última, `estado=autorizado` y nombre, versión, equipo y capacidades deben coincidir. Si no está registrada, el estado es `no_registrado` o hay discrepancia, no la abras. La interacción queda **PENDIENTE (capturas de la autora)** hasta disponer de capturas recientes y versión local; no instales ni actualices.

## ENTRADAS
Nombre, versión, ruta confirmada y autorización; para la app Operador, coincide con su registro JSON.

## PASOS
1. Confirmá la app/ruta exactas, equipo, versión, capacidades registradas y autorización para abrir.
2. **PENDIENTE (capturas de la autora):** faltan capturas/versión y controles locales para esta interfaz; no ejecutes la parte visual hasta completar el requisito.
3. Abrí solo la aplicación confirmada por el registro o catálogo; no uses instalador, actualización ni otra app.
4. Comprobá la ventana activa y guardá evidencia únicamente en la ruta aprobada.

## ÉXITO SE VE ASÍ
La aplicación correcta se ve activa y coincide con el nombre/versión autorizados; no se ejecutaron instaladores ni actualizaciones.

## SI FALLA
Si la app no está instalada, registrada/autorizada o no coincide la versión/equipo, detenete y pedí decisión; no descargues, instales ni actualices. Tras dos intentos fallidos, registrá el mensaje y devolvé `necesita_ayuda`; no improvises.

## ESTADO
PENDIENTE (capturas de la autora) para los pasos de interfaz; los límites del registro y la autorización sí son aplicables.
