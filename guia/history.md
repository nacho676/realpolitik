# history/: países, unidades y estados

El inicio de 2020 está en `guia/inicio-2020.md`. Anotar acá lo que sea de esta carpeta.

## Carpetas

| Carpeta | Qué hay |
|---|---|
| `history/countries/`, `history/units/` | Copias de MD: 226 archivos, con el bloque de 2020 de 225 países (`make_scenario_2020.py`), de las que 21 llevan además proyectos especiales o tecnologías de 2000 que MD no da (`actualizar_historias.py`) |
| `history/states/` | 83 copias de MD con el bloque de 2020, 33 estados nuevos del Ártico y la Antártida (1251 a 1283), y 2 estados de MD modificados |

## Lo que aprendimos del motor (no repetir errores)

- **Enfoques en `history/`:** `complete_national_focus` ejecuta la recompensa durante la carga. Si recalcula la economía (`ingame_update_setup`), el juego se cierra sin línea en `error.log`. Fuera de `history/` funciona, pero le muestra el aviso al jugador. `add_resource` no se puede usar en la carga: el juego lo saltea y deja una línea en `error.log` (16 en el inicio de 2020, a propósito: la economía de 2020 ya pone la producción real).
- **Un enfoque pasado no se saltea si su excluyente se puede elegir** (22 trabados y 64 más colgados de ellos solo en China, 24 de diciembre de 2026; hipótesis por estadística, sin confirmar en el juego). `make_scenario_2020.py` cierra la alternativa con `mdr_2020_open_road` en su `available`. **No alcanzó:** en la partida siguiente pasaron 395 con alternativa y se trabaron 22, sin otra diferencia. Esos 22 (`STUCK`) se dan por hechos en la historia y su recompensa solo corre en el inicio de 2000.
- **Divisiones que desaparecen el primer día:** el país no tiene hombres para sus aviones y divisiones juntos y el juego las disuelve. Se arregla con `MEN` en `ejercito_2020.py`.
- **Estabilidad y impuestos:** MD resta un punto de estabilidad por cada punto del impuesto a la población. En 2020 `mdr_2020_stability` sube la base una vez, el día 1.
- **Experiencia militar:** `army_experience = N` pasa por los modificadores del país (Ucrania recibe 40%). Para llegar a un número exacto hay que repetir la suma de lo que falta.
