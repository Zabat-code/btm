# Ejecuta la llegada real; no instala esta prueba en game de JH.
default ql_fotos = []
init 999 python:
    from pathlib import Path as _ql_Path
    import json as _ql_json
    _ql_doc = _ql_Path('/home/gerardo/Desktop/btm/jh/docs/entrada_ciudadela_lados_20261011/qa')
    _ql_doc.mkdir(parents=True, exist_ok=True)
    config.label_overrides['start'] = 'ql_inicio'
    config.label_overrides['_main_menu'] = 'ql_menu'
    config.label_overrides['ciudadela_loop'] = 'ql_fin'
    def ql_foto():
        limites = {}
        for pid in reparto_conversacion:
            rect = renpy.get_image_bounds(etiqueta_interlocutor(pid))
            assert rect is not None
            x,y,w,h = rect
            if pid in ('soldado','elyra'):
                assert x >= 11 and x+w <= 629, (pid,rect)
            if pid == 'soldado': assert abs(x-12) < 1
            if pid == 'elyra': assert abs(x+w-628) < 1
            if pid == 'p': assert abs(x+w/2-960) < 1
            limites[pid] = rect
        vista = renpy.get_screen('say')
        archivo = 'dialogo-%02d.png' % len(store.ql_fotos)
        assert renpy.screenshot(str(_ql_doc/archivo))
        store.ql_fotos.append({'archivo':archivo, 'texto':str(vista.scope.get('what','')), 'limites':limites})
    def ql_say(event, interact=True, **kwargs):
        if event == 'show_done' and interact:
            renpy.show_screen('ql_auto')
    config.all_character_callbacks.append(ql_say)
screen ql_auto():
    timer .6 action [Function(ql_foto), Hide('ql_auto'), Function(renpy.end_interaction, True)]
label ql_menu:
    return
label ql_inicio:
    $ preferences.text_cps = 0
    $ combate_actual = None
    $ player_name = 'Kael'
    jump capitulo_ciudadela
label ql_fin:
    $ assert len(ql_fotos) == 7 and not puesta_dialogo and not reparto_conversacion
    $ assert flags['llegada_ciudadela'] and current_node == 'puertas_ciudadela'
    $ (_ql_doc/'resultado.json').write_text(_ql_json.dumps({'resultado':'PASS', 'capturas':ql_fotos, 'puesta_liberada':True},ensure_ascii=False,indent=2)+'\n')
    $ renpy.quit()
