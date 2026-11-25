# BRAVIESTALE — 94_cabana_minijuegos_20261124.rpy
# Límite de estudios con Aldric, interrupción de la tarde, profundidad del
# granjero y cuatro minijuegos de cabaña (pescar, escudo, pulso, tiro).
# Todo el estado vive en flags/defaults para no romper partidas antiguas.

default estudios_aldric = 0

default mnj_pes_aciertos = 0
default mnj_pes_restante = 18.0
default mnj_pes_obj = None
default mnj_pes_mensaje = ""
default mnj_pes_rivales = []

default mnj_esc_carril = 1
default mnj_esc_avance = 0.0
default mnj_esc_restante = 18.0
default mnj_esc_vidas = 3
default mnj_esc_ruta = 0
default mnj_esc_obs = []
default mnj_esc_mensaje = ""
default mnj_esc_terminado = False

default mnj_pul_energia = 0
default mnj_pul_rival = 0
default mnj_pul_clics = 0
default mnj_pul_restante = 15.0
default mnj_pul_rival_id = "dorian"
default mnj_pul_mensaje = ""
default mnj_pul_terminado = False

default mnj_tiro_aciertos = 0
default mnj_tiro_rival = 0
default mnj_tiro_indice = 0
default mnj_tiro_obj = None
default mnj_tiro_mensaje = ""
default mnj_tiro_rival_id = "sable"
default mnj_tiro_objetos = []
default mnj_tiro_terminado = False

init python:
    ESTUDIO_LIMITE = 5

    CABANA_ACTIVIDADES_EN = {
        "bar": "Go to Marta's tavern",
        "cena": "Cook dinner for the group",
        "desayuno": "Make breakfast",
        "limpiar": "Clean the house",
        "trabajar": "Work with Bram",
        "fisico": "Train your body",
        "magia": "Practice magic",
        "patrullar": "Patrol the town",
        "biblioteca": "Study in the library",
        "pescar": "Spear fishing in the clearing",
        "escudo": "Ride a shield down the slope",
        "pulso": "Arm wrestle at the cabin",
        "tiro": "Shooting gallery in the clearing",
    }

    MNJ_PES_TIEMPO = 18.0
    MNJ_PES_TIPOS = (
        {"id": "sombra",  "img": "images/minijuegos/pez_sombra.webp",  "tiempo": 2.3, "puntos": 1, "zoom": 1.00},
        {"id": "rapido",  "img": "images/minijuegos/pez_rapido.webp",  "tiempo": 1.4, "puntos": 2, "zoom": 0.95},
        {"id": "pequeno", "img": "images/minijuegos/pez_pequeno.webp", "tiempo": 1.5, "puntos": 3, "zoom": 0.62},
    )
    MNJ_PES_CHICOS = (
        ("Milo", 4, 7, "Milo"),
        ("Nera", 5, 8, "Nera"),
        ("Tobín", 3, 6, "Tobin"),
    )

    MNJ_ESC_RUTAS = (
        {"nombre": "Sendero alto", "en": "High path", "obstaculos": 9,  "sep": 11.0, "velocidad": 7.0},
        {"nombre": "Sendero del bosque", "en": "Forest path", "obstaculos": 13, "sep": 8.0,  "velocidad": 7.8},
        {"nombre": "Sendero de la cantera", "en": "Quarry path", "obstaculos": 17, "sep": 6.2,  "velocidad": 8.6},
    )

    MNJ_PUL_RIVALES = {
        "dorian": (6, 9),
        "theron": (8, 12),
        "bram": (7, 10),
        "sable": (7, 11),
        "mira": (5, 9),
        "wren": (5, 8),
        "elyra": (6, 10),
    }

    MNJ_TIRO_TOTAL = 15
    MNJ_TIRO_RIVALES = {
        "sable": 0.62,
        "elyra": 0.55,
        "wren": 0.48,
    }

    # Asignación provisional de los recortes "ropa cómoda" a la cabaña.
    # Las 17 imágenes se conservan además con su nombre descriptivo.
    HOME_SPRITES = {
        "mira": "mira_home",
        "dorian": "dorian_home",
        "wren": "wren_home",
        "elyra": "elyra_home",
        "sable": "sable_home",
        "theron": "theron_home",
        "bram": "bram_home",
        "miranda": "miranda_home",
    }

    def mnj_txt(es, en):
        return ayuda_idioma(es, en)

    # ---------- pesca con lanza ----------
    def mnj_pes_nuevo_obj():
        tipo = renpy.random.choice(MNJ_PES_TIPOS)
        store.mnj_pes_obj = {
            "id": tipo["id"],
            "img": tipo["img"],
            "x": renpy.random.uniform(0.14, 0.86),
            "y": renpy.random.uniform(0.30, 0.74),
            "vida": tipo["tiempo"],
            "puntos": tipo["puntos"],
            "zoom": tipo["zoom"],
        }

    def mnj_pes_tick():
        store.mnj_pes_restante = max(0.0, store.mnj_pes_restante - 0.1)
        if store.mnj_pes_obj is None:
            if store.mnj_pes_restante > 0.2:
                mnj_pes_nuevo_obj()
            return
        o = store.mnj_pes_obj
        o["vida"] -= 0.1
        if o["id"] == "rapido":
            o["x"] -= 0.06
        if o["vida"] <= 0 or o["x"] < 0.06:
            store.mnj_pes_obj = None
            store.mnj_pes_mensaje = mnj_txt("La sombra se va bajo el agua.", "The shadow slips under the water.")

    def mnj_pes_acertar():
        o = store.mnj_pes_obj
        if o is None:
            return
        store.mnj_pes_aciertos += o["puntos"]
        store.mnj_pes_obj = None
        store.mnj_pes_mensaje = mnj_txt("Lanza bien puesta.", "Clean spear throw.")

    def mnj_pes_fallar():
        store.mnj_pes_mensaje = mnj_txt("Salpicadura. Solo agua.", "Splash. Only water.")

    def mnj_pes_sorteo():
        store.mnj_pes_rivales = [(nombre, renpy.random.randint(lo, hi), en)
                                 for nombre, lo, hi, en in MNJ_PES_CHICOS]

    # ---------- bajada en escudo ----------
    def mnj_esc_preparar(ruta):
        store.mnj_esc_ruta = int(ruta)
        store.mnj_esc_carril = 1
        store.mnj_esc_avance = 0.0
        store.mnj_esc_restante = 18.0
        store.mnj_esc_vidas = 3
        store.mnj_esc_mensaje = ""
        store.mnj_esc_terminado = False
        r = MNJ_ESC_RUTAS[store.mnj_esc_ruta]
        store.mnj_esc_obs = [
            {"carril": renpy.random.randint(0, 2),
             "pos": 10.0 + i * r["sep"] + renpy.random.uniform(-1.8, 1.8),
             "hit": False}
            for i in range(r["obstaculos"])
        ]

    def mnj_esc_mover(delta):
        store.mnj_esc_carril = max(0, min(2, store.mnj_esc_carril + delta))

    def mnj_esc_tick():
        r = MNJ_ESC_RUTAS[store.mnj_esc_ruta]
        store.mnj_esc_restante = max(0.0, store.mnj_esc_restante - 0.1)
        store.mnj_esc_avance += r["velocidad"] * 0.1
        for o in store.mnj_esc_obs:
            if (not o["hit"] and o["carril"] == store.mnj_esc_carril
                    and abs(o["pos"] - store.mnj_esc_avance) < 1.5):
                o["hit"] = True
                store.mnj_esc_vidas -= 1
                store.mnj_esc_mensaje = mnj_txt("Un árbol. Pierdes equilibrio.", "A tree. You lose your balance.")
        if store.mnj_esc_avance >= 100 or store.mnj_esc_vidas <= 0 or store.mnj_esc_restante <= 0:
            store.mnj_esc_terminado = True

    # ---------- pulso ----------
    def mnj_pul_preparar(rival):
        store.mnj_pul_rival_id = rival if rival in MNJ_PUL_RIVALES else "dorian"
        store.mnj_pul_energia = 0
        store.mnj_pul_rival = 0
        store.mnj_pul_clics = 0
        store.mnj_pul_restante = 15.0
        store.mnj_pul_mensaje = ""
        store.mnj_pul_terminado = False

    def mnj_pul_clic():
        if store.mnj_pul_terminado:
            return
        store.mnj_pul_clics += 1
        ganancia = renpy.random.randint(4, 7)
        if store.mnj_pul_clics > 25:
            ganancia -= 1
        if store.mnj_pul_clics > 40:
            ganancia -= 1
        store.mnj_pul_energia = min(100, store.mnj_pul_energia + max(2, ganancia))

    def mnj_pul_tick():
        lo, hi = MNJ_PUL_RIVALES.get(store.mnj_pul_rival_id, (6, 9))
        store.mnj_pul_rival = min(100, store.mnj_pul_rival + renpy.random.randint(lo, hi) * 0.30)
        store.mnj_pul_restante = max(0.0, store.mnj_pul_restante - 0.1)
        if (store.mnj_pul_energia >= 100 or store.mnj_pul_rival >= 100
                or store.mnj_pul_restante <= 0):
            store.mnj_pul_terminado = True

    # ---------- tiro al blanco ----------
    def mnj_tiro_preparar(rival):
        store.mnj_tiro_rival_id = rival if rival in MNJ_TIRO_RIVALES else "sable"
        prob = MNJ_TIRO_RIVALES[store.mnj_tiro_rival_id]
        store.mnj_tiro_aciertos = 0
        store.mnj_tiro_rival = 0
        store.mnj_tiro_indice = 0
        store.mnj_tiro_obj = None
        store.mnj_tiro_mensaje = ""
        store.mnj_tiro_terminado = False
        store.mnj_tiro_objetos = [
            {"vida": renpy.random.uniform(0.9, 1.6),
             "y": renpy.random.uniform(0.24, 0.72),
             "rival": renpy.random.random() < prob}
            for _i in range(MNJ_TIRO_TOTAL)
        ]

    def mnj_tiro_acertar():
        if store.mnj_tiro_obj is None:
            return
        store.mnj_tiro_aciertos += 1
        store.mnj_tiro_obj = None
        store.mnj_tiro_mensaje = mnj_txt("Blanco.", "Bullseye.")

    def mnj_tiro_fallar():
        store.mnj_tiro_mensaje = mnj_txt("Disparo al aire.", "Shot into the air.")

    def mnj_tiro_tick():
        if store.mnj_tiro_terminado:
            return
        if store.mnj_tiro_obj is None:
            if store.mnj_tiro_indice >= len(store.mnj_tiro_objetos):
                store.mnj_tiro_terminado = True
                return
            obj = store.mnj_tiro_objetos[store.mnj_tiro_indice]
            store.mnj_tiro_indice += 1
            if obj["rival"]:
                store.mnj_tiro_rival += 1
            store.mnj_tiro_obj = {"vida": obj["vida"], "total": obj["vida"],
                                  "y": obj["y"], "x": 1.15}
            return
        o = store.mnj_tiro_obj
        o["vida"] -= 0.1
        o["x"] = 1.15 - (1.0 - o["vida"] / o["total"]) * 1.30
        if o["vida"] <= 0:
            store.mnj_tiro_obj = None
            store.mnj_tiro_mensaje = mnj_txt("El cartón cae sin disparo.", "The target drops untouched.")


transform mnj_target_zoom(z):
    zoom z


# ---------- sprites de ropa cómoda para la cabaña ----------
image mira_home = "images/sprites/atuendo/home/home_herbolario_cobrizo.webp"
image dorian_home = "images/sprites/atuendo/home/home_dorian_noche.webp"
image wren_home = "images/sprites/atuendo/home/home_erudito_capucha.webp"
image elyra_home = "images/sprites/atuendo/home/home_elfa_tunica.webp"
image sable_home = "images/sprites/atuendo/home/home_guerrera_pelo_cobrizo.webp"
image theron_home = "images/sprites/atuendo/home/home_guerrero_pelo_rojo.webp"
image bram_home = "images/sprites/atuendo/home/home_trabajador_brazos_cruzados.webp"
image miranda_home = "images/sprites/atuendo/home/home_mujer_serena_variantes.webp"

image home_ref_outfit_sheet_3 = "images/sprites/atuendo/home/home_ref_outfit_sheet_3.webp"
image home_ref_estilos = "images/sprites/atuendo/home/home_ref_estilos.webp"
image home_ropa_casa = "images/sprites/atuendo/home/home_ropa_casa.webp"
image home_variantes_casuales = "images/sprites/atuendo/home/home_variantes_casuales.webp"
image home_variantes_elegantes = "images/sprites/atuendo/home/home_variantes_elegantes.webp"
image home_heroe_variantes = "images/sprites/atuendo/home/home_heroe_variantes.webp"
image home_dorian_vestuario = "images/sprites/atuendo/home/home_dorian_vestuario.webp"
image home_dorian_variantes = "images/sprites/atuendo/home/home_dorian_variantes.webp"
image home_viajero_manto = "images/sprites/atuendo/home/home_viajero_manto.webp"


# =========================================================
#  Interrupción de la tarde en la escuela
# =========================================================
label estudio_interrupcion:
    $ _disponibles = [pid for pid in ("mira", "miranda") if campana_disponible(pid)]
    if not _disponibles:
        $ flags["estudio_tarde_interrumpido"] = True
        return False

    $ _quien = renpy.random.choice(_disponibles)
    scene bg_escuela_interior
    if _quien == "mira":
        show mira1 at sprite_dialogo
        mira "[player_name!q]. Aldric me dijo que estabas aquí."
        p "Estoy repasando runas. Es una tanda, no una escapada."
        mira "Las runas no van a salir corriendo. Yo sí tengo que irme, y tú vienes conmigo."
        $ renpy.say(None, ayuda_idioma("Mira te quita el libro de las manos sin pedir permiso y te señala la puerta.", "Mira takes the book from your hands without asking and points to the door."))
        hide mira1
        $ modificar_afinidad("mira", 1)
    else:
        show miranda1 at sprite_dialogo
        miranda "[player_name!q], tu madre me pidió que pasara por ti. La tarde ya está medio gastada."
        p "Aldric dice que aún quedan runas."
        miranda "Aldric tiene la escuela entera. Yo solo tengo una tarde y una cesta que llevar. Vamos."
        $ renpy.say(None, ayuda_idioma("Miranda recoge tus cosas y te saca al pasillo antes de que Aldric pueda responder.", "Miranda gathers your things and walks you into the hallway before Aldric can answer."))
        hide miranda1
        $ modificar_afinidad("miranda", 1)

    $ flags["estudio_tarde_interrumpido"] = True
    $ avanzar_bloque()
    $ agregar_diario(ayuda_idioma("Estudiaba en la escuela por la tarde cuando vinieron a buscarme; la tanda se fue en el camino.", "I was studying at the school in the afternoon when they came to fetch me; the time block went on the walk."))
    return True


# =========================================================
#  Pescar con lanza
# =========================================================
label cabana_act_pescar(pid):
    $ mnj_pes_aciertos = 0
    $ mnj_pes_obj = None
    $ mnj_pes_mensaje = ""
    $ mnj_pes_restante = MNJ_PES_TIEMPO
    $ mnj_pes_rivales = []
    scene bg_costa_claro
    if pid and pid in HOME_SPRITES:
        $ renpy.show(HOME_SPRITES[pid], at_list=[sprite_dialogo])
    $ renpy.say(None, ayuda_idioma("El agua del claro es transparente, pero las sombras se mueven antes que la lanza.", "The water in the clearing is clear, but the shadows move before the spear does."))
    if pid == "sable":
        $ renpy.say(sable, ayuda_idioma("Apunta por delante. El pez nunca está donde lo ves.", "Aim ahead. The fish is never where you see it."))
    elif pid == "elyra":
        $ renpy.say(elyra, ayuda_idioma("Los pequeños valen más. No te dejes por el primero que pase.", "The small ones are worth more. Don't settle for the first one that passes."))
    elif pid == "wren":
        $ renpy.say(wren, ayuda_idioma("Hay tres clases de sombra. Aprendí a contarlas antes de lanzar.", "There are three kinds of shadow. I learned to count them before throwing."))
    $ renpy.say(None, ayuda_idioma("Los chicos se han colocado aguas arriba con sus propias lanzas. Tienen dieciocho segundos, igual que tú.", "The kids have lined up upstream with their own spears. They have eighteen seconds, just like you."))

    call screen mnj_pescar_screen

    if pid and pid in HOME_SPRITES:
        $ renpy.hide(HOME_SPRITES[pid])
    $ mnj_pes_sorteo()
    $ renpy.say(None, ayuda_idioma("Tu resultado: %d puntos." % mnj_pes_aciertos, "Your result: %d points." % mnj_pes_aciertos))
    python:
        for _nombre, _puntos, _nombre_en in mnj_pes_rivales:
            renpy.say(None, "%s: %d" % (mnj_txt(_nombre, _nombre_en), _puntos))
    if mnj_pes_aciertos >= max([p for _n, p, _e in mnj_pes_rivales] + [0]):
        $ renpy.say(None, ayuda_idioma("Los chicos se miran entre sí. Has ganado esta ronda.", "The kids look at each other. You won this round."))
        $ modificar_afinidad(pid, 1) if pid else None
        $ ganar_exp(8)
    else:
        $ renpy.say(None, ayuda_idioma("Uno de los chicos cuenta sus peces en voz alta. Te ha ganado por poco.", "One of the kids counts his fish aloud. He beat you by a little."))
        $ ganar_exp(4)
    if not flags.get("cabana_pesca_diario", False):
        $ flags["cabana_pesca_diario"] = True
        $ agregar_diario(ayuda_idioma("Pesqué con lanza en el claro del barranco, compitiendo con los chicos del pueblo.", "I went spear fishing in the ravine clearing, competing with the village kids."))
    $ cabana_cerrar_tanda()
    return


screen mnj_pescar_screen():
    modal True
    add "images/bg/bg_costa_claro-v1.webp"
    fixed:
        button:
            xfill True
            yfill True
            background Solid("#00000000")
            action Function(mnj_pes_fallar)
    if mnj_pes_obj is not None:
        imagebutton:
            xalign mnj_pes_obj["x"]
            yalign mnj_pes_obj["y"]
            idle mnj_pes_obj["img"]
            hover mnj_pes_obj["img"]
            focus_mask True
            at mnj_target_zoom(mnj_pes_obj["zoom"])
            action Function(mnj_pes_acertar)
    add "images/minijuegos/lanza.webp" align (0.5, 0.94) zoom 0.85
    frame:
        align (0.5, 0.02)
        xsize 920
        padding (18, 10)
        background Solid("#0b1420d8")
        hbox:
            spacing 28
            text mnj_txt("Aciertos: %d", "Hits: %d") % mnj_pes_aciertos size 22 color "#fff2d0"
            text mnj_txt("Tiempo: %.0f", "Time: %.0f") % mnj_pes_restante size 22 color "#fff2d0"
    frame:
        align (0.5, 0.90)
        xsize 720
        padding (12, 6)
        background Solid("#0b1420c0")
        text mnj_pes_mensaje size 20 color "#dceeff" align (0.5, 0.5)
    timer 0.1 repeat True action Function(mnj_pes_tick)
    timer MNJ_PES_TIEMPO action Return("fin")


# =========================================================
#  Bajada en escudo por la ladera
# =========================================================
label cabana_act_escudo(pid):
    $ _rutas = [(i, MNJ_ESC_RUTAS[i]["nombre"]) for i in range(len(MNJ_ESC_RUTAS))]
    call screen campana_lista_opciones(ayuda_idioma("¿Por qué sendero bajamos?", "Which path are we taking?"), _rutas)
    if _return is None:
        return
    $ mnj_esc_preparar(_return)
    scene bg_montana_sendero
    if pid and pid in HOME_SPRITES:
        $ renpy.show(HOME_SPRITES[pid], at_list=[sprite_dialogo])
    $ renpy.say(None, ayuda_idioma("Tres senderos bajan por la ladera. Tienes que esquivar los árboles y llegar al final antes de perder el equilibrio.", "Three paths run down the slope. Dodge the trees and reach the bottom before you lose your balance."))
    $ renpy.say(None, ayuda_idioma("%s. Tres golpes y te detienes." % MNJ_ESC_RUTAS[mnj_esc_ruta]["nombre"], "%s. Three hits and you stop." % MNJ_ESC_RUTAS[mnj_esc_ruta]["en"]))

    call screen mnj_escudo_screen

    if pid and pid in HOME_SPRITES:
        $ renpy.hide(HOME_SPRITES[pid])
    if mnj_esc_avance >= 100 and mnj_esc_vidas > 0:
        $ renpy.say(None, ayuda_idioma("Llegas abajo con el escudo intacto. %d de recorrido." % int(mnj_esc_avance), "You reach the bottom with the shield intact. %d of the run." % int(mnj_esc_avance)))
        $ modificar_afinidad(pid, 1) if pid else None
        $ ganar_exp(8)
    else:
        $ renpy.say(None, ayuda_idioma("Te detienes a mitad de la ladera. %d de recorrido." % int(mnj_esc_avance), "You stop halfway down the slope. %d of the run." % int(mnj_esc_avance)))
        $ ganar_exp(3)
    if not flags.get("cabana_escudo_diario", False):
        $ flags["cabana_escudo_diario"] = True
        $ agregar_diario(ayuda_idioma("Bajé por la ladera en un escudo largo, esquivando árboles en tres senderos distintos.", "I rode a long shield down the slope, dodging trees on three different paths."))
    $ cabana_cerrar_tanda()
    return


screen mnj_escudo_screen():
    modal True
    add "images/bg/bg_montana_sendero-v1.webp"
    for _carril in range(3):
        frame:
            xalign (0.25 + _carril * 0.25)
            yalign 0.55
            xsize 200
            ysize 720
            background Solid("#ffffff12")
    for _o in mnj_esc_obs:
        if not _o["hit"] and 0 <= _o["pos"] - mnj_esc_avance <= 90:
            add "images/minijuegos/arbol.webp":
                xalign (0.25 + _o["carril"] * 0.25)
                yalign (0.84 - (_o["pos"] - mnj_esc_avance) / 90.0 * 0.62)
                zoom 0.50
    add "images/minijuegos/escudo.webp":
        xalign (0.25 + mnj_esc_carril * 0.25)
        yalign 0.92
        zoom 0.42
    frame:
        align (0.5, 0.02)
        xsize 920
        padding (18, 10)
        background Solid("#0b1420d8")
        hbox:
            spacing 28
            text mnj_txt("Recorrido: %d/100", "Distance: %d/100") % int(mnj_esc_avance) size 22 color "#fff2d0"
            text mnj_txt("Equilibrio: %d", "Balance: %d") % mnj_esc_vidas size 22 color "#fff2d0"
            text mnj_txt("Tiempo: %.0f", "Time: %.0f") % mnj_esc_restante size 22 color "#fff2d0"
    frame:
        align (0.5, 0.12)
        xsize 720
        padding (12, 6)
        background Solid("#0b1420c0")
        text mnj_esc_mensaje size 20 color "#dceeff" align (0.5, 0.5)
    textbutton "◀":
        xalign 0.04
        yalign 0.86
        action Function(mnj_esc_mover, -1)
    textbutton "▶":
        xalign 0.96
        yalign 0.86
        action Function(mnj_esc_mover, 1)
    key "K_LEFT" action Function(mnj_esc_mover, -1)
    key "K_RIGHT" action Function(mnj_esc_mover, 1)
    timer 0.1 repeat True action Function(mnj_esc_tick)
    timer 0.1 repeat True action If(mnj_esc_terminado, Return("fin"))
    timer 18.0 action Return("fin")


# =========================================================
#  Echar un pulso
# =========================================================
label cabana_act_pulso(pid):
    $ _rival = pid if pid in MNJ_PUL_RIVALES else "dorian"
    $ mnj_pul_preparar(_rival)
    scene bg_costa_cabana
    if pid and pid in HOME_SPRITES:
        $ renpy.show(HOME_SPRITES[pid], at_list=[sprite_dialogo])
    $ renpy.say(None, ayuda_idioma("La mesa de la cabaña sirve también para echar un pulso. Quince segundos; el primero en llenar la barra gana.", "The cabin table works for arm wrestling too. Fifteen seconds; first to fill the bar wins."))
    if pid:
        $ renpy.say(None, ayuda_idioma("%s ya tiene el codo apoyado y te mira la mano." % nombre_personaje(pid), "%s already has an elbow on the table and is watching your hand." % nombre_personaje(pid)))

    call screen mnj_pulso_screen

    if pid and pid in HOME_SPRITES:
        $ renpy.hide(HOME_SPRITES[pid])
    if mnj_pul_energia >= 100 and mnj_pul_rival < 100:
        $ renpy.say(None, ayuda_idioma("Le bajas la mano antes de que compte. Has ganado.", "You pin his hand before he can count. You win."))
        $ modificar_afinidad(pid, 1) if pid else None
        $ ganar_exp(7)
    else:
        $ renpy.say(None, ayuda_idioma("Tu mano toca la mesa. Riéndose, suelta la presión.", "Your hand hits the table. Laughing, he eases off."))
        $ ganar_exp(3)
    if not flags.get("cabana_pulso_diario", False):
        $ flags["cabana_pulso_diario"] = True
        $ agregar_diario(ayuda_idioma("Eché un pulso en la cabaña; los clics cuentan, pero cansar el brazo también cuenta.", "I arm-wrestled at the cabin; clicks count, but tiring the arm counts too."))
    $ cabana_cerrar_tanda()
    return


screen mnj_pulso_screen():
    modal True
    add "images/bg/bg_costa_cabana-v1.webp"
    add "images/minijuegos/mesa_pulso.webp" align (0.5, 0.62) zoom 1.2
    frame:
        align (0.5, 0.04)
        xsize 920
        padding (18, 10)
        background Solid("#0b1420d8")
        hbox:
            spacing 28
            text mnj_txt("Tiempo: %.0f", "Time: %.0f") % mnj_pul_restante size 22 color "#fff2d0"
            text mnj_txt("Pulsos: %d", "Clicks: %d") % mnj_pul_clics size 22 color "#fff2d0"
    text mnj_txt("Tu fuerza", "Your strength") xalign 0.5 yalign 0.30 size 20 color "#fff2d0"
    bar value mnj_pul_energia range 100 xalign 0.5 yalign 0.35 xsize 520 ysize 24
    text mnj_txt("Rival", "Rival") xalign 0.5 yalign 0.43 size 20 color "#ffd7c0"
    bar value mnj_pul_rival range 100 xalign 0.5 yalign 0.48 xsize 520 ysize 24
    button:
        xalign 0.5
        yalign 0.84
        xsize 300
        ysize 92
        background Solid("#7a4726ee")
        hover_background Solid("#9c6336ee")
        action Function(mnj_pul_clic)
        text mnj_txt("¡Aprieta!", "Squeeze!") size 30 color "#fff7e0" align (0.5, 0.5)
    key "K_SPACE" action Function(mnj_pul_clic)
    timer 0.1 repeat True action Function(mnj_pul_tick)
    timer 0.1 repeat True action If(mnj_pul_terminado, Return("fin"))
    timer 15.0 action Return("fin")


# =========================================================
#  Tiro al blanco en el claro de entrenamiento
# =========================================================
label cabana_act_tiro(pid):
    $ _rival = pid if pid in MNJ_TIRO_RIVALES else "sable"
    $ mnj_tiro_preparar(_rival)
    scene bg_claro_entrenamiento
    if pid and pid in HOME_SPRITES:
        $ renpy.show(HOME_SPRITES[pid], at_list=[sprite_dialogo])
    $ renpy.say(None, ayuda_idioma("En el claro de entrenamiento han montado una galería de tiro. Quince cartones cruzan la empalizada y un rival que no se ve dispara desde el otro lado.", "A shooting gallery has been set up in the training clearing. Fifteen targets cross the palisade and an unseen rival shoots from the other side."))
    if pid == "sable":
        $ renpy.say(sable, ayuda_idioma("No apuntes al cartón. Apunta al sitio donde va a estar.", "Don't aim at the target. Aim at where it's going to be."))
    elif pid == "elyra":
        $ renpy.say(elyra, ayuda_idioma("Yo cuento en voz alta. Si pillas mi ritmo, ganas.", "I count out loud. Catch my rhythm and you win."))
    elif pid == "wren":
        $ renpy.say(wren, ayuda_idioma("Salen de uno en uno. Escucha entre disparos y no te quedes con el último.", "They come one at a time. Listen between shots and don't leave the last one."))
    $ renpy.say(None, ayuda_idioma("%s ya tiene la mira puesta. Quien acierte más cartones gana." % nombre_personaje(_rival), "%s already has a bead on them. Whoever hits more targets wins." % nombre_personaje(_rival)))

    call screen mnj_tiro_screen

    if pid and pid in HOME_SPRITES:
        $ renpy.hide(HOME_SPRITES[pid])
    if mnj_tiro_aciertos > mnj_tiro_rival:
        $ renpy.say(None, ayuda_idioma("Detrás de la empalizada se hace el silencio. %d aciertos contra %d." % (mnj_tiro_aciertos, mnj_tiro_rival), "The palisade goes quiet. %d hits against %d." % (mnj_tiro_aciertos, mnj_tiro_rival)))
        $ modificar_afinidad(pid, 1) if pid else None
        $ ganar_exp(8)
    elif mnj_tiro_aciertos == mnj_tiro_rival:
        $ renpy.say(None, ayuda_idioma("Empate a %d. Nadie se atreve a proponer una revancha." % mnj_tiro_aciertos, "A draw at %d. Nobody dares suggest a rematch." % mnj_tiro_aciertos))
        $ ganar_exp(5)
    else:
        $ renpy.say(None, ayuda_idioma("Una voz al otro lado cuenta %d aciertos. Te gana por %d." % (mnj_tiro_rival, mnj_tiro_rival - mnj_tiro_aciertos), "A voice on the other side counts %d hits. You lose by %d." % (mnj_tiro_rival, mnj_tiro_rival - mnj_tiro_aciertos)))
        $ ganar_exp(3)
    if not flags.get("cabana_tiro_diario", False):
        $ flags["cabana_tiro_diario"] = True
        $ agregar_diario(ayuda_idioma("Probé la galería de tiro del claro con %s. Los cartones pasan rápido y el rival no se ve." % nombre_personaje(_rival), "I tried the shooting gallery in the clearing with %s. The targets move fast and the rival stays out of sight." % nombre_personaje(_rival)))
    $ cabana_cerrar_tanda()
    return


screen mnj_tiro_screen():
    modal True
    add "bg_claro_entrenamiento"
    fixed:
        button:
            xfill True
            yfill True
            background Solid("#00000000")
            action Function(mnj_tiro_fallar)
    if mnj_tiro_obj is not None:
        imagebutton:
            xalign mnj_tiro_obj["x"]
            yalign mnj_tiro_obj["y"]
            idle "images/minijuegos/objetivo.webp"
            hover "images/minijuegos/objetivo.webp"
            focus_mask True
            action Function(mnj_tiro_acertar)
    add "images/minijuegos/mira.webp" align (0.5, 0.5) zoom 0.85
    frame:
        align (0.5, 0.02)
        xsize 920
        padding (18, 10)
        background Solid("#0b1420d8")
        hbox:
            spacing 28
            text mnj_txt("Aciertos: %d", "Hits: %d") % mnj_tiro_aciertos size 22 color "#fff2d0"
            text mnj_txt("Rival: %d", "Rival: %d") % mnj_tiro_rival size 22 color "#ffd7c0"
            text mnj_txt("Cartón: %d/%d", "Target: %d/%d") % (mnj_tiro_indice, MNJ_TIRO_TOTAL) size 22 color "#fff2d0"
    frame:
        align (0.5, 0.90)
        xsize 720
        padding (12, 6)
        background Solid("#0b1420c0")
        text mnj_tiro_mensaje size 20 color "#dceeff" align (0.5, 0.5)
    timer 0.1 repeat True action Function(mnj_tiro_tick)
    timer 0.1 repeat True action If(mnj_tiro_terminado, Return("fin"))
