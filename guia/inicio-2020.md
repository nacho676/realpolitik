# Sistemas: Inicio del 17 de agosto de 2020

Al cambiar algo de estos sistemas, anotarlo acá (no en `CLAUDE.md`). Índice en `CLAUDE.md`.

## Escenario de 2020 (23 de diciembre de 2026)

- Segundo inicio elegible, 17 de agosto de 2020.
- **Hecho: escenario, dueños de estados, títeres, banderas, guerras y política de esa fecha (fila siguiente);** ejército, marina, aviación, economía, investigaciones, COVID y sucesos tienen su propia fila.
- **El mapa sale de las historias, como en el juego base con 1939:** 83 estados y 225 países son copias de MD con un bloque `2020.8.17 = { ... }` agregado al final (dueño, control, núcleos, capitales, títeres y gobierno hutí), que solo se aplica con esa fecha;
- por eso el menú ya muestra el mapa de 2020 y el de 2000 no cambia.
- **Guerras:** los bloques `2000.1.1` también se aplican al empezar en 2020.
- Las guerras contra países que ya no existen no se crean solas; Eritrea-Etiopía y Sudán-Sudán del Sur tienen su `declare_war_on` detrás de `NOT = { has_start_date > 2020.1.1 }` en las copias (`NOWAR`).
- **Guerras de 2020:** siguen las de MD entre el Talibán y Afganistán y entre Al-Shabaab, Somalia y Puntlandia (`MD_WARS`), y se declaran en el bloque de 2020 Trípoli-Haftar, Yemen y Arabia Saudita contra los hutíes, (`NEW_WARS`).
- Sin guerra a propósito: Idlib (alto el fuego de Moscú de marzo de 2020, con tregua hasta la ofensiva de noviembre de 2024; como guerra, la IA la tomaba en 8 días), el Donbás (tregua de julio de 2020; sería Rusia contra Ucrania, porque DPR y LPR son sus súbditos) y el Ejército Libre Sirio (sería Turquía, o sea la OTAN, contra Damasco).
- **Tropas:** salen de `ejercito_2020.py` y `mar_aire_2020.py` (tablas `HISTORY`, que este generador escribe en el bloque de cada país); acá solo queda la flota ucraniana, que pasa de Sebastopol a Odesa (`NAVY`).
- Haftar recibe la tecnología de Libia, porque MD no le da ninguna.
- Antes las cortaba el script con `white_peace` y al empezar salían los carteles de paz (visto en el juego); ese corte queda solo de respaldo para las de 2000.
- **Nombres y banderas** (`COSMETIC`): Serbia, Kosovo, Kurdistán, Sudán del Sur, Ruanda, Congo, Afganistán, Birmania, Georgia, Mauritania, Irak, Libia (Gobierno de Acuerdo Nacional), Al-Shabaab, Talibanes, Macedonia del Norte y Esuatini.
- Un script repasa cada estado y recalcula una sola vez al principio de nuestro `on_startup`, detrás de `mdr_start_2020` (`has_start_date > 2020.1.1`) y la marca `mdr_2020_done`.
- Orden: marcas de "ya pasó" (sin ellas los ganchos `civil_war_cleanup_*` de MD borran núcleos, por ejemplo todos los de Libia), paz general con `white_peace`, súbditos libres (MNT, LEB y HAM; MLC, RCD y AFR para poder absorberlos), estados, núcleos, países nuevos con `ingame_startup_nations_effect` de MD, títeres de 2020 y recálculo del PIB.
- **Títeres (23 de diciembre de 2026):** quedan NKR (Armenia), HKG y MAC (China), FAO y GRN (Dinamarca) y PAL (Israel); se suman KUR (Irak, región autónoma), DPR, LPR, ABK, SOO y PMR (Rusia) y NCY y FSA (Turquía), en nivel satélite: no pueden declarar guerras.
- Son dependencias de hecho, no reconocidas.
- El `on_puppet` de MD les pondría el partido del dueño y metería a los de Rusia en la OTSC: `mdr_2020_subjects` lo evita y `mdr_2020_pol_<TAG>` repite la política de su historia.
- El generador se detiene si MD agrega un súbdito sin revisar.
- Los rebeldes de 2000 desaparecen con `annex_country`, porque el `on_annex` de MD limpia ONU, influencia y PIB; la marca `mdr_2020_building` (2 días) apaga mientras tanto nuestros generales capturados y la superficie.
- Los hutíes no tienen gobierno en la historia de MD: se lo da la tabla política (partido 9).
- Fuera de la lista pedida: Dili está en el estado 734, así que TIM recibe 734 y 1226; Líbano deja de ser títere de Siria y Gaza de Cisjordania (Hamás la gobierna desde 2007); capitales de AFG a Kabul (414), LIB a Monrovia (356), SOM a Mogadiscio (593), BRM a Naipyidó (505), TAL a Rigestan (1152) y YEM a Adén (198).
- **Shabwa (196) es de Yemen:** MD llama "Al Bayda" a ese estado, pero es Ataq y la costa.
- **Menú:** título propio ("Un mundo en vilo"; el de 2000 pasa a "El nuevo milenio", `MILLENNIUM_DAWN` en `replace/`), una imagen por escenario (`mdr_scenario_2020.gfx`, que define la `GFX_select_date_2000` que MD nombra y no define), categorías (`filters`) y la ficha `---` sin `minor`, en la octava casilla grande.
- **Fichas:** 85 países con descripción (es y en) y hasta 3 espíritus y 3 enfoques con sentido para 2020, que solo se muestran en el menú, como en MD (HOR, HOU y ROJ sin enfoques, porque no tienen árbol propio).
- Entran 88 banderas chicas (4 filas de 22).
- El juego tiene una sola historia cargada: abre con la de 2000 y "Actualizando historia" sale al cambiar de escenario, también al volver de 2020 a 2000 (visto en `game.log`, `Executing History`).
- Diagnóstico: líneas `MDR 2020 OK`, `FALLA` y `FIN` en `game.log` al empezar, a la hora y a los 30 y 130 días (`revisar_logs.pl` las resume).
- `settings_apply.ps1` no quita estas copias con `map=off`.
- Sin probar en el juego
- **Archivos:** `herramientas/make_scenario_2020.py` (tablas) genera `mdr_scenario_2020.txt` y las copias de `history/` con la marca `# Realpolitik 2020 start` (no editar a mano); `common/bookmarks/mdr_2020.txt`, `events/mdr_2020_events.txt`, `scripted_triggers/mdr_scenario_2020.txt`, `mdr_scenario_2020_l_*.yml`

## Política de 2020 (23 de diciembre de 2026)

- Gobernante, partido, socios, popularidad de los 24 casilleros, elecciones, límite de mandato, enfoques hechos, espíritus, leyes y recursos de los 225 países del inicio de 2020.
- **Todo sale de `herramientas/politica_2020.py`** (una línea por país) y lo valida `politica_2020_gen.py`, que llama `make_scenario_2020.py`: se detiene si falta un líder, retrato, enfoque, requisito o etiqueta, si las popularidades no suman 100 o si una elección cae antes del inicio.
- Va en el bloque `2020.8.17` de cada historia, en este orden: enfoques, espíritus, partidos y elecciones, líder.
- **Los enfoques van en la historia** porque completados al empezar la partida le muestran al jugador un aviso por cada uno (visto en el juego).
- El juego ejecuta su recompensa mientras carga, y una que recalcula la economía (`ingame_update_setup`) lo cierra (crash del 23 de diciembre de 2026 con `BOS_post_war_effort`): el generador rechaza esas (`HEAVY`).
- `mdr_2020_focuses` queda solo de respaldo.
- Los que fundan la OCS y los BRICS no mandan sus eventos en este inicio: `make_scenario_2020.py` parcha nuestras copias de `05_china.txt` y `05_india.txt`.
- Líbano va dentro de la historia de Siria, porque MD lo escribe ahí y se lee después.
- Al empezar, `mdr_2020_politics_repair` solo repara lo que no haya quedado bien y una hora después se repite para la IA.
- **Espíritus con plazo:** los que daría un enfoque ya hecho (el corralito, el SARS de Taiwán…) se quitan, porque el plazo empezaría en agosto de 2020; excepciones en `TIMED_KEEP`.
- **Líderes:** se muestra el mismo cargo que MD en 2000, salvo que ese presidente no sea del partido que gobierna (Croacia, Chequia, Bulgaria, Letonia, Lituania, Eslovaquia, Mongolia…): ahí va el jefe de Gobierno.
- Si MD tiene a la persona se usan sus datos; los demás están en `NEW`.
- El contador de cada partido queda para que siga un sucesor (`NEXT` corrige las listas sin fechas) y 48 ganadores que MD no tiene están en `SUCCESSORS` (evento `mdr_2020.3`, después del recuento, para quien gobierne de verdad).
- **Elecciones:** `last_election` es la próxima fecha real menos la frecuencia; la campaña empieza ese día y MD cuenta 14 días después.
- La IA sigue `mdr_2020_election_target` (fecha del voto, no de la asunción), que en este inicio reemplaza a la tabla de 2000.
- MD apaga la elección genérica (`generic_election_killswitch`) en 11 países a la espera de un evento de 2000: se borra en BRA, HAI, SAO, SOM, SPR y SIA; AST, BOT, PER, ROM y SIN tienen sistema propio y ahí la IA no recibe nuestra ayuda.
- **Enfoques:** 1113 con `complete_national_focus`; solo se admiten los que no tocan líderes, guerras, eventos ni territorio, y el tesoro se restaura; después se vuelven a poner espíritus y política (no se pudo comprobar qué hace `unlock_national_focus`, que la documentación describe solo como "unlocks a focus").
- AST, FIN, KAZ, KYR, UZB, DPR y LPR no tienen ninguno seguro (AST carga además el árbol del Gobierno de Turnbull, `load_focus_tree` en `STATE`, porque el que le da MD es el de 1996-2007);
- AZE, TAJ, GEO, LBA, BOS, COM y SYR tienen menos de 5. **Recursos:** totales finales por categoría (`RESOURCES`), sin experiencia naval donde no hay costa.
- **Sucesos viejos:** `00_yearly_effects.txt` (copia generada) no agenda los eventos de 2000 en este inicio, salvo los que arman Irán, Eslovenia y Marruecos; la sucesión saudí queda marcada como cumplida.
- **Probado el 23 de diciembre de 2026 (primeros 4 días):** carga sin cerrarse, 0 fallas al empezar y a la hora; sin probar las elecciones ni los sucesores
- **Archivos:** `herramientas/politica_2020.py` (tabla), `politica_2020_gen.py`; generan `mdr_2020_politics.txt` (efectos y triggers) y las historias

## Enfoques pasados de 2020 (24 de diciembre de 2026)

- 3900 enfoques de 75 países sobre hechos anteriores al 17/8/2020 cuentan como pasados, sin recompensa.
- `make_scenario_2020.py` les pone `bypass` y, si tienen condiciones propias, `bypass_if_unavailable = yes` (sin eso el juego no saltea los que piden un líder o una fecha que ya no existe).
- El `bypass` que traía MD se conserva y el inicio de 2000 no cambia.
- En los árboles compartidos (Asia Central, Siria) la condición es por país.
- `AI_OFF`, en el mismo archivo, frena para la IA 8 enfoques de guerra o de cambio de fronteras (Ucrania, Karabaj, Yemen…).
- El generador se detiene si un enfoque no existe, si dos se excluyen, si ya está hecho o si quedan menos de 5 para elegir.
- Las fichas del menú no deben mostrar enfoques de esta tabla.
- **Después de regenerar un árbol propio, correr `make_scenario_2020.py`**: el generador del árbol borra los `bypass`.
- Sin probar en el juego (mirar si sale un aviso por cada uno) **El juego solo saltea un enfoque si sus requisitos previos están hechos o pasados** (guardados del 24 de diciembre: 2352 de 3174 pasaron y ninguno sin su padre; 786 quedaron trabados), así que `CHAIN` suma 715 padres sin fecha.
- Quedan 135 esperando a propósito: su padre no ocurrió, es posterior o quita un espíritu malo vigente (Italia, Corea del Norte, ANPP de Nigeria…).
- Lo que cuelga de una rama que MD oculta con `allow_branch` tampoco se saltea, y no se ve.
- El día 32 el control nombra cada uno que falta.
- **Archivos:** `herramientas/enfoques_pasados_2020.py` (tabla), `cadenas_2020.py` (qué se alcanza y qué padres faltan), `make_scenario_2020.py`, `notas_2020_enfoques.md`

- **31 de diciembre de 2026:** el Reino Unido no tenía ningún enfoque pasado (la nota decía, mal, que su árbol casi no trae hechos con fecha): ahora 46 (Barras, Type 45, Astute, portaaviones, C-17, Apache, F-35, manifiestos de 2001, 2005 y 2010). Noruega pasa de 1 a 13. Son 3958 en 76 países. Sin probar en el juego.

## Espíritus, misiones y avisos de 2020 (23 de diciembre de 2026)

- 360 cambios en 86 países (`herramientas/espiritus_2020.py`, una línea por cambio con su motivo): quita lo vencido, pasa cada cadena de MD a su etapa de 2020 y agrega lo que falta.
- Se detiene si una idea, marca o variable no existe.
- Va en el bloque `2020.8.17`, después de los enfoques y antes de la política.
- Una vez por semana borra la etapa vieja que un enfoque pendiente vuelva a dar.
- También cierra las misiones de MD que arrancaban solas (revolución serbia, EDSA Dos, hangar del Buran…).
- **Calendario de MD:** agenda cada año en enero, así que el primer día se agendan los sucesos de agosto a diciembre de 2020, y los hitos de empresas desde 2000 cuentan como ocurridos (`mdr_2020_md_history`, `mdr_2020_md_calendar`).
- **Sin avisos al empezar:** accesos militares y garantías van en la historia (`diplomacia_2020.py`), porque dados por script el juego muestra una ventana por cada uno; regla general: lo que ya era así en agosto de 2020 va en la historia.
- También los accesos entre los miembros nuevos de la OTAN y sus aliados, la garantía a Kosovo y el enfoque de la Unión Africana de 54 países (`access` y `union` de `facciones_2020.py`): hechos por script abrían un aviso cada uno (visto en el juego).
- Si un enfoque se completa por script, el registro lo marca como `FALLA`.
- La IA no expropia multinacionales los primeros 2 años y después solo si se lleva mal con la sede.
- Diagnóstico `MDR 2020 ESP OK / FALLA / FIN`.
- Sin probar en el juego
- **Archivos:** `espiritus_2020.py` (tabla), `espiritus_2020_gen.py`; generan `mdr_2020_spirits.txt` y `mdr_2020_spirits_on_actions.txt` (no editar a mano); `notas_2020_espiritus.md` (lista por país, la rehace `espiritus_2020_informe.py`)

## Facciones de 2020 (23 de diciembre de 2026)

- Tablas en `herramientas/facciones_2020.py` (las usa `make_scenario_2020.py`).
- **OTAN** con sus 30 miembros (entran BUL, EST, LAT, LIT, ROM, SLO, SLV, ALB, CRO, MNT y FYR), **OTSC** igual que en 2000 y **Eje de la Resistencia** con PER, HEZ, SYR y HAM (sin los hutíes a propósito: su guerra con Arabia Saudita podría arrastrar a Irán).
- Un país solo puede estar en una facción, así que el resto son organizaciones con las ideas de MD: OCS (8), BRICS (5, el sistema lo maneja India), Unión Africana (reemplaza a la OUA; sin Sudán, porque MD expulsa a las juntas), aliados fuera de la OTAN (MD no se la deja a ARG, BRA, PHI, PAK ni SIA por el grupo de su gobierno), OMC, asociados del MERCOSUR, GUAM sin UZB y Liga Árabe sin SYR.
- UE y euro son de `make_2020_economy.py`.
- Los miembros van en la historia (menú) y `mdr_2020_factions` repasa todo al empezar y a la hora: mete, saca y corrige ideas.
- Diagnóstico `MDR 2020 FAC OK / FALLA / FIN`.
- **Retratos:** MD guarda sin usar muchos retratos en `resources/portrait_dump` (Milei, Ramaphosa, Weah…); la tabla `DUMP` de `politica_2020.py` los copia a `gfx/leaders/`.
- Mirar siempre ahí antes de dar un retrato por inexistente.
- Probado el 23 de diciembre de 2026: 0 fallas
- **Archivos:** `facciones_2020.py` genera `mdr_2020_factions.txt`

## Inicio de 2020: investigaciones, agencias y niveles

- Solo con `mdr_start_2020`; corre una vez (`mdr_2020_tech_done`).
- Le suma a los 225 países de 2020 lo que les falta respecto de su historia de 2000: tecnologías por área (tabla `LEVELS`: año militar, año civil y excepciones), doctrinas, 10 diseños de MD, 104 agencias de inteligencia (67 nuevas), corrupción (índice 2020), gasto militar (SIPRI), reclutamiento, oficiales, salud, educación, alfabetización y agencias espaciales (niveles, presupuesto, 7 miembros nuevos de la ESA y 5 cosmódromos).
- El generador comprueba requisitos, excluyentes, DLC y proyectos, y no escribe nada si algo falla.
- `set_technology` no corre `on_research_complete`: los efectos que importan (fertilizantes, tierras raras, uranio, lanzadores de misiles, microchips, refinería) se llaman a mano detrás de `NOT = { has_tech }`, así no se duplican con `mdr_country_init`.
- Tecnologías, doctrinas, diseños y agencias van en el bloque `2020.8.17` de cada historia (entre las marcas `BEGIN/END make_2020_tech.py`, sin tocarlas a mano), porque si las crea un script el juego muestra el aviso; `historia_2020_tech.json` guarda esas líneas para que `make_scenario_2020.py` no las pierda.
- Lo espacial corre el primer día, porque `mdr_space_start` escribe antes los valores de 2000.
- Diagnóstico: `MDR 2020 TEC OK / FALLA / FIN` al empezar y a los 30 días.
- Sin probar en el juego
- **Archivos:** `herramientas/make_2020_tech.py` (tablas) genera el bloque de las historias, `historia_2020_tech.json`, `mdr_2020_tech.txt`, `mdr_2020_intel.txt` y `on_actions/mdr_2020_tech_on_actions.txt` (no editar a mano); pendientes en `herramientas/notas_2020_tech.md`

## Inicio de 2020: economía

- Solo con `mdr_start_2020`; corre una vez desde `mdr_real_economy_start` (marca `mdr_2020_eco_done`).
- `herramientas/make_2020_economy.py` tiene las tablas y un simulador del PIB de MD (`gdp_raw`, copia de `calculate_gdp`), comprobado contra una partida real del 1 de enero de 2000: error mediano 1,4%, 80% de 157 países entre −3% y +8%.
- Orden: población (`add_manpower` por estado), edificios (`set_building_level`, nivel final), yacimientos (`add_resource`), productividad y represas, tablas por país, UE y euro, sanciones, multinacionales, petróleo;
- después la deuda y la calibración de siempre, y al final `mdr_2020_economy_finish`: interés real, impuestos y combustible.
- El factor del PIB se congela el 14 de septiembre de 2020 (en 2000 sigue siendo el 28 de enero).
- PIB del Banco Mundial de 2019 (PPA, dólares de 2021) × 0,859; el golpe del COVID es un espíritu temporal (`mdr_2020_covid_1` y `_2`, 170 y 290 días) que se borra si arranca la pandemia del juego.
- **Interés:** MD cobra 10 puntos por cada 100% de deuda; el modificador dinámico `mdr_2020_credit` lleva cada país a la tasa que pagaba de verdad y se achica un tercio entre marzo de 2022 y diciembre de 2023.
- **Presupuesto:** los impuestos se ajustan hasta acercarse a `TARGET_BALANCE` y lo que no alcanzan lo cierra el modificador `mdr_2020_budget` (exportaciones, gasto civil, defensa, recaudación); se quita la ayuda fija `MICROSTATE_fix` de MD y el subsidio de Groenlandia baja en `00_money_system.txt`.
- **Edificios:** `set_building_level` a un nivel menor deja el edificio en 0: para bajar se usa `remove_building` (`mdr_2020_lv_*`).
- IDH de 2019 en `mdr_hdi_targets_2020` (`make_hdi.py`).
- Resumen por país en `herramientas/datos_economia/informe_2020.txt`.
- Diagnóstico: `MDR 2020 ECO OK / FALLA / MUNDO / FIN` a las 24 horas y a los 35 días.
- Sin probar en el juego **24 de diciembre de 2026, sin probar:** MD cobra y gasta por habitante, así que un país pobre movía de 2 a 5 veces su PIB por año y cualquier cambio lo hundía;
- `mdr_2020_scale` multiplica impuestos y gasto por el mismo factor cuando los impuestos pasan del 53% del PIB (158 países; lo lee `mdr_money_scale_read` desde `00_money_system.txt`; en 2000 vale 1).
- Tiene que ser un factor: los modificadores de MD se suman y no achican los golpes.
- Artsaj ya no le paga 18 mil millones por año a Armenia (`NKR_marz_arm`) ni recibe la ayuda fija;
- el centro naval de Tivat ya no le cuesta nada a Montenegro (era 39% de su PIB; no se quita, porque eso cerraba el juego);
- Corea del Norte raciona el combustible (`mdr_2020_fuel_ration`: se quedaba sin nada a los 75 días y MD le quitaba 25% de impuestos y 50% de estabilidad).
- La IA no elige los enfoques genéricos de precio fijo si cuestan más de 7,7% de su PIB.
- Superávits de SOL y SEY y tesoros de SWI, HKG, TIM, LBA y HLS son excepciones (`RICH` en `revisar_2020.py` y `make_diag_guerras.py`).
- Depósitos de grano y munición del primer día: `mdr_2020_stores`.
- **Archivos:** `make_2020_economy.py` genera `mdr_2020_economy_gen.txt` (no editar a mano); lógica en `mdr_2020_economy.txt`; `mdr_2020_economy_ideas.txt`, `mdr_2020_economy_modifiers.txt`, `events/mdr_2020_economy_events.txt`; datos en `herramientas/datos_economia/`

## Inicio de 2020: lo ya ocurrido

- Solo con `mdr_start_2020`; corre una vez al final de `on_startup` (`mdr_2020_past`, marca `mdr_2020_past_done`), sin ventanas.
- Marca como hechos los sucesos propios anteriores al 17/8/2020 (con regla histórica o dinámica) y deja cada sistema como estaba ese día.
- **MERCOSUR:** preside Uruguay, siguen las leyes con fecha anterior (menos el Consejo de Defensa, muerto con la UNASUR), Venezuela suspendida, Banco del Sur sin fondos.
- **Kremlin:** servicios 71/44, Ejército 63/31, oligarcas 49/25 (lealtad/peso), con Wagner.
- **Tratados:** sin ABM, INF ni JCPOA; Rusia fuera del FACE; Kioto, París, Ottawa y racimo con sus miembros (`mdr_2020_treaties_country`).
- **Clima:** 1,13 °C y contaminación recalculada.
- **Refugiados:** 14 países de origen (Siria, Venezuela, rohinyá, Afganistán, Sudán del Sur…).
- **Deportes:** Tokio espera a julio de 2021; seis sedes más ya adjudicadas (`mdr_sports_mark_2020`).
- **Gas:** dependencia de 2019-2020; Ucrania ya no compra a Rusia.
- **Cansancio de guerra:** 12 en guerra y 45 con conflictos recientes.
- **Envejecimiento**, KFOR y reconocimientos de Kosovo, sanciones secundarias de EE. UU. a Irán, Corea del Norte y Venezuela ya contestadas, y los pasos con fecha de Mongolia, Pakistán, Sudáfrica y Taiwán.
- Diagnóstico `MDR 2020 PAS OK / FALLA / FIN` los días 1, 30 y 140.
- Sin probar en el juego
- **Archivos:** `herramientas/make_2020_past.py` (tablas) genera `mdr_2020_past_gen.txt`; lógica en `mdr_2020_past.txt`; `events/mdr_2020_past_events.txt`; `herramientas/revisar_fechas_2020.py`

## Inicio de 2020: COVID

- La pandemia empieza en curso: unos 180 países con casos, 777 mil muertos en el mundo y los de cada país, cuarentenas por grado y 49 fronteras cerradas que reabren en su fecha (`mdr_covid.3`).
- China, Nueva Zelanda, Taiwán, Vietnam y otros arrancan limpios; 33 tienen su primera ola en la fecha real (`mdr_covid.2`).
- El espíritu `mdr_covid_wave` solo toca estabilidad y salud: el golpe económico es el de `mdr_2020_covid_1/2`.
- **Histórico:** vacunas desde el 14/12/2020, Delta en mayo y Ómicron en diciembre de 2021, final a mediados de 2022.
- **Dinámico:** la misma foto inicial, con vacunas entre 97 y 430 días y gravedad al azar.
- **Original:** sin vacunas propias, la ola dura 210 días.
- **Desactivado:** nada, y se quita también la recesión del COVID.
- Sin probar en el juego
- **Archivos:** `mdr_2020_covid` en `mdr_2020_past.txt`; `common/ideas/mdr_covid_ideas.txt`; trigger `mdr_pan_has_covid`

## Ejército de 2020

- Divisiones, ubicación, depósito, producción y mandos terrestres del inicio de 2020 (`MDR20A_*`), a la escala de MD.
- Países hechos a mano en `ORBAT` e `INV`; el resto, divisiones de MD por el cociente de efectivos 2020/2000 (`REST`).
- Se detiene si algo no existe, si una provincia es ajena o si un frente en guerra se desequilibra más de 25 %.
- Diagnóstico `MDR 2020 EJE OK / FALLA / FIN`.
- Sin probar en el juego `OLD_GUNS`: fusiles de más para TAJ y GUB (la guarnición de Badajshán y una división a medio equipar vaciaban el depósito en la primera hora).
- **Archivos:** `herramientas/ejercito_2020.py` (tablas y generador), `notas_2020_ejercito.md`

## Marina y aviación de 2020

- 2.167 barcos de 92 países con sus nombres y unos 25.100 aviones de 155, en bases propias (la Séptima Flota en Okinawa y el grupo de Rota en Norfolk), 184 diseños nuevos, producción y 52 almirantes.
- Aproximado y de memoria.
- La flota ucraniana de Odesa sigue en `NAVY` de `make_scenario_2020.py`.
- Se detiene si una base es ajena o un diseño pide algo no investigado.
- Diagnóstico `MDR 2020 MAR OK / FALLA / FIN`.
- Sin probar en el juego
- **Archivos:** `herramientas/mar_aire_2020.py` (tablas y generador; `MDR20N_*`, `MDR20V_*`), `notas_2020_mar_aire.md`

## Sucesos desde agosto de 2020 y diplomacia

- 45 sucesos con fecha, de Mali (18/8/2020) al alto el fuego de Gaza (10/10/2025): Karabaj, Kabul, Tigray, golpes africanos, Ucrania 2022, Siria 2024.
- Con la regla histórica la IA hace lo que pasó y un jugador elige; con la dinámica hay 5 decisiones con IA propia.
- Ucrania no tiene final forzado.
- Frentes sirio y afgano quietos entre IA hasta su fecha.
- Al empezar, accesos militares, garantías, 29 acuerdos comerciales, opiniones e influencia.
- Finlandia y Suecia solo entran en la OTAN si pidieron el ingreso tras la invasión (`mdr_nato_date_passed`).
- Diagnóstico `MDR 2020 SUC`.
- Sin probar en el juego
- **Archivos:** `herramientas/make_2020_after.py` genera `mdr_2020_after*` y `mdr_2020_diplomacy.txt`; `notas_2020_sucesos.md`

## Tensión mundial de 2020

- Empieza en 22,7%, con nombre y país causante: Rusia 8,3 (Crimea y Donbás), China 5,2, Irán 3,7, Corea del Norte 3,1 y Turquía 2,4 (`add_named_threat`; en 2000 es 0).
- Cada entrada baja 0,02 por día sola; hasta febrero de 2022 se renueva cada 91 días si cayó de 19%.
- Debajo de 25% a propósito: por encima MD afloja las reglas de guerra de las facciones.
- Cifras a criterio.
- Sin probar en el juego
- **Archivos:** `mdr_2020_tension.txt`, `events/mdr_2020_tension_events.txt`

## Leyes propias de 2020

- Medios y civiles (`MEDIA` y `CIVIL` de `politica_2020.py`, efecto `mdr_2020_laws_country`) y las 6 de Economía y Seguridad (`START_2020` de `make_strategic_laws.py`) se aplican desde `mdr_country_init`, así también las reciben los países que nacen después.
- Una hora después de empezar ya no se tocan, y los recursos solo se corrigen a la IA (marca `mdr_2020_hour`): antes se deshacía lo que el jugador hizo en pausa.
- Sin probar en el juego
- **Archivos:** `mdr_00_core.txt`, `events/mdr_2020_events.txt`
