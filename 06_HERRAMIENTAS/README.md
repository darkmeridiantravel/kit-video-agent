# Herramientas CLI

Estas son utilidades documentales/de consola; el control visual de DaVinci corresponde únicamente a la app Operador registrada y autorizada según `config/operador_autorizado.json`. Usá medios sintéticos para pruebas y rutas distintas para entradas/salidas.

| Script | Uso | Límite principal |
|---|---|---|
| `construir_contexto.py` | Perfiles `minimo`, `etapa`, `parte`, `miniaturas`, `metadatos` y `completo`; `--inicio-de-proyecto` agrega solo entonces los dos módulos iniciales. | Parte/etapa ≤25.600 B; miniaturas ≤80.000 B; metadatos ≤25.600 B. `--project` indica el episodio para `--resource`. |
| `generar_resumen_reglas_autorales.py` | Extrae literalmente el bloque autoral confirmado. | No parafrasea; requiere permiso explícito para sobrescribir. |
| `dividir_workflow.py` | Divide/reconstruye el workflow desde una sola fuente. | `check` debe dar `exact_match: true`; no edites fragmentos a mano. |
| `leer_documento.py` | Lee UTF-8 dentro de la carpeta del kit. | Rechaza rutas externas. |
| `analisis_tecnico.py` | Metadatos, blackdetect, silencio y ebur128 con ffprobe/FFmpeg. | No modifica medios; hallazgos automáticos no deciden cortes. |
| `aplicar_zoom.py` | Renderiza un zoom centrado gradual a una salida separada. | No sobrescribe fuente; probar primero sintéticamente y revisar visualmente el medio real. |
| `prueba_zoom_subpixel.py` | Prueba de aceptación con líneas sintéticas. | 1920×1080, 150 cuadros, 29.97 fps; umbral de 0,15 px. |
| `generar_archivo_de_edicion.py` | EDL CMX 3600 separado por pista de video/audio. | FPS admitidos: 24/25/30 non-drop; 23.976/29.97 se rechazan; importación DaVinci pendiente de prueba. |
| `inventario_audio.py` | Inventario técnico de `05_MUSICA/` y `06_SFX/`. | Requiere `--episode`; escribe en el directorio de ese episodio. |
| `registrar_recurso.py` | Agrega/actualiza una fila de procedencia. | Requiere `--csv` explícito y esquema v3.1; `licencia_verificada` queda `no` salvo verificación declarada. |
| `auditar_proyecto_solo_lectura.py` | Verifica que un `.drp` sea contenedor ZIP y pasa CRC. | No abre DaVinci ni confirma timeline, media enlazada o compatibilidad. |
| `verificar_kit.py` | Verifica integridad del kit, hashes, rutas, scripts, catálogo y CSV. | No prueba interfaces externas ni licencias. |

Para iniciar un episodio, copiá `proyectos/_PLANTILLA_EPISODIO/`; el inventario específico de Nauru está en `proyectos/nauru/recursos.csv`. Resultados reales de pruebas sintéticas: `RESULTADOS_PRUEBAS.md`.

## Contexto v3.1

`construir_contexto.py parteN` selecciona por defecto el perfil `parte`; `etapaN` selecciona `etapa`. `--perfil` permite seleccionar explícitamente `minimo`, `etapa`, `parte`, `miniaturas`, `metadatos` o `completo`. Todos cargan siempre `00_MASTER/AGENT_DIRECTOR_INSTRUCTIONS.md`. Parte/etapa tienen tope de 25.600 bytes (32.000 con `--inicio-de-proyecto`; tamaño máximo medido entre todas las partes/etapas: 30.334 bytes). `miniaturas` tiene tope propio de 80.000 bytes y carga solo las instrucciones unificadas más la Biblia Maestra de Miniaturas/Títulos (medición inicial: 71.852 bytes); `metadatos` tiene 25.600 bytes y carga solo instrucciones y guías de metadatos, con una fila opcional vía `--resource`. `--inicio-de-proyecto` añade solo entonces los dos módulos de arranque.

```bash
python3 06_HERRAMIENTAS/construir_contexto.py parte4 --output-size-only
python3 06_HERRAMIENTAS/construir_contexto.py etapa2 --output-size-only
python3 06_HERRAMIENTAS/construir_contexto.py --perfil miniaturas --output-size-only
python3 06_HERRAMIENTAS/construir_contexto.py --perfil metadatos --resource "archivo.mp4" --output-size-only
```
