# Optional A12 pauses. Festival draft is NOT a completed/located festival.
default pausas_viaje_estado = {}

init 1930 python:
    import builtins as _pv_bt
    from renpy.revertable import RevertableDict as _pv_RD, RevertableList as _pv_RL
    from pausas_viaje import normalizar as _pv_normalizar, ofertas as _pv_ofertas, participantes as _pv_participantes
    from pausas_viaje import registrar_playa as _pv_playa, elegir_borrador as _pv_borrador, pagar_tanda as _pv_pagar
    from pausas_guion import lineas as _pv_lineas, DRAFT_IDEAS as PAUSAS_IDEAS
    def pausas_revertible(value):
        if isinstance(value,(_pv_bt.dict,_pv_RD)):return _pv_RD((k,pausas_revertible(v)) for k,v in value.items())
        if isinstance(value,(_pv_bt.list,_pv_RL)):return _pv_RL(pausas_revertible(v) for v in value)
        return value
    def pausas_estado():return _pv_normalizar(getattr(store,'pausas_viaje_estado',{}))
    def pausas_normalizar_guardada():store.pausas_viaje_estado=pausas_revertible(pausas_estado())
    config.start_callbacks.append(pausas_normalizar_guardada)
    config.after_load_callbacks.append(pausas_normalizar_guardada)
    if 'pausas_viaje_estado' not in BTM_PROGRESO_CAMPOS:
        store.BTM_PROGRESO_CAMPOS=tuple(BTM_PROGRESO_CAMPOS)+('pausas_viaje_estado',)
        BTM_PROGRESO_TIPOS['pausas_viaje_estado']='dict'
    def pausas_personas():
        # Selected travelling companions only: never summon reserves or Ralf.
        return _pv_participantes(tuple(pid for pid in store.party_activa if campana_disponible(pid)))
    def pausas_contexto():
        return (store.current_node,store.dia,store.bloque,store.campana_etapa,bool(store.flags.get('sanadores_liberados') and store.flags.get('morwena_derrotada')),pausas_personas(),bool(store.combate_actual is not None or asalto_en_curso() or CAMPANA_ACCIONES_HISTORIA.get(store.campana_etapa,{}).get(store.current_node)))
    def pausas_eventos():
        if len(store.party_activa)>MAX_PARTY_SIZE:return ()
        return _pv_ofertas(pausas_estado(),*pausas_contexto())
    def pausas_ralf_status():
        known=bool('wren_casa' in store.campana_escenas or store.arc_stage.get('wren',0)>=2)
        if not known:return 'unknown'
        return 'dead' if store.flags.get('ralf_vivo') is False or not campana_vivo('ralf') else 'alive'
    def pausas_anotar_playa():
        if 'playa' not in pausas_eventos():return False
        state,changed=_pv_playa(pausas_estado(),*pausas_contexto())
        if changed:store.pausas_viaje_estado=pausas_revertible(state)
        return changed
    def pausas_pagar_playa():
        state,changed=_pv_pagar(pausas_estado())
        if not changed:return False
        store.pausas_viaje_estado=pausas_revertible(state)
        avanzar_bloque()
        agregar_diario(ayuda_idioma('Compartimos una tarde en la playa de Ballenar. Los plazos de la historia continuaron; no hubo premio, viaje ni cura.','We shared an afternoon on Ballenar’s beach. Story deadlines kept running; no reward, journey or cure was granted.'))
        return True
    def pausas_elegir_idea(idea):
        if 'preparativos' not in pausas_eventos():return False
        state,changed=_pv_borrador(pausas_estado(),idea,*pausas_contexto())
        if changed:
            store.pausas_viaje_estado=pausas_revertible(state)
            agregar_diario(ayuda_idioma('Borrador para la celebración de la aldea de Wren · ','Draft for a celebration in Wren’s village · ')+ayuda_idioma(*PAUSAS_IDEAS[idea])+ayuda_idioma(' Sin convocatoria, fecha o recinto definitivos. No es un festival ya celebrado.',' No final invitation, date or venue. This is not a festival that has already happened.'))
        return changed
    _pv_acciones_anteriores=acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        rows=list(_pv_acciones_anteriores(nodo))
        if nodo==store.current_node:
            for event in pausas_eventos():
                title=ayuda_idioma('Compartir una tarde en la playa','Share an afternoon on the beach') if event=='playa' else ayuda_idioma('Wren · Borrador de una celebración','Wren · Drafting a celebration')
                rows.append((title,'pausas_viaje'))
        return rows

label pausas_conversar(event,people,idea=None,repeat=False):
    $ renpy.dynamic('_pv_rows','_pv_actors')
    $ _pv_rows=_pv_lineas(event,people,_preferences.language=='english',pausas_ralf_status(),bool(flags.get('ralf_salida_elegida')),repeat,idea)
    $ _pv_actors=tuple(pid for pid in people if any(voice==pid for voice,text in _pv_rows))
    scene expression NODOS[current_node]['bg']
    $ limpiar_reparto()
    $ audio_dialogue_mode(True,_pv_actors[0] if _pv_actors else None)
    $ social_preparar_puesta({'actors':_pv_actors})
    call historias_lineas(_pv_rows)
    $ limpiar_reparto()
    $ social_limpiar_puesta()
    $ audio_dialogue_mode(False)
    return

label pausas_viaje:
    $ renpy.dynamic('_pv_events','_pv_event','_pv_people','_pv_choice','_pv_changed','_pv_repeat')
    $ _pv_events=pausas_eventos()
    if not _pv_events:
        return
    $ _pv_event=_pv_events[0]
    $ _pv_people=pausas_personas()
    if _pv_event=='playa':
        $ _pv_choice=renpy.display_menu([(ayuda_idioma('Quedarnos · una tanda; los plazos siguen avanzando','Stay · one time slot; deadlines keep running'),'si'),(ayuda_idioma('Seguir el camino sin gastar tiempo','Keep moving without spending time'),'no')])
        if _pv_choice!='si':
            return
        $ _pv_changed=pausas_anotar_playa()
        if not _pv_changed:
            return
        call pausas_conversar('playa',_pv_people)
        $ pausas_pagar_playa()
        $ renpy.checkpoint()
    elif _pv_event=='preparativos':
        $ _pv_repeat=bool(pausas_estado()['draft'])
        $ _pv_choice=renpy.display_menu([(ayuda_idioma('Proponer una mesa compartida','Suggest a shared table'),'comida'),(ayuda_idioma('Proponer juegos por turnos','Suggest turn-taking games'),'juegos'),(ayuda_idioma('Proponer un paseo corto','Suggest a short walk'),'paseo'),(ayuda_idioma('Dejar el borrador como está','Leave the draft as it is'),'salir')])
        if _pv_choice=='salir':
            return
        $ _pv_changed=pausas_elegir_idea(_pv_choice)
        if 'preparativos' in pausas_eventos():
            call pausas_conversar('preparativos',_pv_people,_pv_choice,_pv_repeat)
    return
