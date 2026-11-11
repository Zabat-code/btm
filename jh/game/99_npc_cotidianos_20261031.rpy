# A26 vertical slice only. Reuses real placement/guard renderer; no second scheduler.
default npc_cotidianos_estado = {}

init 1946 python:
    import builtins as _nc_bt
    from functools import partial as _nc_partial
    from renpy.revertable import RevertableDict as _nc_RD, RevertableList as _nc_RL
    from npc_cotidianos import CATALOG as NC_CATALOG, normalizar as _nc_normalizar, opciones as _nc_opciones, tomar as _nc_tomar, contexto_variante as _nc_variant_context
    from npc_cotidianos_guion import TITLES as NC_TITULOS, SIZES as NC_SIZES, lineas as _nc_lineas
    def nc_revertible(value):
        if isinstance(value,(_nc_bt.dict,_nc_RD)):return _nc_RD((k,nc_revertible(v)) for k,v in value.items())
        if isinstance(value,(_nc_bt.list,_nc_RL)):return _nc_RL(nc_revertible(v) for v in value)
        return value
    def nc_estado():return _nc_normalizar(getattr(store,'npc_cotidianos_estado',{}))
    def nc_normalizar():store.npc_cotidianos_estado=nc_revertible(nc_estado())
    config.start_callbacks.append(nc_normalizar)
    config.after_load_callbacks.append(nc_normalizar)
    if 'npc_cotidianos_estado' not in BTM_PROGRESO_CAMPOS:
        store.BTM_PROGRESO_CAMPOS=tuple(BTM_PROGRESO_CAMPOS)+('npc_cotidianos_estado',)
        BTM_PROGRESO_TIPOS['npc_cotidianos_estado']='dict'
    def nc_targets():
        if store.combate_actual is not None or asalto_en_curso():return []
        if campana_activa() and CAMPANA_ACCIONES_HISTORIA.get(store.campana_etapa,{}).get(store.current_node):return []
        visible=set(npcs_visibles_nodo(store.current_node))|set(ciudadela_personas_adicionales(store.current_node))
        result=[]
        for pid,(persona,topics) in NC_CATALOG.items():
            if pid not in visible or not campana_disponible(pid,False):continue
            if persona=='base':
                if pid not in VECINOS_ARTE_31 or not renpy.has_image(pid+'1'):continue
                if not npc_visible(pid) or nodo_de_npc(pid)!=store.current_node:continue
            elif not guardias_aplican_nodo(store.current_node) or guardias_variante_31(store.current_node,store.dia,store.bloque)!=persona:continue
            result.append((pid,persona))
        return result
    def nc_target():
        targets=nc_targets()
        return targets[0] if targets else None
    def nc_elegir():
        targets=nc_targets()
        if not targets:return None
        if len(targets)==1:return targets[0]
        chosen=renpy.display_menu([(nc_nombre(t[0]),t) for t in targets]+[(ayuda_idioma('Volver · sin gastar tiempo','Back · no time spent'),False)])
        return chosen if chosen in nc_targets() else None
    def nc_contexto():
        # Presence for Sable is EXACTLY the two selected slots, not reserve/recruitment.
        active=tuple(list(store.party_activa)[:MAX_PARTY_SIZE])
        responsive=tuple(pid for pid in active if pid in ARQUETIPOS and campana_disponible(pid,False) and not store.caidos.get(pid,0))
        completed=[]
        for mid in ('LUM-02','LUM-04','BAL-02','BAL-03','BAL-04'):
            arc=ARCOS_CIUDADES.get(mid)
            if arc and progreso_arco(store.historias_postdemo_estado,mid).get('paso',0)>=len(arc['escenas']):completed.append(mid)
        return {'active_two':active,'responsive':responsive,'completed_stories':tuple(completed)}
    def nc_nombre(pid):
        if pid=='guardia_muralla':return ayuda_idioma(ciudadela_nombre_npc(pid),'Wall guard')
        if pid=='guardia_coliseo_izq':return ayuda_idioma(ciudadela_nombre_npc(pid),'Coliseum guard')
        return nombre_personaje(pid)
    def nc_consumir(target,topic):
        if target not in nc_targets():return None
        state,receipt=_nc_tomar(nc_estado(),target[0],target[1],store.dia,topic,NC_SIZES,_nc_variant_context(topic,nc_contexto()['completed_stories']))
        if receipt is not None:store.npc_cotidianos_estado=nc_revertible(state)
        return receipt
    _nc_prev_acciones=acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        rows=list(_nc_prev_acciones(nodo))
        targets=nc_targets() if nodo==store.current_node else []
        if targets:
            title=nc_nombre(targets[0][0]) if len(targets)==1 else ayuda_idioma('Vecinos presentes','Neighbours here')
            rows.append((title+ayuda_idioma(' · Conversación cotidiana',' · Daily conversation'),'npc_cotidianos_guardias'))
        return rows

label npc_cotidianos_guardias:
    $ renpy.dynamic('_nc_target','_nc_topics','_nc_topic','_nc_receipt','_nc_context','_nc_rows','_nc_voice','_nc_text','_nc_speaker')
    $ _nc_target=nc_elegir()
    if _nc_target is None:
        return
    scene expression NODOS[current_node]['bg']
    $ limpiar_reparto()
    $ iniciar_conversacion_nodo(_nc_target[0])
    $ audio_dialogue_mode(True,_nc_target[0])
    $ _nc_speaker=Character(nc_nombre(_nc_target[0]),callback=_nc_partial(mostrar_interlocutor,_nc_target[0]))
    $ _nc_topics=_nc_opciones(nc_estado(),_nc_target[0],_nc_target[1],dia)
    if not _nc_topics:
        $ renpy.say(_nc_speaker,ayuda_idioma('Por hoy ya te conté lo que tenía. El puesto sigue abierto para lo importante.','That’s all my news for today. The post is still open for important business.'))
    while _nc_topics:
        $ _nc_topic=renpy.display_menu([(ayuda_idioma(*NC_TITULOS[topic]),topic) for topic in _nc_topics]+[(ayuda_idioma('Volver · sin gastar tiempo','Back · no time spent'),False)])
        if _nc_topic is False:
            jump npc_cotidianos_salida
        $ _nc_context=nc_contexto()
        $ _nc_receipt=nc_consumir(_nc_target,_nc_topic)
        if _nc_receipt is None:
            jump npc_cotidianos_salida
        $ _nc_rows=_nc_lineas(_nc_receipt,_nc_context,_preferences.language=='english')
        python:
            if store.sesion_conversacion is not None:store.sesion_conversacion['entrando']=False
            for _nc_voice,_nc_text in _nc_rows:
                renpy.say(_nc_speaker if _nc_voice=='npc' else p if _nc_voice=='p' else None,_nc_text)
        if _nc_target not in nc_targets():
            jump npc_cotidianos_salida
        $ _nc_topics=_nc_opciones(nc_estado(),_nc_target[0],_nc_target[1],dia)
    jump npc_cotidianos_salida

label npc_cotidianos_salida:
    $ limpiar_reparto()
    $ audio_dialogue_mode(False)
    return
