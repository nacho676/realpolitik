# Pendientes: pruebas e ideas

Lo probado y lo que falta probar. Al probar o romper algo, actualizarlo acá; en la raíz solo va el resumen.

## Entró en la 1.2.9 sin probar en el juego: radio (30 de diciembre de 2026)

- Que aparezcan las estaciones "Realpolitik: Marchas" y "Realpolitik: Rock" con su tapa, que suenen las 45 pistas y que el volumen quede parejo con la música de MD. Escuchar American Patrol (viene de un concierto: puede tener voz o aplausos).

## Entró en la 1.2.9 sin probar en el juego: globo rehecho (30 de diciembre de 2026)

- El usuario lo vio y anda muy bien. Falta ver el hielo con muralla dentro de los dos agujeros, que Europa y Asia no suban ni bajen al mover la cámara a zoom medio, los nombres cerca del borde, la Vía Láctea, si se fue el lag al mover la cámara y que el día y la noche coincidan con la hora.

## Entró en la 1.2.9 sin probar en el juego: ocho ideas de diplomacia, guerra y mapa (30 de diciembre de 2026)

- Modos de mapa: abrir los cuatro (sanciones, cansancio, deuda, radiación) y mirar colores, ícono y texto al pasar el mouse. Radiación pide una bomba.
- Ayuda: clic derecho en un país con el que no haya guerra, donar, prestar y pedir. Ver al mes siguiente que baja la cuota. En una partida de observador, buscar `mdr_aid.2` en `game.log`.
- Estados dependientes: con Rusia o Estados Unidos después de Irak, que la categoría liste solo Estados y no regiones propias.
- Posturas: mandar un ultimátum que rechacen; a las horas eligen los terceros y a los 9 días llega el recuento (`mdr_pst.2`). Declarar la guerra y ver `mdr_pst.3`.
- El amenazado: que `mdr_pst.4` llegue antes que las respuestas y que la categoría "Crisis en curso" aparezca y se vaya.
- Bombardeo de área: con bombarderos y en guerra, que la incursión aparezca con su ícono y nombre, y la noticia `mdr_bomb.1`.
- Cambio de rango: partida larga; en diagnóstico queda en `game.log` como "Noticia tipo 10" u "11".
- Garantías, dependientes, bases aéreas y antiaérea: colores y texto (el de garantías usa al jugador como ROOT).
- Bombardeos: con la industria dañada, renglón "Industria bombardeada" en la caja de cansancio. El número (4,7 × parte destruida, tope 1,3) es a criterio: calibrar.
- Cierre de filas: Rusia en 2022 en el inicio de 2020.
- Raisi y Pezeshkian (mayo y julio de 2024) y pacto de Riad (septiembre de 2025): `MDR 2020 SUC` con `rai`, `pez` y `rpk`.

## Entró en la 1.2.9 sin probar en el juego: bugs de jugadores (30 de diciembre de 2026)

- Diplomacia: título de acciones dentro de la lista, e ideología y elecciones en un renglón (también en Política).
- 49 noticias con imagen ancha. Verlas rápido: `event mdr_shocks.1`, `event mdr_disasters.13`.
- Oferta de barcos solo de países con puerto, con foto de un barco.
- Bomba de la IA con criterio histórico; Argentina y ocho países más de 2000 con tecnología nuclear (partida nueva).
- MERCOSUR y las otras seis organizaciones: salir, esperar 180 días y pedir el reingreso.
- Al-Shabaab: partida de observador de 2000 a 2012.
- Nombres del mapa, capitales, gentilicios y pantalla de Política en español.

## Entró en la 1.2.8 sin probar en el juego

- Tope de ahorro para los países chicos que ya empezaban con mucho en 2020 (San Marino) y la IA rusa ya no anexa súbditos antes de 2035 (Osetia del Sur).

## Qué está probado y qué no (al 25 de diciembre de 2026)

### Inicio de 2020

- Jugado en cinco partidas largas.
- La última (25 de diciembre) llegó al 24 de febrero de 2022, 556 días: sin cierres, control semanal siempre 78 bien, Karabaj y Kabul en sus fechas reales y tierras raras a 1,0. Un intento anterior del mismo día se cerró el 18 de agosto por una instalación naval de Montenegro (corregido, no se repitió)

### Enfoques viejos trabados y fábricas de Rusia

- Probados el 25 de diciembre: China pasó 174 de 177 (los 3 que faltan esperan a propósito) y Rusia empieza con 83 fábricas civiles.
- El control del día 32 da 30 de 37 en Dinamarca, pero en el guardado de marzo de 2022 los 47 de su tabla están completos

### Topes de países chicos y precio fijo (2020)

- Bien en Montenegro, Kirguistán, Hezbolá y Comoras.
- **San Marino no:** en febrero de 2022 tenía 3,6 veces su PIB ahorrado.
- Corregido el 25 de diciembre (se había marcado como "ya tenía mucho" y quedaba sin tope), sin probar, y solo en partida nueva

### Ultimátums históricos, cadena de exigencias rusas, táctica preferida, etiquetas de construcción y su diagnóstico

- Sin probar

### Preparación rusa antes de Ucrania, BRICS sin facción y contador de meses de 2020

- Sin probar.
- Los dos primeros se prueban con el guardado `MDR_noviembre_2021`; el contador, solo en partida nueva

### Los 3.660 enfoques de los ocho árboles propios y sus eventos

- Corridos por el diagnóstico el 22 de diciembre, sin errores

### Inicio de 2000, diagnóstico (tres partidas el 24 de diciembre; la última, hasta el 5 de noviembre)

- Sin cierres.
- En la última: 81 controles bien, 3.660 enfoques sin errores, ONU 25 de 25, guerras y OTAN sin fallas, 543 de 606 opciones de eventos, y la deuda estable: de 19 a 22 países en crisis (antes 62)

### Artículo 5 de la OTAN

- Probado el 24 de diciembre: por Malvinas no entró nadie más y por Polonia entraron casi todos

### Organizaciones regionales: botón único, flechas y las seis ventanas nuevas

- Abren y las flechas andan (25 de diciembre).
- Corregido sin volver a ver: páginas vacías en partidas guardadas, ventana que cambiaba de lugar en la UE y el MERCOSUR, y fondos propios

### Votaciones de la ONU, efectos del IDH, leyes sobre multinacionales, bienvenida, precios fijos y Artsaj

- Probados por el diagnóstico en 2000; las ventanas de la ONU, sin ver

### Botón de ultimátum

- Funciona; corregidos y sin volver a probar: justificación de guerra sobre un territorio, levantar un embargo.
- El cambio de gobierno funcionó en 2020 (Rusia a Somalia).
- Sin probar: reducir el ejército

### Caminos de la IA (alternativos) y noticias del mundo en pantalla

- Sin probar en el juego

### Contador nuclear

- El texto da un solo número (Rusia 1570, EE. UU. 1197, China 288, Pakistán 112, leído por el diagnóstico); falta verlo en la ventana

### Deuda pública, tasas, países chicos y Vaticano

- Probados en los dos inicios

### Compras de armas, superficie al nacer un país y cierre de la prueba de la OTAN

- Probados en 2000.
- Rebeldes (Nepal maoísta, Chechenia): corregido otra vez, sin probar

### Freno de la IA en las guerras con fecha (`mdr_aft_quiet_*`, contraataque)

- **El contraataque no funcionó nunca hasta el 25 de diciembre de 2026** (marca mal escrita, ver "Marcas con país"); Karabaj y Kabul salieron bien solo por las órdenes de no avanzar.
- Corregido: en la partida siguiente frenó a Rusia y a Somalia

### Ucrania por etapas, guerras posteriores a 2021 y Artículo 5 con una guerra real

- Ucrania empieza el 24 de febrero de 2022, pero en la partida del 25 de diciembre Rusia desembarcó en Odesa, tomó casi todo el país en cinco semanas.
- Corregido y jugado hasta el 9 de abril: 87 divisiones ucranianas a las tres semanas y Kiev, Odesa y Dnipró ucranianas.
- Después se quitó la devolución de territorio por script: sin probar

### Arreglos con los validadores de MD (helicópteros 4 a 7, antiterrorismo automático, barcos para vender, `NOT`)

- Sin probar

### Paneles de enfoques continuos movidos y avisos por enfoques pasados

- Sin probar

### Árbol genérico ampliado (142 enfoques y 53 eventos nuevos)

- Sin probar.
- Mirar que las nueve ramas se vean debajo del árbol de MD, sin encimarse, y que sus botones lleven a ellas; que el panel de enfoques continuos no tape nada; que en un país africano, Uruguay, Jordania, Bélgica y Eslovaquia la rama conjunta de MD quede aparte; en 2020, que lo ya hecho figure hecho y sin avisos; y que la IA siga su camino (simulado: 246 recorridos sin fallas)

## Próximas partidas

- cargar `MDR_noviembre_2021` y seguir hasta el 15 de enero de 2023 (la preparación rusa y la línea de Ucrania se miden solas: `MDR DIAG … Rusia` el 14/3, 11/4, 10/7 y 10/12 de 2022).
- Después, una de 2000 con diagnóstico hasta el 5 de noviembre, que prueba todo; los ultimátums salen en los primeros 14 días.
- Después, una partida nueva de 2020 y otra de 2000 con diagnóstico hasta el día 237 (organizaciones).
- A mano: el botón de organizaciones con sus flechas (con la UE y el MERCOSUR incluidos), ventanas de la ONU, del ultimátum y de bienvenida, y la casilla nuclear.
- Al terminar, y antes de volver a abrir el juego: `revisar_logs.pl` y, en 2020, `revisar_2020.py`.

## Ideas pendientes

- **2020, por mirar en la próxima partida (corregidos el 25 de diciembre, sin probar):** el ahorro de San Marino y que Osetia del Sur no se anexe. Dinamarca: si el control del día 32 sigue dando 30 de 37, hacerlo más tarde (en el guardado de marzo de 2022 no queda ninguno trabado).
- **IA:** escrita entera, falta probarla.
- **2020, por mirar en la próxima partida:** déficits de Artsaj, Montenegro, hutíes y Corea del Norte, munición y hambre (corregidos el 24 de diciembre, sin jugar). Los hutíes perdieron 30 puntos de recaudación en octubre de 2020 y la causa sigue sin encontrarse (vuelto a buscar el 25 de diciembre en los registros guardados: no hay guardados de esas fechas). Candidato sin confirmar: en algunas partidas la generación de energía cae a 0 y entra `heavy_power_restrictions_spirit` (−15% de impuestos).
- **MD en el inicio de 2000:** la experiencia pasiva también gasta munición; no se tocó para no cambiar ese inicio.
- **Ideas del canal de submods de MD en Discord:** el usuario va a pegar el canal en un archivo de texto para revisarlo.
