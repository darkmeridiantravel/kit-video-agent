# Índice y metodología — Biblia de estilo de edición

## Propósito y uso

Ocho archivos de estilo: un índice/metodología y siete guías operativas por bloque. En esta edición se integra Nauru como referencia 12 mediante comparación del crudo y el montaje final. No se editaron videos. Las guías sintetizan los análisis audiovisuales entregados; no son una transcripción, verificación factual ni especificación estética absoluta. En cada guía, los apartados A–N cubren identidad, progresión, montaje, visuales, música, efectos, animación, gráficos, transiciones, audio, reglas condicionales, límites, ejemplos y checklist.

## Inventario de fuentes y duración

Duraciones de contenedor reportadas por `ffprobe` en los análisis fuente. La duración es la única métrica temporal exacta común; marcas de eventos/segmentos son aproximadas. Resolución/fps se indican sólo donde el informe lo reportó. “Cobertura completa” significa cobertura temporal automatizada, no visionado humano continuo.

| Video/archivo fuente | Duración ffprobe | Formato/datos reportados | Cobertura y nota principal |
|---|---:|---|---|
| Cabo Verde (`Cabo Verde.mp4`) | 538.944 s — 08:58.944 | 1920×1080, 30 fps; audio de duración equivalente | Analizador completo + segunda pasada 00:07:00–fin. La salida principal excedía el final; se privilegió ffprobe. |
| Mongolia (`Mongolia.mp4`) | 576.768 s — 09:36.768 | H.264, 1920×1080, 30 fps; AAC | Analizador global + tres segmentos contiguos con pequeños solapamientos; marcas convertidas a tiempo fuente. |
| Nicaragua (`Nicaragua.mp4`) | 643.136 s — 10:43.136 | 1920×1080, 30 fps; video 643.133333 s y audio 643.136 s | Pasada global + cuatro segmentos; nueve fotogramas muestreados en el cierre. No se confirma negro final. |
| Transnistria (`Transnistria.mp4`) | 621.653333 s — 10:21.653 | Duración confirmada; otros datos técnicos no consignados en el resumen fuente | Pasada global + cuatro segmentos consecutivos. «Experiencias» como sección formal no confirmada. |
| Turkmenistan (`Turkmenistan.mp4`) | 721.642667 s — 12:01.643 | 1920×1080, 30 fps promedio/nominal, 21,649 fotogramas | Pasada global + cuatro bloques; estos suman 0.065349 s más por recodificación. |
| Yemen (`Yemen.mp4`) | 586.346667 s — 09:46.347 | H.264, 1920×1080, 30 fps; AAC | Pasada global + dos hojas de contacto, fotograma cada 20 s. No equivale a revisión cuadro a cuadro. |
| Corea del Norte (`corea del norte.mp4`) | 795.776 s — 13:15.776 | H.264, 1920×1080, 30 fps; AAC y stream de datos | Pasada global + cuatro segmentos contiguos. Se descarta final reportado a 13:20, posterior al EOF. |
| Hungría (`hungria.mp4`) | 505.642667 s — 08:25.643 | H.264, 1920×1080, 30 fps; AAC y stream de datos | Global + reanálisis 00:06:25–00:08:25; termina 0.642667 s después del recorte. La salida global excedía EOF. |
| Myanmar (`myanmar.mp4`) | 532.906667 s — 08:52.907 | 1920×1080, 30 fps; existen streams de video, audio y datos | Pasada global + segmentos 00:00–03:00, 03:00–06:00 y 06:00–EOF. Se descartó timestamp excedido. |
| República Centroafricana (`republica centroafricana.mp4`) | 668.202667 s — 11:08.203 | H.264, 1920×1080, 30 fps; AAC | Global + segmentos de 170 s solapados 4 s; último cubre EOF. Sin transcripción literal. |
| Vanuatu (`vanuatu.mp4`) | 719.786667 s — 11:59.787 | Duración confirmada; resolución/fps no consignados en el resumen fuente | Analizador global declara cobertura de inicio a fin; no se hizo segmentación. |
| Nauru (`Nauru.mp4`; crudo `PXL_20261026_155202456.mp4`) | Final 683.712 s — 11:23.712; crudo 1378.0293 s — 22:58.029 | Ambos 1920×1080, H.264, 30 fps; audio AAC, estéreo, 48 kHz | Comparación crudo/final; transcripción ASR como ayuda de alineación y revisiones puntuales de pasajes dudosos; contacto visual del crudo cada 15 s y del final en secciones/escenas; sin visionado humano cuadro a cuadro ni verificación factual externa |

**Cantidad de referencias:** 12. Las 11 referencias originales siguen formando el corpus base de las tablas de publicación; Nauru se añade como referencia 12 comparada en crudo y final. **Cobertura:** los 11 informes originales no declararon fallos. El analizador visual automatizado del crudo Nauru no entregó un análisis utilizable; se mitigó con transcripción por voz y muestreo visual distribuido, pero eso no equivale a revisión humana cuadro a cuadro. No hay fuente ausente; la limitación está declarada para no presentar cobertura parcial como completa.

## Cronología utilizada y lagunas

La captura de YouTube Studio `Screenshot 2026-10-28 142249.png` sí aporta fechas y estados: tres filas aparecen **Público/Publicada** y ocho **Programado** en la fecha de la captura (28-10-2026). Se asociaron los archivos con las filas usando la duración visible de YouTube frente a `ffprobe` y, cuando era legible, el fragmento del título/tema. Las duraciones coinciden o difieren menos de un segundo; como varios títulos están truncados, la asociación se considera probable por combinación de duración y tema, no prueba del título íntegro. La fecha futura es la programación observada en la captura, no evidencia de que la publicación efectivamente ocurriera en esa fecha. `creation_time` de MP4 no se usa como fecha de publicación.

| Orden por fecha mostrada | Video/archivo asociado | Estado en Studio (28-10-2026) | Título visible (truncado en la captura) | Duración visible / `ffprobe` |
|---|---|---|---|---|
| 26-09-2026 | Corea del Norte (`corea del norte.mp4`) | Público/Publicada | «El país donde el Gobierno decide todo lo que ha…» | 13:16 / 13:15.776 |
| 10-10-2026 | Cabo Verde (`Cabo Verde.mp4`) | Público/Publicada | «El País más Tranquilo de toda África (Cabo Ve…)» | 8:59 / 8:58.944 |
| 24-10-2026 | República Centroafricana (`republica centroafricana.mp4`) | Público/Publicada | «El País más Rico en Minerales y más Pobre del…» | 11:09 / 11:08.203 |
| 07-11-2026 | Turkmenistán (`Turkmenistan.mp4`) | Programado | «El País que Construyó una Ciudad de Mármol…» | 12:02 / 12:01.643 |
| 21-11-2026 | Hungría (`hungria.mp4`) | Programado | «El País que Perdió Dos Tercios de su Territorio…» | 8:26 / 8:25.643 |
| 05-12-2026 | Nicaragua (`Nicaragua.mp4`) | Programado | «El País que Casi Cambió la Historia del Mundo…» | 10:44 / 10:43.136 |
| 19-12-2026 | Vanuatu (`vanuatu.mp4`) | Programado | «Uno de los países más PELIGROSOS… y más Fe…» | 12:00 / 11:59.787 |
| 02-01-2027 | Yemen (`Yemen.mp4`) | Programado | «El País donde los Romanos llamaban Feliz (Yeme…)» | 9:47 / 9:46.347 |
| 16-01-2027 | Myanmar (`myanmar.mp4`) | Programado | «El País que Construyó una Capital desde Cero…» | 8:53 / 8:52.907 |
| 30-01-2027 | Transnistria (`Transnistria.mp4`) | Programado | «El país donde todo tiene el mismo nombre (Tra…)» | 10:22 / 10:21.653 |
| 13-02-2027 | Mongolia (`Mongolia.mp4`) | Programado | «El País con una Capital Llena de Carpas - 40…» | 9:37 / 9:36.768 |


**Nauru:** `Nauru.mp4` y `PXL_20261026_155202456.mp4` se incorporan como referencia de estilo crudo/final, pero en los materiales revisados no hay captura de YouTube Studio que confirme su fecha o estado de publicación. No se le asigna lugar en la cronología de las 11 filas ni se infiere su título/fecha de publicación.

El orden se usa como cronología de **publicación observada para las tres ya públicas** y de **programación prevista para las ocho restantes**. A la fecha de la captura, el video más reciente realmente publicado dentro del corpus es República Centroafricana (24-10-2026); los programados no se presentan como ya publicados. En desempates de estilo se da más peso a evidencia clara/recurrente y, entre ejemplos comparables ya publicados, a los más recientes; las filas programadas sólo son evidencia secundaria del estilo previsto. No se afirma evolución temporal uniforme sin una comparación equivalente de recursos.

Las marcas de `event_log` y `section_map` son segundos aproximados, salvo duraciones `ffprobe`; pueden variar por redondeo, offsets de recorte y resumen automático. En archivos segmentados, los offsets se trasladaron al tiempo original. Cuando el informe global excedía duración confirmada, prevalece el EOF medido: Cabo Verde 08:58.944, Corea del Norte 13:15.776, Hungría 08:25.643 y Myanmar 08:52.907. En Nicaragua, fotogramas finales muestreados muestran al presentador; no se afirma fundido a negro. En Mongolia, el tramo final queda descrito globalmente, sin último fotograma fiable.

## Metodología de síntesis y cobertura

1. Se tomaron como fuente primaria los resultados estructurados entregados: `event_log`, `section_map`, `evidence_method`, `exceptions`, `limitations`, `publication_date_evidence` y `quantitative_observations`.
2. Se conservaron distinciones entre observación visual/auditiva reportada, interpretación de función narrativa e inferencia editorial. Por ejemplo, «Hook» puede ser función inferida, mientras que «DATOS BÁSICOS» es rótulo sólo si el informe lo confirmó.
3. Cada guía de sección contiene ejemplos con video, tiempo aproximado, recurso observado, función y regla condicional. Las tablas son una selección verificable, no muestreo estadístico representativo.
4. Se consolidaron reglas sólo cuando el contexto se repite. Las reglas indican condición («Si X, hacer Y») y evidencia citada. La expresión recurrente/frecuente es cualitativa y no significa porcentaje ni cadencia.
5. Se respetaron secciones intercaladas, separadas y no confirmadas. «Presupuesto» en Hungría/Transnistria y en otros videos no se incorpora automáticamente a Precauciones/Recomendaciones; los bloques de destinos en Yemen y Transnistria no se llaman experiencia personal.
6. Para las 11 referencias originales no se editó material audiovisual ni se generaron transcripciones, OCR o comprobaciones externas en esta síntesis. Para Nauru se usó ASR para comparar el contenido hablado y muestras visuales para describir montaje; no se hizo verificación factual externa ni se modificó ningún video o timeline.

### Definiciones métricas y uso de cantidades

- **Medido:** duración de contenedor/streams y especificaciones técnicas expresamente atribuidas a `ffprobe`; para los dos archivos Nauru también se midieron loudness integrado, LRA y pico verdadero con `ffmpeg ebur128=peak=true`. Se conserva precisión suministrada; redondeo a `mm:ss.mmm` es presentación.
- **Aproximado:** timestamps de eventos, inicio/final funcional de secciones y offsets segmentales redondeados.
- **Observación cualitativa:** presencia de talking head, B-roll, mapa, tarjeta, captura, música/efecto o tipo de recurso según el analizador; no equivale a inventario exhaustivo.
- **No calculable en el corpus comparable:** cantidad/frecuencia de cortes, duración mediana/rango de plano, proporción presentador/B-roll, jump cuts, ritmo medido, EQ/compresión, BPM, colorimetría, proporción de música/voz y duración de efectos. Nauru tiene dos mediciones de mezcla global (crudo/final), pero no hay mediciones equivalentes para las 11 referencias originales ni separación voz/música; esos valores no fijan una meta de estilo.
- **Tamaño de evidencia:** hay 12 referencias de estilo si se cuenta Nauru; `n=11` en cronología y en patrones históricos significa el corpus base anterior a esta actualización. Los «2 videos/2 observaciones» siguen contando ejemplos concretos citados para una regla, no toda la ocurrencia del recurso en el corpus. Se añade Nauru solo a los patrones respaldados por observación directa; no se recalculan porcentajes ni se extrapolan frecuencias desde tablas parciales.

## Resumen de patrones generales

- **Recurrente en el corpus base n=11; referencia Nauru añadida:** bloques con voz en español, alternancia descrita de presentador/B-roll/gráficos y progresión hacia contexto, destinos, cultura, riesgos, recomendaciones y conclusión. La evidencia Nauru es compatible con esa progresión, pero no se afirma un recuento recalculado sobre 12 ni que todos los planos sigan una misma plantilla.
- **Recurrente, con variaciones:** tarjetas de sección o destino se reportan en la mayoría de análisis; los siete nombres del encargo no son siempre rótulos literales. «Experiencias» en varios casos es agrupación funcional; véanse 03 y el apartado de contradicciones.
- **Frecuente contextual:** mapas para ubicar rutas/territorio; gráficos, capturas o texto para cifras; B-roll específico para destino, práctica o objeto. Sin frecuencia numérica calculable.
- **Específico:** humor visual en Cabo Verde (refugio por viento, 00:02:04–00:02:11) o gag «Prohibido WiFi» en Mongolia (00:04:42); CTA animados; performance cultural puntual. No convertir en norma transversal.
- **Excepciones:** presupuesto separado en Hungría (00:06:36–00:07:00) y Transnistria (aprox. 00:08:14); capítulos de destinos sin «Experiencias» formal confirmada en Yemen y Transnistria; cierres sin negro confirmado en Nicaragua.
- **Hipótesis editoriales:** cualquier recomendación que exceda lo que el recurso observado soporta (p. ej., ritmo ideal, música dramática, permanencia por plano). Se formula como regla condicional de trabajo, no como patrón probado.

## Evolución observada y por qué no se determina

La captura aporta orden parcial comprobable (tres videos publicados hasta 24-10-2026 y ocho programados hasta 13-02-2027), pero no basta para demostrar evolución de estilo: los ocho últimos estados son futuros/programados en la captura y los informes no ofrecen métricas comparables de montaje. Se puede comparar el corpus en ese orden, con la República Centroafricana como publicación más reciente confirmada a 28-10-2026, y tratar las programaciones posteriores como evidencia secundaria del estilo previsto. No se atribuye maduración, tendencia ni cambio técnico sostenido a partir de la cronología sola; `creation_time` y fechas históricas narradas no sustituyen el orden de publicación.

## Referencias cruzadas por sección

| Tema | Guía | Cruces útiles |
|---|---|---|
| Hook, pregunta y retorno | [01_HOOK.md](../02_PARTES_DEL_VIDEO/PART_01_HOOK.md) | 07 conclusión |
| Contexto, mapas y cifras | [02_DATOS_BASICOS.md](../02_PARTES_DEL_VIDEO/PART_02_DATOS_BASICOS.md) | 01 hook; 06 recomendaciones |
| Destinos, actividades y B-roll | [03_EXPERIENCIAS.md](../02_PARTES_DEL_VIDEO/PART_03_EXPERIENCIAS.md) | 04 cultura; 05 precauciones; 06 recomendaciones |
| Cultura, historia y archivo | [04_CULTURA.md](../02_PARTES_DEL_VIDEO/PART_04_CULTURA.md) | 03 experiencias; 05 precauciones |
| Riesgos y salud | [05_PRECAUCIONES.md](../02_PARTES_DEL_VIDEO/PART_05_PRECAUCIONES.md) | 06 recomendaciones |
| Consejos prácticos | [06_RECOMENDACIONES.md](../02_PARTES_DEL_VIDEO/PART_06_RECOMENDACIONES.md) | 02 datos básicos; 03 experiencias; 05 precauciones |
| Síntesis, CTA y final | [07_CONCLUSION.md](../02_PARTES_DEL_VIDEO/PART_07_CONCLUSION.md) | 01 hook |

## Criterios para contradicciones y atribución

1. **Duración:** `ffprobe` prevalece sobre timestamp de analizador que excede EOF. Se anotan discrepancias, no se promedian.
2. **Corte/último fotograma:** fotograma muestreado aporta sólo evidencia de ese instante; no demuestra continuidad. Un resumen de fundido se deja como reportado, no confirmado, si la comprobación contradice o no alcanza ese instante.
3. **Rótulo frente a taxonomía:** texto visible reportado prevalece como etiqueta; categoría pedida por el encargo puede describir función, pero se señala como inferida. No inventar rótulo ni sección ausente.
4. **Palabras y cifras:** análisis automatizado no es transcripción ni OCR de validación; citar contenido como resumen/elemento reportado, no como cita exacta o hecho externo.
5. **Audio y estética:** sin niveles, waveform, conteo o colorimetría, la descripción subjetiva no se transforma en parámetro medido.
6. **Fecha/título:** usar la captura de Studio para estados/fechas y fragmentos de título visibles; asociar archivos con duración y tema, reconociendo que los títulos están truncados. No expandir títulos ni asumir que una fecha programada se cumplió. No inferir fechas desde `creation_time`.
7. **Cobertura:** `full_video_review: true` significa cobertura declarada por el analizador. No equivale a inspección humana plano a plano.
8. **Nauru crudo/final:** la estructura visual y las decisiones de edición se registran desde los archivos y muestras identificadas; errores de ASR en nombres propios no se tratan como hechos. Los cortes de alojamiento y proveedor/precio de eSIM son decisiones confirmadas por la autora, no errores.
9. **Recursos Nauru:** los clips de autor con nombre `nauru_*.mp4` identificados por la autora se anotan como ilustraciones generadas. La decisión de no poner un rótulo dentro del video es independiente de la evaluación/declaración condicional en YouTube Studio: revisar el realismo de cada recurso y la música generada con IA contra la ayuda vigente antes de publicar. Los recursos externos se registran por origen declarado (YouTube, Pixabay o Wikimedia) y con URL/licencia como desconocidas si no se proporcionaron. Las declaraciones de la autora no equivalen a verificación legal o factual externa.

## Convenciones de lectura

- **Recurrente:** patrón que aparece en varios análisis del corpus, sin tasa estadística.
- **Frecuente contextual:** aparece en diversos contextos narrativos, pero no es exigencia en todos los videos.
- **Específico:** ejemplo localizado que no debe extrapolarse.
- **Excepción:** caso que limita una regla o muestra organización distinta.
- **Hipótesis:** propuesta editorial derivada, explícitamente no presentada como observación medida.
- **No determinado con estos materiales:** no completar con una regla genérica cuando falta evidencia.

## Reglas autorales confirmadas para nuevos montajes

Estas instrucciones vienen de las respuestas directas de la autora y describen el estilo que un editor debe aplicar de ahora en adelante. No son prueba de que cada recurso aparezca con igual frecuencia en los videos analizados. Deben leerse junto a la evidencia cualitativa y las excepciones de cada guía.

**B-roll, cámara y encuadre.** El B-roll acompaña la frase y aporta información, énfasis o atención; preferir al presentador en ideas personales, preguntas y matices que se entienden mejor a cámara. Buscar un plano compatible primero. Si el encuadre está mal, recortar y reposicionar sin deformar, conservar el elemento importante y usar paneo/zoom digital suave para seguirlo o alternar encuadres solo cuando aporte. Si el recorte vertical/horizontal sacrifica contexto, probar otro plano; si no existe, usar la misma imagen como fondo muy desenfocado y mantener delante el encuadre que conserva contexto. Se permite estabilización/color moderados siempre que no degraden ni inventen detalle. Si un rostro u otro elemento importante queda parcialmente cortado, reencuadrar para mostrarlo completo o, si corresponde, ocultarlo entero; no dejar información esencial tapada.

**Recursos y mapas.** Si falta imagen literal, buscar recurso visual que ayude —p. ej., stock gratuito, Pixabay, Wikimedia, archivo, YouTube o blogs— y, si no aparece una opción adecuada, consultar con la frase del guion y qué imagen se buscó. Preferir fuentes con licencia clara; guardar URL, licencia y atribuciones. Recortar un watermark periférico solo si las condiciones de uso permiten recorte/edición y se conserva cualquier crédito requerido; evitar recursos con watermark sobre toda la imagen. Las imágenes históricas deben ser comprobables cuando sea posible; si solo se encuentra una opción plausible pero no autenticada, usarla únicamente como ilustración, nunca como prueba. Reutilizar un recurso con moderación, solo si el contexto lo justifica o para un flashback/callback breve. El mapa de presentación del país sigue la referencia del canal: acercamiento satelital, contorno blanco, relleno con bandera y nombre; después, mapa/región/ruta según lo que se nombre. No inventar fronteras, nombres ni recorridos; verificar fuentes antes de generarlos.

**Tarjetas, sonido y ritmo.** Insertar la misma familia de tarjeta antes de cada una de las siete secciones; solo cambia el texto y el fondo representativo. La plantilla compartida es [la plantilla de Canva de la autora](https://www.canva.com/design/DAHCpQraG20/vIWR3jWXEgH8258HeFLEBg/edit); editar y exportar a MP4, con duración aproximada de 1,6 s. Para Experiencias, añadir una tarjeta por cada subdestino/actividad definido por el guion (normalmente tres o cuatro). Si el type-in no se lee a tiempo, acelerar el clip —se reportó hasta 2,5× en un nombre compuesto— sin volver ilegible el título. Si la plantilla no está disponible, detener el montaje y solicitar acceso; no continuar ni sustituirla por una imitación. Usar música por bloques, dinámica y siempre debajo de la voz; mezclar suavemente el último y primer segundo entre camas cuando corresponda. Mantener los tipos de efecto observados o ambiente discreto; typing/riser para título cuando corresponda y whoosh en el mapa inicial. Ritmo alternado, pero sostener tomas que aportan. Cortar pausas/repeticiones que no sirven y conservar la mejor toma.

**Tono, estructura y control.** Humor leve solo cuando fluye; evitarlo en riesgos, tragedias y prácticas/comunidades culturales, donde el tono debe ser neutral o serio. La música puede cambiar al entrar un tema grave. Ocho líneas y unos 35 segundos son indicadores flexibles —no umbrales obligatorios— para separar un bloque con tarjeta. Un montaje suele terminar alrededor de 10 minutos, pero no apurar ni alargar para alcanzar esa duración. Mostrar un preview tras recorte/reposición; hacer estabilización leve, corrección de color y limpieza de voz, y luego mostrar un preview conjunto; mostrar un preview al finalizar cada una de estas categorías: animación de mapas, edición/mezcla de audio y selección/licencia de stock. Hacer también revisión final global. Si un conflicto importante contradice esta biblia, proponer alternativa y consultar a la autora.

## Registro transversal del caso Nauru (referencia 12)

**Material y cobertura.** `PXL_20261026_155202456.mp4` es el crudo (1378.0293 s / 22:58.029); `Nauru.mp4` es el montaje final (683.712 s / 11:23.712). Ambos son 1920×1080 a 30 fps, con AAC estéreo a 48 kHz. El final organiza Hook (~00:00–00:44), Datos básicos (~00:44–01:52), Experiencias (~01:52–04:39), Cultura/Historia (~04:39–07:22), Seguridad (~07:23–08:17), Salud y cuestiones prácticas (~08:18–09:23), Recomendaciones (~09:24–09:52) y Conclusión (~09:53–fin). Los límites entre secciones son aproximados; la duración final se mide con ffprobe.

**Observación de estilo.** El montaje alterna presentador con B-roll, mapas, gráficos, tarjetas y objetos prácticos. Se observan cuatro subdestinos/actividades dentro de Experiencias, tarjetas separadas para Seguridad y Salud, y retorno al presentador/CTA en el cierre. La tarjeta «DATOS BÁSICOS» es visible aproximadamente entre 00:44 y 00:46, próxima a la orientación autoral (~1,6 s). La estimación automática de «~80 % de B-roll» no se incorpora como porcentaje porque no hubo clasificación plano a plano.

**Comparación editorial crudo/final.** Se recortaron opciones y tomas de alojamiento porque a la autora no le convencía cómo quedó esa parte; se omitieron proveedor y precio de eSIM para no publicitar un servicio gratuitamente. Se registran como decisiones deliberadas de este episodio. El nombre propio de alojamiento no se transcribe debido a que el reconocimiento automático no fue fiable; no reconstruirlo ni citar sus variantes. Se confirmó por escucha puntual que la referencia temporal es 1990 en ambos audios y que ambos conservan la negación «no admiten ojotas»; no hay discrepancia en esos dos puntos.

**Ilustraciones y tono.** La autora identifica como generados por ella mediante código e IA los clips con nombres del tipo `nauru_*.mp4`; el inventario los clasifica como ilustraciones y no como archivo probatorio, sin exigir un rótulo de IA dentro del video por decisión de la autora; esa preferencia es independiente de la declaración condicional en YouTube Studio, que debe revisarse contra la ayuda vigente para contenido realista generado/alterado y música generada con IA. La imagen de gripe alrededor de 05:54 ya tiene la etiqueta «Ilustrativa». Otros medios se atribuyen por declaración de la autora a YouTube (un clip descargado con 4K Video Downloader), Pixabay o Wikimedia; no se investigaron URLs ni licencias. El meme «not stonks» alrededor de 05:19 queda documentado como humor leve aceptado por la autora para este pasaje económico concreto; no extiende el humor a tragedias ni a prácticas/comunidades culturales.

**Audio (medición de los archivos completos).** Con `ffmpeg`/filtro `ebur128=peak=true`: crudo, loudness integrado −13,5 LUFS, LRA 8,5 LU y pico verdadero +1,3 dBFS; final, −24,1 LUFS, LRA 3,3 LU y pico verdadero +0,7 dBFS. Son mediciones globales de los archivos; no separan voz, música y efectos, no se comparan con las 11 fuentes previas y no se convierten en objetivos normativos.

**Límite factual.** No se investigaron datos de país, fechas, cifras, licencias ni afirmaciones del video. Los datos/nombres de pantalla se describen como elementos mostrados o narrados.


## Alcance de esta actualización

La síntesis anterior se basó en 11 MP4 del corpus de referencia, pero el ZIP recibido no contiene esos videos como medios y esta copia tampoco los duplica; conserva los documentos originales del kit en `99_ORIGINALES_INTACTOS/`. La referencia 12, Nauru, se revisó a partir de los dos archivos disponibles en el proyecto (crudo y montaje final), que tampoco se incluyen como medios en el ZIP. No se volvieron a analizar los 11 videos base. Esta actualización integra las decisiones autorales confirmadas; no presenta resúmenes automatizados como visionado humano continuo ni medición cuadro a cuadro. Las frecuencias, tiempos y patrones conservan las limitaciones declaradas arriba.
