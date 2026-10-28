default qa_armas_resultados = {}
default qa_armas_carga = False
default qa_armas_secuencia = []
init 999 python:
    import json as qaq_json
    from pathlib import Path as qaq_Path
    config.label_overrides['start']='qaq_inicio'
    config.label_overrides['_main_menu']='qaq_menu'
    qaq_dir=qaq_Path(config.basedir).parent
    def qaq_sin_drops(*args): return 0.
    def qaq_carga(): renpy.session['qaq_cargada']=True
    config.after_load_callbacks.append(qaq_carga)
    def qaq_trace(nombre,anormal): print('QA armas',nombre,flush=True)
    config.label_callback=qaq_trace
    def qaq_driver():
        if store.qa_armas_secuencia:
            nombre,valor=store.qa_armas_secuencia[0]
            if renpy.get_screen(nombre):
                store.qa_armas_secuencia.pop(0)
                renpy.end_interaction(valor)
                return
        if renpy.get_screen('say'): renpy.end_interaction(True)
    qaq_preparar=preparar_batalla
    def preparar_batalla(enemigos,bg='bg_combate_bosque'):
        b=qaq_preparar(enemigos,bg)
        if enemigos and getattr(enemigos[0],'qa_victoria',False):
            b.auto=True
            b.heroes[0].atk=9999
            b.heroes[0].agi=100
            for e in b.enemies: e.hp=e.hp_max=2; e.ctb=1000
        return b
    def qaq_foto(nombre):renpy.screenshot(str(qaq_dir/(nombre+'.png')))
screen qaq_auto():
    zorder 200
    timer .1 repeat True action Function(qaq_driver)
screen qaq_checkpoint():
    timer .35 action Return()
label qaq_menu:
    return
label qaq_inicio:
    python:
        bloque='mañana'; nivel=8
        campana_etapa='previa'; current_node='herreria_thrain'
        flags['llegada_ciudadela']=True; flags['arma_inicial']=True
        party_activa=[]; party_reserva=['elyra','sable','mira']; caidos={}; recursos_party={}
        armas_poseidas=['corte','punzante','mazas','impacto','proyectil']
        inventario={}; armas_objetos_equipo={}; oro=1000
        assert len(EQUIPO_ARMAS)==16
        assert set(ARSENAL_PODER)==set(EQUIPO_ARMAS)==set(ARSENAL_PRECIOS)
        ofrecidas=set(item for stock in ARSENAL_TIENDAS.values() for item in stock)
        assert ofrecidas==set(EQUIPO_ARMAS)
        assert 'tridente_triton' in arsenal_stock() and 'arma_quazelia' not in arsenal_stock()
        for eid,tabla in ARSENAL_DROPS.items():
            for item,prob,valor in tabla:
                assert any(d['item']==item and d['probabilidad']==prob for d in ENEMIGOS_DB[eid]['drops'])
        # Suprimir el azar sólo en esta prueba para comprobar la garantía inicial.
        qaq_prob_original=probabilidad_drop
        probabilidad_drop=qaq_sin_drops
        e=crear_enemigo_db('goblin_merodeador'); e.qa_victoria=True
        flags.pop('arsenal_arma_descubierta',None)
    show screen qaq_auto
    call iniciar_batalla([e],'bg_combate_bosque')
    hide screen qaq_auto
    python:
        assert inventario.get('espada_bandido')==1 and flags['arsenal_arma_descubierta']
        items,monedas=recompensa_enemigo(e)
        assert not any(it in EQUIPO_ARMAS for it,cant,val in items)
        probabilidad_drop=qaq_prob_original
        qa_armas_resultados['botin']='victoria real contra goblin: primera pieza garantizada en inventario; no se repite; probabilidades nuevas y botín previo conservados'
        # Comercio y fabricación con elección explícita, cancelar sin coste.
        before=oro
        assert not arsenal_comprar('arma_quazelia') and oro==before
        assert arsenal_comprar('arco_curvo')
        assert inventario['arco_curvo']==1 and oro==before-precio_con_carisma(60)
        current_node='qaz_taller';campana_etapa='mundo_abierto'
        assert 'arma_quazelia' in arsenal_stock(),(current_node,NODOS.get(current_node))
        current_node='herreria_thrain';campana_etapa='previa'
        inventario['chatarra']=5;inventario['madera_dura']=3;inventario['placa_osea']=2
        before=oro
        assert arsenal_forjar('hacha_hierro')
        assert inventario['hacha_hierro']==1 and inventario['chatarra']==2 and oro==before-14
        assert not arsenal_forjar('hacha_hierro')
        # Copa máxima sin consumir monedas/materiales.
        inventario['hacha_hierro']=10;inventario['chatarra']=5
        before=oro
        assert not arsenal_comprar('hacha_hierro') and oro==before
        assert not arsenal_forjar('hacha_hierro') and inventario['chatarra']==5 and oro==before
        inventario['hacha_hierro']=1
        qa_armas_resultados['acceso']='16 piezas distribuídas en tiendas; stock regional; compra válida, rechazo de pieza ajena; receta elegida y materiales exactos; límite de 10 sin perder recursos'
        # Arco real: comparar la MISMA familia sin/con pieza, aumento de ataque y daño.
        party_activa=['elyra'];party_reserva=['sable','mira']
        equipo_equipar('elyra','proyectil')
        blanco=crear_enemigo('Blanco de prueba',9999,0,1,2,1,'tierra','proyectil')
        b=preparar_batalla([blanco]); base=next(h for h in b.heroes if h.pid=='elyra')
        atk_base=base.atk; dmg_base=calcular_dano(base,blanco)
        combate_actual=None
        equipo_equipar('elyra','arco_curvo')
        assert equipo_objeto('elyra')=='arco_curvo'
        assert 'arco_curvo' not in equipo_opciones('sable')
        b=preparar_batalla([blanco]); equipada=next(h for h in b.heroes if h.pid=='elyra')
        dmg_equipo=calcular_dano(equipada,blanco)
        assert equipada.atk==atk_base+3 and dmg_equipo>dmg_base,(atk_base,equipada.atk,dmg_base,dmg_equipo)
        assert equipada.atk==arsenal_atq('elyra')
        combate_actual=None
        equipo_equipar('sable','hacha_hierro')
        assert equipo_objeto('sable')=='hacha_hierro' and arma_personaje('sable')=='impacto'
        assert arsenal_cantidad_vendible('hacha_hierro')==0
        inventario['hacha_hierro']=2
        assert arsenal_cantidad_vendible('hacha_hierro')==1
        # Las piezas en reserva también se conservan.
        qa_armas_resultados['equipo']={'elyra_atq_antes':atk_base,'elyra_atq_despues':equipada.atk,'dano_antes':dmg_base,'dano_despues':dmg_equipo,'copias':'una pieza por persona; activa y reserva; vendible sólo sobrante'}
        b=preparar_batalla(teatro_preparar_audicion(),'bg_teatro_extenia')
        assert b.heroes[0].atk==26
        teatro_cerrar_audicion(b)
        qa_armas_resultados['ensayo']='sin bono de arma real en audición ficticia'
    scene bg_herreria_thrain
    show screen pantalla_mochila(tab_inicial='equipo')
    call screen qaq_checkpoint
    $ qaq_foto('mochila-armas')
    hide screen pantalla_mochila
    show screen arsenal_tienda
    call screen qaq_checkpoint
    $ qaq_foto('tienda-ciudadela')
    hide screen arsenal_tienda
    show screen arsenal_recetas
    call screen qaq_checkpoint
    $ qaq_foto('forja-recetas')
    hide screen arsenal_recetas
    $ qaq_oro=oro
    $ qa_armas_secuencia=[('arsenal_tienda',False)]
    show screen qaq_auto
    call arsenal_comercio
    $ assert oro==qaq_oro and not qa_armas_secuencia
    $ qa_armas_secuencia=[('arsenal_recetas',False)]
    call arsenal_forja
    $ assert oro==qaq_oro and not qa_armas_secuencia
    hide screen qaq_auto
    $ qa_armas_carga=True
    call screen qaq_checkpoint
    $ renpy.save('armas-companeros')
    if not renpy.session.get('qaq_cargada'):
        $ armas_objetos_equipo={}
        $ renpy.load('armas-companeros')
    python:
        assert equipo_objeto('elyra')=='arco_curvo' and equipo_objeto('sable')=='hacha_hierro'
        assert arsenal_poder('elyra')==3
        qa_armas_resultados['guardar']='equipo de activa/reserva, copias y poder conservados al cargar'
        (qaq_dir/'RESULTADOS.json').write_text(qaq_json.dumps(dict(qa_armas_resultados),ensure_ascii=False,indent=2)+'\n')
    $ renpy.quit()
