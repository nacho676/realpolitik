# gfx/: imágenes y shaders

El sistema del globo está en `guia/mapa.md`. Íconos: regla 4 de la raíz.

## Carpeta

| Carpeta | Qué hay |
|---|---|
| `gfx/` | Tiras de íconos de edificios y recursos, íconos de leyes de comercio, logo, botones de colores, alertas, efectos del mapa |

## Lo que aprendimos del motor (no repetir errores)

- **Globo y pedazos que faltan:** el juego descarta lo que queda fuera de la vista plana, y lo más lejano a la cámara. La vista se ensancha con la altura hasta un límite lejano de unos 4200 (es una estimación: a 3420 casi no gana ancho y a 4300 no dibuja el mapa), y subir la cámara exige más margen porque el juego la frena según su vista. Se probó 3380, que según las cuentas deja menos nombres afuera, pero aleja demasiado la cámara: queda en 3000. El plano de lejanía sí se evita limitando la profundidad en cada shader. Lo que no se dibuja se cubre repartiendo la malla del terreno (`MdrGlobeSpread`): sus texturas la siguen, así que no se estira nada.
- **Altura del terreno:** viene en cada vértice (`VertexIn.height`), no en una textura; si la malla se mueve deja de coincidir. Para saber qué es mar sin la altura se usa el mapa de color, que `mark_sea_in_colormap` deja en un color fijo (79, 102, 142), porque traía halos junto a las costas. El mapa de tipos de terreno no sirve: océano y desierto comparten la textura 9.
- **Topes de la cámara:** alejar el zoom deja la cámara en su tope, y lo que muestra el shader depende solo de la posición de la cámara. Lo que no se quiere ver al alejar no puede estar en ese tope ni en el camino hasta él: con un margen de 500 el polo aparecía al alejar desde el norte. Con márgenes de 1300 y 1280 la cámara no se frena antes de llegar a las puntas del mapa. (Desde el 30 de diciembre de 2026 el margen es 193 y no se llega a los polos, a propósito.) Y lo que siga el giro de la cámara no puede clavarse en un valor mientras ella sigue avanzando: se siente pegado. Más allá del polo el globo sigue girando (`MDR_GLOBE_PAST_POLE`).
- **Escalar el enrollado:** cualquier factor sobre el radio o las longitudes tiene que empezar en 1 cuando la curva empieza. A radio enorme, multiplicar las longitudes ensancha todo el mapa de golpe, y se ve como un cambio de tamaño a mitad del zoom.
- **Nombres en latitudes altas:** el mapa es igual de ancho a 70° que en el ecuador y la esfera no, así que las letras se aprietan. Un vértice no sabe a qué letra pertenece: no se pueden ensanchar una por una, y se desvanecen. Groenlandia es la excepción: es un solo texto en un lugar conocido, así que se le aplica la inversa de la deformación del globo (`MdrGlobeGreenlandName`).
- **Lo que el juego no dibuja también vale para los nombres:** solo manda los que entran en su vista plana, y un shader no puede pedirle más. En el globo las latitudes altas se ven más allá de esa vista, así que ahí faltan nombres según hacia dónde mire la cámara. El terreno se puede repartir; un nombre que no llega al shader, no.
- **Reloj del cielo:** `vGlobalTime` y `FoWTime` siguen corriendo en pausa (probado). Lo que frena es la hora del juego (`DayNight_Hour_SunDir.x`). El sol y la luna (`MdrNightAngle` de `sky.shader`) dan una vuelta por día con esa hora: el sol sobre el medio del día y la luna sobre la noche. Si esa hora avanza de a una, son 15° por hora y un shader no puede suavizarlo, porque no guarda memoria. Una onda de ida y vuelta da saltos chicos, pero no completa el ciclo.
- **Rendimiento de los shaders del globo:** la placa de video calcula las dos ramas de una cuenta aunque el resultado se multiplique por 0. Toda función del globo que corre por vértice o por píxel tiene que salir antes cuando `MdrGlobeBend()` es 0 (mapa plano); si no, el mapa laguea al moverlo aunque el globo no se use. Ya lo hacen `MdrGlobeSpreadShare`, `MdrGlobeNameShow`, `MdrGlobeRoll` y `MdrGlobeAtmosphere`.
- **Alfa del cielo = brillo:** el juego suma resplandor según el alfa de salida (`downsample.shader`). El cielo sale con 1 y el terreno casi con 0; por eso el mismo color se veía más claro en `sky.shader`. Lo que tenga que igualar al terreno sale con 0.
- **Medir shaders sin abrir el juego:** `shadercache/dx11_win32/*/*.scache` guarda el código completo que armó el juego, y `d3dcompiler_47.dll` lo compila y cuenta las instrucciones.
- **Vueltas en un shader:** una coordenada que da la vuelta (`fmod`) entre dos vértices tira un triángulo a través de todo lo que hay en medio. Se ve como franjas estiradas.
- **Fórmulas en shaders:** los shaders usan 32 bits. Con coeficientes grandes (potencias de grado alto) se pierden grados enteros y el mapa tiembla; usar Chebyshev con Clenshaw.
- **Mapa de MD:** no es una proyección regular. Una fila no es una sola latitud (63° N en Canadá, 74° N en Rusia): para ubicar algo en la Tierra hay que usar fila y columna.
- **Agua y globo:** el agua de HOI4 son pocos cuadrados grandes con las costas recortadas por píxel. Curvada por vértices no sirve: el mar lo pinta el terreno.
- **Shaders:** `constants.fxh` es un bloque `Code` que termina en `]]`. En `standardfuncsgfx.fxh` solo el primer bloque `Code` llega a los shaders de vértices; `cam_distance` y el resto son de píxeles. `d3dcompiler_47.dll` de Windows permite compilar una función suelta sin abrir el juego.
- **OpenGL (Linux, Mac y quien elige "OpenGL" en el lanzador):** el juego compila los shaders como GLSL 1.20, que no tiene `tanh`, `sinh`, `cosh`, `round` propio ni el operador `%`. DirectX acepta todo eso, así que acá no se nota. La 1.2.9 usó `tanh` en `standardfuncsgfx.fxh`, que incluyen todos los shaders del mapa y el de la etapa final (`restorescene.shader`): en OpenGL el mapa quedaba negro o con franjas de colores (la tabla de corrección de color), con el globo encendido o apagado. Usar `MdrTanh` y `mod( i, 2 )`, y **correr `python herramientas/revisar_shaders.py` después de tocar `gfx/FX/`**. Arreglado el 1 de enero de 2027: compila, sin probar en el juego.
- **DirectX 9 ("legacy" en el lanzador):** admite 224 constantes por shader, contando los números escritos en el código. La tabla de 100 estrellas reales de `sky.shader` no entra y el cielo no compilaba con el globo encendido (desde la 1.2.9), así que ahí no se usa (`PDX_DIRECTX_9`): quedan las estrellas al azar, la Vía Láctea, el sol y la luna. Compila, sin probar en el juego (1 de enero de 2027).
- **OpenGL en placas Intel:** el juego define `NO_SHADER_TEXTURE_LOD` y no habilita `GL_ARB_shader_texture_lod`. Nuestros shaders compilan también así.
- **El cursor no es nuestro:** el juego carga `gfx/cursors/*.cur` del juego base y se lo pasa a Windows (`LoadCursorFromFile` y `SetCursor`), igual con los tres renderizadores. Windows lo dibuja encima de todo, así que ni un shader ni una ventana lo tapan. El 1 de enero de 2027 no se veía solo en OpenGL, con pantalla completa exclusiva (`display_mode=fullscreen`) y placa AMD; en DirectX 11 y DirectX 9 se ve bien. Falta confirmar que se arregla con "Borderless fullscreen", el valor por defecto del lanzador.
- **Globo apagado en OpenGL:** `constants.fxh` lo apaga con `PDX_OPENGL`, sin mirar `SETTINGS.txt`. El `atan2` que el juego define para OpenGL (`defines_glsl.fxh`) tiene los argumentos al revés y el globo saldría mal orientado.

## Íconos de barcos y aviones coloreados

`herramientas/make_unit_colors.py` (70 imágenes, se puede volver a correr; `--preview <ruta.png>` arma el antes y después). Siempre parte de los originales de MD y escribe en la misma ruta del mod: no hay `.gfx` propios. No usa nada de otros mods. Sin probar en el juego (30 de diciembre de 2026).

| Carpeta (`gfx/interface/`) | Qué es | Sprites | Dónde se ve |
|---|---|---|---|
| `counters/ships_small/` | Silueta de 30×12 con letras (blanca y oscura) | `GFX_unit_*_icon_medium_white` / `_black`, `GFX_navalcombat_ship_small_icon_*` | Listas de flota y combate naval |
| `navalcombat/ships/` | Dibujo de 174×27 | `GFX_navalcombat_ship_icon_*`, `GFX_unit_<barco>_icon_medium` | Combate naval y sus resultados, vista de flota y **cola de reparación** de Producción |
| `strategicair/wing_types_map.dds` | Tira de 24 tipos (cuadro = `air_map_icon_frame`) | `GFX_wing_types_map` | Mapa y vista aérea |
| `navalcombat/airwings/`, `counters/air_small/*_inverted` | Siluetas de avión | `GFX_navalcombat_air_icon_*`, `..._air_small_icon_*` | Combate naval (y el ícono de apoyo aéreo del combate terrestre) |

- Las líneas de Producción usan el arte del equipo (`gfx/interface/technologies/`): no se tocó.
- Colores: barcos grandes cálidos (portaaviones dorado, anfibios naranja y marrón, cruceros y acorazados rojo y rosa), escoltas fríos (destructor azul, fragata turquesa, corbeta verde agua, patrullero verde), submarinos violeta y magenta; en aviones, cazas azules, ataque verde y naranja, bombarderos rojos y violeta. Las letras quedan blancas en los íconos chicos.
- Quedan como estaban: `wing_types_own`/`wing_types_enemy` (su verde y rojo dicen de quién es), los íconos de división de helicópteros y drones (son de ejército) y los cuadros de la tira que MD no usa.

## Íconos de enfoques propios

- `gfx/interface/goals/mdr/`: 100 × 88, DDS BGRA sin comprimir; cada uno tiene su sprite y su `_shine` en `interface/mdr_focus_icons.gfx` (generado; detalle en `guia/arboles.md`).
- **Hojas de ChatGPT sobre magenta:** la sombra suave que pinta alrededor queda violeta oscuro y más ancha que el borde; hay que desteñirla aparte, sin tocar los violetas del dibujo (ver `cut` en `enfoques_desde_png.py`).
- **Revisar cada hoja contra la lista:** el orden vino bien, pero tradujo mal palabras de dos sentidos (calabaza, cúter, patrullero) y confundió banderas y mapas.
