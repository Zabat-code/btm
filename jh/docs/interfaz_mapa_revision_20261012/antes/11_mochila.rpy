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
        if renpy.loadable("images/recursos/mochila.png"):
            return "images/recursos/mochila.png"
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

screen boton_mochila():
    zorder 15
    frame:
        xalign 0.965
        yalign 0.035
        xsize 64
        ysize 64
        background Solid("#17130dcc")
        padding (5, 5)
        imagebutton:
            idle Transform(_mochila_icon(), xysize=(54, 54))
            hover Transform(_mochila_icon(), xysize=(54, 54))
            xalign 0.5
            yalign 0.5
            action Return(("mochila", None))

screen pantalla_mochila(tab_inicial="inventario", detalle_bestiario=False):
    modal True
    zorder 50
    default tab = tab_inicial
    add Solid("#000000bb")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 904
        ysize 564
        background Solid("#8f7a55")
        padding (2, 2)
        frame:
            xsize 900
            ysize 560
            background Solid("#211b14")
            padding (0, 0)
            hbox:
                spacing 0
                frame:
                    xsize 145
                    ysize 560
                    background Solid("#17130d")
                    padding (9, 16)
                    vbox:
                        spacing 8
                        text "MOCHILA":
                            size 21
                            color "#d8c39a"
                            xalign 0.5
                        null height 8
                        for tab_id, tab_name, tab_icon in MOCHILA_TABS:
                            textbutton (tab_icon + " " + tab_name):
                                xfill True
                                text_size 14
                                text_color ("#d8c39a" if tab == tab_id else "#888888")
                                text_hover_color "#fff1c7"
                                action SetScreenVariable("tab", tab_id)
                frame:
                    xsize 755
                    ysize 560
                    padding (22, 16)
                    vbox:
                        if tab == "inventario":
                            use mochila_inventario
                        elif tab == "magia":
                            use mochila_magia
                        elif tab == "mapa":
                            use mochila_mapa
                        elif tab == "party":
                            use mochila_party
                        elif tab == "equipo":
                            use mochila_equipo
                        elif tab == "stats":
                            use mochila_stats
                        elif tab == "bestiario":
                            use mochila_bestiario(detalle_bestiario)
                        elif tab == "diario":
                            use mochila_diario
                        elif tab == "manual":
                            use mochila_manual
                        elif tab == "guardar":
                            use mochila_guardar
    textbutton "✕":
        xpos 1046
        ypos 84
        text_size 25
        text_color "#d8c39a"
        text_hover_color "#ff5555"
        action Return("cerrar")
    key "game_menu" action Return("cerrar")

init python:
    DESCRIPCIONES_ITEMS_NARRATIVOS = {
        "flor_azul_montana":"Una flor azul de la montaña. Bram quizá reconozca por qué alguien de Aldenbrock la guardaba.",
        "manzana_corven":"Una manzana golpeada. Dorian tiene demasiadas historias relacionadas con manzanas para que sea casualidad.",
        "pagina_apuntes_aldric":"Una página cubierta por correcciones de Aldric. Mira reconocería esa letra a distancia.",
        "cinta_azul_iglesia":"Una cinta sencilla de ceremonia. Ysolda o Elric probablemente sepan de quién era.",
        "frasco_miranda":"Un frasco con la letra firme de Miranda en la etiqueta.",
        "herramienta_granjero":"Una herramienta de campo reparada varias veces. El granjero seguramente la reconocerá.",
    }

screen mochila_inventario():
    vbox:
        spacing 8
        text "INVENTARIO" size 26 color "#d8c39a"
        text "Oro: [oro]" size 18 color "#f2d27b"
        if flags.get("wren_reclutada") and any(bolsa_ingredientes_wren.values()):
            text ("Bolsa de Wren: " + ", ".join(nombre_item_visible(it)+" ×"+str(cant) for it,cant in bolsa_ingredientes_wren.items() if cant)) size 13 xmaximum 690 color "#b8c7a1"
        viewport:
            xsize 690
            ysize 435
            scrollbars "vertical"
            mousewheel True
            vbox:
                xfill True
                spacing 8
                text "OBJETOS · máximo 10 de cada tipo" size 18 color "#e6c987"
                for item, qty in inventario.items():
                    if qty > 0:
                        $ _nombre_item = nombre_item_visible(item) if "nombre_item_visible" in globals() else item.replace("_", " ").title()
                        frame:
                            xfill True
                            background Solid("#14142a")
                            padding (10, 8)
                            vbox:
                                spacing 5
                                hbox:
                                    spacing 14
                                    text _nombre_item size 17 color "#ffffff" xsize 350
                                    text "×[qty]" size 17 color "#aaaaaa" xsize 50
                                    if item in ("pocion", "eter", "antidoto", "bateria", "estimulante"):
                                        textbutton "Usar" text_size 16 action Return(("usar_item_fuera", item))
                                if item in DESCRIPCIONES_ITEMS_NARRATIVOS:
                                    text DESCRIPCIONES_ITEMS_NARRATIVOS[item] size 13 color "#b9b3a8" xmaximum 620
                if flags.get("encargos_mira_aceptados") and len(entregas_mira) < 3:
                    text "PAQUETES DE MIRA" size 18 color "#e6c987"
                    for _pid, _texto in ENTREGAS_MIRA.items():
                        if _pid not in entregas_mira:
                            frame:
                                xfill True background Solid("#14142a") padding (10,8)
                                hbox:
                                    text _texto size 16 color "#ffffff" xsize 540
                                    text "×1" size 17 color "#aaaaaa"

screen mochila_magia():
    vbox:
        spacing 10
        text "MAGIA FUERA DE COMBATE" size 26 color "#d8c39a"
        text "Solo magia curativa. Los buffs se usan durante batalla." size 14 color "#999999"
        for _pid in ["prota"] + list(party_activa):
            $ _lista = magia_curativa_fuera(_pid)
            if _lista:
                text _pid.capitalize() size 20 color "#d8c39a"
                for _m in _lista:
                    textbutton (_m["nombre"] + "  PM:" + str(_m.get("mp",0))) action Return(("usar_magia_fuera", _pid, _m["id"]))

screen mochila_manual():
    $ _manual_items = MANUAL_SECCIONES or [
        ("Ayuda", "Aquí aparecerán las reglas básicas de exploración, combate, objetos y Dones.")
    ]
    vbox:
        spacing 8
        text "MANUAL" size 26 color "#d8c39a"
        text "Todo el aprendizaje es opcional. Consulta solo lo que necesites." size 14 color "#999999"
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
                        background Solid("#14142a")
                        padding (12, 10)
                        vbox:
                            spacing 3
                            text _titulo size 18 color "#d8c39a"
                            text _texto size 15 color "#dddddd"

screen mochila_mapa():
    default region_elegida = None
    $ _camp_region_actual = campana_region() if campana_activa() else None
    $ _region_actual = region_mapa_ciudadela(current_node)
    $ _region = region_elegida or _region_actual
    $ _mapa_regional = flags.get("llegada_ciudadela") or current_node in MAPAS_CIUDADELA["sur"]
    if _camp_region_actual:
        $ _camp_opciones_mapa = ("WYN","BASE") if _camp_region_actual in ("WYN","BASE") else ("EXT","PALACIO") if _camp_region_actual in ("EXT","PALACIO") else (_camp_region_actual,)
        $ _region = region_elegida if region_elegida in _camp_opciones_mapa else _camp_region_actual
        $ _grid = CAMPANA_MAPAS[_region]
    else:
        $ _region = _region if _region in MAPAS_CIUDADELA else _region_actual
        $ _grid = MAPAS_CIUDADELA[_region] if _mapa_regional else MAPA_GRID
    $ _alcanzables_mapa = nodos_alcanzables_desde(current_node)
    $ _objetivos_mapa = destinos_objetivo_principal()
    $ _sx = min(130, 665 // (max(c for c,r in _grid.values()) + 1))
    $ _sy = min(61, 345 // (max(r for c,r in _grid.values()) + 1))
    vbox:
        spacing 7
        text ("MAPA · " + CAMPANA_TITULOS_MAPA[_region] if _camp_region_actual else "MAPA · " + MAPAS_CIUDADELA_TITULOS[_region] if _mapa_regional else "MAPA · Aldenbrock") size 26 color "#d8c39a"
        if _camp_region_actual and len(_camp_opciones_mapa)>1:
            hbox:
                spacing 10
                for _clave in _camp_opciones_mapa:
                    textbutton CAMPANA_TITULOS_MAPA[_clave] text_size 16 action SetLocalVariable("region_elegida",_clave)
        elif not _camp_region_actual and flags.get("llegada_ciudadela"):
            hbox:
                spacing 10
                for _clave, _titulo in MAPAS_CIUDADELA_TITULOS.items():
                    textbutton _titulo text_size 16 text_color ("#ffe3a5" if _region == _clave else "#c6bda9") action SetLocalVariable("region_elegida", _clave)
        text "Norte ↑ · Sur ↓ · Este → · Oeste ←" size 15 color "#c6bda9"
        fixed:
            xsize 685 ysize 355
            add Solid("#17151c") xsize 685 ysize 355
            for _n, (_c, _r) in _grid.items():
                $ _x, _y = 8 + _c*_sx, 5 + _r*_sy
                for _dir, _dest in NODOS[_n].get("conexiones", {}).items():
                    if _dest in _grid:
                        $ _dc, _dr = _grid[_dest]
                        if _r == _dr:
                            add Solid("#6a604a") xpos min(_x+(_sx-10)//2, 8+_dc*_sx+(_sx-10)//2) ypos _y+20 xsize abs(_dc-_c)*_sx ysize 3
                        elif _c == _dc:
                            add Solid("#6a604a") xpos _x+(_sx-10)//2 ypos min(_y+20,25+_dr*_sy) xsize 3 ysize abs(_dr-_r)*_sy
            for _n, (_c, _r) in _grid.items():
                $ _cerrado = _n not in _alcanzables_mapa or not nodo_abierto_por_horario(_n)
                $ _principal = _n in _objetivos_mapa
                $ _descubierto = nodo_descubierto(_n)
                frame:
                    xpos 8+_c*_sx ypos 5+_r*_sy xsize _sx-10 ysize 42 padding (3,3)
                    background Solid("#7a6338" if _n == current_node else "#285c62" if _principal else "#202029" if not _descubierto else "#40252b" if _cerrado else "#302d38")
                    text (("★ " if _n == current_node else "× " if _cerrado else "") + ("◆ " if _principal else "") + nombre_nodo_mapa(_n)) size 12 xalign .5 yalign .5 text_align .5 color "#f1e3c5"
        text "★ Estás aquí · ◆ Misión principal · ? Sin visitar · × Cerrado" size 14 color "#d8c39a"
        text (" · ".join(_dir.capitalize() + ": " + nombre_nodo_mapa(_dest) + (" (cerrado)" if not nodo_destino_disponible(current_node, _dest) else "") for _dir,_dest in NODOS.get(current_node, {}).get("conexiones", {}).items())) size 12 xmaximum 685 color "#c6bda9"

screen mochila_party():
    default abierto = None
    vbox:
        spacing 8
        text "GRUPO · Nivel [nivel]" size 26 color "#d8c39a"
        text ("EXP %d/%d · faltan %d" % (exp_actual, exp_requerida(nivel), max(0, exp_requerida(nivel)-exp_actual))) size 16 color "#ddd1b5"
        viewport:
            xsize 690 ysize 430 scrollbars "vertical" mousewheel True
            vbox:
                spacing 9 xfill True
                for _pid in ["prota"] + list(party_activa):
                    $ _r, _hm, _mm = asegurar_recursos(_pid)
                    frame:
                        xfill True background Solid("#29231d") padding (10,8)
                        vbox:
                            spacing 5
                            textbutton (("▼ " if abierto == _pid else "▶ ") + nombre_personaje(_pid)) text_size 20 text_color "#f2dca9" action SetLocalVariable("abierto", None if abierto == _pid else _pid)
                            text ("HP %d/%d · PM %d/%d" % (_r["hp"],_hm,_r["mp"],_mm)) size 16 color "#ddd1b5"
                            if abierto == _pid:
                                text "Armas disponibles" size 15 color "#b9a982"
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
                text "Disponibles" size 20 color "#ffffff"
                $ _reservas = [pid for pid in party_reserva if pid not in party_activa]
                for _inicio in range(0, len(_reservas), 3):
                    hbox:
                        spacing 10
                        for _pid in _reservas[_inicio:_inicio + 3]:
                            textbutton nombre_personaje(_pid) xsize 150 action Function(cambiar_grupo_mochila, _pid, True)

screen mochila_diario():
    $ _misiones = diario_misiones_secundarias
    $ _activas = [(k,v) for k,v in _misiones.items() if v.get("estado") == "activa"]
    $ _cerradas = [(k,v) for k,v in _misiones.items() if v.get("estado") == "cerrada"]
    $ _hechas = [(k,v) for k,v in _misiones.items() if v.get("estado") == "completada"]
    vbox:
        spacing 8
        text "DIARIO" size 26 color "#d8c39a"
        text "Día [dia] — [bloque.capitalize()]" size 15 color "#9aa4b2"
        null height 2
        viewport:
            xsize 690
            scrollbars "vertical"
            mousewheel True
            ysize 425
            vbox:
                xfill True
                spacing 12

                text "MISIONES ACTIVAS" size 19 color "#e6c987"
                if not _activas:
                    text "No hay misiones secundarias activas." color "#777777" size 16
                else:
                    for _mid, _m in _activas:
                        frame:
                            xfill True
                            background Solid("#14142a")
                            padding (12, 10)
                            vbox:
                                spacing 5
                                text _m.get("titulo", _mid) size 18 color "#ffffff"
                                text _m.get("prosa", "") size 15 color "#d0d0d0"
                                text ("Siguiente: " + str(_m.get("objetivo", ""))) size 15 color "#a9d1ff"
                                if _m.get("progreso"):
                                    text ("Progreso: " + str(_m.get("progreso"))) size 15 color "#c6b27a"

                text "OBJETIVO PRINCIPAL" size 19 color "#e6c987"
                frame:
                    xfill True
                    background Solid("#1b1b31")
                    padding (14, 12)
                    vbox:
                        spacing 6
                        $ _op = diario_objetivo_principal
                        text _op.get("titulo", "Sin objetivo") size 19 color ("#9fe09f" if _op.get("completado") else "#ffffff")
                        text _op.get("prosa", "") size 15 color "#d6d6d6"
                        text ("Objetivo: " + _op.get("objetivo", "")) size 15 color "#a9d1ff"
                        if _op.get("completado"):
                            text "✔ Objetivo completado" size 15 color "#9fe09f"

                if _cerradas:
                    text "MISIONES CERRADAS" size 19 color "#c08a6a"
                    for _mid, _m in _cerradas:
                        frame:
                            xfill True
                            background Solid("#1a1414")
                            padding (12, 9)
                            vbox:
                                spacing 4
                                text _m.get("titulo", _mid) size 17 color "#c9b9a8"
                                text str(_m.get("objetivo", "")) size 14 color "#9c8f84"

                if _hechas:
                    text "MISIONES COMPLETADAS" size 19 color "#9fe09f"
                    for _mid, _m in _hechas:
                        frame:
                            xfill True
                            background Solid("#122018")
                            padding (12, 9)
                            vbox:
                                spacing 4
                                text ("✔ " + _m.get("titulo", _mid)) size 17 color "#b8e8c0"
                                if _m.get("prosa"):
                                    text str(_m.get("prosa")) size 14 color "#93a89a"

                text "REGISTRO" size 19 color "#e6c987"
                if not DIARIO_EVENTOS:
                    text "Aún no hay eventos." color "#666666" size 16
                else:
                    for ev in reversed(DIARIO_EVENTOS):
                        $ _txt = texto_diario(ev)
                        frame:
                            xfill True
                            background Solid("#101020")
                            padding (10, 8)
                            text ("• " + _txt) size 15 color "#bbbbbb"

screen mochila_guardar():
    vbox:
        spacing 16
        text "PARTIDAS GUARDADAS" size 26 color "#d8c39a"
        text "Usa las mismas páginas, ranuras y fechas del menú de partida." size 18
        textbutton "Guardar partida" action ShowMenu("save") sensitive (combate_actual is None)
        textbutton "Cargar partida" action ShowMenu("load")
        text "Al guardar verás una confirmación. Si la ranura está ocupada, se te pedirá permiso para reemplazarla." size 17 xmaximum 650
        if combate_actual is not None:
            text "Termina el combate antes de guardar." size 17


screen mochila_stats():
    $ _bonus=bonus_arma_actual()
    vbox:
        spacing 9
        text "ATRIBUTOS — [player_name] / Nivel [nivel]" size 26 color "#d8c39a"
        text ("Arma: " + ARMAS_NOMBRES.get(arma_elegida or "manolimpia", "Puño limpio")) size 17 color "#aaaaaa"
        grid 2 5:
            spacing 12
            for _cod,_nom in [("fue","FUE"),("def","DEF"),("agi","AGI"),("vit","VIT"),("int","INT"),("sab","SAB"),("per","PER"),("sue","SUE"),("car","CAR"),("vol","VOL")]:
                $ _base=valor_stat(_cod)
                $ _b=_bonus.get(_cod,0)
                $ _tot=stat_prota(_cod)
                frame:
                    xsize 325
                    ysize 62
                    background Solid("#14142a")
                    padding (10,7)
                    hbox:
                        spacing 8
                        textbutton "+" action Function(mochila_repartir_punto, _cod) sensitive (puntos_stat > 0 and _base < STAT_MAX)
                        text "[_nom]" size 18 color "#d8c39a" xsize 50
                        text "[_base]" size 18 color "#ffffff"
                        if _b:
                            text "+[_b] arma" size 15 color "#8fcf8f"
                        text "= [_tot]" size 18 color "#ffffff"
        text "Puntos disponibles: [puntos_stat]" size 17 color "#aaaaaa"
        text "El nivel aumenta tus atributos automáticamente. Usa + para repartir puntos extra." size 14 color "#888888"

screen mochila_bestiario(detalle_inicial=False):
    default pagina = 0
    default ver_indice = not detalle_inicial
    $ _ids = sorted([bid for bid in BESTIARIO_DB if bid not in ("goblin", "lobo", "troll") and entrada_bestiario_visible(bid)], key=lambda bid: BESTIARIO_DB[bid].get("nombre", bid))
    $ _pagina = min(pagina, max(0, len(_ids) - 1))
    vbox:
        spacing 8
        text "DIARIO DE CAMPO — [player_name!q]" size 25 color "#d8c39a"
        $ _notas_theron = sincronizar_notas_theron()
        text ("Bocetos y observaciones · análisis de Theron" if _notas_theron else "Bocetos y observaciones") size 14 color "#b9b3a8"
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
                            text "Mi boceto" size 14 color "#6a5336" xpos 12 ypos 300
                        viewport:
                            xsize 410
                            ysize 326
                            mousewheel True
                            scrollbars "vertical"
                            vbox:
                                xsize 390
                                spacing 10
                                text nota_kael(_bid) size 16 color "#493522"
                                for _cita in citas_de_criatura(_bid):
                                    text ("«" + _cita["frase"] + "»") size 15 italic True color "#493522"
                                    text ("— " + _cita["nombre"]) size 14 color "#6a5336" xalign 1.0
                                text ("Lugar: " + nombre_zona_bestiario(_bid)) size 14 color "#705a3b"
                                if _notas_theron:
                                    text "NOTAS DE THERON" size 16 color "#403020"
                                    text susceptibilidades_bestiario(_bid) size 14 color "#54442e"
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
