# map/: mapa, superficie y globo

El globo se dibuja en `gfx/FX/` (lecciones de shaders en `guia/gfx.md`). Anotar acá los cambios de mapa.

## Carpeta

| Carpeta | Qué hay |
|---|---|
| `map/` | Mapa agrandado (Ártico y Antártida), reglas de estrechos (`adjacency_rules.txt`) y regiones nuevas |

## Mapa del Ártico

- **Mapa de 4864 × 2560** (30 de diciembre de 2026; entra a la partida y corren los días): el de MD angostado de 5632 a 4864 columnas (`herramientas/angostar_md.py`, que `construir_mapa.py` corre solo) más 256 filas arriba (hasta 84° N) y 256 abajo (Antártida cortada cerca de 76° S). Antes era 5632 × 2304 y los polos salían achatados. Terreno ártico.
- **Los dos lados tienen que ser múltiplos de 256.** El juego guarda las líneas de borde en cuadrados de 256 píxeles y, si el último queda por la mitad, se cierra al cargar el menú sin nada en `error.log` (visto con 5120 × 2496 en el volcado). Y ancho × alto × 4 tiene que ser menor a 50 MB: 5120 × 2560 no entra. El generador comprueba las dos cosas.
- **Ríos:** un píxel de ancho y sin vueltas (`clean_rivers`). Si `graphics.log` se llena de "Circular river", se rompió eso; MD trae unas 13 vueltas.
- **Proporciones del mundo** (`herramientas/bajar_america.py`, 29 de diciembre de 2026, sin probar): MD dibuja Norteamérica mucho más al norte que Europa y estira África. El mapa se arma en un lienzo con `DROP` = 168 filas de más arriba y después cada columna pierde 168, repartidas según una grilla: América baja (160 filas en Alaska, unas 80 en Patagonia), el sur de África sube unas 120, Europa y Asia casi no se mueven.
- **Ancho devuelto** (`WIDE` en `bajar_america.py`): angostar el mapa dejó a todos los países 14% más finos y el juego escribía vertical nombres como Francia o Alemania. Sudamérica, Europa y el oeste de África recuperan el ancho del Atlántico y el Pacífico. También Irán, India, Japón y Australia (`EAST`). Norteamérica queda 14% más angosta a propósito (pedido del usuario: se ve bien) y Siberia porque no hay de dónde sacar.
- **Hacia dónde escribe el juego el nombre de un país** (deducido de capturas, cumple en los que se probaron): ajusta dos rectas a los píxeles de la masa principal, una a lo ancho y otra a lo alto, y pone el nombre horizontal si la de lo ancho, medida dentro del país por su centro, llega a cerca del 95% de la otra. Argelia tiene 100% en MD y había bajado a 92% (salía vertical); con la fila 1360 de `WIDE` tiene 105%. Francia y Colombia salen verticales también en MD.
- **Tierra de un país metida en otro:** `SCRAP` en `construir_mapa.py` (pedazos separados por fiordos, como una cuña de Groenlandia que quedaba para Ellesmere) y `crumbs` en `bajar_america.py` (motas de provincias del borde de MD).
- **`herramientas/artico/datos/proporciones.npz`** tiene esa grilla (`move`) y la proyección de los dos polos (`north`, `south`: columna y fila de cada longitud y latitud). Se midieron comparando con el mapa del mod Full World Map; las costas son de Natural Earth. No hay generador: si MD cambia mucho su mapa, volver a medir.
- 33 estados nuevos (1251 a 1283). **1281 (Devon y Cornwallis), 1282 (Yamal y Gydán septentrional) y 1283 (costa del Láptev) van al final para no correr los demás** (`LATE_STATES`).
- No estirar columnas a mano para corregir una costa: deja escalones. Superponer los dos mapas y corregir la grilla.
- **Tierra nueva sin zona de estado se descarta** y deja cortes rectos: si aparece uno, ampliar la zona en `estados.txt` (el generador ya lo marca como error en el norte).
- No correr `globo_groenlandia.py` mientras `construir_mapa.py instalar` copia: abre `heightmap.bmp` y corta la instalación.
- El globo cubre lo que falta al sur con el casquete de hielo de `sky.shader`. Después de cambiar el mapa: `globo_latitudes.py` y `globo_groenlandia.py` (imprimen funciones que van en `standardfuncsgfx.fxh`) y `MDR_GLOBE_SOUTH_FROM` = filas del sur + 180.
- **Volver al mapa anterior:** `Hearts of Iron IV/respaldo_mapa_5632/RESTAURAR_MAPA.bat`, con el juego cerrado (repone `map/`, `history/states/` y `gfx/FX/` como estaban ese día).
- Nueva Zembla y el norte de Chukotka no son estados: su tierra se suma a las provincias de MD (opción `anexo` de `estados.txt`), así Nueva Zembla queda entera en Arcángel.
- Los estados costeros del norte de Groenlandia son anillos sobre la costa (opción `costa=`), como los de MD, y el casquete queda adentro.
- El borde con las provincias de MD es una línea ondulada suave (`edge_caps`), no una fila de arcos.
- **Los números de estado se asignan en orden al construir: si cambia un estado, revisar las referencias** (hoy: Svalbard 1251 en `mdr_space.txt`)
- **Archivos:** `herramientas/construir_mapa.py`, `map/`, `history/states/`

### Lo que cierra el juego (visto con el mapa de 4864 × 2560)

- **Probar sin el menú:** `hoi4.exe -gdpr-compliant -windowed -nosound -start_tag=URG -start_speed=4` entra directo a una partida con los mods activos en `dlc_load.json`; seguir `logs/game.log`. Hacerlo antes de decirle al usuario que ya puede entrar.
- **Costa sin puerto:** el menú carga y se cierra al darle a jugar, sin nada en `error.log` (volcado: `CControllerArea`, `hoi4.exe+0xd59700` en la 1.20.2.1; el dato vacío es la provincia de mar del puerto). Toda provincia de tierra que toca el mar necesita un `naval_base_spawn` en `buildings.txt` que caiga dentro de ella y dé a uno de sus mares; `ports` lo garantiza. **El juego corta los decimales de las posiciones, no los redondea:** al redondear, 640 puertos caían en la provincia de al lado.
- **Región estratégica con islas en puntas opuestas:** se cierra al cargar, antes del menú (división por cero, `hoi4.exe+0x164932c`). El juego traza una línea desde el centro de la región hasta el promedio de los centros de sus provincias; si caen en la misma columna y ese punto queda fuera de todas, divide por cero. Pasó con Georgias del Sur y Kerguelen juntas (250); ahora Kerguelen es la 253. Lo comprueba `zero_line`.
- **Provincia marcada costera que no toca el mar:** al angostar el mapa se cierran salidas de un píxel; `open_coasts` las reabre.
- **`python herramientas/revisar_mapa.py` después de cualquier cambio de mapa** (un minuto): tamaño, estados, regiones, costas, puertos y ríos. Tiene que decir `Mapa sin errores`.
- **Hielo:** el tinte de MD es verdoso; la Antártida usa uno casi blanco y un relieve alto y liso (gris y rugosa parecía piedra). Su clima era el de Siberia corrido seis meses (17 °C en enero): `ice_sheet` lo enfría y deja nieve todo el año en `ICE_SHEET`.
- **Bering:** el relleno de Chukotka no toca provincias de Alaska (`ALASKA`), o EE. UU. aparece en Rusia.

- **Muralla China** (1 de enero de 2027, sin probar en el juego): es un modelo de MD puesto por `ambient_object.txt`; su distancia de dibujo es el `cull_distance` de `greatwall_mesh` en `gfx/entities/mapitems.gfx` (copia de MD: 1550 → 1100, apenas el mapa empieza a curvarse a 1000). La de 999999 del juego base (`chinese_wall_entity`) no se ve: el `ambient_object.txt` nuestro no la coloca.

## Superficie (km²)

- Cada uno de los 1280 estados tiene su superficie real en una variable (`mdr_area_k`, miles de km², 3 decimales = km² exactos), cargada una sola vez al empezar desde `mdr_state_area_data.txt` (mapa completo, 1280 estados) o `mdr_state_area_data_classic.txt` (mapa de MD con `map=off`, 1250 estados, sin Ártico ni Antártida; elige `mdr_map_full`).
- Sin Antártida el porcentaje mundial sale sobre ~135,7 millones de km² y no sobre ~150,2. El total de un país (`mdr_area_total_k`) es la suma de los estados que posee, siempre rehecha desde el mapa (sin sumar y restar, así no se desvía): al transferir un estado y en la anexión (una simple ocupación, donde el dueño no cambia, ya no recalcula: `mdr_area_state_changed`), solo los dos dueños al cambiar un estado, y un respaldo mensual para todos (sin pasada diaria del jugador ni semanal; 13 de diciembre de 2026, sin probar).
- Se ve en tres lugares: el gráfico del PIB (copia de `gdp_graph.gui`, dos cajas a la derecha de los botones: superficie y su parte de la superficie mundial;
- **13 de diciembre de 2026:** el tooltip del tesoro de la ventana de diplomacia (`F_TREASURY_TOOLTIP`, país en `THIS`) suma tras el PIB per cápita las líneas de superficie con su % mundial (`$MDR_AREA_LINE1$`) e IDH (`$MDR_HDI_LINE$`), en `localisation/spanish/MD_money_l_spanish.yml` (copia de MD) y en `localisation/english/replace/mdr_replace_l_english.yml`;
- sin probar en el juego.
- La caja flotante de la ventana de diplomacia (`mdr_area_intel_window` y su scripted GUI) se quitó el 13 de diciembre de 2026 por pedido del usuario;
- el total mundial se rehace solo desde los estados si falta), el encabezado de la ventana de diplomacia (ventana `mdr_area_intel_window` de `interface/mdr_area.gui`, una sola línea "Superficie 64,5 mil km²" a la derecha de "País / facción", x = 335, y = -22 (subida de y = -7 el 12 de diciembre de 2026 para quedar en la franja oscura del encabezado;
- y = -7 sí se vio en el juego), 173 × 26 con recuadro `GFX_generic_text_bg_203` a escala 0,85;
- la franja del encabezado (a la derecha del título) se probó en y = 11 con la raíz y en x = 245, y = -39 con el token y no se vio en ninguna, probablemente recortada por `country_info`;
- pendiente de otro acople) **12 de diciembre de 2026:** acoplada con `parent_window_token = selected_country_view_diplomacy` (probado: lee el país que se mira).
- Probado también que NO sirve `parent_window_name = countrydiplomacyview` con contexto de país seleccionado (la caja no aparece) y que el token se oculta con la pestaña Libro de Inteligencia, así que ahí no se ve; ocultarla en el país propio queda pendiente.
- NO sirve un texto nativo con `[?this...]` (sale crudo)) y la vista de estado (columna izquierda, en la caja oscura vacía bajo la línea que está debajo de población y productividad, x = 20, y = 323; `mdr_area_state_window` acoplada con contexto de estado seleccionado).
- Textos en km², mil km² o millones de km² según el tamaño (`mdr_area_loc.txt`).
- Los datos salen de `herramientas/make_state_area.py`: el área real de cada país en 2000 (tabla `AREA`, con sus regiones separatistas en `GROUP`) repartida entre sus estados por píxeles de `provinces.bmp`, así el total por país es exacto y las proporciones internas son aproximadas (Texas sale 24% corto por la deformación del mapa);
- los estados polares y 7 islas tienen cifra propia (`ANTARCTIC_AREA`, `OVERRIDE`).
- **Correrlo después de cambiar el mapa o los estados, con `map=on` (lee nuestros estados y mapa para la tabla completa y los de MD para la clásica).** El diagnóstico compara la suma de los países con la de los estados (aviso).
- Sin probar en el juego
- **Archivos:** `mdr_state_area.txt`, `mdr_state_area_data.txt` (generado), `mdr_area_loc.txt`

## Globo (en desarrollo)

- **Rehecho el 30 de diciembre de 2026** (pedido del usuario: que se vea como el mod Globe Mod, con código propio). Visto en el juego por el usuario ese día: anda muy bien. Segundos retoques el mismo día (hielo de los dos polos con relieve, marco que se va más tarde, países que no se achatan a mitad de la curva): compilan, sin ver en el juego. Copia del anterior en `Hearts of Iron IV/respaldo_globo_anterior/`.
- El mapa empieza a curvarse a altura 1000 y es una esfera completa a 1800 (antes 1800 a 3000); más arriba solo se achica.
- **No se llega a los polos, a propósito:** la cámara para 193 más allá del borde (`zz_mdr_defines.lua`; antes 1300). Al máximo zoom mira entre 5° N y 32° N, y al alejar desde el norte o el sur se corre hacia el centro.
- **Un solo marco arriba y abajo**, como MD (antes siete, por el margen de 1300). Mide 210: si el margen pasa de eso, se ve el vacío. Se oculta de una vez a altura 1320 (`MDR_GLOBE_FRAME_HIDE`), con el mapa ya redondo. No desvanecerlo: se probó y al usuario no le gustó.
- **Malla del terreno (`MdrGlobeSpread`):** el juego solo dibuja lo que muestra la vista plana, y con la curva más baja falta más. Calcula cuánto muestra la esfera según el ángulo de la pantalla y estira columnas y filas hasta ahí. Donde estira, el terreno queda chato y `MdrGlobePos` sube fronteras, ríos y flechas para que no queden enterrados.
- **Mar:** entre 820 y 1000 el agua real deja paso a la que pinta el terreno, antes de que el mapa se curve. Más clara junto a la costa y con reflejo del sol (`MdrGlobeGlint`).
- **Cielo:** 100 estrellas reales (`herramientas/globo_estrellas.py`; cada píxel mira solo las de su parte, una de 24), Vía Láctea en su lugar y luna con fases y manchas.
- **Hielo de los polos (`MdrPoleIce` en `sky.shader`):** solo dentro de los dos agujeros que quedan pasadas las últimas filas (84° N, 76° S), nunca sobre el mar ni la tierra del mapa (pedido del usuario). Es una meseta con altura de verdad: donde la vista pega debajo de la cima se pinta la muralla del borde, y arriba hielo suave a manchas. Aparece entre las curvas 0,02 y 0,2 (altura unos 1.100 a 1.250), apenas se ve el hueco (1 de enero de 2027, sin probar en el juego): antes salía entre 0,6 y 0,9 y, con la cámara al norte a zoom medio, quedaba un círculo oscuro de mar. Un color de más de 0,45 se quema a blanco puro.
- **Forma y lugar de los países a mitad de la curva (`MdrGlobeSheetHeight`):** cada fila mezcla su lugar del mapa plano con el de la Tierra como alturas de un mapa de Mercator, así filas y columnas se achican juntas y nadie se achata. **Tiene que depender solo del lugar, nunca de la cámara:** antes dependía, y a zoom medio España se corría hasta 9° sobre el globo al mover la cámara de norte a sur (Europa y Asia "subían y bajaban"). `MdrGlobeLatC` es la latitud del centro de la vista; usarla en vez de `MdrGlobeLat0 * curva`.
- **Línea clara en el borde del mapa:** las texturas se repiten y la última fila del Ártico se mezclaba con el blanco de la Antártida. `pdxmap.shader` no lee las últimas filas.
- **Costo (instrucciones por píxel del terreno):** 1.864 el globo viejo, 3.269 la primera versión nueva (daba lag al mover la cámara) y 958 después. Sin el hielo, que ahora es solo del cielo, son 724. Por vértice, 880 (fronteras y ríos, unas 680): los polinomios de `globo_latitudes.py` bajaron de 8 a 5 ondas (`HARMONICS`), que corre los lugares 0,3° en promedio y 1,5° como mucho; en Groenlandia, 0,1°. Los que están en el shader se ajustaron contra los anteriores, para no desacomodar la corrección de Groenlandia. En el cielo, un punto típico pasó de unas 650 a unas 310. `MdrGlobePos` es larga: se calcula una vez por vértice y se pasa (`vMdrGlobe`); **nunca llamarla por píxel ni dos veces en el mismo shader**.
- **Nombres:** se desvanecen recién al filo del globo (`MDR_GLOBE_NAME_EDGE_*`) y entre 71° y 75° de latitud. Los que faltan cerca de los polos a zoom medio no los manda el juego: no tiene arreglo desde un shader (ver `guia/gfx.md`).
- **`GMT_OFFSET`** es ahora una proporción del ancho: el 2793 fijo de MD corría el día y la noche unos 29° desde que el mapa mide 4864.
- **Simulador (`herramientas/simular_globo.py`):** dibuja el globo sin abrir el juego. Usarlo antes de dar por bueno un cambio del globo. El 31 de diciembre de 2026 encontró dos errores: la corrección de Groenlandia seguía activa en la última fila y le hacía una muesca al hielo (`TOP` en `globo_groenlandia.py`), y una cuña de mar detrás del polo cerca de la altura 1600 (`MDR_GLOBE_CLOSE` de 1,2 a 1,55).
- El clic con zoom lejano no coincide con lo que se ve.
- El mapa se enrolla como una hoja.
- Curvados: terreno, mar (lo pinta el terreno), fronteras, ríos, estrechos, nombres, frentes, comercio y árboles.
- Además: día y noche con nuestro mapa, atmósfera, y estrellas, sol y luna (`sky.shader`).
- De `pdxmesh.shader` solo se toca el efecto de los marcos del mapa, que se ocultan con zoom lejos; los modelos ya están ocultos a esa distancia.
- **Interruptor sí/no:** `SETTINGS.txt` (`globe = on` por defecto) y doble clic en `SETTINGS_APPLY.bat` (`herramientas/settings_apply.ps1`): pone `MDR_GLOBE_ON` en `constants.fxh` y comenta o descomenta el margen de cámara de `zz_mdr_defines.lua`, así apagado vale el 100 de MD y los shaders compilan sin nada del globo (`MdrGlobeBend` sale con un 0 fijo).
- Hay que reiniciar el juego.
- **En OpenGL el globo está siempre apagado** (`PDX_OPENGL` en `constants.fxh`; motivo en `guia/gfx.md`).
- **Submod opcional "Millennium Dawn: Realpolitik - No Globe"** (1 de enero de 2027, sin probar en el juego): solo apaga el globo; el mapa nuevo queda igual. Son dos archivos: `constants.fxh` con `MDR_GLOBE_ON` en 0 y `zzz_mdr_no_globe.lua` con el margen de cámara de MD (100), que carga después de `zz_mdr_defines.lua` por nombre. Fuentes en `herramientas/no_globe/`; lo arma `preparar_workshop.py`.
- **El submod reemplaza `constants.fxh` entero:** subirlo siempre junto con el principal, aunque no cambie nada más (si el principal suma una constante y el submod es viejo, los shaders no compilan y el mapa queda negro). También pisa los estilos de mapa que el jugador haya cambiado en `SETTINGS.txt`; para ese caso está `globe=off`.
- El submod no guarda nada en la partida. Su `.lua` entra en la suma de control del juego: en multijugador lo tienen que tener todos o ninguno.
- No editar esas dos líneas a mano
- **Archivos:** `gfx/FX/` (`MdrGlobePos` en `standardfuncsgfx.fxh`), `herramientas/globo_latitudes.py`, `herramientas/globo_groenlandia.py`
