# A11 additive quest-only food cuts; existing loot/camera/combat/controllers stay intact.
default cocina_encargos_estado = {}

init 1920 python:
    import builtins as _cul_bt
    from renpy.revertable import RevertableDict as _cul_RD, RevertableList as _cul_RL
    from encargos_cocina import ORDERS as COCINA_ORDENES, ITEMS as COCINA_ITEMS
    from encargos_cocina import normalizar as _cul_normalizar, aceptar as _cul_aceptar
    from encargos_cocina import estado as _cul_estado, botin as _cul_botin, cocinar as _cul_cocinar, cantidad as _cul_cantidad
    from encargos_cocina import pagar_tanda as _cul_pagar_tanda
    from cocina_guion import lineas as _cul_lineas
    def cocina_revertible(value):
        if isinstance(value,(_cul_bt.dict,_cul_RD)):return _cul_RD((k,cocina_revertible(v)) for k,v in value.items())
        if isinstance(value,(_cul_bt.list,_cul_RL)):return _cul_RL(cocina_revertible(v) for v in value)
        return value
    def cocina_estado():return _cul_normalizar(getattr(store,'cocina_encargos_estado',{}))
    def cocina_normalizar_guardada():store.cocina_encargos_estado=cocina_revertible(cocina_estado())
    config.start_callbacks.append(cocina_normalizar_guardada)
    config.after_load_callbacks.append(cocina_normalizar_guardada)
    if 'cocina_encargos_estado' not in BTM_PROGRESO_CAMPOS:
        store.BTM_PROGRESO_CAMPOS=tuple(BTM_PROGRESO_CAMPOS)+('cocina_encargos_estado',)
        BTM_PROGRESO_TIPOS['cocina_encargos_estado']='dict'
    def cocina_pausa():
        return bool(store.combate_actual is not None or asalto_en_curso() or (campana_activa() and CAMPANA_ACCIONES_HISTORIA.get(store.campana_etapa,{}).get(store.current_node)))
    def cocina_solicitante_vivo(qid):
        return bool(qid in COCINA_ORDENES and campana_disponible(COCINA_ORDENES[qid]['host'],reclutado=False))
    def cocina_encargo_actual():
        if cocina_pausa():return None
        for qid,row in COCINA_ORDENES.items():
            if store.nivel>=row.get('min_level',1) and row['node']==store.current_node and cocina_solicitante_vivo(qid) and npc_visible(row['host']) and nodo_de_npc(row['host'])==store.current_node:return qid
        return None
    def cocina_fase(qid):return _cul_estado(cocina_estado(),store.inventario,qid,available=cocina_encargo_actual()==qid)
    def cocina_titulo(qid):return ayuda_idioma(*COCINA_ORDENES[qid]['title'])
    def cocina_nota_receta(qid):
        row=COCINA_ORDENES[qid]
        return ayuda_idioma('Receta preparada y compartida: %s. Fórmula del encargo: %d × %s. La cocina aporta el resto. Preparar y compartir ocupa una tanda; este encargo se entrega una sola vez.','Recipe prepared and shared: %s. Order formula: %d × %s. The kitchen supplies the rest. Preparing and sharing takes one time slot; this order can only be completed once.')%(cocina_titulo(qid),row['required'],ayuda_idioma(*row['ingredient']))
    def cocina_aceptar_actual(qid):
        if cocina_encargo_actual()!=qid or cocina_fase(qid)!='offered':return False
        store.cocina_encargos_estado=cocina_revertible(_cul_aceptar(cocina_estado(),qid))
        agregar_diario(ayuda_idioma('Encargo aceptado: ','Order accepted: ')+cocina_titulo(qid))
        return True
    def cocina_preparar_actual(qid):
        old=cocina_estado()
        state,inv,ok=_cul_cocinar(old,store.inventario,qid,store.current_node,store.dia,store.bloque,available=cocina_encargo_actual()==qid)
        if not ok:return False
        store.cocina_encargos_estado=cocina_revertible(state)
        store.inventario=cocina_revertible(inv)
        agregar_diario(cocina_nota_receta(qid))
        return True
    def cocina_pagar_tanda(qid):
        state,changed=_cul_pagar_tanda(cocina_estado(),qid)
        if not changed:return False
        # Mark first: a normal clock/story interruption must not bill the slot twice.
        store.cocina_encargos_estado=cocina_revertible(state)
        avanzar_bloque()
        return True
    def cocina_companero():
        active=set(pid for pid in store.party_activa if isinstance(pid,str))
        active.update(npcs_visibles_nodo(store.current_node))
        for pid in ('theron','mira','dorian','sable'):
            if pid in active and campana_disponible(pid):return pid
        return None
    def cocina_formula(qid):
        row=COCINA_ORDENES[qid];ingredient=ayuda_idioma(*row['ingredient']);have=_cul_cantidad(store.inventario,row['item'])
        text=ayuda_idioma('Ingredientes reservados: %s · %d/%d. El resto lo pone la cocina. Prepararlo y compartirlo ocupa una tanda.','Reserved ingredient: %s · %d/%d. The kitchen supplies the rest. Preparing and sharing it takes one time slot.')%(ingredient,have,row['required'])
        return [(row['host'],text),('_',ayuda_idioma('Recompensa: receta en el cuaderno y comida compartida. Sin bonus de curación, oro o EXP.','Reward: notebook recipe and shared meal. No healing, gold or EXP bonus.'))]
    def cocina_actualizar_catalogo():
        for qid,row in COCINA_ORDENES.items():
            key=row['item'];name=ayuda_idioma(*row['ingredient'])
            desc=ayuda_idioma('Ingrediente reservado para un encargo de cocina. No se vende ni se usa como consumible.','Ingredient reserved for a culinary order. Cannot be sold or used as a consumable.')
            if NOMBRES_ITEMS.get(key)!=name:NOMBRES_ITEMS[key]=name
            if DESCRIPCIONES_ITEMS_NARRATIVOS.get(key)!=desc:DESCRIPCIONES_ITEMS_NARRATIVOS[key]=desc
    cocina_actualizar_catalogo()
    config.interact_callbacks.append(cocina_actualizar_catalogo)
    _cul_nombre_anterior=nombre_item_visible
    def nombre_item_visible(item):
        if item in COCINA_ITEMS:return ayuda_idioma(*COCINA_ORDENES[COCINA_ITEMS[item]]['ingredient'])
        return _cul_nombre_anterior(item)
    _cul_recompensa_anterior=recompensa_enemigo
    def recompensa_enemigo(e):
        items,oro=_cul_recompensa_anterior(e)
        eligible=tuple(qid for qid in COCINA_ORDENES if cocina_solicitante_vivo(qid))
        excluded=bool(getattr(e,'sin_recompensa',False) or es_zombi_repertorio(e))
        extra=_cul_botin(cocina_estado(),store.inventario,getattr(e,'db_id',None),dead=not getattr(e,'vivo',True),excluded=excluded,eligible_orders=eligible)
        return list(items)+extra,oro
    _cul_acciones_anteriores=acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        actions=list(_cul_acciones_anteriores(nodo));qid=cocina_encargo_actual()
        if nodo==store.current_node and qid:
            actions.append((ayuda_idioma('Encargo de cocina · ','Culinary order · ')+cocina_titulo(qid),'encargos_cocina'))
        return actions

label cocina_conversar(qid,parte):
    $ renpy.dynamic('_cul_dialogos','_cul_actores','_cul_compa')
    $ _cul_compa=cocina_companero() if parte=='meal' else None
    $ _cul_dialogos=cocina_formula(qid) if parte=='formula' else _cul_lineas(qid,parte,_preferences.language=='english',_cul_compa)
    $ _cul_actores=tuple(pid for pid in (COCINA_ORDENES[qid]['host'],_cul_compa) if pid and any(voice==pid for voice,text in _cul_dialogos))
    scene expression NODOS[current_node]['bg']
    $ limpiar_reparto()
    $ audio_dialogue_mode(True,COCINA_ORDENES[qid]['host'])
    $ social_preparar_puesta({'actors':_cul_actores})
    call historias_lineas(_cul_dialogos)
    $ limpiar_reparto()
    $ social_limpiar_puesta()
    $ audio_dialogue_mode(False)
    return

label encargos_cocina:
    $ renpy.dynamic('_cul_qid','_cul_fase','_cul_opciones','_cul_opcion','_cul_confirmacion','_cul_ok')
    $ _cul_qid=cocina_encargo_actual()
    if _cul_qid is None:
        return
    while cocina_encargo_actual()==_cul_qid:
        $ _cul_fase=cocina_fase(_cul_qid)
        $ _cul_opciones=[]
        if _cul_fase=='offered':
            $ _cul_opciones.append((ayuda_idioma('Escuchar y aceptar el encargo','Hear and accept the order'),'aceptar'))
        elif _cul_fase=='ready':
            $ _cul_opciones.append((ayuda_idioma('Preparar y compartir · consume ingredientes y una tanda','Prepare and share · costs ingredients and one time slot'),'cocinar'))
        elif _cul_fase=='done':
            $ _cul_opciones.append((ayuda_idioma('Recordar la comida compartida','Remember the shared meal'),'recordar'))
        $ _cul_opciones.append((ayuda_idioma('Ver receta y cantidades','View the recipe and amounts'),'ver'))
        $ _cul_opcion=renpy.display_menu(_cul_opciones+[(ayuda_idioma('Volver','Back'),'salir')])
        if _cul_opcion=='salir':
            return
        elif _cul_opcion=='ver':
            call cocina_conversar(_cul_qid,'formula')
        elif _cul_opcion=='recordar':
            call cocina_conversar(_cul_qid,'after')
        elif _cul_opcion=='aceptar':
            call cocina_conversar(_cul_qid,'intro')
            $ _cul_confirmacion=renpy.display_menu([(ayuda_idioma('Sí, aceptar sin entregar ingredientes todavía','Yes, accept without handing over ingredients yet'),'si'),(ayuda_idioma('Todavía no','Not yet'),'no')])
            if _cul_confirmacion=='si':
                $ cocina_aceptar_actual(_cul_qid)
        elif _cul_opcion=='cocinar':
            $ _cul_confirmacion=renpy.display_menu([(ayuda_idioma('Cocinar: gastar dos porciones y una tanda','Cook: use two portions and one time slot'),'si'),(ayuda_idioma('Conservar por ahora','Keep them for now'),'no')])
            if _cul_confirmacion=='si':
                $ _cul_ok=cocina_preparar_actual(_cul_qid)
                if _cul_ok:
                    call cocina_conversar(_cul_qid,'meal')
                    $ cocina_pagar_tanda(_cul_qid)
                    $ renpy.checkpoint()
                    return
    return
