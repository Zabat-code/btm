# Urban routines. Production file; fixtures and local paths belong outside game/.
default social_dialogo_activo = False
default social_dialogo_reparto = []
default ciudades_convivencia_estado = {'version':1,'last_city':None,'seen':{},'pairs':{},'pair_last_day':{},'personal':{},'personal_last_day':{}}

init 1900 python:
    import json as _social_json
    from ciudades_convivencia import PEOPLE as SOCIAL_PERSONAS, plan_routines as _social_policy, scene_options as _social_options, social_tier as _social_tier, remember_scene as _social_remember, memory_for_dialogue as _social_memory, scene_key as _social_scene_key, habitual_label as _social_habitual_policy, RUNTIME_CACHE as _social_cache
    from ciudades_guion import conversation as _social_conversation, option_title as _social_title
    with renpy.file('data/ciudades_rutinas_v1.json') as _social_data:
        SOCIAL_CIUDADES = _social_json.load(_social_data)['cities']
    SOCIAL_ETAPAS_LIBRES = ('previa','ballenar','rovena','extenia','quazelia_curso','mundo_abierto','terminada')
    _social_nodo_anterior = nodo_de_npc
    _social_visible_anterior = npc_visible
    _social_lista_anterior = npcs_visibles_nodo
    _social_acciones_anteriores = acciones_arcos_nodo

    def social_ciudad(nodo):
        if nodo not in NODOS: return None
        for ciudad,lugares in SOCIAL_CIUDADES.items():
            if nodo in lugares.values(): return ciudad
        region = campana_region(nodo)
        if region == 'ALD_REGRESO': return 'ALD'
        if region in SOCIAL_CIUDADES: return region
        if region == 'CID': return 'CIU'
        if region is None and es_nodo_ciudadela(nodo): return 'CIU'
        return None

    def social_observar():
        _social_cache.clear()
        ciudad = social_ciudad(store.current_node)
        if ciudad and not NODOS.get(store.current_node,{}).get('salvaje',False):
            if store.ciudades_convivencia_estado.get('last_city') != ciudad:
                estado = dict(store.ciudades_convivencia_estado)
                estado['last_city'] = ciudad
                store.ciudades_convivencia_estado = estado

    def social_limpiar_cache(*args,**kwargs):
        _social_cache.clear()
    config.interact_callbacks.append(social_observar)
    config.after_load_callbacks.insert(0,social_limpiar_cache)

    def social_nodos_accesibles(ciudad):
        raiz = SOCIAL_CIUDADES[ciudad]['plaza']
        vistos = {raiz}; pendientes = [raiz]
        while pendientes:
            origen = pendientes.pop()
            for destino in NODOS.get(origen,{}).get('conexiones',{}).values():
                if destino in vistos or destino not in NODOS or social_ciudad(destino) != ciudad: continue
                if not nodo_destino_disponible(origen,destino): continue
                if not nodo_abierto_por_horario(destino): continue
                vistos.add(destino); pendientes.append(destino)
        # A source plaza is not a permission to open a locked service.
        return {n for n in vistos if nodo_abierto_por_horario(n)}

    def social_plan():
        if _social_cache.get('building'): return None
        actual = social_ciudad(store.current_node)
        ciudad = actual or store.ciudades_convivencia_estado.get('last_city')
        if ciudad not in SOCIAL_CIUDADES: return None
        miembros = {}; historia = {}
        for pid in SOCIAL_PERSONAS:
            rec = store.recursos_party.get(pid,{})
            miembros[pid] = {'alive':campana_vivo(pid), 'recruited':bool(store.flags.get(pid+'_reclutado') or store.flags.get(pid+'_reclutada')), 'available':campana_disponible(pid), 'active':pid in store.party_activa, 'injured':bool(store.caidos.get(pid,0)) or rec.get('hp',1)<=0}
            continuidad = store.continuidad_personajes.get(pid,{})
            lugar = continuidad.get('lugar')
            if continuidad.get('estado') in ('formacion_ciudadela','cautivo','disperso','retenido','herido_asalto') and lugar in NODOS:
                historia[pid] = lugar
        enabled = store.campana_etapa in SOCIAL_ETAPAS_LIBRES and not asalto_en_curso() and store.combate_actual is None
        firma = (ciudad,store.current_node,store.dia,store.bloque,enabled,tuple((p,tuple(sorted(miembros[p].items()))) for p in SOCIAL_PERSONAS),tuple(sorted(historia.items())),bool(store.flags.get('mira_refugio_delicado_visto')))
        if _social_cache.get('key') == firma: return _social_cache['plan']
        _social_cache['building'] = True
        try:
            # Preserve the original first delicate-work scene, not a new plot.
            if ciudad=='CIU' and store.campana_etapa=='previa' and not store.flags.get('mira_refugio_delicado_visto') and 'mira' not in store.party_activa and _social_nodo_anterior('mira')=='barrio_refugiados':
                historia['mira']='barrio_refugiados'
            permitido = social_nodos_accesibles(ciudad) if enabled else set()
            plan = _social_policy({'city':ciudad,'day':store.dia,'slot':store.bloque,'enabled':enabled,'current_node':store.current_node,'members':miembros,'story_locations':historia,'allowed_nodes':permitido},SOCIAL_CIUDADES,set(NODOS))
            _social_cache.update(key=firma,plan=plan)
            return plan
        finally:
            _social_cache['building'] = False

    def social_entrada(pid):
        if pid not in SOCIAL_PERSONAS: return None
        plan = social_plan()
        if plan is None or not plan['enabled']: return None
        return plan['people'][pid]

    def nodo_de_npc(pid):
        entrada = social_entrada(pid)
        if entrada and entrada['mode'] in ('reserve_routine','story','with_player'): return entrada['node']
        if entrada and entrada['mode']=='unavailable': return None
        return _social_nodo_anterior(pid)

    def npc_visible(pid):
        entrada = social_entrada(pid)
        if entrada and entrada['mode']=='reserve_routine': return True
        if entrada and entrada['mode']=='with_player': return not _social_cache.get('ambient_query',False)
        if entrada and entrada['mode']=='unavailable': return False
        return _social_visible_anterior(pid)

    def npcs_visibles_nodo(nodo):
        anterior = _social_cache.get('ambient_query',False)
        _social_cache['ambient_query'] = True
        try:
            lista = list(_social_lista_anterior(nodo))
        finally:
            _social_cache['ambient_query'] = anterior
        limite = max(4,len(lista))
        plan = social_plan()
        if plan and plan['enabled']:
            lista = [pid for pid in lista if pid not in SOCIAL_PERSONAS or plan['people'][pid]['mode'] not in ('with_player','unavailable','reserve_routine') or (plan['people'][pid]['mode']=='reserve_routine' and plan['people'][pid]['node']==nodo)]
            for pid in SOCIAL_PERSONAS:
                entrada=plan['people'][pid]
                if entrada['mode']=='reserve_routine' and entrada['node']==nodo and pid not in lista: lista.append(pid)
            # Do not pack extra full-body actors into an already bounded view.
            # Logical presence and the full usual-dialogue menu remain intact.
            lista = list(dict.fromkeys(lista))[:limite]
        return list(dict.fromkeys(lista))

    def social_opciones(nodo=None):
        nodo = nodo or store.current_node
        plan = social_plan()
        if not plan or not plan['enabled'] or nodo != store.current_node: return []
        if social_ciudad(nodo) != plan['city'] or nodo not in SOCIAL_CIUDADES[plan['city']].values(): return []
        if NODOS.get(nodo,{}).get('salvaje') or getattr(store,'interlocutor_nodo_actual',None): return []
        return _social_options(plan,nodo,SOCIAL_CIUDADES)

    def social_activos_aqui():
        if not social_opciones(): return []
        plan = social_plan()
        return [pid for pid in SOCIAL_PERSONAS if plan['people'][pid]['mode']=='with_player' and plan['people'][pid]['social_available'] and plan['people'][pid]['node']==store.current_node]

    def social_habituales_aqui():
        if not social_opciones(): return []
        plan = social_plan()
        return [pid for pid in SOCIAL_PERSONAS if plan['people'][pid]['social_available'] and plan['people'][pid]['node']==store.current_node]

    def social_controlador_habitual():
        return _social_habitual_policy(campana_activa(),bool(store.flags.get('llegada_ciudadela')),es_nodo_ciudadela(store.current_node))

    def social_menu():
        return [(ayuda_idioma(*_social_title(e)),e) for e in social_opciones()] + [(ayuda_idioma('Hablar con '+nombre_personaje(pid)+' · Conversación habitual','Talk to '+nombre_personaje(pid)+' · Usual conversation'),{'legacy':pid}) for pid in social_habituales_aqui()]

    def social_grupos():
        menu = social_menu()
        grupos = [('pair',ayuda_idioma('Charlar juntos','Talk together')),('solo',ayuda_idioma('Charlar con alguien','Talk to someone')),('legacy',ayuda_idioma('Conversaciones habituales','Usual conversations'))]
        return [(texto,clave) for clave,texto in grupos if social_submenu(clave,menu)]

    def social_submenu(tipo,menu=None):
        menu = social_menu() if menu is None else menu
        return [(texto,valor) for texto,valor in menu if ('legacy' in valor if tipo=='legacy' else 'actors' in valor and (len(valor['actors'])>1 if tipo=='pair' else len(valor['actors'])==1))]

    def acciones_arcos_nodo(nodo):
        acciones = list(_social_acciones_anteriores(nodo))
        if social_opciones(nodo):
            acciones.append((ayuda_idioma('Convivir aquí · Compañeros presentes','Spend time here · Companions present'),'ciudades_convivir'))
        return acciones

    def social_trabajos():
        # Mirror the actual source rules without calling the mutating legacy
        # migration getter just to display advice. Never accept/pay a contract.
        estados = {}
        for mid,datos in ENCARGOS_GREMIO.items():
            estados[mid] = store.gremio_encargos.get(mid,'cobrado' if datos.get('flag') and store.flags.get(datos['flag']) else 'disponible')
        iniciales = all(estados[mid]=='cobrado' for mid in ENCARGOS_INICIALES)
        disponibles = [mid for mid,datos in ENCARGOS_GREMIO.items() if estados[mid]=='disponible' and ((not datos.get('previo') or estados[datos['previo']]=='cobrado') if mid in ENCARGOS_INICIALES else iniciales)]
        return disponibles

    def social_lineas(escena):
        memoria = _social_memory(store.ciudades_convivencia_estado,store.convivencia_momentos,CONVIVENCIA_ESCENAS)
        clave = _social_scene_key(escena)
        repetida = store.ciudades_convivencia_estado['seen'].get(clave)==str(store.dia)+':'+store.bloque
        return _social_conversation(escena,_social_tier(memoria,escena['actors']),repeat=repetida,jobs=social_trabajos() if escena['context']=='guild_advice' else ())

    _social_transformar_anterior = transformar_interlocutor
    def transformar_interlocutor(pid,x):
        if not store.social_dialogo_activo or pid not in store.social_dialogo_reparto:
            return _social_transformar_anterior(pid,x)
        elenco = store.social_dialogo_reparto
        casilla = config.screen_width / float(len(elenco))
        centro = casilla * (elenco.index(pid)+.5)
        recorte,escala,ancho = perfil_interlocutor(pid)
        escala = min(escala,(casilla-28.0)/max(1,recorte[2]))
        store.posiciones_conversacion[pid] = centro
        giro = giro_sprite('prota' if pid=='p' else pid,'derecha' if centro<config.screen_width/2.0 else 'izquierda')
        return sprite_conversacion(absolute(centro),absolute(centro),escala,giro,alto=absolute(10),recorte=recorte,duracion=0.0)

    def social_limpiar_puesta(layer=None):
        if layer is None or layer=='master':
            store.social_dialogo_activo=False
            store.social_dialogo_reparto=[]
    config.scene_callbacks.append(social_limpiar_puesta)

    def social_preparar_puesta(escena):
        iniciar_conversacion_nodo(escena['actors'][0])
        store.social_dialogo_reparto=list(escena['actors'])+(['p'] if store.kael_presente_dialogo else [])
        store.social_dialogo_activo=True
        for pid in store.social_dialogo_reparto:
            imagen=imagen_interlocutor(pid)
            if imagen:
                if pid not in store.reparto_conversacion:store.reparto_conversacion.append(pid)
                store.imagenes_conversacion[pid]=imagen
        presentar_reparto_dialogo(escena['actors'][0])

    def social_confirmar(escena):
        # Reject stale selections after movement, recruitment or a story change.
        if escena not in social_opciones(): return False
        estado,nueva = _social_remember(store.ciudades_convivencia_estado,escena)
        store.ciudades_convivencia_estado = estado
        return nueva

label ciudades_convivir:
    $ renpy.dynamic('_social_menu','_social_elegida','_social_tipo','_social_lineas','_social_linea')
    $ _social_menu = social_grupos()
    if not _social_menu:
        return
    $ _social_tipo = renpy.display_menu(_social_menu+[(ayuda_idioma('Seguir con el día','Get on with the day'),None)])
    if _social_tipo not in ('pair','solo','legacy'):
        return
    $ _social_menu = social_submenu(_social_tipo)
    if not _social_menu:
        return
    $ _social_elegida = renpy.display_menu(_social_menu+[(ayuda_idioma('Seguir con el día','Get on with the day'),None)])
    if isinstance(_social_elegida,dict) and 'legacy' in _social_elegida:
        if _social_elegida['legacy'] in social_habituales_aqui():
            call expression social_controlador_habitual() pass (_social_elegida['legacy'])
        return
    if _social_elegida is None or _social_elegida not in social_opciones():
        return
    $ _social_lineas = social_lineas(_social_elegida)
    $ limpiar_reparto()
    $ audio_dialogue_mode(True,_social_elegida['actors'][0])
    $ social_preparar_puesta(_social_elegida)
    while _social_lineas:
        $ _social_linea = _social_lineas.pop(0)
        if _social_linea[0]=='_':
            $ renpy.say(None,ayuda_idioma(_social_linea[1],_social_linea[2]))
        else:
            $ VOCES_CONTEXTO_COMPANEROS[_social_linea[0]](ayuda_idioma(_social_linea[1],_social_linea[2]))
    $ limpiar_reparto()
    $ social_limpiar_puesta()
    $ social_confirmar(_social_elegida)
    $ audio_dialogue_mode(False)
    return
