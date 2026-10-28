# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 04_nodos_base.rpy
#  NODOS base, nodo_screen, nodo_loop, conversación, guardia, dormir
# ════════════════════════════════════════════════════════════════

init python:
    NODOS = {}

    FLECHA_POS = {
        "norte": (640, 52),
        "sur": (640, 535),
        "este": (1228, 360),
        "oeste": (52, 360),
    }

    FLECHA_GLYPH = {"norte":"↑","sur":"↓","este":"→","oeste":"←"}

    def flecha_nodo_asset(direccion, estado="idle"):
        """
        Prioridad:
        1) arte nuevo: images/ui/nodos/flecha_<direccion>_<estado>.png
        2) arte nuevo sin estado: images/ui/nodos/flecha_<direccion>.png
        3) flechas antiguas cardinales
        4) None -> botón tipográfico de respaldo.
        """
        candidatos = [
            "images/ui/nodos/flecha_%s_%s.png" % (direccion, estado),
            "images/ui/nodos/flecha_%s.png" % direccion,
        ]
        legacy = {
            "norte": "images/ui/flecha_n.png",
            "sur": "images/ui/flecha_s.png",
            "este": "images/ui/flecha_e.png",
            "oeste": "images/ui/flecha_o.png",
        }
        if direccion in legacy:
            candidatos.append(legacy[direccion])
        for ruta in candidatos:
            if renpy.loadable(ruta):
                return ruta
        return None

    def nodo_destino_disponible(nodo_id, destino):
        if getattr(store, "gameshark_bypass_locks", False):
            return True
        if destino in ("boticaria", "botica_old_nessa") and store.bloque == "noche":
            return False
        info = NODOS.get(nodo_id, {})
        bloqueados = info.get("bloqueados", {})
        requisito = bloqueados.get(destino)
        if requisito is None:
            return True
        if isinstance(requisito, str):
            return bool(store.flags.get(requisito, False))
        return bool(requisito)

    def npcs_visibles_nodo(nodo_id):
        """Devuelve los NPC del nodo en un orden estable, sin duplicados.

        Algunos NPC cambian de escena por horario (por ejemplo Ysolda por la
        mañana). Por eso no basta con leer node_info["npcs"]: tambien hay que
        consultar la ubicacion horaria global.
        """
        info = NODOS.get(nodo_id, {})
        resultado = []
        for npc_id in info.get("npcs", []):
            if npc_visible(npc_id) and nodo_de_npc(npc_id) == nodo_id:
                resultado.append(npc_id)
        for npc_id in NODOS_POR_NPC.keys():
            if npc_id not in resultado and npc_visible(npc_id) and nodo_de_npc(npc_id) == nodo_id:
                resultado.append(npc_id)
        return resultado[:4]

    def posicion_npc_nodo(nodo_id, npc_id, indice, total):
        """Calcula posiciones separadas para evitar sprites y click-boxes superpuestos."""
        # La escala no depende del numero de NPC. El espaciado se resuelve
        # con posiciones para que volver de un dialogo no encoja al personaje.
        escala = 0.28 if npc_id in ("milo_orfanato", "nico_orfanato") else 0.40
        if total == 1:
            x = 640
        else:
            margen = 220
            paso = (1280 - (margen * 2)) / float(total - 1)
            x = int(round(margen + (paso * indice)))
        return x, escala

screen flecha_nodo(direccion, destino, nodo_id):
    $ fx, fy = FLECHA_POS[direccion]
    $ habilitada = nodo_destino_disponible(nodo_id, destino)
    $ idle_img = flecha_nodo_asset(direccion, "idle")
    $ hover_img = flecha_nodo_asset(direccion, "hover")
    $ locked_img = flecha_nodo_asset(direccion, "locked")

    if idle_img:
        $ _idle_arrow = locked_img if (not habilitada and locked_img) else idle_img
        $ _hover_arrow = hover_img if (habilitada and hover_img) else _idle_arrow
        imagebutton:
            idle Transform(_idle_arrow, xysize=(82, 82))
            hover Transform(_hover_arrow, xysize=(82, 82))
            at Transform(alpha=1.0 if habilitada else 0.30)
            xpos fx
            ypos fy
            xanchor 0.5
            yanchor 0.5
            xsize 82
            ysize 82
            sensitive habilitada
            action Return(("move", destino))
    else:
        textbutton FLECHA_GLYPH.get(direccion, "•"):
            xpos fx
            ypos fy
            xanchor 0.5
            yanchor 0.5
            text_size 56
            text_color ("#d8c39a" if habilitada else "#555555")
            text_hover_color "#fff1c7"
            sensitive habilitada
            action Return(("move", destino))



screen hud_exploracion():
    zorder 14
    frame:
        xpos 18 ypos 18 xsize 430 ysize 82
        background Solid("#17130ddd") padding (14, 8)
        vbox:
            spacing 1
            text "Exploración" size 13 color "#b9a982"
            text MAPA_NOMBRE.get(current_node, current_node.replace('_',' ').title()) size 22 color "#f1e5c8"
            text ("Día %d — %s" % (dia, bloque.title())) size 14 color "#c9b582"
    frame:
        xpos 770 ypos 18 xsize 390 ysize 82
        background Solid("#17130ddd") padding (10, 8)
        hbox:
            spacing 10
            for _pid in ["prota"] + list(party_activa):
                $ _rec, _maxhp, _maxmp = asegurar_recursos(_pid)
                $ _nombre = nombre_personaje(_pid)
                vbox:
                    xsize 116 spacing 2
                    text (_nombre if len(_nombre) < 15 else _nombre[:12] + "…") size 15 color "#f1e5c8" layout "nobreak"
                    text ("HP %d/%d" % (_rec["hp"], _maxhp)) size 14 color color_porcentaje(_rec["hp"], _maxhp) layout "nobreak"
                    text ("PM %d/%d" % (_rec["mp"], _maxmp)) size 14 color "#8ca6c0" layout "nobreak"

screen nodo_screen(nodo_id):
    modal True
    $ nodo_id = ciudadela_nodo_actual(nodo_id)
    $ node_info = NODOS[nodo_id]

    # Filtro nocturno provisional: conserva el mismo escenario y oscurece el
    # mundo sin afectar la legibilidad de NPCs y controles.
    # World tint is maintained on the ambiente layer, including conversations.

    $ _npcs_nodo = npcs_visibles_nodo(nodo_id)
    for _npc_index, npc_id in enumerate(_npcs_nodo):
            $ pos_x, sprite_zoom = posicion_npc_nodo(nodo_id, npc_id, _npc_index, len(_npcs_nodo))
            $ sprite_name = dev_sprite_npc(npc_id) if config.developer and hasattr(store, "dev_sprite_npc") else npc_id + "1"
            $ sprite_zoom *= .78 if npc_id in ("thrain", "artesano_enano", "aprendiz_distrito", "cliente_nessa_frascos", "ayudante_thrain", "cuidador_coliseo", "barquero_muelle") else 1.0
            if renpy.has_image(sprite_name):
                imagebutton:
                    idle Transform(sprite_name, zoom=sprite_zoom, xzoom=giro_sprite(npc_id, "derecha" if pos_x <= 640 else "izquierda"))
                    hover Transform(sprite_name, zoom=sprite_zoom, xzoom=giro_sprite(npc_id, "derecha" if pos_x <= 640 else "izquierda"))
                    xpos pos_x
                    ypos 720
                    xanchor 0.5
                    yanchor 1.0
                    action Return(("npc", npc_id))
            else:
                textbutton npc_id.replace("_", " ").title():
                    xpos pos_x
                    ypos 540
                    xanchor 0.5
                    text_size 22
                    text_color "#efe2c2"
                    text_hover_color "#ffffff"
                    action Return(("npc", npc_id))

    for dir_key, destino in node_info.get("conexiones", {}).items():
        if destino is not None:
            use flecha_nodo(dir_key, destino, nodo_id)

    $ _aviso_exploracion = aviso_exploracion_nodo(nodo_id)
    if _aviso_exploracion:
        frame:
            xalign 0.5
            ypos 570
            padding (16, 10)
            background Solid("#15202be6")
            text _aviso_exploracion size 20 color "#d8c39a"

    if flags.get("llegada_ciudadela", False):
        vbox:
            xalign 0.5
            ypos 350
            spacing 6
            for _mid, _encargo in ENCARGOS_GREMIO.items():
                if _encargo["nodo"] == nodo_id and estado_encargo_gremio(_mid) == "aceptado":
                    textbutton ("Realizar encargo: " + _encargo["titulo"]):
                        text_size 18
                        action Return(("encargo_gremio", _mid))
    vbox:
        xalign 0.5
        ypos (440 if flags.get("llegada_ciudadela", False) else 350)
        spacing 6
        for _texto_arco, _label_arco in acciones_arcos_nodo(nodo_id):
            textbutton _texto_arco:
                text_size 18
                action Return(("historia", _label_arco))

    if nodo_id in ["habitacion_kael", "casa_wren", "casa_elyra", "taberna_marta"]:
        textbutton "Dormir":
            xpos 640
            ypos 600
            xanchor 0.5
            text_size 24
            text_color "#ffd700"
            text_hover_color "#ffaa00"
            action Return(("dormir", None))

    if node_info.get("accion_historia"):
        $ accion_txt, accion_label = node_info["accion_historia"]
        textbutton accion_txt:
            xalign 0.5
            ypos 650
            text_size 22
            text_color "#d8c39a"
            text_hover_color "#fff1c7"
            action Return(("historia", accion_label))

    if nodo_id == "orfanato_ciudadela":
        textbutton "Salir del orfanato · Volver al templo":
            xalign 0.5
            ypos 585
            text_size 22
            action Return(("move", "templo_refugio"))

    # El ataque de Aldenbrock ya no se dispara automáticamente al alcanzar nivel 3 + Don.
    # El jugador decide cuándo cerrar esta etapa desde la Plaza, para no perder
    # misiones civiles, favores, reclutamientos ni conversaciones pendientes.
    if nodo_id == "plaza" and nivel >= 3 and player_don is not None and not flags.get("ataque_aldea", False):
        textbutton "Continuar historia":
            xalign 0.5
            ypos 615
            text_size 22
            text_color "#ffd37a"
            text_hover_color "#fff1c7"
            action Return(("historia", "cierre_tutorial"))

    if ciudadela_defensa_disponible(nodo_id):
        textbutton "Continuar historia · Defender Ciudadela":
            xalign 0.5
            ypos 615
            text_size 22
            text_color "#ffd37a"
            text_hover_color "#fff1c7"
            action Return(("historia", "destigio_ciudadela"))

    $ _personas_adicionales = ciudadela_personas_adicionales(nodo_id)
    if _personas_adicionales:
        frame:
            xpos 1000 ypos 140 xsize 250
            background Solid("#17130de8") padding (12, 10)
            vbox:
                spacing 5
                text "En la Avenida" size 16 color "#d8c39a"
                for _persona in _personas_adicionales:
                    textbutton ciudadela_nombre_npc(_persona):
                        text_size 16
                        action Return(("npc", _persona))

    if nodo_id == "puertas_ciudadela" and flags.get("ciudadela_salida_lista", False) and not demo_limite_ciudadela:
        textbutton "Partir hacia Puerto Ballenar":
            xalign 0.5
            ypos 615
            text_size 22
            text_color "#ffd37a"
            text_hover_color "#fff1c7"
            action Return(("historia", "fin_capitulo_ciudadela"))

    if nodo_id == "gremio" and dia_ciudadela >= 12 and dia_ciudadela < 30 and not flags.get("dragon_ceniza_escapo") and not flags.get("dragon_ceniza_encargo"):
        textbutton "Irene · Criatura alada en el camino":
            xalign .5 ypos 615 text_size 20
            action Return(("historia","mision_dragon_ceniza"))
    if nodo_id == "camino_exterior_ciudadela" and flags.get("dragon_ceniza_encargo") and not flags.get("dragon_ceniza_escapo"):
        textbutton "Contener al dragón":
            xalign .5 ypos 615 text_size 20
            action Return(("historia","encuentro_dragon_ceniza"))

    if not node_info.get("salvaje", False):
        textbutton "Esperar / pasar el tiempo":
            xpos 1090
            ypos 650
            xanchor 0.5
            text_size 18
            text_color "#c8b68e"
            text_hover_color "#fff1c7"
            action Return(("esperar", None))

    use hud_exploracion
    use boton_mochila

label nodo_loop:
    if campana_activa():
        jump campana_loop
    while True:
        $ normalizar_ubicacion_actual()
        # Guardados antiguos podían conservar este loop en Ciudadela.
        # Su controlador propio ejecuta horarios, misiones y acompañantes.
        if flags.get("llegada_ciudadela") and es_nodo_ciudadela(current_node):
            jump ciudadela_loop
        if nivel >= 3 and player_don is None and not flags.get("don_nivel5_ofrecido", False):
            call ofrecer_don_nivel5
        $ audio_sync_world()
        scene expression NODOS[current_node]["bg"]
        call aviso_forja_nocturna
        call screen nodo_screen(current_node)
        $ choice = _return
        if choice is None:
            return

        if choice[0] == "npc":
            $ npc = choice[1]
            call conversacion_npc(npc)

        elif choice[0] == "move":
            $ destino = choice[1]
            if current_node == "claro_entrenamiento" and destino == "bosque_gris":
                call guardia_check
                if _return:
                    $ current_node = destino
                    if current_node not in nodos_visitados:
                        $ nodos_visitados.append(current_node)
                    if NODOS[current_node].get("salvaje", False):
                        call encuentro_salvaje
            else:
                $ current_node = destino
                if current_node not in nodos_visitados:
                    $ nodos_visitados.append(current_node)
                if current_node == "huerto" and flags.get("prueba_tierra_aceptada", False) and not flags.get("prueba_tierra_superada", False):
                    call prueba_tierra_huerto
                elif NODOS[current_node].get("lobos") and mision_lobos and lobos_matados < 3:
                    call lobo_combate
                elif NODOS[current_node].get("salvaje", False):
                    call encuentro_salvaje

        elif choice[0] == "dormir":
            call dormir

        elif choice[0] == "esperar":
            $ avanzar_bloque()
            $ renpy.notify(nombre_tanda())

        elif choice[0] == "historia":
            $ etiqueta_historia = choice[1]
            call expression etiqueta_historia

        elif choice[0] == "mochila":
            call pantalla_mochila_abrir

    return

label pantalla_mochila_abrir:
    $ asegurar_estado_progreso()
    $ sincronizar_misiones_aldea()
    call screen pantalla_mochila
    $ res = _return
    if isinstance(res, (tuple, list)) and len(res) >= 2:
        if res[0] == "party_stats":
            $ pid = res[1]
            call mostrar_stats_party(pid)
        elif res[0] == "party_agregar":
            $ pid = res[1]
            $ activar_companero(pid)
        elif res[0] == "party_quitar":
            $ pid = res[1]
            $ quitar_companero(pid)
        elif res[0] == "equipar_arma":
            $ equipar_arma(res[1])
        elif res[0] == "usar_item_fuera":
            $ _item = res[1]
            call screen seleccionar_objetivo_fuera
            $ _pid = _return
            if _pid:
                $ _msg = usar_item_fuera(_item, _pid)
                call screen resultado_recuperacion(_msg)
        elif res[0] == "usar_magia_fuera" and len(res) >= 3:
            $ _caster = res[1]
            $ _mid = res[2]
            $ _lista = magia_curativa_fuera(_caster)
            $ _magia = next((m for m in _lista if m["id"] == _mid), None)
            if _magia:
                call screen seleccionar_objetivo_fuera
                $ _pid = _return
                if _pid:
                    $ _msg = usar_magia_fuera(_caster, _magia, _pid)
                    call screen resultado_recuperacion(_msg)
    return

screen seleccionar_objetivo_fuera():
    modal True
    frame:
        xalign 0.5
        yalign 0.5
        xsize 420
        background Solid("#17130dee")
        padding (18,18)
        vbox:
            spacing 10
            text "Elegir objetivo" size 22 color "#d8c39a"
            textbutton player_name action Return("prota")
            for _pid in party_activa:
                textbutton _pid.capitalize() action Return(_pid)
            textbutton "Cancelar" action Return(None)

label mostrar_stats_party(pid):
    call screen stats_companero_panel(pid)
    return

label guardia_check:
    if gameshark_bypass_locks:
        return True
    if flags.get("guardia_superado", False):
        return True
    $ tiene_arma = bool(armas_poseidas) or flags.get("arma_inicial", False)
    $ tiene_don = player_don is not None
    if tiene_arma and tiene_don and any(not caidos.get(pid, 0) for pid in party_activa):
        $ flags["guardia_superado"] = True
        return True
    if bloque == "noche":
        call dialogo_guardia_bloqueo_noche
        return False
    if bloque == "mañana":
        if tiene_arma:
            call dialogo_guardia_paso
            return True
        else:
            call dialogo_guardia_bloqueo_arma
            return False
    if bloque == "tarde":
        if tiene_arma and tiene_don:
            call dialogo_guardia_paso
            $ flags["guardia_superado"] = True
            call revisar_ko_y_templo
            return True
        elif not tiene_arma:
            call dialogo_guardia_bloqueo_arma
            return False
        else:
            call dialogo_guardia_bloqueo_don
            return False
    return False

label dialogo_guardia_paso:
    scene bg_claro_entrenamiento
    "El guardia te mira de arriba abajo."
    soldado "Pasa. No pareces un problema."
    return

label dialogo_guardia_bloqueo_noche:
    scene bg_claro_entrenamiento
    "El guardia niega con la cabeza."
    soldado "De noche no se sale. Vuelve mañana."
    return

label dialogo_guardia_bloqueo_arma:
    scene bg_claro_entrenamiento
    "El guardia te detiene."
    soldado "Sin arma? Ni loco te dejo pasar al bosque."
    soldado "Habla con Bram. Que te dé algo con filo."
    return

label dialogo_guardia_bloqueo_don:
    scene bg_claro_entrenamiento
    "El guardia te mira fijo."
    soldado "Tienes arma, pero no tienes don. No estás listo."
    soldado "Ve a ver a alguien que te enseñe. Después vuelve."
    return

label dormir:
    # Dormir recupera al grupo y lleva a la mañana siguiente.
    if current_node == "habitacion_kael":
        $ restaurar_grupo()
        $ audio_sfx("sleep", .48)
        $ avanzar_hasta_manana()
        $ renpy.save("auto-1")
        "Descansaste en casa. Cuando abres los ojos ya es de mañana. La partida se guardó automáticamente."
        return
    if oro < 1:
        "Necesitas 1 moneda para descansar aquí."
        return
    $ _ok = dormir_pagando(False)
    $ audio_sfx("sleep", .48)
    $ _audio_play("music", AUDIO_MUSIC["rest"], False, .20, .05, .55)
    $ renpy.pause(0.35, hard=False)
    $ avanzar_hasta_manana()
    $ renpy.save("auto-1")
    "Descansaste, recuperaste energía y gastaste 1 moneda. Cuando despiertas ya es de mañana. La partida se guardó automáticamente."
    $ audio_sync_world()
    return

label reset_flags_diario:
    return

label conversacion_npc(npc):
    $ audio_dialogue_mode(True, npc)
    # Si el jugador hace clic en un NPC visible, la conversación ocurre en el nodo actual.
    # Los horarios mueven NPCs entre escenas, pero nunca cambian el fondo a mitad del diálogo.
    $ dialog_node = current_node
    $ _npcs_conversacion = npcs_visibles_nodo(current_node)
    $ _indice_conversacion = _npcs_conversacion.index(npc) if npc in _npcs_conversacion else 0
    $ _npc_x, _npc_zoom = posicion_npc_nodo(current_node, npc, _indice_conversacion, max(1, len(_npcs_conversacion)))
    $ sprite_npc = npc + "1"

    scene expression NODOS[current_node]["bg"]
    if npc == "dorian":
        show dorian neutral at sprite_nodo(_npc_x)
    elif npc == "mira":
        show mira neutral at sprite_nodo(_npc_x)
    elif npc in ("sable", "theron", "wren", "elyra", "bram"):
        $ renpy.show(npc + " neutral", at_list=[sprite_nodo(_npc_x)])
    else:
        show expression sprite_npc as npc_sprite at sprite_nodo(_npc_x)
    with None
    if npc == "dorian":
        show dorian neutral at sprite_dialogo_orientado("dorian")
    elif npc == "mira":
        show mira neutral at sprite_dialogo
    elif npc in ("sable", "theron", "wren", "elyra", "bram"):
        $ renpy.show(npc + " neutral", at_list=[sprite_dialogo_orientado(npc)])
    else:
        show expression sprite_npc as npc_sprite at sprite_dialogo_orientado(npc)
    show prota1 as prota_sprite at sprite_prota_dialogo
    with MoveTransition(0.3)

    call interactuar_npc(npc)
    $ sincronizar_rutas_don()

    if npc == "dorian":
        show dorian neutral at sprite_nodo(_npc_x)
    elif npc == "mira":
        show mira neutral at sprite_nodo(_npc_x)
    elif npc in ("sable", "theron", "wren", "elyra", "bram"):
        $ renpy.show(npc + " neutral", at_list=[sprite_nodo(_npc_x)])
    else:
        show expression sprite_npc as npc_sprite at sprite_nodo(_npc_x)
    show prota1 as prota_sprite at sprite_prota_fuera
    with MoveTransition(0.3)
    hide npc_sprite
    hide dorian
    hide mira
    hide sable
    hide theron
    hide wren
    hide elyra
    hide bram
    hide prota_sprite
    $ audio_dialogue_mode(False)
    return

label interactuar_npc(npc):
    if npc == "bram":
        call dialogo_bram
    elif npc == "mira":
        call dialogo_mira
    elif npc == "dorian":
        call dialogo_dorian
    elif npc == "miranda":
        if current_node == "casa_mira":
            call dialogo_familia_mira
        else:
            call dialogo_miranda
    elif npc == "aldric":
        if current_node == "casa_mira":
            call dialogo_familia_mira
        else:
            call dialogo_aldric
    elif npc == "ysolda":
        call dialogo_ysolda
    elif npc == "greta":
        call dialogo_greta
    elif npc == "elric":
        call dialogo_elric
    elif npc == "soldado":
        call dialogo_soldado
    elif npc == "granjero":
        call dialogo_granjero
    elif npc == "hector":
        call dialogo_hector
    elif npc == "tomas":
        call dialogo_tomas
    elif npc == "nadia":
        call dialogo_nadia
    elif npc == "forastero":
        call dialogo_forastero
    elif npc == "perrin":
        call dialogo_perrin
    elif npc == "lia":
        call dialogo_lia
    elif npc == "gorrak":
        call gorrak_pelea
    return

label encuentro_salvaje:
    if gameshark_no_encounters:
        return
    if renpy.random.random() < probabilidad_encuentro_nodo(current_node):
        $ _zona = zona_encuentro_actual()
        $ enemigos = generar_encuentro_zona(_zona)
        if enemigos:
            call iniciar_batalla(enemigos, fondo_encuentro_actual())
    return

label lobo_combate:
    if not mision_lobos or lobos_matados >= 3:
        return
    $ enemigos = [crear_enemigo("Lobo", 30, 0, 8, 3, 7, "tierra", "corte", False, "lobo_salvaje1")]
    call iniciar_batalla(enemigos)
    if _return:
        $ lobos_matados += 1
        $ actualizar_mision("lobos_huerto", progreso=str(lobos_matados) + "/3")
        "Lobos abatidos: [lobos_matados]/3"
        if lobos_matados >= 3:
            $ actualizar_mision("lobos_huerto", "Ya no quedan lobos rondando los cultivos. El granjero querrá saber que el huerto vuelve a estar seguro.", "Vuelve con el cuidador del huerto.", "3/3")
            "El huerto queda en silencio. Es hora de volver con el granjero."
    return

label revisar_ko_y_templo:
    if any(pid in store.caidos for pid in store.caidos if store.caidos[pid] > 0):
        soldado "¡Tienes compañeros caídos!"
        soldado "¡Corre al templo! Ysolda puede ayudar."
    return
