# CLAUDE.md: Millennium Dawn: Realpolitik

Guía completa del submod: qué es, cómo trabajar en él, qué sistemas tiene y dónde está cada cosa.
El detalle fino de cada dependencia con Millennium Dawn (huellas MD5, líneas exactas, pruebas) está en
[COMPATIBILIDAD.md](COMPATIBILIDAD.md). Esta guía es el mapa; COMPATIBILIDAD es el inventario. El detalle de cada área está en otros archivos: ver "Índice".

## Qué es

Submod de realismo para **Millennium Dawn 2.0.3 (Developer Version)** de Hearts of Iron IV.
Nombre en el lanzador: "Millennium Dawn: Realpolitik" (`descriptor.mod`, versión 1.2.9).
Depende de "Millennium Dawn: Developer Version" o "Millennium Dawn: A Modern Day Mod".

- Carpeta del submod: `Documents/Paradox Interactive/Hearts of Iron IV/mod/Millennium Dawn Realpolitik` (antes `MD_Realismo`)
- Carpeta de MD (solo lectura): `.../mod/Millennium-Dawn-2.0.3`
- Repositorio: github.com/nacho676/realpolitik. El `README.md` (en inglés) es lo que ve el público: si cambia un sistema, una regla, una opción o un número que aparece ahí, actualizarlo también.
- Dos inicios: 1 de enero de 2000 (el de MD) y 17 de agosto de 2020.

## Publicar en Steam Workshop

Desde el 28 de diciembre de 2026 se distribuye por Workshop, no por GitHub (el repositorio tiene que seguir público: los botones de leyes de las organizaciones abren las imágenes de `docs/` desde ahí). `supported_version` es `1.20.*`; los `.mod` usan `path="mod/<carpeta>"` y `descriptor.mod` va sin `path`.

- **Nunca subir esta carpeta:** tiene `.git`, `.claude`, `herramientas`, notas y las 4 texturas de Epic Graphics. `python herramientas/preparar_workshop.py` arma `mod/Realpolitik_Workshop` (lista blanca) y su `.mod`; se sube esa. Al subir, sacar de `mod/` el `Millennium Dawn Realpolitik.mod` de desarrollo para no elegirlo por error (los dos tienen el mismo nombre).
- **Después de la primera subida:** copiar el `remote_file_id` del `descriptor.mod` de `Realpolitik_Workshop` al de la carpeta del mod.
- `thumbnail.png` lo genera `herramientas/make_thumbnail.py`.

## Estado (31 de diciembre de 2026)

- **1.2.9.1:** en `origin/main` y en la release `1.2.9.1` de GitHub (1 de enero de 2027). La subida a Workshop (mod y submod No Globe) la hace el usuario desde el lanzador. No cambiar la versión sin preguntar.
- **Pruebas:** el usuario dice haber probado casi todo en el juego. Las marcas de "sin probar" de `guia/` no están actualizadas; el detalle anterior está en `guia/pendientes.md`.

## Reglas de trabajo (pedidas por el usuario)

1. **Nunca modificar la carpeta de Millennium Dawn.** Todo cambio va en la carpeta del submod, como copia o como reemplazo
   con la misma ruta. El submod tiene que funcionar descargándolo y activándolo, sin hacer nada más.
2. **Responder en español** y terminar cada respuesta con `BLUF`. Ir al grano.
3. **Realismo con cuidado:** que no rompa nada de MD. Números aproximados y no redondos (por ejemplo 0,57 y no 0,5).
4. **Íconos:** los espíritus y modificadores usan ilustraciones de MD, salvo las 26 leyes de Sociedad e Información
   (`interface/mdr_laws*.gfx`, `herramientas/leyes_desde_png.py`), los 35 espíritus de sistemas (economía, militar, munición,
   demografía, desastres, estrechos, ESA, multinacionales: `interface/mdr_ideas_sys.gfx`, `herramientas/ideas_desde_png.py`, de 2 hojas
   de ChatGPT; las 6 alertas están cortadas pero son ideas ocultas y no se ven) y las investigaciones propias. Los edificios y recursos
   tienen íconos propios (de ChatGPT, vía `herramientas/edificios_desde_png.py`).
5. **Todo instantáneo:** lo que da un edificio tiene que verse apenas termina la obra, como en el juego base.
6. **No preguntar lo que se puede decidir.** Cuando el usuario pide elegir, se elige y se explica.
7. Las partidas de desarrollo pueden romperse entre versiones: no hace falta compatibilidad con partidas viejas.
8. **Ningún sistema sin IA:** cada decisión, ley o edificio nuevo lleva un `ai_will_do` o una estrategia de IA real, no `base = 0`.
9. **Cada cambio se anota en el archivo de `guia/` de su área.** Acá solo entra lo que sirve para todo y una línea de índice por sistema nuevo: este archivo no tiene que volver a crecer.

## Convenciones de archivos

- **Muchos archivos son generados** (lo dice su primera línea): se edita el generador de `herramientas/`, no el resultado. Después de regenerar eventos, correr siempre `anotar_eventos.py`.
- Prefijo `mdr_` en todo lo propio (archivos, variables, ideas, eventos, decisiones, edificios).
- `.txt`: UTF-8 **sin** BOM, tabulaciones, llave de apertura en la misma línea.
- `.yml` de textos: UTF-8 **con** BOM. Siempre en español (`localisation/spanish/`) e inglés (`localisation/english/`).
- Comentarios del código en inglés, cortos, solo cuando explican algo que no es obvio.
- Las variables de HOI4 guardan **5 decimales** (visto en los guardados de la 1.20; antes eran 3): multiplicar primero y dividir al final
  (por ejemplo `× 0,57 × presupuesto ÷ 1000`, nunca `× 0,00057`).

## Cómo carga el juego lo nuestro

| Qué | Cómo |
|---|---|
| Archivos de MD reemplazados | Misma ruta y mismo nombre en el submod: el nuestro gana. Cada uno está en la tabla de COMPATIBILIDAD con su huella MD5 |
| Parámetros (defines) | `common/defines/zz_mdr_defines.lua` carga después de `MD_defines.lua` por orden alfabético |
| Textos de MD | MD carga sus `localisation/*/replace/` después de los nuestros. Para pisar una clave de MD hay que ponerla en `localisation/<idioma>/replace/` (ver `mdr_replace_l_*.yml`) o copiar su archivo `replace` entero |
| Traducción de MD al español | Copias enteras de archivos de MD en `localisation/spanish/` con el mismo nombre y solo los valores traducidos |
| Árboles de enfoque | Los 99 archivos de MD están copiados solo para agregar `shared_focus = mdr_demo_root` (rama de demografía). Hay que regenerarlos con `herramientas/actualizar_arboles.ps1` en cada actualización de MD |

- **Antes de copiar un archivo de MD o del juego al mod,** mirar si ya está en el mod: varias sesiones trabajan en la misma carpeta y una copia limpia pisa sus cambios.
- **Grafo del mod:** consultarlo antes de buscar en los archivos (`graphify explain "mdr_ammo_weekly"`).
- **Documentación de MD:** leerla antes de escribir script (rutas en `guia/herramientas.md`).

## Mapa de carpetas

Nada de `guia/` se carga solo: **antes de trabajar en una carpeta, leer su archivo**.

| Carpeta | Qué hay | Leer |
|---|---|---|
| `common/` | Lógica y datos (efectos, on_actions, edificios, ideas, decisiones, IA) | `guia/common.md` (acá están las lecciones de script); árboles: `guia/arboles.md` |
| `events/` | Eventos | `guia/events.md` |
| `history/` | Copias de MD con el inicio de 2020 y estados | `guia/history.md` |
| `interface/` | Pantallas | `guia/interface.md` |
| `gfx/` | Imágenes y shaders | `guia/gfx.md` |
| `map/` | Mapa y globo | `guia/mapa.md` |
| `localisation/` | Textos (es, en, `replace/`) | `guia/localisation.md` |
| `herramientas/` | Generadores, revisores, pruebas, opciones de usuario, actualización de MD | `guia/herramientas.md` |
| `docs/` | Imágenes que abre el juego | |
| `guia/` | Detalle de esta guía: por carpeta, sistemas y pendientes (`guia/pendientes.md`) | |

## Cómo probar

1. En el lanzador, activar Millennium Dawn y Realpolitik.
2. Empezar en 2000, con un país que no tenga árbol propio (por ejemplo Uruguay), con la regla "Realpolitik > Modo diagnóstico: Activado".
3. Poner velocidad máxima y dejarlo solo al menos 160 días de juego (el plan de pruebas automático), 240 para incluir los ocho países con árbol propio, 300 para incluir las guerras y la OTAN, o **306 (5 de noviembre) para probar también todas las opciones de los eventos**; para lo básico alcanza una semana.
4. Revisar `Documents/Paradox Interactive/Hearts of Iron IV/logs/error.log`: no debe haber líneas con `mdr_`.
5. Revisar `game.log`: deben aparecer "MDR core initialized" y "MDR country init".
6. Las pruebas por sistema están en la columna "Prueba tras actualizar" de COMPATIBILIDAD.md.

**Política de 2020:** con la regla de diagnóstico, `MDR 2020 POL FIN: 0 fallas` en `game.log` al empezar, a la hora y a los 30 días (`revisar_logs.pl` lo resume aparte).

**Inicio de 2020:** elegir "17 de agosto de 2020" con la regla de diagnóstico y buscar `MDR 2020` en `game.log`: al empezar, a la hora y a los 30 y 130 días tiene que decir `MDR 2020 FIN: 0 fallas` (de los países en guerra solo se controla el territorio los primeros días). Cada parte tiene además su propia línea `FIN`: `POL`, `FAC`, `TEC`, `ECO`, `EJE`, `MAR`, `PAS`, `SUC` y `ESP`. `perl herramientas/revisar_logs.pl` las resume.

Sin abrir el juego: `perl herramientas/revisar_mod.pl` y `python herramientas/validar_con_md.py`. Después de jugar, y antes de volver a abrirlo: `perl herramientas/revisar_logs.pl` y, en 2020, `python herramientas/revisar_2020.py`. Detalle, actualización de MD y opciones de `SETTINGS.txt`: `guia/herramientas.md`.

## Índice de sistemas

Leer el archivo que corresponda antes de tocar un sistema. Las lecciones del motor están en el archivo de cada carpeta (las de script en `guia/common.md`): leerlas antes de escribir script.

**Economía y comercio** → `guia/economia.md`
- Comida
- Tierras de cultivo
- Uranio
- Tierras raras
- Edificios nuevos
- Economía
- Deuda pública
- Contagio de deuda
- Ayuda y préstamos entre Estados (y Estados dependientes)
- Burbuja puntocom
- Países chicos y Vaticano
- Precios fijos, rebeldes y Artsaj
- Presupuestos de 2000
- Saltos de PIB
- Multinacionales
- Shocks de mercado
- Leyes de comercio
- Pozos y minas
- Influencia de las filiales
- Represalias por expropiación
- IDH
- Espacios de edificios

**Militar, equipo y espacio** → `guia/militar.md`
- Munición
- Investigaciones propias
- Cansancio de guerra
- Bombardeo de área
- Países rendidos
- Militar
- Armas nucleares (reacciones, contador; panel DEFCON quitado)
- Nombres de diseño
- Cascos base por rol (tanques, helicópteros, aviones)
- Venta de barcos
- Generales capturados
- Límites de stock de la IA
- Pensiones de veteranos
- Excedentes militares
- MIO nacionales
- Antiterrorismo automático
- Artículo 5 de la OTAN
- Programa espacial
- Plan "All" de satélites

**Sociedad, política interna y medio ambiente** → `guia/sociedad.md`
- Ley de medios
- Leyes civiles
- Edad de jubilación
- Demografía
- Clima y contaminación
- Desastres
- COVID
- Leyes de Economía y Seguridad
- Núcleos con poder político
- Corrupción y filtraciones
- Mundiales y Juegos
- Ley de fronteras
- Refugiados
- Pandemias
- Noticias del mundo
- Bienvenida
- Decisiones de los ocho países
- Alertas

**Diplomacia, guerras y organizaciones** → `guia/internacional.md`
- Estrechos
- Tratados
- Presión por estrechos
- SWIFT
- Crisis de Kaliningrado
- Sanciones secundarias y embargo tecnológico
- Corte de gas
- Ultimátums (IA, históricos y botón)
- Terceros ante un ultimátum rechazado
- Cambios de rango de las potencias
- Cierre de filas
- Votaciones de la ONU por crisis
- Organizaciones regionales
- MERCOSUR
- Pulseada del Kremlin
- Capital de los Estados Unidos de Europa
- ALCA 2005
- Prevención del 11-S
- Posguerra
- Balcanes
- Carteles
- Guerras de 2021 a 2026
- Irán sin Raisi y pacto de Riad
- Europa ante un cambio de rumbo de EE. UU.
- Facciones realistas

**Música** (dos estaciones de radio, `herramientas/radio.py`) → `guia/herramientas.md`

**Inicio del 17 de agosto de 2020** → `guia/inicio-2020.md`
- Escenario de 2020
- Política de 2020
- Enfoques pasados de 2020
- Espíritus, misiones y avisos de 2020
- Facciones de 2020
- Inicio de 2020: investigaciones, agencias y niveles
- Inicio de 2020: economía
- Inicio de 2020: lo ya ocurrido
- Inicio de 2020: COVID
- Ejército de 2020
- Marina y aviación de 2020
- Sucesos desde agosto de 2020 y diplomacia
- Tensión mundial de 2020
- Leyes propias de 2020

**IA y diagnóstico** → `guia/ia-diagnostico.md`
- IA
- Diagnóstico (las cinco partes)

**Árboles de enfoque** → `guia/arboles.md`
- Árboles propios: Argentina, Mongolia, Pakistán, México, Taiwán, Sudáfrica, Vietnam, Filipinas
- Íconos propios de enfoques
- Árbol genérico ampliado
- Caminos de la IA

**Mapa** → `guia/mapa.md`
- Mapa del Ártico
- Superficie (km²)
- Globo
