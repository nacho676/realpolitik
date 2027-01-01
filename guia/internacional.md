# Sistemas: Diplomacia, guerras y organizaciones

Al cambiar algo de estos sistemas, anotarlo acá (no en `CLAUDE.md`). Índice en `CLAUDE.md`.

## Estrechos

- Bab el-Mandeb, Suez, Bósforo, Malaca, Panamá, Gibraltar y Ormuz.
- Quien controla sus estados puede cerrarlos en guerra (máximo 120 días).
- El cierre corta las rutas de comercio por el mapa (`adjacency_rules.txt`) y el juego busca otra salida.
- Sube el petróleo.
- Eventos históricos: Ever Given, sequía de Panamá, ataques hutíes.
- Un cierre por accidente o por ataques lleva la marca `mdr_strait_<n>_natural` (1 y 2) y no se puede reabrir por decreto (antes la IA dueña del estrecho, en paz, lo reabría al día siguiente)
- **Archivos:** `mdr_straits.txt`, `mdr_straits_decisions.txt`, `map/adjacency_rules.txt`

## Tratados

- TNP, CTBT, START, INF, ABM, FACE, Cielos Abiertos, Ottawa, municiones en racimo, JCPOA, Kioto y París.
- Pestaña propia en "Sistemas internacionales" de MD
- El globo de cada nombre y botón dice quién puede firmar, qué da y qué cuesta salir (`MDR_TREATY_INFO_1..12`, en `mdr_phase2`; cambiar un efecto obliga a cambiar ese texto).
- CTBT: +1,3% de poder político; FACE: -2,3% de costo de personal del ejército; Cielos Abiertos: +3,7% de inteligencia de ejército y aviación (31/12/2026, sin probar). INF y ABM solo +2% de poder político. El TNP no impide fabricar la bomba y el JCPOA no quita sanciones ya puestas.
- **Archivos:** `mdr_treaties.txt`, `mdr_treaties_gui.txt`, `mdr_treaties.gui`

## Presión por estrechos

- Al cerrar un estrecho por decisión (no en las crisis históricas), los afectados reciben un evento: protestar, ultimátum, sanción (`mdr_strait_sanctioned`, 90 días) o nada; a los 14 días quien cerró cede o resiste (repite cada 30 días; con presión de 6 o más resistir aísla).
- Solo con la regla de estrechos.
- Sin probar
- **Archivos:** `herramientas/make_strait_pressure.py` genera `mdr_strait_pressure.txt`, eventos, ideas y textos

## SWIFT

- EE. UU., Alemania y Francia (en la UE) expulsan a un país que ataca o está sancionado (nunca UE ni OTAN): idea `mdr_swift_cut_idea` (exportaciones, inversión, bienes de consumo) y congelan 40% del tesoro (misma marca que `mdr_reserves_monthly`, no se duplica); al levantarlo devuelve 90%.
- IA solo desde marzo de 2012 en casos graves.
- Sin probar
- **Archivos:** `mdr_swift_decisions.txt`, `mdr_swift.txt`, `mdr_swift_events.txt`

## Crisis de Kaliningrado

- 2002-2004: visas y documento de tránsito simplificado (Lituania y Rusia); desde el 18 de junio de 2022, si Rusia está en guerra con Ucrania o sancionada y Lituania está en la UE, restricción de mercancías sancionadas, con respuesta rusa y polaca.
- Con la regla histórica la IA elige lo real.
- Sin probar
- **Archivos:** `mdr_kaliningrad.txt`, `mdr_kaliningrad_events.txt`

## Sanciones secundarias y embargo tecnológico

- En "Sanciones financieras".
- Secundarias: cada socio (acuerdo comercial de MD o vínculo conocido) elige romper o pagar; cada socio que se va quita 3% de exportaciones al sancionado.
- Embargo (EE. UU., UE, Japón): frena investigación y microchips; el afectado sustituye importaciones (2 años) o contrabandea (4% mensual de descubrirlo).
- IA con fechas reales (Irán 2012, China oct. 2022, Rusia 2022/2023)
- **Archivos:** `mdr_sanctions*.txt`

## Corte de gas

- Tabla de proveedor, comprador y dependencia (Rusia, Argelia, Bolivia; 32 pares, cifras aproximadas).
- El corte baja estabilidad, industria y energía (peor en invierno de cada hemisferio) y el proveedor deja de cobrar.
- El comprador paga, cede o aguanta, y puede invertir en otra fuente (+37%, 900 días o 330 desde 2022).
- IA rusa histórica: Ucrania 2006 y 2009, Europa 2022
- **Archivos:** `herramientas/make_gas.py` genera `mdr_gas*`; `mdr_gas_alt.txt` a mano

## Ultimátums

- Guerra ofensiva entre Estados (no civiles, no Afganistán ni Irak) o un programa nuclear nuevo: las 5 potencias eligen ultimátum, Consejo de Seguridad (con veto), condena o nada.
- Rechazo: objetivo de guerra 180 días; dejarlo vencer cuesta prestigio.
- Aceptar: paz blanca, devolución y tregua.
- La IA casi nunca manda uno (solo si atacan a su aliado y es mucho más fuerte) **Fila de ultimátums (22 de diciembre de 2026):** el agresor los recibe de a uno, cada uno con su remitente (arreglos `mdr_ult_q_s`, `_d`, `_n`; `mdr_ult_receive`, `mdr_ult_next`);
- antes el segundo pisaba al primero y la justificación de guerra iba a la potencia equivocada
- **Archivos:** `mdr_ultimatum*.txt`, `on_declare_war`

## Ultimátums de la historia (25 de diciembre de 2026, sin probar)

- Nueve reales, en los dos inicios y solo con la regla histórica: EE. UU. al Talibán (21/9/2001), a Irak (17/3/2003), a Siria por las armas químicas (9/9/2013), a Irán (12/3/2025), a Venezuela (21/11/2025) y a Cuba (bloqueo petrolero, 30/1/2026, y exilio, 11/12/2026);
- Senegal a Gambia (19/1/2017) y Nigeria a Níger (30/7/2023).
- Cada lado recibe su evento y elige; la IA hace lo que pasó (ceden Siria y Gambia, los demás no).
- Ceder cancela lo que venía: la invasión de Afganistán o Irak (`mdr_wot_push.txt`), las guerras con Irán de 2025 y 2026 (`SIGNED` en `guerras_2026.py`) y la captura de Maduro.
- **Donde se pide un cambio de gobierno cambian el partido y el líder** (Irak: militares; Venezuela: oposición; Cuba: consejo de transición; Gambia: Barrow; Níger: Bazoum), con el mismo mecanismo que los golpes de 2020 (comprobado en la partida del 25 de diciembre con Mali, Birmania, Guinea y Burkina Faso).
- Los tres primeros quedan fuera de la tabla de ganadores reales (`mdr_hul_new_gov` en `on_new_term_election`), y también los impuestos por el botón de ultimátum (`mdr_uld_imposed`): si no, volvía el partido anterior en la elección siguiente.
- Un día después el diagnóstico anota `MDR DIAG OK/FALLA Ultimatums`.
- Un rechazo da objetivo de guerra solo si hay un jugador en alguno de los lados.
- Lo de Cuba de diciembre sale de prensa con fuentes anónimas y no tiene desenlace.
- Fechas exactas de Irán y Venezuela, aproximadas.
- El de Rusia a Ucrania está en `make_2020_after.py`; el bloqueo a Catar de 2017 lo cuenta MD
- **Archivos:** `herramientas/make_ultimatos_historicos.py` (tabla `ROWS`) genera `mdr_hul*` (no editar a mano; después, `anotar_eventos.py` y `make_diag_opciones.py`)

## Botón "Ultimátum" (24 de diciembre de 2026)

- Clic derecho en un país: abre un evento con las exigencias posibles, la probabilidad de cada una y sus motivos.
- **Se puede exigir:** terminar una guerra ofensiva, entregar un estado que reclamamos o que es núcleo nuestro (uno por vez, nunca la capital), dejar el programa nuclear militar, levantar un embargo, reabrir un estrecho cerrado por decreto, que renuncie el gobierno o que reduzca su ejército (las dos últimas, contra cualquier Estado que no sea una de las cinco potencias ni súbdito).
- **Gobierno:** asume el partido parecido al nuestro si tiene más de 3,7% allá, o el más votado fuera del gobierno; +7% de influencia, espíritu `mdr_uld_imposed` 2 años, y a los 7 a 10 meses puede volver el anterior (`mdr_uld.8`).
- **Ejército:** disuelve 27% de las divisiones al azar y `mdr_uld_disarmed` 4 años.
- **Probabilidad** (2 a 94%): 17 más fuerza (−46 a +43), rango de potencia de MD (menor −9, regional −26, grande −43, gran potencia o miembro permanente del Consejo −57, superpotencia −83;
- lo que sea que se pida), armas nucleares (−37 o +8), aliados (−29 si lo cubre una potencia nuclear), guerras y cansancio, opinión, ánimo, amenazas vencidas (−12 cada una, 913 días) y lo que pide (guerra −11, estado −47 o −30, nuclear −29, y −47 más para Corea del Norte, Irán, Pakistán, India e Israel, embargo +12, estrecho +7, gobierno −62 y la mitad de lo que suman las guerras del otro, ejército −39;
- endurecido el 24 de diciembre a pedido del usuario: Somalia cedió ante Rusia con 38% y hoy sería 10%).
- La IA tira ese mismo número.
- **Aceptar** cumple en el acto y deja tregua de un año; **rechazar** da un objetivo de guerra por 180 días (sobre el estado si era un territorio); se puede pedir protección a un garante o potencia.
- Cuesta 67 de poder político; 113 días entre ultimátums, 397 por país y uno por vez.
- Usa la fila de `mdr_ultimatum.txt` (tipo 10).
- Guerras con fecha entre dos IA: no se pueden exigir.
- **IA:** revisión mensual, 13% de los candidatos, solo con más de 36% de éxito y nunca contra quien cubre una potencia nuclear; entre dos IA no mueve fronteras antes de 2030 y, con la regla histórica, solo embargos y estrechos y sin objetivo de guerra.
- Diagnóstico: días 147 a 159 (Paraguay, Ecuador y Chile).
- **Solo cuando manda un jugador (28 de diciembre de 2026, sin probar; la IA igual que antes):** el rechazo da objetivo de guerra solo si al mandarlo es potencia grande o más (rango de MD, que se recalcula cada trimestre, o miembro permanente del Consejo), muy superior (2,7 veces su PIB y su ejército) o pide un núcleo propio;
- si no, queda la justificación normal (marca `mdr_uld_nowg`).
- Gobierno y ejército solo se pueden exigir siendo grande o muy superior.
- Ganar así el objetivo suma 1,3 de tensión.
- Cada ultimátum aceptado resta 13 puntos a los siguientes (hasta 4, 913 días).
- La marca `mdr_uld_as_player` es para el diagnóstico.
- Sin probar en el juego
- **Archivos:** `mdr_ult_demand.txt` (efectos y on_actions), `mdr_ult_demand_triggers.txt`, `mdr_ult_demand_action.txt`, `mdr_ult_demand_events.txt`, `mdr_ult_demand_loc.txt`

## Terceros ante un ultimátum rechazado (30 de diciembre de 2026, sin probar)

- Sale de `mdr_uld_reject` (botón "Ultimátum"), con o sin objetivo de guerra. Entre dos IA con la regla histórica y antes de 2030 no pasa nada, como antes.
- Se pregunta a los jugadores que correspondan y a 6 países de la IA como mucho, entre vecinos, garantes, aliados y las 5 potencias: no meterse, apoyar, condenar, alerta o ponerse del lado de quien amenaza (`mdr_pst.1`). A quien ya le pidieron protección (`mdr_uld.6`) no se le pregunta otra vez.
- A los 9 días, recuento para los jugadores de los dos lados (`mdr_pst.2`).
- Si quien amenazó ataca dentro de los 187 días, a quienes apoyaron se les pide cumplir: 2.700 armas, 0,07% del PIB o una excusa que cuesta opinión y prestigio (`mdr_pst.3`). Nadie entra en la guerra por esto.
- **El amenazado (31 de diciembre de 2026, sin probar):** apenas rechaza elige (`mdr_pst.4`): nada, movilizar (`mdr_pst_mobilised`), pedir ayuda (marca `mdr_pst_appeal`: +9 y +17 en el peso de la IA para apoyar o condenar) o bajar el tono. Los terceros contestan dos días después.
- **Decisiones durante la crisis** (`mdr_crisis_category`, lista `global.mdr_pst_list`, se limpia cada mes): ponerse del lado del amenazado (29), presionar a quien amenaza (47, `mdr_pst_pressed`, 151 días, no se acumula) o retirar el apoyo (13).
- No corre para los ultimátums automáticos de las 5 potencias (la guerra ya empezó) ni para los históricos.
- **Archivos:** `herramientas/make_posture.py` genera `mdr_posture*` (no editar a mano); gancho en `mdr_ult_demand.txt`

## Cambios de rango de las potencias (31 de diciembre de 2026, sin probar)

- `mdr_rank_monthly` (en `make_worldnews.py`) lee el rango de MD (`power_ranking_name_var`: 2 superpotencia, 3 gran potencia, 4 potencia grande; se recalcula cada trimestre) y avisa si el cambio dura cuatro meses. Los pasos por debajo de potencia grande no cuentan.
- Son los tipos 10 y 11 de Noticias del mundo, con su tope de una cada 23 días y solo si el país le importa al jugador. Al propio país le llega `mdr_wn.30` o `.31`.

## Cierre de filas (30 de diciembre de 2026, sin probar)

- Un país que pasa a estar sancionado (Occidente, ONU, SWIFT o sanciones secundarias) recibe por 211 días `mdr_rally_strong` (+4,7% de apoyo a la guerra y +2,3% de estabilidad; sin elecciones o con medios controlados) o `mdr_rally_weak` (+2,9%). Con estabilidad menor a 23% no recibe nada. Una vez cada 743 días, y se va si se levantan las sanciones.
- Quien ya empieza la partida sancionado no lo recibe: la primera pasada semanal solo toma nota.
- Las ideas de sanción de MD solo bajan estabilidad: esto no se repite.
- **Archivos:** `mdr_rally.txt`, `mdr_rally_ideas.txt`; niveles de sanción en `mdr_map_modes_triggers.txt`

## Votaciones de la ONU por crisis (24 de diciembre de 2026)

- Usa la fila de votos de MD, no una ONU propia.
- **Con fecha:** Corte de La Haya por Kosovo (41), Palestina observador (42), Crimea (43), condena de la invasión (44), anexión de cuatro regiones (45) y tregua en Gaza (46) en la Asamblea; plan para Siria (31) y frenar la invasión (32) en el Consejo.
- **Ultimátums:** los que van al Consejo se votan de verdad (33 guerra, 34 programa nuclear).
- Solo se vota si el suceso pasó en esa partida (marcas `mdr_aft_ok_*`, `mdr_kos_icj`, `GLOBAL_syrian_civil_war_started`, dueño del estado 669).
- Lo anterior a agosto de 2020 no se vota en ese inicio.
- **El sujeto de cada voto es la víctima, no el acusado:** MD no deja votar en el Consejo al sujeto, y Rusia no podría vetar.
- **IA:** con la regla histórica vota como en la realidad (`un_votos_datos.py`, seis listas completas de la Asamblea); un ausente se abstiene y quien está en guerra con el acusado vota a favor.
- Con la dinámica, según opinión, facción e influencia.
- **Asamblea:** dos tercios de sí más no, sin contar abstenciones (solo nuestros tipos).
- **Efectos:** `mdr_un_condemned` (1 año y medio), relación con acusado y víctima solo para jugadores, permanentes, países grandes y vecinos; en el Consejo, sanciones de MD o 210 días si es una guerra; el veto cuesta imagen y sale en las noticias.
- Ningún voto termina una guerra.
- **Trabas:** van primero en la fila y no esperan la pausa de MD; si la crisis terminó, `un_abort_*`; si a los 9 días sigue abierta, `mdr_un_guard` la cierra con el efecto de MD, y la potencia que pidió el voto siempre recibe respuesta (`mdr_un.5`).
- **Más votaciones:** Irán (35 en 2006, 36 en 2010, 37 respaldo al JCPOA en 2015), Corea del Norte (38 a 40: 2006, 2016 y 2017) y cascos azules (51 Liberia, 52 Sudán del Sur, 53 Mali, 54 Centroáfrica).
- **Condena de cualquier invasión (47):** `mdr_ult_on_war` → `mdr_un.6` a los 23 días; una por agresor por año y, entre IA, una cada 130 días; no en guerras con fecha; dos escalones como máximo.
- **Sanciones:** `mdr_is_under_un_sanctions` está dentro de `mdr_is_under_western_sanctions`, así las leen multinacionales, reservas, SWIFT, embargo tecnológico, barcos y excedentes; −17% de exportaciones (no se suma a otra sanción, `mdr_un_already_pays`) y −27% de munición comprada.
- Se van con la regla de MD o a las 26 semanas sin guerra ofensiva (`mdr_un_calm`); las nucleares usan espíritus propios y salen con el acuerdo o los inspectores.
- Decisiones en `mdr_un_decisions.txt`.
- La IA condenada o sancionada pide antes la paz (`mdr_un_pressed`).
- Diagnóstico `MDR DIAG … ONU`, días 12 a 146 del inicio de 2000.
- Sin probar en el juego
- **Archivos:** `herramientas/make_un_votes.py` genera `mdr_un*` y `mdr_diag_onu.txt` (no editar a mano); `herramientas/un_votos_datos.py`; copia de `01_international_systems_effects.txt` (`actualizar_decisiones.py`)

## Organizaciones regionales (25 de diciembre de 2026, sin probar en el juego)

- **Un solo botón** para todos, en el lugar del de la UE (Mayús + I), y flechas ◄ ► que pasan por UE, MERCOSUR, BRICS, Unión Africana, Golfo, OCS, ASEAN y Liga Árabe.
- El emblema del botón sigue a la página abierta y, con el menú cerrado, muestra la organización propia (`MdrOrgButton`).
- **Qué página abre primero cada país:** tabla `DEFAULT` de `orgs_data.py`, lo único que hay que tocar para eso; si la regla de partida apaga la UE, esa página se saltea.
- **Una sola ventana para las ocho páginas** (`mdr_org_window`, en `00_mdr_orgs_frame_gui.txt`): tiene el fondo, el cierre y el arrastre, y todas cuelgan de ella con `parent_scripted_gui`, también la de la UE (copia de `interface/eu.gui` que hace `make_orgs.py`) y la del MERCOSUR;
- así ninguna se mueve al cambiar de página (25 de diciembre de 2026, sin volver a ver).
- El marco es visible para la IA porque vota a través de las páginas de la UE; con diagnóstico, cada mes se anota cuántas normas lleva aprobadas la UE.
- Cada organización tiene su propio fondo (`herramientas/org_fondos.py`; `make_orgs.py --fondos` rehace solo eso).
- En una partida guardada de antes, se inician al abrir el menú.
- **Cinco pestañas:** cargos, miembros (compromiso 0 a 100), socios sin voto y acciones, votaciones con candidatos y suspendidos, y fondo.
- Quien no es miembro mira y no toca.
- **Cada una con su regla real:** BRICS, Golfo y OCS por consenso; ASEAN por consenso y, con «ASEAN menos X», hasta dos «no»; Unión Africana por dos tercios; Liga Árabe por consenso y, desde la reforma de 2005, dos tercios.
- Presidencias con el calendario real hasta 2025 o 2026 y después por turno. 162 normas (30, 34, 23, 24, 27 y 24), 97 eventos, bancos o fondos, y ejemplos propios: suspensión por golpe (solo si en la partida hubo junta, guerra civil o no hay elecciones), cascos verdes, Escudo de la Península, Chiang Mai, silla vacía de Birmania, Siria suspendida de 2011 a 2023.
- **Membresía, siempre la de MD** (`RAJ_BRICS*`, `AU_member`, `idea_gcc_member_state`, `CHI_sco_*`, `ASEAN_Member`, `LoAS_member`): la lista nuestra (`global.mdr_*_mem`) se rehace de ahí una vez por mes.
- Si el árbol de la Unión Africana o el de India ya hizo algo (banco, moneda, zona de libre comercio…), la norma entra sola y su bono no se suma dos veces (`md=` en la tabla).
- Los BRICS y la OCS nunca son facción para la IA.
- **Nacimiento:** BRICS el 16 de junio de 2009, OCS el 15 de junio de 2001 y Unión Africana cuando MD la forma (2002), salvo que MD las cree antes; hasta entonces la página dice que todavía no se fundó.
- **IA:** con la regla histórica, normas, ingresos y suspensiones salen en su fecha real y las que nunca existieron no las propone; se abstiene si duda.
- La plata de acciones y eventos tiene tope de 3,1% del PIB y los créditos de 4,7%.
- **2020:** `mdr_orgs_2020`, sin ventanas.
- Pasada mensual solo sobre miembros.
- **Listas en PNG** (`docs/leyes_<org>_es.png` y `_en.png`): hay que subirlas a `main` al publicar, como las del MERCOSUR.
- Diagnóstico: días 236 y 237 del inicio de 2000 (`MDR DIAG … Organizaciones`) y día 2 en 2020 (`MDR 2020 ORG`)
- **Archivos:** `herramientas/make_orgs.py` (botón, flechas, marco), `org_base.py` (motor común), `orgs_data.py`, `brics_data.py`, `ua_data.py`, `ccg_data.py`, `ocs_data.py`, `asean_data.py`, `liga_arabe_data.py`; `org_mapa.py` (dibujo de las listas, también del MERCOSUR). Generan `mdr_orgs*` y `mdr_bri*`, `mdr_afu*`, `mdr_gcc*`, `mdr_sco*`, `mdr_ase*`, `mdr_arl*` (no editar a mano)

## MERCOSUR (22 de diciembre de 2026)

- Ventana propia (659 × 665, marco de la de la UE con cielo austral) que se abre con el botón común de las organizaciones (ver la fila de arriba): es la primera página de los países latinoamericanos (`mdr_mer_latam`) y los demás solo miran.
- Cinco pestañas: **Cargos** (presidencia pro tempore que rota en enero y julio por orden alfabético, y 8 cargos con candidatura), **Información** (tabla por socio, integracionismo 0 a 100, incumplimientos 0 a 12, campañas, pedir suspensión), **Parlasur** (bancas y 4 declaraciones), **Consejo** (votación en curso, convencer a un voto, suspendidos, fuerza de paz a Haití) y **Banco** (Banco del Sur, SUCRE, moneda común).
- **Lista de leyes** igual que la de la UE de MD: el botón es un `web_link` a un PNG que abre el navegador del juego, sin ventana propia.
- `herramientas/mercosur_mapa.py` dibuja `docs/leyes_mercosur_es.png` y `_en.png` (posiciones guardadas en `mercosur_mapa.json`) con 41 leyes en 6 categorías, requisitos y exclusiones;
- **las imágenes tienen que estar subidas a la rama `main` de GitHub** (`LINK` en `make_mercosur.py`): si cambia la tabla, volver a subirlas.
- Las leyes se proponen o derogan desde la lista de la pestaña Consejo (`global.mdr_mer_offer`).
- Todo sale de una sola tabla (`herramientas/mercosur_data.py`).
- Sin la ley de voto por mayoría rige el consenso (un «no» frena).
- Las leyes suman en un modificador dinámico (`mdr_mercosur_modifier`, variables `global.mdr_mer_m_*`).
- No duplica nada de MD: usa su lista de miembros, su modificador y sus invitaciones (las leyes 38 y 39 solo encienden sus marcas), y suspende y readmite con `MER_suspend_mercosur_member_effect` y `mercosur.92`. 40 eventos: aftosa 2001, última Copa Mercosur, papeleras, Lugo 2012 y Venezuela «por la ventana» con su vuelta en 2016, Uruguay y China, Itaipú, Haití, el Gaucho de 1987, el mate.
- IA: `mdr_mer_ai_vote`, `mdr_mer_ai_table` y `mdr_mer_ai_monthly`; con acontecimientos históricos las leyes salen en su fecha real y las que nunca existieron la IA no las propone, pero un jugador puede juntar los votos.
- **En las otras seis organizaciones pasaba lo mismo** (BRICS, Unión Africana, Golfo, OCS, ASEAN y Liga Árabe): salir no tenía vuelta. Mismo botón y misma regla desde `org_base.py` (`@_ask_back`, marca `@_ex`; admisión 92, o readmisión 91 si está suspendido y ya no rige la causa). UE, OTAN, OTSC y tratados sí tenían vuelta.
- **Volver al bloque (30 de diciembre de 2026, sin probar):** quien sale con el botón, un expulsado por la cláusula de MD, un suspendido o un fundador ve "Pedir el reingreso" en el lugar de "Salir del bloque": 75 de poder político, 180 días de espera, con elecciones y sin ser súbdito. Se vota como una readmisión (ley 91, 30 días; alcanza un sí si nadie se opone; sin socios entra directo). La IA que quedó afuera lo pide cada 410 días si su integracionismo pasa de 39. Antes solo quedaba la petición de MD, que exige una ley o un enfoque de Brasil. Efectos: `mdr_mer_ask_back`, `mdr_mer_readmit`; marca `mdr_mer_ex`.
- Pasada mensual solo sobre los socios.
- Sin probar en el juego
- **Archivos:** `herramientas/make_mercosur.py`, `mercosur_data.py`, `mercosur_eventos.py`; genera `mdr_mercosur*` (no editar a mano)

## Pulseada del Kremlin (22 de diciembre de 2026)

- Solo Rusia, sin tocar el árbol de MD.
- Servicios, Ejército y oligarcas con lealtad (0 a 100) y peso (suman 100): 10 decisiones y 17 eventos (almuerzo de julio de 2000, Yukos 2003, La Haya 2014, polonio 2006, guerra de los servicios 2007, Defensa 2012, marcha de la compañía 2023).
- Lealtad menor a 27: fugas y purgas; menor a 13 con más de 36% de peso: intento de golpe, que deciden las lealtades de los tres.
- Un golpe exitoso cuesta estabilidad y votos, no abre una guerra civil.
- Mueve también la opinión de las facciones internas de MD.
- Yukos no salta si el árbol de MD ya absolvió a su dueño.
- IA histórica.
- Sin probar
- **Archivos:** `herramientas/make_kremlin.py` genera `mdr_kremlin*`

## Capital de los Estados Unidos de Europa (28 de diciembre de 2026, sin probar)

- Catorce decisiones más en la categoría de MD, junto a la de Bruselas (París, Londres, Berlín, Viena, Roma, Madrid, Estrasburgo, Luxemburgo, Ámsterdam, Fráncfort, Praga, Varsovia, Lisboa y Atenas): 100 de poder político, tras el enfoque `USoE004`, solo estados propios y controlados que no sean ya la capital.
- Comparten la marca `USoE_capital_moved`, así se elige una sola.
- IA: peso menor que Bruselas, más el país fundador, nunca una ciudad en el frente
- **Archivos:** `mdr_usoe_capital_decisions.txt`, `mdr_usoe_capital_l_*.yml`

## ALCA 2005

- Noviembre de 2005: EE. UU. lo propone, MERCOSUR y Venezuela aceptan o rechazan.
- Aceptar da bonus 10 años y debilita el MERCOSUR; la IA rechaza en modo histórico
- **Archivos:** `mdr_alca*.txt`

## Prevención del 11-S

- Tres pistas (Kuala Lumpur, memorando de Phoenix, Moussaoui).
- Con las tres el complot se frustra y no hay guerra contra el terrorismo.
- La IA con acontecimientos históricos nunca invierte y siempre ocurre el ataque
- **Archivos:** `mdr_911*.txt`, `events/waronterror.txt`

## Posguerra (22 de diciembre de 2026)

- Cuando un país capitulado vuelve a estar en paz con el vencedor: financiar la reconstrucción (≈2,9% de su PIB al año por 5 años, influencia y acceso militar), ocupación barata (emboscadas, resistencia, salida a los 6 años) o retirarse (vacío de poder).
- El vencido acepta o resiste.
- Sin tocar la pantalla de paz; excluye Irak y Afganistán.
- Solo sobre `global.mdr_post_list`.
- Sin probar en el juego
- **Archivos:** `mdr_postwar*.txt`, `mdr_postwar_events.txt`

## Balcanes (22 de diciembre de 2026)

- Usa la yugonostalgia de MD (antes solo subía): sube con recesión o depresión y baja con la UE y la guerra entre ex repúblicas.
- Con más de 67 un jugador puede proponer una confederación suelta (la IA nunca).
- Kosovo: enviado de la ONU 2005, posiciones de Serbia, Kosovo, EE. UU. y Rusia, partición, autonomía o declaración (2008, con reconocimientos reales), La Haya 2010, Bruselas 2013, patentes 2022, Banjska 2023; KFOR (espíritu y garantía de EE. UU.).
- Montenegro se separa en mayo de 2006 (IA histórica).
- Parche de IA en `KOS_Referendum`.
- Sin probar en el juego
- **Archivos:** `mdr_balkans*.txt`, `mdr_balkan_events.txt`

## Carteles

- En Sudamérica los avances contra carteles de MD son más lentos (ver COMPATIBILIDAD)
- **Archivos:** `01_cartels_terror_scripted_effects.txt` (copia)

## Guerras de 2021 a 2026 (24 de diciembre de 2026)

- Las que faltaban, con fecha y final reales: tregua de Yemen, choques de 2022 (Armenia, Batken), Líbano 2024 y 2026, Goma, India y Pakistán, Israel e Irán (2025), Tailandia y Camboya (julio y diciembre), Pakistán y Afganistán (octubre de 2025 y febrero de 2026), Maduro, noreste sirio, Irán 2026 con EE. UU. y cierre de Ormuz, y Tigray otra vez.
- Las que no cambiaron fronteras son guerras del motor "limitadas" (espíritu `mdr_aft_limited`, frentes quietos y paz blanca en su fecha); los golpes de un día no son guerra del motor.
- **Ninguna termina antes de su fecha entre IA:** `rail()` marca a los dos bandos (`mdr_aft_rail@TAG`, `mdr_aft_scripted`), y **la IA frena sola, sin devolver estados por script** (24 de diciembre de 2026, a pedido del usuario;
- en la partida de ese día Azerbaiyán ocupó Ereván porque faltaba la orden contra Armenia): orden de no avanzar atada a la marca de cada guerra (`mdr_aft_quiet_*`), tope al llegar a lo que tomó en la realidad (`mdr_aft_goal_*`, Karabaj y Ucrania) y, si igual se pasa, espíritu `mdr_aft_overreach` para el que avanzó (ataque −83%, frente detenido) y `mdr_aft_counter` para el dueño, que contraataca y recupera provincia por provincia (`mdr_aft_rail_taken`, y `mdr_aft_rail_owned` una vez por día solo en los países con la marca).
- El juego no avisa cuando cambia una provincia, solo un estado.
- **Ningún territorio cambia de manos por script durante una guerra** (pedido del usuario, 25 de diciembre de 2026): antes de rendirse, un país recibe `mdr_aft_last_stand`.
- Lo ya ocupado el primer día no cuenta (`mdr_aft_first_line`).
- Las etapas de Ucrania cambian órdenes y espíritus, no el mapa.
- Azerbaiyán sí puede retener 1036 y 1037.
- Con un jugador adentro no hay topes y el alto el fuego se le ofrece por evento.
- **Rusia se prepara antes (25 de diciembre de 2026, sin probar):** desde noviembre de 2021 junta 37% del ejército en la frontera y 11% en Gómel, además de lo que pide el frente, con los blindados primero;
- pide menos tropas contra la OTAN y trata a Ucrania como próxima guerra con las mismas órdenes que usan el juego base y MD (`prepare_for_war`, `force_concentration_front_factor`, `force_build_armies`) (`mdr_aft_sov_border`, `mdr_aft_sov_front`);
- **la justificación la consigue con una cadena de eventos con fechas reales:** el 17/12/2021 publica sus exigencias (`ukr_dr`, `mdr_aft.76` y `.77` a EE. UU.), el 26/1/2022 llega la negativa y ahí recibe el objetivo de guerra y el acceso a Bielorrusia (`ukr_w`, `.78`), el 21/2 reconoce a Donetsk y Lugansk y el 22/2 van las exigencias finales a Ucrania (`ukr_dem`, `.79`).
- La IA siempre hace lo histórico;
- un jugador con Rusia, EE. UU. o Ucrania puede frenarla (`mdr_aft_ukr_deal`, marca `mdr_aft_no_ukr2`), y Ucrania queda neutral, sin poder entrar en la OTAN (`mdr_aft_ukr_neutral`, frenado en `mdr_nato_ai_gate`), hasta que rompa el acuerdo por decisión, un año después como mínimo (`mdr_aft_dec_neu`: Rusia recibe otra vez la justificación).
- Si firma EE. UU., Ucrania confirma o se niega (`.73`, `.74`).
- Antes, tres semanas antes de invadir, tenía 54 de 191 divisiones ahí y 33 en Pskov.
- **Línea de Ucrania (25 de diciembre de 2026, sin probar):** `mdr_aft_ukr_line` mira cada día provincias y no regiones: si Rusia pisa una región a la que no llegó en la realidad o rodea Kiev (`KYIV`), pierde el empuje 5 días (`mdr_aft_ukr_spent`) y Ucrania aguanta y contraataca (`mdr_aft_ukr_hold`).
- Sin desembarcos (`mdr_aft_sov_noinv`), Transnistria quieta, y la ofensiva general dura hasta el 5 de marzo.
- Desde el 30 de marzo (norte) y el 12 de septiembre (Járkov) Rusia saca tropas de ahí (`mdr_aft_sov_leave`) y Ucrania las concentra para recuperarlo peleando (`mdr_aft_ukr_free`); al sur va `mdr_aft_sov_south`.
- **Ucrania por etapas:** avance rápido, retirada del norte, sur y Lugansk, Járkov (el resultado depende de las tropas), anexión (30/9), desgaste desde noviembre y alto el fuego el **15 de enero de 2027** (fecha inventada: en diciembre de 2026 la guerra seguía);
- cada uno se queda con las regiones que controla ese día, y las dos repúblicas pasan a Rusia.
- Si algo la corta antes, se reanuda al mes.
- **También en el inicio de 2000**, desde agosto de 2020 y con la regla histórica (`BOTH` y `ONLY_2000`): solo si existen los países y se cumplen las condiciones; con cambios propios para Hamás (2007), Kabul (2021) y Assad (2024).
- Sin probar en el juego
- **Archivos:** `herramientas/guerras_2026.py` (tablas; la ejecuta `make_2020_after.py`), `guerras_2026.json` (lo lee `revisar_2020.py`)

## Irán sin Raisi y pacto de Riad (30 de diciembre de 2026, sin probar)

- Al final de `guerras_2026.py`, en los dos inicios: muerte de Raisi (19/5/2024, solo si en la partida es el presidente), segunda vuelta (5/7/2024: Pezeshkian o Jalili) y pacto saudí-pakistaní (17/9/2025: garantías mutuas y espíritu `mdr_aft_riyadh_pact`).
- MD mantiene a Raisi hasta su elección de marzo de 2025, con él de candidato: nuestra copia de `00_yearly_effects.txt` no la agenda si murió (`make_scenario_2020.py`).
- Los presidentes se cambian con los efectos de MD (`PER_scripted_effect_finish_election`, `PER_pezeshkian_idea`).
- Los sucesos nuevos con noticia van siempre al final del archivo: el número de cada noticia sale del orden y `imagenes_eventos.py` las nombra por número.

## Europa ante un cambio de rumbo de EE. UU. (28 de diciembre de 2026, sin probar)

- Cuenta si EE. UU. tiene gobierno nacionalista o emergente, declara una guerra sin provocación (a quien no sea un enemigo que tuvo de verdad ni esté atacando a otro; vale 3 años) o está fuera de la OTAN.
- Pasada mensual de una sola vez para el mundo.
- **Europa:** europeísmo de la UE +0,057 de golpe y +0,0063 por mes (+0,0113 si EE. UU. se fue), tope 93%; la IA se inclina por las votaciones de defensa, hacienda y federación, y a los 18 meses `mdr_ai_eu_union_blocked` se abre antes de 2045.
- **Salida de la OTAN:** los miembros reciben 3 espíritus de 5 años (inteligencia, mando y logística, rearme), cada uno se quita con una decisión (0,87% del PIB, 0,67% del PIB o subir el gasto militar); tensión +6,4; Rusia y China con `mdr_ea_window` y estrategias de presión.
- Al volver se deshace todo.
- La IA de EE. UU. vuelve sola cuando tiene gobierno occidental (en el acto si la sacó un cambio de gobierno, a los 4 años si se fue por decisión), así que `mdr_nato_join_due` ya no la incluye; con gobierno nacionalista o emergente puede irse y sus elecciones se cuentan como salgan.
- Sin ninguna de las tres cosas no cambia nada.
- Diagnóstico: evento `mdr_ea.90`, día 40 del inicio de 2000 (`Rumbo de EE. UU.`, 5 controles)
- **Archivos:** `mdr_ea*.txt` (a mano), bloques en `01_european_union_guis.txt`

## Facciones realistas

- La IA sigue el mundo real; un jugador (o una facción con líder humano) no tiene límites.
- **OTAN:** `can_join_NATO` (copia de MD con una línea) exige `mdr_nato_ai_gate`: miembros de 2000, fechas reales (Bulgaria, Estonia, Letonia, Lituania, Rumania, Eslovaquia y Eslovenia 2004; Albania y Croacia 2009; Montenegro 2017; Macedonia del Norte 2020; Finlandia 2023; Suecia 2024) y aspirantes oficiales (Ucrania, Georgia, Bosnia) libres desde 2027.
- En la fecha real la IA entra sola si es democrática o neutral y no está en guerra con la OTAN (solo con la regla de acontecimientos históricos).
- **OTSC:** una IA que no sea Rusia, Armenia, Bielorrusia, Kazajistán, Kirguistán, Tayikistán (o Uzbekistán desde 2006) sale.
- **BRICS y OCS nunca son facciones para la IA (25 de diciembre de 2026, `mdr_ai_bloc_blocked`):** la India los convertía en alianza, Rusia entraba y la OTSC se deshacía.
- **Facciones ficticias** (unas 60, lista `mdr_fictional_faction`) y **organizaciones reales antes de su fecha** (SCO 2001, UNASUR 2008, BRICS 2009): si el líder es IA y no hay humanos adentro, la facción se disuelve al crearse (`on_create_faction`) o en la pasada semanal.
- Plantillas genéricas, de multijugador y de zombis no se tocan.
- **Sin el DLC "No Compromise, No Surrender" (30 de diciembre de 2026, sin probar):** el juego les pone a todas las facciones `original_generic_faction_template` y no existen las plantillas, metas ni reglas de MD. `has_faction_template = faction_template_x` da siempre falso: para saber si alguien es de la OTAN u OTSC usar `mdr_in_nato` y `mdr_in_csto`. En ese caso (`mdr_faction_templates_lost`) la pasada semanal disuelve toda facción de la IA que no esté en `mdr_real_faction_leader`; una que no se puede reconocer se deja mientras la atacan.
- Por lo mismo, la OTSC perdía la regla de responder solo a ataques: la idea oculta `mdr_csto_defensive_only` frena a sus miembros mientras uno pelea una guerra ofensiva (`mdr_csto_on_war`, `mdr_csto_sync`; solo sin el DLC, porque con él la regla de MD ya lo hace; se levanta si atacan a un miembro, salvo durante la guerra de Ucrania; el dueño del que ataca queda libre, por Armenia y Artsaj; `CSTO_is_offensive` la apaga).
- Serbia e Irak: `$swaps` de `actualizar_arboles.ps1` cambia las plantillas por esos triggers.
- **Queda como es en MD sin el DLC** (archivos que no copiamos): modo zombis (la coalición no se reconoce), quién entra en la Gran Colombia, el espíritu de UNASUR y todas las metas de facción.
- **UE y euro (3 de diciembre de 2026):** `mdr_eu_ai_ok` (`mdr_eu.txt`): los 15 de 2000, ingresos reales (10 en mayo de 2004, Bulgaria y Rumania 2007, Croacia 2013), Reino Unido hasta el 31 de enero de 2020 (la salida solo se fuerza con la regla de acontecimientos históricos) y candidatos con negociación activa (Albania, Bosnia, Macedonia del Norte, Montenegro, Moldavia, Serbia, Ucrania) libres desde 2027;
- Turquía, Georgia e Islandia nunca.
- Se aplica en `ai_will_do` de `EU_apply_for_membership` y `EU_join_the_euro_decision` (copia de `EU_voting_decisions.txt` que hace `herramientas/actualizar_decisiones.py`) y en los enfoques de euro de Chequia y Polonia (`$patches` de `actualizar_arboles.ps1`);
- euro por fecha real (`mdr_euro_ai_ok`: Grecia 2001, Eslovenia 2007, Malta y Chipre 2008, Eslovaquia 2009, Estonia 2011, Letonia 2014, Lituania 2015, Croacia 2023, Bulgaria 2026; desde 2027 cualquier miembro).
- Cada mes una IA miembro sin ingreso real sale con `leaving_EU` de MD (`mdr_eu_ai_monthly`).
- **Más:** cada semana una IA miembro de la OTAN sin ingreso real sale (`NATO_leave`; cubre Feroe, Groenlandia, Austria, Irlanda, Chipre…) salvo si una OTAN con líder humano la admitió;
- OTSC con Uzbekistán solo de agosto de 2006 a junio de 2012;
- UNASUR se disuelve desde marzo de 2019 (`mdr_faction_too_early`);
- la Liga de Defensa Polar ya estaba en `mdr_fictional_faction`.
- Pendiente: listas de miembros de GCC, SCO, BRICS
- **Archivos:** `mdr_factions.txt` (triggers y efectos), `00_NATO_scripted_triggers.txt`
