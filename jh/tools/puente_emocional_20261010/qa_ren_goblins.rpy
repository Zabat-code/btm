# Copia aislada: elecciones reales, costes, límites, combate y guardar/cargar.
default qr_opciones = []
default qr_menus = []
default qr_textos = []
default qr_batallas = []
default qr_guardar_soborno = False
default qr_fallo_guardias = False
init 999 python:
    import json as _qr_json
    from pathlib import Path as _qr_Path
    _qr_doc = _qr_Path('/home/gerardo/Desktop/btm/jh/docs/ren_y_goblins_20261011/qa')
    _qr_doc.mkdir(parents=True,exist_ok=True)
    config.label_overrides['start'] = 'qr_inicio'
    config.label_overrides['_main_menu'] = 'qr_menu'
    def qr_say(event, interact=True, **kwargs):
        if event == 'show_done' and interact: renpy.show_screen('qr_say')
    config.all_character_callbacks.append(qr_say)
    def qr_avanzar():
        vista = renpy.get_screen('say')
        if vista: store.qr_textos.append(str(vista.scope.get('what','')))
        renpy.hide_screen('qr_say')
        renpy.end_interaction(True)
    def qr_interact():
        if renpy.get_screen('choice'): renpy.show_screen('qr_elegir')
    config.interact_callbacks.append(qr_interact)
    def qr_elegir():
        renpy.hide_screen('qr_elegir')
        vista = renpy.get_screen('choice')
        assert vista and store.qr_opciones
        if store.qr_guardar_soborno and not renpy.session.get('qr_soborno_guardado'):
            renpy.save('qa-ren-soborno')
            renpy.session['qr_soborno_guardado'] = True
            renpy.load('qa-ren-soborno')
        caption = store.qr_opciones.pop(0)
        items = vista.scope['items']
        item = next((i for i in items if i.caption == caption),None)
        assert item is not None, (caption,[i.caption for i in items])
        store.qr_menus.append([i.caption for i in items])
        if caption == 'Negociar el paso · 20 monedas':
            renpy.screenshot(str(_qr_doc/'ren_control_opciones.png'))
        return renpy.run(item.action)
    def qr_reset(grupo=('mira','dorian')):
        store.nivel = 10
        store.party_activa = list(grupo)
        store.recursos_party.clear(); store.caidos.clear(); store.estados_party.clear()
        store.player_don = 'fuego'; store.arma_elegida = 'corte'
        store.gameshark_god_mode = False; store.gameshark_one_hit = False
        store.gameshark_bypass_locks = False; store.ajuste_dificultad = 0
        store.campana_etapa = 'previa';store.current_node = 'puerta_montanas'
        store.flags['llegada_ciudadela'] = True
        store.flags['dorian_recuperado'] = True
        store.flags.pop('ren_control_salida',None)
        store.flags.pop('ren_control_salida_via',None)
        store.fugitivo_estado = 'en_ruta';store.fugitivo_identidad = True
        store.oro = 100; store.carisma = 1
        store.qr_guardar_soborno = False; store.qr_fallo_guardias = False
        limpiar_reparto()
    _qr_preparar = preparar_batalla
    def preparar_batalla(es,bg='bg_combate_bosque'):
        b = _qr_preparar(es,bg)
        b.auto = True
        store.qr_batallas.append([getattr(e,'db_id',None) for e in es])
        if store.qr_fallo_guardias:
            # Fixture de la rama de derrota; no es prueba de balance.
            for h in b.heroes:
                h.recibir_dano(h.hp + 1)
        return b
    def qr_bajas(cantidad, victoria=True):
        b = preparar_batalla([crear_enemigo_db('goblin_ratero') for _ in range(cantidad)])
        for e in b.enemies: e.recibir_dano(e.hp + 1)
        b.ganada = victoria
        contar_goblins_encargo(b)
        return b
screen qr_say():
    timer .05 action Function(qr_avanzar)
screen qr_elegir():
    timer .3 action Function(qr_elegir)
screen qr_pausa():
    timer .3 action Return(True)
label qr_menu:
    return
label qr_inicio:
    $ preferences.text_cps = 0
    $ qr_reset(('mira','elyra'))
    call revisar_eventos_ciudadela
    $ assert flags['ren_control_salida_via'] == 'elyra' and oro == 100 and not qr_batallas
    $ assert any('Beeee' in t for t in qr_textos)
    $ assert not reparto_conversacion
    $ qr_reset()
    $ oro = 20
    $ qr_guardar_soborno = True
    $ renpy.session.pop('qr_soborno_guardado',None)
    $ qr_opciones = ['Negociar el paso · 20 monedas']
    call control_salida_ren
    $ assert flags['ren_control_salida_via'] == 'soborno' and oro == 0 and not qr_opciones
    $ assert renpy.session.get('qr_soborno_guardado')
    call control_salida_ren
    $ assert oro == 0 and not resolver_control_ren('soborno')
    $ qr_reset()
    $ carisma = 6
    $ qr_opciones = ['Decir que es mi prima y vamos a visitar a su abuela política']
    call control_salida_ren
    $ assert flags['ren_control_salida_via'] == 'carisma' and oro == 100
    $ qr_reset()
    $ party_reserva = ['elyra']
    $ qr_opciones = ['Volver a la ciudad y preparar el viaje']
    call control_salida_ren
    $ assert current_node == 'muralla' and not flags.get('ren_control_salida') and fugitivo_estado == 'en_ruta'
    $ qr_reset(('mira','elyra'))
    $ caidos['elyra'] = True
    $ assert not elyra_en_control_ren()
    $ qr_opciones = ['Volver a la ciudad y preparar el viaje']
    call control_salida_ren
    $ assert not flags.get('ren_control_salida')
    $ qr_reset()
    $ oro = 19
    $ carisma = 5
    $ qr_opciones = ['Decir que es mi prima y vamos a visitar a su abuela política']
    call control_salida_ren
    $ assert flags['ren_control_salida_via'] == 'huida' and current_node == 'sendero_montana' and oro == 19
    $ assert qr_batallas[-1] == ['guardia_patrulla_ren']*3
    $ assert not any('Negociar el paso · 20 monedas' in m for m in qr_menus[-1:])
    $ assert any('inconscientes' in t for t in qr_textos)
    $ qr_reset()
    $ qr_fallo_guardias = True
    $ qr_opciones = ['Decir que es mi prima y vamos a visitar a su abuela política']
    call control_salida_ren
    $ assert not flags.get('ren_control_salida') and current_node == 'muralla' and not caidos
    $ assert combate_actual is None
    $ qr_reset()
    $ current_node = 'sendero_karmilla'
    $ gremio_encargos = {}
    $ gremio_goblins_derrotados = 0
    $ qr_bajas(3)
    $ assert gremio_goblins_derrotados == 0
    $ assert aceptar_encargo_gremio('goblins')
    $ assert diario_misiones_secundarias['gremio_goblins']['progreso'] == '0/10 goblins derrotados'
    $ qr_b1 = qr_bajas(3)
    $ contar_goblins_encargo(qr_b1)
    $ assert gremio_goblins_derrotados == 3 and estado_encargo_gremio('goblins') == 'aceptado'
    $ resolver_encargo_gremio('goblins')
    $ assert not cobrar_encargo_gremio('goblins')
    $ qr_bajas(3,False)
    $ assert gremio_goblins_derrotados == 6
    $ qr_bajas(3)
    $ assert gremio_goblins_derrotados == 9 and estado_encargo_gremio('goblins') == 'aceptado'
    $ qr_fallo_guardias = False
    call ejecutar_encargo_gremio('goblins')
    $ assert _return is None and gremio_goblins_derrotados == 10 and estado_encargo_gremio('goblins') == 'resuelto'
    $ assert qr_batallas[-1] == ['goblin_ratero','goblin_merodeador','goblin_ratero']
    $ qr_oro_antes = oro
    $ assert cobrar_encargo_gremio('goblins')
    $ assert oro == qr_oro_antes + 20 and not cobrar_encargo_gremio('goblins')
    $ qr_bajas(3)
    $ assert gremio_goblins_derrotados == 10
    call screen qr_pausa
    $ renpy.save('qa-goblins-cobrados') if not renpy.session.get('qr_goblins_cargados') else None
    if not renpy.session.get('qr_goblins_cargados'):
        $ renpy.session['qr_goblins_cargados'] = True
        $ renpy.load('qa-goblins-cobrados')
    $ assert estado_encargo_gremio('goblins') == 'cobrado' and gremio_goblins_derrotados == 10
    $ assert not cobrar_encargo_gremio('goblins') and oro == qr_oro_antes + 20
    $ (_qr_doc/'resultado.json').write_text(_qr_json.dumps({'resultado':'PASS','elyra_y_balido':True,'soborno_20_guardar_cargar':True,'carisma_6_pasa_5_pelea':True,'elyra_reserva_o_caida_no_interviene':True,'huida_y_derrota':True,'goblins_limite_10_pago_unico':True,'batallas':list(qr_batallas),'menus':list(qr_menus),'textos':list(qr_textos),'limites':'Combate ganado contra tres guardias y último grupo de goblins con CTB/IA reales y sin GameShark. Derrota de patrulla forzada solo para verificar esa rama; recuentos previos preparados para límites 0/3/6/9/10.'},ensure_ascii=False,indent=2))
    $ renpy.quit()
