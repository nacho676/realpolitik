# common/national_focus/: árboles de enfoque

Los 99 árboles de MD están copiados (ver "Cómo carga el juego lo nuestro" en la raíz); después de tocar un árbol propio, seguir "Orden después de cambiar un árbol propio" (`guia/herramientas.md`). Anotar acá los cambios de árboles.

## Disposición de los árboles propios (31 de diciembre de 2026, sin probar en el juego)

- Un jugador dijo que Filipinas y Taiwán estaban estirados. Medido contra unos 85 árboles de MD y 65 del juego base: allá los excluyentes van a 2 columnas (nosotros 5), un padre está a 1 o 2 columnas de sus hijos (nosotros 3) y el árbol es apaisado, con las ramas principales desde la fila 0 (los nuestros medían unas 65 × 80, con ramas en estantes).
- `arg_layout.py` acomoda los ocho con ese formato: todo a 2 columnas, los abanicos anchos bajan ramas enteras (`_stagger`) y las ramas bajas van debajo de una vecina (`_pack`, 26 filas o la rama más alta). Ahora miden de 94 a 158 columnas por 26 a 34 filas.
- Solo cambiaron posiciones: comprobado enfoque por enfoque. Los ocho tienen el panel continuo y la demografía recolocados.
- Imágenes de antes y después en `herramientas/vista_arboles/` (`vista_ramas.py CARPETA_CON_LOS_VIEJOS`: un color por rama).
- **Títulos en inglés:** un título dice qué se hace («Ban Raw Ore Exports»), no una viñeta («Not One Raw Stone»). Cambiados 233 enfoques y 20 espíritus de Filipinas y Taiwán, solo en inglés; faltan los otros seis árboles y todas las descripciones.

## Árbol de Argentina (rehecho el 22 de diciembre de 2026)

- 499 enfoques en 10 ramas.
- `arg_ramas/95_estructura.py` corre al final y define cómo se conectan: 25 uniones obligatorias, 80 con alternativas y 112 excluyentes; 16 repetidos menos.
- Caminos nuevos: la Alianza que no cae, la Junta que se queda (callejón), Néstor 2007, salida ordenada de la paridad, dolarización con consecuencias, vivir en default, triángulo del litio con Bolivia y Chile, bloqueo regional a Malvinas y condominio, comando antártico con Chile, muelle chino, acuífero.
- Varios piden crisis, deuda, miembro del MERCOSUR o una ley vigente, y otros llevan leyes a votación (`table(n)`).
- `arg_layout.py` acomoda cada rama buscando el mínimo de cruces.
- Eventos en `argentina_eventos.py` (`mdr_argx.*`).
- Ver el árbol sin abrir el juego: `python herramientas/vista_arbol.py common/national_focus/mdr_argentina.txt spanish salida.png [rama]`.
- Sin probar en el juego
- **Archivos:** `herramientas/make_argentina.py`, `arg_ramas/`, `arg_layout.py`, `argentina_eventos.py`

## Árboles rehechos: Mongolia (22 de diciembre de 2026)

- De 463 a 487 enfoques, 22 uniones obligatorias (25), 76 con alternativas (18), 95 excluyentes (24), 26 repetidos menos.
- `mon_ramas/97_estructura.py` corre al final y define las conexiones; `mongolia_eventos.py` escribe los eventos `mdr_monx.*`.
- Caminos nuevos: gabinete con los demócratas y recuento en la plaza en 2008 sin incendio, salida del hombre fuerte o presidencia eterna (callejón), licencias a los amigos, línea de yuanes en vez del FMI, no emitir los bonos Chinggis (y su vencimiento 5 años después), Khan Resources (respetar o arbitraje), alambrar la estepa, más cabras y su tormenta de polvo en Pekín, represa de Egiin Gol con respuesta de Rusia, Dalai Lama 2016 y la décima reencarnación, escuelas de Mongolia Interior 2020, unión cultural sin conquista.
- La rama G sigue exigiendo un vecino debilitado.
- Sin probar en el juego
- **Archivos:** `herramientas/make_mongolia.py`, `mon_ramas/`, `mongolia_eventos.py`, `arbol_comun.py`

## Árboles rehechos: Pakistán (22 de diciembre de 2026)

- De 463 a 507 enfoques, 22 uniones obligatorias (2), 71 con alternativas (29), 130 excluyentes (52), 24 repetidos menos.
- `pak_ramas/97_estructura.py` corre al final y define las conexiones; `pakistan_eventos.py` escribe los eventos `mdr_pakx.*`.
- Caminos nuevos: Musharraf cumple el plazo de la Corte o cuelga el uniforme sin emergencia, blindar la caravana de Benazir (ventana del 19 de octubre al 26 de diciembre de 2007;
- pone la marca `mdr_pak_h_bhutto` y el atentado no ocurre), jueces con juramento nuevo, Formulario 45 o 47, llave nuclear civil, Khan perdonado o ante Viena, paraguas para Riad, firmar los cuatro puntos, bajar de Siachen, plebiscito en Cachemira, cuenta por rechazar a Estados Unidos en 2001, informe de Abbottabad, línea Durand abierta, papeles para los afganos, cesación de pagos en 2001 o 2022, corredor con licitación, pagar con Gwadar, licencia o arbitraje de Reko Diq, Bugti, madres de los desaparecidos, disculpa por 1971.
- La IA sigue la historia.
- Sin probar en el juego
- **Archivos:** `herramientas/make_pakistan.py`, `pak_ramas/`, `pakistan_eventos.py`, `arbol_comun.py`

## Árboles rehechos: México (22 de diciembre de 2026)

- De 446 a 522 enfoques, 20 uniones obligatorias (2), 72 con alternativas (28), 136 excluyentes (23), 17 repetidos menos, una sola raíz por rama (12 a 10).
- `mex_ramas/99z_estructura.py` corre al final (después de las descripciones) y define las conexiones; `mexico_eventos.py` escribe los eventos `mdr_mexx.*`.
- Caminos nuevos: juicio por 1968, desafuero consumado, recuento voto por voto en 2006 (un tercio de las veces cambia el ganador), Ayotzinapa verdad o "verdad histórica" que vuelve en 2022, dinero de Odebrecht, aeropuerto de Atenco, Texcoco terminado o cancelado, lista del Fobaproa, IVA parejo, partir Telmex, maíz fuera del TLCAN, litio para Ganfeng, Tren Maya sobre los cenotes, rescate de Pasta de Conchos, fondo petrolero, quita de Pemex, no declarar la guerra al narco, El Chapo extraditado en 2014, fuerza rural, naloxona, drones autorizados (y el que dispara), San Andrés cumplidos, Fonden y Otis, visas a las caravanas (ley de fronteras del mod), no a Quédate en México, agua de La Boquilla, noveno voto por Irak, ALCA, tren chino a Querétaro, espejo arancelario, Cienfuegos, cuarenta millones de votos al otro lado, tlatoani electo.
- La IA sigue la historia.
- Sin probar en el juego
- **Archivos:** `herramientas/make_mexico.py`, `mex_ramas/`, `mexico_eventos.py`, `arbol_comun.py`

## Árboles rehechos: Taiwán (22 de diciembre de 2026)

- De 357 a 435 enfoques, 33 uniones obligatorias (30), 62 con alternativas (13), 143 excluyentes (21), 25 repetidos menos, una sola raíz por rama (25 a 9).
- `twn_ramas/99z_estructura.py` corre al final y define las conexiones; `taiwan_eventos.py` escribe los 49 eventos `mdr_twnx.*`.
- Cada elección de 2000 a 2024 abre dos gobiernos con nombre propio (`P100A` a `P106B`: la A es el ganador real; se eligen por `ruling_party` y la marca `mdr_twn_evt_<año>`) que vuelven a unirse antes de la siguiente.
- Caminos nuevos: asunción sin noes, recuento de 2004, renuncia o indulto de Chen, desalojo del Yuan en 2014, boleta azul y blanca de 2023, mesa de los tres colores, ECFA a las urnas, comunicado con dos firmas, ley de asilo para Hong Kong, primer disparo, cuarentena y convoyes de gas, región especial de China (callejón sin vuelta) o confederación, fragatas La Fayette, programa nuclear de Taoyuan, Tres Gargantas, subasta de aliados, placa en Vilna, SMIC, Arizona o no, interruptor de Veldhoven o nido roto, vender chips a los dos (embargo tecnológico del mod), Kuokuang, cerdo con ractopamina, terminar Lungmen, Hoping, Medigen, informantes, tierras ancestrales.
- La declaración de independencia, el tratado de defensa y el arma en el umbral le llegan a China como evento (guerra, bloqueo o protesta).
- La IA sigue la historia.
- Sin probar en el juego
- **Archivos:** `herramientas/make_taiwan.py`, `twn_ramas/`, `taiwan_eventos.py`, `arbol_comun.py`

## Árboles rehechos: Sudáfrica (22 de diciembre de 2026)

- De 350 a 422 enfoques, 19 uniones obligatorias (15), 56 con alternativas (9), 139 excluyentes (32), 30 repetidos menos.
- Se corrigió un error de antes: "Las elecciones de 2024" pedía a la vez dos caminos excluyentes y nadie podía llegar.
- `saf_ramas/99z_estructura.py` corre al final y define las conexiones; `sudafrica_eventos.py` escribe los 54 eventos `mdr_safx.*`.
- Caminos nuevos: Zuma ante el juez y Motlanthe presidente, tercer mandato de Mbeki, Escorpiones que siguen, Hacienda capturada, cárcel o té en Nkandla, gobierno de la DA (si gana), minas y bancos nacionalizados (callejón, con sanciones), referendo del Cabo, banco central para el empleo, acciones para trabajadores, negociar en Marikana, locomotoras y trenes altos, VBS, centrales construidas a tiempo (evita los apagones de 2008;
- `mdr_saf_monthly` lo mira), ocho reactores rusos, barcos turcos, COVID por barrios, Life Esidimeni, Stilfontein, tomas de tierras, renta básica, Beitbridge cerrado, barco An Yue Jiang, Bashir (dejarlo ir o arrestarlo), golpe de Guinea Ecuatorial, Goma, cancelar el paquete de armas, Riad compra Denel, uranio a Tennessee o séptima bomba, casos de la Comisión de la Verdad, Dalái Lama, Putin en Sandton, reactor de lecho de bolas terminado, ómicron.
- La IA sigue la historia.
- Sin probar en el juego
- **Archivos:** `herramientas/make_sudafrica.py`, `saf_ramas/`, `sudafrica_eventos.py`, `arbol_comun.py`

## Árboles rehechos: Vietnam (22 de diciembre de 2026)

- De 342 a 411 enfoques, 19 uniones obligatorias (7), 58 con alternativas (24), 112 excluyentes (29), 27 repetidos menos.
- Se corrigió un error de antes: "Fondo soberano SCIC" pedía dos caminos excluyentes y nadie podía llegar.
- `vnm_ramas/99z_estructura.py` corre al final y define las conexiones; `vietnam_eventos.py` escribe los eventos `mdr_vnmx.*` (los viejos `mdr_vnm.*` siguen en `vnm_eventos.py`).
- Caminos nuevos: Le Kha Phieu se queda, PMU 18, Manifiesto 8406, deuda de Vinashin, camarada X, Dung gana en 2016, secuestro de Berlín, turno del Ejército, archivos de 1955, reactores de Ninh Thuan, zonas de 99 años, VinFast en Carolina, arancel de 46%, corrida del SCB, Shinkansen de 2010, propiedad de la tierra, Dong Tam, arena, H5N1, presa de Luang Prabang, quemar los cuatro noes (China y EE. UU. responden), demanda en La Haya, Ha My, Kosovo, Ucrania, Cam Ranh ruso o estadounidense, Repsol, Ream, canal de Funan, Mytel, F-16 o crédito siberiano, SARS, COVID, Bien Hoa, Fulbright.
- La IA sigue la historia.
- Sin probar en el juego
- **Archivos:** `herramientas/make_vietnam.py`, `vnm_ramas/`, `vietnam_eventos.py`, `arbol_comun.py`

## Árboles rehechos: Filipinas (22 de diciembre de 2026)

- De 311 a 377 enfoques, 15 uniones obligatorias (9), 50 con alternativas (16), 131 excluyentes (31), 35 repetidos menos, una sola raíz por rama (10 a 8).
- Se corrigieron cuatro enfoques inalcanzables de antes (Bataán, Ley de Reserva, EDCA ampliado y equilibrio filipino: pedían dos caminos excluyentes).
- `phi_ramas/99z_estructura.py` corre al final y define las conexiones; `filipinas_eventos.py` escribe los eventos `mdr_phix.*` (los viejos `mdr_phi.*` siguen a mano en `mdr_filipinas_events.txt`).
- Caminos nuevos: Estrada preso o en Hong Kong, dinero suizo de Marcos, gana Fernando Poe, Arroyo renuncia, indulto, ejércitos privados, tres senadores, Grace Poe presidenta, entierro de Marcos, Kian, contestar a La Haya, Duterte a La Haya, juicio a la vicepresidenta, diques fantasma, MOA-AD firmado, canje en Marawi, Oslo 2016, Jee Ick-joo, Scarborough sin retirada, Gem-Ver, Sierra Madre (víveres, cemento o remolque), Hanjin, ZTE, VFA, Kuwait, Taiwán, Typhon, campanas de Balangiga, reactores chicos, níquel sin refinar, arroz 2008, Hacienda Luisita, POGO, agua de Manila, Taal, Kaliwa, dolomita, contralor militar, Mi-17, F-16 o Gripen, Sabah, Dengvaxia, despensas, Rappler, jeepneys.
- Usa la fuerza del MILF y del NPA y la corrupción de MD.
- La IA sigue la historia.
- Sin probar en el juego
- **Archivos:** `herramientas/make_filipinas.py`, `phi_ramas/`, `filipinas_eventos.py`, `arbol_comun.py`

## Árbol genérico ampliado (25 de diciembre de 2026, sin probar en el juego)

- De 158 a 300 enfoques: el árbol de MD queda igual y suma 142 en nueve ramas debajo de él, con botón propio: lugar en el mundo (W), turismo, deporte y cultura (T), deuda y crisis (D), minería (M), salud y sociedad (H), ambiente (E, conserva los ids `F16` a `F23`), ciencia y digital (C), comida (F) y seguridad interna (S).
- **Compactado el 30 de diciembre de 2026** (antes 168 enfoques a la derecha, 191 columnas; ahora 75 × 19 filas): 18 fusiones y 8 quitados; la tabla con el motivo de cada uno está en `herramientas/vista_generico/propuesta.md`.
- La esquina de cada rama está en `PLACE` de `make_generico.py`, que se detiene si algo queda encima de otro enfoque o si MD cambia la cantidad de enfoques de su árbol. Entre enfoques van 2 columnas, como en MD.
- **Ramas conjuntas de MD:** `herramientas/bajar_conjuntas.py` copia cinco archivos de MD con un desplazamiento más, solo para el árbol genérico: Unión Africana, MERCOSUR y Golfo, debajo de todo; Checoslovaquia (Eslovaquia) y Benelux (Bélgica y Luxemburgo), a la derecha, porque además se encimaban con demografía.
- El panel de enfoques continuos va debajo de la marina (línea en `$patches` de `actualizar_arboles.ps1`).
- Es el mismo árbol para todo país sin uno propio, en los dos inicios.
- Son enfoques compartidos (`shared_focus`), como la rama de demografía: una actualización de MD no los toca. 100 se excluyen con otro.
- **La plata va siempre en % del PIB** (`money`, `debt`), nunca en precio fijo.
- **Condiciones por país:** costa, tierra cultivable, yacimientos, deuda, tamaño, ingreso, guerra, refugiados; la IA pesa además elecciones, corrupción, estabilidad e ideología, y no gasta si está cerca de la quiebra.
- **53 eventos** (`mdr_genx.*`), casi todos meses o años después y muchos con una segunda vuelta (el detenido y el video, el coronel, la perforadora, el lanzamiento, el puerto en garantía, el Consejo de Seguridad).
- **Sistemas que usa:** leyes estratégicas, civiles, de medios y de jubilación, deuda (Fondo, canje, no pagar), comida, uranio, tierras raras, pozos y minas, refugiados, desastres, pandemias, contaminación, tratados y descontento oculto. 98 espíritus; los menores vencen solos (`TIMED`).
- Los textos no nombran países ni fechas: tienen que servir para Luxemburgo y para Chad.
- Diagnóstico: los corre Colombia (días 163 a 234 y 301 a 304 del inicio de 2000).
- **Camino de cada país:** `generico_caminos.py` tiene una fila por país (123) con la opción que tomó en cada bifurcación y su año real, aproximado y de memoria.
- La IA sigue esa opción y espera a esa fecha, en los dos inicios; lo que la tabla no dice sale del tipo de país (R rico, P pobre, A autoritario, W en guerra), y un Estado nuevo recibe su tipo según cómo esté ese día.
- Si una opción no se puede (deuda baja para pedir al Fondo, por ejemplo) pasa a la alternativa de `GATE`.
- También los caminos excluyentes propios de MD tienen una sola salida para la IA (`MD_ROADS`, líneas `AI road` de `00_generic.txt`).
- Un jugador elige libre.
- **Inicio de 2020:** lo que tiene año hasta 2020 ya figura hecho en la historia (unos 35 por país; ninguno en Somalilandia y Sudán del Sur), sin recompensa (marca `mdr_gen_loading`) y con los espíritus que seguirían vigentes; de los de MD se dan por hechos más que antes (`GENERIC` de `politica_2020.py`)
- **Archivos:** `herramientas/make_generico.py`, `gen_ramas/` (una por rama), `generico_eventos.py`, `generico_caminos.py` (tabla; después de editarla, `make_generico.py` y `make_scenario_2020.py`), `revisar_generico.py [TAG]` (simula a la IA sin abrir el juego); generan `mdr_generico*` y el bloque de `00_generic.txt` (no editar a mano). `gen_ramas/referencias.txt` lo lee `actualizar_arboles.ps1`

## Árbol de Mongolia

- Árbol propio (MD le daba el genérico): rehecho el 22 de diciembre de 2026 (ver "Árboles rehechos: Mongolia"; las cuentas por rama que siguen son de la primera versión): política 64, economía 65, estepa 53, tercer vecino 52, fuerzas armadas 53, identidad 33, mundo mongol 40, y las ramas nuevas N (infraestructura y ciudades, 56) y K (cultura, fe y deporte, 47). 14 guías abajo a la izquierda (`shortcut`: una por rama, una por camino político, y energía y turismo) y 53 espíritus nuevos.
- Caminos que se excluyen: tres políticos, Rio Tinto (acuerdo o arbitraje), central a carbón o corredor eólico y solar, patrullas con Rusia o China, nación incluyente o étnica, y los de MD.
- Las ramas nuevas viven en `herramientas/mon_ramas/*.py` (un archivo por rama, corren dentro de `make_mongolia.py` con `f()`, `idea_def()`, `shortcut()` y `aim()` para IA condicional); el generador acomoda cada rama sola (fila = profundidad, columna = promedio de sus padres) y avisa si un ícono se repite más de 3 veces.
- Espíritus generados: `common/ideas/mdr_mongolia_ideas_gen.txt`.
- Los íconos finales de ChatGPT se pasarán con un conversor PNG a DDS de 100 × 88 (pendiente).
- Política con tres caminos tras los disturbios de 2008 (democracia, partido hegemónico, hombre fuerte), economía minera (Oyu Tolgoi con Rio Tinto de nuestras multinacionales o nacionalismo de los recursos, Tavan Tolgoi, trocha rusa o china, Fondo de Desarrollo Humano o Fondo del Futuro, uranio y tierras raras), estepa (dzud de 2000 al empezar y de 2010, que pega menos con reservas de forraje y seguro ganadero;
- distritos de ger y smog), tercer vecino, fuerzas armadas (cascos azules, Khaan Quest), identidad nacional y camino panmongol: solo con Rusia o China debilitadas (`mdr_mon_neighbor_weak`), reclamos sobre Mongolia Interior, Hulunbuir, Tuvá y Buriatia (a los países ya separados se les ofrece unirse, evento `mdr_mon.3`) y el formable Imperio Mongol (etiqueta cosmética `MDR_MON_KHANATE`: nombre, bandera azul con la llama, el sol y la luna en blanco, como la que muestra Wikipedia, de `herramientas/make_khanate_flag.py`, color de mapa en nuestra copia de `common/countries/cosmetic.txt` y un nuevo jefe de Estado, el Gran Kan Temüjin II, con rasgo propio `mdr_mon_great_khan`).
- Si nunca se abre, cierra con "El mundo mongol".
- Íconos de MD (el generador comprueba que existan)
- **Archivos:** `herramientas/make_mongolia.py` (tabla de enfoques, genera `common/national_focus/mdr_mongolia.txt` y sus textos), `mdr_mongolia.txt`, `mdr_mongolia_ideas.txt`, `mdr_mongolia_events.txt`

## Caminos de la IA (24 de diciembre de 2026)

- Una regla de partida por cada país con árbol propio (grupo "Realpolitik: caminos de la IA"): histórico (por defecto), 27 caminos alternativos en total y al azar.
- La regla solo deja una marca global (`mdr_path_<país>_<camino>`); la leen `ai_will_do`, `ai_chance` y `mdr_ai_election_target`, así que a un jugador no lo toca.
- Sin marca, cada peso es el de siempre (comprobado enfoque por enfoque).
- La tabla da metas y el programa busca los requisitos hasta la raíz sin cruzar excluyentes: esos enfoques suman 700 (3700 si tienen fecha de cierre) y sus excluyentes valen 0; `late` reabre la historia si la condición no se da, `wait` frena un enfoque hasta su fecha.
- En 2020 siguen abiertos 14 caminos; si el elegido ya se cerró, la IA sigue la historia y la opción lo dice.
- En `game.log`: `MDR CAMINO TAG camino`.
- Sin probar en el juego
- **Archivos:** `herramientas/caminos_ia_tabla.py` (tabla), `caminos_ia.py` (genera reglas, marcas y textos `mdr_ai_paths*`), `<país>_ramas/zz_caminos.py`, `revisar_caminos.py` (simula a la IA y escribe `informe_caminos.md`)

## Íconos propios de enfoques (30 de diciembre de 2026, sin probar en el juego)

- Los 800 previstos (100 por árbol propio), colocados.
- Los generadores ponen el ícono con `arbol_comun.own_icon`: si existe `gfx/interface/goals/mdr/mdr_goal_<país>_<id>.dds` se usa, si no queda el de MD. No escribir el ícono en el `.txt`.
- Los corta `python herramientas/enfoques_desde_png.py` desde `herramientas/enfoques_png/<país>_1..4.png` (orden de las tablas de `notas_iconos_enfoques.md`); escribe los DDS e `interface/mdr_focus_icons.gfx`.
- `enfoques_png/extra.png` tiene 17 dibujos rehechos (lista `EXTRA` del script): pisan ese número de las hojas. Si se rehace una hoja, sacar de `EXTRA` lo que ya salga bien (y quitar ese dibujo de `extra.png`, que va en el mismo orden).
- **Árbol genérico:** los 142 nuestros, colocados el 30 de diciembre (hojas `enfoques_png/generico_1.png` a `_6.png`, la 6 con 17; textos en `herramientas/prompts_iconos_generico.md`). Después de cambiar una hoja: `enfoques_desde_png.py` y el orden del árbol genérico de `guia/herramientas.md`.
- Si un dibujo sale mal y no hay reemplazo, anotarlo en `SKIP`: queda el ícono de MD.
