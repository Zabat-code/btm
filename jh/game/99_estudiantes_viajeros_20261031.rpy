# A10 additive student itinerary; existing sprites, camera and trades unchanged.
default estudiantes_viajeros_estado = {}

init 1910 python:
    import builtins as _via_bt
    from renpy.revertable import RevertableDict, RevertableList
    from estudiantes_viajeros import normalizar as _via_normalizar, ubicacion as _via_ubicacion
    from estudiantes_viajeros import evento as _via_evento, transicion as _via_transicion
    from estudiantes_guion import lineas as _via_lineas
    from estudiantes_viajeros import reparto_visible as _via_reparto
    _via_cache={'hide_students':False}
    VIA_PERSONAS=('perrin','lia')
    VIA_TITULOS={
        'preparar':('Perrin y Lía · Preparar el viaje','Perrin and Lía · Planning the trip'),
        'playa':('Perrin y Lía · Una página en la playa','Perrin and Lía · A page by the sea'),
        'salidas':('Perrin y Lía · Dos pasajes distintos','Perrin and Lía · Different destinations'),
        'perrin_lum':('Perrin · La otra mitad del cuaderno','Perrin · The other half of the notebook'),
        'lia_ext':('Lía · Noticias del viaje','Lía · News from the journey')}
    def viajeros_revertible(value):
        if isinstance(value,(_via_bt.dict,RevertableDict)):
            return RevertableDict((k,viajeros_revertible(v)) for k,v in value.items())
        if isinstance(value,(_via_bt.list,RevertableList)):return RevertableList(viajeros_revertible(v) for v in value)
        return value
    def viajeros_estado():
        count=getattr(store,'perrin_lia_encuentros',0)
        if not store.estudiantes_viajeros_estado and getattr(store,'perrin_lia_separados',False):count=max(3,count)
        return _via_normalizar(store.estudiantes_viajeros_estado,count)
    def viajeros_guardar():
        store.estudiantes_viajeros_estado=viajeros_revertible(viajeros_estado())
    config.start_callbacks.append(viajeros_guardar)
    config.after_load_callbacks.append(viajeros_guardar)
    if 'estudiantes_viajeros_estado' not in BTM_PROGRESO_CAMPOS:
        store.BTM_PROGRESO_CAMPOS=tuple(BTM_PROGRESO_CAMPOS)+('estudiantes_viajeros_estado',)
        BTM_PROGRESO_TIPOS['estudiantes_viajeros_estado']='dict'
    def viajeros_habilitados():
        return bool((store.flags.get('llegada_ciudadela') or campana_activa()) and not viajeros_estado().get('legacy_reunited'))
    def viajeros_vivos():
        return tuple(pid for pid in VIA_PERSONAS if campana_disponible(pid,reclutado=False))
    def viajeros_pausa(nodo=None):
        nodo=nodo or store.current_node
        return bool(store.combate_actual is not None or asalto_en_curso() or (campana_activa() and CAMPANA_ACCIONES_HISTORIA.get(store.campana_etapa,{}).get(nodo)))
    def viajeros_evento(nodo=None):
        nodo=nodo or store.current_node
        if not viajeros_habilitados() or nodo!=store.current_node:return None
        return _via_evento(viajeros_estado(),nodo,store.dia,store.bloque,viajeros_vivos(),viajeros_pausa(nodo))
    _via_nodo_anterior=nodo_de_npc
    def nodo_de_npc(pid):
        if pid not in VIA_PERSONAS or not viajeros_habilitados():return _via_nodo_anterior(pid)
        if _via_cache['hide_students'] or pid not in viajeros_vivos() or viajeros_pausa():return None
        return _via_ubicacion(viajeros_estado(),pid,store.dia,store.bloque)
    _via_visible_anterior=npc_visible
    def npc_visible(pid):
        if pid in VIA_PERSONAS and viajeros_habilitados():
            return bool(pid in viajeros_vivos() and nodo_de_npc(pid) and _via_visible_anterior(pid))
        return _via_visible_anterior(pid)
    _via_lista_anterior=npcs_visibles_nodo
    def npcs_visibles_nodo(nodo):
        if not viajeros_habilitados():return list(_via_lista_anterior(nodo))
        previous=_via_cache['hide_students'];_via_cache['hide_students']=True
        try:people=list(_via_lista_anterior(nodo))
        finally:_via_cache['hide_students']=previous
        present=[pid for pid in VIA_PERSONAS if npc_visible(pid) and nodo_de_npc(pid)==nodo]
        # A crowded world view keeps its staff/quest actors. The story action
        # turns to the complete pair in its own properly composed conversation.
        return _via_reparto(people,present)
    _via_acciones_anteriores=acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones=list(_via_acciones_anteriores(nodo));event=viajeros_evento(nodo)
        if event:acciones.append((ayuda_idioma(*VIA_TITULOS[event]),'estudiantes_viajeros'))
        return acciones
    def viajeros_gestiona(pid):
        return bool(pid in VIA_PERSONAS and viajeros_habilitados() and not viajeros_pausa() and npc_visible(pid) and nodo_de_npc(pid)==store.current_node)
    def viajeros_confirmar(event):
        if not event or viajeros_evento()!=event:return False
        old=viajeros_estado();new=_via_transicion(old,event,store.current_node,store.dia,store.bloque,viajeros_vivos(),viajeros_pausa())
        if new==old:return False
        store.estudiantes_viajeros_estado=viajeros_revertible(new)
        store.perrin_lia_encuentros=max(store.perrin_lia_encuentros,new['stage'])
        if new['stage']>=3:store.perrin_lia_separados=True
        agregar_diario(ayuda_idioma(*VIA_TITULOS[event]))
        return True
    config.label_overrides['perrin_lia_encuentro']='estudiantes_viajeros'

label estudiantes_viajeros:
    $ renpy.dynamic('_via_actual','_via_textos','_via_actores')
    $ _via_actual=viajeros_evento()
    if _via_actual is None:
        return
    $ _via_textos=_via_lineas(_via_actual,viajeros_estado()['seen'],_preferences.language=='english')
    $ _via_actores=tuple(pid for pid in VIA_PERSONAS if any(voz==pid for voz,texto in _via_textos))
    scene expression NODOS[current_node]['bg']
    $ limpiar_reparto()
    $ audio_dialogue_mode(True,_via_actores[0])
    $ social_preparar_puesta({'actors':_via_actores})
    call historias_lineas(_via_textos)
    $ limpiar_reparto()
    $ social_limpiar_puesta()
    $ audio_dialogue_mode(False)
    $ viajeros_confirmar(_via_actual)
    return

label estudiantes_viajeros_visita(npc):
    if not viajeros_gestiona(npc):
        return
    $ renpy.dynamic('_via_opcion','_via_opciones','_via_repeticion')
    $ _via_opciones=[]
    if viajeros_evento():
        $ _via_opciones.append((ayuda_idioma('Continuar la conversación del viaje','Continue their travel story'),'historia'))
    $ _via_opciones.append((ayuda_idioma('Conversar un rato','Talk for a while'),'charla'))
    $ _via_opciones.append((ayuda_idioma('Revisar los intercambios habituales','Browse the usual trades'),'trueque'))
    $ registrar_menu_conversacion()
    $ _via_opcion=renpy.display_menu(_via_opciones+[(ayuda_idioma('Despedirse','Say goodbye'),'salir')])
    if _via_opcion=='salir':
        $ despedir_conversacion()
    elif _via_opcion=='historia':
        call estudiantes_viajeros
    elif _via_opcion=='trueque':
        if npc=='perrin':
            call trueques_perrin
        else:
            call trueques_lia
    elif _via_opcion=='charla':
        $ _via_repeticion=_via_lineas('repeat',english=_preferences.language=='english',pid=npc)
        call historias_lineas(_via_repeticion)
    return
