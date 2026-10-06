# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 02_personajes.rpy
#  Characters, sprites, backgrounds, transforms
# ════════════════════════════════════════════════════════════════

# ─── Protagonista y compañeros ───
define p = Character("[player_name]", color="#ffffff")
define mira = Character("Mira", color="#4fc3f7", image="mira")
define irene = Character("Irene", color="#a7d7ca")
image irene1 = "images/sprites/irene1.png"
define dorian = Character("Dorian", color="#a1887f", image="dorian")
define theron = Character("Theron", color="#ff7043", image="theron")
define wren = Character("Wren", color="#fff176", image="wren")
define elyra = Character("Elyra", color="#81d4fa", image="elyra")
define sable = Character("Sable", color="#90a4ae", image="sable")
define gorrak = Character("Gorrak", color="#d7a36d")

# ─── Antagonistas ───
define karmilla = Character("Karmilla", color="#ce93d8")
define morwena = Character("Morwena", color="#ba68c8")
define destigio = Character("Destigio", color="#212121")
define occam = Character("Occam", color="#b0bec5")
define veltes = Character("Veltes", color="#80cbc4")

# ─── Aldenbrock ───
define bram = Character("Bram", color="#bcaaa4", image="bram")
define ysolda = Character("Ysolda", color="#fff9c4")
define hector = Character("Héctor", color="#8d6e63")
define tomas = Character("Tomas", color="#aed581")
define aldric = Character("Aldric", color="#90caf9")
define perrin = Character("Perrin", color="#80cbc4")
define lia = Character("Lía", color="#f48fb1")
define miranda = Character("Miranda", color="#f48fb1")
define greta = Character("Greta", color="#c5e1a5")
define elric = Character("Elric", color="#e6ee9c")
define granjero = Character("Granjero", color="#aed581")
define soldado = Character("Soldado", color="#b0bec5")
define nadia = Character("Nadia", color="#a1887f")
define forastero = Character("Forastero", color="#4a4a4a")
define loba = Character("Loba", color="#a1887f")

# ─── Ciudadela ───
define thrain = Character("Thrain", color="#795548")
define lyanwe = Character("Lyanwe", color="#b39ddb")
define old_nessa = Character("Old Nessa", color="#a5d6a7")
define tobbin = Character("Tobbin", color="#ffcc80")
define marta = Character("Marta", color="#bcaaa4")
define ralf = Character("Ralf", color="#aed581")
define thomas = Character("Thomas", color="#90caf9")
define alindras = Character("Alindras", color="#b39ddb")

# ─── Puerto Ballenar ───
define aldous = Character("Sabio Aldous", color="#b0bec5")
define coral = Character("Coral", color="#4dd0e1")
define miro = Character("Miro", color="#ffb74d")
define predicadora = Character("La Predicadora", color="#ef9a9a")
define maese_ferro = Character("Maese Ferro", color="#b0bec5")
define marek = Character("Marek", color="#607d8b")
define orin = Character("Orin", color="#4db6ac")
define geras = Character("Geras", color="#9fa8da")

# ─── Extenia / Quazelia ───
define varin = Character("Lord Varin", color="#ce93d8")
define sargento_kael = Character("Sargento Kael", color="#b0bec5")
define lothar = Character("Rey Lothar", color="#ef5350")
define cedric = Character("Príncipe Cedric", color="#ab47bc")
define ree = Character("Capitana Ree", color="#4dd0e1")
define ivo = Character("Ivo", color="#ffcc80")
define lia_quazelia = Character("Lía de Quazelia", color="#f48fb1")

# ════════════════════════════════════════════════════════════════
#  SPRITES
# ════════════════════════════════════════════════════════════════

image prota1 = "images/sprites/prota1.png"

image mira1 = expresion_compuesta("mira", "neutral")

image dorian1 = expresion_compuesta("dorian", "neutral")

image theron1 = expresion_compuesta("theron", "neutral")

image wren1 = expresion_compuesta("wren", "neutral")

image elyra1 = expresion_compuesta("elyra", "neutral")

image sable1 = expresion_compuesta("sable", "neutral")
image gorrak1 = "images/enemigos/gorrak1.png"

image ysolda1 = "images/sprites/ysolda1.png"
image bram1 = expresion_compuesta("bram", "neutral")
image aldric1 = "images/sprites/aldric1.png"
image miranda1 = "images/sprites/miranda1.png"
image hector1 = "images/sprites/hector_medieval.png"
image tomas1 = "images/sprites/tomas1.png"
image greta1 = "images/sprites/greta1.png"
image elric1 = "images/sprites/elric1.png"
image soldado1 = "images/sprites/soldado1.png"
image loba1 = "images/enemigos/loba1.png"
image thrain1 = "images/sprites/thrain1.png"
image lyanwe1 = "images/sprites/lyanwe1.png"
image old_nessa1 = "images/sprites/old_nessa1.png"
image tobbin1 = "images/sprites/tobbin1.png"
image marta1 = "images/sprites/marta1.png"
image nadia1 = "images/sprites/nadia1.png"
image forastero1 = "images/sprites/forastero1.png"
image ralf1 = "images/sprites/ralf1.png"
image alindras1 = "images/sprites/alindras1.png"

image goblin1 = "images/enemigos/goblin1.png"
image goblin_arquero1 = "images/enemigos/goblin_arquero1.png"
image lobo_salvaje1 = "images/enemigos/lobo_salvaje1.png"
image troll1 = "images/enemigos/troll1.png"
image alraune1 = "images/enemigos/alraune1.png"
image karmilla1 = "images/enemigos/karmilla1.png"
image morwena1 = "images/enemigos/morwena1.png"
image destigio1 = "images/enemigos/destigio1.png"
image occam1 = "images/enemigos/occam1.png"

# ════════════════════════════════════════════════════════════════
#  BACKGROUNDS — Aldenbrock
# ════════════════════════════════════════════════════════════════
image bg_forja_interior = Transform("images/bg/bg_forja_interior.png", xysize=(1280, 720))
image bg_habitacion_kael = Transform("images/bg/bg_habitacion_kael.png", xysize=(1280, 720))
image bg_plaza_aldenbrock = Transform("images/bg/bg_plaza_aldenbrock.png", xysize=(1280, 720))
image bg_escuela_interior = Transform("images/bg/bg_escuela_interior.png", xysize=(1280, 720))
image bg_academia = Transform("images/bg/bg_academia.png", xysize=(1280, 720))
image bg_boticaria_interior = Transform("images/bg/bg_boticaria_revision.png", xysize=(1280, 720))
image bg_claro_entrenamiento = Transform("images/bg/bg_claro_entrenamiento.png", xysize=(1280, 720))
image bg_casa_mira = Transform("images/bg/bg_casa_mira.png", xysize=(1280, 720))
image bg_casa_dorian = Transform("images/bg/bg_casa_dorian.png", xysize=(1280, 720))
image bg_bosque_gris = Transform("images/bg/bg_bosque_gris.png", xysize=(1280, 720))
image bg_huerto_plantacion = Transform("images/bg/bg_huerto_plantacion.png", xysize=(1280, 720))
image bg_puente_troll = Transform("images/bg/bg_puente_troll.png", xysize=(1280, 720))
image bg_camino_ciudadela = Transform("images/bg/bg_camino_ciudadela.png", xysize=(1280, 720))
image bg_casa_karmilla_exterior = Transform("images/bg/bg_casa_karmilla_exterior.png", xysize=(1280, 720))
image bg_templo = Transform("images/bg/bg_templo.png", xysize=(1280, 720))
image bg_sotano_bram = Transform("images/bg/bg_sotano_bram.png", xysize=(1280, 720))

# ─── Ciudadela ───
image bg_ciudadela_plaza = Transform("images/bg/bg_ciudadela_plaza.png", xysize=(1280, 720))
image bg_gremio_aventureros = Transform("images/bg/bg_gremio_aventureros.png", xysize=(1280, 720))
image bg_herreria_thrain = Transform("images/bg/bg_herreria_thrain.png", xysize=(1280, 720))
image bg_muralla_ciudadela = Transform("images/bg/bg_muralla_ciudadela.png", xysize=(1280, 720))
image bg_biblioteca = Transform("images/bg/bg_biblioteca.png", xysize=(1280, 720))
image bg_botica = Transform("images/bg/bg_botica.png", xysize=(1280, 720))
image bg_taberna = Transform("images/bg/bg_taberna.png", xysize=(1280, 720))
image bg_barrio_refugiados = Transform("images/bg/bg_barrio_refugiados.png", xysize=(1280, 720))
image bg_coliseo = Transform("images/bg/bg_coliseo.png", xysize=(1280, 720))
image bg_puerta_norte = Transform("images/bg/bg_puerta_norte.png", xysize=(1280, 720))

# ─── Puerto Ballenar ───
image bg_puerto_ballenar = Transform("images/bg/bg_puerto_ballenar.png", xysize=(1280, 720))
image bg_muelle_ballenar = Transform("images/bg/bg_muelle_ballenar.png", xysize=(1280, 720))
image bg_taberna_ballenar = Transform("images/bg/bg_taberna_ballenar.png", xysize=(1280, 720))
image bg_mercado_ballenar = Transform("images/bg/bg_mercado_ballenar.png", xysize=(1280, 720))
image bg_playa_ballenar = Transform("images/bg/bg_playa_ballenar.png", xysize=(1280, 720))
image bg_cuartel_ballenar = Transform("images/bg/bg_cuartel_ballenar.png", xysize=(1280, 720))
image bg_templo_ballenar = Transform("images/bg/bg_templo_ballenar.png", xysize=(1280, 720))

# ─── Otros capítulos ───
image bg_caleta_rovena = Transform("images/bg/bg_caleta_rovena.png", xysize=(1280, 720))
image bg_bahia_wyndmere = Transform("images/bg/bg_bahia_wyndmere.png", xysize=(1280, 720))
image bg_lumenia = Transform("images/bg/bg_lumenia.png", xysize=(1280, 720))
image bg_slevferia = Transform("images/bg/bg_slevferia.png", xysize=(1280, 720))
image bg_extenia = Transform("images/bg/bg_extenia.png", xysize=(1280, 720))
image bg_quazelia = Transform("images/bg/bg_quazelia.png", xysize=(1280, 720))
image bg_quazelia_bunker_entrada = Transform("images/bg/bg_quazelia_bunker_entrada.png", xysize=(1280, 720))
image bg_continente_olvidado = Transform("images/bg/bg_continente_olvidado.png", xysize=(1280, 720))

# ─── Combate ───
image bg_combate_bosque = Transform("images/bg/bg_combate_bosque.png", xysize=(1280, 720))
image bg_combate_cueva = Transform("images/bg/bg_combate_cueva.png", xysize=(1280, 720))
image bg_combate_ciudadela = Transform("images/bg/bg_combate_ciudadela.png", xysize=(1280, 720))
image bg_combate_puertas = Transform("images/bg/bg_combate_puertas.png", xysize=(1280, 720))
image bg_combate_final = Transform("images/bg/bg_combate_final.png", xysize=(1280, 720))

# ─── UI ───
image flecha_n = "images/ui/flecha_n.png"
image flecha_s = "images/ui/flecha_s.png"
image flecha_e = "images/ui/flecha_e.png"
image flecha_o = "images/ui/flecha_o.png"

# ════════════════════════════════════════════════════════════════
#  TRANSFORMS
# ════════════════════════════════════════════════════════════════

transform sprite_nodo(pos_x=640):
    zoom 0.40
    xanchor 0.5
    yanchor 1.0
    xpos pos_x
    ypos 720

transform sprite_dialogo:
    # Mantiene la misma escala del sprite en el nodo; la entrada al dialogo
    # solo cambia la posicion para que no haya un tercer tamano inesperado.
    zoom 0.40
    xanchor 0.5
    yanchor 1.0
    xpos 280
    ypos 720

transform sprite_prota_dialogo:
    zoom 0.40
    xanchor 0.5
    yanchor 1.0
    xpos 1000
    ypos 720

transform sprite_prota_fuera:
    zoom 0.40
    xanchor 0.5
    yanchor 1.0
    xpos 1500
    ypos 720

transform sprite_batalla_enemigo:
    # Arte completo de 1024x1536: se reduce proporcionalmente para que no
    # quede cortado dentro de la tarjeta de combate.
    zoom 0.115
    xanchor 0.5
    yanchor 1.0

transform sprite_batalla_jefe:
    # Los jefes conservan el cuerpo entero, pero ocupan mas presencia visual.
    zoom 0.16
    xanchor 0.5
    yanchor 1.0

transform sprite_batalla_heroe:
    # Los personajes jugables usan el mismo cuerpo entero, sin recorte cuadrado.
    zoom 0.115
    xanchor 0.5
    yanchor 1.0

transform bg_escalado:
    xalign 0.5
    yalign 0.5


# ─── Sprites aprobados añadidos 2026-09-21 ───
image orin1 = "images/sprites/orin1.png"
image marek1 = "images/sprites/marek1.png"
image geras1 = "images/sprites/geras1.png"
image perrin1 = "images/sprites/perrin1.png"
image lia1 = "images/sprites/lia1.png"
image ree1 = "images/sprites/ree1.png"
image cedric1 = "images/sprites/cedric1.png"
image aldous1 = "images/sprites/aldous1.png"
image coral1 = "images/sprites/coral1.png"
image miro1 = "images/sprites/miro1.png"
image predicadora1 = "images/sprites/predicadora1.png"
image maese_ferro1 = "images/sprites/maese_ferro1.png"
image varin1 = "images/sprites/varin1.png"
image sargento_kael1 = "images/sprites/sargento_kael1.png"
image lothar1 = "images/sprites/lothar1.png"
image ivo1 = "images/sprites/ivo1.png"
image lia_quazelia1 = "images/sprites/lia_quazelia1.png"
image granjero1 = "images/sprites/granjero1.png"
image bram_joven1 = "images/sprites/bram_joven1.png"


# ─── BG aprobados añadidos para build de prueba ───
image bg_templo_refugio = Transform("images/bg/bg_templo_refugio.png", xysize=(1280, 720))

image bg_monasterio = Transform("images/bg/bg_monasterio.png", xysize=(1280,720))
image bg_combate_coliseo = Transform("images/bg/bg_coliseo_revision.png", xysize=(1280,720))
image jabali_acorazado1 = "images/enemigos/jabali_acorazado1.png"
image karmilla_civil = "images/sprites/karmilla_civil.png"
image karmilla_alterada = "images/enemigos/karmilla_alterada.png"
image bg_casa_karmilla_interior = Transform("images/bg/bg_casa_karmilla_interior.png", xysize=(1280,720))
