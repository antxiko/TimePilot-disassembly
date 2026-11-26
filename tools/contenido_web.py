#!/usr/bin/env python3
"""EL CONTENIDO de la web de este juego: lo unico que es de este juego.

jekyll.py y make_web.py son la maquinaria y no llevan dentro el nombre de
ningun juego: lo leen de aqui.
"""

NOMBRE = 'Time Pilot'
EDITOR = ''
ANIO = 1983
REPOSITORIO = 'https://github.com/antxiko/TimePilot-disassembly'

CODIGO = 8911
COMPORTAMIENTOS = 8
DATOS = 7473
DIRECCIONES = 16
EPOCAS = 5
ESTILO = '\n:root{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;--linea:#23262e;\n  --rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n@media (prefers-color-scheme:light){:root{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;\n  --panel:#f7f6f2;--linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}}\n:root[data-theme="dark"]{--tinta:#cfd0d4;--suave:#83868f;--fondo:#000;--panel:#0c0e13;\n  --linea:#23262e;--rojo:#ff897d;--cyan:#65dbef;--verde:#3eb849;--oro:#ded087}\n:root[data-theme="light"]{--tinta:#191a1e;--suave:#5a5d66;--fondo:#e9e7e1;--panel:#f7f6f2;\n  --linea:#d0cdc5;--rojo:#b23f34;--cyan:#1c6b7c;--verde:#2b7734;--oro:#8a7420}\n*{box-sizing:border-box}\nbody{margin:0;background:var(--fondo);color:var(--tinta);padding:0 1.25rem 6rem;\n  font:15px/1.7 ui-monospace,"SF Mono",Menlo,Consolas,monospace}\n.w{max-width:1120px;margin:0 auto}\n.n{max-width:68ch}\nh1,h2,h3,h4{font-weight:400;text-wrap:balance}\na{color:var(--cyan)}\nimg{image-rendering:pixelated;max-width:100%;height:auto;display:block}\nheader.top{display:flex;flex-direction:column;align-items:center;gap:1.5rem;\n  padding:4rem 0 2rem;text-align:center}\nheader.top img{width:min(100%,642px)}\n.claim{max-width:60ch;color:var(--suave);font-size:1.05rem}\n.claim b{color:var(--tinta);font-weight:400}\n.ficha{display:flex;flex-wrap:wrap;justify-content:center;gap:0 1.5rem;width:100%;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--suave);\n  border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);padding:.85rem 0}\n.ficha b{color:var(--rojo);font-weight:400}\nnav{display:flex;flex-wrap:wrap;gap:1.25rem;justify-content:center;padding:1.25rem 0;\n  font-size:12px;letter-spacing:.08em;text-transform:uppercase}\nnav a{color:var(--suave);text-decoration:none;border-bottom:1px solid transparent}\nnav a:hover,nav a:focus{color:var(--tinta);border-bottom-color:var(--rojo)}\nnav.docs{border-top:1px solid var(--linea);border-bottom:1px solid var(--linea);\n  margin-bottom:1rem}\nsection{margin-top:4.5rem;scroll-margin-top:1rem}\nsection>h2{font-size:1rem;letter-spacing:.1em;text-transform:uppercase;\n  border-left:3px solid var(--rojo);padding-left:.9rem;margin:0 0 1.5rem}\n.cifras{display:grid;gap:1px;background:var(--linea);border:1px solid var(--linea);\n  grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}\n.cifra{background:var(--panel);padding:1.1rem}\n.cifra b{display:block;font-size:1.7rem;color:var(--oro);font-weight:400;\n  font-variant-numeric:tabular-nums;line-height:1.2}\n.cifra span{font-size:11px;letter-spacing:.07em;text-transform:uppercase;color:var(--suave)}\n.hall{border-top:1px solid var(--linea);padding-top:1.75rem;margin-top:2.5rem}\n.hall:first-of-type{border-top:0;padding-top:0;margin-top:0}\n.hall h3{margin:0 0 .75rem;font-size:1.15rem;color:var(--rojo)}\n.hall h4{color:var(--oro);margin:1.5rem 0 .5rem;font-size:.95rem}\n.hall p{margin:0 0 1rem}\npre.asm{background:var(--panel);border-left:2px solid var(--verde);margin:1.25rem 0;\n  padding:1rem 1.1rem;overflow-x:auto;font-size:13px;line-height:1.6;color:var(--tinta)}\n.par{display:grid;gap:1.25rem;grid-template-columns:1fr}\n@media(min-width:820px){.par{grid-template-columns:1fr 1fr}}\n.par figure{margin:0}\ntable{border-collapse:collapse;width:100%;margin:1.25rem 0;font-size:13px;display:block;\n  overflow-x:auto}\nth,td{text-align:left;padding:.5rem .75rem;border-bottom:1px solid var(--linea)}\nth{color:var(--suave);font-weight:400;font-size:11px;letter-spacing:.07em;text-transform:uppercase}\ntd.num{font-variant-numeric:tabular-nums;color:var(--oro)}\n.nivel{margin-top:2rem}\n.nivel h3{margin:0 0 .9rem;font-size:.95rem;letter-spacing:.06em;text-transform:uppercase}\n.nivel em{color:var(--cyan);font-style:normal}\n.sep{color:var(--suave);margin:0 .6rem}\n.rejilla{display:grid;gap:.9rem;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}\n.rejilla figure{margin:0;background:var(--panel);box-shadow:0 0 0 1px var(--linea)}\n.rejilla figcaption{display:flex;justify-content:space-between;padding:.45rem .65rem;\n  font-size:11px;color:var(--suave);border-top:1px solid var(--linea)}\n.dir{font-variant-numeric:tabular-nums;color:var(--verde)}\nfooter{margin-top:5rem;padding-top:1.5rem;border-top:1px solid var(--linea);\n  color:var(--suave);font-size:12px}\n\n/* Aviso de trabajo en curso: tiene que verse antes que las cifras, porque un\n   100% mal leido hace mas dano que no ponerlo. */\n.aviso{background:#3a2a10;border-left:3px solid var(--oro);margin:1.5rem auto;\n  padding:1rem 1.2rem;max-width:900px;border-radius:4px}\n.aviso p{margin:0;color:var(--tinta);font-size:15px;line-height:1.65}\n.galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));\n  gap:1.5rem;margin:1.5rem 0}\n.galeria figure{margin:0}\n.galeria img{width:100%;height:auto;image-rendering:pixelated;\n  border:1px solid var(--linea);border-radius:3px}\n.galeria figcaption{color:var(--suave);font-size:13px;margin-top:.5rem}\naudio{display:block;width:100%;max-width:640px;margin:.75rem 0 1.5rem}\n'

PIE_LEGAL = {'es': '<em>Time Pilot</em> lo publico Konami para MSX; su numero de catalogo es RC-703 y el propio cartucho firma <b>&copy;KONAMI 1983</b>, dos veces y con su propia fuente: bajo el titulo y al pie del marcador. No hay creditos ni iniciales en ninguna parte del binario. Todos los derechos sobre el juego siguen siendo de sus titulares. Este trabajo es de preservacion, estudio y documentacion.', 'en': '<em>Time Pilot</em> was published by Konami for the MSX; its catalogue number is RC-703 and the cartridge itself signs <b>&copy;KONAMI 1983</b> twice, in its own font: under the title and at the foot of the scoreboard. There are no credits and no initials anywhere in the binary. All rights in the game remain with their holders. This is preservation, study and documentation work.'}

PORTADA = {
    'es': dict(
        titulo='Time Pilot — desensamblado comentado',
        claim='Un cartucho de 16 KB en el que el avión no se mueve: gira. Los disparos y el bicho del final de época no son sprites, son letras de la pantalla que miran antes de escribirse, y la interrupción reparte el trabajo en un ciclo de seis fotogramas.',
        ficha=['Konami · <b>©KONAMI 1983</b>', 'Cartucho <b>RC-703</b>, 16 KB', 'MSX1 · <b>página 1</b>', 'Volcado <b>183e8026…</b>'],
        h_num='El juego en cifras',
        cifras=[('100 %', 'del binario explicado'), ('5', 'épocas, de 1910 a 2001'), ('16', 'direcciones de vuelo'), ('8', 'comportamientos de enemigo'), ('8.911', 'bytes de código'), ('7.473', 'bytes de datos'), ('0', 'bytes sin identificar'), ('50,1 %', 'del fotograma se lo come la interrupción, medido')],
        pie_leg='Esto es trabajo de documentación y preservación: el código y los gráficos siguen siendo de sus autores y de Konami, y la imagen del cartucho no se distribuye.',
        aviso='<b>Aquí no hay ni una captura de pantalla.</b> Las imágenes están dibujadas repitiendo lo que hace el cartucho: se sube a la memoria de vídeo lo mismo que sube él, con sus mismas direcciones, y se monta la pantalla con sus mismas listas. Lo demás —el listado y las cifras— sale del binario y se reproduce con <code>make</code>.',
    ),
    'en': dict(
        titulo='Time Pilot — a commented disassembly',
        claim='A 16 KB cartridge where the plane does not move: it turns. The shots and the end-of-era machine are not sprites but screen characters that look before they write, and the interrupt spreads its work over a six-frame cycle.',
        ficha=['Konami · <b>©KONAMI 1983</b>', 'An <b>RC-703</b> 16 KB cartridge', 'MSX1 · <b>page 1</b>', 'Dump <b>183e8026…</b>'],
        h_num='The game in numbers',
        cifras=[('100%', 'of the binary explained'), ('5', 'eras, from 1910 to 2001'), ('16', 'directions of flight'), ('8', 'enemy behaviours'), ('8,911', 'bytes of code'), ('7,473', 'bytes of data'), ('0', 'bytes unidentified'), ('50.1%', 'of the frame goes on the interrupt, measured')],
        pie_leg='This is documentation and preservation work: the code and artwork still belong to their authors and to Konami, and the cartridge image is not distributed.',
        aviso='<b>There is not one screenshot here.</b> The pictures are drawn by repeating what the cartridge does: the same bytes go up to video memory at the same addresses, and the screen is built from its own label lists. Everything else —the listing and the numbers— comes from the binary and is reproducible with <code>make</code>.',
    ),
}

PAGINAS = [
    [('THE-GAME.html', 'EL-JUEGO.html', 'The game', 'El juego',
      'what the game is and how it plays',
      'qu&eacute; es el juego y c&oacute;mo se juega'),
     ('THE-PICTURES.html', 'LAS-IMAGENES.html', 'What the cartridge draws', 'Lo que el cartucho dibuja',
      'every picture drawn from the ROM, with its caption',
      'todas las im&aacute;genes dibujadas desde la ROM, con su pie'),
     ('THE-MUSIC.html', 'LA-MUSICA.html', 'The music', 'La m&#250;sica',
      'the tunes, from its own sound engine',
      'las m&uacute;sicas, de su propio motor de sonido')],
    [('CURIOSITIES.html', 'CURIOSIDADES.html', 'Curiosities', 'Curiosidades',
      'what turned up when taking it apart, and what is still open',
      'lo que apareci&oacute; al desmontarlo y lo que queda abierto')],
    [('UNDER-THE-HOOD.html', 'POR-DENTRO.html', 'Under the hood', 'Por dentro',
      'getting started, the cartridge, the code and the emulator',
      'empezar, el cartucho, el c&oacute;digo y el emulador')],
]

VIEJAS = {
    'FINDINGS.html': 'CURIOSITIES.html',
    'HALLAZGOS.html': 'CURIOSIDADES.html',
    'GETTING-STARTED.html': 'UNDER-THE-HOOD.html',
    'EMPEZAR.html': 'POR-DENTRO.html',
    'IN-THE-EMULATOR.html': 'UNDER-THE-HOOD.html',
    'EN-EL-EMULADOR.html': 'POR-DENTRO.html',
    'OPEN-QUESTIONS.html': 'CURIOSITIES.html',
    'PREGUNTAS-ABIERTAS.html': 'CURIOSIDADES.html',
    'THE-CARTRIDGE.html': 'UNDER-THE-HOOD.html',
    'EL-CARTUCHO.html': 'POR-DENTRO.html',
    'THE-CODE.html': 'UNDER-THE-HOOD.html',
    'EL-CODIGO.html': 'POR-DENTRO.html',
}

LOGOTIPO = 'logo.png'

# Los pies de las imagenes de la galeria: (imagen, pie en castellano, pie en ingles)
GALERIA = [('titulo.png',
  '0x4A62 — la pantalla de título, montada con las listas de rótulos de 0x4EAB y 0x4E90 sobre los '
  'caracteres que sube INIT',
  '0x4A62 — the title screen, built from the label lists at 0x4EAB and 0x4E90 over the characters '
  'INIT uploads'),
 ('menu.png',
  '0x4EE8 — y con las cuatro opciones del menú encima: uno o dos jugadores, con joystick o con '
  'teclado. Cada opción es una lista de rótulos más',
  '0x4EE8 — and with the four menu options on top: one or two players, with joystick or keyboard. '
  'Each option is one more label list'),
 ('letras.png',
  '0x7792 y 0x798B — los caracteres con los que está escrito todo eso, con su color. A la derecha '
  'están los mismos bytes subidos otra vez con otro número de carácter, que es como salen en dos '
  'colores',
  '0x7792 and 0x798B — the characters all of that is written with, in their colours. On the right '
  'are the same bytes uploaded again under another character number, which is how they come out in '
  'two colours'),
 ('aviones.png',
  '0x6F2B — los dieciséis dibujos del avión, uno por dirección de vuelo, de 32 bytes cada uno. En '
  'la memoria de vídeo solo hay uno: el que toca',
  '0x6F2B — the sixteen drawings of the plane, one per direction of flight, 32 bytes each. Only '
  'one is in video memory: the one in use'),
 ('sprites.png',
  '0x712B — parte de los patrones de sprite comunes, los que valen para todas las épocas',
  '0x712B — some of the common sprite patterns, the ones that work for every era'),
 ('partida1.png',
  'la pantalla de la época 1 montada entera: el cielo y sus colores (0x4D39), las nueve nubes por '
  'las casillas que dice 0x4CE9, el avión, y el marcador con su año, sus vidas y las marcas de los '
  'enemigos que faltan',
  'the era 1 screen built in full: the sky and its colours (0x4D39), the nine clouds in the cells '
  '0x4CE9 gives, the plane, and the scoreboard with its year, its lives and the marks for the '
  'enemies still to go'),
 ('bicho3.png',
  '0x6D3C — el bicho grande de la época 3 con sus copias desplazadas, tal como se sube a la '
  'memoria de vídeo: no es un sprite, son 24 caracteres que se escriben en la tabla de nombres',
  '0x6D3C — the era 3 big machine with its shifted copies, exactly as it goes up to video memory: '
  'it is not a sprite but 24 characters written into the name table'),
 ('caracteres.png',
  'los dieciséis primeros caracteres del juego, con sus colores: los ocho dibujos del disparo '
  '—esos puntitos— y la navecita de las vidas (0x6A85), el cielo, la marca del enemigo que falta '
  '(0x6AD0) y la casilla que va debajo del avión (0x6AF0)',
  'the first sixteen characters of the game, in their colours: the eight drawings of the shot '
  '—those little dots— and the little ship of the lives (0x6A85), the sky, the mark for an enemy '
  'still to go (0x6AD0) and the cell that goes underneath the plane (0x6AF0)')]
