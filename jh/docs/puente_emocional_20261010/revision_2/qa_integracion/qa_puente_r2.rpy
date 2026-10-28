# Solo en la copia temporal: utiliza las pantallas y los encuentros reales.
default qf_fotos = []
default qf_clicks = []
default qf_cargada = False
default qf_story = False
default qf_story_batallas = []
default qf_paneles = []
default qf_panel_cargada = False

init 999 python:
    from pathlib import Path as _qf_Path
    import json as _qf_json
    from renpy.test.testfocus import focus_from_displayable as _qf_focus
    from renpy.test.testmouse import click_mouse as _qf_click_mouse
    _qf_doc = _qf_Path('/home/gerardo/Desktop/btm/jh/docs/puente_emocional_20261010/revision_2/qa_integracion')
    config.label_overrides['start'] = 'qf_inicio'
    config.label_overrides['_main_menu'] = 'qf_menu'

    def qf_rect(pantalla, ident):
        d = renpy.get_displayable(pantalla, ident)
        assert d is not None, (pantalla, ident)
        f = _qf_focus(d)
        assert f is not None, (pantalla, ident)
        return f.x, f.y, f.w, f.h

    def qf_foto(nombre):
        b = store.combate_actual
        rects, fichas = {}, {}
        for lado, grupo in (('enemigo',b.enemies),('heroe',b.heroes)):
            for i, c in enumerate(grupo):
                if not c.vivo and not reaccion_activa(c):
                    continue
                x,y,w,h = qf_rect('battle_hud','combate-%s-%d' % (lado,i))
                centro = posicion_enemigo_combate(i,b) if lado == 'enemigo' else posicion_heroe_combate(i,b)
                assert abs(x+w/2.0-centro) < 1.1, (lado,i,(x,y,w,h),centro)
                assert x >= (0 if lado == 'enemigo' else 639) and x+w <= (641 if lado == 'enemigo' else 1281), (lado,i,(x,y,w,h))
                assert y >= 70 and y+h <= 541, (lado,i,(x,y,w,h))
                rects['%s-%d' % (lado,i)] = [x,y,w,h]
                if lado == 'enemigo':
                    ficha = renpy.get_displayable('battle_hud','combate-ficha-enemigo-%d' % i)
                    assert (ficha is not None) == mostrar_recursos_enemigo(c)
                    fichas[str(i)] = bool(ficha)
        assert renpy.screenshot(str(_qf_doc/(nombre+'.png')))
        store.qf_fotos.append({'archivo':nombre+'.png','fondo':b.bg_combate,'rects':rects,'fichas':fichas,
            'previos':[getattr(e,'encuentros_previos',None) for e in b.enemies]})

    def qf_pulsar(pantalla, i):
        lado = 'enemigo' if pantalla == 'battle_target' else 'heroe'
        x,y,w,h = qf_rect(pantalla,'combate-objetivo-%s-%d' % (lado,i))
        centro = posicion_enemigo_combate(i,store.combate_actual) if lado == 'enemigo' else posicion_heroe_combate(i,store.combate_actual)
        assert abs(x+w/2.0-centro) < 2, (lado,i,(x,y,w,h),centro)
        store.qf_clicks.append({'pantalla':pantalla,'indice':i,'rect':[x,y,w,h]})
        _qf_click_mouse(1,int(centro),int(y+h*.70))

    def qf_carga():
        if renpy.session.get('qf_panel_pendiente'):
            renpy.session['qf_panel_pendiente'] = False
            renpy.session['qf_panel_cargada'] = True
            store.qf_panel_cargada = True
            assert store.dialogo_ilustrado
            assert store.audio_puente_fase == 'distraccion'
            # Al cargar, Ren'Py retoma primero el scene anterior al say.
            # Comprobar la imagen cuando ese say vuelve a renderizarse.
            return
        if store.qf_modo == 'carga':
            store.qf_cargada = True
            assert store.bestiario_encuentros == store.qf_antes_carga
            assert not any(mostrar_recursos_enemigo(e) for e in store.combate_actual.enemies)
            (_qf_doc/'carga-pass.txt').write_text('PASS: cargar conserva el primer encuentro sin ficha y no incrementa el contador.\n')
    config.after_load_callbacks.append(qf_carga)

    _qf_preparar_base = preparar_batalla
    def preparar_batalla(enemigos,bg='bg_combate_bosque'):
        b = _qf_preparar_base(enemigos,bg)
        if store.qf_story:
            store.qf_story_batallas.append({'fondo':bg,'nombres':[e.nombre for e in enemigos]})
            b.auto = True
            for e in b.enemies:
                e.hp = 1
                e.ctb = 100000
            for h in b.heroes:
                h.hp = h.hp_max
                h.ctb = 0
            if any(e.img == 'troll1' for e in b.enemies):
                assert bg == 'bg_bosque_gris'
                assert not any(mostrar_recursos_enemigo(e) for e in b.enemies)
                renpy.show_screen('battle_hud')
                renpy.show_screen('qf_historia_foto')
                renpy.pause(.55,hard=True)
                renpy.hide_screen('qf_historia_foto')
        return b

    def qf_say(event,interact=True,**kwargs):
        if store.qf_story and event == 'show_done' and interact:
            if store.dialogo_ilustrado:
                archivo, linea = renpy.get_filename_line()
                renpy.show_screen('qf_panel_foto',linea=linea)
            else:
                renpy.show_screen('qf_historia_avanzar')
    config.all_character_callbacks.append(qf_say)

    def qf_panel_foto(linea):
        attrs = renpy.get_attributes('puente')
        fases = dict(previa='distraccion',hacha='distraccion',arbol='distraccion',persecucion='distraccion',golpe='distraccion',caida='caida',manos='duelo',duelo='duelo')
        assert attrs and store.audio_puente_fase == fases[attrs[0]]
        tema, _, ambiente, _, _ = AUDIO_PUENTE_FASES[store.audio_puente_fase]
        assert store.audio_requested.get('music') == AUDIO_MUSIC.get(tema)
        assert store.audio_requested.get('ambience') == AUDIO_AMBIENCE.get(ambiente)
        assert attrs and store.dialogo_ilustrado
        assert not store.reparto_conversacion
        assert not any(renpy.showing(tag) for tag in ('prota','prota1','mira','dorian'))
        if linea not in [p['linea'] for p in store.qf_paneles]:
            nombre = 'puente-%02d-%s.png' % (len(store.qf_paneles)+1,attrs[0])
            assert renpy.screenshot(str(_qf_doc/nombre))
            store.qf_paneles.append({'linea':linea,'escena':attrs[0],'archivo':nombre,'audio':store.audio_puente_fase})
        store.qf_panel_cargada = bool(renpy.session.get('qf_panel_cargada'))
        if attrs == ('arbol',) and store.qf_panel_cargada:
            assert store.dialogo_ilustrado and store.audio_puente_fase == 'distraccion'
            (_qf_doc/'carga-panel-pass.txt').write_text('PASS: cargar restaura la ilustracion, el dialogo normal y el audio de distraccion.\n')
        if attrs == ('arbol',) and not store.qf_panel_cargada:
            # El motor vuelve al inicio del say al cargar. El control de esta
            # prueba debe sobrevivir a ese rollback; el estado del juego no.
            renpy.session['qf_panel_pendiente'] = True
            renpy.save('qf-panel')
            store.dialogo_ilustrado = False
            audio_puente_cambiar('huida')
            renpy.load('qf-panel')
        renpy.hide_screen('qf_panel_foto')
        renpy.end_interaction(True)

    def qf_historia_tick():
        if renpy.get_screen('nodo_huida'):
            return renpy.end_interaction('seguir')

screen qf_foto(nombre):
    timer .4 action [Function(qf_foto,nombre),Return(True)]
screen qf_click(pantalla,i):
    timer .35 action [Hide('qf_click'),Function(qf_pulsar,pantalla,i)]
    timer 2.0 action Function(renpy.end_interaction,'ERROR: el clic no selecciono el objetivo')
screen qf_checkpoint():
    timer .05 action Return(True)
screen qf_historia_foto():
    timer .35 action Function(qf_foto,'troll-historia')
screen qf_historia_avanzar():
    timer .04 action [Hide('qf_historia_avanzar'),Function(renpy.end_interaction,True)]
screen qf_panel_foto(linea):
    timer .35 action Function(qf_panel_foto,linea)
screen qf_historia_auto():
    timer .05 repeat True action Function(qf_historia_tick)
    if flags.get('dorian_perdido') and audio_puente_fase == 'huida':
        timer .05 action Jump('qf_final')

label qf_menu:
    return

label qf_inicio:
    $ renpy.session['qf_panel_pendiente'] = False
    $ renpy.session['qf_panel_cargada'] = False
    $ qf_modo = 'fotos'
    $ qf_cargada = False
    $ player_name = 'Kael'
    $ player_don = None
    $ arma_elegida = 'corte'
    $ bloque = 'manana'
    $ _preferences.text_cps = 0
    $ flags['dorian_perdido'] = False
    $ campana_bote_sable = False
    $ bestiario_encuentros.clear()
    $ bestiario_descubiertos.clear()
    $ bestiario_derrotados.clear()
    $ bestiario_theron.clear()
    # Recorrido del guion real hasta despues de la caida. Batallas abreviadas.
    $ qf_story = True
    $ bestiario_encuentros.clear()
    $ bestiario_derrotados.clear()
    $ bestiario_theron.clear()
    $ current_node = 'claro_entrenamiento'
    $ combate_actual = None
    $ party_activa[:] = ['mira','dorian']
    $ restaurar_grupo()
    show screen qf_historia_auto
    call ataque_aldea
    jump qf_final

label qf_final:
    python:
        esperado = ['previa','hacha','arbol','persecucion','golpe','caida','manos','duelo']
        assert list(dict.fromkeys(p['escena'] for p in qf_paneles)) == esperado
        assert flags.get('dorian_perdido') and not flags.get('dorian_recuperado')
        assert 'dorian' not in party_activa
        assert audio_puente_fase == 'huida'
        assert not dialogo_ilustrado and qf_panel_cargada
        assert any(b['fondo'] == 'bg_bosque_gris' and 'Troll del Bosque' in b['nombres'] for b in qf_story_batallas)
        (_qf_doc/'resultado.json').write_text(_qf_json.dumps({'resultado':'PASS',
            'capturas':qf_fotos,'batallas_guion':qf_story_batallas,
            'paneles':qf_paneles,'guardar_cargar_panel':qf_panel_cargada,
            'orden':esperado,'dorian_perdido':True,
            'reglas':['ocho escenas, sin recuperacion del hacha',
                      'dialogos normales sin retratos superpuestos',
                      'distraccion, silencio de caida, duelo y silencio de huida',
                      'carga real en el panel del arbol',
                      'troll en Bosque Gris en el guion real'],
            'alcance':'recorrido real hasta huida; batallas abreviadas solo en esta copia, sin prueba de balance'
            },ensure_ascii=False,indent=2)+'\n')
        renpy.quit()
