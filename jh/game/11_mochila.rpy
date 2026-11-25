# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 11_mochila.rpy
#  Mochila, mapa, diario, guardar
# ════════════════════════════════════════════════════════════════

default mochila_tab = "inventario"

init python:
    def cambiar_grupo_mochila(pid, activar):
        # Function cierra la interacción si recibe cualquier valor distinto
        # de None. Conservar el resultado lógico para los demás llamadores,
        # pero consumirlo aquí para mantener abierta la pestaña Grupo.
        if activar:
            activar_companero(pid)
        else:
            quitar_companero(pid)

    def _mochila_icon():
        if renpy.loadable("images/ui/mochila.webp"):
            return "images/ui/mochila.webp"
        return Text("M", size=42, color="#d8c39a", outlines=[(2, "#2a2117", 0, 0)])

    MOCHILA_TABS = [
        ("inventario", "Objetos", "🎒"),
        ("magia",      "Magia",      "✦"),
        ("mapa",       "Mapa",       "🗺"),
        ("party",      "Grupo",      "👥"),
        ("stats",      "Atributos",      "◆"),
        ("bestiario",  "Bestiario",  "♜"),
        ("diario",     "Diario",     "📖"),
        ("manual",     "Manual",     "?"),
        ("guardar",    "Guardar",    "💾"),
    ]

    MAPA_GRID = {
        "camino_ciudadela":    (4, 0),
        "puente_troll":        (4, 1),
        "bosque_gris":         (4, 2),
        "casa_mira":           (2, 3),
        "escuela":             (3, 3),
        "claro_entrenamiento": (4, 3),
        "casa_dorian":         (5, 3),
        "huerto":              (6, 3),
        "boticaria":           (2, 4),
        "templo":              (3, 4),
        "plaza":               (4, 4),
        "forja":               (5, 4),
        "habitacion_kael":     (6, 4),
    }

    MAPA_ABREV = {
        "camino_ciudadela":    "CC",
        "puente_troll":        "PT",
        "bosque_gris":         "BG",
        "casa_mira":           "CM",
        "escuela":             "ES",
        "claro_entrenamiento": "CL",
        "casa_dorian":         "CD",
        "huerto":              "HU",
        "boticaria":           "BO",
        "templo":              "TE",
        "plaza":               "PL",
        "forja":               "FO",
        "habitacion_kael":     "HK",
    }

    MAPA_NOMBRE = {
        "camino_ciudadela":    "Camino a la Ciudadela",
        "puente_troll":        "Puente del Troll",
        "bosque_gris":         "Bosque Gris",
        "casa_mira":           "Casa de Mira",
        "escuela":             "Escuela",
        "claro_entrenamiento": "Claro de Entrenamiento",
        "casa_dorian":         "Casa de Dorian",
        "huerto":              "Huerto",
        "boticaria":           "Boticaria",
        "templo":              "Templo",
        "plaza":               "Plaza de Aldenbrock",
        "forja":               "Forja de Bram",
        "habitacion_kael":     "Habitación de [player_name!q]",
        "puertas_ciudadela": "Puerta Principal",
        "camino_exterior_ciudadela": "Camino Exterior",
        "sendero_karmilla": "Sendero del Bosque",
        "casa_karmilla_exterior": "Casa de Karmilla · Exterior",
        "casa_karmilla_interior": "Casa de Karmilla · Cerrada",
        "llegada_puente_ciudadela": "Llegada al Puente",
        "avenida_principal": "Avenida Principal",
        "ciudadela_plaza": "Plaza Central",
        "muralla": "Muralla de la Ciudadela",
        "gremio": "Gremio de Aventureros",
        "taberna_marta": "Posada de Marta",
        "barrio_refugiados": "Barrio de Refugiados",
        "distrito_artesanal": "Distrito Artesanal",
        "herreria_thrain": "Herrería de Thrain",
        "templo_refugio": "Templo Refugio",
        "botica_old_nessa": "Botica de Nessa",
        "biblioteca": "Biblioteca",
        "monasterio_eruditos": "Monasterio de Eruditos",
        "coliseo": "Coliseo",
        "muelle_ciudadela": "Muelle de la Ciudadela",
        "ciudadela_este": "Avenida Principal",
        "ciudadela_oeste": "Avenida Principal",
    }

screen boton_mochila(accion=None):
    zorder 15
    frame:
        xalign 0.965
        yalign 0.035
        xsize 64
        ysize 64
        background marco_combate_don(64,64,"boton")
        padding (5, 5)
        imagebutton:
            idle Transform(_mochila_icon(), xysize=(54, 54))
            hover Transform(_mochila_icon(), xysize=(54, 54))
            xalign 0.5
            yalign 0.5
            action (accion if accion is not None else Return(("mochila", None)))

screen pantalla_mochila(tab_inicial="inventario", detalle_bestiario=False):
    style_prefix "mochila"
    modal True
    zorder 50
    default tab = tab_inicial
    add Solid("#00000088")
    frame:
        align (.5,.5) xsize 904 ysize 564 padding (2,2)
        background panel_mochila(904,564,"cuero")
        hbox:
            spacing 0
            frame:
                xsize 165 ysize 560 padding (8,16)
                background panel_mochila(165,560,"cuero")
                vbox:
                    spacing 4
                    hbox:
                        spacing 6
                        add _mochila_icon() xysize (34,40)
                        text "MOCHILA" size 18 color "#f0dcc2" yalign .5
                    null height 6
                    for tab_id, tab_name, tab_icon in MOCHILA_TABS:
                        button:
                            id ("mochila-tab-"+tab_id)
                            xsize 149 ysize 42 padding (9,6)
                            background panel_mochila(149,42,tab_id,tab==tab_id)
                            hover_background panel_mochila(149,42,tab_id,True)
                            action SetScreenVariable("tab",tab_id)
                            hbox:
                                spacing 8
                                add IconoMochila(tab_id,tinta_mochila(tab_id) if tab==tab_id else "#e9d7b8") yalign .5
                                text tab_name size 15 color (tinta_mochila(tab_id) if tab==tab_id else "#e9d7b8") yalign .5
            frame:
                xsize 735 ysize 560 padding (22,16)
                background panel_mochila(735,560,tab,True)
                vbox:
                    if tab == "inventario":
                        use mochila_inventario(tab)
                    elif tab == "magia":
                        use mochila_magia(tab)
                    elif tab == "mapa":
                        use mochila_mapa(tab)
                    elif tab == "party":
                        use mochila_party(tab)
                    elif tab == "equipo":
                        use mochila_equipo(tab)
                    elif tab == "stats":
                        use mochila_stats(tab)
                    elif tab == "bestiario":
                        use mochila_bestiario(detalle_bestiario,tab)
                    elif tab == "diario":
                        use mochila_diario(tab)
                    elif tab == "manual":
                        use mochila_manual(tab)
                    elif tab == "guardar":
                        use mochila_guardar(tab)
    textbutton "✕":
        text_font "DejaVuSans.ttf"
        xpos 1046 ypos 84 text_size 25
        text_color tinta_mochila(tab) text_hover_color "#963c31"
        background None hover_background None
        action Return("cerrar")
    key "game_menu" action Return("cerrar")

init python:
    DESCRIPCIONES_ITEMS_NARRATIVOS = {
        "carta_elric": "Una carta para Ysolda. Elric quiere que Mira la revise antes de entregarla.",
        "flor_azul_montana":"Una flor azul de la montaña. Bram quizá reconozca por qué alguien de Aldenbrock la guardaba.",
        "manzana_corven":"Una manzana golpeada. Dorian tiene demasiadas historias relacionadas con manzanas para que sea casualidad.",
        "pagina_apuntes_aldric":"Una página cubierta por correcciones de Aldric. Mira reconocería esa letra a distancia.",
        "cinta_azul_iglesia":"Una cinta sencilla de ceremonia. Ysolda o Elric probablemente sepan de quién era.",
        "frasco_miranda":"Un frasco con la letra firme de Miranda en la etiqueta.",
        "herramienta_granjero":"Una herramienta de campo reparada varias veces. El granjero seguramente la reconocerá.",
    }

screen mochila_inventario(tema="inventario"):
    style_prefix "mochila"
    vbox:
        spacing 8
        text "INVENTARIO" size 26 color tinta_mochila(tema,"titulo")
        text "Oro: [oro]" size 18 color tinta_mochila(tema,"titulo")
        if flags.get("wren_reclutada") and any(bolsa_ingredientes_wren.values()):
            text ("Bolsa de Wren: " + ", ".join(nombre_item_visible(it)+" ×"+str(cant) for it,cant in bolsa_ingredientes_wren.items() if cant)) size 13 xmaximum 690 color tinta_mochila(tema,"texto")
        viewport:
            xsize 690
            ysize 435
            scrollbars "vertical"
            mousewheel True
            vbox:
                xfill True
                spacing 8
                text "OBJETOS · máximo 10 de cada tipo" size 18 color tinta_mochila(tema,"titulo")
                for item, qty in inventario.items():
                    if qty > 0:
                        $ _nombre_item = nombre_item_visible(item) if "nombre_item_visible" in globals() else item.replace("_", " ").title()
                        frame:
                            xfill True
                            background Solid(fondo_tarjeta_mochila(tema))
                            padding (10, 8)
                            vbox:
                                spacing 5
                                hbox:
                                    spacing 14
                                    text _nombre_item size 17 color tinta_mochila(tema,"texto") xsize 350
                                    text "×[qty]" size 17 color tinta_mochila(tema,"texto") xsize 50
                                    if item in ("pocion", "dupocion", "eter", "antidoto", "bateria", "estimulante") or item in MEDICINAS_OG:
                                        textbutton "Usar" text_size 16 action Return(("usar_item_fuera", item))
                                if item in DESCRIPCIONES_ITEMS_NARRATIVOS:
                                    text DESCRIPCIONES_ITEMS_NARRATIVOS[item] size 13 color tinta_mochila(tema,"texto") xmaximum 620
                if flags.get("encargos_mira_aceptados") and len(entregas_mira) < 3:
                    text "PAQUETES DE MIRA" size 18 color tinta_mochila(tema,"titulo")
                    for _pid, _texto in ENTREGAS_MIRA.items():
                        if _pid not in entregas_mira:
                            frame:
                                xfill True background Solid(fondo_tarjeta_mochila(tema)) padding (10,8)
                                hbox:
                                    text _texto size 16 color tinta_mochila(tema,"texto") xsize 540
                                    text "×1" size 17 color tinta_mochila(tema,"texto")

screen mochila_magia(tema="magia"):
    style_prefix "mochila"
    vbox:
        spacing 10
        text "MAGIA FUERA DE COMBATE" size 26 color tinta_mochila(tema,"titulo")
        text "Solo magia curativa. Los buffs se usan durante batalla." size 14 color tinta_mochila(tema,"texto")
        viewport:
            xsize 690 ysize 430 scrollbars "vertical" mousewheel True
            vbox:
                spacing 8 xfill True
                for _pid in ["prota"] + list(party_activa):
                    $ _lista = magia_curativa_fuera(_pid)
                    if _lista:
                        text nombre_personaje(_pid) size 20 color tinta_mochila(tema,"titulo")
                        for _m in _lista:
                            textbutton (_m["nombre"] + "  PM:" + str(_m.get("mp",0))) text_color "#17212c" text_hover_color "#101720" background Solid("#f4f7fabd") hover_background Solid("#ffffff") action Return(("usar_magia_fuera", _pid, _m["id"]))

screen mochila_manual(tema="manual"):
    style_prefix "mochila"
    $ _manual_items = MANUAL_SECCIONES or [
        ("Ayuda", "Aquí aparecerán las reglas básicas de exploración, combate, objetos y Dones.")
    ]
    vbox:
        spacing 8
        text "MANUAL" size 26 color tinta_mochila(tema,"titulo")
        text "Todo el aprendizaje es opcional. Consulta solo lo que necesites." size 14 color tinta_mochila(tema,"texto")
        null height 2
        viewport:
            xsize 690
            ysize 430
            scrollbars "vertical"
            mousewheel True
            vbox:
                xfill True
                spacing 10
                for _titulo, _texto in _manual_items:
                    frame:
                        xfill True
                        background Solid(fondo_tarjeta_mochila(tema))
                        padding (12, 10)
                        vbox:
                            spacing 3
                            text _titulo size 18 color tinta_mochila(tema,"titulo")
                            text _texto size 15 color tinta_mochila(tema,"texto")

screen mochila_mapa(tema="mapa"):
    style_prefix "mochila"
    $ _vista = vista_mapa_continental(current_node)
    $ _objetivos = destinos_objetivo_principal()
    vbox:
        spacing 9
        text ("MAPA · " + _vista["titulo"]) size 26 color tinta_mochila(tema,"titulo")
        text "Tu lugar está en el centro · Arrastra para explorar" size 15 color tinta_mochila(tema,"texto")
        viewport:
            id "mapa-continente"
            xsize 685 ysize 355
            xinitial _vista["scroll_x"] yinitial _vista["scroll_y"]
            draggable True mousewheel True arrowkeys True
            fixed:
                xsize _vista["ancho"] ysize _vista["alto"]
                add Solid("#d4bd80") xsize _vista["ancho"] ysize _vista["alto"]
                add RutasMapaContinental(_vista)
                for _n, (_x, _y) in _vista["puntos"].items():
                    $ _cerrado = not nodo_abierto_por_horario(_n) or _n not in _vista["alcanzables"]
                    $ _actual = _n == current_node
                    frame:
                        id ("mapa-nodo-" + _n)
                        xpos _x ypos _y xanchor .5 yanchor .5
                        xsize 142 ysize 54 padding (12,10)
                        background panel_mochila(142,54,"mapa",_actual)
                        text (("★ " if _actual else "◆ " if _n in _objetivos else "× " if _cerrado else "") + nombre_nodo_mapa(_n)) size 13 font "DejaVuSans.ttf" xalign .5 yalign .5 text_align .5 xmaximum 118 color ("#784712" if _actual else "#f4e3c3")
        hbox:
            spacing 18
            text "Norte ↑ · ★ Estás aquí · ◆ Objetivo · × Cerrado" size 14 font "DejaVuSans.ttf" color tinta_mochila(tema,"titulo")
            textbutton "Centrar" text_size 15 action Function(centrar_mapa_continental)
        text "Solo aparecen lugares visitados. El mapa no permite viajar." size 14 color tinta_mochila(tema,"texto")

screen mochila_party(tema="party"):
    style_prefix "mochila"
    default abierto = None
    vbox:
        spacing 8
        text "GRUPO · Nivel [nivel]" size 26 color tinta_mochila(tema,"titulo")
        text ("EXP %d/%d · faltan %d" % (exp_actual, exp_requerida(nivel), max(0, exp_requerida(nivel)-exp_actual))) size 16 color tinta_mochila(tema,"texto")
        viewport:
            xsize 690 ysize 430 scrollbars "vertical" mousewheel True
            vbox:
                spacing 9 xfill True
                $ _miembros = []
                for _p in ["prota"] + list(party_activa):
                    if _p not in _miembros:
                        $ _miembros.append(_p)
                for _pid in _miembros:
                    $ _r, _hm, _mm = asegurar_recursos(_pid)
                    frame:
                        xfill True background Solid(fondo_tarjeta_mochila(tema)) padding (10,8)
                        hbox:
                            spacing 12
                            vbox:
                                xsize 560
                                spacing 5
                                textbutton (("▼ " if abierto == _pid else "▶ ") + nombre_personaje(_pid)) text_size 20 text_color tinta_mochila(tema) action SetLocalVariable("abierto", None if abierto == _pid else _pid)
                                text ("HP %d/%d · PM %d/%d" % (_r["hp"],_hm,_r["mp"],_mm)) size 16 color tinta_mochila(tema,"texto")
                                if abierto == _pid:
                                    text "Armas disponibles" size 15 color tinta_mochila(tema,"texto")
                                    for _arma in list(dict.fromkeys(["manolimpia"] + armas_poseidas)):
                                        $ _equipo_txt = ARMAS_NOMBRES.get(_arma,_arma) + (" · equipada" if _arma == arma_personaje(_pid) else "")
                                        if _pid == "prota":
                                            textbutton _equipo_txt text_size 15 action Function(equipar_prota_mochila, _arma)
                                        else:
                                            textbutton _equipo_txt text_size 15 action Function(equipar_companero, _pid, _arma)
                                if _pid != "prota":
                                    hbox:
                                        spacing 20
                                        textbutton "Atributos" text_size 15 action Return(("party_stats", _pid))
                                        textbutton "Quitar" text_size 15 sensitive (not (_pid == "wren" and flags.get("wren_combates_restantes",0))) action Function(cambiar_grupo_mochila, _pid, False)
                            if retrato_grupo_activo(_pid):
                                frame:
                                    xalign 1.0 yalign 0.0
                                    xsize 85 ysize 85
                                    padding (2, 2)
                                    background Solid(fondo_tarjeta_mochila(tema))
                                    add retrato_grupo_activo(_pid) xysize (81, 81) xalign 0.5 yalign 0.5
                text "Disponibles" size 20 color tinta_mochila(tema,"texto")
                $ _reservas = [pid for pid in party_reserva if pid not in party_activa]
                for _inicio in range(0, len(_reservas), 3):
                    hbox:
                        spacing 10
                        for _pid in _reservas[_inicio:_inicio + 3]:
                            textbutton nombre_personaje(_pid) xsize 150 action Function(cambiar_grupo_mochila, _pid, True)

screen mochila_diario(tema="diario"):
    style_prefix "mochila"
    $ _misiones = diario_misiones_secundarias
    $ _activas = [(k,v) for k,v in _misiones.items() if v.get("estado") == "activa"]
    $ _cerradas = [(k,v) for k,v in _misiones.items() if v.get("estado") == "cerrada"]
    $ _hechas = [(k,v) for k,v in _misiones.items() if v.get("estado") == "completada"]
    vbox:
        spacing 8
        text "DIARIO" size 26 color tinta_mochila(tema,"titulo")
        text "Día [dia] — [bloque.capitalize()]" size 15 color tinta_mochila(tema,"texto")
        null height 2
        viewport:
            xsize 690
            scrollbars "vertical"
            mousewheel True
            ysize 425
            vbox:
                xfill True
                spacing 12

                text "MISIONES ACTIVAS" size 19 color tinta_mochila(tema,"titulo")
                if not _activas:
                    text "No hay misiones secundarias activas." color tinta_mochila(tema,"texto") size 16
                else:
                    for _mid, _m in _activas:
                        frame:
                            xfill True
                            background Solid(fondo_tarjeta_mochila(tema))
                            padding (12, 10)
                            vbox:
                                spacing 5
                                text _m.get("titulo", _mid) size 18 color tinta_mochila(tema,"texto")
                                text _m.get("prosa", "") size 15 color tinta_mochila(tema,"texto")
                                text ("Siguiente: " + str(_m.get("objetivo", ""))) size 15 color tinta_mochila(tema,"texto")
                                if _m.get("progreso"):
                                    text ("Progreso: " + str(_m.get("progreso"))) size 15 color tinta_mochila(tema,"texto")

                text "OBJETIVO PRINCIPAL" size 19 color tinta_mochila(tema,"titulo")
                frame:
                    xfill True
                    background Solid(fondo_tarjeta_mochila(tema))
                    padding (14, 12)
                    vbox:
                        spacing 6
                        $ _op = diario_objetivo_principal
                        text _op.get("titulo", "Sin objetivo") size 19 color tinta_mochila(tema)
                        text _op.get("prosa", "") size 15 color tinta_mochila(tema,"texto")
                        text ("Objetivo: " + _op.get("objetivo", "")) size 15 color tinta_mochila(tema,"texto")
                        if _op.get("completado"):
                            text "✔ Objetivo completado" size 15 color tinta_mochila(tema,"texto")

                if _cerradas:
                    text "MISIONES CERRADAS" size 19 color tinta_mochila(tema,"texto")
                    for _mid, _m in _cerradas:
                        frame:
                            xfill True
                            background Solid(fondo_tarjeta_mochila(tema))
                            padding (12, 9)
                            vbox:
                                spacing 4
                                text _m.get("titulo", _mid) size 17 color tinta_mochila(tema,"texto")
                                text str(_m.get("objetivo", "")) size 14 color tinta_mochila(tema,"texto")

                if _hechas:
                    text "MISIONES COMPLETADAS" size 19 color tinta_mochila(tema,"texto")
                    for _mid, _m in _hechas:
                        frame:
                            xfill True
                            background Solid(fondo_tarjeta_mochila(tema))
                            padding (12, 9)
                            vbox:
                                spacing 4
                                text ("✔ " + _m.get("titulo", _mid)) size 17 color tinta_mochila(tema,"texto")
                                if _m.get("prosa"):
                                    text str(_m.get("prosa")) size 14 color tinta_mochila(tema,"texto")

                text "REGISTRO" size 19 color tinta_mochila(tema,"titulo")
                if not DIARIO_EVENTOS:
                    text "Aún no hay eventos." color tinta_mochila(tema,"texto") size 16
                else:
                    for ev in reversed(DIARIO_EVENTOS):
                        $ _txt = texto_diario(ev)
                        frame:
                            xfill True
                            background Solid(fondo_tarjeta_mochila(tema))
                            padding (10, 8)
                            text ("• " + _txt) size 15 color tinta_mochila(tema,"texto")

screen mochila_guardar(tema="guardar"):
    style_prefix "mochila"
    vbox:
        spacing 16
        text "PARTIDAS GUARDADAS" size 26 color tinta_mochila(tema,"titulo")
        text "Usa las mismas páginas, ranuras y fechas del menú de partida." size 18
        textbutton "Guardar partida" action ShowMenu("save") sensitive (combate_actual is None)
        textbutton "Cargar partida" action ShowMenu("load")
        text "Al guardar verás una confirmación. Si la ranura está ocupada, se te pedirá permiso para reemplazarla." size 17 xmaximum 650
        if combate_actual is not None:
            text "Termina el combate antes de guardar." size 17


screen mochila_stats(tema="stats"):
    style_prefix "mochila"
    $ _bonus=bonus_arma_actual()
    vbox:
        spacing 9
        text "ATRIBUTOS — [player_name] / Nivel [nivel]" size 26 color tinta_mochila(tema,"titulo")
        text ("Arma: " + ARMAS_NOMBRES.get(arma_elegida or "manolimpia", "Puño limpio")) size 17 color tinta_mochila(tema,"texto")
        grid 2 5:
            spacing 12
            for _cod,_nom in [("fue","FUE"),("def","DEF"),("agi","AGI"),("vit","VIT"),("int","INT"),("sab","SAB"),("per","PER"),("sue","SUE"),("car","CAR"),("vol","VOL")]:
                $ _base=valor_stat(_cod)
                $ _b=_bonus.get(_cod,0)
                $ _tot=stat_prota(_cod)
                frame:
                    xsize 325
                    ysize 62
                    background Solid(fondo_tarjeta_mochila(tema))
                    padding (10,7)
                    hbox:
                        spacing 8
                        textbutton "+" action Function(mochila_repartir_punto, _cod) sensitive (puntos_stat > 0 and _base < STAT_MAX)
                        text "[_nom]" size 18 color tinta_mochila(tema,"titulo") xsize 50
                        text "[_base]" size 18 color tinta_mochila(tema,"texto")
                        if _b:
                            text "+[_b] arma" size 15 color tinta_mochila(tema,"texto")
                        text "= [_tot]" size 18 color tinta_mochila(tema,"texto")
        text "Puntos disponibles: [puntos_stat]" size 17 color tinta_mochila(tema,"texto")
        text "El nivel aumenta tus atributos automáticamente. Usa + para repartir puntos extra." size 14 color tinta_mochila(tema,"texto")

screen mochila_bestiario(detalle_inicial=False, tema="bestiario"):
    style_prefix "mochila"
    default pagina = 0
    default ver_indice = not detalle_inicial
    $ _ids = sorted([bid for bid in BESTIARIO_DB if bid not in ("goblin", "lobo", "troll", "destigio", "destigio_ascendido") and entrada_bestiario_visible(bid)], key=lambda bid: BESTIARIO_DB[bid].get("nombre", bid))
    $ _pagina = min(pagina, max(0, len(_ids) - 1))
    vbox:
        spacing 8
        text "DIARIO DE CAMPO — [player_name!q]" size 25 color tinta_mochila(tema,"titulo")
        $ _notas_theron = sincronizar_notas_theron()
        text ("Bocetos y observaciones · análisis de Theron" if _notas_theron else "Bocetos y observaciones") size 14 color tinta_mochila(tema,"texto")
        frame:
            xsize 690
            ysize 440
            background Solid("#d5c49ceF")
            padding (14, 12)
            vbox:
                spacing 8
                if ver_indice:
                    text "ÍNDICE DE CRIATURAS" size 20 color "#403020"
                    if not _ids:
                        text "Todavía no has observado criaturas. El diario se llena con tus encuentros." size 16 color "#5c4933"
                    viewport:
                        xsize 655
                        ysize 326
                        scrollbars "vertical"
                        mousewheel True
                        vbox:
                            spacing 6
                            xsize 630
                            for _i, _bid in enumerate(_ids):
                                $ _img = boceto_bestiario(_bid)
                                button:
                                    xsize 630
                                    padding (8, 6)
                                    background Solid("#c5b48c")
                                    hover_background Solid("#b6a175")
                                    action [SetLocalVariable("pagina", _i), SetLocalVariable("ver_indice", False)]
                                    hbox:
                                        spacing 12
                                        fixed:
                                            xsize 65
                                            ysize 65
                                            if _img:
                                                add _img fit "contain" xysize (65, 65)
                                            else:
                                                text "?" color "#786348" size 30 xalign 0.5 yalign 0.5
                                        vbox:
                                            xsize 520
                                            spacing 4
                                            text BESTIARIO_DB[_bid].get("nombre", _bid) size 18 color "#3d2c1e"
                                            text nota_kael(_bid) size 13 color "#5c4933" xmaximum 515
                elif _ids:
                    $ _bid = _ids[_pagina]
                    $ _d = BESTIARIO_DB[_bid]
                    $ _img = boceto_bestiario(_bid)
                    text (_d.get("nombre", _bid) + " · " + str(_pagina + 1) + "/" + str(len(_ids))) size 20 color "#403020"
                    hbox:
                        spacing 16
                        fixed:
                            xsize 224
                            ysize 326
                            add Solid("#c5b48c") xysize (224, 290)
                            if _img:
                                add _img fit "contain" xysize (216, 280) xpos 4 ypos 5
                            else:
                                text "Boceto pendiente" color "#786348" size 16 xalign 0.5 ypos 130
                            text "Mi boceto" size 14 color tinta_mochila(tema,"texto") xpos 12 ypos 300
                        viewport:
                            xsize 410
                            ysize 326
                            mousewheel True
                            scrollbars "vertical"
                            vbox:
                                xsize 390
                                spacing 10
                                text nota_kael(_bid) size 16 color tinta_mochila(tema,"texto")
                                for _cita in citas_de_criatura(_bid):
                                    text ("«" + _cita["frase"] + "»") size 15 italic True color tinta_mochila(tema,"texto")
                                    text ("— " + _cita["nombre"]) size 14 color tinta_mochila(tema,"texto") xalign 1.0
                                text ("Lugar: " + nombre_zona_bestiario(_bid)) size 14 color "#705a3b"
                                if _notas_theron:
                                    text "NOTAS DE THERON" size 16 color "#403020"
                                    text susceptibilidades_bestiario(_bid) size 14 color tinta_mochila(tema,"texto")
                                text ("Avistado: " + ("sí" if bestiario_descubiertos.get(_bid) else "sin registro")) size 13 color "#705a3b"
                                text ("Derrotados: " + str(bestiario_derrotados.get(_bid, 0))) size 13 color "#705a3b"
                hbox:
                    spacing 10
                    textbutton "← Anterior" text_size 16 action [SetLocalVariable("pagina", max(0, _pagina - 1)), SetLocalVariable("ver_indice", False)] sensitive (_pagina > 0)
                    textbutton "Índice" text_size 16 action SetLocalVariable("ver_indice", True)
                    textbutton "Siguiente →" text_size 16 action [SetLocalVariable("pagina", min(len(_ids) - 1, _pagina + 1)), SetLocalVariable("ver_indice", False)] sensitive (_pagina < len(_ids) - 1)

init python:
    def tipo_nodo(nodo_id):
        n=nodo_id.lower()
        if any(x in n for x in ["bosque","camino","playa","puente","ruina","cueva"]): return "salvaje"
        return "civilizado"

    def icono_nodo(nodo_id):
        n=nodo_id.lower()
        if "habitacion" in n or "taberna" in n: return "🛏"
        if "gremio" in n: return "⚔"
        if "templo" in n: return "✦"
        if "forja" in n or "herreria" in n: return "⚒"
        if "botic" in n or "botica" in n: return "⚗"
        if "biblioteca" in n or "escuela" in n: return "▤"
        if "mercado" in n: return "¤"
        if "muelle" in n or "puerto" in n: return "⚓"
        if "coliseo" in n: return "♜"
        if "casa" in n: return "⌂"
        if tipo_nodo(nodo_id)=="salvaje": return "♣"
        return "●"

init python:
    def mochila_repartir_punto(stat):
        # Function cierra una call screen si recibe un retorno distinto de None.
        repartir_punto(stat)
        renpy.restart_interaction()
