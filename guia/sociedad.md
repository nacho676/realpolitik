# Sistemas: Sociedad, política interna y medio ambiente

Al cambiar algo de estos sistemas, anotarlo acá (no en `CLAUDE.md`). Índice en `CLAUDE.md`.

## Ley de medios

- 5 niveles, de a uno, de prensa libre a control total.
- Nivel inicial por país: unos 130 países con su nivel real de 2000 (Freedom House) en `mdr_media_start_level`; los no listados siguen si tienen elecciones
- **Archivos:** `mdr_media_law.txt`

## Leyes civiles

- Reunión, sociedad civil (ONG), sindicatos y vigilancia.
- Cada una arranca con su propia tabla de países (`mdr_civil_laws_start`), no heredada de la ley de medios; los no listados derivan de ella.
- Las tres primeras saltan a cualquier nivel; vigilancia de a uno.
- **Gasto (12 de diciembre de 2026):** seguridad interna con reunión restringida o prohibida, sociedad civil (agentes extranjeros y prohibida) y vigilancia masiva o total; bienestar con sindicatos libres o regulados y con la edad de jubilación (60 y 62 suben, 67 y 70 bajan).
- La ley de medios ya tenía burocracia y seguridad interna.
- Valores múltiplos de 5, máximo 30 %.
- Sin probar en el juego.
- Mueven las protestas de MD y un descontento oculto que puede estallar
- **Archivos:** `mdr_civil_laws.txt` (ideas y efectos)

## Edad de jubilación

- 60, 62, 65, 67 o 70 años, de a uno.
- Más edad: más mano de obra y pensiones más baratas.
- Subirla trae protestas y, en democracias, −3% de estabilidad
- **Archivos:** `mdr_civil_laws.txt`

## Demografía

- Envejecimiento en 2000 y después; rama oculta de reformas en todos los árboles de enfoque (`shared_focus = mdr_demo_root`).
- La raíz lleva un `offset` por árbol entre `# BEGIN offsets` y `# END offsets`: si el árbol mide 66 columnas o menos la rama va a su derecha (`x = máx. x + 4, y = 0`), si es más ancho va debajo (`x = 2, y = máx. y + 3`).
- Antes el offset llegaba a 286 columnas (China) y, por hipótesis aún sin confirmar en el juego, inflaba el área de desplazamiento dejando scroll vacío a la derecha; hoy el máximo es 70.
- **Lo escribe `herramientas/demografia_offsets.py`, no editar el bloque a mano**
- **Archivos:** `mdr_demography.txt` (efectos y enfoques)

## Clima y contaminación

- Contaminación por estado (con 12% de los vecinos), tres niveles con castigo, calentamiento global que agrava desastres, Kioto y París, modo de mapa
- **Archivos:** `mdr_climate.txt`, `mdr_climate_events.txt`

## Desastres

- Terremotos, tsunamis, tormentas, inundaciones, incendios, olas de calor, accidentes industriales, nucleares y tornados, con perfil de riesgo por región y temporada.
- Históricos o dinámicos.
- Centro de alerta temprana y diques los reducen
- **Archivos:** `mdr_disasters.txt`, `mdr_disaster_*.txt`

## COVID

- Brote histórico en Hubei en diciembre de 2019, fecha propia por país, vacunación desde diciembre de 2020
- **Archivos:** `mdr_covid.txt`, `pandemics.txt` (copia)

## Leyes de Economía y Seguridad

- Categoría nueva del panel de Política (6 espacios, una fila), entre Política y Sociedad e Información (arriba de esta). 25 niveles, generados por `herramientas/make_strategic_laws.py` (tablas de modificadores, IA, inicio por país y textos; correrlo después de cambiar un número).
- Niveles de cada ley y su efecto en los sistemas: **Economía de guerra** (5: civil, preparación, movilización parcial, economía de guerra, guerra total; velocidad y eficiencia de fábricas militares, conversión, munición, bienes de consumo que bajan por nivel; estabilidad −10% en el 3 y el 4 (−15% en el 5) y entrenamiento +10% y +15% más lento en el 4 y 5, que además exigen estar en guerra; el menú se llama "Economía"; el 4 y el 5 exigen gobierno no occidental (`NOT has_government = democratic`) y más de 50% y 70% de apoyo a la guerra; sin probar).
- **Recursos estratégicos** (4: concesión libre, regalías altas, empresa mixta, monopolio estatal; `local_resources_*_factor` de los 6 recursos de MD y `resource_export_multiplier_modifier`, que ya multiplica el ingreso de uranio y tierras raras).
- **Inversión extranjera** (4: abierta, con aprobación, socio local, prohibida; en `mdr_mnc.txt` cambia la chance mensual de crecer de las multinacionales a 5, 3 o 2%, y la prohibida las congela y se van a los 6 meses).
- **Política agraria** (4: mercado libre, subsidios, reserva estratégica, autosuficiencia; modificador propio `mdr_food_production_factor`, que `mdr_food.txt` multiplica a la cosecha antes de sumar el pescado, y `mdr_food_storage_factor`).
- **Política climática** (4: sin límites, metas voluntarias, impuesto al carbono, neutralidad; `mdr_pollution_factor` de la contaminación).
- **Exportación de armas** (4: prohibida, solo aliados, con licencia, libre; `mdr_arms_export_ok` frena las acciones de Vender barcos y las ventas de la IA, y `mdr_arms_export_price` sube el precio 5, 10 o 20%).
- Todos arrancan en el nivel por defecto de la ley y los países listados en `START` del generador empiezan en el suyo (`mdr_strategic_laws_start`, llamado desde `mdr_country_init` y de respaldo semanal).
- La IA elige con `ai_will_do` (no hay efecto de IA aparte).
- Además de las condiciones generales, `AI_EXTRA` del generador suma reglas históricas por fecha y país (Japón sin exportar armas hasta 2014, petróleo mixto en Rusia 2004 y México 2013, regalías en Bolivia 2005 y monopolio 2006, Venezuela 2007, impuesto al carbono de la UE 2005 y neutralidad 2021, China 2013/2020/2021…) y la IA retrocede un nivel de economía de guerra si está en guerra con estabilidad menor a 35%.
- Los niveles de inicio por país están en `START` (helper `T()`; los tags se validan contra `common/country_tags` de MD).
- Íconos finales (hoja de ChatGPT de 25 íconos, cortada el 5 de diciembre de 2026 con `herramientas/leyes_estrategicas_desde_png.py`; la hoja está en `herramientas/leyes_png/hoja_estrategicas.png`; `make_strategic_laws.py` solo escribe íconos provisorios de color si el DDS no existe, o con `MDR_FORCE_PLACEHOLDERS=1`);
- el ícono de la categoría ya está hecho: un engranaje con un escudo en el cuadro 8 de la tira `mdr_idea_categories.dds`, en los colores arena de los otros, y la tira ahora tiene 10 cuadros: Sociedad e Información pasó al 9 y Empresas de defensa al 10).
- Las leyes de recursos e inversión frenan invitar y nacionalizar (ver Multinacionales); el efecto de "solo a aliados" en las ventas de la IA es aproximado.
- **Gasto del presupuesto (12 de diciembre de 2026):** cada ley con efecto suma a una categoría del panel de Economía con modificadores nativos de MD (burocracia, seguridad interna, bienestar, infraestructura) o con `mdr_additional_spending_factor` (gastos adicionales, enganchado al final de `calculate_additional_expense_rate` en `00_money_system.txt`).
- Los niveles bajos no suben nada; la guerra y la defensa siguen como antes.
- Las descripciones dicen el gasto (es y en).
- Todos los efectos de gasto son múltiplos de 5 y no pasan de 30 % en valor absoluto (pedido del usuario, 12 de diciembre de 2026: excepción a los números no redondos).
- Sin probar en el juego
- **Archivos:** `mdr_strategic_laws.txt` (ideas y efectos), `mdr_laws3.gfx`, `herramientas/make_strategic_laws.py`

## Núcleos con poder político (21 de diciembre de 2026)

- Botón único "Crear núcleo" debajo de la caja de superficie (`mdr_core_window`, x = 20 y = 354, 148 x 20, `GFX_button_148x20`). Un clic paga y empieza la integración; el globo muestra precio, días y requisitos (los días son el rango 67 a 1.097, porque el número exacto depende de la población y el globo no puede calcularlo antes del clic).
- Para el jugador el precio es fijo: 1.500 de poder político por estado (sin importar la población), así no se encadenan.
- Exige 50% de acatamiento, estado propio y controlado y paz, y más de 1.500 de poder político (el botón queda deshabilitado si no se cumple). El tope del juego con MD es 2.500; el de Realpolitik, 3.000, en `zz_mdr_defines.lua`.
- IA: población en miles / 17 (entre 47 y 730; mitad con reclamo), un estado por mes si tiene más de 149 de poder político.
- **No es instantáneo (30 de diciembre):** pagar inicia una misión en la categoría "Integración de estados" (solo visible con algo en curso). Días = población en miles / 23, entre 67 y 1.097 (3 años). Varios a la vez. Si se deja de ser dueño o de controlarlo (o ya es núcleo), se cancela y vuelve el poder político; la guerra no lo corta. Estados en curso en `ROOT.mdr_core_list`. Misión por estado con `activate_targeted_decision`.
- Idea del mod Core With Compliance.
- Sin probar (posición del botón incluida; 31 de diciembre de 2026: un solo botón, 50% de acatamiento, 1.500 PP y hasta 1.097 días)
- **Archivos:** `mdr_cores.txt`, `mdr_cores_triggers.txt`, `mdr_cores_gui.txt`, `mdr_cores.gui`, `mdr_cores_decisions.txt`, `categories/mdr_cores_categories.txt`

## Corrupción y filtraciones

- Escándalos según corrupción y ley de medios (máximo uno cada 3 años): investigar, encubrir (puede filtrarse) o sacrificar un ministro.
- Panama Papers en abril de 2016 con 11 gobiernos
- **Archivos:** `mdr_scandals.txt`, `mdr_scandal_*`

## Mundiales y Juegos

- 26 sedes de 2002 a 2034 (Sídney 2000 lo hace MD).
- Las adjudicadas desde 2000 admiten candidaturas (34% de ganarle al anfitrión histórico); la IA no compite en modo histórico.
- Obras, costo, bonus de anfitrión y riesgos.
- Fotos reales de Flickr (CC0, dominio público o CC BY; créditos en `gfx/event_pictures/mdr_sport/CREDITOS.txt`, que hay que distribuir con el mod; 22 de diciembre de 2026, sin probar en el juego).
- Se rehacen con `herramientas/fotos_deportes.py` (originales fuera del repositorio; lista y direcciones en `herramientas/fotos_deportes_lista.md`) y `make_sports.py` las toma de `gfx/event_pictures/mdr_sport/`
- **Archivos:** `herramientas/make_sports.py` genera `mdr_sport*`

## Ley de fronteras (22 de diciembre de 2026)

- Decisiones que mueven la ley de migración de MD (`migration_laws`): cierre de emergencia 180 días y vuelta a la anterior, reforzar controles (+1 nivel) y apertura humanitaria (−1), con `swap_ideas`, respetando los bloqueos de MD, el préstamo del FMI y la prohibición de fronteras abiertas a nacionalistas y fascistas.
- La IA las usa por refugiados, pandemia y para volver a su ley (`mdr_border_home`).
- Sin probar en el juego
- **Archivos:** `mdr_borders.txt`, `mdr_borders_decisions.txt`

## Refugiados (22 de diciembre de 2026)

- Huyen de países en guerra civil, ocupados (capital en manos ajenas) o con hambre (> 17% sin comida) hacia los vecinos; la ley de fronteras del receptor decide cuántos entran (100% a 13%).
- Acoger (población y mano de obra, gasto social en pasos de 5%), campamentos (mitad de costo, sucesos: reclutadores, cólera o escuela) o rechazar.
- La primera vez de cada origen pregunta; después sigue la política.
- Vuelta a casa 3 meses después de la paz (37 a 63%), restitución de casas y "segunda generación" años después.
- Financiar campamentos por influencia.
- Históricos con la regla: Afganistán 2001 y retorno 2002, Sudán 2004, Irak 2006-2007, Siria 2012-2015 (valla húngara, Alemania 2015, acuerdo UE-Turquía 2016), Sudán del Sur 2014 y 2017, Venezuela 2017-2019 (estatuto de Colombia 2021), Ucrania 2022 y las deportaciones de Pakistán 2023.
- Pasada mensual solo sobre `global.mdr_ref_hosts` y `mdr_ref_sources`; al empezar siembra los campamentos de 2000 (PAK, PER, TNZ, GUI, SER).
- Sin probar en el juego
- **Archivos:** `mdr_refugees*.txt`, `mdr_refugee_events.txt`

## Pandemias (22 de diciembre de 2026)

- Panel de decisiones durante un brote: cuarentena en 3 grados, cierre de fronteras, red de vigilancia, comprar, donar o vender vacunas a cambio de influencia y brigada médica.
- Cerrar o confinar antes de la ola la atrasa unas 6 semanas y la acorta (`mdr_pan.2/.3/.6`).
- Muertes mensuales (nadie más las cuenta: las ideas de MD no matan) según cuarentena, ley de salud, genética y preparación.
- Brotes: SARS 2003 (propio: encubrimiento en China, Hanói, Toronto, Singapur), gripe A 2009 (parada de México, matanza de cerdos en Egipto), ébola 2014 (Lagos, misión de EE. UU., brigada cubana), variantes Delta y Ómicron, comisión investigadora y hartazgo del encierro (protestas de las hojas en blanco en China).
- Gripe A y ébola son los de MD, atados a la regla COVID (desactivada: no salen; dinámica: fecha al azar).
- Sin probar en el juego
- **Archivos:** `mdr_health*.txt`, `mdr_health_events.txt`

## Noticias del mundo (24 de diciembre de 2026)

- Noticias solo para jugadores: crisis de deuda, cesación de pagos y salida; nacionalizaciones y aranceles o congelamiento como respuesta; fin de SWIFT, sanciones secundarias y embargo (las imposiciones ya tenían noticia propia).
- Solo países que importan (vecino, facción, comercio, influencia, gran economía); una cada 23 días como mucho, la más importante de 5 días, el resto se descarta.
- Nunca sobre el propio país.
- Entrada `mdr_wn_report`; ganchos de una línea en los otros sistemas.
- Con diagnóstico no abre ventanas.
- Correr después de `make_mnc.py`.
- Sin probar
- **Archivos:** `herramientas/make_worldnews.py` genera `mdr_worldnews*` (no editar a mano)

## Bienvenida (24 de diciembre de 2026)

- Evento `mdr_welcome.1` en `on_startup`, una vez por partida y solo a jugadores, en los dos inicios.
- Dice dónde está cada cosa: actualizar el texto si cambia de lugar un sistema.
- Sin probar
- **Archivos:** `mdr_welcome_events.txt`, `mdr_welcome_on_actions.txt`, `mdr_welcome_l_*.yml`

## Decisiones de los ocho países (31 de diciembre de 2026, sin probar en el juego)

- 24 decisiones que se repiten, 3 por cada país con árbol propio. Diseño: `herramientas/notas_decisiones_paises.md`; se editan en `herramientas/make_country_decisions.py`.
- Cada una llama a su efecto `mdr_cd_fx_<id>`, que el diagnóstico corre igual el día 12 del inicio de 2000 (`make_diag_recientes.py`). Por eso esos efectos usan `THIS` o `PREV`, nunca `ROOT`.
- **Facciones internas:** no todos los países tienen las mismas (campesinos solo Vietnam y Mongolia, banqueros solo Argentina y Mongolia). `mdr_cd_rural_opinion` y las otras buscan campesinos, después terratenientes, y si no hay nadie dan 0,1 de estabilidad por punto.
- **"Sin plata"** es menos de 0,7% del PIB en caja (`mdr_cd_poor`): con un número fijo, Mongolia sería siempre pobre.
- **IA:** después de tomar una espera 97 días (`mdr_cd_recent`), salvo las de temporada. Con `mdr_debt_risk` mayor a 150 no toma ninguna, salvo las cuatro que traen plata.
- **Temporadas:** `global.month` en `available`.
- `mdr_disasters.txt` pone `mdr_disaster_grave` (un año) en los desastres intermedios o peores: la usa la conferencia de donantes de Pakistán.
- **Archivos:** `mdr_country_decisions*`, `categories/mdr_country_categories.txt`, evento `mdr_cdec.1`. Después de regenerar: `anotar_eventos.py`, `make_diag_opciones.py`, `make_diag_recientes.py` y `respaldo.py`

## Alertas

- Seis alertas en el sistema de MD: munición, comida, descontento, estrechos, uranio, tierras raras
- **Archivos:** `mdr_alerts.txt`
