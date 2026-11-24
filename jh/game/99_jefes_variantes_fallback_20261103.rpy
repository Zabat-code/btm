# Registro opcional de poses reales de jefes. No crea poses ni modifica sprites.
init 1330 python:
    BTM_BOSS_VARIANT_CANDIDATES = {
        "destigio1": "images/enemigos/variantes_jefes/destigio1_{pose}.webp",
        "destigio_asalto": "images/enemigos/variantes_jefes/destigio_asalto_{pose}.webp",
        "karmilla1": "images/enemigos/variantes_jefes/karmilla1_{pose}.webp",
        "karmilla_alterada": "images/enemigos/variantes_jefes/karmilla_alterada_{pose}.webp",
        "morwena1": "images/enemigos/variantes_jefes/morwena1_{pose}.webp",
        "troll1": "images/enemigos/variantes_jefes/troll1_{pose}.webp",
        "lothar1": "images/enemigos/variantes_jefes/lothar1_{pose}.webp",
        "asalto_dragon": "images/enemigos/variantes_jefes/asalto_dragon_{pose}.webp",
        "lucyfer-fase3": "images/enemigos/variantes_jefes/lucyfer-fase3_{pose}.webp",
    }

    def btm_jefe_variante(actor, pose):
        if not getattr(actor, "es_jefe", False):
            return None
        template = BTM_BOSS_VARIANT_CANDIDATES.get(getattr(actor, "img", None))
        if not template:
            return None
        path = template.format(pose=pose)
        return path if renpy.loadable(path) else None

    _btm_perfil_jefe_previous = perfil_enemigo_combate
    def perfil_enemigo_combate(i, b):
        actor = b.enemies[i]
        variant = btm_jefe_variante(actor, getattr(actor, "btm_fx_pose", "idle"))
        if not variant:
            return _btm_perfil_jefe_previous(i, b)
        original = actor.img
        try:
            actor.img = variant
            return _btm_perfil_jefe_previous(i, b)
        finally:
            actor.img = original
