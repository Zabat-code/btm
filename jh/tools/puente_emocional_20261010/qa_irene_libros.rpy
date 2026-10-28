default qi_fotos = []
default qi_opciones = [('personal','libros'), 1, ('salir',None)]
init 999 python:
    import json as _qi_json
    from pathlib import Path as _qi_Path
    _qi_doc = _qi_Path('/home/gerardo/Desktop/btm/jh/docs/plaza_restaurada_20261011/qa_irene')
    _qi_doc.mkdir(parents=True, exist_ok=True)
    config.label_overrides['start'] = 'qi_inicio'
    config.label_overrides['_main_menu'] = 'qi_menu'
    def qi_foto():
        vista = renpy.get_screen('say')
        assert isinstance(vista.scope['_dialogo_alto'], int)
        assert renpy.showing(NODOS['gremio']['bg'])
        archivo = 'dialogo-%02d.png' % len(store.qi_fotos)
        renpy.screenshot(str(_qi_doc / archivo))
        store.qi_fotos.append({'archivo':archivo,'texto':str(vista.scope.get('what','')),'alto':vista.scope['_dialogo_alto']})
    def qi_say(event, interact=True, **kwargs):
        if event == 'show_done' and interact: renpy.show_screen('qi_auto')
    config.all_character_callbacks.append(qi_say)
    def qi_interaccion():
        if renpy.get_screen('choice') and store.qi_opciones:
            renpy.show_screen('qi_elegir')
    config.interact_callbacks.append(qi_interaccion)
    def qi_elegir():
        renpy.hide_screen('qi_elegir')
        renpy.end_interaction(store.qi_opciones.pop(0))
screen qi_auto():
    timer .5 action [Function(qi_foto), Hide('qi_auto'), Function(renpy.end_interaction, True)]
screen qi_elegir():
    timer .3 action Function(qi_elegir)
screen qi_pausa():
    timer .5 action Return(True)
label qi_menu:
    return
label qi_inicio:
    $ preferences.text_cps = 0
    $ campana_etapa = 'previa'
    $ current_node = 'gremio'
    $ bloque = 'mañana'
    $ dia_ciudadela = 2
    $ flags['llegada_ciudadela'] = True
    $ flags['irene_bienvenida'] = True
    call conversacion_npc_ciudadela('irene')
    $ assert not reparto_conversacion
    scene expression NODOS[current_node]['bg']
    show screen nodo_screen(current_node)
    call screen qi_pausa
    $ renpy.screenshot(str(_qi_doc / 'regreso_nodo.png'))
    hide screen nodo_screen
    python:
        assert any('Ysolda dejó dos libros' in x['texto'] for x in qi_fotos)
        assert any('perder un libro' in x['texto'] for x in qi_fotos)
        (_qi_doc / 'resultado.json').write_text(_qi_json.dumps({'resultado':'PASS','capturas':list(qi_fotos),'regreso_nodo':True},ensure_ascii=False,indent=2))
    $ renpy.quit()
