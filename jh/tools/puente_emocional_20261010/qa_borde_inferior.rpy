# Instalar únicamente en /tmp/jh-dialogos-borde-20261011/game.
default qb_archivo = "entrada"
default qb_resultados = []
default qb_cargada = False

init 999 python:
    from pathlib import Path as _qb_Path
    import json as _qb_json
    _qb_doc = _qb_Path('/home/gerardo/Desktop/btm/jh/docs/dialogos_borde_20261011/qa')
    _qb_doc.mkdir(parents=True, exist_ok=True)
    config.label_overrides['start'] = 'qb_inicio'
    config.label_overrides['_main_menu'] = 'qb_menu'

    def qb_foto():
        limites = {}
        for pid in reparto_conversacion:
            rect = renpy.get_image_bounds(etiqueta_interlocutor(pid))
            assert rect is not None
            x, y, w, h = rect
            # El borde del sprite queda bajo el borde de pantalla, aun sin say.
            assert y + h >= config.screen_height, (pid, rect)
            if store.qb_archivo != 'entrada':
                centro = posiciones_conversacion[pid]
                assert abs(x+w/2.0-centro) < 1, (pid, rect)
                assert x >= (0 if centro < 640 else 640)-1
                assert x+w <= (640 if centro < 640 else 1280)+1
            limites[pid] = rect
        assert renpy.screenshot(str(_qb_doc/(store.qb_archivo+'.png')))
        store.qb_resultados.append({'archivo':store.qb_archivo+'.png', 'limites':limites,
            'say_visible':bool(renpy.get_screen('say'))})

    def qb_say(event, interact=True, **kwargs):
        if event == 'show_done' and interact:
            renpy.show_screen('qb_foto_say')
    config.all_character_callbacks.append(qb_say)
    def qb_despues_cargar():
        store.qb_cargada = True
    config.after_load_callbacks.append(qb_despues_cargar)

screen qb_foto_say():
    timer .6 action [Function(qb_foto), Hide('qb_foto_say'), Function(renpy.end_interaction, True)]

screen qb_foto_pausa():
    timer .35 action [Function(qb_foto), Hide('qb_foto_pausa'), Return(True)]

screen qb_menu_auto():
    timer .6 action [Function(qb_foto), Hide('qb_menu_auto'), Function(renpy.end_interaction, 0)]

label qb_menu:
    return

label qb_inicio:
    $ preferences.text_cps = 0
    $ player_name = 'Kael'
    $ combate_actual = None
    scene bg_forja_interior
    $ reparto_conversacion[:] = ['p', 'bram']
    $ imagenes_conversacion.update({'p': 'prota neutral', 'bram':'bram1'})
    $ presentar_reparto_dialogo('bram')
    call screen qb_foto_pausa
    $ qb_archivo = 'dialogo'
    bram "Cada arma tiene su equilibrio. Elige con cuál quieres practicar."
    $ qb_archivo = 'menu-armas'
    window hide
    show screen qb_menu_auto
    $ renpy.display_menu([('Espada — Corte (FUE +4, AGI +2)',0), ('Lanza — Punzante (FUE +2, PER +4)',1), ('Maza — Mazas (FUE +5, DEF +2)',2), ('Hacha — Impacto (FUE +6, VIT +2)',3)])
    $ qb_archivo = 'tras-carga'
    python:
        if not qb_cargada:
            renpy.save('qa-borde')
            renpy.load('qa-borde')
    bram "Bien. Probemos su peso."
    scene bg_gremio_aventureros
    show mira neutral at sprite_dialogo
    show dorian neutral at sprite_dialogo
    show theron neutral at sprite_dialogo
    $ qb_archivo = 'trio'
    theron "Los tres conservamos nuestras posiciones y el hablante queda delante."
    $ (_qb_doc/'resultado.json').write_text(_qb_json.dumps({'resultado':'PASS', 'capturas':qb_resultados, 'carga':qb_cargada}, ensure_ascii=False, indent=2)+'\n')
    $ renpy.quit()
