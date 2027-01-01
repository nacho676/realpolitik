# Sistemas: Militar, equipo y espacio

Al cambiar algo de estos sistemas, anotarlo acá (no en `CLAUDE.md`). Índice en `CLAUDE.md`.

## Munición

- Reserva nacional en miles de cajas, en la barra superior como el combustible.
- La producen las fábricas militares (150 cajas por día cada una) y la guardan (20.000 + 40.000 por fábrica + depósitos).
- Se gasta en combate según las bajas de la semana (25 cajas por baja, con tope de 40 cajas por día cada 1.000 soldados), en maniobras todo el año (0,57 cajas por día cada 1.000 soldados según el gasto militar) y en entrenamiento solo en paz.
- Ocho semanas de gracia al empezar una guerra.
- Sin munición, castigos crecientes de ataque y defensa.
- Compra en el exterior con decisiones;
- la IA compra sola **Solo en el inicio de 2020 (sin probar):** reserva de 41 a 113 días de combate según el PIB por habitante (la mitad más si está en guerra), con tope de 61% del depósito (83% en guerra);
- el entrenamiento gasta como mucho 0,027 del máximo diario, porque la experiencia también llega sin maniobras;
- sin fábricas militares hay compras de rutina en paz (0,031) y talleres y contrabando en guerra (0,13).
- **Archivos:** `mdr_ammo.txt`, `mdr_ammo_decisions.txt`, `topbar.gui`

## Investigaciones propias

- Munición (12, cada 10 años desde 1965), de las que un país arranca con las 3 primeras si ya tiene las armas de infantería de 1965, 1975 o 1985 (`mdr_ammo_tech_start`), Tecnología limpia (10) y Adaptación climática (7), generadas por `herramientas/make_tech_lines.py`.
- Los íconos de munición, tecnología limpia y adaptación son una escena distinta por investigación, en el estilo de los de fertilizantes, y los dibujan `herramientas/make_ammo_icons.py`, `make_clean_icons.py` y `make_adapt_icons.py` (`make_tech_lines.py` ya no los toca).
- Cada investigación tiene efectos propios: están en las listas `*_FX` del generador, y en los fertilizantes y `industry.txt` directamente.
- Genética tardía compensa parte de las pandemias.
- `common/technologies/industry.txt` es una copia de MD con esas mejoras
- **Archivos:** `mdr_ammo_techs.txt`, `mdr_green_techs.txt`, `mdr_pandemic_relief.txt`

## Cansancio de guerra

- De 0 a 30%, caja siempre visible en la barra superior (x = 1135, a la derecha de la experiencia aérea).
- Sube cada semana en guerra con las bajas por millón de habitantes, los estados propios ocupados, la falta de munición o comida y la duración; más en democracias, menos sin elecciones, con medios controlados o con mucho apoyo a la guerra.
- **Bombardeos (30 de diciembre de 2026, sin probar):** cada 1% destruido de fábricas civiles, militares, astilleros y centrales suma 0,047 por semana, tope 1,3, hasta repararlo (`mdr_wex_from_bombs`). La infraestructura no cuenta: la rompe cualquier combate. Solo recorre estados si el país está en guerra y tiene daños.
- En paz baja 0,71% por semana.
- Castiga estabilidad, apoyo a la guerra, moral, organización, reclutamiento y reparaciones (modificador dinámico `mdr_war_exhaustion`); por encima de 15% suma descontento oculto.
- Las 16 guerras que MD arranca en 2000 empiezan con su cansancio (`mdr_war_exhaustion_start`: Sierra Leona 19,3%, Congo 18,2%, Eritrea 17,8%, Afganistán y Angola 17,1%, Sri Lanka 16%, Rusia 7,1%…; los rebeldes algo menos; cualquier otro en guerra 3,3%).
- Los 36 países con guerras en los años 90 arrancan con cansancio de posguerra (Burundi 8,2%, Rwanda 7,2%, Serbia 6,8%, Argelia 6,7%, Irak 5,8%… hasta 0,9%; Latinoamérica entre 0,9% y 3,7%), que en paz baja solo 0,07% por semana durante 5 años (marca `mdr_wex_postwar`).
- Aparte del cansancio "anti-bully" de MD
- **Archivos:** `mdr_war_exhaustion.txt`; modo de mapa `mdr_wex_map_mode`

## Bombardeo de área (31 de diciembre de 2026, sin probar)

- Incursión propia (`common/raids/mdr_raids.txt`), en la categoría de infraestructura de MD: 11 bombarderos estratégicos o 43 tácticos, solo en guerra. Pide el DLC Götterdämmerung, como todas. MD ya trae los ataques de precisión contra fábricas (`production_strike`), energía e infraestructura: no se repiten.
- Muertos por mil habitantes según el resultado: 0,23, 0,61 o 1,17 (de 90 a 23.000). La víctima suma 0,7 de cansancio y las fábricas rotas siguen sumando.
- Cada 183 días como mucho: tensión +1,7, condena de democracias, vecinos y aliados de la víctima, noticia y, si quien bombardea empezó la guerra, la condena de la Asamblea (`mdr_un.6`).
- **IA:** solo con más de 5 de cansancio, casi nunca con elecciones, nunca contra una potencia nuclear ni en guerras del calendario.
- **Archivos:** `mdr_raids.txt`, `mdr_area_bombing.txt`, `mdr_bomb_events.txt`, `interface/mdr_raids.gfx`

## Países rendidos (30 de diciembre de 2026, sin probar)

- Una IA que capituló recibe la idea oculta `mdr_cap_no_calls`: no llama aliados ni se suma a otras guerras. Se quita en la pasada semanal cuando deja de estar rendida o la toma un jugador. Es aparte de `mdr_art5_own_choice`, que maneja la OTAN.
- **Archivos:** `mdr_rally.txt`, `mdr_rally_ideas.txt`

## Militar

- Reservas congeladas por sanciones, crisis de reclutamiento, movilización de reservistas, campañas de reclutamiento, deserción y tribunales militares, heridos que vuelven según la ley de salud de MD (15% a 40%)
- **Archivos:** `mdr_military.txt`, `mdr_military_decisions.txt`

## Armas nucleares

- Reacciones del mundo, embargos, noticia, ánimo del atacado y media cosecha en el estado.
- **Radiación:** cada bomba mata 7,3% del estado (hasta 1,1 millones, `add_manpower` en el estado), suma 37 a la radiación del estado (`mdr_rad`, baja 6% por mes, castiga recursos y construcción) y 4,3 a la mundial (`global.mdr_rad_world`, baja 2% por mes).
- Con la del estado sobre 50 y la mundial sobre 30, el estado sigue perdiendo gente.
- Desde 10, la mundial castiga a todos los países.
- La noticia muestra los muertos del ataque y el total (`global.mdr_nuke_deaths_k`)
- **Archivos:** `mdr_nuclear.txt`, `mdr_radiation.txt`

## Panel nuclear (DEFCON)

- Quitado el 23 de noviembre de 2026 por inútil (era casi decoración).
- Se borraron la ventana, DEFCON, la disuasión, el arsenal real de 2000 y el botón.
- Copias de seguridad en la carpeta temporal de esa sesión; las reacciones a una bomba (`mdr_nuclear.txt`) siguen.
- El 30 de diciembre de 2026 se sacaron los restos de su botón: la franja 55 px más larga, las alertas corridas (`alerts.gui` y `MD_alerts.gui` ya no se copian) y sus generadores (`make_nuclear.py`, `make_nuclear_art.py`). El fondo lo genera `make_topbar.py`
- **Archivos:** `mdr_nuclear.txt`

## Armas nucleares: contador y arsenales (24 de diciembre de 2026)

- En MD un arma nuclear es un misil del depósito (`nuclear_missile_equipment` ICBM, `nuclear_ballistic_missile_equipment` IRBM);
- el contador del juego siempre vale 0. Ventana propia sobre el ícono de radiación de Política, leídas del depósito dentro del propio texto (`mdr_nuke_number`), solo con el menú abierto;
- con los dos tipos muestra siempre la suma, hecha ahí mismo en una sola cuenta y con el texto en el archivo de idioma, como el panel de protestas de MD (con `add_to_temp_variable` salía vacía);
- nada corre por día.
- El diagnóstico anota lo que dice la casilla (`Casilla nuclear`, día 4).
- Sin probar.
- La IA no los compra (`mdr_nukes_market.txt`): los límites de venta del mercado no aceptan el tipo `nuclear_missile`, así que una parte del depósito sigue figurando en venta y un jugador podría comprarla; un país sin la tecnología no recibe el misil (India, 2000: `NIRBM1`).
- La prohibición de Alemania es la marca `GER_no_nuclear` (Tratado Dos más Cuatro).
- Nuestro TNP no prohíbe nada.
- **Quién hace la bomba (30 de diciembre de 2026, sin probar):** MD deja que cualquier potencia de la IA investigue el proyecto, y con el centro aeroespacial libre lo elegían Italia, Alemania o Canadá; nuestra noticia "Nueva potencia nuclear" solo lo contaba. Ahora la IA lo ve únicamente con `mdr_nuke_ai_may`: los nueve de 2000; Irán desde el 8 de mayo de 2018 y sin acuerdo vigente; Arabia Saudita si Irán la termina; Alemania y Tailandia si toman su enfoque nuclear; y Corea del Sur, Japón, Taiwán, Turquía o Egipto si están en guerra con una potencia nuclear y sin aliado nuclear. Un jugador no tiene límites. Archivo: `common/special_projects/projects/nuclear_projects.txt` (copia de MD).
- **Argentina en 2000 (30 de diciembre de 2026, sin probar):** MD ponía Atucha y Embalse en el mapa sin tecnología nuclear. Recibe el proyecto de energía nuclear, `nuclear_technology`, `reactor1` (Magnox, uranio natural), `reactor2` (PWR), igual que Brasil (`EXTRA` de `actualizar_historias.py`; el combustible ya lo daba MD). El mismo fallo tenían ocho países más con centrales en 2000: Bulgaria, Hungría, Lituania, México, Rumania, Sudáfrica, Eslovaquia y Eslovenia, también corregidos. En 2020 no falta ninguno.
- **Ojivas de regalo:** MD también entrega misiles con enfoques, decisiones y eventos (Irak, Argelia, Ucrania, Bielorrusia, Armenia). Todos pasan por `nuclear_grant_allowed`, que ahora pide lo mismo que el proyecto para la IA.
- Arsenales: 2000 en `mdr_nukes_start_2000`, 2020 en `NUKES` de `mar_aire_2020.py`.
- Sin probar
- **Archivos:** `mdr_nukes.txt`, `mdr_nukes_gui.txt`, `mdr_nukes.gui`, `mdr_nukes_loc.txt`

## Nombres de diseño

- MD ya trae nombres reales por país (`<TAG>_<arquetipo>_<N>` en `equipment_l_*`, unos 25 a 37 países por tipo); el resto cae en el genérico ("1975 MBT").
- `herramientas/make_design_names.py` agrega los que faltan en archivos propios (`mdr_design_names_<tanda>_l_*.yml`, español e inglés iguales), omite países que MD ya nombra y valida los tags contra MD; solo localización, sin tocar estadísticas ni cascos de rol.
- Hechas: tanques (MBT, ~29 países), aviones (ataque y caza, ~11), helicópteros (ataque y transporte), SPG, IFV (`medium_tank_flame_equipment`), APC (`..._amphibious_equipment`), AWACS y transporte aéreo, de 5 a 9 países cada uno.
- También destructores de tanque, AA y cohetes (6 países).
- Fuera: infantería (cada arma exige `_desc` propia, sin ella saldría la clave cruda) y barcos (los cascos son modulares `<tipo>_hull_N` sin claves por país; el nombre del diseño lo pone quien lo guarda, y `names_ships` son nombres de buque: no hay mecanismo correcto).
- **Familias (11 de diciembre de 2026):** los textos genéricos ("4th Gen AS", "Train 2075", "SP ART 1965") se pisan por país con `<TAG>_<clave>` (el mismo mecanismo de MD).
- `herramientas/make_design_names_family.py` escribe `mdr_design_names_family_l_*.yml` (~19.000 claves, 189 países) para cazas AS/MR/CV, ataque, CAS, UAV, patrulla, bombarderos, transporte, trenes, SPG/MLRS/SPAA/artillería, tanque ligero, ATGM, MANPADS, APC e IFV, con prefijos por familia (EE. UU., Rusia, China, Japón, India, Corea, Turquía, Israel, Brasil/Latam; resto `<TAG>-<código>`), números inventados y distintos por país;
- no pisa claves que MD ya define.
- Incluye helicópteros de ataque y transporte (`attack_helicopter_N`, `transport_helicopter_N`).
- Quedan sin nombre por país: drones terrestres, C2 y HACS (sin claves por país en MD).
- **Barcos fuera por decisión del usuario (11 de diciembre de 2026).** Infantería y utilitarios ya los nombra MD en ~190 países.
- Sin probar en el juego
- **Archivos:** `herramientas/make_design_names.py`, `herramientas/make_design_names_family.py`, `localisation/*/mdr_design_names_*`

## Cascos base por rol (tanques)

- MD solo muestra en producción el casco del MBT (`medium_tank_chassis_N` con `derived_variant_name`, que el juego convierte solo en casco base sin validar piezas); SPG, SPAA, MLRS, tanque ligero, IFV y APC salían solo al guardar un diseño.
- Ahora los 6 roles medianos están escritos a mano como el MBT: `MD_tank_chassis_roles.txt` (6 arquetipos y 42 cascos, copias del bloque medio de nuestro `MD_tank_chassis.txt`, cada uno con `derived_variant_name = medium_tank_<rol>_equipment_N`) y nuestra copia de `MD_x_tank_chassis.txt` sin esas 6 entradas de `duplicate_archetypes`.
- **Probado el 3 de diciembre de 2026: los 6 cascos salen en producción como casco base, sin piezas.** Se carga antes de `MD_x_tank_chassis.txt` (que tiene equipos viejos con esos arquetipos): si va después, error "Malformed token" y crash.
- Los íconos del casco se llaman `GFX_<casco>_<N>_medium`; MD solo trae APC y SPG, el resto (`interface/zz_mdr_tank_role_icons.gfx`) reusa texturas de MD (REC, IFV, BM-21/9A52, ZSU/2K22/Pantsir).
- Las unidades piden el arquetipo (`medium_tank_destroyer_chassis = 24`), que no cambió de nombre.
- Si falla, volver a poner la copia de MD de `MD_x_tank_chassis.txt` y borrar `MD_tank_chassis_roles.txt`.
- Respaldo: los diseños guardados de `mdr_tank_role_designs` (`mdr_tank_designs.txt`, generador `make_tank_role_designs.py`, con motor, estación y munición porque un diseño guardado siempre se valida) quedan apagados en `on_actions` y `mdr_country_init`.
- El botón de desplegar roles del diseñador (`tank_designer_view.gui`) está fuera de pantalla.
- Un `derived_variant_name` dentro de `for_each` lo rechaza el motor
- **Archivos:** `herramientas/make_tank_role_chassis.py` (**correrlo después de cada actualización de MD**, con las copias de `MD_tank_chassis.txt` y `MD_x_tank_chassis.txt` ya al día)

## Cascos base por rol (helicópteros de transporte)

- Los helicópteros de ataque son `heavy_tank_chassis_N` (casco base propio de MD); los de transporte eran un `duplicate_archetypes` (`heavy_tank_amphibious_chassis`) sin casco base explícito y no salían en producción.
- Igual que en tanques: `MD_tank_chassis_heli_roles.txt` (arquetipo y 8 cascos, copias del bloque pesado de nuestro `MD_tank_chassis.txt`, con `derived_variant_name = heavy_tank_amphibious_equipment_N`; nombres de casco iguales a los de MD, que usan las plantillas de IA) y nuestra `MD_x_tank_chassis.txt` sin esa entrada.
- Pools gráficos en `gfx/interface/equipmentdesigner/graphic_db/zz_mdr_heli_hulls.txt`.
- Íconos de producción del casco (`picture` + `interface/zz_mdr_heli_role_icons.gfx`, texturas de los transportes de MD).
- **Restricción por rol (11 de diciembre de 2026, sin probar):** el selector de ranura lista categorías, y las categorías salen de la unión de la ranura del casco y de los módulos de chasis, así que `forbid_equipment_type` no las oculta.
- Ahora las capas de layout ya no las agrega el chasis: el generador parchea nuestra copia de `modules/MD_helicopter_modules.txt` (correrlo DESPUÉS de `make_rare_earth_costs.py`) para que los chasis ligero y mediano no traigan `helicopter_body_layout`, y cada casco lo lista en su propia ranura: ataque (`MD_tank_chassis.txt`, arquetipo y cascos 1 a 7) `light_gunship_layout` y `gunship_layout`;
- transporte `transport_layout`, `gunship_transport_layout` y `heavy_transport_layout` (las plantillas de IA de MD usan `gunship_transport_layout` en transporte).
- Costo: el chasis ligero de ataque ya no se limita a la capa ligera.
- `gunship_layout` y `light_gunship_layout` además llevan `forbid_equipment_type = { amphibious }`.
- Planos del diseñador: MD no tiene ventana para el transporte ruso (`tank_chassis_heavy_tank_amphibious_sov.gui`; sin ella el motor cae a un tanque): copia de la del ataque con el nombre que falta, y la de Japón corregida (`..._jap.gui`).
- Las pools gráficas solo van con el nombre `heavy_tank_amphibious_chassis_N` (las `_equipment_N` daban `Unknown equipment type` en `error.log`).
- **Ranuras de motor, blindaje, nariz y mástil (11 de diciembre de 2026):** el casco de transporte las lista en sus propias ranuras (`TRANSPORT_CORE`, las mismas categorías del chasis mediano), porque salían vacías al sacar los layouts del chasis; el de ataque conserva el comportamiento de MD.
- Estadísticas, investigación y costos no cambian.
- **Correr `make_heli_role_chassis.py` después de `make_tank_role_chassis.py`** (este último vuelve a escribir `MD_x_tank_chassis.txt`).
- Sin probar en el juego; si falla, borrar el archivo de roles y volver a correr solo el generador de tanques
- **Archivos:** `herramientas/make_heli_role_chassis.py`

## Motores de helicóptero y drones (30 de diciembre de 2026, sin probar)

- Pedido de un jugador: que los helicópteros y drones sigan sirviendo en partidas largas.
- **Motores:** `patch_engines` de `make_heli_role_chassis.py` sube la velocidad de todos (turbina, pistón, coaxial, doble y basculante) 2,4% acumulado por generación, y deja el pistón en -0,13 de fiabilidad (MD: -0,2). Calcula desde el archivo de MD, así que se puede correr de nuevo. Afecta igual a ataque y transporte (comparten motores). En la interfaz no existe "empuje" para helicópteros.
- **Drones:** `herramientas/make_drone_supply.py` copia `infantry.txt` de MD y agrega `supply_consumption_factor` -0,013 / -0,017 / -0,023 a las investigaciones de drones de 2005, 2025 y 2045. La de 2025 pide el proyecto especial de dron de reconocimiento, y la de 2045 viene después.
- Sin DLC No Step Back los helicópteros usan los equipos fijos de `MD_x_tank_chassis.txt`, que no cambian.
- La IA no necesita nada: ya investiga y usa los tres motores (turbina, pistón, coaxial) y los drones.

## Cascos base por rol (aviones grandes)

- Igual que los tanques, para AWACS, transporte y patrulla marítima (`large_plane_awacs_airframe`, `_air_transport_`, `_maritime_patrol_`; 3 arquetipos y 21 cascos copiados del `large_plane_airframe` de nuestro `MD_plane_airframes.txt`, cada uno con `derived_variant_name = large_plane_<rol>_equipment_N`).
- Archivo `MD_plane_airframes_roles.txt` (carga antes de `MD_x_plane_airframes.txt`, que es copia de MD sin esas 3 entradas).
- **5 de diciembre de 2026 (probado: la X roja del Tu-160 volvió al restringir ranuras auxiliares):** el tipo del diseño sale solo de la ranura principal (`type_override`), así que solo esa se bloquea por rol;
- las ranuras de cañón, auxiliares y especiales conservan las categorías de MD (`restore_slots` en el generador), porque los diseños premade de MD (Tu-160 con puntos duros CAS, Tu-142 con bodega de bombas) los usan.
- Los íconos de producción de artillería usan SPG1 a SPG5 (los ART eran cañones remolcados).
- **Gunship quitado (5 de diciembre de 2026):** no hay casco de cañonera; el casco grande genérico es el bombardero estratégico y conserva sus piezas de gunship (`plane_gunship_modules` en la ranura principal; solo pierde las de AWACS, transporte y patrulla).
- Sin probar.
- CAS chico y mediano, cazas e interceptores no se tocan.
- Cada rol solo acepta su módulo en la ranura principal (AWACS: `plane_awacs_module`; transporte: `plane_heavy_modules`; patrulla: `plane_heavy_nav_weapons`) y el casco grande genérico (bombardero/gunship, en nuestra copia de `MD_plane_airframes.txt`) ya no los acepta.
- Las 6 tecnologías `gen_N_large` (copia de `BBA_aircraft.txt`) habilitan los cascos de rol; sin eso no aparecían.
- **4 de diciembre de 2026:** los cascos hijos tienen sus propias ranuras (no heredan las del arquetipo), así que la restricción de módulos va en todos: ranura principal, de cañón y auxiliares solo con la categoría propia (los módulos con `add_equipment_type` cambian el tipo del diseño desde cualquier ranura), y sin `plane_recon_tgp_systems` en carga y patrulla.
- Las pools de `graphic_db` (íconos y modelos 3D) y los textos (`mdr_plane_roles_l_*.yml`) también existen para el casco derivado `large_plane_<rol>_equipment_N` (sin eso la producción repetía el ícono del bombardero y el diseñador mostraba la clave cruda).
- Los nombres reales por país (A-50M, Il-76…) son de MD (`<TAG>_large_plane_*_airframe_N`).
- Tanques: las pools de cada casco de rol se repiten con `weight = 50` bajo el nombre del casco para el tooltip de investigación (2D/3D); sin probar.
- Sin probar en el juego.
- Si falla: volver a las copias de MD de `MD_x_plane_airframes.txt`, `MD_plane_airframes.txt` (sin cambio de ranura) y `BBA_aircraft.txt`, y borrar el archivo de roles.
- El tooltip de investigación de los cascos de tanque salía con el modelo del MBT en todos (el diseñador sí los muestra bien): `make_tank_role_chassis.py` copia las entradas de `graphic_db` de MD de cada casco también bajo el nombre del casco derivado (`medium_tank_<rol>_equipment_N`) y del arquetipo (`gfx/interface/equipmentdesigner/graphic_db/zz_mdr_role_hulls.txt`);
- sin probar.
- Cada casco lleva `picture` propio (`GFX_<casco>_medium`), porque el tooltip de investigación dibuja esa imagen (en los tanques también: antes salía el MBT)
- **Archivos:** `herramientas/make_plane_role_chassis.py` (**correrlo después de cada actualización de MD**)

## Venta de barcos

- Clic derecho en un país → Vender barcos abre una ventana propia de 1200 × 740 (estilo del menú espacial) con encabezado de vendedor y comprador (banderas y nombres reales) y cinco pestañas (una sola ventana que se arrastra;
- cada elemento se oculta según la pestaña): **Transferir/Vender** (tipo, año del casco, cantidad), **Venta en lote** (varios tipos a la vez, 71% del valor), **Vender y reacondicionar** (un barco tuyo se reconstruye con un diseño de exportación: 39% del tiempo, 41% del costo), **Construir barco** (casco investigado, plano con sus ranuras reales y 4 diseños listos por función con los íconos de sus módulos, de `herramientas/ship_presets.py`, que se crean solos al entregar, o "Export 1" a "Export 12" hechos en el diseñador de MD;
- se entrega con `create_ship` y `creator = ROOT`;
- plazo según astilleros y −3,1% de producción de astilleros por pedido) y **Contratos** (avance y cancelación).
- Columna de operaciones en curso.
- Precio, regalo y probabilidad de aceptar. **Un solo botón, "Enviar oferta", dentro de la ventana (31 de diciembre de 2026, sin probar):** la oferta llega al otro país un día después (venta `mdr_ship_sale.2`, compra `.3`), la IA acepta con la probabilidad mostrada (pasos de 5%) y el resultado vuelve al que la mandó como evento (`.5` a `.8`), que es donde se ejecuta, con él como `ROOT`. Oferta congelada (`mdr_sale_p_*`, `mdr_buy_p_*`), una por tipo a la vez, 30 días de espera si rechaza. Las acciones diplomáticas "Enviar oferta" se quitaron: el motor solo acepta con puntaje mayor que 0, así que con 52% o menos rechazaban siempre.
- La IA vende a amigos y te ofrece comprar.
- **Sin puerto no hay trato (30 de diciembre de 2026, sin probar):** la oferta de la IA (`mdr_ship_sale.1`) no miraba si el comprador tenía mar y Hungría pedía barcos. Ahora exige `mdr_sale_has_port`, que además pide un estado costero (MD pone una base naval en Badajshán), y que el jugador tenga corbetas, fragatas o destructores. Un pedido en curso se cancela con devolución si el comprador se queda sin puerto.
- **Puerto = salida al océano (1 de enero de 2027, sin probar):** `mdr_sale_has_port` no cuenta los puertos en agua cerrada (el Caspio y el mar falso de MD en Badajshán, que dejaba a Afganistán comprar barcos). La lista sale del mapa: `herramientas/puertos_oceano.py` escribe `mdr_sea_triggers.txt`; correrlo si cambia el mapa o se actualiza MD. Afganistán, Kazajistán, Turkmenistán y Azerbaiyán no pueden comprar ni vender; la acción diplomática y las ventanas miran el puerto de los dos países.
- **Compra de barcos (5 de diciembre de 2026, sin probar en el juego):** segundo botón "Comprar barcos" debajo de "Vender barcos" (`mdr_buy_ship`);
- abre la misma ventana en el modo 5 (`mdr_sale_buying = 1`, una sola pestaña "Comprar de su flota"): tipo, año del casco y cantidad salen de lo que el vendedor tiene de verdad (el cálculo de venta corre en el vendedor con las elecciones del comprador y copia el resultado; `mdr_ship_buy.txt`), precio de 10% a 300% y probabilidad del vendedor.
- Se manda con el mismo botón de la ventana (`mdr_buy_send_offer`); contesta el vendedor, humano o IA.
- El vendedor se queda con 3 barcos como mínimo; 30 días de espera si rechaza (`mdr_buy_cd@`).
- No se puede elegir un barco por nombre: el motor escoge cuál sale.
- Contexto completo en VENTA_BARCOS.md
- **Archivos:** `mdr_ship_sale.txt`, `mdr_ship_buy.txt`, `mdr_ship_sale_actions.txt`, `herramientas/make_ship_sale.py` y `ship_data.py` (tablas, ventana y textos)

## Generales capturados

- Generales reales de otros países.
- Caen al tomar capitales o estados grandes, al derrotar su división, al capitular y al anexar (tope según el tamaño del ejército).
- Presos hasta el final de la guerra en un menú propio: lista a la izquierda, ficha con retrato, habilidades y rasgos, y barras de resistencia y cooperación con 6 operaciones que tardan días.
- Usar pide 60% de cooperación y juicio público 30% o menos de resistencia; también ejecutar y exiliar.
- Paz blanca o derrota: vuelven a su país.
- Retratos: `mdr_pow_read_face` (`mdr_prisoners_faces.txt`, generado) prueba solo los ids de la etiqueta del país de origen (unos 6 por captura, antes hasta 1.085) porque `is_character` escribe una línea en `error.log` por cada id que aún no existe;
- sin cero garantizado, y si la etiqueta no coincide con el prefijo del id sale el retrato genérico
- **Archivos:** `mdr_prisoners.txt`, `herramientas/make_prisoners.pl` (ranuras y menú)

## Límites de stock de la IA (21 de diciembre de 2026)

- Con mucho equipo en depósito la IA produce menos (`equipment_variant_production_factor` -63), con un tope para ejércitos chicos y otro para grandes, nunca en guerra.
- Sin probar
- **Archivos:** `mdr_stockpile_ai.txt`

## Pensiones de veteranos

- Los heridos que vuelven (`mdr_vet_k`, miles; baja 1,7% por mes en paz) y el cansancio de guerra (0,33% por punto) suben el gasto de Bienestar de MD con el modificador dinámico `mdr_veteran_pensions` (tope +27%), con línea en el tooltip.
- Sin probar
- **Archivos:** `mdr_veterans.txt` (mensual, tras `mdr_wounded_monthly`)

## Excedentes militares (22 de diciembre de 2026)

- Vender fusiles, vehículos, misiles antitanque o tanques del depósito a milicias (`non_state_actor` de MD), bandos de guerra civil, Estados en guerra inestables o sancionados (`mdr_tr_is_buyer`).
- `send_equipment` saca el equipo y lo entrega.
- Respeta la ley de exportación de armas; lo que la ley no permite exige un intermediario.
- Cada envío suma sospecha (`mdr_tr_heat`), que se sortea contra la ley de medios: escándalo (`mdr_scandals`), y con más de 57, embargo por 2 años.
- Eventos que vuelven años después (el fusil que volvió, el cuaderno del coronel).
- Los rebeldes pueden encargar en el mercado gris.
- La IA vende si es corrupta, está sin plata o no tiene elecciones; nunca si es de la OTAN.
- Sin probar
- **Archivos:** `herramientas/make_arms_traffic.py` genera `mdr_traffic*`

## MIO nacionales

- 24 empresas de segundo nivel (Aselsan, Baykar, BMC, LIG Nex1, Elbit, Bombardier, Paramount, EDGE, SAMI, ST Aerospace, Nammo, CSG…) en países donde MD ya tiene a los fabricantes principales pero no estas categorías.
- Archivo propio, sin reemplazar ninguno de MD, con `include = generic_*` (países sin árbol propio de MD).
- El catálogo genérico de MD ya tiene 23 empresas y no se toca (sumar una exigiría reemplazar 5 o 6 archivos de MD).
- Íconos de reemplazo de MD hasta tener arte propio (`gfx/interface/ideas/mdr_mio/<TAG>_<token>.dds`, el generador los detecta)
- **Archivos:** `common/military_industrial_organization/organizations/mdr_organizations.txt` (generado), `herramientas/make_mio_nacionales.py`

## Antiterrorismo automático

- Sexta página (Contraterror) de los Ajustes de automatización de MD, junto a la de espacio (los seis botones de página miden 106 px, `PAGE_W` y `PAGE_STEP` de `space_auto.py`, que también corre `ct_auto.py` desde `write_all`).
- Cada semana, con el interruptor maestro y solo para jugadores, elige una organización (mayor amenaza, rotar o la del menú) y usa **los efectos `ct_ai_*` de MD** (`00_ct_ai_effects.txt`: recolectar, explotar, infiltrar, arrestar, confiscar, analistas, gasto), así costos, eventos y fórmulas son los de los botones;
- solo la seguridad interna es copia propia (la IA no la tiene).
- Límites editables: reserva de poder político, acciones por semana, amenaza mínima, umbrales de explotar, infiltrar y arrestar, riesgo máximo de protesta, defensa objetivo del gasto y de la seguridad interna.
- Casilla "esperar si hay protestas" (ideas `CT_internet_monitoring` y `CT_protesting_arrests`).
- Internacional: entrenamiento y asesores a miembros de la facción cada 60 días (dispara `MD_terror.11` y `.13` directo), y drones (apagado por defecto).
- Guarda y restaura `selected_org` del menú.
- Sin probar en el juego; si MD cambia `00_ct_ai_effects.txt`, revisar.
- Flags `mdr_ct_auto_*`
- **Archivos:** `mdr_ct_auto.txt`, `mdr_ct_auto_gui.txt`, `mdr_ct_auto.gui`, `herramientas/ct_auto.py`

## Artículo 5 de la OTAN (24 de diciembre de 2026)

- MD metía a todos los miembros en la guerra en el acto, fuera donde fuera.
- Ahora solo cuenta la zona del tratado (Europa, Norteamérica, Turquía, Canarias y Madeira; `mdr_art5_zone_state`): vale si el agresor tiene ahí su capital, si limita ahí con el atacado (o es Cuba), o cuando cae un estado de la zona en una guerra que empezó afuera.
- Cada miembro recibe un evento: entrar, armas y dinero, sanciones o condena.
- La IA pesa cercanía, relación, cansancio de guerra, apoyo a la guerra y otras guerras: entra la mayoría.
- Fuera de la zona (Malvinas) la IA nunca entra; puede sancionar o mandar armas.
- Una guerra que empieza un miembro no llama a nadie.
- No corre por día.
- La OTSC solo responde a ataques (ver "Facciones realistas" en `internacional.md`).
- No depende del DLC "No Compromise, No Surrender": frena la idea oculta `mdr_art5_own_choice`, no la regla `call_to_war_rule_never` de MD. Probado solo con el DLC.
- En las dos partidas.
- Sin probar en el juego
- **Archivos:** `herramientas/make_nato_call.py` genera `mdr_art5*`; `MD_NATO_on_actions.txt` (copia, la hace `actualizar_decisiones.py`)

## Programa espacial

- Etapas 1 a 3. Objetivos, proyectos con cola, misiones que pueden fallar, sede y personal, sector privado con 21 empresas reales (una por servicio), basura orbital, IA limitada, sistema solar, y colonias con módulos y rutas de carga (todo en tablas de `herramientas/space_program.py`).
- Pestaña propia con 76 tecnologías hasta 2075 (la columna Viajes espaciales abre los destinos;
- sus íconos son arte de ChatGPT cortado con `herramientas/espacio_desde_png.py` desde `herramientas/space_png/A,B,C.png`;
- `make_space_tech_icons.py` ya no los escribe (`PNG_DONE`), y `make_space.py` solo comprueba que estén), cuatro niveles de inicio en 2000, crear la agencia desde el menú, con nombre e insignia en una ventana igual a la de la agencia de inteligencia (el nombre se escribe con el teclado físico mediante atajos de botones fuera de pantalla: una ventana de mod no puede leer un campo de texto), edificio `mdr_spaceport` (cosmódromo, con las bases reales de 2000 en la provincia de la base cuando MD tiene ciudad cerca;
- modelo del silo ×1,37;
- sin ícono en el mapa, solo el modelo 3D;
- `rocket_site` de MD es para misiles), presupuesto de 0 a 5% del PBI en pasos de 0,01% (valores reales de 2000) (por encima de 1% rinde 35%), nombres reales de agencias y un menú propio con 9 páginas (Finanzas con gráfico de gasto de 5 años y contratos privados), con los gráficos de MD e iconos propios (`herramientas/make_space_icons.py`), que se abre desde una pestaña dentro de su Programa Espacial;
- Los satélites de MD no se tocan.
- El menú abre centrado y se arrastra.
- **Modo automático** como quinta página del menú Ajustes de automatización de MD (`herramientas/space_auto.py`).
- **Colonias** (Luna, Marte, Venus, Mercurio, asteroides, Calisto y Titán) en una ventana con el plano y las casillas de la estación antártica de MD, con colores, costos, luz solar y módulos propios de cada lugar: se elige casilla, módulo con flechas y "Enviar a construir" (`herramientas/space_colony.py`)
- **Archivos:** `mdr_space.txt`, `mdr_space_gui.txt`, `herramientas/make_space.py`, `make_space_gui.py`, `make_space_icons.py`, `make_space_tech_icons.py`

## Plan "All" de satélites

- Plan nuevo (9, entre Balanced y Custom) de la Program Automation de MD (pestaña Satélites de Ajustes de automatización y pantalla de lanzamiento).
- MD ya lanza solo cada semana con la automatización encendida; los planes que trae son una sola carga de 4 casillas y, si el cohete no alcanza, descartan la más pesada, así COMSAT y SPYSAT no se producían nunca con un cohete flojo.
- "All" ordena a la vez todos los tipos con tecnología y espacio en órbita, y vuela de a una familia por vuelo (la siguiente con existencias para un vuelo completo).
- Parche reaplicable sobre una copia de `00_space_automation_effects.txt` En el inicio de 2020 la IA compromete como mucho 1,3% de su PIB en satélites (precio fijo de MD).
- **Archivos:** `herramientas/space_auto_all.py`, `mdr_space_auto_all_loc.txt`
