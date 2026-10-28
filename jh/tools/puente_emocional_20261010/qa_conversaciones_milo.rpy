default qc_opciones = []
default qc_menus = []
default qc_textos = []
default qc_caso = ''
default qc_retornos_combo = []
default qc_cargada = False
init 999 python:
    import json as _qc_json
    from pathlib import Path as _qc_Path
    _qc_doc = _qc_Path('/home/gerardo/Desktop/btm/jh/docs/conversaciones_milo_20261011/qa')
    _qc_doc.mkdir(parents=True, exist_ok=True)
    config.label_overrides['start'] = 'qc_inicio'
    config.label_overrides['_main_menu'] = 'qc_menu'
    def qc_say(event, interact=True, **kwargs):
        if event == 'show_done' and interact:
            renpy.show_screen('qc_say_auto')
    config.all_character_callbacks.append(qc_say)
    def qc_avanzar():
        vista = renpy.get_screen('say')
        if vista:
            store.qc_textos.append(str(vista.scope.get('what','')))
        renpy.hide_screen('qc_say_auto')
        renpy.end_interaction(True)
    def qc_interaccion():
        if renpy.get_screen('choice') or renpy.get_screen('battle_combo_menu') or renpy.get_screen('campana_lista_opciones'):
            renpy.show_screen('qc_elegir')
    config.interact_callbacks.append(qc_interaccion)
    def qc_elegir():
        renpy.hide_screen('qc_elegir')
        if renpy.get_screen('battle_combo_menu'):
            assert store.qc_retornos_combo
            renpy.end_interaction(store.qc_retornos_combo.pop(0))
            return
        if renpy.get_screen('campana_lista_opciones'):
            vista = renpy.get_screen('campana_lista_opciones')
            assert store.qc_opciones
            opcion = store.qc_opciones.pop(0)
            store.qc_menus.append({'caso':store.qc_caso,'pantalla':'campana_lista_opciones','opcion':opcion})
            if opcion == 'Despedirse':
                despedir_conversacion()
                renpy.end_interaction(False)
            else:
                assert opcion in [valor for valor,texto in vista.scope['opciones']]
                renpy.end_interaction(opcion)
            return
        vista = renpy.get_screen('choice')
        assert vista is not None and store.qc_opciones, (store.qc_caso,store.qc_opciones)
        items = vista.scope['items']
        if store.qc_caso == 'milo' and not renpy.session.get('qc_menu_cargada'):
            renpy.save('qa-milo-en-menu')
            renpy.session['qc_menu_cargada'] = True
            renpy.load('qa-milo-en-menu')
        opcion = store.qc_opciones.pop(0)
        item = next((i for i in items if i.caption == opcion),None)
        assert item is not None, (store.qc_caso,opcion,[i.caption for i in items])
        store.qc_menus.append({'caso':store.qc_caso,'opciones':[i.caption for i in items],'elegida':opcion})
        if store.qc_caso == 'milo' and not (_qc_doc/'milo_menu.png').exists():
            renpy.screenshot(str(_qc_doc/'milo_menu.png'))
        return renpy.run(item.action)
    def qc_cargar():
        if store.sesion_conversacion and store.sesion_conversacion['npc'] == 'milo_orfanato':
            renpy.session['qc_menu_recuperado'] = True
        if getattr(store,'qc_guardada',False):
            renpy.session['qc_cargada'] = True
            store.qc_cargada = True
    config.after_load_callbacks.append(qc_cargar)
screen qc_say_auto():
    timer .05 action Function(qc_avanzar)
screen qc_elegir():
    timer .6 action Function(qc_elegir)
screen qc_pausa():
    timer .4 action Return(True)
label qc_menu:
    return
label qc_inicio:
    $ preferences.text_cps = 0
    $ renpy.session.pop('qc_menu_cargada',None)
    $ renpy.session.pop('qc_menu_recuperado',None)
    $ campana_etapa = 'previa'
    $ current_node = 'muelle_ciudadela'
    $ bloque = 'mañana'
    $ flags['llegada_ciudadela'] = True
    $ flags['viuda_despedida'] = False
    $ flags['viuda_flores_recogidas'] = False
    $ flags['viuda_flores_aceptadas'] = False
    $ qc_caso = 'rebeca'
    $ qc_opciones = ['¿Cómo era él?','¿Quieres que busque esas flores?','¿Cómo era él?','Despedirse']
    call conversacion_npc_ciudadela('viuda_marina')
    $ assert not qc_opciones and sesion_conversacion is None and not reparto_conversacion
    $ assert flags.get('viuda_flores_aceptadas')
    $ current_node = 'orfanato_ciudadela'
    $ qc_caso = 'milo'
    $ flags['milo_presentado'] = False
    $ flags['milo_historia_escuchada'] = False
    $ milo_tratamiento = 'sin_aceptar'
    $ qc_opciones = ['Escuchar su historia','Preguntar cómo ayudarlo','Quedarme un rato','Despedirse']
    call conversacion_npc_ciudadela('milo_orfanato')
    $ assert not qc_opciones and milo_tratamiento == 'consulta' and not reparto_conversacion
    $ assert diario_misiones_secundarias['milo_ventana']['titulo'] == 'Sombreros de paja'
    $ assert abs(perfil_interlocutor('milo_orfanato')[1] - .46) < .001
    $ assert not any('carros rojos' in t or 'Ese es rojo' in t for t in qc_textos)
    $ current_node = 'gremio'
    $ qc_caso = 'irene_submenu'
    $ flags['irene_bienvenida'] = True
    $ qc_opciones = [next(t for t,v in opciones_irene() if v == ('personal','libros')),'Ahora no','Despedirse']
    call conversacion_npc_ciudadela('irene')
    $ assert not qc_opciones and not flags.get('ysolda_libros_aceptados') and sesion_conversacion is None
    $ current_node = 'barrio_refugiados'
    $ qc_caso = 'mira_submenu'
    $ flags['mira_refugio_delicado_visto'] = True
    $ qc_opciones = ['¿Pensaste en volver a Aldenbrock?','Todavía no puedo prometerlo','Despedirse']
    call conversacion_npc_ciudadela('mira')
    $ assert not qc_opciones and sesion_conversacion is None
    $ current_node = 'coliseo'
    $ qc_caso = 'npc_sin_temas'
    $ qc_opciones = ['Despedirse']
    call conversacion_npc_ciudadela('gorrak')
    $ assert not qc_opciones and sesion_conversacion is None
    $ current_node = 'puerto_ballenar'
    $ qc_caso = 'ballenar'
    $ qc_opciones = ['¿Qué sabes del mar?','¿Conoces a la secta?','Despedirse']
    call conversacion_npc_ballenar('aldous')
    $ assert not qc_opciones and sesion_conversacion is None
    $ current_node = 'forja'
    $ qc_caso = 'aldea_arma_y_temas'
    $ flags['bram_cumpleanos_hablado'] = True
    $ flags['bram_etapa1'] = True
    $ flags['arma_inicial'] = False
    $ qc_opciones = ['Espada — Corte (FUE +4, AGI +2)','¿Qué es un Don?','Despedirse']
    call conversacion_npc('bram')
    $ assert not qc_opciones and flags['arma_inicial'] and sesion_conversacion is None
    $ current_node = 'casa_karmilla_interior'
    $ karmilla_tanda = 'cena'
    $ qc_caso = 'karmilla'
    $ qc_opciones = ['¿Vive sola?','¿Cómo llegamos a la Ciudadela?','Despedirse']
    call karmilla_conversacion_casa
    $ assert not qc_opciones and sesion_conversacion is None
    $ current_node = 'muelle_ballenar' 
    $ campana_etapa = 'ballenar'
    $ qc_caso = 'campana'
    $ qc_opciones = ['charla','charla','Despedirse']
    call campana_conversacion('amaro_ballenar')
    $ assert not qc_opciones and sesion_conversacion is None
    $ campana_etapa = 'previa'
    $ current_node = 'orfanato_ciudadela'
    python:
        # Regresión del retorno bool comunicado por Gerardo.
        nivel = 15
        player_don = 'agua'
        party_activa = ['mira']
        recursos_party.clear()
        caidos.clear()
        tecnicas_desbloqueadas.append('kael_mira_auxilios') if 'kael_mira_auxilios' not in tecnicas_desbloqueadas else None
        combate_actual = preparar_batalla([crear_enemigo_db('cabra_pizarra',8)])
        b = combate_actual
        actor = b.heroes[0]
        combos = combos_disponibles(actor)
        assert combos
        qc_retornos_combo = [True, False, {'id':'inexistente'}, combos[0]]
        recursos_antes = [(h.hp,h.mp,h.ctb,getattr(h,'turnos_combo_pendientes',0)) for h in b.heroes]
        for intento in range(3):
            assert elegir_combo_combate(actor, combos) is None
            assert recursos_antes == [(h.hp,h.mp,h.ctb,getattr(h,'turnos_combo_pendientes',0)) for h in b.heroes]
        assert elegir_combo_combate(actor, combos)['id'] == combos[0]['id']
        assert recursos_antes == [(h.hp,h.mp,h.ctb,getattr(h,'turnos_combo_pendientes',0)) for h in b.heroes]
        combate_actual = None
        # Guardada histórica: actualizar título sin reiniciar la misión.
        diario_misiones_secundarias['milo_ventana']['titulo'] = 'Los carros rojos'
        qc_guardada = True
        renpy.session.pop('qc_cargada',None)
    call screen qc_pausa
    $ renpy.save('qa-milo-conversaciones')
    if not renpy.session.get('qc_cargada'):
        $ renpy.load('qa-milo-conversaciones')
    $ assert qc_cargada and renpy.session.get('qc_menu_recuperado')
    $ assert sum('Mi marido era marinero' in t for t in qc_textos) == 1
    $ assert diario_misiones_secundarias['milo_ventana']['titulo'] == 'Sombreros de paja'
    $ assert milo_tratamiento == 'consulta'
    $ (_qc_doc/'resultado.json').write_text(_qc_json.dumps({'resultado':'PASS','menus':list(qc_menus),'combo_bool_cancelado_sin_costes':True,'milo_guardar_cargar':True,'guardar_cargar_dentro_de_conversacion':True,'textos':list(qc_textos)},ensure_ascii=False,indent=2))
    $ renpy.quit()
