# localisation/: textos

Cómo pisa el juego las claves de MD: "Cómo carga el juego lo nuestro" en la raíz. Nombres de diseño: `guia/militar.md`.

## Carpeta

| Carpeta | Qué hay |
|---|---|
| `localisation/` | Textos propios `mdr_*_l_<idioma>.yml`, reemplazos en `replace/` y la traducción de MD al español |

## Formato

- `.yml` en UTF-8 **con** BOM, siempre en español (`localisation/spanish/`) e inglés (`localisation/english/`).

## Otros idiomas (30 de diciembre de 2026)

Se traduce **solo nuestro mod** a ruso, chino simplificado y francés; alemán, polaco, portugués, japonés y coreano llevan el inglés de respaldo (HOI4 muestra la clave cruda si falta un texto). Todo en `herramientas/traduccion/`.

- **Después de cambiar textos en inglés o de actualizar MD:** `python herramientas/traduccion/respaldo.py` (sin sesiones traductoras abiertas) y antes de publicar, `python herramientas/traduccion/validar.py`. El respaldo agrega claves, quita las que no están, actualiza el inglés de lo no traducido, **nunca pisa una traducción** y cuenta las que quedaron viejas (la tanda las vuelve a entregar). No editar a mano los `.yml` de esos ocho idiomas: se generan. `mdr_radio` queda afuera (`mdr_loc.GENERATED`): `radio.py` escribe sus diez idiomas.
- **Cómo pisa a MD:** en cada idioma MD define las mismas claves en archivos con el mismo nombre que en inglés, así que los nuestros se comportan igual. La única copia de un `replace/` de MD es `replaced_from_vanilla_buildings` (se parte del archivo de MD de ese idioma y solo cambian 10 claves; huellas en COMPATIBILIDAD). Unas 18 claves de MD que cambiamos (presupuesto, economía proteccionista, versión) pasan a verse en inglés hasta traducirlas. En coreano se omiten 5 claves que solo tiene MD coreano.
- Los nombres de diseño (`mdr_design_names_*`) se copian tal cual. Los textos sin letras (códigos, teclas, `GFX_…`) se completan solos, igual que los que ya traducen el juego o MD palabra por palabra.
- Las copias de MD en `localisation/spanish/` no tienen texto propio en inglés: no hace falta llevarlas.
- **Herramientas:** `tanda.py` (`dar` / `poner` / `estado`: entrega la tanda, revisa la respuesta y escribe; no escribe nada si la tanda tiene errores), `validar.py` (códigos, BOM, claves, otro alfabeto, cuánto queda en inglés), `grupos.py` (tamaños; genera `REPARTO.md` y `ENCARGOS.md`). Los grupos están en `mdr_loc.GROUPS`: un archivo inglés nuevo que no figure cae en el grupo i.
- **Para traducir:** `herramientas/traduccion/INSTRUCCIONES.md`, los glosarios y `ENCARGOS.md` (son notas `.md` locales, git las ignora; el avance, en `herramientas/traduccion/estado/`, sí se guarda). Orden: i, b, e, d, h, f, g, c, a y al final j (árboles de país).
- Sin probar en el juego: que se vean las letras cirílicas y chinas y que entren en sus cajas.

## Nombres del mapa

- `herramientas/traduccion/nombres_mapa.py` traduce los países, nombres cosméticos y capitales que MD dejó en inglés ("Khartoum Caliphate", "Khartoum", "Mexico City"…; 30 de diciembre de 2026: 270 nombres de país y 103 de ciudad). Edita nuestras copias y solo donde el texto sigue en inglés: correrlo después de traer una copia nueva de MD.
- El mismo programa traduce los gentilicios (`*_ADJ`). La vista ampliada de política (`MD_country_politics_view_l_spanish.yml`, 144 textos) quedó traducida el 30 de diciembre de 2026.
- **Espacio final en nombres (30 de diciembre de 2026):** MD termina en espacio casi todos los nombres de `state_names` y `victory_points` (salía "Terremoto en Tula .") y ningún programa lo quitaba: una copia nueva lo traía de vuelta. Ahora lo hace `nombres_mapa.py` (también en `MD_terrain_cities`), sin tocar nada más.
- El título del panel de ciberguerra se acortó a "Capacidades del mando cibernético" (358 px en una caja de 350, con "Activa los objetivos" al lado).
- Siguen en inglés unas 37.800 frases de MD, casi todas de enfoques (Arabia Saudita, China, Francia, Japón, Australia, Ucrania y Suecia son las que más tienen).

## Lo que aprendimos del motor (no repetir errores)

- **Textos con `\n`:** las sustituciones con expresiones regulares fallan con el `\n` literal; usar reemplazo literal.
