# interface/: pantallas

Anotar acá los cambios de ventanas.

## Carpeta

| Carpeta | Qué hay |
|---|---|
| `interface/` | Copias de pantallas de MD (construcción, estado, comercio, economía, política, barra superior, etc.) y `mdr_realpolitik.gui`, `mdr_treaties.gui` y sus `.gfx` |

## Interfaz cambiada

| Pantalla | Cambio |
|---|---|
| Construcción | 5 columnas. Los porcentajes de velocidad de nuestros edificios están en `mdr_construction_speeds` (`interface/mdr_realpolitik.gui`), con variantes según `nuclear_technology` y `stronghold_building_1`. Se generan con `make_speeds.pl` |
| Vista de estado | 140 px más ancha, 3 columnas de edificios estatales, 9 filas (27 casillas), grilla de espacios de 13 columnas (104) |
| Comercio y Economía | 939 px de ancho, 11 columnas de recursos, fila de precios con uranio, granos y tierras raras; el panel de Economía centrado. Bloque compacto de importación automática a la izquierda de los filtros por región (casilla, fábricas destinadas, prioridades por recurso). La compra la hace el motor: un script solo puede abrir comercio (`create_import`), no cerrarlo |
| Barra superior | Cajas de munición, comida y cansancio de guerra; el dinero de MD anclado a la izquierda de la fecha. Franja de botones y alertas: las de MD (fondo ensanchado con `make_topbar.py`). El botón de organizaciones está en x = 738, y = 35 (`make_orgs.py`), pegado al de Sistemas internacionales (sin probar) |
| Política | Categorías "Sociedad e Información" y "Economía y Seguridad" con ícono propio (tira de 10 casillas) |
| Sistemas internacionales | Pestañas de tratados y de empresas multinacionales |
| Menú diplomático (clic derecho en un país) | Botones Vender barcos, Comprar barcos y Ultimátum |
| Diplomacia (ficha de un país) | Partido, ideología y elecciones con 330 px, en un renglón; el título "Acciones diplomáticas" va dentro de la lista y baja con ella (1.2.9, sin probar) |
| Política, nombre de la facción | Botón con lápiz dentro del recuadro del nombre, a la derecha (con el DLC de facciones, al lado del botón del panel). Lo ve todo miembro; gris si no es el líder. Abre una ventana para cambiarlo con el teclado (32 letras; los acentos y la ñ, con el mouse). Generado por `herramientas/make_faction_name.py` (`mdr_faction_name*`, prefijo `mdr_fac_`). Sin IA a propósito: es solo un nombre. Sin probar en el juego (30 de diciembre de 2026) |
| Política, casilla de radiación | Contador de armas nucleares |
| Equilibrio de fuerzas (`powerbalanceview.gui`) | Título con `maxWidth` 460 en vez de 300 (1.2.9, sin probar) |
| Menú principal | Logo con "REALPOLITIK" y aviso de versión |
| Reproductor de música | Una estación, "Realpolitik", con icono propio (`interface/mdr_radio.gui`, `.gfx` y `music/`), generada por `herramientas/radio.py` (detalle en `guia/herramientas.md`; sin probar) |
| Mapa | Colores de país parejos al alejar que tiñen el terreno sin tapar el relieve (`GB_RELIEF` en `constants.fxh`), lagos pintados de agua sobre el color del país (`LAKE_COLOR`), contorno entre países más suave, flechas de planes más vivas, botones y modos de mapa con colores por área |
| Diseñadores de tanques, barcos y aviones | Solo la casilla extra de recursos (`make_designer_resources.py`). El dibujo en ámbar de las piezas puestas se quitó el 23 de noviembre de 2026 (salía mal puesto); los generadores `make_designer_*.py` siguen en `herramientas/` |

## Lo que aprendimos del motor (no repetir errores)

- **Fila de botones sin el DLC de facciones (30 de diciembre de 2026):** sin "No Compromise, No Surrender" el juego dibuja los botones de la barra superior 17 px a la izquierda (ignora `after_faction_button` x = 17), pero los de ventanas de script (Sistemas internacionales, organizaciones) quedan fijos: quedaba un hueco. `mdr_on_actions.txt` suma -17 a `global.var_missiles_button_x` al empezar la partida. Medido en capturas; las partidas ya empezadas no cambian.
- **Botón que no se dibuja (30 de diciembre de 2026, causa probable):** `GFX_edit_designer_notes_button` (`textSpriteType` de 4 cuadros, del diseñador de tanques) no salió en una ventana de script sobre Política, sin error en el registro. Usar un `spriteType` de un cuadro, como los de MD ahí.
- **Panel de la facción (metas, reglas, manifiesto):** es del DLC "No Compromise, No Surrender" (`dlc049`). Sin él, el programa del juego muestra `original_in_faction` (nombre liso) en lugar de `in_faction` (botón) en `countrypoliticsview.gui`. No es un error nuestro ni de MD, y un mod no lo cambia. El 30 de diciembre de 2026 el usuario no lo tenía activo (`Active DLC` en `logs/system.log`).
- **Nombre de un botón diplomático:** la acción `mdr_x` pide las claves `MDR_X_TITLE` y `MDR_X_ACTION_DESC` (si termina en `_action`, queda `…_ACTION_ACTION_DESC`). El revisor no lo detecta.
- **Etiquetas de velocidad de construcción:** van en posiciones fijas; si se suma una fila de edificios, bajar 65 px todo lo de abajo en `mdr_construction_speeds` y en `building_construction_speeds` (`countryconstructionsview.gui`).
- **Ventana que cuelga de otra (`parent_scripted_gui`):** el juego lee los archivos por orden alfabético y la ventana madre tiene que estar antes; si no, `error.log` dice `Parent window for … is not found` y la hija sale en la esquina de la pantalla (25 de diciembre de 2026: por eso el marco de las organizaciones va en `00_mdr_orgs_frame_gui.txt`). Y una ventana `moveable` sin `background` no se puede arrastrar.
- **Ideología en un renglón (30 de diciembre de 2026):** en Política el texto tiene 167 px hasta el gráfico de torta; en 16mbs "Perspectiva nacionalista" mide 145 y "Autócrata Prooccidental" 144. Más ancho que eso pisa el gráfico (los 240 px del primer arreglo lo pisaban). Los nombres largos se acortaron en `mdr_replace_l_spanish.yml` ("Chiita Moderado", "Autócrata Prooccidental", "Elecciones: fecha"). Los anchos salen de `gfx/fonts/*.fnt` del juego (`xadvance`).
- **Un texto que en español ocupa un renglón más que en inglés pisa lo de abajo:** revisadas todas las ventanas con los anchos reales el 30 de diciembre de 2026; corregidas Almacenamiento, gasto del programa espacial, colonia de los asteroides y consejero de facción.
- **Texto fijo sobre una lista que se desplaza:** un `instantTextbox` fuera de la ventana con barra queda quieto y tapa las filas. El título va adentro.
- **Ilustraciones de ideas:** usar imágenes de 60×68 o 64×64. Las de 45×45 (espíritus del cuerpo de oficiales) se ven
  chicas en la barra de categorías.
- **Ventanas de MD:** cambiar la altura con un número fijo rompe el armado; mover posiciones de a una fila (37 px en la
  vista de estado) y correr todo lo de abajo.
- **Pestaña de investigación de un mod opcional:** la carpeta tiene que existir siempre en `technology_folders` y esconderse con `available`; un botón con un sprite que no existe deja `Could not find sprite type` en el log. Detalle en COMPATIBILIDAD, "Semiconductor Industry Expanded".
- **Texto de versión del menú y de la carga (1.2.9.1):** `VERSION_MD` y `VERSION_MD_LOADING` dejaron de estar en `replace/` (pisaban el de MD con un número viejo: 2.0.0). Ahora se ven los de MD tal cual, y "Realpolitik v1.2.9" va en una caja propia (`version_label_mdr`, clave `MDR_VERSION_REALPOLITIK` en `localisation/*/mdr_version_l_*.yml`) debajo, en `interface/frontendmainview.gui` (y = 507) y `interface/load_screen.gui` (y = 150). Las posiciones no se probaron en el juego: revisar que no tape la línea de MD.
