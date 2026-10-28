# Solo en la copia temporal; escenas de prueba con personajes del juego.
default qe_fotos = []
default qe_frames = []
default qe_intro = ""
default qe_modo = "fotos"
default qe_cargada = False
default qe_centro_previo = {}

init 999 python:
    from pathlib import Path as _qe_Path
    import json as _qe_json
    import time as _qe_time
    _qe_doc = _qe_Path('/home/gerardo/Desktop/btm/jh/docs/dialogos_entrada_20261010/qa')
    _qe_doc.mkdir(parents=True, exist_ok=True)
    config.label_overrides['start'] = 'qe_inicio'
    config.label_overrides['_main_menu'] = 'qe_menu'
    config.label_overrides['interactuar_npc'] = 'qe_dorian'
    config.label_overrides['dialogo_mira_ciudadela'] = 'qe_grupo'

    _qe_entrada_anterior = iniciar_conversacion_nodo
    def iniciar_conversacion_nodo(npc):
        store.qe_intro = npc
        renpy.show_screen('qe_grabar_entrada')
        _qe_entrada_anterior(npc)
        renpy.hide_screen('qe_grabar_entrada')
        store.qe_intro = ''

    def qe_grabar():
        if not store.qe_intro:
            return
        i = len(store.qe_frames)
        archivo = 'entrada-%s-%03d.png' % (store.qe_intro, i)
        rects = {p: renpy.get_image_bounds(etiqueta_interlocutor(p)) for p in store.reparto_conversacion}
        assert not renpy.get_screen('nodo_screen')
        assert renpy.screenshot(str(_qe_doc / archivo))
        store.qe_frames.append({'archivo': archivo, 'npc': store.qe_intro, 't': _qe_time.monotonic(), 'rects': rects})

    def qe_foto():
        rects = {}
        capas = dict(renpy.get_zorder_list('master'))
        for p in store.reparto_conversacion:
            rect = renpy.get_image_bounds(etiqueta_interlocutor(p))
            assert rect is not None, (p, store.qe_archivo)
            x, y, w, h = rect
            centro = store.posiciones_conversacion[p]
            assert abs(x + w/2.0 - centro) < 1, (p, rect, centro)
            assert abs(y-10) < 1 and y+h < 582, (p, rect)
            lado = centro < 640
            assert x >= (-1 if lado else 639) and x+w <= (641 if lado else 1281), (p, rect)
            rects[p] = rect
        if store.qe_habla:
            z = capas[etiqueta_interlocutor(store.qe_habla)]
            assert all(z > capas[etiqueta_interlocutor(p)] for p in store.reparto_conversacion if p != store.qe_habla)
        if store.qe_estables:
            assert store.qe_centro_previo == dict(store.posiciones_conversacion), (store.qe_centro_previo, store.posiciones_conversacion)
        else:
            store.qe_centro_previo = dict(store.posiciones_conversacion)
        assert renpy.screenshot(str(_qe_doc / (store.qe_archivo+'.png')))
        store.qe_fotos.append({'archivo':store.qe_archivo+'.png', 'habla':store.qe_habla, 'centros':dict(store.posiciones_conversacion), 'pesos':dict(store.prioridades_dialogo), 'rects':rects, 'capas':capas})

    def qe_say(event, interact=True, **kwargs):
        if event == 'show_done' and interact and store.qe_modo == 'fotos':
            renpy.show_screen('qe_foto')
    config.all_character_callbacks.append(qe_say)

    def qe_carga():
        if store.qe_modo == 'carga':
            store.qe_cargada = True
            assert dict(store.posiciones_conversacion) == store.qe_centro_previo
            (_qe_doc/'carga-pass.txt').write_text('PASS: guardar/cargar conserva pesos, posiciones y reparto.\n')
    config.after_load_callbacks.append(qe_carga)

screen qe_grabar_entrada():
    timer .03 repeat True action Function(qe_grabar)

screen qe_foto():
    timer .62 action [Function(qe_foto), Hide('qe_foto'), Function(renpy.end_interaction, True)]

screen qe_nodo(npc, archivo):
    timer .35 action [Function(renpy.screenshot, str(_qe_doc/(archivo+'.png'))), Hide('qe_nodo'), Return(('npc',npc))]

screen qe_checkpoint():
    timer .05 action Return(True)

label qe_menu:
    return

label qe_inicio:
    $ preferences.text_cps = 0
    $ player_name = 'Kael'
    $ combate_actual = None
    $ qe_cargada = False
    $ current_node = 'casa_dorian'
    $ bloque = 'manana'
    scene expression NODOS[current_node]['bg']
    show screen qe_nodo('dorian','nodo-cuerpo-completo')
    call screen nodo_screen(current_node)
    $ assert _return == ('npc','dorian')
    call conversacion_npc('dorian')
    $ assert not reparto_conversacion and not imagenes_conversacion and not prioridades_dialogo
    show screen qe_nodo('dorian','nodo-regreso')
    call screen nodo_screen(current_node)
    $ current_node = 'barrio_refugiados'
    $ flags['llegada_ciudadela'] = True
    scene expression NODOS[current_node]['bg']
    show screen qe_nodo('mira','nodo-ciudadela')
    call screen nodo_screen(current_node)
    $ assert _return == ('npc','mira')
    call conversacion_npc_ciudadela('mira')
    $ assert not reparto_conversacion and not posiciones_conversacion and not prioridades_dialogo
    call qe_espejo
    call qe_proporciones
    call qe_puesta
    $ qe_modo = 'fin'
    python:
        for npc in ('dorian','mira'):
            frames = [f for f in qe_frames if f['npc']==npc]
            assert any(not f['rects'] for f in frames), ('falta fondo vacío',npc)
            movimiento = [f for f in frames if 'p' in f['rects'] and npc in f['rects']]
            assert movimiento, npc
            primero, ultimo = movimiento[0]['rects'], movimiento[-1]['rects']
            assert primero[npc][0]+primero[npc][2]/2 < ultimo[npc][0]+ultimo[npc][2]/2, npc
            assert primero['p'][0]+primero['p'][2]/2 > ultimo['p'][0]+ultimo['p'][2]/2, npc
        (_qe_doc/'resultado.json').write_text(_qe_json.dumps({'resultado':'PASS', 'capturas':qe_fotos, 'entrada':qe_frames, 'carga':qe_cargada,
            'regla':'Cuerpo entero en nodos, fondo vacío, entrada desde ambos bordes, retratos contenidos, grupos por peso y hablante al frente sin desplazarse.'},ensure_ascii=False,indent=2)+'\n')
    $ renpy.quit()

label qe_dorian(npc):
    $ qe_archivo = 'duo-dorian'
    $ qe_habla = 'dorian'
    $ qe_estables = False
    dorian 'Estoy listo. Podemos salir cuando quieras.'
    $ assert posiciones_conversacion == {'p':960.0,'dorian':320.0}
    $ qe_archivo = 'duo-kael'
    $ qe_habla = 'p'
    $ qe_estables = True
    p neutral 'Primero revisemos el camino.'
    $ qe_archivo = 'duo-dorian-feliz'
    $ qe_habla = 'dorian'
    dorian feliz 'Entonces te espero aquí.'
    return

label qe_grupo:
    $ qe_archivo = 'mira-sola'
    $ qe_habla = 'mira'
    $ qe_estables = False
    mira 'Kael, necesitamos organizarnos.'
    show theron neutral at sprite_dialogo
    $ qe_archivo = 'dos-izquierda'
    $ qe_habla = 'theron'
    theron 'Déjenme revisar primero el mapa.'
    show dorian neutral at sprite_dialogo
    $ qe_archivo = 'trio-theron'
    $ qe_estables = False
    theron 'La ruta sigue por el bosque.'
    $ assert prioridades_dialogo['theron'] > prioridades_dialogo['mira'] > prioridades_dialogo['dorian']
    $ assert posiciones_conversacion['mira'] < posiciones_conversacion['dorian'] < posiciones_conversacion['theron'] < 640
    $ assert posiciones_conversacion['dorian'] == 320
    $ qe_archivo = 'trio-mira'
    $ qe_habla = 'mira'
    $ qe_estables = True
    mira 'Voy contigo. Dorian, quédate cerca.'
    $ qe_archivo = 'trio-dorian'
    $ qe_habla = 'dorian'
    dorian 'Los sigo.'
    $ qe_archivo = 'trio-kael'
    $ qe_habla = 'p'
    p neutral 'Vamos juntos.'
    $ qe_archivo = 'trio-theron-feliz'
    $ qe_habla = 'theron'
    theron feliz 'Tenemos todo preparado.'
    $ qe_modo = 'carga'
    call screen qe_checkpoint
    if not qe_cargada:
        $ renpy.save('qa-entrada-posiciones')
        $ limpiar_reparto()
        $ renpy.load('qa-entrada-posiciones')
    $ qe_modo = 'fotos'
    $ qe_archivo = 'trio-tras-carga'
    theron 'El mapa y el grupo siguen aquí.'
    hide dorian
    $ qe_archivo = 'sale-dorian'
    $ qe_estables = False
    theron 'Dorian nos espera afuera.'
    $ assert 'dorian' not in reparto_conversacion and 'dorian' not in imagenes_conversacion
    return

label qe_espejo:
    scene bg_casa_karmilla_exterior
    show karmilla_civil at sprite_dialogo
    show mira neutral at sprite_dialogo
    show dorian neutral at sprite_dialogo
    $ qe_archivo = 'espejo-kael'
    $ qe_habla = 'p'
    $ qe_estables = False
    p neutral 'Estamos todos. Podemos hablar aquí.'
    $ assert prioridades_dialogo['p'] > prioridades_dialogo['mira'] > prioridades_dialogo['dorian']
    $ assert posiciones_conversacion['p'] < posiciones_conversacion['dorian'] < posiciones_conversacion['mira'], (dict(posiciones_conversacion), {pid: perfil_interlocutor(pid) for pid in reparto_conversacion}, dict(prioridades_dialogo))
    $ assert posiciones_conversacion['dorian'] == 960
    $ qe_archivo = 'espejo-mira'
    $ qe_habla = 'mira'
    $ qe_estables = True
    mira 'Te escuchamos.'
    $ qe_archivo = 'espejo-dorian'
    $ qe_habla = 'dorian'
    dorian 'Yo también.'
    $ qe_archivo = 'espejo-karmilla'
    $ qe_habla = 'karmilla'
    karmilla 'Ahora pueden descansar.'
    $ qe_archivo = 'espejo-kael-dos'
    $ qe_habla = 'p'
    p neutral 'Gracias por recibirnos.'
    $ qe_archivo = 'espejo-mira-dos'
    $ qe_habla = 'mira'
    mira 'Lo necesitábamos.'
    $ qe_archivo = 'espejo-kael-tres'
    $ qe_habla = 'p'
    p neutral 'La lluvia sigue afuera.'
    return

label qe_proporciones:
    scene bg_orfanato
    $ qe_archivo = 'nino'
    $ qe_habla = 'milo_orfanato'
    $ qe_estables = False
    milo_orfanato '¿Te quedas un rato?'
    $ assert perfil_interlocutor('milo_orfanato')[1] == .574
    scene bg_herreria_thrain
    $ qe_archivo = 'enano'
    $ qe_habla = 'thrain'
    thrain 'Vamos a trabajar.'
    $ assert perfil_interlocutor('thrain')[1] == .6396
    scene bg_puerto_ballenar
    $ qe_archivo = 'marcador'
    $ qe_habla = 'vec_bal_neris'
    vec_bal_neris 'Todavía soy un marcador de trabajo.'
    return

label qe_puesta:
    scene bg_puente_troll
    show mira neutral at sprite_dialogo
    show dorian neutral at sprite_dialogo
    $ puesta_dialogo = {'mira':850,'dorian':650,'p':1060}
    $ qe_modo = 'puesta'
    mira 'Ten cuidado, Dorian.'
    $ renpy.pause(.6)
    $ assert posiciones_conversacion == puesta_dialogo
    $ limpiar_reparto()
    return
