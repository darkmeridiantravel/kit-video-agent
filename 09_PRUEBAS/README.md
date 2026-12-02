# Pruebas e integridad

## Comprobaciones realizadas en esta copia
- Las 12 rutas originales de `99_ORIGINALES_INTACTOS/` se comparan por SHA-256 con el inventario previo a la edición.
- La reconstrucción del workflow modular v2 debe coincidir byte por byte con `WORKFLOW_V2_DIRECTOR_OPERADOR.md`.
- Se validan JSON, CSV, sintaxis de scripts y enlaces/rutas internas principales.
- No se prueban la app, la UI del Operador, las recetas locales ni la importación de un EDL en DaVinci porque no forman parte del entorno/del alcance.

## Pruebas futuras de aceptación
Seguir la escalera del Markdown del proyecto: hacer cada prueba tres veces consecutivas antes de avanzar; detenerse ante fallo; probar parada de emergencia antes del editor; trabajar solo con una copia. Las pruebas de selección de stock, Canva, mapas, timeline y zoom requieren las aplicaciones/capturas locales y aprobación de la autora.
