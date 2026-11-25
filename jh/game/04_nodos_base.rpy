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
        1) arte nuevo: images/ui/nodos/flecha_<direccion>_<estado>.webp
        2) arte nuevo sin estado: images/ui/nodos/flecha_<direccion>.webp
        3) flechas antiguas cardinales
        4) None -> botón tipográfico de respaldo.
        """
        candidatos = [
            "images/ui/nodos/flecha_%s_%s.webp" % (direccion, estado),
            "images/ui/nodos/flecha_%s.webp" % direccion,
        ]
        legacy = {
            "norte": "images/ui/flecha_n.webp",
            "sur": "images/ui/flecha_s.webp",
            "este": "images/ui/flecha_e.webp",
            "oeste": "images/ui/flecha_o.webp",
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

screen flecha_nodo(direccion, destino, nodo_id, accion=None, habilitada=None):
    $ fx, fy = FLECHA_POS[direccion]
    # El asalto usa las mismas flechas aprobadas, pero decide la disponibilidad
    # con sus propias reglas (todos los nodos del asalto están abiertos).
    $ habilitada = nodo_destino_disponible(nodo_id, destino) if habilitada is None else habilitada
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
            action (accion if accion is not None else Return(("move", destino)))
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
            action (accion if accion is not None else Return(("move", destino)))



screen hud_exploracion(etiqueta="Exploración", dia_mostrado=None):
    zorder 14
    $ _dia_hud = dia if dia_mostrado is None else dia_mostrado
    frame:
        xpos 18 ypos 18 xsize 430 ysize 82
        background marco_combate_don(430, 82) padding (34, 10)
        vbox:
            spacing 1
            text etiqueta size 13 color "#b9a982"
            text MAPA_NOMBRE.get(current_node, current_node.replace('_',' ').title()) size 22 color "#f1e5c8"
            text ("Día %d — %s" % (_dia_hud, bloque.title())) size 14 color "#c9b582"
    frame:
        xpos 770 ypos 18 xsize 390 ysize 82
        background marco_combate_don(390, 82) padding (26, 12)
        hbox:
            spacing 10
            for _pid in list(dict.fromkeys(["prota"] + list(party_activa))):
                $ _rec, _maxhp, _maxmp = asegurar_recursos(_pid)
                $ _nombre = nombre_personaje(_pid)
                vbox:
                    xsize 104 spacing 9
                    text (_nombre if len(_nombre) < 15 else _nombre[:12] + "…") size 15 color "#f1e5c8" layout "nobreak"
                    bar value _rec["hp"] range max(1, _maxhp) xsize 104 ysize 8 left_bar Solid(color_porcentaje(_rec["hp"], _maxhp)) right_bar Solid("#17130d") thumb None
                    bar value _rec["mp"] range max(1, _maxmp) xsize 104 ysize 6 left_bar Solid("#8ca6c0") right_bar Solid("#17130d") thumb None

screen nodo_screen(nodo_id):
    modal True
    $ nodo_id = ciudadela_nodo_actual(nodo_id)
    $ node_info = NODOS[nodo_id]
    if encargo_presentacion_pendiente(nodo_id):
        timer .02 action Return(("historia","presentar_objetivos_encargo"))

    # Filtro nocturno provisional: conserva el mismo escenario y oscurece el
    # mundo sin afectar la legibilidad de NPCs y controles.
    # World tint is maintained on the ambiente layer, including conversations.

    $ _npcs_nodo = npcs_visibles_nodo(nodo_id)
    for _npc_index, npc_id in enumerate(_npcs_nodo):
            $ pos_x, sprite_zoom = posicion_npc_nodo(nodo_id, npc_id, _npc_index, len(_npcs_nodo))
            $ sprite_name = dev_sprite_npc(npc_id) if config.developer and hasattr(store, "dev_sprite_npc") else npc_id + "1"
            $ sprite_name = guardias_sprite_nodo(nodo_id, npc_id, sprite_name)
            $ sprite_zoom *= .78 if npc_id in ("thrain", "artesano_enano", "aprendiz_distrito", "cliente_nessa_frascos", "ayudante_thrain", "cuidador_coliseo", "barquero_muelle") else 1.0
            # Ajuste por personaje: el arte de algunos NPC usa un lienzo más
            # corto y, con el zoom común, se verían más pequeños que el resto.
            $ sprite_zoom *= getattr(store, "ESCALA_NPC_NODO", {}).get(npc_id, 1.0)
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

    use objetivos_encargo(nodo_id)

    for dir_key, destino in node_info.get("conexiones", {}).items():
        if destino is not None:
            use flecha_nodo(dir_key, destino, nodo_id)

    $ _aviso_exploracion = aviso_exploracion_nodo(nodo_id)
    if _aviso_exploracion:
        frame:
            xalign 0.5
            ypos 445 xsize 680 ysize 80
            padding (16, 10)
            background marco_interfaz_don()
            viewport:
                xsize 648 ysize 60 mousewheel True
                text _aviso_exploracion size 20 color "#d8c39a" xmaximum 644

    $ _acciones_contexto = acciones_contextuales_nodo(nodo_id)
    if _acciones_contexto:
        viewport:
            id 'node-context-actions'
            xalign .5 ypos 535 xsize 680 ysize 115
            mousewheel True draggable True scrollbars "vertical"
            vbox:
                spacing 4
                for _ac in _acciones_contexto:
                    textbutton localize_presentation(_ac['text']):
                        id _ac['id']
                        xsize 660 ysize 34
                        text_size 20
                        text_color ("#ffd37a" if _ac['important'] else "#d8c39a")
                        text_hover_color "#fff1c7"
                        action Return(_ac['command'])

    $ _personas_adicionales = ciudadela_personas_adicionales(nodo_id)
    if _personas_adicionales:
        frame:
            xpos 1000 ypos 140 xsize 250
            background marco_interfaz_don() padding (12, 10)
            vbox:
                spacing 5
                text ("En " + nombre_nodo_mapa(nodo_id)) size 16 color "#d8c39a"
                for _persona in _personas_adicionales:
                    textbutton ciudadela_nombre_npc(_persona):
                        text_size 16
                        action Return(("npc", _persona))

    if not node_info.get("salvaje", False):
        frame:
            xpos 460 ypos 27 xsize 64 ysize 64
            background marco_combate_don(64,64,"boton")
            padding (5,5)
            imagebutton:
                idle "images/ui/reloj_esperar.webp"
                hover Transform("images/ui/reloj_esperar.webp", alpha=.78)
                tooltip "Esperar · Pasar una tanda"
                action Return(("esperar", None))

    use hud_exploracion
    use boton_mochila

label nodo_loop:
    if campana_activa():
        jump campana_loop
    while True:
        $ tiempo_actualizar()
        call ladrones_eventos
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
        call retaguardia_explicar_si_procede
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
    $ _tab_regreso = "inventario"
    while True:
        call screen pantalla_mochila(_tab_regreso)
        $ res = _return
        if not isinstance(res, (tuple, list)) or len(res) < 2:
            return
        if res[0] == "party_stats":
            $ _tab_regreso = "party"
            call mostrar_stats_party(res[1])
        elif res[0] == "party_agregar":
            $ _tab_regreso = "party"
            $ activar_companero(res[1])
        elif res[0] == "party_quitar":
            $ _tab_regreso = "party"
            $ quitar_companero(res[1])
        elif res[0] == "equipar_arma":
            $ equipar_arma(res[1])
        elif res[0] == "usar_item_fuera":
            $ _tab_regreso = "inventario"
            call recuperacion_repetida(res[1])
        elif res[0] == "usar_magia_fuera" and len(res) >= 3:
            $ _tab_regreso = "magia"
            $ _caster = res[1]
            $ _mid = res[2]
            $ _magia = next((m for m in magia_curativa_fuera(_caster) if m["id"] == _mid), None)
            if _magia:
                call recuperacion_repetida(None, _caster, _magia)

label recuperacion_repetida(item=None, lanzador=None, magia=None):
    $ _mensaje_cura = "Selecciona a quién ayudar. Puedes repetir o cambiar de compañero."
    while True:
        call screen seleccionar_objetivo_fuera(item, lanzador, magia, _mensaje_cura)
        $ _objetivo_cura = _return
        if not isinstance(_objetivo_cura, str):
            return
        if item is not None:
            $ _mensaje_cura = usar_item_fuera(item, _objetivo_cura)
        else:
            $ _mensaje_cura = usar_magia_fuera(lanzador, magia, _objetivo_cura)

init python:
    def objetivo_recuperacion_disponible(pid, item=None, lanzador=None, magia=None):
        rec,hp,mp=asegurar_recursos(pid)
        caido=rec["hp"]<=0 or store.caidos.get(pid,0)>0
        if item is not None:
            if store.inventario.get(item,0)<=0:return False
            if item in ("estimulante","bateria"):
                return caido and not (pid!="prota" and asalto_muerto(pid)) and (item!="bateria" or tiene_desfibrilador())
            if caido:return False
            if item in ("pocion","dupocion"):return rec["hp"]<hp
            if item=="eter":return rec["mp"]<mp
            return False
        if magia is not None:
            actor,_,_=asegurar_recursos(lanzador)
            return (actor["hp"]>0 and not store.caidos.get(lanzador,0) and actor["mp"]>=magia.get("mp",0)
                    and magia.get("tipo") in ("cura","cura_fija","cura_grupo") and not caido and rec["hp"]<hp)
        return True


screen seleccionar_objetivo_fuera(item=None, lanzador=None, magia=None, mensaje=""):
    style_prefix "combate_don"
    modal True
    key "game_menu" action Return(False)
    frame:
        xalign .5 yalign .5 xsize 760
        background marco_combate_don(760, 240 + 90 * len(list(dict.fromkeys(["prota"] + list(party_activa)))))
        padding (28,24)
        vbox:
            spacing 10
            text "Recuperar al grupo" size 24 color "#f1e5c8"
            if item is not None:
                text ("%s · Disponibles: %d" % (nombre_item_visible(item), inventario.get(item, 0))) size 19 color "#f1e5c8"
            elif magia is not None:
                $ _rc, _hc, _mc = asegurar_recursos(lanzador)
                text ("%s · %s · Coste: %d PM · Disponibles: %d" % (nombre_personaje(lanzador), magia.get("nombre", "Magia"), magia.get("mp", 0), _rc["mp"])) size 18 color "#f1e5c8"
            text mensaje size 17 color "#f1e5c8" xmaximum 700
            for _pid in list(dict.fromkeys(["prota"] + list(party_activa))):
                $ _rec, _maxhp, _maxmp = asegurar_recursos(_pid)
                $ _faltan = max(0, _maxhp - _rec["hp"])
                textbutton ("%s · PV %d/%d (faltan %d) · PM %d/%d" % (nombre_personaje(_pid), _rec["hp"], _maxhp, _faltan, _rec["mp"], _maxmp)):
                    xsize 700 ysize 68 text_size 18
                    background marco_combate_don(700,68,"boton")
                    hover_background marco_combate_don(700,68,"activo")
                    text_color "#f1e5c8" text_insensitive_color "#929ba0"
                    action Return(_pid)
                    sensitive objetivo_recuperacion_disponible(_pid,item,lanzador,magia)
            textbutton "Volver a la mochila" action Return(False)

label mostrar_stats_party(pid):
    call screen stats_companero_panel(pid)
    return

label guardia_check:
    if getattr(store, "gameshark_bypass_locks", False):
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
    # Dormir recupera al grupo y consume exactamente una tanda.
    if current_node == "habitacion_kael":
        $ restaurar_grupo()
        call convivencia_momento(convivencia_contexto_noche(current_node), nocturno=True)
        $ audio_sfx("sleep", .48)
        $ dormir_una_tanda()
        $ renpy.save("auto-1")
        "Descansaste en casa una tanda. La partida se guardó automáticamente."
        return
    if oro < 1:
        "Necesitas 1 moneda para descansar aquí."
        return
    $ _ok = dormir_pagando(False)
    call convivencia_momento(convivencia_contexto_noche(current_node), nocturno=True)
    $ audio_sfx("sleep", .48)
    $ _audio_play("music", AUDIO_MUSIC["rest"], False, .20, .05, .55)
    $ renpy.pause(0.35, hard=False)
    $ dormir_una_tanda()
    $ renpy.save("auto-1")
    "Descansaste una tanda, recuperaste energía y gastaste 1 moneda. La partida se guardó automáticamente."
    $ audio_sync_world()
    return

label reset_flags_diario:
    return

label conversacion_npc(npc):
    if npc == "danques_extenia" or (npc in ("vec_slv_nesel", "vec_slv_irel") and current_node == "slv_boticaria"):
        $ limpiar_reparto()
        $ audio_dialogue_mode(True,npc)
        $ iniciar_conversacion_nodo(npc)
        if npc == "danques_extenia":
            call danques_conversacion
        else:
            call boticaria_elfica_conversacion(npc)
        $ limpiar_reparto()
        $ audio_dialogue_mode(False)
        return
    if npc in LD_NPCS:
        call ladrones_conversacion(npc)
        return
    $ audio_dialogue_mode(True, npc)
    # Si el jugador hace clic en un NPC visible, la conversación ocurre en el nodo actual.
    # Los horarios mueven NPCs entre escenas, pero nunca cambian el fondo a mitad del diálogo.
    $ dialog_node = current_node
    $ iniciar_conversacion_nodo(npc)
    call reaccion_rescate_dorian(npc)

    call ejecutar_conversacion_estandar(npc, "interactuar_npc")
    $ sincronizar_rutas_don()
    if npc == "mira":
        call aprender_combo_kael_mira
    call aprender_combo_freemium(npc)

    $ limpiar_reparto()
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
    elif npc == "guardia_mina_entrada":
        call dialogo_guardia_mina_entrada
    elif npc == "guardia_mina_galeria":
        call dialogo_guardia_mina_galeria
    elif npc in ("grogf", "maura_mina", "brummel", "torkeyn"):
        call dialogo_mineros_refugio(npc)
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
