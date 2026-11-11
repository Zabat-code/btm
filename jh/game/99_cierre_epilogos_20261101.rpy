# A17/P03: epilogues/party on the real route, no new clock/victory/CG engine.
default cierre_epilogo_estado = {}

init 1980 python:
    import builtins as _c17_bt
    from renpy.revertable import RevertableDict as _c17_RD, RevertableList as _c17_RL
    from cierre_epilogo import COMPANIONS as C17_COMPANIONS
    from cierre_epilogo import build_plan as _c17_plan, plan_birthday as _c17_party_builder, normalizar_estado as _c17_norm
    from cierre_guion import render_card as _c17_card
    from cierre_cumpleanos import render_support as _c17_support, render_birthday as _c17_birthday

    def c17_revertible(value):
        if isinstance(value,(_c17_bt.dict,_c17_RD)):
            return _c17_RD((k,c17_revertible(v)) for k,v in value.items())
        if isinstance(value,(_c17_bt.list,_c17_RL)):
            return _c17_RL(c17_revertible(v) for v in value)
        return value

    def c17_estado():
        result=_c17_norm(getattr(store,'cierre_epilogo_estado',{}),flags.get('reunion_final') is True)
        return result['estado'] if result['ok'] else None

    def c17_migrar():
        data=c17_estado()
        if data is None:return False
        store.cierre_epilogo_estado=c17_revertible(data)
        # Backfill only the approved consequence of an already-proven old win.
        # Soul release is NOT collective elven treatment and revives nobody.
        if flags.get('destigio_muerto') is True and final_estado.get('terminado') is True:
            flags['almas_liberadas']=True
        return True
    config.start_callbacks.append(c17_migrar)
    config.after_load_callbacks.append(c17_migrar)
    if 'cierre_epilogo_estado' not in BTM_PROGRESO_CAMPOS:
        store.BTM_PROGRESO_CAMPOS=tuple(BTM_PROGRESO_CAMPOS)+('cierre_epilogo_estado',)
        BTM_PROGRESO_TIPOS['cierre_epilogo_estado']='dict'

    def c17_vida(pid):
        if flags.get(pid+'_muerto') is True or flags.get(pid+'_muerta') is True or not campana_vivo(pid):
            return 'dead'
        if pid=='ysolda':return 'alive' if flags.get('ysolda_viva') is True else 'unknown'
        if pid=='ralf':
            if flags.get('ralf_destino_arco')=='descanso':return 'dead'
            return 'alive' if flags.get('ralf_vivo') is True else 'unknown'
        if pid=='marek':return 'alive' if flags.get('marek_vivo') is True else 'unknown'
        if pid=='miranda':return 'alive' if flags.get('mira_madre_curada') is True else 'unknown'
        return 'alive'  # Existing Bram/Gorrak actors, unless actual death above.

    def c17_responde(pid):
        return campana_disponible(pid,reclutado=False) and not caidos.get(pid,0) and (pid not in C17_COMPANIONS or recursos_party.get(pid,{}).get('hp',1)>0)

    def c17_snapshot():
        presence={p:campana_estado_final(p) for p in C17_COMPANIONS}
        for p in C17_COMPANIONS:
            if presence[p]=='presente' and not c17_responde(p):presence[p]='ausente'
        return {'final_completed':flags.get('destigio_muerto') is True,
                'day':dia,'arc_stage':dict(arc_stage),'flags':dict(flags),
                'romance_state':dict(romance_state),'presence':presence,
                'family':{p:c17_vida(p) for p in ('miranda','ralf','marek','bram','gorrak')},
                'ysolda_status':c17_vida('ysolda'),
                'ysolda_present':c17_responde('ysolda') and not flags.get('ysolda_secuestrada') and not flags.get('ysolda_poseida'),
                'bram_present':c17_responde('bram'),'ralf_present':c17_responde('ralf')}

    def c17_plan():
        try:return _c17_plan(c17_snapshot())
        except (TypeError,ValueError):return {'available':False,'reason':'invalid_state_no_reset'}

    def c17_key(card):
        return card['variant']+':'+card['romance']+':'+','.join(card['facets'])

    def c17_visto(key):
        data=c17_estado()
        return data is None or key in data['vistos']

    def c17_marcar(key):
        data=c17_estado()
        if data is None:return False
        if key not in data['vistos']:data['vistos'].append(key)
        store.cierre_epilogo_estado=c17_revertible(data)
        return True

    def c17_pendiente():
        plan=c17_plan()
        return plan.get('available') and (
            any(not c17_visto(c17_key(card)) for card in plan['cards'])
            or any(not c17_visto(scene['id']) for scene in _c17_support(plan,c17_lang()).get('scenes',[])))

    def c17_fiesta_lista():
        data=c17_estado();plan=c17_plan()
        return data is not None and not data['celebrada'] and plan.get('available') and plan['reunion']['good_epilogue_open']

    def c17_lang():return 'en' if _preferences.language=='english' else 'es'

    def c17_bg(pid):
        aliases={'dorian':'bg_plaza_aldenbrock','mira':'bg_casa_mira','theron':'bg_quazelia',
                 'wren':'bg_caleta_rovena','elyra':'bg_slevferia','sable':'bg_bahia_wyndmere',
                 'bram':'bg_extenia' if flags.get('bram_herrero_real') else 'bg_forja_interior',
                 'ysolda':NODOS['barrio_refugiados']['bg']}
        alias=aliases.get(pid,NODOS['costa_cabana']['bg'])
        return alias if renpy.has_image(alias) else NODOS['costa_cabana']['bg']

    def c17_preparar_voz(pid):
        limpiar_reparto()
        if pid is None:return None
        if pid!='prota' and not c17_responde(pid):return None
        iniciar_conversacion_nodo('p' if pid=='prota' else pid)
        if store.sesion_conversacion is not None:store.sesion_conversacion['entrando']=False
        return p if pid=='prota' else getattr(store,pid,None)

    def c17_invitacion(pid,air):
        replies={
            'dorian':'Si no hace falta llevar uniforme, sí. ¿A qué hora?',
            'mira':'Sí. Esta vez voy a llegar sin una lista de cosas por resolver.',
            'theron':'Confirma quién puede venir. Así puedo dejar la ruta preparada.' if air else 'Confirma quién puede venir. Nos organizamos con los que estamos cerca.',
            'wren':'Iré. No prometo estar alegre todo el rato.' if c17_vida('ralf')=='dead' else 'Iré. Hoy el cuaderno puede quedarse cerrado un rato.',
            'elyra':'Voy. Y esta vez no tienes que inventar una misión para sacarme de casa.',
            'sable':'Voy. No hace falta esconder el nombre de Marek para que pueda sentarme.' if c17_vida('marek')=='dead' else 'Cuenta conmigo. Voy a comer, no a que alguien me organice un brindis.',
        }
        return [{'speaker':'prota','text':'¿Te vienes a la cabaña? Ya es hora de celebrar algo juntos.'},
                {'speaker':pid,'text':replies[pid]}]

    _c17_acciones_previas=acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        rows=list(_c17_acciones_previas(nodo))
        if nodo=='costa_cabana' and flags.get('destigio_muerto') is True:
            if c17_pendiente():rows.append(('Recordar cómo sigue cada uno','cierre_epilogos_grupo'))
            if c17_fiesta_lista():rows.append(('Preparar la fiesta de completitud','reunion_final'))
        if nodo=='fin_llegada' and flags.get('almas_liberadas') is True and not flags.get('continente_brotes_observados'):
            rows.append(('Observar los primeros brotes','cierre_brotes_continente'))
        return rows

label c17_mostrar_nodos(nodos):
    $ renpy.dynamic('_c17_rows','_c17_i','_c17_row','_c17_character')
    $ _c17_rows=nodos
    $ _c17_i=0
    while _c17_i < len(_c17_rows):
        $ _c17_row=_c17_rows[_c17_i]
        $ _c17_character=c17_preparar_voz(_c17_row['speaker'])
        if _c17_row['speaker'] is None or _c17_character is not None:
            $ renpy.say(_c17_character,_c17_row['text'])
        $ _c17_i += 1
    $ limpiar_reparto()
    return

label cierre_epilogo_personaje(pid):
    $ renpy.dynamic('_c17_plan_actual','_c17_card_actual','_c17_card_key')
    $ _c17_plan_actual=c17_plan()
    if not _c17_plan_actual.get('available'):
        return
    $ _c17_card_actual=next(c for c in _c17_plan_actual['cards'] if c['character']==pid)
    $ _c17_card_key=c17_key(_c17_card_actual)
    if c17_visto(_c17_card_key):
        return
    scene expression c17_bg(pid)
    call c17_mostrar_nodos(_c17_card(_c17_card_actual,c17_lang()))
    $ c17_marcar(_c17_card_key)
    return

label cierre_apoyos_epilogo:
    $ renpy.dynamic('_c17_apoyos','_c17_apoyo_i','_c17_apoyo')
    $ _c17_apoyos=_c17_support(c17_plan(),c17_lang()).get('scenes',[])
    $ _c17_apoyo_i=0
    while _c17_apoyo_i<len(_c17_apoyos):
        $ _c17_apoyo=_c17_apoyos[_c17_apoyo_i]
        if not c17_visto(_c17_apoyo['id']):
            scene expression c17_bg('ysolda' if _c17_apoyo['id'].startswith('ysolda') else 'bram')
            call c17_mostrar_nodos(_c17_apoyo['nodes'])
            $ c17_marcar(_c17_apoyo['id'])
        $ _c17_apoyo_i += 1
    return

label cierre_epilogos_grupo:
    call epilogo_dorian
    call epilogo_mira
    call epilogo_theron
    call epilogo_wren
    call epilogo_elyra
    call epilogo_sable
    call epilogo_bram
    return

label cierre_fiesta_completitud:
    if not c17_fiesta_lista():
        return
    # Epilogues precede invitations/arrivals even when unlocked in postgame.
    call cierre_epilogos_grupo
    $ renpy.dynamic('_c17_party_plan','_c17_party_data','_c17_air','_c17_invitees','_c17_invite_i','_c17_invitee','_c17_state')
    $ _c17_party_plan=c17_plan()
    $ _c17_party_data=_c17_party_builder(_c17_party_plan)
    $ _c17_air='theron' in _c17_party_plan['companions_present'] and avion_estado.get('habilitado') is True
    if _c17_air:
        "Theron revisa el avión y acuerda las recogidas antes de ir a buscar a nadie. Cada uno conserva una vida a la que volver después de la fiesta."
    else:
        "Las invitaciones pasan entre quienes pueden encontrarse. No habrá una recogida en avión; los lugares de quienes faltan se conservan sin hacerlos aparecer."
    $ _c17_invitees=_c17_party_data['eligible_invitees']
    $ _c17_invite_i=0
    while _c17_invite_i<len(_c17_invitees):
        $ _c17_invitee=_c17_invitees[_c17_invite_i]
        scene expression c17_bg(_c17_invitee)
        call c17_mostrar_nodos(c17_invitacion(_c17_invitee,_c17_air))
        $ _c17_invite_i += 1
    scene expression NODOS['costa_cabana']['bg']
    call c17_mostrar_nodos(_c17_birthday(_c17_party_plan,_c17_party_data,c17_lang())['nodes'])
    python:
        _c17_state=c17_estado()
        if _c17_state is not None:
            _c17_state.update(celebrada=True,dia_fiesta=dia,edad_fiesta=_c17_party_data['frame']['age'])
            store.cierre_epilogo_estado=c17_revertible(_c17_state)
            flags['reunion_final']=True
            agregar_diario('Fiesta de completitud: arcos terminados; '+str(_c17_party_data['frame']['age'])+' años cumplidos. Se reunieron quienes podían estar. El calendario no cambió por celebrarlo.')
            renpy.notify('Recuerdo de la fiesta registrado · ilustración original pendiente.')
    return

label cierre_brotes_continente:
    if flags.get('almas_liberadas') is not True or flags.get('continente_brotes_observados'):
        return
    "Entre la tierra removida asoman unos brotes. Son pequeños; no han cubierto las ruinas ni reparado lo que ocurrió aquí."
    "La liberación de las almas dejó que la vida empezara a volver al continente. No ha curado por sí sola a los aldeanos transformados."
    if flags.get('ysolda_muerta') is True and flags.get('ysolda_viva') is not True:
        "En el lugar donde Ysolda cayó, un brote se abre entre las piedras. [player_name!q] se detiene un momento antes de seguir al grupo."
    $ flags['continente_brotes_observados']=True
    return
