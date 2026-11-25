# Correcciones de anatomía y guardias versionadas; originales conservados.
init 999 python:
    import json as _revision_json
    REVISION_SPRITES_BATALLA = _revision_json.loads(renpy.file("images/sprites/combate/revision-20261017/bindings.json").read())
    for _alias_revision, _datos_revision in REVISION_SPRITES_BATALLA.items():
        renpy.image(_alias_revision, _datos_revision["file"])

    _revision_imagen_anterior = imagen_combate
    def imagen_combate(img, ancho, alto):
        if isinstance(img, str) and img in REVISION_SPRITES_BATALLA:
            datos = REVISION_SPRITES_BATALLA[img]
            x0, y0, x1, y1 = datos["bbox"]
            w, h = x1-x0, y1-y0
            # Recorte alfa y zoom uniforme: no estirar anatomía ni reservar márgenes vacíos.
            if w > 0 and h > 0 and datos.get("body"):
                escala = min(float(ancho)/w, float(alto)/h, 315.0/datos["body"])
                return Transform(im.Crop(datos["file"], (x0,y0,w,h)), zoom=escala)
            return Transform(datos["file"])
        return _revision_imagen_anterior(img, ancho, alto)

    _revision_pose_anterior = sprite_pose_combate
    def sprite_pose_combate(actor):
        # Los rituales y combos dibujan sus propios actores; no duplicarlos.
        if actor.es_enemigo or store.ritual_actor_activo is actor or actor in store.combo_actores_activos:
            return _revision_pose_anterior(actor)
        pose = getattr(actor,"pose_arte",None) or ("defensa" if actor.defendiendo else "base")
        familia = ARMAS_MAPEADAS.get(actor.arma,actor.arma)
        if actor.pid == "prota":
            candidato = "kael_arma_%s_%s" % (familia,pose)
        elif actor.pid == "sable" and familia != "corte":
            candidato = "combate_sable_%s_%s" % (familia,pose)
        else:
            candidato = "combate_%s_%s" % (actor.pid,pose)
        if candidato in REVISION_SPRITES_BATALLA:
            return candidato
        return _revision_pose_anterior(actor)
