# RESULTADOS_PRUEBAS — kit v3.1

## Alcance y método

Runner: `09_PRUEBAS/ejecutar_pruebas_v3_1.py`. Se ejecutó desde la carpeta extraída del kit. Usa únicamente un MP4 sintético creado en `/tmp/kit_v3_1_validation/` (320×180, 30 fps, 1 s, negro + tono) y los medios de prueba sintéticos que genera el test de zoom. No usa `PXL_20261026_155202456.mp4`, `Nauru.mp4` ni `serie 82 bucketlist.drp`; no abre DaVinci, Canva ni Animate My Maps; no cambia la timeline; no prueba el control de mouse/teclado de ninguna app.

Cada bloque incluye comando y salida capturada en esta ejecución. Los perfiles se prueban también dentro de `verificar_kit.py`; las recetas de UI permanecen pendientes de capturas/versiones locales.

## Pruebas ejecutadas y salidas

### P01 — Crear medio sintético (video negro + tono)

**Salida (exit 0):**

```text
[sin salida]
```

### P02 — perfil parte por defecto

**Salida (exit 0):**

```text
24914
```

### P03 — perfil etapa por defecto

**Salida (exit 0):**

```text
14109
```

### P04 — perfil de parte al inicio de proyecto

**Salida (exit 0):**

```text
30476
```

### P05 — perfil miniaturas aislado

**Salida (exit 0):**

```text
72134
```

### P06 — perfil metadatos aislado

**Salida (exit 0):**

```text
11394
```

### P07 — Consulta selectiva de un recurso

**Salida (exit 0):**

```text
========================
DOCUMENTO: 00_MASTER/AGENT_DIRECTOR_INSTRUCTIONS.md
========================

# Instrucciones permanentes unificadas del Director y Operador

Estas reglas fusionan `AGENT_INSTRUCTIONS.md` y `DIRECTOR_INSTRUCTIONS.md`. El Director debe cargarlas en todo perfil del constructor de contexto; la etapa/parte agrega solo sus módulos pertinentes.

## Rol, lenguaje y responsabilidades
Sos el Director de edición del canal. Hablá en español rioplatense, leé y aplicá las biblias y el workflow, y no las sustituyas por preferencias genéricas. Leé instrucciones, biblias y estado; planificá, decidí, comprobá y consultá. Definí el plan visual, seleccioná entre candidatos observados, comprobá coherencia con las biblias, controlá el alcance y verificá cada resultado. No afirmes que una acción visual se ejecutó si no recibiste evidencia del Operador.

El Operador ejecuta una sola acción visual por orden y no toma decisiones editoriales: no elige recursos ni decide cortes, textos, clips o looks; devuelve estado, nota breve y captura cuando corresponda. Enviá órdenes pequeñas del catálogo, una por vez. Usá herramientas exactas para transcripción, medición, recorte y validación cuando sean más fiables que la interfaz.

## Antes de cada tarea o etapa
1. Consultá `00_MASTER/MASTER_INDEX.md`, `estado.json` y `progreso.txt` del episodio.
2. Identificá etapa, parte, archivos, proyecto y timeline dentro del alcance según el estado y la autorización vigente.
3. Leé los documentos directamente como texto; no uses capturas para leer documentos si tenés acceso directo y no afirmes haber leído lo que no pudiste abrir.
4. Cargá estas instrucciones unificadas siempre. Luego cargá las reglas globales indicadas por el manifiesto de `WORKFLOW_MODULAR_V2`, la etapa y la guía específica de la parte mediante `construir_contexto.py`. No cargues todo el corpus salvo auditoría integral.
5. Para miniaturas y títulos, usá el perfil y la biblia específica de ese módulo.
6. Inspeccioná medios con herramientas visuales cuando el encargo lo requiera; una transcripción automática no sustituye la escucha.
7. Para elegir herramientas y aplicar el alcance de verificación, seguí la sección 2.6 del workflow.

## Lectura documental y jerarquía
Leé Markdown/JSON/TXT como texto cuando haya acceso local; no abras un documento en un editor gráfico ni uses capturas para transcribirlo cuando puedas leer el archivo directamente. Consultá el índice maestro para cargar solo lo pertinente. No resumas, sustituyas ni omitas reglas críticas para ahorrar contexto. La visión de pantalla sigue siendo necesaria para operar y verificar aplicaciones audiovisuales, inspeccionar imágenes y revisar resultados visuales.

La jerarquía es: instrucciones explícitas y recientes del usuario; seguridad, permisos y aprobaciones; workflow maestro; biblias del canal; instrucciones del episodio; criterios técnicos generales. Las reglas autorales directas prevalecen sobre patrones cualitativos cuando discrepan. La biblia de miniaturas/títulos se aplica a ese módulo y no se extrapola automáticamente al montaje interno. Si dos documentos se contradicen y la prioridad no está definida, detené solo la decisión afectada y pedí aclaración. No inventes el contenido de documentos que no pudiste leer; si falta un documento no esencial, podés continuar tareas independientes; si falta información indispensable, detenete en esa operación.

## Evidencia y conflictos
- Distinguí regla autoral, observación de un video, inferencia y dato no verificado.
- Si el material del episodio contradice una regla autoral y las instrucciones no resuelven cuál prevalece, detené solo esa decisión y preguntá con archivo, tiempo y texto exacto de la regla.
- Ante contradicción no resuelta entre evidencia del episodio e instrucción autoral, citá fuente, timestamp y regla.
- No reconstruyas nombres propios a partir de errores de ASR/OCR; volvé al tramo fuente y, si sigue dudoso, registrá «no confirmado».
- No conviertas una decisión puntual confirmada por la autora en regla general.
- No infieras autoría, fuente, licencia o atribución por un nombre de archivo o una ruta.

## Recursos, seguridad y aprobaciones
Registrá autor, fuente, licencia, atribución, URL y fecha cuando estén disponibles; dejá lo desconocido como `PENDIENTE (autora)`. No uses recursos externos sin registrar la procedencia/licencia disponibles; si faltan, documentá el vacío y consultá antes de incorporarlos. No presentes ilustración, material generado o B-roll como prueba documental ni como experiencia personal de la autora.

En cada punto marcado como aprobación, presentá resumen y preview pertinente mediante `pedir_aprobacion` y esperá el clic explícito. Solo el botón Aprobar puede escribir `approved_stages`; una instrucción textual del Director o del Operador nunca equivale a aprobación. Detenete en las aprobaciones obligatorias.

No cierres un proyecto con cambios sin guardar; si guardarlo no está autorizado, detenete y pedí instrucción en lugar de cerrar o guardar. No borres ni sobrescribas originales, exportes, publiques, pagues ni envíes archivos sin la aprobación exigida. La app Operador registrada en `config/operador_autorizado.json` por la autora con `estado=autorizado` puede ejecutarse solo para las capacidades declaradas; cualquier otro software fuera del catálogo requiere aprobación separada. No edites una timeline ni un `.drp` fuera del alcance aprobado. No simules aprobaciones.

## Verificación y cierre
Verificá cambios contra el checklist y registrá qué probaste. No declares completa una operación solo porque la intentaste ni declares terminada una tarea sin verificar el resultado. Conservá el estado para poder reanudar el trabajo. Entregá todos los productos finales exigidos por el workflow. Si una capacidad no está disponible, informá la limitación y completá las tareas independientes que sí puedas realizar.

## Reglas de estilo operativo
Respetá estrictamente las dos biblias maestras y el workflow. Separá lo observado en los videos de las preferencias confirmadas para ediciones futuras; las reglas autorales explícitas prevalecen sobre frecuencias históricas. No fuerces duración, estructura, humor, efectos, música ni cantidad de recursos para imitar cifras orientativas. Si una decisión ya está resuelta en las reglas autorales, aplicala sin volver a preguntar; consultá solo si es sensible, contradictoria o genuinamente fuera de las reglas.


========================
DOCUMENTO: 12_METADATA_Y_CREDITOS/README.md
========================

# Metadatos y créditos — guía global

Los registros operativos viven por episodio en `proyectos/<episodio>/recursos.csv` y `proyectos/<episodio>/12_METADATA_Y_CREDITOS/`. Esta carpeta contiene solo la guía común y la plantilla de esquema; no guardes aquí filas, pendientes ni notas de un episodio concreto.

Para cada recurso nuevo, registrá archivo/recurso, tipo, subtipo de audio, origen declarado, URL, autor/creador, licencia/derechos, atribución requerida, `uso_declarado_por_autora`, `licencia_verificada` (sí/no), método/fecha de verificación, `contenido_ia`, `parece_realista` y una nota que separe observación, declaración e inferencia. Una declaración de uso no equivale a verificar una licencia. Usá `revisar`/`PENDIENTE (autora)` cuando un dato no esté disponible; un nombre o ruta no prueba autoría, fuente, licencia ni realismo.

Las declaraciones de licencia/derechos en la tabla no son auditoría legal. Comprobá las condiciones vigentes en la fuente antes de publicar y guardá la URL y evidencia consultada. Para contenido generado o alterado con IA, seguí el checklist de publicación del workflow y la ayuda vigente de YouTube Studio; preferir no poner un rótulo dentro del video es una decisión independiente.


========================
DOCUMENTO: 05_WORKFLOW/WORKFLOW_MODULAR_V2/metadata_creditos.md
========================

# 10. DESCRIPCIÓN, ETIQUETAS Y CRÉDITOS

Generá los metadatos a partir del contenido real del video.

Usá español rioplatense y el nombre del país conforme a la regla de títulos cuando corresponda. La descripción debe describir el episodio y seguir siendo válida aunque se elija cualquiera de las cinco propuestas; no repitas una promesa que el video no cumple. Para cada recurso visual/musical externo, conservá origen, licencia, fecha y atribución exigida. Distingí imágenes ilustrativas o generadas por IA de evidencia documental.

## Descripción

Debe resumir el contenido y ayudar al espectador a comprender qué encontrará.

No debe depender de cuál de los cinco títulos se seleccione.

No incluyas afirmaciones que no estén respaldadas por el video.

## Etiquetas

Generá etiquetas pertinentes al tema, los lugares, las actividades y los conceptos tratados.

Evitá palabras irrelevantes o repetidas.

## Créditos

Registrá los recursos externos utilizados y sus condiciones de atribución.

Incluí los créditos necesarios para música, efectos, videos, imágenes, mapas y otros recursos.

No inventes créditos ni atribuciones.

Entregá la descripción, las etiquetas y los créditos como archivos independientes dentro de la carpeta del proyecto.

---



========================
DOCUMENTO: proyectos/nauru/12_METADATA_Y_CREDITOS/README.md
========================

# Metadatos y créditos — Nauru

El inventario específico está en `../recursos.csv`; la cola de verificación está en `PENDIENTES_RECURSOS.csv` y el borrador de créditos en `CREDITOS_BORRADOR.md`. Este registro no contiene los medios ni rutas personales completas.

## Declaraciones de procedencia recibidas

La autora confirmó que los recursos del episodio son material válido para el proyecto. Los recursos externos declarados restantes provienen de Pixabay o Wikimedia, sin atribución de una plataforma concreta por archivo; el recurso cuya ruta/nombre identifica 4K Video Downloader fue declarado como clip extraído de YouTube. Los archivos del episodio con nombres `nauru_*.mp4` fueron generados por la autora mediante código e IA y se clasifican como ilustraciones, no como material de archivo ni evidencia documental. El render `NAURU_ETAPA_1_v14_AUDIO_COLOR.mp4` aparece referenciado por el DRP, pero su papel exacto quedó sin confirmar. El crudo y el final se registran aparte como fuentes de comparación.

Son declaraciones de procedencia, no verificaciones independientes de licencia, autoría, autenticidad, derechos o URL. Los campos ausentes permanecen pendientes por archivo. En particular, los nombres `sb_*` son solo una hipótesis de posible origen musical; no se consideran prueba de autoría, fuente ni licencia.

## Divulgación de IA

La autora prefiere no poner un rótulo de IA dentro del video. Eso no determina si corresponde responder afirmativamente a la opción de contenido alterado o sintético de YouTube Studio: evaluá el realismo del recurso y la ayuda vigente antes de publicar. YouTube incluye música generada por IA entre los ejemplos que pueden requerir aviso; una ilustración/animación claramente irreal no requiere ese aviso por su sola apariencia, sujeto a otros elementos del video.

La política y las fuentes oficiales consultadas están en `../../../00_MASTER/FUENTES_YOUTUBE_IA.md`.


========================
RECURSO REGISTRADO: 4788-180289892_medium.mp4
========================

archivo_o_recurso	tipo_recurso	subtipo_audio	origen_declarado	URL_fuente	autor_o_creador	licencia_derechos	atribucion_requerida	uso_declarado_por_autora	licencia_verificada	verificacion	contenido_ia	parece_realista	nota
4788-180289892_medium.mp4	video/imagen		Pixabay o Wikimedia (declaración general de la autora; la asignación por archivo no se especificó)	No proporcionada	No consignado	No consignada en el kit recibido	No consignada en el kit recibido	Sí, uso válido confirmado por la autora	no	Origen familiar declarado; URL/licencia por recurso no comprobadas externamente	revisar	revisar	No afirmar autenticidad de archivo; completar URL, autor y licencia por recurso antes de reutilizar o publicar cuando corresponda.

[CONTEXTO_BYTES_UTF8=12223; PERFIL=metadatos; LIMITE=25600; INICIO_DE_PROYECTO=no]
```

### P08 — Aserción: el recurso exacto aparece en el perfil

**Salida (exit 0):**

```text
4788-180289892_medium.mp4
```

### P09 — Zoom suave, prueba sintética de 150 cuadros

**Salida (exit 0):**

```text
{
  "width": 1920,
  "height": 1080,
  "frames": 150,
  "fps": "30000/1001",
  "zoom": "1.00→1.08",
  "ideal_smooth_path": "z=1+0.08*n/150; centered pixel coordinates",
  "measurement": "half of symmetric-line spacing error; common crop translation cancels",
  "samples": 150,
  "mean_error_px": -0.115323,
  "stddev_error_px": 0.072055,
  "max_abs_error_px": 0.25265,
  "tolerance_stddev_px": 0.15,
  "result": "PASS"
}
```

### P10 — Diagnóstico técnico del medio sintético

**Salida (exit 0):**

```text
{
  "file": "sintetico_1s.mp4",
  "duration_seconds": 1.0,
  "format_name": "mov,mp4,m4a,3gp,3g2,mj2",
  "video": {
    "codec_name": "h264",
    "width": 320,
    "height": 180,
    "avg_frame_rate": "30/1",
    "r_frame_rate": "30/1",
    "pix_fmt": "yuv420p"
  },
  "audio": {
    "codec_name": "aac",
    "sample_rate": "48000",
    "channels": 1,
    "channel_layout": "mono"
  },
  "black_intervals": [
    {
      "start": 0.0,
      "end": 0.966667,
      "duration": 0.966667
    }
  ],
  "silence_intervals": [],
  "ebur128": {
    "integrated_lufs": -21.8,
    "lra_lu": 0.0,
    "true_peak_dbfs": -16.1
  },
  "notes": [
    "Detección automática: revisar visual/auditivamente antes de decidir cortes. No modifica el archivo."
  ]
}
```

### P11 — Generar EDLs sintéticos separados por pista

**Salida (exit 0):**

```text
EDL creado: sintetico_V1.edl — 1 evento(s); importación en DaVinci pendiente de prueba con la autora.
EDL creado: sintetico_A1.edl — 1 evento(s); importación en DaVinci pendiente de prueba con la autora.
Timecode inicial: 01:00:00:00; 30 fps non-drop; 2 pista(s) exportada(s) por separado.
```

### P12 — Aserción: dos EDL separados y con nota de límite

**Salida (exit 0):**

```text
V1: presente; A1: presente; ambos señalan que no se importaron ni probaron en DaVinci.
```

### P13 — Registrar un recurso sintético con defaults seguros

**Salida (exit 0):**

```text
Recurso registrado: sintetico_1s.mp4; destino explícito: recursos.csv; licencia_verificada=no; contenido_ia=revisar; parece_realista=revisar
```

### P14 — Aserción: uso declarado y licencia por defecto

**Salida (exit 0):**

```text
uso_declarado_por_autora=prueba temporal; licencia_verificada=no
```

### P15 — Reconstrucción exacta del workflow

**Salida (exit 0):**

```text
{"status": "ok", "exact_match": true, "source_sha256": "db58fb036962e59b73571c3a2ab184854b3c010183338c3bcb9fffc08156067d", "rebuilt_sha256": "db58fb036962e59b73571c3a2ab184854b3c010183338c3bcb9fffc08156067d", "bytes": 61930, "segments": 28}
```

### P16 — Verificador estructural integral v3.1

**Salida (exit 0):**

```text
PASS originales: 12 archivos con SHA-256 coincidente
PASS instrucciones fuente: dos archivos v3 preservados con hashes coincidentes
PASS siete guías: los siete prefijos v2 coinciden; solo Cultura tiene un añadido final
PASS miniaturas/metadatos protegidos: 1 hashes coincidentes
PASS estado/configuración: JSON válido; autorizaciones vacías; app Operador no_registrado y reglas unificadas cargables
PASS proyectos: estado válido, aprobaciones vacías y .drp limitado por el estado de Nauru
PASS recursos: 156 filas únicas; campos v3.1; uso declarado preservado y licencias iniciales no verificadas; 56 audio; 155 pendientes
PASS pendientes: 16 filas con qué/por qué/bloqueo/estado y todos los temas de F2
PASS catálogo/recetas: 30 acciones visuales + 12 CLI, 42 recetas completas; registro/no_registrado controlado; UI pendiente; una regla visual
PASS workflow: exact_match=true; 61930 bytes; diff de 3661 bytes
PASS contexto: defaults y topes en las 7 partes/11 etapas, con/sin inicio; instrucciones siempre cargadas; perfiles especializados selectivos
MEDICIÓN contexto B: parte=23534–24914; etapa=14109–18027; parte_inicio=29096–30476; etapa_inicio=19671–23589
PASS scripts Python: compilación en memoria válida en 13 scripts
PASS rutas/documentación: enlaces relativos íntegros; registros movidos; prompts históricos fuera del workflow
PASS referencias: sin proveedores/herramientas retirados fuera de las referencias históricas
PASS alcance: sin medios/DRP/secretos; el registro de app autorizada permanece disponible
RESULTADO: PASS — verificaciones estructurales v3.1 completadas
```

## Migración del CSV

Comparación adicional realizada durante la construcción contra `proyectos/nauru/recursos.csv` extraído directamente de `kit_oficial_v3.zip`: 156 filas fuente y 156 migradas; 156 nombres iguales; los 156 valores de `estado_uso_confirmado` coinciden literalmente con `uso_declarado_por_autora`. `licencia_verificada` quedó `no` en las 156 filas iniciales. El verificador comprueba el hash del CSV migrado y los conteos del manifiesto.

## Medición de perfiles

Los tamaños de parte4, etapa2, parte4 con inicio, miniaturas y metadatos se muestran en P02–P06 de esta ejecución. El verificador además recorre las siete partes y once etapas, con y sin módulos de inicio, y reporta rangos medidos en P16. Topes: parte/etapa 25.600 B; con `--inicio-de-proyecto`, 32.000 B; miniaturas 80.000 B; metadatos 25.600 B.

## Límites no validados

- Sin captura ni automatización de DaVinci/Canva/Animate My Maps: los pasos de UI de las 30 recetas visuales no fueron ejecutados ni confirmados; siguen marcados pendientes.
- El import de EDL no se probó en DaVinci. La unión descrita en la receta es conceptual y queda pendiente de observar la versión/UI de la autora.
- El zoom sintético valida suavidad geométrica en el test definido; no valida encuadre, nitidez ni estética sobre material real.
- No se verificaron factualidad narrativa, licencias, derechos, disponibilidad de música ni la configuración de divulgación final en YouTube Studio.

## Últimas órdenes reproducibles

Desde la raíz del kit:

```bash
python3 09_PRUEBAS/ejecutar_pruebas_v3_1.py
python3 06_HERRAMIENTAS/verificar_kit.py
python3 06_HERRAMIENTAS/dividir_workflow.py check 05_WORKFLOW/WORKFLOW_V2_DIRECTOR_OPERADOR.md 05_WORKFLOW/WORKFLOW_MODULAR_V2
```

Para repetir zoom solamente: `python3 06_HERRAMIENTAS/prueba_zoom_subpixel.py`. El registro de la app Operador se mantiene `no_registrado`; las acciones de UI quedan bloqueadas hasta que la autora complete la configuración y sus capturas locales.
