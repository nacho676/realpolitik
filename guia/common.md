# common/: lógica y datos del juego

Los sistemas están en los otros archivos de `guia/` (índice en `CLAUDE.md`); los árboles, en `guia/arboles.md`. Anotar acá lo que sea de esta carpeta.

## Carpetas

| Carpeta | Qué hay |
|---|---|
| `common/scripted_effects/` | Toda la lógica. Un archivo `mdr_<sistema>.txt` por sistema (ver la tabla de sistemas). `mdr_00_core.txt` tiene las constantes globales, el registro de sistemas, el inicio de cada país (`mdr_country_init`) y la pasada semanal del mundo. `00_money_system.txt` es copia de MD con los ganchos de cultivos y edificios |
| `common/on_actions/mdr_on_actions.txt` | Calendario de todo: inicio, diario (solo jugadores), semanal, mensual y eventos del juego |
| `common/buildings/` | `mdr_buildings.txt` (edificios propios) y `00_buildings.txt` (copia de MD con 2 líneas) |
| `common/ideas/` | Leyes y espíritus propios, y la copia de `AA_law_economics.txt` (leyes de comercio) |
| `common/idea_tags/00_idea.txt` | Copia de MD con las categorías "Sociedad e Información" y "Economía y Seguridad" |
| `common/bookmarks/mdr_2020.txt` | Segundo escenario de inicio: 17 de agosto de 2020 (los dos archivos de MD no se tocan) |
| `common/decisions/` | Decisiones propias y sus categorías (`categories/mdr_categories.txt`) |
| `common/dynamic_modifiers/` | Modificadores dinámicos (contaminación, tamaño de yacimientos, edificios) |
| `common/scripted_triggers/mdr_triggers.txt` | Condiciones reusables: reglas activadas (`mdr_ammo_on`, etc.), sanciones, miembros de tratados, compra de munición de la IA |
| `common/scripted_guis/` | Etiquetas de construcción, tratados, multinacionales, venta de barcos, programa espacial, MERCOSUR, prisioneros, uranio y páginas de automatización |
| `common/scripted_localisation/` | Textos dinámicos (barra de munición, días hasta llenar o vaciar) |
| `common/game_rules/mdr_game_rules.txt` | Reglas de partida del grupo "Realpolitik" |
| `common/resources/mdr_resources.txt` | Recursos nuevos: uranio (9), granos (10), tierras raras (11) |
| `common/technologies/mdr_fertilizers.txt` | Rama de 10 tecnologías de fertilizantes |
| `common/ai_strategy/` | IA de edificios, minas, comida, uranio, tierras raras, topes de depósito, guerras (`mdr_war_ai.txt`) y frentes con fecha (`mdr_2020_after.txt`, generado) |
| `common/map_modes/` | Modos de mapa propios: contaminación, clima, suelos, IDH y, desde el 30 de diciembre de 2026 (sin probar), sanciones, cansancio de guerra, riesgo de deuda, radiación, garantías, Estados dependientes, bases aéreas y defensa antiaérea (textos en `mdr_map_modes_l_*.yml` y `mdr_map_modes_loc.txt`). Todos con `update_daily = no`: solo calculan al abrirlos |
| `common/modifier_definitions/` | 3 modificadores propios: producción de munición, pesca y depósitos de munición |
| `common/opinion_modifiers/` | Leyes de comercio cerradas, cierre de estrechos |
| `common/national_focus/` | Copias de MD (ver arriba) `mdr_demography.txt` (rama oculta de reformas demográficas) y los ocho árboles propios: `mdr_argentina`, `mdr_mexico`, `mdr_pakistan`, `mdr_mongolia`, `mdr_taiwan`, `mdr_sudafrica`, `mdr_vietnam` y `mdr_filipinas` (generados) |
| `common/terrain/00_terrain.txt` | Copia de MD con el terreno nuevo `mdr_arctic` |

## Calendario (`mdr_on_actions.txt`)

### Al empezar (`on_startup`)

- Si la partida empieza en 2020, primero `mdr_scenario_2020` (paz y mapa).
- Después: constantes, espacios de edificios ×1,5, yacimientos de uranio, edificios de desastres, zonas de peligro, tierras de cultivo, tierras raras, clima, desastres históricos pasados, inicio de cada país, mercados mundiales

### Cada día (todos los países)

- Cuenta de la pasada semanal y, solo en los países con una guerra con fecha, el freno de la IA (`mdr_aft_rail_owned`)

### Cada día (solo jugadores)

- Refresco de los paneles de MD, comida, munición, desalinizadoras, pestaña de tratados, alertas

### Cada semana (cada país, repartido)

- Cada país lleva su cuenta regresiva de 7 días (`mdr_week_cd`, `mdr_week_tick` desde `on_daily`, `mdr_week_pass.txt`) y su pasada corre el día que le toca, no todos el mismo día; el respaldo de inicio y la pasada global siguen en `on_weekly`.
- La pasada: respaldo de todo lo de inicio si faltó, ley de medios, leyes civiles, economía, militar, comida, munición, uranio, tierras raras, edificios, clima, comercio, deserción.
- Y una pasada global (`mdr_weekly_global`)

### Cada mes

- Desastres, tratados, reservas, dependencia del petróleo, sociedad, heridos; y por el mundo: desastres y clima

### Eventos del juego

- Cambio de control de un estado (capitulación), general derrotado (captura), bomba nuclear (consecuencias)

## Reglas de partida (grupo "Realpolitik" y "Realpolitik: caminos de la IA")

En el orden en que están en `mdr_game_rules.txt` (30 de diciembre de 2026, sin probar):

| Regla | Opciones |
|---|---|
| Mundo: histórico o dinámico (`mdr_rule_world_events`) | Histórico (por defecto: tratados, crisis y shocks de mercado en sus fechas reales, y la IA sigue la historia) o dinámico. Juntó "Acontecimientos internacionales" y "Shocks de mercado" |
| COVID | Histórico (por defecto), dinámico, original de MD, desactivado. También manda en los brotes de SARS, gripe A y ébola y en el panel de pandemia (desactivado: nada; dinámico: fechas al azar) |
| Desastres | Histórico, dinámico, desactivado |
| Noticias del mundo | Activadas (por defecto) o desactivadas |
| Comida, Clima, Munición, Estrechos | Activado (por defecto) o desactivado |
| Modo diagnóstico (solo pruebas), siempre la última | Desactivado o Activado (pruebas forzadas y control semanal de todo, en `game.log`). **Siempre automático:** las decisiones de prueba están ocultas desde el 25 de diciembre de 2026 |
| Caminos de la IA (grupo propio: `mdr_ai_paths_rules.txt` y `mdr_gore_rules.txt`, generados) | Uno por cada uno de los ocho países con árbol (histórico, alternativos o al azar) y la elección de 2000 en Estados Unidos |

La venta de barcos y las protestas y huelgas ya no tienen regla: están siempre activadas.

## Edificios propios (`common/buildings/mdr_buildings.txt`)

| Edificio | Tipo | Máximo | Efecto | Casilla de ícono |
|---|---|---|---|---|
| Mina de uranio | Estatal | 10 | +5 uranio por nivel (`state_resource_uranium`), hasta 10 con las 5 tecnologías de minería | 39 |
| Centro de alerta temprana | Estatal | 1 | Menos daño de desastres | 41 |
| Diques costeros | Provincial | 1 por provincia | Menos daño de tsunamis, tormentas e inundaciones | 57 (ícono propio) |
| Suelo cultivable | Marcador oculto | 1 | Permite tierras de cultivo | 43 |
| Tierras de cultivo | Estatal | 10 | +10 granos por nivel (`state_resource_wheat`) | 42 |
| Complejo de tierras raras | Estatal | 20 | +6 tierras raras por nivel (`state_resource_rare_earths`) | 44 |
| Desalinizadora | Estatal, costera | 1 | Mejora el suelo seco del estado | 46 |
| Planta de reciclaje | Estatal | 3 | +1 acero y +1 aluminio, baja la contaminación | 47 |
| Universidad regional | Estatal | 2 | +0,4% de investigación cada una (hasta 10) y crecimiento del estado | 49 |
| Acería eléctrica | Compartido | 2 | +4 acero con mucha energía | 50 |
| Centro de datos | Compartido | 5 | Mucho PBI, mucha energía; pide red de internet nivel 2 | 51 |
| Red inteligente | Compartido | 1 | Ahorra 15% de la energía de los edificios del estado (hasta 1,25 GW) | 52 |
| Puerto pesquero | Provincial, costero | 1 por provincia | Pescado para la comida | 54 |
| Depósito de munición fortificado | Provincial | 1 por provincia | +60.000 cajas de capacidad | 55 |
| Campus científico | Proyecto especial | 1 por estado | +7% a la instalación especial de su estado (hasta 3 por tipo) | 56 |

Además, pozo de petróleo y minas de hierro, aluminio y tungsteno (casillas 58 a 65): ver "Pozos y minas" en Sistemas. Las casillas 48 y 53 de la tira quedaron sin uso (complejo turístico y centro de ciberdefensa, borrados).
Trabajadores, PBI e impuestos de cada edificio: tabla al principio de `common/scripted_effects/mdr_buildings.txt`.
En las descripciones se escriben como en MD (`§Y12.4K§!`, `$§Y0.5B§!`), y `mdr_province_workers_k` guarda **personas** (1500, no 1,5) para que el juego no muestre "1.0"; el script lo divide por 1000. Trabajadores (11 de diciembre de 2026): en miles de personas por nivel, a escala de MD (de 1,5 a 88,6); cuantos más niveles tiene un edificio, menos por nivel (mina de uranio 12,4, tierras raras 11,8, tierras de cultivo 7,5, universidad 52,7, campus científico 88,6…). La reserva compartida de empleo tiene tope de 12% de la fuerza laboral. Las descripciones de los edificios (`mdr_phase3/5/6`) llevan esas cifras escritas a mano: actualizarlas si cambia la tabla. `nacho_edificios.py` conserva su propia escala.
Energía: `energy_use` de MD en `country_modifiers`, que el juego multiplica por nivel.

## Lo que aprendimos del motor (no repetir errores)

- **De la documentación de MD (24 de diciembre de 2026):** `NOT = { A B }` significa "no los dos a la vez"; para "ninguno" va `NOT = { OR = { A B } }` (se corrigieron 228 casos). El poder político se lee con `political_power` (`political_power_var` no existe y vale 0: por eso el antiterrorismo automático no actuaba). Una decisión repetible con azar necesita `fixed_random_seed = no`. `FROM.variable` dentro de una expresión matemática vale 0: copiarla antes a una temporal. El renglón "Supported Targets" de la lista oficial no es confiable: dice que `transfer_state_to` solo admite `THIS` y MD usa `ROOT` 260 veces.
- **Más de la documentación de MD:** un arreglo tiene como máximo 1000 elementos (después `add_to_array` no hace nada). Una ventana con contexto de estado o país elegido lleva `ai_enabled = { always = no }` si es solo para el jugador: si no, la IA la revisa en cada estado o país. En una decisión con objetivo, lo que solo mira a `ROOT` va en `target_root_trigger`. Para votar en la ONU de MD, leer antes `un-system-reference.md`: un voto mal cerrado traba todos los siguientes.
- **Número de un estado guardado en una variable:** no es el número: es `número ÷ 100000 − 10737,41824` (902 se guarda como −10737,40922). Sirve para `var:`, pero para escribirlo en un `meta_effect` hay que deshacer la cuenta.
- **Marcas con país (`marca@ROOT`):** el juego cambia `mdr_x@ROOT` por `mdr_xUKR`, **sin la arroba**, pero `mdr_x@UKR` escrito a mano queda con arroba: son dos marcas distintas y nunca coinciden (visto en un guardado, 25 de diciembre de 2026). Con el país a mano se escribe `mdr_xUKR`. Por esto no andaban el freno de las guerras, los acuerdos comerciales de 2020 ni algunos controles de la ONU. No da error en ningún registro.
- **`break_embargo`** con un ámbito (`PREV`) no hizo nada: escribir la etiqueta con un `meta_effect` (`[?variable.GetTag]`).
- **Consumo registrado como costo:** `country_resource_cost_<recurso>` en un modificador dinámico **se resta de `resource_produced@`** (medido el 24 de diciembre de 2026). Para saber lo producido hay que volver a sumarlo, como hacen `mdr_wheat_read` y `mdr_uranium_weekly`. Sin eso, medio mundo pasaba hambre, también en el inicio de 2000.
- **Variables temporales que se suman:** duran todo el efecto, también al pasar de un país a otro. Un total con `add_to_temp_variable` tiene que empezar en 0: MD no lo hacía con las compras de armas y se duplicaba en cada cuenta.
- **Traspaso de un estado en paz:** `on_state_control_changed` salta antes de que cambie el dueño, y `set_state_owner` no avisa. La superficie se rehace una hora después (`mdr_area.1`) y, de respaldo, cuando cambia la cantidad de estados.
- **Táctica preferida que se borra sola (error del juego con MD):** el juego solo conserva la que desbloqueó una doctrina o un script; las 44 que MD trae `active = yes` se borran enseguida, en el país y en los generales (visto en guardados: todas las que sobreviven están en `enable_tactic`). `herramientas/make_tacticas.py` genera `mdr_tactics.txt`, que las desbloquea una vez por país (`unlock_tactic`). **Correrlo después de cada actualización de MD.** Sin probar.
- **`ROOT` en la pasada mensual de la IA** es el país del `on_action`, no el que actúa: un efecto que usan el jugador (ventana) y la IA (pasada mensual) va con `PREV` o `THIS`.
- **Rendimiento del script:** no sacar y volver a poner modificadores de opinión con todos los países cada semana (el juego recalcula las relaciones). Guardar en un arreglo a quién se le puso y tocar solo lo que cambió.
- **Recursos de edificios:** `local_resources_<recurso>` en un edificio da un número fijo que la infraestructura **no**
  multiplica. Para que escale, usar `state_modifiers = { state_resource_<recurso> = N }`: es instantáneo y se multiplica.
  `local_resources_<recurso>_factor` dentro de un edificio no funcionó.
- **Limitar dónde se construye:** la única forma que funciona es un edificio marcador con `is_buildable = no` y
  `only_display_if_exists = yes` más `building_prerequisite` en el edificio real. El límite por terreno
  (`buildings_max_level` en `00_terrain.txt`) no frena edificios estatales. `hide_if_missing_tech` no esconde el
  marcador: lo muestra como "requiere tecnología" con máximo 0.
- **Juntar divisiones en paz:** en `put_unit_buffers`, `subtract_fronts_from_need = yes` descuenta las que ya están en un frente (probable causa de que Rusia no se concentrara en 2022): va en `no`. Las fronteras con países hostiles piden tropas aunque haya paz: bajarlas con `front_unit_request` negativo.
- **`global.month` de MD empieza siempre en 1** y suma uno por mes: en 2020 se pone en 8 al empezar (`mdr_on_actions.txt`, 25 de diciembre de 2026, sin probar).
- **`on_startup` no tiene país:** un `if` con condiciones puesto directo en `effect` falla en silencio; va dentro de `random_country`.
- **No quitar por script una instalación de proyectos especiales** (`naval_facility`, `land_facility`, `air_facility`, `nuclear_facility`): `remove_building` deja una baja pendiente y, si el país ya no la tiene en su lista de programas, el juego se cierra en el cambio de día sin línea en `error.log` (25 de diciembre de 2026, Montenegro; en dos partidas anteriores no había pasado).
- **No hay aviso de construcción terminada:** no existe un `on_action` para eso. Lo que depende de un edificio tiene que
  estar en el propio edificio; un script diario siempre llega un día tarde.
- **Opinión comercial:** el modificador con `trade = yes` sobre la opinión de otro país hacia nosotros bloquea lo que nos
  vende. Para cortar las dos direcciones, aplicarlo de los dos lados, como el embargo de MD.
- **Leyes con requisito de nivel anterior:** llevan `cancel_if_invalid = no`, si no el juego las revierte solas.
- **Categorías de investigación:** una que no está en `technology_tags/00_technology.txt` no da error en el modo normal (solo arrancando con `-debug`) y deja a la investigación sin bonificaciones.
- **IA:** la lógica de frentes y movimiento de divisiones es del programa del juego. Se puede ajustar con parámetros
  globales (`NDefines.NAI` en `zz_mdr_defines.lua`) y con estrategias condicionales (`ai_strategy`), no más.
