# Presentación ligera y reversible para combate. No altera daño, estados ni CTB.
init 1325 python:
    from btm_combat_pictorico import element_color as _btm_element_color
    from btm_combat_pictorico import state_color as _btm_state_color
    from btm_combat_pictorico import rgba as _btm_rgba
    from btm_combat_pictorico import event_alpha as _btm_event_alpha

    def btm_fx_habilitado():
        # Reuses the existing accessibility/pace control: instant animations
        # also suppress transient flashes, while state tints remain static.
        return getattr(persistent, "ritmo_rituales", "completa") != "instantanea"

    def btm_fx_marcar(actor, accion="impacto", elemento=None, duracion=.32):
        if actor is None:
            return
        actor.btm_fx_evento = {
            "accion": accion,
            "elemento": elemento or getattr(actor, "elemento", "fisico") or "fisico",
            "inicio": renpy.display.core.get_time(),
            "duracion": duracion,
        }
        renpy.restart_interaction()

    def btm_fx_evento_actor(actor):
        evento = getattr(actor, "btm_fx_evento", None)
        if not evento:
            return None
        edad = renpy.display.core.get_time() - evento.get("inicio", 0)
        if edad >= evento.get("duracion", .32):
            actor.btm_fx_evento = None
            return None
        return evento, edad

    # This is the final wrapper in the load order. It observes the real result
    # after all existing boss/assault/reaction wrappers, without changing it.
    _btm_fx_receive_previous = Combatiente.recibir_dano
    def _btm_fx_receive(self, dano, atacante=None):
        real = _btm_fx_receive_previous(self, dano, atacante)
        if real > 0:
            elemento = getattr(atacante, "elemento", None) or "fisico"
            btm_fx_marcar(self, "daño", elemento, .34)
        return real
    Combatiente.recibir_dano = _btm_fx_receive

    _btm_fx_calcular_previous = calcular_dano
    def calcular_dano(atacante, defensor):
        btm_fx_marcar(atacante, "ataque", getattr(atacante, "elemento", None) or "fisico", .22)
        return _btm_fx_calcular_previous(atacante, defensor)

    _btm_fx_magic_previous = ejecutar_magia
    def ejecutar_magia(actor, magia, objetivo=None):
        if isinstance(magia, dict):
            tipo = magia.get("tipo", "magia")
            elemento = magia.get("elemento") or ("cura" if tipo in ("cura", "cura_grupo") else "apoyo")
            btm_fx_marcar(actor, tipo, elemento, .42)
        return _btm_fx_magic_previous(actor, magia, objetivo)

    _btm_fx_turn_previous = consumir_turno
    def consumir_turno(actor, accion):
        if accion == "defender":
            btm_fx_marcar(actor, "defensa", "apoyo", .34)
        return _btm_fx_turn_previous(actor, accion)

    def btm_fx_limpiar(batalla=None):
        if batalla:
            for actor in batalla.heroes + batalla.enemies:
                actor.btm_fx_evento = None

    def btm_fx_estado_color(actor):
        return _btm_state_color(getattr(actor, "estados", {}))

    if "btm_combate_pictorico_fx" not in config.overlay_screens:
        config.overlay_screens.append("btm_combate_pictorico_fx")

    def btm_fx_limpiar_carga():
        if store.combate_actual:
            btm_fx_limpiar(store.combate_actual)
    config.after_load_callbacks.append(btm_fx_limpiar_carga)

screen btm_combate_pictorico_fx():
    zorder 76
    $ _b = store.combate_actual
    if _b and _b.fase == "fight" and renpy.get_screen("battle_hud"):
        $ _btm_fx_actors = list(_b.heroes) + list(_b.enemies)
        for _actor in _btm_fx_actors:
            $ _idx = _b.heroes.index(_actor) if _actor in _b.heroes else _b.enemies.index(_actor)
            $ _x = posicion_heroe_combate(_idx, _b) if _actor in _b.heroes else posicion_enemigo_combate(_idx, _b)
            $ _y = 540 if _actor in _b.heroes else (510 if asalto_protegido(_actor) else 540)
            $ _state_color = btm_fx_estado_color(_actor)
            if _state_color and _actor.vivo:
                add Transform(Solid(_btm_rgba(_state_color, 54)), alpha=.75) xpos _x-48 ypos _y-10 xsize 96 ysize 12
            $ _event = btm_fx_evento_actor(_actor)
            if _event and btm_fx_habilitado():
                $ _data, _age = _event
                $ _alpha = _btm_event_alpha(_age, _data.get("duracion", .32), False)
                if _alpha:
                    add Transform(Solid(_btm_rgba(_btm_element_color(_data.get("elemento")), _alpha)), alpha=.72) xpos _x-54 ypos _y-86 xsize 108 ysize 76
                    timer .06 action Function(renpy.restart_interaction)
