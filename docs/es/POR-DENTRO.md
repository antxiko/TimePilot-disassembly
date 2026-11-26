# Por dentro

## Empezar

### Lo que hace falta

`pasmo` y `z80dasm` para ensamblar y desensamblar, y Python 3 para las
herramientas. Nada más.

El cartucho no viaja con este repositorio: hay que poner el propio, con el
nombre `timepilot.rom` en la raíz del proyecto. Son 16384 bytes exactos, con
este sha256:

    183e80262301b18d41762d64a2fc326f4a4bef17832109225637e184d54a70d9

Con cualquier otro volcado el listado no vuelve a ensamblar. `make comprueba`
lo dice en una línea.

### Los comandos

```sh
make          # traza, genera el listado y lo comprueba todo
make verify   # ensambla el listado y compara su sha256 con el del cartucho
make sanity   # lo que el reensamblado no puede cazar
make test     # los tests sobre el listado, que no necesitan el cartucho
make imagenes # rehace las imágenes reconstruidas
make web      # las imágenes y estas páginas
```

`make` encadena los cuatro primeros. Si todo va bien, la línea que importa es
ésta:

```
  ensamblado : 16384 bytes  183e8026...4d54a70d9
  original   : 16384 bytes  183e8026...4d54a70d9
OK: reproducible byte a byte
```

### Qué hay en cada carpeta

| | |
|---|---|
| `src/timepilot.asm` | el listado comentado, generado; nunca se edita a mano |
| `src/timepilot.notes` | las anotaciones: etiquetas, comentarios, cabeceras y rangos de datos, ancladas a direcciones |
| `src/timepilot.entries` | los puntos de entrada que el trazado no puede deducir, cada uno con su justificación |
| `src/timepilot.nocode` | las zonas que el trazador no debe leer como código |
| `tools/` | el trazador, el generador del listado, las comprobaciones y las herramientas de dibujo |
| `tests/` | los tests sobre el listado y las anotaciones |
| `medidas/` | la salida en crudo de las medidas de openMSX |
| `docs/` | esta web |
| `work/` | lo que `make` va dejando por el camino |

### Cómo se lee el listado

Cada rutina tiene un nombre en mayúsculas y, donde hace falta, un comentario que
dice qué hace. Los bloques de datos se llaman `DATA_<uso>`, llevan la anchura de
su estructura y una explicación de qué son y de cómo se sabe. Las direcciones
son las de verdad del cartucho en la página 1: 0x4000-0x7FFF.

Para cambiar cualquier cosa se edita `src/timepilot.notes` y se vuelve a lanzar
`make`: el listado se regenera y las comprobaciones dicen si sigue en pie.

### Cómo está hecho

El trazador (`tools/z80trace.py`) sigue el flujo desde el punto de entrada de la
cabecera y desde lo que declara `timepilot.entries`. Aquí lo que no se puede
deducir solo son **ocho tablas de despacho**: Time Pilot no pone la tabla detrás
del `call`, como hacen otros cartuchos, sino que la carga con un `ld hl,nn` y
salta con un `jp (hl)` que está en otro sitio. Cada una está declarada, con la
instrucción que la carga al lado.

Lo que no es código se deja como hueco, y cada hueco se cierra buscando la
instrucción que lo lee (`tools/quien_apunta.py`) y comprobando que el formato
encaja con lo que hace el código que lo consume.

Lo que no se puede leer, se dibuja. `tools/graficos.py` sube a una memoria de
vídeo de mentira lo mismo que sube el cartucho, con sus mismas direcciones, y
monta la pantalla con sus mismas listas de rótulos: si la lectura estuviera mal,
saldría ruido.

### Las herramientas que se han ido haciendo

| | |
|---|---|
| `tools/densidad.py` | mide, rutina a rutina, qué porcentaje del listado lleva comentario, y saca las que están por debajo del listón |
| `tools/valida_c.py` | caza los comentarios anclados a media instrucción y los repetidos |
| `tools/quien_toca_la_ram.py` | para cada byte de RAM, qué instrucciones lo nombran y desde dónde. Con esto se cazaron los errores del mapa de RAM |
| `tools/quien_apunta.py` | quién lee un hueco de datos, que es como se cierran |
| `tools/marca_konami.py` | busca al final de la ROM la marca oculta de Konami |
| `tools/graficos.py` | reconstruye la memoria de vídeo y dibuja las pantallas |
| `tools/omsx_*.tcl` | las medidas en openMSX, contadas en [En el emulador](POR-DENTRO.html) |

### Reproducibilidad

- ensamblar devuelve el sha256 del cartucho
- ningún rango declarado como datos sale como código en el trazado
- ningún punto de entrada cae dentro de un rango de datos
- los 16384 bytes están asignados: 8911 de código, 7473 de datos, 0 sin identificar

## El cartucho

### La cabecera y la máquina

Los dieciocho primeros bytes son la cabecera que lee la BIOS:

```
4000  41 42        "AB", la firma de un cartucho
4002  03 42        INIT = 0x4203
4004  00 00 00 00 00 00   STATEMENT, DEVICE y TEXT a cero
400A  00 x8        relleno
```

Con la cabecera en 0x4000 la BIOS mapea el cartucho en la **página 1**
(0x4000-0x7FFF) y salta a INIT al terminar de arrancar. INIT escribe
`jp 0x4037` en el gancho H.KEYI (0xFD9A), borra la RAM de 0xE000 a 0xE7FE y
deja la pila justo detrás, en 0xE7FF. A partir de ahí el trabajo se reparte: el
programa principal lleva la partida —marcador, vidas, cambio de época— y la
interrupción mueve todo lo que se ve.

Con 0xE000-0xE7FF de RAM basta un MSX de 16 KB.

### La memoria de vídeo

SCREEN 2, con los ocho registros de 0x4D05:

| registro | valor | qué dice |
|---|---|---|
| R0 | 0x02 | modo gráfico 2 |
| R1 | 0xE2 | 16 K, pantalla e interrupción encendidas, sprites de 16 × 16 |
| R2 | 0x0E | tabla de nombres en 0x3800 |
| R3 | 0x7F | tabla de color en 0x0000 |
| R4 | 0x07 | tabla de patrones en 0x2000 |
| R5 | 0x76 | atributos de sprite en 0x3B00 |
| R6 | 0x03 | patrones de sprite en 0x1800 |
| R7 | 0xE1 | tinta 14 sobre fondo 1 |

En SCREEN 2 la pantalla está partida en **tres tercios** de ocho filas, y cada
tercio tiene sus propios 256 patrones y sus propios colores. Time Pilot carga
los tres **iguales**: sube el primero y luego lo copia dos veces con
`COPIA_VRAM_A_VRAM` (0x4C97), que va leyendo y escribiendo byte a byte con 0x800
de salto. Como al llegar al segundo tercio ya está escrito, la copia se propaga
sola al tercero.

El área de juego son las 24 primeras columnas y las 24 filas; el marcador va en
la fila de arriba y en la columna 24 en adelante.

### Los caracteres

![Los caracteres del título y del menú](../imagenes/letras.png)

Los caracteres se suben con una lista de bloques (0x4BF8): dos bytes con la
dirección de VRAM, uno con cuántos vienen y los datos detrás. El título y el
menú están escritos con los caracteres 0xC3 en adelante, y la fuente del juego
—las letras y las cifras— con los 0xDC en adelante.

Lo curioso es que **son los mismos bytes**: 0x798B se sube dos veces, una como
final del bloque del menú y otra como principio de la fuente (0x427A), y con las
cifras de 0x79D3 pasa lo mismo (0x45E9). En SCREEN 2 el color va por carácter,
así que tener el mismo dibujo con dos números es lo que permite el mismo
alfabeto en dos colores sin ocupar el doble.

Los dieciséis primeros caracteres no son letras: los ocho primeros son los ocho
dibujos del disparo del jugador, el noveno la navecita con la que se pintan las
vidas (0x6A85), y luego vienen la marca de enemigo que falta —distinta en cada
época (0x6AD0)— y la casilla de debajo del avión (0x6AF0).

![Los primeros dieciséis caracteres](../imagenes/caracteres.png)

### Los sprites

La tabla de atributos son 32 sprites, y la copia de trabajo vive en RAM
(0xE380): la interrupción la sube entera a la VRAM en cada fotograma (0x40CA).
Al empezar cada época, siete grupos de tres bytes (cuántos, patrón, color)
reparten los 21 sprites que hacen falta —el avión, los enemigos, los disparos y
los rótulos (0x4DEB)— y los dejan todos fuera de la pantalla, en Y = 0xD1.

El avión es el único que cambia de dibujo: sus dieciséis patrones están en
0x6F2B y solo el que toca sube a la VRAM.

### El sonido

Tres canales de ocho bytes en 0xE020, 0xE028 y 0xE030, y un reproductor
(0x4160) que le da un paso a cada uno en cada fotograma. Un programa de sonido
es una tira de notas de **tres bytes**: el periodo fino, el periodo grueso con
el volumen en el nibble de arriba y el bit 3 para el ruido, y la duración. Con
el bit 7 de la duración puesto, la nota se va apagando sola escalón a escalón.
Un 0xFF termina el programa.

Un canal está callado cuando el byte alto de su puntero vale cero, y para
callarlo de golpe basta con apuntarlo a un 0xFF: eso es justo lo que hace 0x5C8F
con el que cierra el programa de 0x7E40.

### El mapa de la RAM

| dirección | qué guarda |
|---|---|
| 0xE000/0xE001 | modo de juego y jugador que juega |
| 0xE002/0xE003 | vidas de cada jugador |
| 0xE005/0xE006 | próximo escalón de vida extra |
| 0xE00B-0xE013 | puntos de los dos jugadores y el récord, en BCD |
| 0xE018 | la espera: la interrupción se la baja una vez cada 32 fotogramas |
| 0xE019 | el contador de fotogramas del que tira todo |
| 0xE01F | la fase del reparto de la interrupción (0-5) |
| 0xE020-0xE037 | los tres canales de sonido |
| 0xE120/0xE122 | enemigos que faltan por derribar, por jugador |
| 0xE121/0xE123 | cuántos hay en pantalla ahora mismo |
| 0xE126/0xE127 | cuántos han salido desde que empezó la vida |
| 0xE130-0xE134 | cuándo sale el próximo grupo y por dónde |
| 0xE145/0xE146 | el estado del avión y la dirección en la que vuela (0-15) |
| 0xE180-0xE183 | la época y la ronda de cada jugador |
| 0xE200-0xE20F | el bicho grande del final de época |
| 0xE210-0xE22F | las nueve nubes |
| 0xE230-0xE24F | los ocho disparos, cuatro bytes cada uno |
| 0xE260-0xE29F | las bombas de la época 1 y los disparos enemigos |
| 0xE2A0-0xE2CF | los misiles y el pasajero |
| 0xE2D0-0xE2FF | las siete fichas de enemigo, dieciséis bytes cada una |
| 0xE380-0xE3FF | la copia en RAM de la tabla de sprites |
| 0xE400-0xE4A0 | el taller donde se desplazan los caracteres |

El avión del jugador **no está en esta lista**, y no es un olvido: no tiene
ficha porque no se mueve. Está clavado en Y = 0x5C, X = 0x54 (0x5408); lo que se
mueve es todo lo demás.

### De qué está hecho

| | bytes | |
|---|---|---|
| código | 8911 | 54,4 % |
| datos | 7473 | 45,6 % |
| sin identificar | **0** | |

Los datos, por dentro:

| | bytes | |
|---|---|---|
| los diecisiete programas de sonido | 1.179 | se llevan casi todo el final del cartucho |
| el bicho grande de las cinco épocas | 1.113 | sus dibujos, el mapa de caracteres y el humo |
| los caracteres propios de cada época | 926 | los patrones de sprite de sus enemigos |
| el título, el menú y la fuente | 753 | |
| los patrones de sprite comunes | 617 | los que valen para todas las épocas |
| los dieciséis dibujos del avión | 512 | 32 bytes cada uno |
| las nubes | 542 | los dibujos, sus copias desplazadas y las tablas |
| tablas y listas de rótulos | 1.605 | los años, los choques, las direcciones, los despachos |
| relleno del final | 226 | 0xFF desde 0x7F1E hasta el último byte |

Ese relleno del final tiene su gracia: es justo donde otros cartuchos de Konami
llevan escondida su marca —el número de catálogo y el título en katakana—, un
detalle que documentó Manuel Pazos. Time Pilot no la lleva: desde 0x7F1E hasta
0x7FFF no hay más que 0xFF.

## El código

Casi nueve mil bytes de Z80 con 593 etiquetas y el armazón que Konami repetía en
sus cartuchos: la interrupción llevando lo que se mueve, un despachador que
salta por tablas y un reproductor de sonido de tres canales.

### La interrupción reparte el trabajo

INIT engancha `jp 0x4037` en H.KEYI y a partir de ahí hay dos programas
corriendo: el principal lleva la partida —el marcador, las vidas, el cambio de
época, el GAME OVER— y la interrupción mueve todo lo que se ve.

Lo interesante es que **no hace lo mismo en todos los fotogramas**. 0xE01F cuenta
de 0 a 5 y la tabla de seis entradas de 0x4118 dice qué toca:

| fotograma | qué se mueve |
|---|---|
| 0 | los disparos, las nubes, el avión y los choques |
| 1, 3 y 5 | los enemigos |
| 2 | el fondo que se desplaza |
| 4 | el bicho grande y la cuenta de la fase |

Tres de cada seis fotogramas van para los enemigos, que son lo que más hay. Y al
final de la interrupción se vuelve a mirar el estado del VDP: si mientras tanto
ha llegado otra, se da otro paso sin salir (0x410B), así que un fotograma largo
no se traga el siguiente.

Ese reparto está medido en el emulador y sale parejo: entre 8,8 y 11,1
milisegundos por fase. Las cifras están en [En el
emulador](POR-DENTRO.html).

### Los despachadores

Time Pilot no pone la tabla detrás del `call`, como hacen otros cartuchos de la
casa. El patrón aquí es:

```
	ld hl,<tabla>
	call 0x5961        ; hl = tabla[A]
	call 0x415E        ; jp (hl)
```

0x5961 son cinco instrucciones —`rlca`, sumar A a HL, leer la palabra— y 0x415E,
0x554E y 0x6696 son tres `jp (hl)` sueltos que hacen de *call (hl)*. Hay **ocho
tablas** así: las seis entradas del reparto de la interrupción, las dieciséis
direcciones de vuelo, las dieciséis del disparo, los ocho comportamientos de los
enemigos, los ocho arranques, y tres más de ocho pasos.

Como la tabla se carga con un `ld hl,nn` y el salto está en otro sitio, un
trazado estático no puede seguirlas: las ocho están declaradas a mano en
`src/timepilot.entries`, cada una con la instrucción que la carga.

### Las dieciséis direcciones

Todo lo que vuela lleva una dirección de 0 a 15 —la 0 es arriba, la 4 la
derecha— y una velocidad de dos componentes. Moverse es saltar a la rutina de su
dirección (0x52D9 y siguientes): cada una suma o resta las dos componentes a la
posición, **en BCD**, con `daa` detrás de cada suma y el acarreo pasando a la
casilla de al lado.

El avión del jugador es el único que gira poco a poco: el mando pide una
dirección y 0x53BB lo lleva hacia allí un paso por vez, por el lado corto. Los
demás cambian de rumbo de golpe.

### Los actores

| dónde | qué es | cuántos | bytes por ficha |
|---|---|---|---|
| 0xE200 | el bicho grande del final de época | 1 | 16 |
| 0xE210 | las nubes del fondo | 9 | — |
| 0xE230 | los disparos del jugador | 8 | 4 |
| 0xE260 | las bombas de la época 1 | 4 | 3 |
| 0xE270 | los disparos enemigos | 6 | 7 |
| 0xE2A0 | los misiles de las épocas 3, 4 y 5 | 4 | 9 |
| 0xE2CE | el pasajero | 1 | 2 |
| 0xE2D0 | los enemigos | 7 | 16 |

Los enemigos, los disparos enemigos, las bombas y los misiles se mueven con
sprites; las nubes, los disparos del jugador y el bicho grande, escribiendo
caracteres en la tabla de nombres. Esa es la diferencia importante del cartucho:
en el MSX solo caben cuatro sprites por línea, y dibujar los ocho disparos y
el bicho con caracteres ahorra nueve.

El avión del jugador no aparece en la lista porque no tiene ficha: no se mueve.

### Los ocho comportamientos

Cada ficha de enemigo lleva en su byte 1 cuál de los ocho comportamientos le
toca, y el despachador de 0x606C salta por la tabla de 0x605C. Dos de ellos
vuelan con la trayectoria escrita en una tabla:

- el **6** va en onda, con los 64 pasos de 0x6322: cada paso es cuánto se le
  suma a la Y y cuánto a la X. Los 32 primeros bajan 51 píxeles y los 32
  siguientes son su espejo exacto, así que la Y suma cero y el bicho vuelve a la
  altura de salida mientras avanza 106 píxeles.
- el **8** tiene dos trayectorias, y el registro R decide a cara o cruz cuál le
  toca a cada actor: la corta (0x62E2) son dieciséis tramos que suman +8 de giro,
  o sea una vuelta entera en 216 fotogramas; la larga (0x6302) abre los tramos
  hasta 64 fotogramas, 424 en total, y suma −6, así que no llega a cerrar el
  círculo.

Todos, al cambiar de rumbo, pasan por 0x63A2, que es donde se miran las dos
banderas del estado: con el bit 1 el actor le dispara al avión, y con el bit 3
suelta un misil. Las dos se apagan al usarse, así que cada una vale una vez.

### El sonido

Tres canales de ocho bytes y un reproductor que le da un paso a cada uno por
fotograma (0x4160). El programa de un canal es una tira de notas de tres bytes
—periodo fino, periodo grueso con el volumen y el bit del ruido, y duración— y
un 0xFF al final. Si la duración lleva el bit 7 puesto, la nota va bajando de
volumen sola.

Al arrancar un sonido nuevo se compara con el número del que ya suena en ese
canal: si el que suena vale más, no se le quita el sitio.

### Los choques

Todo se compara contra el mismo rectángulo, sacado de una tabla de seis
(0x4E64): los cuatro bytes son la Y mínima, la Y máxima, la X mínima y la X
máxima, y cada clase de choque tiene el suyo. Los disparos, que viven en
casillas de la tabla de nombres, se pasan antes a coordenadas de píxel
multiplicando por ocho (0x5C2A).

### La demo

Cuando nadie toca nada, la partida la juega 0x546B, y ahí está lo más raro del
cartucho: el mando de la demo no es un guión grabado ni un generador de números,
sino **el propio código**. Se coge el registro R, se le suma a 0x5399, y el byte
que haya ahí se mete en 0xE009 como si viniera del joystick.

## En el emulador

Todo lo demás de estas páginas sale de leer el binario. Esta página es lo
contrario: son medidas, tomadas sobre el cartucho corriendo en openMSX, y cada
una dice sobre qué ventana se ha tomado. Lo que no se ha medido, no está.

### Cómo se ha medido

La base es **una partida de verdad**, jugada y grabada en un Philips VG-8020 con
`tools/omsx_graba.tcl`: 170 segundos, la época 1 de t=10 a t=134, la 2 hasta
t=164 y el fin de partida en t=166. El replay se guarda entero, así que las
medidas se pueden repetir tantas veces como haga falta sobre exactamente la
misma partida.

`tools/omsx_repasa.tcl` la recorre segundo a segundo leyendo la RAM del juego y
dice en qué estado está en cada momento —demo o partida, época, ronda, vidas,
enemigos que faltan—, y con eso se elige la ventana: **de t=30 a t=90**, sesenta
segundos seguidos de partida en la época 1, sin demo por medio.

Luego `tools/omsx_mide.tcl` pone dos puntos de ruptura, uno en la entrada del
gancho del cartucho (0x4037) y otro en su salida (0x4112), y cronometra el
tiempo emulado entre los dos.

### Lo que tarda la interrupción

| | |
|---|---|
| interrupciones de la ROM en 60 s emulados | 2.980 |
| cuadros por segundo | 49,67 |
| tiempo dentro del gancho | 30,07 s de 60 |
| **porcentaje del cuadro** | **50,11 %** |
| por interrupción | 10,09 ms de un cuadro de 20,1 |
| la más corta / la más larga | 0,07 ms / 15,15 ms |

O sea que **la mitad del tiempo de la máquina se la lleva la interrupción del
cartucho**, y la otra mitad es todo lo que queda para el programa principal.

La cifra está comprobada con un segundo método que no comparte nada con el
primero: muestrear el contador de programa cada milisegundo y contar cuántas
muestras caen con la interrupción en marcha. Salen 30.048 muestras de 59.910,
o sea el **50,16 %** (`tools/omsx_control_pc.tcl`).

### Cuánto cuesta cada fase del ciclo de seis

La interrupción no hace lo mismo en todos los fotogramas: 0xE01F cuenta de 0 a 5
y cada fase mueve una cosa. Midiendo por fase, en la misma ventana:

| fase | qué mueve | ms de media |
|---|---|---|
| 0 | los disparos, las nubes, el avión y los choques | 10,18 |
| 1 | los enemigos | 10,14 |
| 2 | el fondo que se desplaza | 11,10 |
| 3 | los enemigos | 10,17 |
| 4 | el bicho grande y la cuenta de la fase | 8,81 |
| 5 | los enemigos | 10,17 |

Entre la fase más cara y la más barata hay **2,3 milisegundos**: el reparto está
equilibrado de verdad, no es solo una manera de ordenar el trabajo.

### Al VDP, por fotograma

| | |
|---|---|
| escrituras al puerto 0x98 (datos) | 360,6 |
| escrituras al puerto 0x99 (dirección) | 106,6 |

De las 360,6 de datos, **96 son siempre las mismas**: la tabla de atributos de
sprite entera, que la interrupción sube en cada fotograma desde su copia en RAM
(0x40CA) sin mirar si ha cambiado algo.

### Cuanto más hay volando, más cuesta

El 50 % de arriba es una ventana tranquila. Midiendo otras dos, con el mismo
método:

| ventana | qué pasaba | % del cuadro |
|---|---|---|
| replay, t=30 a t=90 | partida, época 1 | 50,11 % |
| 30 s pilotando | partida, época 1, de 25 a 17 enemigos por derribar | 59,04 % |
| 60 s de demo | la demo, que dispara sin parar | 71,32 % |

Las tres son medidas, no estimaciones. Lo que **no** está medido es el reparto
de esa diferencia: lo único que se puede decir sin salirse de lo comprobado es
que la ventana más cara es la que tiene más cosas en el aire, y que la demo,
que aprieta el botón en todos los fotogramas, es el peor caso de las tres.

### La trampa que costó una tarde

El primer intento de medir el coste fue muestrear el contador de programa y
contar cuántas muestras caían **entre 0x4037 y 0x4117**, que es el trozo de
cartucho donde vive el gancho. Salió un **1,20 %**.

Esa cifra no mide nada: el gancho llama a rutinas repartidas por todo el
cartucho, así que la mayor parte del tiempo el contador de programa está fuera
de ese rango aunque la interrupción esté trabajando. Lo que hay que contar no es
dónde está el PC, sino si se ha entrado y todavía no se ha salido: una bandera
que enciende el punto de ruptura de la entrada y apaga el de la salida.

Las dos cifras están en `medidas/control_pc.txt`, una al lado de la otra, por
si a alguien le sirve el aviso. Ahí, en `medidas/`, está la salida en crudo de
todas estas herramientas.

### Una cifra que sale igual medida que leída

Leyendo el código, 0xE120 arranca cada fase en 25 y baja uno por cada enemigo
derribado; cuando llega a cero sale el bicho grande y la cuenta se queda en 5.
Leyendo esa misma dirección segundo a segundo en el replay sale exactamente eso:
25 al empezar, bajando, y 5 en cuanto aparece el bicho. Es lo que se pide de una
medida: que confirme la lectura o la tire abajo.

### Las herramientas

| | |
|---|---|
| `tools/omsx_graba.tcl` | graba la partida en un replay |
| `tools/omsx_repasa.tcl` | repasa el replay segundo a segundo y dice qué había |
| `tools/omsx_mide.tcl` | la medida: interrupción, fases y VDP |
| `tools/omsx_control_pc.tcl` | el control independiente, por muestreo del PC |

El grabador lleva un `after quit { salva cierre }`: sin él, todo lo jugado desde
el último guardado automático se pierde al cerrar la ventana. Se aprendió
perdiendo una partida.

## Código compartido con otros cartuchos de Konami

Este desensamblado se ha comparado, instrucción por instrucción, con
todos los demás de Konami de la serie. Cuenta un bloque cuando las
mismas instrucciones, al menos seis desde una etiqueta hasta su `ret`
o su salto sin condición, están en los dos cartuchos; las direcciones
no se miran, porque cambian de un cartucho a otro. De los otros 57,
**6** tienen al menos un bloque en común con este; estos son los
que más comparten:

| Cartucho | Bloques | Instrucciones | Por ejemplo (aquí = allí) |
|---|---:|---:|---|
| [Frogger](https://antxiko.github.io/Frogger-disassembly/es/) | 16 | 236 | `CANAL_PON_VOLUMEN` (0x41B6) |
| [Hyper Olympic 1](https://antxiko.github.io/HyperOlympic1-disassembly/es/) | 2 | 14 | `PINTA_LA_PANTALLA_FIJA` (0x4A62) = `PINTA_EL_MARCO_DEL_MENU` |
| [Hyper Olympic 2](https://antxiko.github.io/HyperOlympic2-disassembly/es/) | 2 | 14 | `PINTA_LA_PANTALLA_FIJA` (0x4A62) = `PINTA_EL_MARCO_DEL_MENU` |

La matriz entera, los 58 cartuchos entre sí, está en
[Las rutinas](https://antxiko.github.io/MSX-disassembly-database/es/LAS-RUTINAS.html) de la base de datos de la
serie, con el método y el programa que la mide.
