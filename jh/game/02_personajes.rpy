# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 02_personajes.rpy
#  Characters, sprites, backgrounds, transforms
# ════════════════════════════════════════════════════════════════

# ─── Protagonista y compañeros ───
define p = Character("[player_name]", color="#ffffff", image="prota")
define mira = Character("Mira", color="#4fc3f7", image="mira")
define irene = Character("Irene", color="#a7d7ca")
image irene1 = "images/sprites/irene1.webp"
image greg1 = "images/sprites/greg1.webp"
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
define tomas = Character("Tomás", color="#aed581")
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
define old_nessa = Character("Nessa", color="#a5d6a7")
define greg = Character("Greg", color="#b7a07a")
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
define sargento_dariek = Character("Sargento Dariek", color="#b0bec5")
define lothar = Character("Rey Lothar", color="#ef5350")
define cedric = Character("Príncipe Cedric", color="#ab47bc")
define ree = Character("Capitana Ree", color="#4dd0e1")
define ivo = Character("Ivo", color="#ffcc80")
define lia_quazelia = Character("Lía de Quazelia", color="#f48fb1")

# ════════════════════════════════════════════════════════════════
#  SPRITES
# ════════════════════════════════════════════════════════════════

image prota1 = "images/sprites/prota1.webp"

image mira1 = expresion_compuesta("mira", "neutral")

image dorian1 = expresion_compuesta("dorian", "neutral")

image theron1 = expresion_compuesta("theron", "neutral")

image wren1 = expresion_compuesta("wren", "neutral")

image elyra1 = expresion_compuesta("elyra", "neutral")

image sable1 = expresion_compuesta("sable", "neutral")
image gorrak1 = "images/enemigos/gorrak1.webp"

image ysolda1 = "images/sprites/ysolda1.webp"
image bram1 = expresion_compuesta("bram", "neutral")
image aldric1 = "images/sprites/aldric1.webp"
image miranda1 = "images/sprites/miranda1.webp"
image hector1 = "images/sprites/hector_medieval.webp"
image tomas1 = Transform("images/sprites/tomas1.webp", zoom=0.72)
image greta1 = "images/sprites/greta1.webp"
image elric1 = "images/sprites/elric1.webp"
image soldado1 = "images/sprites/soldado1.webp"
image loba1 = "images/enemigos/loba1.webp"
image thrain1 = "images/sprites/thrain1.webp"
image lyanwe1 = "images/sprites/lyanwe1.webp"
image old_nessa1 = "images/sprites/old_nessa1.webp"
image tobbin1 = "images/sprites/tobbin1.webp"
image marta1 = "images/sprites/marta1.webp"
image nadia1 = "images/sprites/nadia1.webp"
image forastero1 = "images/enemigos/destigio1.webp"
image ralf1 = "images/sprites/ralf1.webp"
image alindras1 = "images/sprites/alindras1.webp"

image goblin1 = "images/enemigos/goblin1.webp"
image goblin_arquero1 = "images/enemigos/goblin_arquero1.webp"
image lobo_salvaje1 = "images/enemigos/lobo_salvaje1.webp"
image troll1 = "images/enemigos/troll1.webp"
image alraune1 = "images/enemigos/alraune1.webp"
image karmilla1 = "images/enemigos/karmilla1.webp"
image morwena1 = "images/enemigos/morwena1.webp"
image destigio1 = "images/enemigos/destigio1.webp"
image occam1 = "images/enemigos/occam1.webp"

# ════════════════════════════════════════════════════════════════
#  BACKGROUNDS — Aldenbrock
# ════════════════════════════════════════════════════════════════
image bg_forja_interior = Transform("images/bg/bg_forja_interior.webp", xysize=(1280, 720))
image bg_habitacion_kael = Transform("images/bg/bg_habitacion_kael.webp", xysize=(1280, 720))
image bg_plaza_aldenbrock = Transform("images/bg/bg_plaza_aldenbrock.webp", xysize=(1280, 720))
image bg_escuela_interior = Transform("images/bg/bg_escuela_interior.webp", xysize=(1280, 720))
image bg_academia = Transform("images/bg/bg_academia.webp", xysize=(1280, 720))
image bg_boticaria_interior = Transform("images/bg/bg_boticaria_revision.webp", xysize=(1280, 720))
image bg_claro_entrenamiento = Transform("images/bg/bg_claro_entrenamiento.webp", xysize=(1280, 720))
image bg_casa_mira = Transform("images/bg/bg_casa_mira.webp", xysize=(1280, 720))
image bg_casa_dorian = Transform("images/bg/bg_casa_dorian.webp", xysize=(1280, 720))
image bg_bosque_gris = Transform("images/bg/bg_bosque_gris.webp", xysize=(1280, 720))
image bg_huerto_plantacion = Transform("images/bg/bg_huerto_plantacion.webp", xysize=(1280, 720))
image bg_puente_troll = Transform("images/bg/bg_puente_troll.webp", xysize=(1280, 720))
image bg_templo = Transform("images/bg/bg_templo.webp", xysize=(1280, 720))
image bg_sotano_bram = Transform("images/bg/bg_sotano_bram.webp", xysize=(1280, 720))

# ─── Ciudadela ───

# ─── Puerto Ballenar ───
image bg_puerto_ballenar = Transform("images/bg/bg_puerto_ballenar.webp", xysize=(1280, 720))
image bg_taberna_ballenar = Transform("images/bg/bg_taberna_ballenar.webp", xysize=(1280, 720))
image bg_mercado_ballenar = Transform("images/bg/bg_mercado_ballenar.webp", xysize=(1280, 720))
image bg_playa_ballenar = Transform("images/bg/bg_playa_ballenar.webp", xysize=(1280, 720))
image bg_cuartel_ballenar = Transform("images/bg/bg_cuartel_ballenar.webp", xysize=(1280, 720))
image bg_templo_ballenar = Transform("images/bg/bg_templo_ballenar.webp", xysize=(1280, 720))

# ─── Otros capítulos ───
image bg_caleta_rovena = Transform("images/bg/bg_caleta_rovena.webp", xysize=(1280, 720))
image bg_bahia_wyndmere = Transform("images/bg/bg_bahia_wyndmere.webp", xysize=(1280, 720))
image bg_lumenia = Transform("images/bg/bg_lumenia.webp", xysize=(1280, 720))
image bg_slevferia = Transform("images/bg/bg_slevferia.webp", xysize=(1280, 720))
image bg_extenia = Transform("images/bg/bg_extenia.webp", xysize=(1280, 720))
image bg_quazelia = Transform("images/bg/bg_quazelia.webp", xysize=(1280, 720))
image bg_quazelia_bunker_entrada = Transform("images/bg/bg_quazelia_bunker_entrada.webp", xysize=(1280, 720))
image bg_continente_olvidado = Transform("images/bg/bg_continente_olvidado.webp", xysize=(1280, 720))

# ─── Combate ───
image bg_combate_bosque = Transform("images/bg/bg_combate_bosque.webp", xysize=(1280, 720))
image bg_combate_cueva = Transform("images/bg/bg_combate_cueva.webp", xysize=(1280, 720))
image bg_combate_ciudadela = Transform("images/bg/bg_combate_ciudadela.webp", xysize=(1280, 720))
image bg_combate_puertas = Transform("images/bg/bg_combate_puertas.webp", xysize=(1280, 720))
image bg_combate_final = Transform("images/bg/bg_combate_final.webp", xysize=(1280, 720))

# ─── UI ───
image flecha_n = "images/ui/flecha_n.webp"
image flecha_s = "images/ui/flecha_s.webp"
image flecha_e = "images/ui/flecha_e.webp"
image flecha_o = "images/ui/flecha_o.webp"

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
    # Encuadre aprobado: rostros grandes y cuerpo visible hasta el ombligo.
    zoom 0.82
    xanchor 0.5
    yanchor 0.0
    xpos 320
    ypos 10

transform sprite_prota_dialogo:
    zoom 0.82
    xanchor 0.5
    yanchor 0.0
    xpos 960
    ypos 10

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
image orin1 = "images/sprites/orin1.webp"
image marek1 = "images/sprites/marek1.webp"
image geras1 = "images/sprites/geras1.webp"
image perrin1 = "images/sprites/perrin1.webp"
image lia1 = "images/sprites/lia1.webp"
image ree1 = "images/sprites/ree1.webp"
image cedric1 = "images/sprites/cedric1.webp"
image aldous1 = "images/sprites/aldous1.webp"
image coral1 = "images/sprites/coral1.webp"
image miro1 = "images/sprites/miro1.webp"
image predicadora1 = "images/sprites/predicadora1.webp"
image maese_ferro1 = "images/sprites/maese_ferro1.webp"
image varin1 = "images/sprites/varin1.webp"
image sargento_dariek1 = "images/sprites/sargento_dariek1.webp"
image lothar1 = "images/sprites/lothar1.webp"
image ivo1 = "images/sprites/ivo1.webp"
image lia_quazelia1 = "images/sprites/lia_quazelia1.webp"
image granjero1 = "images/sprites/granjero1.webp"
image bram_joven1 = "images/sprites/bram_joven1.webp"


# ─── BG aprobados añadidos para build de prueba ───

image bg_combate_coliseo = Transform("images/bg/bg_coliseo_revision.webp", xysize=(1280,720))
image jabali_acorazado1 = "images/enemigos/jabali_acorazado1.webp"
image karmilla_civil = "images/sprites/karmilla_civil.webp"
image karmilla_alterada = "images/enemigos/karmilla_alterada.webp"

define grogf = Character("Grogf", color="#8d6e63")
define maura_mina = Character("Maura", color="#a1887f")
define brummel = Character("Brummel", color="#90a4ae")
define torkeyn = Character("Torkeyn", color="#b0bec5")
image grogf1 = "images/sprites/grogf1.webp"
# Grogf es el nombre canónico del jefe de cuadrilla de la mina (hermano de
# Thrain, esposo de Maura) y usa su propio retrato desde 84_encargos...
# Maura y Brummel siguen con marcador provisional; Torkeyn reutiliza el civil
# enano genérico. Todo se registra en 84_encargos_enanos_cueva.rpy (init 995),
# después de que exista campana_placeholder_npc(). No apuntar a archivos
# inexistentes: renpy.has_image() los daría por válidos y fallaría al mostrarlos.
