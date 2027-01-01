# Sistemas: Economía y comercio

Al cambiar algo de estos sistemas, anotarlo acá (no en `CLAUDE.md`). Índice en `CLAUDE.md`.

## Comida

- Granos en miles de toneladas: producción menos consumo más importaciones menos exportaciones, con depósitos.
- Mercado mundial con precio que sube y baja.
- Hambre si falta.
- **Comercio (21 de diciembre de 2026):** el consumo se registra como costo de recurso (`mdr_wheat_demand_modifier`, `mdr_wheat_demand` en `mdr_wheat.txt`) para que la IA y la importación automática compren granos;
- el faltante tiene tope de 1,36 unidades por fábrica civil (unas 17% de las fábricas) y el resto lo cubre el mercado en dinero.
- Ingresos de los 3 recursos nuevos (uranio, granos, tierras raras): dentro de `calculate_resource_sale_rate` de MD (`00_money_system.txt`), sobre lo ofrecido al mercado como los 8 de MD, y visibles en el panel de Economía.
- Sin probar en el juego **Solo en el inicio de 2020 (sin probar):** el mercado vende según lo que faltará la semana siguiente (países con menos de 2,3 semanas de faltante guardado) y no según lo pedido la anterior;
- `mdr_food_access` deja a HOU, NUS, YEM, SOM, PUN y AIA sin 7% a 17% de lo que importan, hasta que haya paz después de junio de 2023.
- **Archivos:** `mdr_food.txt`, `mdr_wheat.txt`, `mdr_food_ai.txt`

## Tierras de cultivo

- Edificio que da 10 granos por nivel como recurso del estado (lo multiplican infraestructura, suelo y clima; cada fertilizante suma +1 fijo).
- Solo en estados con suelo cultivable.
- Niveles iniciales de la FAO de 2000
- **Archivos:** `mdr_cropland*.txt`, `mdr_fertilizers.txt`

## Uranio

- Noveno recurso.
- Lo consumen las plantas de enriquecimiento de MD (2 cada una; sin él cae el combustible nuclear) y las líneas de ICBM e IRBM nucleares (1 por fábrica).
- Minas en cualquier estado; cada nivel cuesta más que el anterior.
- Mercado y precio propios, panel junto al almacenamiento.
- Los íconos de sus 5 investigaciones son escenas en volumen como los de munición (usan las funciones de `make_ammo_icons.py`) y los dibuja `herramientas/make_uranium_icons.py`
- **Archivos:** `mdr_uranium.txt`, `mdr_uranium_ai.txt`

## Tierras raras

- Undécimo recurso.
- Lo consumen las plantas de microchips (1 cada una) y, por fábrica, MANPADS y ATGM de infantería (solo los modelos de 2025 en adelante, o sea nada antes de 2015;
- el costo va en cada variante por año, no en el bloque base, porque las variantes tienen su propio `resources`), y módulos electrónicos de tanques, aviones, helicópteros y barcos (solo las generaciones altas: radares y sonares navales desde la 4.ª, control de tiro digital, radares antiaéreos desde la 5.ª, aviónica desde la 4.ª, motores eléctricos desde la 2.ª, defensa activa, láser, riel y ATGM;
- las bajas no gastan, 83 módulos en total;
- el primer ATGM de tanque y de vehículo tampoco gasta) (`herramientas/make_rare_earth_costs.py`).
- Complejos (6 por nivel, hasta 20) en cualquier estado; cada nivel cuesta más que el anterior.
- Historia: cuotas chinas 2010, Mountain Pass, Mount Weld.
- **Oferta y demanda (24 de diciembre de 2026, simulado con guardados, sin probar):** en 2000 el mundo produce unas 550 al día (73 niveles) y gasta de 170 a 280;
- las 118 minas agregadas el 4 de diciembre para que no faltara en 2024 abrían todas en 2000 (1.430) y ahora abren en tres tandas (`mdr_rare_earths_wave_1` a `_3`: 2008, 2014 y 2019; en el inicio de 2020 están todas).
- El juego resta de lo producido y de lo consumido lo que usan las plantas de microchips (`mdr_rare_earths_world_market` lo repone): por eso, y porque la proporción normal se medía el primer día con las líneas vacías, el precio subía a 4 u 8 (en 2020, a 3,5).
- Ahora es fija: 0,51 en 2000 y 0,3 en 2020 (`mdr_ree_ratio_start`).
- China tiene 58% (la realidad es 80 a 87%) y los demás le compran.
- Cascos nuevos (copias de `MD_tank_chassis.txt`, `MD_mtg_ships.txt` y `MD_plane_airframes.txt`), por fábrica y según el año del casco: antes de 2015 no gastan, de 2015 a 2054 gastan 1 y desde 2055 gastan 2 (tanques: de 2015 en adelante 1; aviones: el fuselaje de 1985 es gratis, así que se paga desde 2015; el 3 de diciembre de 2026 se movió el inicio de 2005 a 2015 en barcos y MANPADS/ATGM).
- Así el mundo de 2000 gasta poco (2 de diciembre de 2026, segundo recorte: casco de 1990 y 1995, fuselaje de 1985 y chasis de 1995 en 0).
- Rebalanceo del 2 de diciembre de 2026 (pedido de los admins: el cuello de botella era demasiado cerrado) con tope de 2 por casco.
- Las unas 340 de gasto al empezar son de antes del rebalanceo y hoy deben ser menos (sin remedir).
- Los roles del chasis medio (SPG, IFV, APC…) y de los aviones heredan lo mismo; helicópteros y mechs no.
- Misiles (balísticos, nucleares, de crucero, hipersónicos y tierra-aire, copias de `MD_ballistic_missiles.txt`, `MD_nuclear_missiles.txt`, `MD_guided_missiles.txt` y `MD_sam_missile.txt`): todos gastan 1 por fábrica.
- **Rama de investigación (3 de diciembre de 2026):** 24 tecnologías en la pestaña Industria, columnas 20,3 (principal) y 22,3 (reciclaje), más la línea de uranio en 25,6, entre Producción de compuestos y Genética (la brecha se hizo sumando 5 a `@row8`…`@row18` de `industry.txt` y moviendo nuestras ramas: uranio 25,6 (línea aparte, pegada a la de reciclaje), limpia 52, adaptación 54, fertilizantes 31, y `@row8`…`@row18` otra vez +1; títulos de `countrytechtreeview.gui` +360 px). 12 filas (la de 1990 se quitó, queda el hueco): 1985, 1995 y cada 5 años hasta 2015 y cada 10 hasta 2075.
- Título "Minerales críticos".
- La primera (`mdr_rare_main_1`) exige el proyecto especial `sp_mdr_rare_earth_labs` (Laboratorios de tierras raras, como el de microchips, en `common/special_projects/projects/mdr_projects.txt`) y desbloquea el Complejo de tierras raras (`enable_building`);
- las demás suman +1 tierra rara por nivel en seco, sin porcentajes (`mdr_rare_tech_bonus`; números enteros porque el tooltip redondea y mostraba 0 con 0,43);
- la línea de reciclaje suma +1 de acero (impares) o de aluminio (pares) por nivel de planta de reciclaje (`mdr_rare_recycle_steel` y `_aluminium`).
- Las columnas son 20,3 y 22,3 (decimales para centrar; si el juego no los acepta, volver a 20 y 22 en `make_rare_techs.py`) El proyecto especial de los países que ya tienen yacimientos se completa en su historia (`history/countries/`, 20 copias de MD que genera `herramientas/actualizar_historias.py`: un script no puede completar un proyecto sin mostrar el aviso; **correrlo después de cada actualización de MD**), como hace MD con microchips.
- La tecnología la da el script sin aviso (`mdr_rare_grant_tech`, ya puesto en inicio, históricos y Mongolia); la IA solo construye con la tecnología.
- Generador `herramientas/make_rare_techs.py`.
- El uranio funciona igual: su primera tecnología exige el proyecto `sp_mdr_uranium_labs` y desbloquea la Mina de uranio (`enable_building`);
- los países que ya tienen minas al empezar tienen el proyecto completado en su historia y reciben la tecnología (`mdr_uranium_grant_tech`, `mdr_uranium_grant_country`, respaldo semanal en `mdr_uranium_weekly`; el +1 de la primera tecnología se aplica una sola vez con la marca `mdr_uranium_t1_bonus`);
- la IA solo construye minas con la tecnología.
- **Niveles por estado:** `enable_building` con `level` es el máximo por estado que permite la tecnología (como en microchips): la primera de tierras raras da 10 y cada una de las siguientes +1 hasta 20 (tope del edificio); la primera de uranio da 6 y cada una de las otras cuatro +1 hasta 10.
- Sin `level`, el máximo por estado es 1. Los yacimientos iniciales se reparten en varios estados para no superar ese máximo sin dar tecnologías de más (Mongolia Interior 10 y Gansu 5; Saskatchewan 6 y Ontario 4).
- **Energía:** modificadores propios `mdr_energy_use_rare_complex`, `_recycling` y `_uranium_mine` (+8%, +8% y +15% por tecnología, se ven en el tooltip) que `mdr_buildings_weekly` convierte en energía (0,11, 0,09 y 0,03 GW por nivel).
- Los años 2035, 2055 y 2080 son de las tecnologías de uranio 3, 4 y 5 (no de tierras raras).
- Una línea sin raíz en `countrytechtreeview.gui` (gridbox) no se dibuja: cada línea nueva necesita el suyo (`mdr_uranium_tech_1_tree`).
- Íconos: el primero es arte real (PNG de ChatGPT a DDS 64×64); el resto son genéricos de MD provisorios.
- Con la regla de diagnóstico, la primera semana escribe en `game.log` la oferta y la demanda mundial (`MDR REE start`)
- **Archivos:** `mdr_rare_earths*.txt`, `mdr_rare_earths_ai.txt`

## Edificios nuevos

- Ver la tabla de edificios
- **Archivos:** `mdr_buildings.txt` (definición y cuentas)

## Economía

- Situación de 2000, fondo de estabilización (rinde 3% al año), subsidios a los combustibles, control de capitales, congelamiento de precios, subsidios industriales, auge y crisis del petróleo (enfermedad holandesa).
- **PIB y deuda reales de 2000:** PIB del Banco Mundial (PPA) en la escala de MD (×0,859, medida contra sus PIB per cápita iniciales) mediante un factor fijo por país sobre `gdp_total` (`mdr_gdp_calibrate`, que se mide las primeras 4 semanas y queda fijo; tope 0,37 a 2,71), así el crecimiento de MD sigue igual;
- deuda pública con la proporción del FMI de 2000 sobre ese PIB.
- El tesoro de MD ya era real (reservas de 2000 ×1,46) y no se toca.
- El gráfico del PIB de MD se repara solo cada día si quedó en 0 (`mdr_gdp_graph_heal`). 180 países con PIB y 165 con deuda; sin datos, queda lo de MD.
- Datos en `herramientas/datos_economia/`, generador `herramientas/make_real_economy.py`
- **Archivos:** `mdr_economy.txt`, `mdr_economic_policy_*.txt`, `mdr_real_economy.txt`

## Balance semanal (1 de enero de 2027, sin probar en el juego)

- Un jugador informó balance positivo y pérdidas cada semana desde 2005: Kioto (desde el 16 de febrero de 2005), París, el fondo de estabilización, los subsidios industriales y los granos se cobraban aparte con `modify_treasury_effect`.
- Ahora entran en `additional_expenses_rate` y `additional_income_rate` (`mdr_balance_expenses` y `mdr_balance_income`, últimos pasos de las dos cuentas), con una línea cada uno en los tooltips. Montos iguales. **No volver a cobrarlos aparte.**
- **Pagos mensuales:** cuotas de préstamos (de las organizaciones y entre Estados; el acreedor también las cobra así), reconstrucción de posguerra, fondos del MERCOSUR y gas que no se vende. Se guardan con `mdr_balance_due_loans`, `_abroad` o `_gas` (misma entrada que `modify_treasury_effect`) y el balance paga 23% de lo pendiente cada semana: el total es el mismo, con unas semanas de demora.
- **Regla:** todo cobro que se repite solo va acá, no con `modify_treasury_effect`. Ese es para pagos únicos (compras, donaciones, préstamos, reservas congeladas).
- **Control:** `revisar_mod.pl` da error si un efecto diario, semanal o mensual cobra fuera del balance y no está en su lista de pagos únicos, y si un número tiene notación científica o más de 5 decimales.
- Tooltip del tesoro (solo jugadores): lo que se movió la última semana fuera del balance, sea de MD o nuestro (`mdr_balance_outside`, medido en `MD_on_actions.txt` antes de pagar el balance). Ahí se ve, por ejemplo, la inversión interna automática de MD.
- El evento de Kioto y el de París muestran el costo antes de firmar.
- Sin tocar: el consumo de granos salta 45, 41 y 33% al cruzar 3, 10 y 25 de PIB per cápita (`mdr_food.txt`).
- **Archivos:** `mdr_balance.txt`, `mdr_balance_loc.txt`, `mdr_balance_l_*.yml`, `replace/mdr_replace_l_*.yml`

## Deuda pública (24 de diciembre de 2026)

- **Conexión con MD:** el interés alto ya debilita la moneda, trae inflación y suma protestas cada semana en MD, así que eso no se repite;
- solo se agrega el golpe de cada decisión (`currency_strength`, `protest_strength`, facciones internas, popularidad del partido, influencia de EE. UU. con el FMI) y `recession` al caer en crisis.
- Sin probar.
- Espíritu que cambia solo una vez por mes (`mdr_debt_monthly`), en los dos inicios.
- **Riesgo = peso ÷ (11 + 0,9 × confianza).** Peso: intereses sobre ingresos (sin la prima por tensión mundial ni el recargo propio, para que no se alimente solo) más un cuarto de la deuda sobre PIB (un décimo si el ingreso es menor a 5 mil).
- Confianza de 0 a 100: 17 más moneda (dólar 29, yen 27, libra y franco 19, euro 13; el resto según `currency_strength`), ingreso, tamaño, estabilidad, corrupción, historia y exceso sobre 130%.
- Niveles: pesada desde 61, riesgosa 109, crisis 211; para bajar, menos de 47, 88 y 163.
- Sube o baja un escalón por mes y el riesgo se suaviza (0,37).
- Se resta lo que MD ya castiga con interés mayor a 15%.
- **Tabla `TRUST`:** pánicos y apoyos con fecha real (Argentina, Líbano, Grecia, Turquía…), que también suben la tasa (0,23 por punto).
- **Tasas:** `RATE` de `make_real_economy.py` (2000, a mano) y la tabla de 2020; `mdr_2020_credit` es ahora el modificador de los dos inicios (`mdr_debt_credit_total` = brecha del primer día + lo que se mueve con la deuda y la confianza).
- Tasa bajo 25% a propósito: desde ahí la IA de MD deja de pagar sola.
- Evento de crisis cada 3 años como mucho; no pagar repite `bankruptcy_default_on_debts` de MD.
- La IA de Argentina no elige no pagar: eso lo cuenta su árbol.
- Sin probar en el juego
- **Archivos:** `herramientas/make_debt.py` genera `mdr_debt*` (no editar a mano); `herramientas/simular_deuda.py GUARDADO` dice en qué nivel cae cada país

## Contagio de deuda (28 de diciembre de 2026, sin probar)

- Una crisis o un default nuevos golpean a vecinos y socios comerciales endeudados (hasta 4): tasa, fuga de capitales e inversión por 18 meses, y 7 respuestas (reservas, subir tasas, control de capitales, Fondo, dejar caer la moneda, ajuste, esperar) con consecuencias a los 9 meses y a 1, 2 o 3 años.
- Topes: el golpeado no contagia, cada país una vez cada 3 años, cada origen cada 5, una ola genérica cada 180 días; las crisis abiertas al empezar no cuentan.
- Con la regla histórica la IA solo tiene las olas con fecha (2002, 2008, 2010, 2013, 2018, 2022) y las que empiece un jugador.
- Revisión mensual sin recorrer el mundo.
- Diagnóstico: día 172 de 2000
- **Archivos:** `herramientas/make_contagion.py` genera `mdr_contagion*` y `mdr_dcg*` (no editar a mano); `mdr_diag_shocks_on_actions.txt`

## Ayuda y préstamos entre Estados (30 de diciembre de 2026, sin probar)

- Acción con clic derecho (`mdr_aid_action`): abre `mdr_aid.1` con los montos. Donar, ofrecer un préstamo, pedirlo o perdonar lo que nos deben. Cuesta 23 de poder político; 97 días entre ofertas y 211 por país.
- **Montos:** el menor entre una parte del PIB de quien da y una de quien recibe (donación 0,11% y 1,3%; préstamo 0,37% y 4,1%).
- **Préstamo:** uno por deudor, 48 cuotas, 11,3% de interés en total. Va aparte de la deuda pública de MD: si no, pagaría interés dos veces. Con guerra entre los dos se detiene; si el acreedor desaparece, se cancela. A la tercera cuota sin pagar el acreedor elige (`mdr_aid.4`).
- **Influencia:** donación, de 0,3 a 2,3% según lo que pese el dinero en el PIB; préstamo, 1,1%; cobrarse una deuda impaga, 3,7%.
- **IA:** da o presta una vez cada 401 días como mucho, 11% por mes, solo potencias grandes o donantes conocidos sin déficit ni deuda riesgosa, y solo a amigos con problemas (`mdr_aid_in_need`). No ayuda a sancionados ni a países con una guerra del calendario (Ucrania ya tiene `mdr_aft_ukr_aid`).
- **Estados dependientes** (`mdr_subject_category`): sostener el presupuesto (2,3% de su PIB, tope 0,31% del nuestro; +1,7% de estabilidad e influencia), auditoría (173 días, −1 nivel de corrupción, −2,9% de influencia) e instructores policiales (1.300 armas, +4,3% de estabilidad). Quedan afuera las regiones que son parte del propio Estado (`is_autonomy_that_cannot_change_level` de MD). Bajar su autonomía ya lo hace MD.
- **Archivos:** `herramientas/make_aid.py` genera `mdr_aid*` y `mdr_subject_*` (no editar a mano)

## Burbuja puntocom (28 de diciembre de 2026, sin probar)

- Solo inicio de 2000: fiebre (fondos, enfriar o nada), licencias 3G en 11 países (subasta, precio fijo o concurso, con resaca 2 años después), estallido con respuesta (rescatar, dejar quebrar, reorientar) y efectos 3 o 4 años después, y tercerización (RAJ, IRE, PHI, ISR). 23 economías y los jugadores con ingreso alto.
- EE. UU., Alemania y Hong Kong ya tienen su estallido en MD: EE. UU. pesa poco y Alemania solo vende licencias.
- IA histórica por país; con la dinámica, estallido en fecha al azar.
- Diagnóstico: día 299
- **Archivos:** `herramientas/make_dotcom.py` genera `mdr_dotcom*` y `mdr_dot.*`

## Países chicos y Vaticano (24 de diciembre de 2026)

- MD da 0,35 por semana (18 mil millones por año) a 60 países de la IA (`MICROSTATE_fix`).
- En 2000, `mdr_small_economies.txt` marca a los que tienen PIB objetivo menor a 13,7 (`mdr_small_economy`): PIB real sin el piso de 0,37, impuestos y gasto por el mismo factor (`mdr_2020_scale`, gasto cerca del 43% del PIB), ingresos fijos hasta 23% del PIB, y ayuda que solo cierra el presupuesto (hasta 34%, se corta con 31% del PIB ahorrado).
- Tesoro inicial hasta 31% del PIB si el PIB es menor a 27 (menos Botsuana y Macao).
- Hezbolá y Osetia del Sur quedan con lo de MD.
- El Vaticano se corrige también en 2020 (diezmo y cartera).
- Guinea Ecuatorial, Trinidad y Baréin siguen con superávit por petróleo, a propósito.
- Hong Kong y Macao con PIB 0,1 es ocupación, no un error.
- Sin probar en el juego
- **Archivos:** `mdr_small_economies.txt`, `EST` de `make_real_economy.py`

## Precios fijos, rebeldes y Artsaj (24 de diciembre de 2026)

- Tres causas de tesoros y deudas absurdos, vistas en los guardados de 2000.
- **Precios fijos** (3,5 mil millones un camino): el préstamo automático de MD pide 125% del agujero, la IA no paga y borra 75% de la deuda, y se queda con el sobrante (Tuvalu, 23 veces su PIB).
- `mdr_small_price_cap`, semanal y solo IA con PIB menor a 27, justo antes de ese préstamo (`MD_on_actions.txt`): una compra cuesta 7,3% del PIB como mucho (desde el 24 de diciembre, hasta un PIB de 61: Kirguistán sumaba 16% de su PIB en deuda por mes).
- **En 2020, al revés:** los ingresos fijos que dan los enfoques de MD suman hasta 11% del PIB por año sobre lo del primer día (`mdr_2020_inc0`; los yates de Montenegro daban 84%), y con un PIB menor a 27 la IA no junta más de 61% del PIB (quien ya tenía más en agosto de 2020 no pasa de esa cifra, `mdr_2020_top`).
- **Rebeldes y países recién nacidos** sin PIB objetivo: `mdr_rebel_budget` les pone el factor de los países chicos (hasta 0,0003) y lo vuelve a medir cada mes.
- **Artsaj (2000):** lo que le pasa a Armenia entra siempre entero, sin el corte por ahorro.
- Mongolia, como Guinea Ecuatorial, tiene superávit por exportaciones, a propósito.
- Los dos inicios.
- Sin probar; simulado
- **Archivos:** `mdr_small_economies.txt`

## Presupuestos de 2000 (24 de diciembre de 2026)

- 95 países que no son chicos perdían de 7 a 150% del PIB por año, porque MD cobra y gasta por habitante y el PIB es el real; la deuda llevaba a 58 a la crisis en diez meses.
- `mdr_2000_budget` usa el factor y las palancas de 2020 (`mdr_2020_eco_scale`, `mdr_2020_eco_balance`) hasta −2,7%.
- No toca petroleros ni presupuestos sanos.
- El límite de precio del árbol genérico para la IA (`PRICED`) vale ahora en los dos inicios.
- Sin probar
- **Archivos:** `mdr_small_economies.txt`

## Saltos de PIB (24 de diciembre de 2026)

- Un edificio pesa lo mismo en todos lados en MD: en Comoras era +249% del PIB.
- Con el factor ya congelado, un salto sobre el mejor PIB del país vale 7,3% como mucho y el resto baja `mdr_gdp_calib` para siempre; si cambia la cantidad de estados, la marca (`mdr_gdp_peak`) empieza de nuevo.
- Los dos inicios.
- Sin probar
- **Archivos:** `mdr_gdp_one_building` en `mdr_real_economy.txt`

## Multinacionales

- 61 empresas reales: las 28 de 2000 y 33 sumadas el 4 de diciembre de 2026 (de China, Rusia, India, Golfo, Brasil, Noruega y Chile para que un país sancionado tenga con quién tratar, más tecnología, baterías, minerales críticos, transporte marítimo y farmacia).
- Cada empresa puede tener `born` (año de nacimiento: Tesla 2003, Meta 2004, Moderna 2010…), `curve` (beneficio por año, con interpolación; la tabla `EXTRA` de `make_mnc.py`) y anfitriones que abren en un año propio (`(nivel, año)`); el efecto mensual `mdr_mnc_births` los activa.
- **Invitar** ya no exige paz total sino cansancio de guerra menor a 13% (`mdr_wex`) y, como antes, sin embargo ni sanciones occidentales si la sede es occidental; **nacionalizar** fábricas y marcas exige guerra o embargo con la sede o gobierno comunista o nacionalista (las extractivas siguen libres).
- Los íconos se hacen con `herramientas/mnc_iconos_prompts.py` (genera los prompts de ChatGPT) y `mnc_iconos_desde_png.py` (corta las hojas); sin arte, las decisiones usan los íconos de MD.
- **Pestaña propia** "Empresas multinacionales" en Sistemas internacionales (6 páginas por sector, una fila por empresa con Nacionalizar o Invitar; `herramientas/make_mnc_tab.py`, que corre después de `make_mnc.py`; comparte condiciones y efectos con las decisiones).
- No hay decisiones de multinacionales: el jugador las gestiona desde la pestaña, y la IA usa las mismas reglas una vez por mes (`mdr_mnc_ai_monthly`, generado en `mdr_mnc_gen.txt`, con azar).
- Diseño de la pestaña (4-5 de diciembre de 2026): selector de páginas en 2 filas de 3 (162×30), botones de fila de 104×30 en x=370, ícono por fila (arte propio, logo real de `herramientas/mnc_logos/<id>.png` con `mnc_logos_desde_carpeta.py`, o genérico por sector), texto de estado en colores, y 9 íconos decorativos de ChatGPT (`mnc_deco_desde_png.py`: 6 en los botones de página, apretón de manos y monedas junto al título; el 9 sirve para Nacionalizar y está sin usar).
- Sin probar en el juego. 28 de las originales (ExxonMobil, Shell, BP, Rio Tinto, Cogema, Nestlé, Toyota, Intel, Foxconn…) con sede y presencia de nivel 1 a 5 en otros países.
- Cada mes: el anfitrión cobra regalías e impuestos (37% extractivas, 23% el resto) y +0,13% de productividad por nivel; la sede cobra 21% de lo que se gana afuera.
- Ingreso adicional de MD.
- Nacionalizar (61% de la ganancia, opinión −47 de la sede, 5 años de Riesgo de expropiación, 50 PP) e invitar (nivel 1, 3 años de exención, 25 PP).
- Se congelan con guerra, embargo o sanciones y a los 6 meses se van; crecen con estabilidad.
- **Leyes (24 de diciembre de 2026, sin probar):** invitar cuesta 25 de poder político (33 con inversión con aprobación, 41 con socio local; prohibida, no se puede).
- Extractivas: con monopolio estatal no se invitan; el Estado cobra 47% (regalías altas) o 52% (empresa mixta o monopolio) en vez de 37%, y nacionalizar cuesta 39 o 33 en vez de 50 (`mdr_mnc_triggers.txt`, `mdr_mnc_pay_*`).
- IA: nacionaliza extractivas con gobiernos comunistas o nacionalistas, invita en democracias y países pobres
- **Archivos:** `mdr_mnc.txt`, `mdr_mnc_gen.txt` (generado por `herramientas/make_mnc.py`, que tiene la tabla de empresas)

## Shocks de mercado

- Petróleo, granos, uranio y tierras raras con multiplicadores que suben y vuelven.
- Históricos (2007, 2008, 2010…) o dinámicos, según la regla "Mundo: histórico o dinámico" (`mdr_rule_world_events`)
- **Archivos:** `mdr_shocks.txt`, `mdr_shock_events.txt`

## Leyes de comercio

- Economía Aislada (`min_export = 0`: el 0% de los recursos sale al mercado, haya compradores o no, y sí puede comprar; autocracias o en guerra; Estado Rentista solo sin elecciones) (la Economía de Bloque se quitó el 2 de diciembre de 2026).
- Funciona solo con porcentajes fijos, como las leyes del juego base: no toca la opinión de nadie ni corta el comercio con nadie.
- No hay opiniones comerciales propias.
- "Economía Cerrada" de MD pasa a llamarse Proteccionista
- **Archivos:** `AA_law_economics.txt` (copia)

## Pozos y minas (21 de diciembre de 2026)

- Pozo de petróleo (+4 por nivel), minas de hierro (+5 de acero), aluminio (+4, metales ligeros) y tungsteno (+3, metales tecnológicos), hasta 5 niveles, solo en estados que ya tienen ese recurso (marcadores `mdr_*_deposit`, puestos al empezar).
- Energía, trabajadores (miles por nivel: pozo 17,3, hierro 18,6, aluminio 16,2, tungsteno 14,4), PIB e impuestos en `mdr_buildings.txt` como los demás edificios (sin deslizador de empleo).
- Íconos en los marcos 58 a 65, hechos solo con arte existente: el ícono del recurso, la bocamina de la mina de uranio y la bomba de petróleo de MD (`herramientas/make_extraction_icons.py`; las tiras tienen 65 casillas y `countrystateview.gfx` lo declara).
- Van al final de `mdr_buildings.txt`.
- IA: construye solo si le falta el recurso (saldo menor a 1 o importa más de 11), en paz, con fábricas civiles libres, energía positiva e interés menor a 10; 3 niveles de cada uno (6 con 80 fábricas civiles o más).
- Sin probar en el juego
- **Archivos:** `mdr_extraction.txt`, `mdr_extraction_ai.txt`

## Influencia de las filiales (21 de diciembre de 2026)

- Invitar una multinacional da 2,7% de influencia a su país sede en el anfitrión y cada nivel que crece, 1,3% (`mdr_mnc_influence_step`; la invitación sale de `make_mnc.py`).
- Sin probar
- **Archivos:** `mdr_mnc.txt`, `make_mnc.py`

## Represalias por expropiación

- Al nacionalizar una multinacional (jugador o IA) la sede elige: nada, protesta, aranceles (2 años) o congelar cerca de 13% del tesoro.
- El que expropió puede indemnizar (≈2,7 años de ganancia perdida) al recibir la respuesta o luego por decisión.
- IA según relación y pérdida; EE. UU. congela ante Venezuela, España pone aranceles a Argentina, Argentina indemniza desde 2014
- **Archivos:** `mdr_reprisals.txt`, `mdr_reprisal_*`, gancho en `herramientas/make_mnc.py`

## IDH (12 de diciembre de 2026)

- Índice de Desarrollo Humano de 0 a 1 por país.
- **Efectos (24 de diciembre de 2026, sin probar en el juego):** espíritu `mdr_hdi_effects` (`common/dynamic_modifiers/mdr_hdi_modifiers.txt`), recalculado en `mdr_hdi_monthly`.
- Nivel por tramo (0,55, 0,70, 0,80): población de +3,1 a −2,3% y costo de la corrupción de +2,3 a −1,7%.
- Cambio desde el inicio (`mdr_hdi_diff`, suavizado en `mdr_hdi_lag`, 8,7% de la distancia por mes, tope ±0,093): corrupción, deriva ideológica y entrenamiento.
- No da investigación ni estabilidad porque ya las dan las leyes de MD.
- El valor inicial (`mdr_hdi_base`) y el factor se fijan con las leyes del primer día; sin dato real, el factor es 1,17.
- Si cambian los números, correr `herramientas/simular_idh.py`.
- Reusa datos de MD: `health_law` (1 a 6), `education_law` (1 a 5), `literacy_rate` (si falta, estimada desde la ley) y `gdp_per_capita`.
- Tres índices: salud (esperanza de vida 43 a 83 años según la ley, en escala 20 a 85; sin pandemias todavía), educación (alfabetización y ley) e ingreso (ln(10x)/ln(750) con x en miles de dólares, hecho con tramos rectos entre potencias de 2 porque el script no tiene logaritmo);
- IDH = raíz cúbica del producto (3 pasos de Newton).
- Calibración: un solo factor (`mdr_hdi_calib`) escala los tres índices para que el valor de 2000 sea el real (`mdr_hdi_target`: 155 países con la tabla del PNUD 2002 escrita a mano en `herramientas/make_hdi.py`, 30 estimados desde el PIB per cápita; la tabla de 2002 tiene valores aproximados);
- se mide en el inicio y en la primera pasada mensual (contador `mdr_hdi_cal_n`, ya no depende de `mdr_gdp_calib_locked`) y después queda fijo.
- Costo: unas 40 operaciones de variables por país y mes (`mdr_hdi_monthly`, desde `on_monthly`; antes semanal; sin bucles por estado); la caja no necesita refresco porque el texto lee las variables al abrir la ventana.
- Se ve en la ventana "Gráfico del PIB" (`interface/gdp_graph.gui`, caja arriba a la derecha junto al título, x = 812, y = 38, con un botón transparente encima para el tooltip de las tres componentes).
- Variables: `mdr_hdi`, `mdr_hdi_h`, `mdr_hdi_e`, `mdr_hdi_i`.
- Diagnóstico: control `mdr_w_hdi` (IDH entre 0 y 1).
- Sin probar en el juego **Modo de mapa "IDH"** (`mdr_hdi_map_mode`, al final de `common/map_modes/mdr_map_modes.txt`, justo debajo de contaminación): pinta cada país según `mdr_hdi` en 10 tramos (rojo bajo 0,55, naranja a amarillo 0,55 a 0,70, verde amarillento 0,70 a 0,80, verde desde 0,80; gris sin dato), se evalúa solo con el modo activo (`update_daily = no`), ícono reusado del PIB per cápita de MD;
- sin probar en el juego.
- **Archivos:** `mdr_hdi.txt`, `mdr_hdi_gen.txt` (generado), `herramientas/make_hdi.py`, `mdr_hdi_l_*.yml`

## Espacios de edificios

- Cada estado recibe una vez la mitad de su base (×1,5) y el tope sube de 80 a 104
- **Archivos:** `mdr_00_core.txt`, `zz_mdr_defines.lua`
