# herramientas/: generadores, revisores y pruebas

Anotar acá toda herramienta nueva y cómo se corre.

## Carpeta

| Carpeta | Qué hay |
|---|---|
| `herramientas/` | Generadores, revisores y sus tablas de datos (ver Herramientas). Las notas (`notas_*.md`) y los informes no se suben a GitHub |
| `docs/` | Imágenes de las listas de leyes del MERCOSUR y de las otras seis organizaciones: el juego las abre desde la rama `main` de GitHub |

## Herramientas

- **Traducción a otros idiomas:** `herramientas/traduccion/` (`respaldo.py`, `tanda.py`, `validar.py`, `grupos.py`). Cómo se usa: "Otros idiomas" en `guia/localisation.md`.
- **Grafo del mod (consultar antes de buscar en los archivos):** `graphify-out/graph.json`, resumen en
  `graphify-out/GRAPH_REPORT.md`. Uso: `graphify explain "mdr_ammo_weekly"`, `graphify query "pregunta"`,
  `graphify path "A" "B"`. No se actualiza solo: después de cambiar archivos, rehacerlo con
  `uv tool run --from graphifyy python herramientas/grafo_mod.py`. No cubre las ventanas `.gui` de MD.
- **Grafo de Millennium Dawn (aparte):** `../Millennium-Dawn-2.0.3/graphify-out/graph.json` (88.000 nodos, 155 MB;
  cada consulta tarda unos 20 s). Consultar desde esa carpeta o con `--graph`. Rehacer después de cada
  actualización de MD con `... grafo_mod.py --md` (unos 5 min). Es lo único que se agrega en la carpeta de MD.
- `herramientas/make_real_buildings.py`: edificios de Realpolitik que existían en 2000 en sus estados reales (alerta temprana, desalinizadoras, reciclaje, universidades, puertos pesqueros y diques fuera de Países Bajos), sin llenar el mapa. Uranio y tierras raras se colocan en `mdr_uranium.txt` y `mdr_rare_earths_start.txt`, con niveles según la producción de 2000 (WNA y USGS).
- `herramientas/hacer_version_nacho.py` (con `nacho_edificios.py` y `nacho_disenio.py`): genera la carpeta hermana `MD_Realismo (solo para nacho)`, una versión chica con solo algunas piezas (ver su `LEEME.md`). Se rehace entera; no editarla a mano. No activarla junto con este mod.
- `herramientas/mdr_gen.py`: ayudantes comunes de `make_mercosur.py`, `make_kremlin.py`, `make_arms_traffic.py` y `make_diag_crisis2.py` (da formato al script, revisa llaves e imágenes, junta eventos, ideas y textos en los dos idiomas).
- `herramientas/arbol_comun.py`: base común de los árboles rehechos (`R` reconecta, `N` crea, `mx` excluye, `drop` saca repetidos; `finish` comprueba que todo sea alcanzable, una raíz por rama, íconos y nombres repetidos, y que no se borre un enfoque citado en otro archivo). Lo que un enfoque pide de otra rama pasa a `available`, así ninguna línea cruza el árbol. `arg_layout.py` guarda cada rama ya acomodada en la carpeta temporal (`mdr_layout_cache`): si nada cambió, tarda menos de un segundo.
- **Documentación de MD (leer antes de escribir script):** `../Millennium-Dawn-2.0.3/.claude/docs/` (errores comunes, IA, eventos, decisiones, tropas, ventanas) y `../Millennium-Dawn-2.0.3/resources/documentation/` (lista oficial del juego: efectos, triggers, modificadores y variables, con el ámbito de cada uno).
- `herramientas/validar_con_md.py`: corre los validadores de MD sobre una copia temporal y muestra solo lo que agrega nuestro mod (`herramientas/informe_validadores.md`). Correrlo después de cambios grandes y de cada actualización de MD. No escribe en la carpeta de MD. La parte de MD queda guardada y solo se rehace si MD cambia. Los avisos ya revisados y descartados están en `QUIET`, con su motivo (por ejemplo, las tecnologías con efecto que en 2020 entrega `mdr_2020_tech.txt` y no la historia).
- `herramientas/imagenes_eventos.py`: tabla única que cambia las imágenes de evento que no entran en su ventana (país 217 × 163, noticia 397 × 153) por otra o por un recorte propio (`--imagenes` los rehace). Lo aplica solo `anotar_eventos.py`; `revisar_mod.pl` avisa de cualquier medida incorrecta.
- `herramientas/puertos_oceano.py`: saca del mapa los estados cuya costa no llega al océano (`mdr_sea_triggers.txt`). Correrlo tras cambiar el mapa o actualizar MD.
- `herramientas/nombres_bonus.py`: pone el id del enfoque como nombre de los bonus de investigación (si no, sale la clave cruda) y el freno de quiebra de MD en los enfoques propios que gastan tesoro (la IA no los elige con la misión `bankruptcy_incoming_collapse`; sin probar en el juego). **Correrlo después de regenerar un árbol propio.**
- `herramientas/pie_espiritus.py`: agrega al final de la descripción de los espíritus malos de los ocho países con árbol propio cómo se quitan, mejoran o cuándo vencen. **Correrlo después de regenerar un árbol o sus eventos** (el generador borra el pie); `--ver` solo muestra la tabla. 214 llevan pie; 391 no tienen salida y no lo llevan.
- `herramientas/caminos_ia_tabla.py`: caminos de la IA. Después de editarla: los `make_<país>.py` que cambien, `caminos_ia.py`, `make_ai_elections.py`, la cadena normal de árboles y `revisar_caminos.py` (medio minuto; con `--base CARPETA` compara además con otra copia de los árboles).
- `herramientas/eventos_seguidos.py [game.log] [--hasta 2000.6.1]`: países a los que les llegan muchos eventos en 30 días y nuestros eventos más repetidos (24 de diciembre: en 2020, 7 como mucho en Estados Unidos y 9 en Kirguistán, casi todos de MD).
- **Medidor de carga de MD** (`tools/analysis/tick_audit.py --tree salida.json`, correrlo dentro de `%TEMP%/mdr_validar/ours`, la copia que arma `validar_con_md.py`): cuenta instrucciones por día, semana y mes, no tiempo real. Lo del diagnóstico y lo que corre una sola vez también suma.
- `make_ship_sale.py --sin-imagenes`: rehace la venta de barcos sin tocar las imágenes (que piden la carpeta del juego).
- **Aliados que entran solos:** la IA del juego se une a las guerras de su facción a las 3:00, aunque la regla sea `call_to_war_rule_never`. Se frena con `ai_join_ally_desire_factor = -10000` (idea oculta `mdr_art5_own_choice`, solo OTAN; se le saca al que elige entrar mientras siga en guerra, marca `mdr_art5_joined`). Esa regla solo dice quién puede llamar, no quién puede sumarse. `add_to_war` falló en el Artículo 5: `mdr_art5.5` declara la guerra dos horas después si hace falta.
- **Decisiones con objetivo:** las condiciones sobre `FROM` van en `target_trigger` (una vez por día) y no en `visible` (todo el tiempo con la pestaña abierta); si los objetivos se conocen, `targets = { ... }`.
- `herramientas/make_orgs.py` (organizaciones regionales; con nombres rehace solo esas, con `--sin-arte` tarda segundos). Después, `anotar_eventos.py` y `make_diag_opciones.py`, en ese orden: el segundo busca la línea de registro que pone el primero.
- `herramientas/make_aid.py` (ayuda, préstamos y Estados dependientes) y `herramientas/make_posture.py` (terceros ante un ultimátum rechazado). Después, `anotar_eventos.py` y `make_diag_opciones.py`. `herramientas/make_mapmode_icons.py [--vista ARCHIVO.png]` dibuja los íconos de esos ocho modos de mapa.
- `herramientas/make_gas.py` (tabla de gas) y `herramientas/make_sports.py` (sedes; vuelve a correrlo al agregar fotos).
- **Árbol genérico:** después de `make_generico.py`, el mismo orden de abajo con `revisar_generico.py` en lugar de `revisar_caminos.py`, y al final `make_diag_opciones.py`. Si cambian los enfoques hechos en 2020, también `make_diag_128.py`. `actualizar_arboles.ps1` vuelve a poner solo las líneas de `00_generic.txt` (`make_generico.py --gancho`) y corre `bajar_conjuntas.py` (ramas conjuntas de MD, ver `guia/arboles.md`). `pie_espiritus.py` va siempre: el generador borra el pie. `vista_arbol.py` también dibuja estas ramas (última opción: la letra).
- **Orden después de cambiar un árbol propio:** su `make_<país>.py`, `nombres_bonus.py`, `demografia_offsets.py`, `panel_continuo.py`, `make_scenario_2020.py` (vuelve a poner los enfoques pasados), `make_diag_countries.py`, `make_diag_guerras.py`, `anotar_eventos.py`, `pie_espiritus.py` y `revisar_caminos.py`.
- **Orden para regenerar 2020:** `make_2020_tech.py`, `make_scenario_2020.py`, `ejercito_2020.py` y `mar_aire_2020.py`, otra vez `make_scenario_2020.py`, y después `make_2020_economy.py`, `make_2020_past.py`, `make_2020_after.py`, `revisar_fechas_2020.py` (tiene que decir `PENDIENTES: 0`), `make_hdi.py`, `make_diag_guerras.py` y `anotar_eventos.py`. Los generadores de tropas leen los dueños de los estados: por eso el escenario va dos veces.
- `herramientas/make_un_votes.py` (votaciones de la ONU; después, `anotar_eventos.py`). Si MD suma tipos de voto hasta 31 en el Consejo o 41 en la Asamblea, cambiar los nuestros ahí.
- `herramientas/make_debt.py` (deuda pública; después, `anotar_eventos.py`) y `herramientas/simular_deuda.py GUARDADO ...` (nivel de cada país y casos de prueba, sin abrir el juego: correrlo si cambian los números).
- `herramientas/fuera_2020.py`: tecnologías y proyectos que la historia de 2000 de MD da y que en 2020 no corresponden (tabla `REMOVE`, 26 países: ICBM iraníes, submarinos lanzamisiles, motores nucleares navales, industria aérea del Vaticano o Al-Shabaab…). `make_scenario_2020.py` los deja dentro de un `if` que solo corre en el inicio de 2000; los demás generadores leen las historias con `alive()`. Lo que el país compra y no fabrica se frena en `BLOCK` de `make_2020_tech.py`. Ojo: en MD los drones usan el casco del caza ligero (`gen_4_light`) y una flota comprada necesita que el dueño tenga el casco. Motivos y fuentes: `herramientas/revision_2020_tech.md`. **Si cambia, correr `make_scenario_2020.py` antes de `make_2020_tech.py`.**
- `herramientas/proyectos_2020.py`: proyectos especiales completados entre 2000 y 2020 (tabla que leen `make_scenario_2020.py` y `make_2020_tech.py`).
- Ayudantes chicos, cada uno con su uso en la primera línea: `quitar_damero.py` (fondo de una imagen), `vnm_fixicons.py` y `vnm_fixpics.py` (íconos de Vietnam), `alertas_desde_png.py`, `tratados_desde_png.py`, `proyectos_desde_png.py`, `mnc_hojas_logos.py`, `revisar_espacio.py`. `make_nuclear.py` es del panel nuclear quitado: no correrlo.
- `herramientas/retratos_2020.py`: convierte una foto a retrato. Las fotos de 2020 son de licencia libre; `gfx/leaders/MDR_CREDITOS_2020.txt` hay que distribuirlo con el mod. Excepción: `ARG/carlos_menem_2003.dds` (30 de diciembre de 2026, el de "El regreso de Menem" y su reelección, fila `arg_menem` de `gobiernos.py`) sale de una foto que aportó el usuario; `carlos_menem.dds` quedó sin uso.
- Retratos de Xi Jinping y Kim Jong-un (1.2.9.1): pisan los de MD con la misma ruta (`CHI/Xi_Jinping.dds`, `NKO/Kim_Jong-un.dds` y el de Xi del Comité Nacional); fotos de 2025 CC BY 4.0, con créditos en `gfx/leaders/MDR_CREDITOS_2020.txt`. No salen de `retratos_2020.py` solo: llevan además una corrección suave de color.
- `herramientas/politica_2020.py`: tabla de gobernantes, partidos, elecciones y enfoques de 2020 (no corre sola: después de editarla, correr `make_scenario_2020.py`; si cambia quién vota, también `make_ai_elections.py`).
- `herramientas/make_scenario_2020.py`: tablas del inicio de 2020 (quién se queda con cada estado). Comprueba números, dueños iniciales y etiquetas contra MD, vuelve a copiar las historias con su bloque de 2020 y se detiene si algo cambió. Va después de `actualizar_historias.py` y `construir_mapa.py`. **Correrlo después de cada actualización de MD.**
- `herramientas/auditar_saves.py <carpeta> [--out <carpeta>]`: lee una carpeta de saves anuales de texto (solo lectura) y escribe informes Markdown: cambios de dueño de estados por año, facciones (quién entra y sale), UE/OTAN/euro contra la realidad, líderes por país, metas de guerra y banderas con fecha, más un `paises/<TAG>.md` con los enfoques de cada país y el año en que aparecen. Deja un caché JSON por save, así que repetirlo es rápido. Los saves no guardan la fecha de cada decisión: el año sale de comparar un save con el anterior. Las listas reales de OTAN y UE están dentro del script (`NATO_JOINS`, `EU_JOINS`).
- `herramientas/espacio_fondo_desde_png.py` (fondo del menú espacial, página Resumen) y `herramientas/espacio_paginas_desde_png.py` (fondos de Objetivos, Agencia, Finanzas, Sistema solar, Colonias, Proyectos, Decisiones y Guía, de `herramientas/space_png/paginas/*.png`): ajustan cada arte de ChatGPT al marco del Resumen y escriben `gfx/interface/mdr/space/icons/page_*.dds` (sprites `GFX_mdr_space_page_*` en `interface/mdr_space_skin.gfx`). Proyectos y Decisiones se recomponen por categoría abierta y cantidad de filas; Colonias mueve el panel grande bajo las dos pestañas. Los botones y textos se colocan en `space_program.pages()` y en el bloque de Finanzas de `make_space_gui.py`, en coordenadas de la página; las cajas dibujadas llevan botones transparentes (`tbutton`). Sin probar en el juego. Los arte de ventanas sueltas (`none.png`, `none8.png`) quedan sin usar.
- `herramientas/enfoques_desde_png.py [--vista CARPETA] [--hojas CARPETA]`: corta las 32 hojas de íconos de enfoques propios y las 6 del árbol genérico (`--vista` los muestra a tamaño real; `--hojas` numera cada hoja para compararla con la lista).
- `herramientas/actualizar_decisiones.py`: vuelve a copiar `formable_nation_decisions.txt`, `EU_voting_decisions.txt`, `NATO.txt`, `SubjectsOfRussia.txt`, `Bosnia.txt` y `Yugoslavia.txt` de MD con los límites de la IA, y con cambios de texto (`TEXT`) `Iraq.txt`, `99_eu_scripted_effects.txt`, `99_weapon_dump_effects.txt` y `01_international_systems_effects.txt` (fila de votos de la ONU). **Correr después de cada actualización de MD.**
- **Correcciones de la primera partida larga de 2020 (24 de diciembre de 2026, 144 días; sin volver a probar):** granos y uranio (ver "Consumo registrado como costo") y venta de excedentes de granos desde el 47% del depósito (`global.mdr_food_sell_ratio`); venta de armas viejas de la IA a 0,43% del PIB por lote (MD pagaba 30 mil millones fijos: Corea del Norte juntó 580); crisis de 2008, constitución de Irak y protestas de Argelia cerradas; 3193 enfoques de otra época cuentan como pasados en 2020 (ver "Enfoques pasados de 2020"); Karabaj con defensas y alto el fuego aunque Artsaj caiga antes; un país nacionalista ya no vuelve cada semana a la OTSC; los refugiados sirios no vuelven mientras gobierne Assad; tensión renovada cada mes.
- `herramientas/actualizar_arboles.ps1`: vuelve a copiar los árboles de enfoque de MD y agrega la rama de demografía y al final corre `demografia_offsets.py`.
- `herramientas/demografia_offsets.py`: mide cada uno de los árboles de `common/national_focus/` (resuelve las cadenas de `relative_position_id`, ignora comentarios) y reescribe los offsets de `mdr_demo_root` (derecha si el árbol mide hasta 66 columnas, debajo si es más ancho; tope 70). Correrlo después de regenerar cualquier árbol propio o de actualizar MD.
- `herramientas/panel_continuo.py`: el panel de enfoques continuos (770 × 380) va en una posición fija y tapaba enfoques en 26 árboles (los propios crecieron debajo; reportado en Taiwán y Filipinas). Mide los 103 árboles con su rama de demografía y lo lleva al lugar libre más cercano a donde abre el árbol. **Correrlo después de regenerar un árbol propio**; `--ver` solo lista. Escala medida con una captura; posiciones nuevas sin probar en el juego (24 de diciembre de 2026).
- `herramientas/focus_layout.py`: `repack(texto, id_árbol, ancho)` reordena las ramas de un árbol generado en estantes de un ancho dado (sin tocar ids ni lógica, solo x/y de los enfoques de primer nivel) y actualiza su offset de demografía. Los árboles rehechos ya no usan `repack` (los acomoda `arg_layout.py`), solo `_set_offset`.
- `herramientas/construir_mapa.py instalar`: regenera el mapa del Ártico sobre el mapa nuevo de MD. Datos y notas en
  `herramientas/artico/`. **Correr después de cada actualización de MD.**
- `herramientas/revisar_shaders.py`: compila los shaders del mapa en los tres renderizadores del juego: OpenGL (GLSL 1.20, también como lo arma en placas Intel), DirectX 11 y DirectX 9, con el globo encendido y apagado, sin abrir el juego (un minuto largo; con nombres, por ejemplo `pdxmap sky`, unos segundos). **Correrlo después de tocar `gfx/FX/` y siempre antes de `preparar_workshop.py`**: tiene que decir `Shaders sin errores`. Con `--base COMMIT` avisa qué shaders cambiaron su resultado en DirectX 11. Solo Windows; compila con el driver de la PC, así que no reemplaza una prueba en el juego.
- `herramientas/preparar_workshop.py`: arma `mod/Realpolitik_Workshop` y, al lado, el submod `mod/Realpolitik_No_Globe` (`--no-globe` arma solo el submod). El submod toma `constants.fxh` del repositorio y la versión de `descriptor.mod`; su README, descriptor, `.lua` y miniatura están en `herramientas/no_globe/`. Después de su primera subida, copiar el `remote_file_id` de `Realpolitik_No_Globe/descriptor.mod` a `herramientas/no_globe/descriptor.mod`. `make_thumbnail.py` rehace las dos miniaturas.
- `herramientas/globo_estrellas.py`: escribe las 100 estrellas reales en `gfx/FX/sky.shader` (tabla en el propio archivo).
- `herramientas/simular_globo.py`: dibuja el globo sin abrir el juego, para buscar errores visuales (altura, columna y fila de la cámara por vista).
- `herramientas/globo_latitudes.py` y después `herramientas/globo_groenlandia.py`: imprimen las funciones del globo que dicen dónde está cada punto del mapa en la Tierra. Hay que pegarlas en `standardfuncsgfx.fxh` si el mapa cambia.
- Generadores usados en las sesiones de Claude (tiras de íconos, etiquetas de construcción, pantalla de comercio, logo,
  listas de cultivos y yacimientos): `make_building_icons.ps1`, `make_speeds.pl`, `make_tradeview.pl`, `make_logo.ps1`,
  `make_rare_earths.ps1` y otros. Estaban en la carpeta temporal de la sesión, que el sistema puede borrar; si se
  necesitan otra vez, rehacerlos con la información de COMPATIBILIDAD.md o guardarlos en `herramientas/`.

## Radio (`radio.py`)

- Genera `music/mdr_*`, `interface/mdr_radio.gui` y `.gfx`, la tapa, los textos en los diez idiomas y `CREDITOS_MUSICA.txt`. Se edita el script, no esos archivos.
- **Una sola estación, `mdr_radio` ("Realpolitik", 1 de enero de 2027):** las 45 pistas, marchas y rock juntos. Todas pesan 10 y las marchas suman peso según el país (`original_tag`); el rock no tiene peso extra, así que EE. UU. o Francia siguen oyendo más lo suyo, pero ya no se puede elegir solo rock.
- **Letras de los títulos:** la barra de arriba del reproductor usa `hoi_20b`, que solo tiene cirílico en ruso y polaco; el chino solo está en las fuentes chinas (en la captura del 1 de enero salían "??????"). Por eso los títulos van en letras latinas (`radio.py` falla si uno no entra en Latin-1) y el nombre original va solo en `NATIVE` (ruso y chino). Comprobado contra los `.fnt` del juego, sin probar en el juego.
- **Tapa:** 304 x 120 (dos cuadros de 152 x 120: sin elegir y elegida, con la tilde), como las de MD. Usa el degradado de `thumbnail.png` y sus colores.
- `python herramientas/radio.py --descargar` baja los 45 audios a `mod/Realpolitik_Radio_fuentes` (fuera del repositorio) y los convierte con `ffmpeg`. `music/*.ogg` no está en git: sin ese paso, `preparar_workshop.py` sube la radio sin sonido.
- Licencias: `herramientas/notas_musica.md`. Cada pista nueva necesita composición y grabación libres, y su crédito.
- El reproductor es una copia de las ventanas de `music_station_md_soundtrack.gui` de MD (MD5 `013688b22c7b14d346661ce3b9645eae`): si cambia, volver a correr el script.

## Opciones de usuario (`SETTINGS.txt`)

- **Desde el 21 de diciembre de 2026:** opción `performance` (`off` por defecto; `common/defines/zz_mdr_performance.lua`, valores de los mods Better Zoom Performance y MD Optimization: oculta antes árboles, edificios, sombras, clima e íconos, sin resplandor ni animaciones de aviones; no toca IA, velocidades ni reglas).
- Desde el 22 de diciembre de 2026 los valores por defecto son `performance=off`, `globe=on` y `lakes=on` (se probó al revés y se volvió atrás).
- Para más FPS: `performance=on`, `globe=off`, `lakes=off`.
- El color plano y opaco de Epic Graphics se probó y el usuario lo descartó (22 de diciembre de 2026: se veía macizo): `country_colors` y `borders` tienen otra vez los valores de Realpolitik, con el relieve a la vista;
- queda la textura de línea `map/terrain/border_country_0.dds` de Epic;
- las luces nocturnas (`map/terrain/citylights_rgb_snowmask_a_*.dds`) también son de Epic y no las cambia ninguna opción.
- El arte de Epic es de su autor: esas 4 texturas están en `.gitignore` y no se suben sin su permiso (quien descarga el mod ve las de MD).
- Sin probar en el juego.
- Lo que vive en shaders, parámetros y archivos de mapa no se puede cambiar con reglas de partida (el juego lo carga una sola vez al abrirse).
- Se elige en `SETTINGS.txt` (`nombre=on` o `nombre=off`, una por línea, sin comentarios, como el settings.txt de Paradox) y se aplica con doble clic en `SETTINGS_APPLY.bat` (`herramientas/settings_apply.ps1`), con el juego cerrado.
- El script revisa todo antes de escribir y dice qué línea está mal.
- Opciones hoy: `globe`, `map` y el estilo de mapa (`country_colors`, `borders`, `rivers`, `lakes`, `atmosphere`).
- `on` es el valor de Realpolitik y `off` el original de Millennium Dawn: las constantes de `gfx/FX/constants.fxh` y las líneas de `zz_mdr_defines.lua` que cambia cada opción están en la tabla `$styles` del script, y con todo en `off` el archivo tiene los mismos valores que el de MD (comprobado).
- Para agregar una opción: su nombre en `$options` y una entrada en `$styles` o `$handlers`.
- **Calendarios:** 11 sistemas que solo revisan o refrescan algo se eligen `daily`, `weekly` o `monthly` (`alerts=daily`, `military=weekly`…): `gui_refresh`, `gdp_repair`, `food_display`, `desalination`, `buildings`, `treaties_tab`, `alerts`, `military`, `media_law`, `radiation`, `pandemic_relief`.
- El script escribe `common/scripted_triggers/mdr_settings_gen.txt` (`mdr_run_<nombre>_daily/weekly/monthly`, solo uno verdadero) y `common/scripted_effects/mdr_cadence.txt` los usa desde `on_actions` (`mdr_cad_daily`, `mdr_cad_weekly`, `mdr_cad_monthly`).
- Diario es solo para jugadores; un sistema de todos los países puesto en diario le da a la IA una pasada semanal.
- Los valores por defecto dejan todo como estaba.
- **No se agregan los que acumulan un flujo por llamada** (menú de generales capturados `mdr_pow_slots_update`, que resta días de operación en cada llamada; comida, munición, economía, cansancio de guerra, uranio, tierras raras, clima, deserción, espacio, civiles): espaciarlos cambia los números salvo que se reescale cada fórmula, sistema por sistema.
- **Mapa:** `map=on` es el mapa de Realpolitik (Ártico y Antártida) y `map=off` el de Millennium Dawn.
- Apagado, el script busca MD (los `.mod` junto a este mod, o una carpeta hermana), mueve todo archivo de `map/` y `history/states/` que difiera del de MD a `herramientas/map_stash/` (fuera de git) y copia el de MD en su lugar; encendido, lo devuelve.
- `map/adjacency_rules.txt` (estrechos) no se toca.
- Se puede interrumpir y volver a correr (retoma).
- El estado 1251 (Svalbard) de `mdr_space.txt` va dentro de `if = { limit = { mdr_map_full = yes } ... }`: cualquier script nuevo que nombre un estado 1251 a 1280 tiene que hacer lo mismo.
- `globe=on` exige `map=on` (las funciones del globo salen de nuestro mapa).
- Comprobado: con `off` el mapa mide 5632 × 2048 y es idéntico al de MD, y de vuelta en `on` los 82 archivos son idénticos bit a bit.
- Si se regenera el mapa con `construir_mapa.py instalar`, hacerlo con `map=on`.

## Cómo buscar errores

1. **Sin abrir el juego:** `perl herramientas/revisar_mod.pl` (el 29 de diciembre de 2026 da 5 errores y 211 avisos conocidos: lo que importa es que no suban) y `python herramientas/validar_con_md.py`. El primero escribe `herramientas/informe_revision.txt`: llaves, codificación, textos e imágenes que faltan, efectos, eventos, modificadores y menús sin definir, variables y marcas sin usar, y copias de MD que cambiaron.
2. **Dentro del juego (automático):** con la regla de diagnóstico el juego se prueba solo, sin tocar nada (`mdr_diag_auto_daily`, llamado cada día desde `on_daily`).
   - Durante 160 días fuerza situaciones y revisa el resultado días después: reiniciar el país, vaciar munición y comida, cerrar y reabrir Suez, cuatro shocks de mercado, un desastre, capturar un general, una oferta de barco, COVID y vacunas.
   - Desde el día 8, cada semana corre en silencio el control completo (`mdr_diag_run`): los sistemas del jugador, todos los países y estados, y datos de MD (PBI, partidos que suman 100%).
   - Escribe en `game.log` líneas `MDR DIAG OK`, `FALLA`, `AVISO` (puede ser casualidad) y `PRUEBA`; al día 160 abre la ventana de resumen.
   - Un script no puede escribir en `error.log`: ahí solo escribe el motor, y `revisar_logs.pl` junta los dos.
   - Las pruebas y los controles se agregan en `herramientas/make_diagnostico.pl` (lista `@plan` para pruebas, `@always` y `@world` para controles).
   - La categoría de decisiones está oculta: nada se fuerza a mano.
   - **Pruebas de los niveles 1 a 4:** `herramientas/make_diag_auto.py` lee las decisiones "Probar:" y genera `mdr_diag_auto_extra.txt` y `events/mdr_diag_auto_events.txt`, que las corren solas, cada una en su país, en los primeros 146 días (correrlo tras cambiar una decisión de prueba).
   - No mira ventanas.
   - **Países con árbol propio (22 de diciembre de 2026; probado ese día: corrieron los 3.660 enfoques sin errores):** del día 163 al 235 `mdr_diag_countries_daily` completa a la fuerza todos los enfoques (deshace antes el excluyente, así corren los dos caminos) y todas las opciones de los eventos de Argentina, Mongolia, Pakistán, México, Taiwán, Sudáfrica, Vietnam y Filipinas, cada una en el país que la recibe;
   - entre lotes repone tesoro, estabilidad y poder político.
   - Lo genera `herramientas/make_diag_countries.py` (**correrlo después de regenerar un árbol o sus eventos**; escribe `mdr_diag_countries.txt` y `events/mdr_diag_countries_events.txt`).
   - Solo queda afuera `mdr_mon.3.a` (anexa un país de verdad).
   - Jugar con un país que no sea uno de esos ocho.
   - `revisar_logs.pl` dice qué enfoques y opciones no corrieron y qué error tiene cada uno, y en una partida sin forzar avisa si se tomó un camino alternativo.
3. **Después de jugar en 2020:** `python herramientas/revisar_2020.py` escribe `herramientas/informe_2020.md` (todo junto, por país). También con el juego cerrado y antes de volver a abrirlo.
4. **Después de jugar:** `perl herramientas/revisar_logs.pl` escribe `herramientas/informe_logs.txt`: errores nuestros de `error.log` por sistema, resultado del diagnóstico, lo que es de MD y la velocidad (días de juego por minuto real, mes por mes, sacada de las horas de `game.log`; sirve para comparar antes y después de un cambio de rendimiento). Correrlo antes de volver a abrir el juego, porque al abrirlo se borran los registros.

## Después de cada actualización de MD

1. Comparar las huellas MD5 de la tabla "Archivos de MD reemplazados" de COMPATIBILIDAD.md. Por cada una que cambió,
   copiar el archivo nuevo de MD y repetir el cambio descrito.
2. Correr `herramientas/actualizar_arboles.ps1`, `python herramientas/actualizar_decisiones.py`, `python herramientas/construir_mapa.py instalar` y `python herramientas/make_scenario_2020.py` (siempre después de `actualizar_arboles.ps1`: vuelve a parchar los árboles de China e India). Para el inicio de 2020, seguir "Orden para regenerar 2020" en Herramientas.
3. Volver a copiar los archivos de traducción al español y traducir las claves nuevas.
4. Correr `make_tacticas.py` y los generadores de cascos en este orden: `make_rare_earth_costs.py`, `make_tank_role_chassis.py`, `make_heli_role_chassis.py`, `make_plane_role_chassis.py`, `make_drone_supply.py`, y al final `validar_con_md.py`.
5. Seguir "Cómo probar".
6. Si algo falta o sale mal solo con el mod activo (ramas de investigación que desaparecen, pantallas corridas, textos crudos), es una copia vieja: seguir "Qué hacer cuando una actualización de MD rompe algo" en COMPATIBILIDAD.md. La herramienta `herramientas/fusionar_copia.py` ayuda a fusionar una copia con el archivo nuevo de MD.

## Lo que aprendimos del motor (no repetir errores)

- **Ranuras de diseño vacías:** una expresión regular con `.*?` sobre una lista vacía se come la ranura siguiente. Así los helicópteros 4 a 7 perdieron la del chasis. Usar `[^{}]*`.
- **Cierre sin pistas en los registros:** el `minidump.dmp` de `crashes/` dice en qué país y fecha estaba el juego (textos en la pila).
- **Para ubicar un crash al cargar:** mirar la última línea de `game.log`.
- **`perl -i` con `or die`:** si muere en la primera línea no cambia nada, pero no avisa qué se aplicó; verificar
  siempre el resultado.
