default qr_fotos = []
default qr_cargada = False
init 999 python:
    import json as _qr_json
    from pathlib import Path as _qr_Path
    _qr_doc = _qr_Path('/home/gerardo/Desktop/btm/jh/docs/plaza_restaurada_20261011/qa')
    _qr_doc.mkdir(parents=True,exist_ok=True)
    config.label_overrides['start'] = 'qr_inicio'
    config.label_overrides['_main_menu'] = 'qr_menu'
    def qr_comprobar():
        assert NODOS['ciudadela_plaza'] is not NODOS['avenida_principal']
        assert MAPAS_CIUDADELA['ciudad']['ciudadela_plaza'] == (2,2)
        assert MAPAS_CIUDADELA['ciudad']['avenida_principal'] == (2,4)
        assert len(MAPAS_CIUDADELA['ciudad']) == 18
        inv = {'norte':'sur','sur':'norte','este':'oeste','oeste':'este'}
        for n in CIUDADELA_AUTOR_POSICIONES:
            for direccion,destino in NODOS[n]['conexiones'].items():
                assert NODOS[destino]['conexiones'].get(inv[direccion]) == n,(n,direccion,destino)
        assert NODOS['camino_exterior_ciudadela']['conexiones']['norte'] == 'puertas_ciudadela'
        for hora,ubicacion in [('mañana','ciudadela_plaza'),('tarde','barrio_refugiados'),('noche','taberna_marta')]:
            store.bloque = hora
            for npc in ('perrin','lia','vendedora_plaza'): assert nodo_de_npc(npc) == 'ciudadela_plaza',npc
            assert nodo_de_npc('dorian') == ubicacion
            assert nodo_de_npc('vecina_elfa') == 'avenida_principal'
        store.bloque = 'mañana'
        assert NODOS_POR_NPC['vendedora_plaza'] == 'ciudadela_plaza'
        assert PERSONAJES_TRANSEUNTES['vendedora_plaza'].name == 'Vendedora de la plaza'
        assert NODOS['avenida_principal']['npcs'] == CIUDADELA_NODOS_SEPARADOS['avenida_principal']['npcs']
        for entrada in ('templo_refugio','barrio_refugiados'):
            store.flags['orfanato_abierto'] = False
            assert not nodo_destino_disponible(entrada,'orfanato_ciudadela')
            store.flags['orfanato_abierto'] = True
            assert nodo_destino_disponible(entrada,'orfanato_ciudadela')
        store.dia_ciudadela = 29
        assert not ciudadela_defensa_disponible('ciudadela_plaza')
        store.dia_ciudadela = 30
        assert ciudadela_defensa_disponible('ciudadela_plaza') and not ciudadela_defensa_disponible('avenida_principal')
        store.dia_ciudadela = 2
    def qr_despues_cargar():
        qr_comprobar()
        assert store.current_node == 'avenida_principal'
        assert store.nodos_visitados == ['ciudadela_plaza','avenida_principal']
        assert store.diario_objetivo_principal['destinos'] == ['ciudadela_plaza']
        store.qr_cargada = True
    config.after_load_callbacks.append(qr_despues_cargar)
    def qr_foto():
        bg = NODOS[store.current_node]['bg']
        assert renpy.showing(bg), (store.current_node,bg)
        vista = renpy.get_screen('say')
        assert isinstance(vista.scope['_dialogo_alto'], int)
        if store.current_node in ('coliseo','entrada_coliseo'):
            assert len(store.reparto_conversacion) == 2, store.reparto_conversacion
        archivo = 'dialogo-%02d.png' % len(store.qr_fotos)
        assert renpy.screenshot(str(_qr_doc/archivo))
        store.qr_fotos.append({'archivo':archivo,'nodo':store.current_node,'texto':str(vista.scope.get('what','')),'bg':bg,'reparto':list(store.reparto_conversacion)})
    def qr_say(event,interact=True,**kwargs):
        if event == 'show_done' and interact: renpy.show_screen('qr_auto')
    config.all_character_callbacks.append(qr_say)
screen qr_auto():
    timer .7 action [Function(qr_foto), Hide('qr_auto'), Function(renpy.end_interaction, True)]
screen qr_pausa():
    timer .7 action Return(True)
label qr_menu:
    return
label qr_inicio:
    $ preferences.text_cps = 0
    $ combate_actual = None
    $ flags['llegada_ciudadela'] = True
    $ current_node = 'ciudadela_plaza'
    $ gameshark_bypass_locks = False
    $ campana_etapa = 'previa'
    $ qr_comprobar()
    # Simulación de datos serializados por la versión que fusionó los nodos.
    python:
        NODOS['ciudadela_plaza'] = NODOS['avenida_principal']
        NODOS_POR_NPC['vendedora_plaza'] = 'avenida_principal'
        NODOS['gremio']['conexiones'] = {'este':'avenida_principal'}
        current_node = 'avenida_principal'
        nodos_visitados[:] = ['ciudadela_plaza','avenida_principal']
        diario_objetivo_principal = {'titulo':'Prueba','destinos':['ciudadela_plaza']}
    call screen qr_pausa
    python:
        renpy.save('qa-restauracion')
        if not qr_cargada: renpy.load('qa-restauracion')
    $ assert qr_cargada
    $ current_node = 'coliseo'
    $ bloque = 'tarde'
    call conversacion_npc_ciudadela('soldado')
    $ assert not reparto_conversacion
    $ current_node = 'entrada_coliseo'
    call conversacion_npc_ciudadela('guardia_coliseo_izq')
    $ assert not reparto_conversacion
    $ current_node = 'muelle_ciudadela'
    call conversacion_npc_ciudadela('cargador_orco')
    $ current_node = 'ciudadela_plaza'
    scene expression NODOS[current_node]['bg']
    show screen nodo_screen(current_node)
    call screen qr_pausa
    $ renpy.screenshot(str(_qr_doc/'plaza.png'))
    hide screen nodo_screen
    $ current_node = 'avenida_principal'
    scene expression NODOS[current_node]['bg']
    show screen nodo_screen(current_node)
    call screen qr_pausa
    $ renpy.screenshot(str(_qr_doc/'avenida.png'))
    hide screen nodo_screen
    $ assert len(qr_fotos) == 4
    $ (_qr_doc/'resultado.json').write_text(_qr_json.dumps({'resultado':'PASS','guardada_cargada':qr_cargada,'capturas':qr_fotos,'plaza_y_avenida_separadas':True},ensure_ascii=False,indent=2)+'\n')
    $ renpy.quit()
