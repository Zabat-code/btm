# A25b candidate. New scenes are developments of the commissioned theme,
# not new historical facts. No reward/affinity, gear repair or free upgrade.
default forja_vinculos_estado = {}

init 1942 python:
    import builtins as _fv_bt
    from renpy.revertable import RevertableDict as _fv_RD, RevertableList as _fv_RL
    from forja_vinculos import normalizar as _fv_normalizar, disponibles as _fv_disponibles, iniciar as _fv_iniciar, pagar as _fv_pagar
    from forja_guion import TITLES as FORJA_TITULOS, lineas as _fv_lineas
    from comercio_regional import NIVEL_CLIENTE as _fv_umbral_nivel
    def forja_revertible(value):
        if isinstance(value,(_fv_bt.dict,_fv_RD)):return _fv_RD((k,forja_revertible(v)) for k,v in value.items())
        if isinstance(value,(_fv_bt.list,_fv_RL)):return _fv_RL(forja_revertible(v) for v in value)
        return value
    def forja_estado():return _fv_normalizar(getattr(store,'forja_vinculos_estado',{}))
    def forja_normalizar():store.forja_vinculos_estado=forja_revertible(forja_estado())
    config.start_callbacks.append(forja_normalizar)
    config.after_load_callbacks.append(forja_normalizar)
    if 'forja_vinculos_estado' not in BTM_PROGRESO_CAMPOS:
        store.BTM_PROGRESO_CAMPOS=tuple(BTM_PROGRESO_CAMPOS)+('forja_vinculos_estado',)
        BTM_PROGRESO_TIPOS['forja_vinculos_estado']='dict'
    def forja_ocupada():
        return bool(store.combate_actual is not None or asalto_en_curso() or CAMPANA_ACCIONES_HISTORIA.get(store.campana_etapa,{}).get(store.current_node))
    def forja_persona_presente(pid):
        return bool(campana_disponible(pid,False) and npc_visible(pid) and nodo_de_npc(pid)==store.current_node)
    def forja_bram_contexto():
        # The royal-smith scene explicitly sends Bram away; don't add dialogue to a stale CID listing.
        departed=bool(store.flags.get('bram_herrero_real') and store.current_node in ('barrio_refugiados','herreria_thrain'))
        pending_time=False
        if store.tiempo_prueba_activa and store.tiempo_arcos_snapshot is not None:
            pending_time=any(e not in store.tiempo_arcos_vistos for e in _tandas_eventos(store.tiempo_arcos_snapshot,tiempo_snapshot_arcos()))
        return {'node':store.current_node,'bram_present':forja_persona_presente('bram') and not departed,
            'story_busy':forja_ocupada() or pending_time,'initial_weapon':bool(store.flags.get('arma_inicial')),
            'arrival':bool(store.flags.get('llegada_ciudadela')),'hired':bool(store.flags.get('bram_trabajo_thrain')),
            'sotano':bool(store.flags.get('bram_sotano_completado'))}
    def forja_titulo_ayuda():return ayuda_idioma('Pedirle consejo o ayuda','Ask for advice or help')
    def forja_titulo_inspeccion():return ayuda_idioma('Inspeccionar el equipo del grupo','Inspect the party’s equipment')
    def forja_bram_ofertas():return _fv_disponibles(forja_estado(),forja_bram_contexto())
    def forja_bram_iniciar(scene):
        context=forja_bram_contexto();state,changed=_fv_iniciar(forja_estado(),scene,context,store.dia)
        if changed:store.forja_vinculos_estado=forja_revertible(state)
        return changed
    def forja_bram_pagar(scene):
        state,changed=_fv_pagar(forja_estado(),scene)
        if not changed:return False
        store.forja_vinculos_estado=forja_revertible(state)
        avanzar_bloque()
        agregar_diario(ayuda_idioma('Un rato con Bram · ','Time with Bram · ')+ayuda_idioma(*FORJA_TITULOS[scene]))
        return True
    def forja_inspeccion_permitida():
        return bool(store.current_node=='herreria_thrain' and arsenal_lugar_valido() and forja_persona_presente('thrain') and not forja_ocupada())
    def forja_inspeccion_personas():
        if not forja_inspeccion_permitida():return []
        return list(dict.fromkeys(['prota']+[pid for pid in list(store.party_activa)[:MAX_PARTY_SIZE] if pid in ARQUETIPOS and campana_disponible(pid,False) and not store.caidos.get(pid,0)]))
    def forja_persona_nombre(pid):
        return store.player_name if pid=='prota' else {'mira':'Mira','dorian':'Dorian','theron':'Theron','wren':'Wren','elyra':'Elyra','sable':'Sable'}.get(pid,pid)
    def forja_familia_nombre(family):
        return ayuda_idioma(ARMAS_NOMBRES.get(family,family),{'corte':'slashing','punzante':'piercing','mazas':'maces','impacto':'impact','proyectil':'ranged','manolimpia':'unarmed'}.get(family,family))
    def forja_inspeccion_datos(pid):
        if pid not in forja_inspeccion_personas():return None
        family=arma_personaje(pid);current=equipo_objeto(pid);attack=arsenal_atq(pid)
        stock=[row for row in arsenal_stock() if row['familia']==family and equipo_compatible(pid,row['nombre_interno'])]
        options=sorted(stock,key=lambda row:(-arsenal_atq(pid,row['nombre_interno']),row['precio'],row['nombre_interno']))
        best=options[0] if options else None
        available_ids={row['nombre_interno'] for row in stock};future=None
        # Query the SAME pure regional stock policy at real thresholds, without changing player level.
        for level in sorted(set(_fv_umbral_nivel.values())):
            if level<=store.nivel:continue
            rows=[r for r in catalogo_regional_armas(TODAS_ARMAS,'CID',level) if r['familia']==family and r['nombre_interno'] not in available_ids]
            if rows:
                future={'player_level':level,'weapons':[r['nombre_interno'] for r in rows]};break
        return {'pid':pid,'family':family,'current_item':current,'current_attack':attack,
            'best_item':best['nombre_interno'] if best else None,'best_attack':arsenal_atq(pid,best['nombre_interno']) if best else None,
            'best_price':precio_con_carisma(best['precio']) if best else None,'gold':store.oro,'future':future}

label forja_bram_ayuda:
    $ renpy.dynamic('_fv_scene','_fv_changed','_fv_rows','_fv_voice','_fv_text','_fv_sotano')
    if not forja_bram_ofertas():
        return
    $ _fv_scene=renpy.display_menu([(ayuda_idioma(*FORJA_TITULOS[sid])+ayuda_idioma(' · una tanda',' · one time slot'),sid) for sid in forja_bram_ofertas()]+[(ayuda_idioma('Otro momento · sin gastar tiempo','Another time · without spending time'),False)])
    if _fv_scene is False:
        return
    $ _fv_sotano=forja_bram_contexto()['sotano']
    $ _fv_changed=forja_bram_iniciar(_fv_scene)
    if not _fv_changed:
        return
    $ _fv_rows=_fv_lineas(_fv_scene,_preferences.language=='english',_fv_sotano)
    python:
        # A direct submenu in hired-Bram dialogue is still marked as greeting by the legacy wrapper.
        # Keep the root menu identity, but mark accepted scene lines as real dialogue.
        if store.sesion_conversacion is not None:store.sesion_conversacion["entrando"]=False
        for _fv_voice,_fv_text in _fv_rows:
            renpy.say({'p':p,'bram':bram}.get(_fv_voice),_fv_text)
    $ forja_bram_pagar(_fv_scene)
    $ renpy.checkpoint()
    return

label forja_thrain_inspeccion:
    $ renpy.dynamic('_fv_pid','_fv_data','_fv_buy')
    if not forja_inspeccion_permitida():
        return
    $ _fv_pid=renpy.display_menu([(forja_persona_nombre(pid),pid) for pid in forja_inspeccion_personas()]+[(ayuda_idioma('Volver sin cambiar nada','Back without changing anything'),False)])
    if _fv_pid is False:
        return
    $ _fv_data=forja_inspeccion_datos(_fv_pid)
    if _fv_data is None:
        return
    $ renpy.say(thrain,ayuda_idioma('Voy a comparar lo que usas con lo que hay aquí. Ataque bruto, no una promesa de ganar cualquier pelea.','I’ll compare what you use with what I have here. Raw attack, not a promise that you’ll win every fight.'))
    $ renpy.say(None,forja_persona_nombre(_fv_pid)+' · '+forja_familia_nombre(_fv_data['family'])+ayuda_idioma(' · ATQ actual: %d',' · Current ATK: %d')%_fv_data['current_attack'])
    if _fv_data['current_item']:
        $ renpy.say(None,ayuda_idioma('Equipo actual: ','Current equipment: ')+arsenal_nombre_visible(_fv_data['current_item']))
    else:
        $ renpy.say(thrain,ayuda_idioma('Usas la familia que ya conoces, sin una pieza concreta del inventario equipada. Eso también se puede comparar.','You’re using your familiar weapon type without a specific inventory weapon equipped. I can compare that too.'))
    if _fv_data['best_item']:
        $ renpy.say(None,arsenal_nombre_visible(_fv_data['best_item'])+ayuda_idioma(' · ATQ previsto: %d · Precio actual: %d oro',' · Preview ATK: %d · Current price: %d gold')%(_fv_data['best_attack'],_fv_data['best_price']))
        if _fv_data['best_attack']<=_fv_data['current_attack']:
            $ renpy.say(thrain,ayuda_idioma('Por ataque, ya estás a la altura de lo que vendo para esa familia. No compres por comprar. Otras bonificaciones pueden importarte más.','For attack, you already match what I sell for that weapon type. Don’t buy just to buy. Other bonuses may matter more to you.'))
        else:
            $ renpy.say(thrain,ayuda_idioma('Ahí tienes una mejora de ataque que puedes revisar. Mira también las demás bonificaciones y las técnicas que quieres usar.','That’s an attack upgrade worth looking at. Check its other bonuses and the techniques you want to use too.'))
        if _fv_data['gold']<_fv_data['best_price']:
            $ renpy.say(None,ayuda_idioma('Te faltan %d de oro para esa opción.','You need %d more gold for that option.')%(_fv_data['best_price']-_fv_data['gold']))
    if _fv_data['future']:
        $ renpy.say(thrain,ayuda_idioma('El siguiente surtido de esa familia en esta forja se abre a tu nivel %d. No necesitas comprar lo de ahora para desbloquearlo.','The next selection for that weapon type opens here at player level %d. You don’t have to buy the current selection to unlock it.')%_fv_data['future']['player_level'])
    else:
        $ renpy.say(thrain,ayuda_idioma('Aquí no tengo otro escalón pendiente para esa familia. Eso no significa que no exista en otro lugar.','I have no further tier to unlock for that weapon type here. That doesn’t mean none exists elsewhere.'))
    $ _fv_buy=renpy.display_menu([(ayuda_idioma('Ver el mostrador · no compra automáticamente','Browse the shop · does not buy automatically'),True),(ayuda_idioma('Volver sin comprar ni equipar','Back without buying or equipping'),False)])
    if _fv_buy:
        call arsenal_comercio
    return
