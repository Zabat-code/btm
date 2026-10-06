# BRAVIESTALE — PROMPTS DE IMAGEN: BESTIARIO COMPLETO

Documento maestro de prompts para generar los sprites de monstruos (62 + 4 jefes del Capítulo 1).
Estilo base: anime fantasy digital painting, calidad tipo Overlord, sprite de monstruo para RPG por turnos, pose de combate/amenazante, fondo transparente o neutro oscuro, sin texto ni marcas de agua.

NOTA: los monstruos "aéreos" (Halcón, Grifo, Gaviota, Nix, Espíritu del Viento, Sílfide, Cristal Viviente, Duende Silvano) usan tipo AIRE. Era un error del proyecto base (Claude) haberlos puesto en Luz; se corrige a Aire para que texto y arte coincidan con la lógica de "aéreo = Aire". Los demás monstruos de la Sección 3 que NO son aéreos (Elemental de Sal) se quedan en Luz.

## MAPA: sprite_del_codigo -> nombre_del_prompt (los que USA el codigo hoy)

| sprite en codigo | nombre en doc | tipo | nota |
|------------------|---------------|------|------|
| goblin | [Goblin] | Tierra | ya mapeado a gorrak temporalmente |
| goblin_arquero | [Goblin Arquero] | Tierra | |
| lobo | [Lobo Salvaje] | Sombra | (usado como placeholder) |
| ogro | (no en doc, usar Gorrak) | Tierra | |
| troll_bosque | [Troll del Bosque — jefe] | Tierra | placeholder Gorrak hoy |
| bruja_personaje | [La Bruja del Bosque — primer encuentro] | Sombra | |
| bruja_arpia | [La Arpía — forma revelada] | Sombra/Aire | |
| mago_domador | [El Mago Domador — jefe final] | Sombra | placeholder Gorrak hoy |
| gorrak_orco | [Gorrak, Campeón del Coliseo] | Tierra | |
| bandido | (no en doc) | - | |
| enemigo_generico | (no en doc) | - | |

## SECCION 1 — AGUA (11)
[Sirena Varada], [Medusa Flotante], [Pulpo Playero], [Ninfa del Rio], [Serpiente Acuatica],
[Rana Gigante Toxica], [Cangrejo Ermitano Encantado], [Espectro del Oasis], [Espiritu del Musgo],
[Slime Acido], [Elemental de Agua]

## SECCION 2 — FUEGO (6)
[Djinn Menor], [Serpiente de Fuego], [Salamandra de Dunas], [Elemental de Tormenta],
[Wyvern Menor], [Anguila Electrica Mistica]

## SECCION 3 — LUZ (9, incluye aereos)
[Duende Silvano], [Gaviota Colosal], [Elemental de Sal], [Nix Susurrante], [Halcon Espectral],
[Espiritu del Viento], [Grifo Joven], [Silfide Traviesa], [Cristal Viviente]

## SECCION 4 — SOMBRA (17)
[Lobo Salvaje], [Hada Corrupta], [Arana Gigante], [Cuervo Presagio], [Oso Embrujado],
[Kelpie], [Piranha Espectral], [Murcielago Gigante], [Espectro de Naufragio],
[Espectro de las Profundidades], [Momia Antigua], [Nomada Maldito], [Buitre Carronero],
[Enano Corrupto], [Arana Cavernaria], [Cuervo de Guerra], [Buitre de las Cumbres]

## SECCION 5 — TIERRA (19, el Oso Embrujado va en Sombra)
[Goblin], [Goblin Arquero], [Ent Menor], [Cangrejo Gigante], [Momia de Arena], [Tiburon de Arena],
[Escorpion Gigante], [Escarabajo Acorazado], [Golem de Arena], [Cangrejo de Rio Blindado],
[Guardian de Coral], [Gusano de Roca], [Kobold Minero], [Basilisco Joven], [Troglodita]

## SECCION 6 — JEFES (4 + Gorrak)
[Troll del Bosque — jefe], [La Bruja del Bosque — primer encuentro], [La Arpía — forma revelada],
[El Mago Domador — jefe final], [Gorrak, Campeon del Coliseo — jefe opcional]

## FLUJO DE GENERACION (chat bot -> descargas -> procesar)
1. El chat bot de Telegram genera segun estos prompts y suelta en descargas/characters/ o descargas/bg/.
2. Hermes (rembg en venv hermes-agent) quita el fondo -> characters_transparent/.
3. Se mapean en 00_images_placeholder.rpy con image <sprite> = "characters/<archivo>.png".
4. Los monstruos actuales (goblin, troll_bosque, etc.) hoy usan Gorrak como placeholder.

## NOTA
62 monstruos del doc pero el codigo solo usa ~11 tipos hoy. El resto es libreria para futuros encuentros/capitulos. Si se corrige la asignacion de tipos (ej. aereos a Aire real), avisar.