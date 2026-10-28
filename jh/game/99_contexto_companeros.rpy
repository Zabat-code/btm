# Context and rescue dialogue; no gifts, affinity, romance or party mutations.
init 1280 python:
    import json as _ctx_comp_json
    with renpy.file('data/dialogos_rescate_dorian.json') as _ctx_comp_file:
        DIALOGOS_RESCATE_DORIAN=_ctx_comp_json.load(_ctx_comp_file)
    VOCES_CONTEXTO_COMPANEROS={'p':p,'mira':mira,'dorian':dorian,'theron':theron,'wren':wren,'elyra':elyra,'sable':sable}
    for _ctx_clave,_ctx_lineas in DIALOGOS_RESCATE_DORIAN.items():
        for _ctx_linea in _ctx_lineas:
            if len(_ctx_linea)!=3 or _ctx_linea[0] not in tuple(VOCES_CONTEXTO_COMPANEROS)+('_',) or not all(isinstance(s,str) for s in _ctx_linea):
                raise ValueError('Invalid companion-context dialogue: '+_ctx_clave)

    def reaccion_rescate_disponible(npc):
        if npc not in ('mira','dorian','theron','wren','elyra','sable'):
            return False
        if store.combate_actual is not None or asalto_en_curso():return False
        if not store.flags.get('dorian_recuperado') or not campana_vivo('dorian'):
            return False
        if store.flags.get('reaccion_rescate_dorian_'+npc):return False
        # Do not interrupt the existing delicate-work scene or recruit strangers.
        if npc=='mira' and store.current_node=='barrio_refugiados' and not store.flags.get('mira_refugio_delicado_visto'):
            return False
        return npc=='dorian' or campana_disponible(npc)

label dialogos_contexto_companeros(clave):
    $ renpy.dynamic('_ctx_lineas_actuales','_ctx_linea_actual')
    $ _ctx_lineas_actuales=list(DIALOGOS_RESCATE_DORIAN[clave])
    while _ctx_lineas_actuales:
        $ _ctx_linea_actual=_ctx_lineas_actuales.pop(0)
        if _ctx_linea_actual[0]=='_':
            $ renpy.say(None,ayuda_idioma(_ctx_linea_actual[1],_ctx_linea_actual[2]))
        else:
            $ VOCES_CONTEXTO_COMPANEROS[_ctx_linea_actual[0]](ayuda_idioma(_ctx_linea_actual[1],_ctx_linea_actual[2]))
    return

label reaccion_rescate_dorian(npc):
    if not reaccion_rescate_disponible(npc):
        return
    $ flags['reaccion_rescate_dorian_'+npc]=True
    call dialogos_contexto_companeros(npc)
    return

label mira_templo_atencion:
    if current_node != 'templo_refugio':
        return
    call dialogos_contexto_companeros('templo')
    return
