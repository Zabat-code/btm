# Sprite bindings and the author's narrow +20% arena ATK adjustment.
init 1205 python:
    ARENA_ARTE_20261027 = {
        'arena_novato':'arena_aspirante_arte27',
        'arena_dupla':'arena_guardian_arte27',
        'arena_veterano':'arena_veterano_arte27',
        'arena_guerrero':'arena_guerrero_arte27',
    }
    for _arena_id,_arena_alias in ARENA_ARTE_20261027.items():
        renpy.image(_arena_alias,'images/sprites/revision-coliseo-20261027/'+_arena_id+'.webp')
        ENEMIGOS_DB[_arena_id]['sprite'] = _arena_alias
    renpy.image('irene1','images/sprites/revision-coliseo-20261027/irene1.webp')
    # Automatic image discovery also sees the basename "irene". The legacy
    # dialogue resolver uses non-exact has_image and could mistake that base
    # image for "irene neutral". Keep Irene on her existing single-image tag.
    _arena_imagen_npc_antes27 = imagen_interlocutor
    def imagen_interlocutor(pid):
        if pid == 'irene':
            return 'irene1'
        return _arena_imagen_npc_antes27(pid)


    def normalizar_rival_arena_arte27(actor):
        eid = getattr(actor,'db_id',None)
        if eid in ARENA_ARTE_20261027:
            actor.img = ARENA_ARTE_20261027[eid]
        # Exact IDs: do not buff all warrior jobs or patrols derived from veterans.
        if eid in ('arena_veterano','arena_guerrero') and not getattr(actor,'arena_ataque_revision27',False):
            actor.arena_ataque_base27 = actor.atk
            actor.atk = max(1,(actor.atk*120+50)//100)
            actor.arena_ataque_revision27 = True
        return actor

    _arena_crear_antes27 = crear_enemigo_db
    def crear_enemigo_db(eid,nivel_objetivo=None):
        return normalizar_rival_arena_arte27(_arena_crear_antes27(eid,nivel_objetivo))

    def normalizar_arena_cargada27():
        b = getattr(store,'combate_actual',None)
        if b:
            for e in b.enemies:
                normalizar_rival_arena_arte27(e)
    config.after_load_callbacks.append(normalizar_arena_cargada27)
