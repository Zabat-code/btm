# Ajustes de combate y disponibilidad tras prueba de Gerardo.
init 180 python:
    def companero_disponible_historia(pid):
        return not (pid == "dorian" and store.flags.get("dorian_perdido") and not store.flags.get("dorian_recuperado"))

    def sincronizar_ausentes():
        for grupo in (store.party_activa, store.party_reserva):
            grupo[:] = [p for p in grupo if companero_disponible_historia(p)]

    _activar_pre_playtest = activar_companero
    def activar_companero(pid):
        if not companero_disponible_historia(pid):
            sincronizar_ausentes()
            renpy.notify("Ese compañero todavía no ha regresado.")
            return False
        return _activar_pre_playtest(pid)

    _agregar_pre_playtest = agregar_companero
    def agregar_companero(pid):
        if not companero_disponible_historia(pid):
            sincronizar_ausentes()
            return False
        return _agregar_pre_playtest(pid)

    _reclutados_pre_playtest = companeros_reclutados
    def companeros_reclutados():
        return {p for p in _reclutados_pre_playtest() if companero_disponible_historia(p)}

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
        if a == "magic" and (not isinstance(c.get("detalle"), dict) or actor.mp < c["detalle"].get("mp", 0)):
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

    def posicion_enemigo_combate(i, b):
        if len(b.enemies) > 3:
            return 85 + i * 140
        return 290 if len(b.enemies) == 1 and getattr(b.enemies[i], "ai_profile", None) == "asalto_guardian" else 160 if len(b.enemies) == 1 and b.enemies[i].img == "troll1" else 120 + i * 185

image bg_coliseo_exterior = Transform("images/bg/bg_coliseo_exterior-v2.png", xysize=(1280,720))
image bg_avenida_comercial = Transform("images/bg/bg_avenida_comercial-v2.png", xysize=(1280,720))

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
