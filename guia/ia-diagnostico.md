# Sistemas: IA y diagnóstico

Al cambiar algo de estos sistemas, anotarlo acá (no en `CLAUDE.md`). Índice en `CLAUDE.md`.

## IA

- **Un solo nivel, sin opción y sin trampas (30 de diciembre de 2026, pedido del usuario; probado ese día en 2000 hasta noviembre).** Se borraron la regla de partida `mdr_rule_ai` y los triggers `mdr_ai_improved` y `mdr_ai_expert`. Todo vale siempre para la IA.
- **Parámetros** (`zz_mdr_defines.lua`): avances cortos, guarnición en el frente, atacar solo descansada y equipada, motorizar al 93%, no esperar los planes del jugador (3,7; el juego trae 50) ni los de un aliado más grande (1,1), y decidirse antes con superioridad (0,73; MD 0,1).
- **Posturas** (`mdr_war_ai.txt`), según `mdr_ai_side_ratio` = divisiones propias y de quienes pelean de nuestro lado ÷ divisiones de todos los enemigos (`mdr_ai_side_weekly`, semanal): más de 1,43 ventaja (planes equilibrados, concentración +29); de 0,57 a 1,43 pareja (cuidadosos, +11); menos de 0,57, munición en nivel 2 o rendición desde 33%, aguantar con contraataques locales; sin munición, nada. Con combustible se ordena atacar si el país solo ya es más fuerte que sus enemigos: `enemies_strength_ratio` < 0,63 con planes equilibrados, y < 0,87 con cuidado.
- **No dejar casi todo en manos del motor:** en la primera partida se forzaba solo por debajo de 0,43 y la IA peleó menos que antes (ordenó atacar en 13% de los meses de guerra, contra 24 a 27% en las partidas viejas; bajas por mes 0,10 contra 0,12 a 0,14). MD vuelve muy tímido al motor. Los valores de ahora darían 22% con los mismos datos; falta otra partida.
- **`enemies_strength_ratio` no cuenta aliados** (medido en los registros: enemigos ÷ divisiones propias). Con él, la IA pasaba entre 52% y 73% de sus meses de guerra sin avanzar; Yemen no atacaba aunque peleara junto a Arabia Saudita.
- **`execute_order` en `front_control` pisa la decisión del motor frente por frente** y su pausa por combustible: ponerlo solo cuando se quiere mandar.
- **Prioridad −90:** muchas reglas de frente de MD no tienen prioridad (valen 0) y las nuestras generales les ganaban. Una regla general nueva va siempre por debajo.
- **Coalición de vecinos** (`mdr_ai_world_monthly`, mensual): contra quien controla 1,7 veces sus estados iniciales y al menos 5 que no son núcleos suyos (recuperar lo propio no cuenta). Los vecinos quedan en `mdr_ai_contained_by`, y al achicarse el conquistador se suma lo mismo con el signo contrario, porque `add_ai_strategy` se acumula.
- **Seis reglas más (30 de diciembre de 2026):**
  - *Frente vacío* (`mdr_ai_war_undefended`, prioridad −80): si más del 57% de un frente son estados sin ninguna división enemiga, avanza por los puntos débiles.
  - *Primer golpe* (−70): atacada por alguien con 1,23 veces sus divisiones (`mdr_ai_first_blow`, `on_war_relation_added`), aguanta 60 días, salvo que su bando sea más fuerte.
  - *Sin armas* (−75): menos de 57% de los fusiles que necesita y nada en depósito, no hace ofensivas.
  - *Su tierra primero*: con rendición mayor de 7% manda divisiones a los frentes de sus núcleos (+31) y las saca de los lejanos (−23), hasta bajar de 3%.
  - *Ayudar al aliado* (`mdr_ai_aid_monthly`, mensual): a quien pierde territorio, los que pelean en su misma guerra le mandan equipo (`send_lend_lease_desire` 130) y divisiones (+19). Nunca un país de afuera de la guerra ni en las guerras con fecha (`mdr_aft_scripted`). La lista `mdr_ai_helped_by` sirve para quitar el valor al terminar.
  - *Marina*: con 1,7 veces la fuerza naval enemiga y combustible, más patrullas y flota de choque; con menos de 0,43, no las saca. En `naval_mission_threshold` un valor negativo es **más** misiones.
- **Orden de las reglas de frente:** guerras de 2020 y milicias (900 o más), las de MD (0 a 100), sin munición (3), primer golpe (−70), sin armas (−75), frente vacío (−80), posturas (−89 y −90).
- También: defensa de la capital, equipar antes de crecer, fábricas militares si falta munición, pocos búnkeres, pedir la paz cuando pierde (evento al jugador), y peso de IA en leyes, tratados, política económica, diques y alerta temprana.
- **Mods de IA comparados** (Expert AI, Smarter Ai, Sheep's, Frontline AI): ninguno sirve con MD (pisan archivos o usan equipos de la Segunda Guerra Mundial). Se tomaron ideas, no archivos.
- **Qué mirar en la partida:** la línea "Posturas" y las coaliciones en `revisar_logs.pl`; que "aguantar" baje de 45% en 2000; y que Ucrania, Yemen y Congo no cambien de golpe.
- Con la regla de diagnóstico, cada mes una línea `MDR AI guerra` por país en guerra, resumida por `revisar_logs.pl` en "IA en guerra".
- **Límites solo para la IA (3 de diciembre de 2026; un jugador no tiene ninguno, se mira `is_ai` al momento, también si cambia de país):** (1) una IA solo hace títere por influencia en 13 pares reales (`mdr_ai_puppet_pair`; sin Bielorrusia ni Corea del Norte);
- (2) una IA no integra Bielorrusia con Rusia antes de 2035 (`mdr_ai_blr_sov_blocked`: dos decisiones de `Union State.txt` y dos enfoques de `05_russia.txt`, este por la lista `$patches` de `actualizar_arboles.ps1`; crear el Estado de la Unión no se tocó);
- (3) una IA no inicia el voto de los Estados Unidos de Europa (agenda 111) antes de 2045 (`mdr_ai_eu_union_blocked` en los `ai_weights` de `01_european_union_guis.txt`). (4) hasta 2030 gana el partido que de verdad gobierna en esa fecha (la elección sigue ocurriendo): a los 12 días de empezar la campaña (`on_new_term_election`) el evento oculto `mdr_ai.3` corre `mdr_ai_election_hold`, que toma el partido real de `mdr_ai_election_target` (tabla por país y fecha en `mdr_ai_elections.txt`, generada por `herramientas/make_ai_elections.py`;
- hoy 103 países de Europa, América, Asia, África y Oceanía (India, Indonesia, Filipinas, Tailandia, Sudáfrica, Ghana, Bolivia, Irlanda, Serbia…;
- los partidos únicos como ANC, FRELIMO o MPLA van fijos con una sola fila);
- un país sin fila no se toca: MD cuenta su voto solo;
- después de la última fila de un país con tabla gana el partido en el poder;
- el trigger `mdr_ai_election_listed` sale del mismo generador) (los índices se verificaron contra los nombres de partido que MD da a cada casilla en `localisation/english/MD_politics_view_parties_l_english.yml`, claves `TAG.<ideología>`: casilla 1 conservador, 2 liberal, 3 socialdemócrata, 5 izquierda radical, 12 a 19 grupo neutralidad, 20 a 22 nacionalista;
- Argentina por ejemplo tiene PJ en la 13, Partido de la Victoria en la 6 y La Libertad Avanza en la 16;
- donde MD no trae el partido real, como Macron, el país queda sin fila) y repite un empujón chico (peso x1,29 dentro de su bloque y +0,037 al bloque) hasta que el conteo de MD (`hold_elections`) lo dé ganador solo;
- MD cuenta a los 14 días.
- Países con elecciones propias (sin la marca `elections_in_progress`) no se tocan.
- Sin probar en el juego (5) **Particiones que no ocurrieron (3 de diciembre de 2026):** `mdr_split_locked` (`mdr_partitions.txt`) protege a Irán, Pakistán, Turquía, Grecia y Nepal siempre, a Libia hasta el 15 de febrero de 2011 y a Birmania hasta el 1 de febrero de 2021.
- Una guerra civil que empieza en una IA protegida se pelea, con los rebeldes de la IA (los que perdieron en la historia) debilitados en tres niveles según su fuerza frente al gobierno (`mdr_split_weak_rebels_1` a `_3`, solo sube) para que gane el gobierno (`on_declare_war`: `mdr_partition_civil_war`).
- Sin tope de tiempo (pedido del usuario).
- **No suponer qué bando queda con la etiqueta real** (hasta el 29 de diciembre de 2026 se suponía que los rebeldes, y ganaban ellos al instante en Siria, Turquía y Libia): el gobierno se reconoce por la ideología anotada en paz (`mdr_split_remember`, semanal y al iniciar el país);
- si ningún bando coincide, no se toca nada.
- Sin probar; y cada semana el padre IA anexa a los desprendimientos sueltos (SAZ, BLC, LOR, IKR y ARA de Irán; PKK de Turquía; TTP de Pakistán; CRE de Grecia; CYR de Libia; NPM de Nepal desde 2007; `mdr_partition_weekly`).
- Si un humano está en guerra con el padre no se toca (podría ser obra suyo).
- No se bloquea la invasión de Irak (D03 es el Irak nuevo, la guerra real es de 2003) ni Malí 2012 (real).
- Sin probar. (6) **Formables:** `mdr_formable_ai_blocked` (`mdr_formables.txt`) pone factor 0 al final de los 183 `ai_will_do` de `formable_nation_decisions.txt` hasta 2030 (lista blanca vacía en `mdr_formable_ai_whitelist`); frena `USNA_integrate_*` (Canadá y México) y `SOU_integrate_PAR` (Paraguay→Brasil).
- Pakistán→China era el títere por influencia, que ya frena `mdr_ai_puppet_pair`. (7)
- **Frente de Ucrania:** `common/ai_strategy/mdr_front_ukraine.txt` (escrito a mano) suma `front_control` y `front_unit_request` en las dos direcciones durante Crimea (2014) y la invasión de 2022, ejecución cuidadosa, sin forzar el resultado. (8)
- **Partidos de 2000:** las tablas iniciales de MD son razonables (Colombia 52% conservadores y 48% socialistas; Corea sin Hermandad Musulmana);
- lo absurdo sale de elecciones posteriores, que ya cubre `mdr_ai_election_hold` (por defecto gana el partido en el poder).
- Se sumaron Uruguay, Singapur y Suiza a `make_ai_elections.py`. (9)
- **Árboles de Irán y Birmania (3 de diciembre de 2026):** 9 enfoques de guerra y anexión de `05_iran.txt` (invadir Irak, Qods, alauitas, Bahréin, Ansar Allah, Ormuz, Azerbaiyán, Gran Satán, Nuevo Amanecer) quedan en factor 0 para la IA hasta 2030 (`mdr_ai_hist_war_blocked`), igual que `ARM_return_to_western_armenia` de Armenia (29 de diciembre de 2026, sin probar: se vio a Armenia ocupando casi toda Turquía), y `BRM_cede_power_to_the_nld` hasta el 30 de marzo de 2011 (`mdr_ai_brm_civil_blocked`).
- Van en la lista `$focusPatches` de `actualizar_arboles.ps1`, que busca el enfoque por id e inserta el modificador al principio de su `ai_will_do`.
- Sin probar. (10)
- **Guardia de guerras: ELIMINADA (11 de diciembre de 2026).** Se borró todo el calendario histórico de guerras de la IA (guardia IA–IA en `on_declare_war`, barrido de guerras vencidas, estrategias `mdr_hist_block_*` que bloqueaban declarar guerra hasta 2028, roles de perdedor/ganador con sus modificadores dinámicos, regla de partida "Guerras de la IA" y `make_war_calendar.py`): las guerras de la IA vuelven a depender solo de MD y de los límites propios que siguen (puppets, particiones, formables, árboles de Irán/Birmania). (11)
- **Milicias (30 de diciembre de 2026, sin probar):** en una partida Al-Shabaab se quedó con Somalia y después con Etiopía, Sudán, Sudán del Sur y Darfur como títeres. Venía de MD: `SOM.txt` le da "conquistar Etiopía" con 100 y la IA de paz general quiere títeres (125). `ai_strategy/mdr_militias.txt` le saca esas metas a Al-Shabaab (y a una Somalia más débil que Etiopía) y le hace sostener la frontera sin avanzar fuera de tierra somalí; `peace_conference/ai_peace/mdr_militias.txt` prohíbe a toda milicia de la IA hacer títeres o imponer gobiernos, y a las yihadistas tomar estados sin núcleo ni reclamo (el Estado Islámico queda afuera a propósito). Condiciones: `mdr_is_militia` y `mdr_is_jihadist`. En el mismo archivo, `mdr_small_no_puppets`: ningún país de la IA por debajo de potencia regional hace títeres en una paz por el deseo general de MD.
- **Guerra contra el terror (3 de diciembre de 2026):** MD maneja las invasiones de Afganistán e Irak como decisiones del jugador (150 a 200 de poder político cada una) y la IA de EE. UU. nunca las tomó (en un save de 2003 el Talibán seguía y no había guerra de Irak).
- `mdr_wot_push` (`mdr_wot_push.txt`, semanal) hace que la IA de EE. UU. declare `topple_government` al Talibán desde el 7 de octubre de 2001 y a Irak desde el 20 de marzo de 2003 (si Saddam gobierna), y pone las marcas `USA_wot_enduring_freedom` y `USA_wot_iraqi_freedom` para que la cadena de MD no corra otra vez.
- Escribe `MDR WOT: USA invades ...` en el log.
- Sin probar. (11b) **Embargos: sistema propio ELIMINADO (11 de diciembre de 2026, decisión del usuario):** ya no hay efecto que levante embargos por déficit (`mdr_ai_embargo_monthly`, `mdr_ai_lift_embargo` y su evento);
- el motor decide solo (defines `EMBARGO_*`). (12) **Correcciones de la corrida de 30 años (4 de diciembre de 2026, sin probar):** la OTAN readmite a fundadores (TUR, LUX, ISL, CZE) y la OTSC a UZB (2006–2012) y KGZ;
- respaldo semanal de guerras civiles en `mdr_partition_weekly` (el padre IA anexa a los rebeldes con la etiqueta real) y Siria protegida hasta el 15 de marzo de 2011;
- `mdr_partition_world` (semanal global): Rusia integra Chechenia desde 2003, Afganistán absorbe al Talibán desde mediados de 2002 hasta agosto de 2021, Kurdistán queda títere de Irak desde 2005;
- la IA no usa las decisiones y enfoques de restaurar Yugoslavia ni el pacto de defensa del Magreb (que anexaba Marruecos, Túnez, Libia y Mauritania) antes de 2030;
- la IA no vota las agendas 110, 111 ni 112 de la UE antes de 2045;
- la crisis fronteriza India–Pakistán (que movía estados) no corre entre dos IA antes de 2030 (copia de `99_RAJ_scripted_triggers.txt` con una condición en `pak_raj_border_pair_valid`).
- **Corrida de 21 años (5 de diciembre de 2026, sin probar):** Luxemburgo, Islandia y Chequia entraban a la OTAN y MD los sacaba (`leave_NATO` de MD saca a toda IA con gobierno no democrático, y sus partidos de etiqueta neutral cuentan así) en bucle (101 readmisiones de Luxemburgo);
- `actualizar_decisiones.py` ahora copia `NATO.txt` con `mdr_nato_stay_ai` (miembro real, IA, antes de 2030).
- El diagnóstico dejó de marcar como falla el faltante de uranio y tierras raras (es el recurso que de verdad falta) y el tope del shock de tierras raras sube a 4,2 (el de 2010 apunta a 4).
- **Segunda tanda (4 de diciembre de 2026):** los Balcanes: la ruptura de Bosnia (2006) salía de las misiones `BOS_srpska_declares_independence` y `BOS_croats_declare_independence` de MD (se activan solas con estabilidad menor a 0,3), así que `actualizar_decisiones.py` copia `Bosnia.txt` y agrega `NOT = { mdr_formable_ai_blocked = yes }` a su `activation`;
- Yugoslavia la restauró un enfoque de Montenegro, así que Serbia, Kosovo y Montenegro (`*_restore_yugoslavia`) quedan en la lista `$focusPatches`.
- Estados Unidos de Europa: el cambio de banderas de 2019 era la decisión `EFS_update_flag` (MD, `ai_will_do` 10000), que solo se ve con la bandera global `european_federation`, que pone la agenda 112 del consejo; el bloqueo de la IA cubre ahora las agendas 110, 111 y 112.
- Pakistán perdía estados 420, 563, 573 y 426 por `pak_raj_border_crisis.3` (la crisis fronteriza).
- Irak: `mdr_wot_push` ahora repite el armado de MD (marcas `IRQ_war_with_america` e `IRQ_iraq_war_ongoing`, `IRQ_MNF_setup`, eventos de Kurdistán) para que al caer Irak corra el gancho de MD que lo hace títere de EE. UU. (`iraq_war.9`, `autonomy_fifty_first_state_iraq`, vuelve a ser independiente por `iraqi_MNF.170`);
- sin esas marcas Irak quedaba independiente.
- Afganistán: AFG (Alianza del Norte) absorbe a TAL desde el 15 de enero de 2002 si EE. UU. ya invadió.
- Partidos: tabla de elecciones con Egipto, Argelia, Marruecos, Túnez, Uganda, Sudán, Togo, Camerún, Chad y Birmania (`make_ai_elections.py`, las posiciones salen de los comentarios de `party_pop_array` de `history/countries` de MD).
- **Archivos:** `mdr_ai.txt`, `mdr_war_ai.txt`, `mdr_ai_events.txt`, `zz_mdr_defines.lua`, `mdr_triggers.txt`, `mdr_partitions.txt`, `mdr_eu.txt`, `mdr_formables.txt`

## Diagnóstico de la IA de guerra (30 de diciembre de 2026, corrido ese día en 2000)

- Automático con la regla de diagnóstico, sin tocar nada.
- **Los dos inicios, día 20 y cada 30:** que toda IA en guerra tenga calculada la fuerza de su bando y que no quede ayuda vieja en países en paz.
- **2000, día 146:** hace pasar a un país por conquistador, mira que los vecinos se unan y que la unión se deshaga.
- **2000, días 147 a 155:** una guerra corta entre tres IA (Perú, Ecuador y Colombia; si no sirven, Bolivia, Paraguay y Chile; después Tailandia, Laos y Vietnam; o Nigeria, Benín y Ghana). Mira el primer golpe, que el bando cuente al aliado, que el aliado ayude al que pierde y que la ayuda se corte; después hace la paz y comprueba los estados. Conviene no jugar con ninguno de esos países.
- **Todos los meses:** la línea `MDR AI guerra` suma postura, armas, primer golpe, ayuda, marina y cuántos estados enemigos vecinos están vacíos. `revisar_logs.pl` comprueba que cada postura coincida con sus números, dice si "aguantar" baja de 45% y si los países con el frente enemigo vacío ganan estados.
- **Lo que no se puede leer:** qué regla de `ai_strategy` está usando el motor (no hay condición para eso y los guardados no lo dicen). "Frente vacío", "sin armas", "su tierra primero" y la marina se juzgan solo por esos números.
- **Primera corrida:** 31 bien y 1 falla (el primer golpe de Perú a Ecuador no figuró marcado al día siguiente, aunque el 1 de junio sí, y en el guardado de noviembre las marcas están de a pares). Causa sin encontrar: el control se partió en dos y cada primer golpe deja su línea en el registro.
- **"Aguantar" bajo no alcanza para decir que mejoró:** mirar también la línea "ordena atacar" y las bajas por mes.
- Final: `MDR DIAG IA FIN`.
- **Archivos:** `herramientas/make_diag_ia.py` genera `mdr_diag_ia.txt` y `mdr_diag_ia_on_actions.txt`

## Diagnóstico de guerras, OTAN, comida, dinero y enfoques (24 de diciembre de 2026)

- Automático, sin tocar nada.
- **Los dos inicios:** el día 3 el juego contesta qué guerras tocan la zona de la OTAN; cada 14 días, hambre (más de 11 países con 20% sin comer es falla) y tesoros mayores que el PIB.
- **2020:** cada 30 días, guerras con fecha cortadas antes o que siguen después; el día 32, cuántos enfoques viejos quedaron pasados por país; cada avance frenado queda como `SUCESO|frente_frenado` y la capital devuelta como `SUCESO|estado_devuelto`.
- **2000, días 238 a 299:** provoca siete guerras nuevas, espera seis días, mira que nadie pierda un estado y las termina;
- corre Ucrania entera por etapas;
- y ataca al Reino Unido con Argentina y a Polonia con Rusia para contar quién entra;
- después cierra durante tres días todas las guerras nuevas del bando atacante, también las de aliados que entraron solos (Kazajistán), y comprueba que no quede ninguna.
- Las que ya estaban se respetan (marca `mdr_dg_old@`).
- Líneas `MDR DIAG ... Guerras`, final `MDR DIAG GUERRAS FIN`.
- **Correrlo después de `make_2020_after.py` y `make_scenario_2020.py`.** Sin probar en el juego
- **Archivos:** `herramientas/make_diag_guerras.py` genera `mdr_diag_guerras.txt`; lo leen `revisar_logs.pl` y `revisar_2020.py`

## Diagnóstico de lo nuevo y de todas las opciones (24 de diciembre de 2026)

- **Novedades** (`make_diag_novedades.py`): bienvenida, caminos de la IA y arsenales (días 2 y 4, los dos inicios);
- presupuestos, rebeldes, Artsaj, superficie y gasto extraordinario de todos los países (días 35, 100 y 161, los dos inicios);
- y, en 2000, días 160 a 162, fuerza y deshace: crisis de deuda y salida, precios fijos, salto de PIB, costo exacto de las leyes sobre multinacionales, desarrollo humano, y las exigencias de guerra, nuclear, embargo, estrecho, gobierno y ejército del ultimátum.
- Final: `MDR DIAG NOVEDADES FIN`.
- **Opciones** (`make_diag_opciones.py`), 2000, días 301 a 304: ejecuta 766 de las 782 opciones de los eventos que no son de los ocho árboles (los eventos solo de 2020, la ONU y los ultimátums quedan para sus pruebas); quedan afuera las que declaran guerras, mueven fronteras o necesitan a quien las mandó.
- Final: `MDR DIAG OPCIONES FIN`.
- `revisar_logs.pl` muestra la cobertura por sistema y el error de cada opción.
- No mira ventanas, íconos ni textos.
- Los guardados del final no sirven para medir economía.
- **Correr `make_diag_opciones.py` después de cambiar cualquier evento propio, y `make_diag_novedades.py` después de `caminos_ia.py`.** Sin probar en el juego
- **Archivos:** `herramientas/make_diag_novedades.py`, `herramientas/make_diag_opciones.py`; generan `mdr_diag_novedades*` y `mdr_diag_opciones*`

## Diagnóstico ampliado de 2020 (23 de diciembre de 2026)

- Con la regla de diagnóstico y solo en el inicio de 2020.
- El juego anota hechos en `game.log`: una foto de cada país (38 datos: líder, partido, economía, tropas, comida, munición…) y del mundo los días 1, 8, 31 y después cada 30 (`MDR 2020 FOTO` y `MUNDO`), y cada guerra, paz, capitulación, anexión, golpe, elección o cambio de facción (`MDR 2020 SUCESO`).
- `revisar_2020.py` los juzga afuera: los cruza con `error.log` entero, los guardados automáticos en texto (espíritus, enfoques, investigaciones, divisiones, guerras, misiones, eventos pendientes) y las tablas `*_2020.py`, y dice qué está mal, dónde y qué archivo lo arregla.
- También lista los eventos, enfoques y decisiones ejecutados, marca los de 2000 a 2019, los que tenían que salir y no salieron y los repetidos.
- **Nuestros eventos dejan registro gracias a `herramientas/anotar_eventos.py`: correrlo siempre después de regenerar cualquier archivo de eventos** (los generadores no escriben esas líneas).
- Los límites están en `judge()`: se afinan sin volver a jugar.
- **En 2020 no corren las pruebas forzadas** (munición a cero, guerras y desastres provocados), para no ensuciar lo que se mira; siguen en el inicio de 2000.
- Analizador probado con registros y un guardado armados a propósito; el registro dentro del juego, sin probar
- **Archivos:** `herramientas/make_diag_2020.py` genera `mdr_2020_diag.txt` y `mdr_2020_diag_on_actions.txt`; `herramientas/revisar_2020.py` escribe `herramientas/informe_2020.md`

## Diagnóstico de lo más nuevo (25 de diciembre de 2026, sin probar en el juego)

- Parte del diagnóstico de siempre (Activado), todo automático; no hay modo aparte, a pedido del usuario.
- **Inicio de 2000, días 2 a 14:** fuerza la cadena rusa entera (exigencias, justificación, neutralidad y bloqueo de la OTAN) y los nueve ultimátums, primero como los decide la IA y después aceptándolos todos, con los cinco cambios de gobierno mirados a los 2 y a los 5 días.
- **Inicio de 2020, sin forzar nada:** a los 8 días, tácticas preferidas, mes interno, OTSC y organizaciones;
- de noviembre de 2021 a febrero de 2022, si Rusia llega lista (exigencias, justificación, divisiones en la frontera, OTSC viva, BRICS sin facción, guerra en fecha y OTAN afuera);
- y 20 días después de cada ultimátum, si terminó como en la historia.
- Sirve en una partida guardada.
- `revisar_logs.pl` lo resume.
- No mira ventanas ni si la táctica elegida se queda (no hay forma de leerlo por script)
- **Archivos:** `herramientas/make_diag_recientes.py` genera `mdr_diag_recientes*` (no editar a mano; correrlo después de `make_ultimatos_historicos.py`, `make_2020_after.py` o `make_orgs.py`)

## Diagnóstico

- Decisiones de prueba (ocultas; las lee `make_diag_auto.py`) y registro con la regla de diagnóstico
- **Archivos:** `mdr_diagnostics_decisions.txt`
