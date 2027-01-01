# events/: eventos

Anotar acá lo que sea de eventos; qué hace cada sistema va en `guia/`.

## Carpeta

| Carpeta | Qué hay |
|---|---|
| `events/` | Eventos propios `mdr_*_events.txt` y `pandemics.txt` (copia de MD con el COVID histórico) |

## Antes de editar

- Muchos archivos son generados (primera línea): se edita el generador de `herramientas/`.
- **Imagen según el tipo:** `country_event` 217×163, `news_event` 397×153. Una de país en una noticia sale chica y corrida a la izquierda (le pasaba a 49 noticias hasta el 30 de diciembre de 2026). `herramientas/imagenes_eventos.py` la cambia sola: `NEWS_EVENT` elige una ancha de MD por evento y `NEWS_WIDE` arma una ancha con la foto al centro sobre su copia borrosa (`--imagenes`). La tarjeta borrosa parece un error (1 de enero de 2027): 29 noticias pasaron a `NEWS_EVENT` y en `NEWS_WIDE` quedan solo cuatro sin foto ancha que sirva (huracán, sequía de Panamá, baja de los granos, Imperio Mongol). Para una noticia nueva, elegir una ancha; `--imagenes` no borra los `.dds` que dejan de usarse. `--revisar` avisa si aparece otra. `BY_EVENT` cambia la de un evento de país: cinco salían con el sello "REJECTED" sin que nadie rechazara nada (generales capturados, reservas congeladas, La Haya, Dalai Lama).
- Después de regenerar cualquier evento propio: `anotar_eventos.py` y después `make_diag_opciones.py` (detalle en `guia/herramientas.md`).
