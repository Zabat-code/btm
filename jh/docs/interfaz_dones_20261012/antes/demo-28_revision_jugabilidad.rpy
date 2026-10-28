# Correcciones del playtest de octubre: reglas y pantallas compartidas.
init 50 python:
    def nombre_personaje(pid):
        return store.player_name if pid == "prota" else pid.capitalize()

    def fondo_combate(bg):
        return {"bg_coliseo":"bg_combate_coliseo", "bg_plaza_aldenbrock":"bg_combate_ciudadela", "bg_ciudadela_plaza":"bg_combate_ciudadela"}.get(bg, bg)

    def enemigo_humano(e):
        return e.img in ("soldado1", "sable1", "gorrak1", "destigio1", "occam1", "hector1") or getattr(e, "job", "") in ("guerrero", "arquero", "mago", "monje", "ladron")

    def imagen_combate(img, ancho, alto):
        if img == "forastero_combate":
            return Transform(imagen_combate("forastero1", ancho, alto), xzoom=-1)
        if img == "troll1":
            ancho *= 1.4
            alto *= 1.4
        # Crop de transparencia al dibujar, no modifica los archivos originales.
        d = renpy.get_registered_image(img) if isinstance(img, str) and renpy.has_image(img) else img
        try:
            ruta = getattr(d, "filename", None) or d
            surf = renpy.load_surface(ruta)
            rect = surf.get_bounding_rect()
            w, h = rect.width, rect.height
            if w and h:
                recorte = im.Crop(ruta, (rect.x, rect.y, w, h))
                return Transform(recorte, zoom=min(float(ancho)/w, float(alto)/h))
        except Exception:
            pass
        return Transform(d, xysize=(ancho, alto), fit="contain")

    def usar_item_batalla(item, objetivo):
        if store.inventario.get(item, 0) <= 0:
            return False, "No queda ese objeto."
        if item == "bateria":
            if objetivo.vivo:
                return False, "El reanimador se usa en un personaje caído."
            objetivo.vivo = True
            objetivo.hp = max(1, int(objetivo.hp_max * .25))
            reprogramar_reanimado(objetivo)
            store.caidos.pop(objetivo.pid, None)
            msg = "%s reanimado: HP %d/%d." % (objetivo.nombre, objetivo.hp, objetivo.hp_max)
        elif not objetivo.vivo or objetivo.hp <= 0:
            return False, "Las pociones y curas no reaniman."
        elif item == "pocion":
            if objetivo.hp >= objetivo.hp_max:
                return False, "Ya tiene la salud completa."
            real = objetivo.curar(recuperacion_objeto(item, objetivo.hp_max))
            msg = "%s: +%d HP; %d/%d (faltan %d)." % (objetivo.nombre, real, objetivo.hp, objetivo.hp_max, objetivo.hp_max-objetivo.hp)
        elif item == "eter":
            if objetivo.mp >= objetivo.mp_max:
                return False, "Ya tiene los PM completos."
            real = min(recuperacion_objeto(item, objetivo.mp_max), objetivo.mp_max - objetivo.mp)
            objetivo.mp += real
            msg = "%s: +%d PM; %d/%d (faltan %d)." % (objetivo.nombre, real, objetivo.mp, objetivo.mp_max, objetivo.mp_max-objetivo.mp)
        elif item == "antidoto":
            if not objetivo.estados:
                return False, "No tiene estados que tratar."
            curar_estados_obj(objetivo, "remedio")
            msg = objetivo.nombre + " recibió el antídoto."
        else:
            return False, "Ese objeto no puede usarse en combate."
        store.inventario[item] -= 1
        audio_sfx("potion", .55)
        return True, msg

    # Calles en cuadrícula: verticales disponibles entre las dos filas del pueblo.
    for a, direccion, b, vuelta in [("casa_mira","sur","boticaria","norte"), ("casa_dorian","sur","forja","norte"), ("huerto","sur","habitacion_kael","norte")]:
        NODOS[a]["conexiones"][direccion] = b
        NODOS[b]["conexiones"][vuelta] = a
    # Dos accesos laterales al barrio, sujetos al mismo permiso del monasterio.
    NODOS["distrito_artesanal"]["conexiones"]["norte"] = "botica_old_nessa"
    NODOS["botica_old_nessa"]["conexiones"]["sur"] = "distrito_artesanal"

screen battle_ally_target(aliados):
    modal True
    zorder 30
    key "game_menu" action Return("cancelar")
    $ b = store.combate_actual
    for h in aliados:
        $ i = b.heroes.index(h)
        button:
            id ("combate-objetivo-heroe-%d" % i)
            xpos posicion_heroe_combate(i, b) - 100 ypos 190 xsize 200 ysize 345 padding (0, 0)
            background Solid("#ffffff00") hover_background Solid("#f4d68b35")
            action Return(h)
            null
    frame:
        xpos 24 ypos 548 xsize 566 ysize 142 background None padding (6, 3)
        vbox:
            spacing 6
            text "Elige aliado:" size 18 color "#d8c39a"
            hbox:
                spacing 5
                for h in aliados:
                    textbutton (h.nombre + "\nHP %d/%d" % (h.hp, h.hp_max)) xsize 174 text_size 15 action Return(h)
            textbutton "Cancelar" text_size 15 action Return("cancelar")

screen tarjeta_recursos(pid):
    $ _r, _hm, _mm = asegurar_recursos(pid)
    frame:
        xfill True background Solid("#29231d") padding (12, 9)
        vbox:
            spacing 4
            text nombre_personaje(pid) size 20 color "#f2dca9"
            if _r["hp"] <= 0:
                text "Caído · requiere reanimación" size 15 color "#ef968a"
            text ("HP %d/%d · faltan %d" % (_r["hp"], _hm, _hm-_r["hp"])) size 16 color color_porcentaje(_r["hp"], _hm)
            text ("PM %d/%d · faltan %d" % (_r["mp"], _mm, _mm-_r["mp"])) size 15 color "#aac9e4"
            $ _arma = arma_personaje(pid)
            text ("Arma: " + ARMAS_NOMBRES.get(_arma, _arma)) size 15 color "#d0c2a3"

screen resultado_recuperacion(mensaje):
    modal True zorder 60
    add Solid("#000000b0")
    frame:
        xalign .5 yalign .5 xsize 660 background Solid("#211b14") padding (22, 18)
        vbox:
            spacing 12
            text mensaje size 19 color "#f2dca9" xmaximum 610
            for _pid in ["prota"] + list(party_activa):
                use tarjeta_recursos(_pid)
            textbutton "Continuar" action Return()

label solicitud_monasterio:
    if flags.get("acceso_monasterio") or not flags.get("mision_occam"):
        return
    scene bg_biblioteca
    show theron neutral at sprite_dialogo
    show prota1 at sprite_prota_dialogo
    theron "El monasterio guarda los registros originales. Para entrar necesitamos una solicitud avalada por la biblioteca."
    p "Entonces pidámosla antes de discutir con Occam."
    "Revisas con Theron su índice y las fechas de los experimentos. Lyanwe coteja las referencias y firma el permiso de consulta."
    lyanwe "Pueden consultar el archivo. Anoten lo que saquen y devuelvan los documentos antes de cerrar."
    $ flags["acceso_monasterio"] = True
    $ registrar_recompensa("Permiso de consulta", diario="Lyanwe avaló nuestra solicitud. La puerta norte de la biblioteca lleva al monasterio.")
    hide theron
    hide prota1
    return

init 50 python:
    MAPA_CIUDAD_GRID = {
        "muralla": (4,0), "monasterio_eruditos": (2,0),
        "biblioteca": (2,1), "barrio_refugiados": (3,1),
        "botica_old_nessa": (1,2), "templo_refugio": (2,2), "ciudadela_plaza": (4,2), "coliseo": (5,2),
        "herreria_thrain": (0,3), "distrito_artesanal": (1,3), "taberna_marta": (3,3), "avenida_principal": (4,3), "gremio": (5,3),
        "muelle_ciudadela": (3,4), "puertas_ciudadela": (4,4), "camino_exterior_ciudadela": (4,5),
    }
