# Ajustes de combate y disponibilidad tras prueba de Gerardo.
init 180 python:
    _companero_disponible_historia_base = globals().get("companero_disponible_historia", lambda pid: True)
    def companero_disponible_historia(pid):
        if "personaje_muerte_definitiva" in globals() and personaje_muerte_definitiva(pid):
            return False
        if not _companero_disponible_historia_base(pid):
            return False
        return not (pid == "dorian" and store.flags.get("dorian_perdido") and not store.flags.get("dorian_recuperado"))

    def sincronizar_ausentes():
        for grupo in (store.party_activa, store.party_reserva):
            grupo[:] = [p for p in grupo if companero_disponible_historia(p)]

    _activar_pre_playtest = globals().get("activar_companero")
    def activar_companero(pid):
        if not companero_disponible_historia(pid):
            sincronizar_ausentes()
            renpy.notify("Ese compañero todavía no ha regresado.")
            return False
        if _activar_pre_playtest is None:
            return False
        return _activar_pre_playtest(pid)

    _agregar_pre_playtest = globals().get("agregar_companero")
    def agregar_companero(pid):
        # Reclutar es precisamente lo que aún no ha ocurrido: la puerta no puede
        # exigir que el personaje ya esté en el grupo. Solo impide sumar a quien
        # está muerto o perdido; el resto de filtros (retenido, caído) siguen en
        # sus propias capas y `sincronizar_ausentes` conserva la limpieza.
        if "personaje_muerte_definitiva" in globals() and personaje_muerte_definitiva(pid):
            return False
        if pid == "dorian" and store.flags.get("dorian_perdido") and not store.flags.get("dorian_recuperado"):
            return False
        if _agregar_pre_playtest is None:
            return False
        return _agregar_pre_playtest(pid)

    _reclutados_pre_playtest = globals().get("companeros_reclutados")
    def companeros_reclutados():
        base = _reclutados_pre_playtest() if _reclutados_pre_playtest is not None else set()
        return {p for p in base if companero_disponible_historia(p)}

    def mantener_ausentes():
        if hasattr(store, "party_activa") and hasattr(store, "flags"):
            sincronizar_ausentes()
    config.interact_callbacks.append(mantener_ausentes)

    def alternar_auto_combate():
        b = store.combate_actual
        if b:
            b.auto = not getattr(b, "auto", False)
            renpy.restart_interaction()

    def recordar_comando(actor, accion, objetivo=None, detalle=None):
        actor.ultimo_comando = {"accion": accion, "objetivo": objetivo, "detalle": detalle}

    def comando_auto(actor):
        c = getattr(actor, "ultimo_comando", {"accion":"atacar"})
        a = c["accion"]
        if a == "magic" and (not repertorio_usable(actor, c.get("detalle")) or not repertorio_objetivos(actor, c["detalle"])):
            recordar_comando(actor, "atacar")
            return "atacar"
        if a == "objeto" and store.inventario.get(c.get("detalle"), 0) <= 0:
            recordar_comando(actor, "atacar")
            return "atacar"
        if a == "combo" and not combos_disponibles(actor):
            recordar_comando(actor, "atacar")
            return "atacar"
        return a if a in ("atacar", "magic", "defender", "objeto", "combo") else "atacar"

    def elegir_objetivo_combate(actor, objetivos, pantalla):
        if not objetivos:
            return None
        if getattr(store.combate_actual, "auto", False):
            previo = getattr(actor, "ultimo_comando", {}).get("objetivo")
            return previo if previo in objetivos else objetivos[0]
        resultado = renpy.call_screen(pantalla, **({"enemigos":objetivos} if pantalla == "battle_target" else {"aliados":objetivos}))
        return resultado if any(resultado is o for o in objetivos) else None

    def item_combate_valido(item):
        return isinstance(item, str) and (item in ("pocion", "eter", "antidoto", "bateria") or item in ["runa_" + e for e in ("fuego","agua","tierra","aire","luz","sombra")])

    def posiciones_formacion_combate(cantidad, espejo=False):
        # Primero el centro; despues la retaguardia; tercero el frente.
        # Contamos tambien a los caidos para que los supervivientes no se muevan.
        if cantidad <= 0:
            return ()
        if cantidad > 3:
            puestos = tuple(85 + i * 140 for i in range(cantidad))
        else:
            puestos = (320, 120, 520)[:cantidad]
        return tuple(config.screen_width - x for x in puestos) if espejo else puestos

    def posicion_enemigo_combate(i, b):
        puestos = posiciones_formacion_combate(len(b.enemies))
        if len(b.enemies) <= 3:
            # El jefe recibe el centro sin cambiar la lista ni sus turnos.
            orden = sorted(range(len(b.enemies)), key=lambda j: (not b.enemies[j].es_jefe, j))
            centro=puestos[orden.index(i)]
            if b.enemies[i].img=='dragontino_militar1':
                centro=max(140,centro)
            return centro
        return puestos[i]

    def posicion_heroe_combate(i, b):
        return posiciones_formacion_combate(len(b.heroes), espejo=True)[i]

    def tamano_enemigo_combate(e, b):
        # Author: Dragontino Militar has Kael's standing battle height.
        # Uniform fit and sufficient width avoid making wings cap its height.
        if e.img == 'dragontino_militar1' or getattr(e,'db_id',None)=='dragontino_militar':
            return 330,315
        # Humanoids use the standing character scale, not a narrow monster box.
        if enemigo_humano(e):
            return 420, (320 if e.es_jefe else 315)
        atras = asalto_protegido(e)
        guardian = getattr(e, "ai_profile", None) == "asalto_guardian"
        ancho = 440 if len(b.enemies) == 1 and guardian else 150 if atras else 180
        alto = (265 if guardian else 240 if atras else 260 if getattr(e, "asalto_jefe", False)
                else 320 if e.es_jefe else 315 if enemigo_humano(e) else 230)
        return ancho, alto

    _perfiles_enemigos_combate = {}
    def perfil_enemigo_combate(i, b):
        e = b.enemies[i]
        ancho, alto = tamano_enemigo_combate(e, b)
        centro = posicion_enemigo_combate(i, b)
        solo = len(b.enemies) == 1
        clave = (e.img, ancho, alto, e.es_jefe, solo, centro)
        if clave not in _perfiles_enemigos_combate:
            imagen = imagen_combate(e.img, ancho, alto)
            w, h = renpy.render(imagen, config.screen_width, config.screen_height, 0, 0).get_size()
            escala = 1.0
            if e.es_jefe and not enemigo_humano(e) and w and h:
                disponible = max(136, 2 * min(centro - 12, config.screen_width / 2.0 - 12 - centro))
                escala = min(1.65 if solo else 1.45,
                             min(600 if solo else 270, disponible) / float(w),
                             (460 if solo else 360) / float(h))
            # Tamaño explícito: la pantalla no hereda el zoom del rival anterior
            # cuando cambia la imagen del mismo puesto entre dos encuentros.
            imagen = Transform(imagen, xysize=(int(round(w * escala)), int(round(h * escala))), fit="contain", zoom=1.0)
            _perfiles_enemigos_combate[clave] = imagen, w * escala, h * escala
        return _perfiles_enemigos_combate[clave]

    def posicion_ficha_enemigo_combate(i, b):
        # La ficha comparte el centro del sprite, también para los jefes.
        return posicion_enemigo_combate(i, b)

    def zona_objetivo_enemigo_combate(i, b):
        centro = posicion_enemigo_combate(i, b)
        if b.enemies[i].img:
            imagen, ancho, alto = perfil_enemigo_combate(i, b)
            pie = 510 if asalto_protegido(b.enemies[i]) else 540
            return int(centro - ancho / 2) - 3, int(pie - alto) - 3, int(ancho) + 6, int(alto) + 6
        return centro - 85, 210, 170, 325

image bg_coliseo_exterior = Transform("images/bg/bg_coliseo_exterior-v2.webp", xysize=(1280,720))
image bg_avenida_comercial = Transform("images/bg/bg_avenida_comercial-v2.webp", xysize=(1280,720))

init 185 python:
    NODOS["entrada_coliseo"]["bg"] = "bg_coliseo_exterior"
    NODOS["distrito_artesanal"]["bg"] = "bg_avenida_comercial"
    # La figura central de la recepción es Elyra, no una capitana de otra región.
    NODOS["puertas_ciudadela"]["npcs"] = ["guardia_puerta", "elyra", "pregonero_puerta"]
    NODOS_POR_NPC.pop("guardia_puerta_sur", None)
    _nodo_npc_pre_playtest = nodo_de_npc
    def nodo_de_npc(npc):
        if npc == "elyra" and store.flags.get("llegada_ciudadela"):
            return "puertas_ciudadela" if store.bloque != "noche" else "muralla"
        return _nodo_npc_pre_playtest(npc)
