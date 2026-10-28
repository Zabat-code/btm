default qb_fotos = []
init 999 python:
    import json as _qb_json
    from pathlib import Path as _qb_Path
    _qb_doc = _qb_Path('/home/gerardo/Desktop/btm/jh/docs/plaza_restaurada_20261011/qa_boche')
    _qb_doc.mkdir(parents=True, exist_ok=True)
    config.label_overrides['start'] = 'qb_inicio'
    config.label_overrides['_main_menu'] = 'qb_menu'
    def qb_foto():
        vista = renpy.get_screen('say')
        assert isinstance(vista.scope['_dialogo_alto'], int)
        assert renpy.showing(NODOS[store.current_node]['bg'])
        assert sorted(store.reparto_conversacion) == ['p','sacerdote_ciudadela','ysolda']
        for tag in ('sacerdote_escena','ysolda_escena','npc_ciudad','prota_ciudad'):
            assert not renpy.showing(tag), tag
        assert sum(tag.startswith('sacerdote') for tag in renpy.get_showing_tags()) == 1
        if str(vista.scope.get('what','')) == 'El sacerdote aprieta la mandíbula.':
            archivo = store.current_node + '.png'
            renpy.screenshot(str(_qb_doc/archivo))
            store.qb_fotos.append(archivo)
    def qb_say(event, interact=True, **kwargs):
        if event == 'show_done' and interact: renpy.show_screen('qb_auto')
    config.all_character_callbacks.append(qb_say)
screen qb_auto():
    timer .2 action [Function(qb_foto), Hide('qb_auto'), Function(renpy.end_interaction, True)]
label qb_menu:
    return
label qb_inicio:
    $ preferences.text_cps = 0
    $ campana_etapa = 'previa'
    $ combate_actual = None
    $ flags['llegada_ciudadela'] = True
    $ current_node = 'barrio_refugiados'
    $ iniciar_conversacion_nodo('ysolda')
    call evento_sacerdote_clasista
    $ assert set(reparto_conversacion) == {'p','ysolda'}
    $ limpiar_reparto()
    $ current_node = 'templo_refugio'
    $ iniciar_conversacion_nodo('sacerdote_ciudadela')
    call evento_sacerdote_clasista
    $ assert set(reparto_conversacion) == {'p','sacerdote_ciudadela'}
    $ limpiar_reparto()
    $ assert len(qb_fotos) == 2
    $ (_qb_doc/'resultado.json').write_text(_qb_json.dumps({'resultado':'PASS','capturas':list(qb_fotos),'un_sacerdote_y_ysolda':True,'sin_aliases_duplicados':True,'interlocutor_restaurado':True},ensure_ascii=False,indent=2))
    $ renpy.quit()
