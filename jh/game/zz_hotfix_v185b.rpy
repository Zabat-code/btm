# Hotfix de presentacion para la build web v1.8.5b.
# Corrige cuatro detalles detectados en la demo publicada sin recompilar
# todo el proyecto. Tiene la prioridad init mas alta para envolver las
# funciones de 84_poses_armas_escala, 89_revision_sprites_batalla y
# 59_reacciones_combate.

init 999 python:
    # 1) El arte paso de 1024x1536 a 720x1080; el zoom comun de nodos
    #    (0.40) dejaba los sprites sobre el bg ~30% mas pequenos.
    _base_posicion_npc_nodo = posicion_npc_nodo

    def posicion_npc_nodo(nodo_id, npc_id, indice, total):
        x, escala = _base_posicion_npc_nodo(nodo_id, npc_id, indice, total)
        return x, escala * (1536.0 / 1080.0)

    # 2) Kael: los recortes de poses-v2 y revision-20261017 tienen bboxes
    #    de 1536 px de alto sobre archivos de 1080 px; im.Crop falla y el
    #    sprite no se dibuja. Se usan los planos de 43_arte_retornado.
    _base_sprite_pose_combate = sprite_pose_combate
    _KAEL_PLANOS = {
        "base": "images/sprites/combate/kael-v1.webp",
        "ataque": "images/sprites/combate/kael-ataque-v1.webp",
        "defensa": "images/sprites/combate/kael-defensa-v1.webp",
        "dano": "images/sprites/combate/kael-dano-v1.webp",
    }

    def sprite_pose_combate(actor):
        if getattr(actor, "pid", None) == "prota" and not getattr(actor, "es_enemigo", False):
            pose = getattr(actor, "pose_arte", None) or ("defensa" if getattr(actor, "defendiendo", False) else "base")
            return _KAEL_PLANOS.get(pose, _KAEL_PLANOS["base"])
        return _base_sprite_pose_combate(actor)

    _base_imagen_combate = imagen_combate

    def imagen_combate(img, ancho, alto):
        if isinstance(img, str) and img in _KAEL_PLANOS.values():
            escala = min(float(ancho) / 720.0, float(alto) / 1080.0)
            return Transform(img, xalign=0.5, yalign=1.0, zoom=escala)
        return _base_imagen_combate(img, ancho, alto)

    # 3) Retirada del grupo al ganar: antes era un salto unico de xpos
    #    (-320) con pausa de 0.22 s. Se anima xoffset de +320 a -1500 con
    #    suavizado y se alarga la pausa para que se vea el recorrido.
    _base_animar_reaccion = animar_reaccion

    def animar_reaccion(trans, st, at, objetivo):
        batalla = getattr(store, "combate_actual", None)
        if (batalla is not None
                and getattr(batalla, "_victoria_anim", False)
                and objetivo in getattr(batalla, "heroes", [])):
            ahora = renpy.display.core.get_time()
            inicio = getattr(batalla, "_victoria_inicio", None)
            if inicio is None:
                inicio = ahora
                batalla._victoria_inicio = ahora
            progreso = min(1.0, max(0.0, (ahora - inicio) / 0.9))
            suave = progreso * progreso * (3.0 - 2.0 * progreso)
            trans.xoffset = 320.0 * (1.0 - suave) - 1500.0 * suave
            return 0.016
        return _base_animar_reaccion(trans, st, at, objetivo)

    def _victoria_get(self):
        return self.__dict__.get("_victoria_val", False)

    def _victoria_set(self, valor):
        self.__dict__["_victoria_val"] = bool(valor)
        if valor:
            self.__dict__["_victoria_inicio"] = None
            renpy.restart_interaction()
            renpy.pause(1.0, hard=True)

    BattleState._victoria_anim = property(_victoria_get, _victoria_set)
