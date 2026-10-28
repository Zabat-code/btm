# Variantes de equipo a partir de los sprites de combate originales.
# La selección usa el arma del combatiente, no el arma global del protagonista.
init 250 python:
    SPRITES_COMBATE_ARMAS = {}
    for _pid_arma, _nombre_arma in (("prota", "kael"), ("sable", "sable")):
        for _tipo_arma in ("punzante", "mazas", "impacto", "proyectil", "manolimpia"):
            _ruta_arma = "images/sprites/combate/armas/%s-%s-base-v1.png" % (_nombre_arma, _tipo_arma)
            if _pid_arma == "sable" and _tipo_arma == "proyectil":
                _ruta_arma = "images/sprites/combate/armas/sable-proyectil-base-v2.png"
            if renpy.loadable(_ruta_arma):
                _alias_arma = "combate_%s_%s" % (_pid_arma, _tipo_arma)
                renpy.image(_alias_arma, _ruta_arma)
                SPRITES_COMBATE_ARMAS[(_pid_arma, _tipo_arma)] = _alias_arma

    _sprite_pose_sin_variantes_armas = sprite_pose_combate
    def sprite_pose_combate(combatiente):
        # Sable rival conserva la espada prestada de su duelo narrativo.
        if not combatiente.es_enemigo:
            tipo = ARMAS_MAPEADAS.get(combatiente.arma, combatiente.arma)
            variante = SPRITES_COMBATE_ARMAS.get((combatiente.pid, tipo))
            if variante:
                # Esta tanda es de poses base; mantener el equipo correcto en
                # ataque, defensa y daño, sin mostrar otra vez la espada.
                return variante
        return _sprite_pose_sin_variantes_armas(combatiente)
