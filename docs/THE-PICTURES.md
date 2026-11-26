# What the cartridge draws

Each of these pictures is the cartridge replayed outside it: the characters go up the way the ROM sends them, with their colours, and the screen is built from the same label lists. Under each caption is the address it comes from.

![0x4A62 — the title screen, built from the label lists at 0x4EAB and 0x4E90 over the characters INIT uploads](imagenes/titulo.png)

*0x4A62 — the title screen, built from the label lists at 0x4EAB and 0x4E90 over the characters INIT uploads*

![0x4EE8 — and with the four menu options on top: one or two players, with joystick or keyboard. Each option is one more label list](imagenes/menu.png)

*0x4EE8 — and with the four menu options on top: one or two players, with joystick or keyboard. Each option is one more label list*

![0x7792 and 0x798B — the characters all of that is written with, in their colours. On the right are the same bytes uploaded again under another character number, which is how they come out in two colours](imagenes/letras.png)

*0x7792 and 0x798B — the characters all of that is written with, in their colours. On the right are the same bytes uploaded again under another character number, which is how they come out in two colours*

![0x6F2B — the sixteen drawings of the plane, one per direction of flight, 32 bytes each. Only one is in video memory: the one in use](imagenes/aviones.png)

*0x6F2B — the sixteen drawings of the plane, one per direction of flight, 32 bytes each. Only one is in video memory: the one in use*

![0x712B — some of the common sprite patterns, the ones that work for every era](imagenes/sprites.png)

*0x712B — some of the common sprite patterns, the ones that work for every era*

![the era 1 screen built in full: the sky and its colours (0x4D39), the nine clouds in the cells 0x4CE9 gives, the plane, and the scoreboard with its year, its lives and the marks for the enemies still to go](imagenes/partida1.png)

*the era 1 screen built in full: the sky and its colours (0x4D39), the nine clouds in the cells 0x4CE9 gives, the plane, and the scoreboard with its year, its lives and the marks for the enemies still to go*

![0x6D3C — the era 3 big machine with its shifted copies, exactly as it goes up to video memory: it is not a sprite but 24 characters written into the name table](imagenes/bicho3.png)

*0x6D3C — the era 3 big machine with its shifted copies, exactly as it goes up to video memory: it is not a sprite but 24 characters written into the name table*

![the first sixteen characters of the game, in their colours: the eight drawings of the shot —those little dots— and the little ship of the lives (0x6A85), the sky, the mark for an enemy still to go (0x6AD0) and the cell that goes underneath the plane (0x6AF0)](imagenes/caracteres.png)

*the first sixteen characters of the game, in their colours: the eight drawings of the shot —those little dots— and the little ship of the lives (0x6A85), the sky, the mark for an enemy still to go (0x6AD0) and the cell that goes underneath the plane (0x6AF0)*
