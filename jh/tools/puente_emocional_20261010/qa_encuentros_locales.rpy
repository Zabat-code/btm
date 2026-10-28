default ql_textos = []
default ql_fotos = []
default ql_movimientos = []
default ql_cargado = False
init 999 python:
    import json as _ql_json
    from pathlib import Path as _ql_Path
    _ql_doc = _ql_Path('/home/gerardo/Desktop/btm/jh/docs/encuentros_locales_20261011/qa')
    _ql_doc.mkdir(parents=True, exist_ok=True)
    config.label_overrides['start'] = 'ql_inicio'
    config.label_overrides['_main_menu'] = 'ql_menu'
    def ql_foto():
        vista = renpy.get_screen('say')
        texto = str(vista.scope.get('what', ''))
        store.ql_textos.append(texto)
        assert isinstance(vista.scope['_dialogo_alto'], int)
        bg = NODOS[store.current_node]['bg']
        assert renpy.showing(bg), (store.current_node, bg)
        if store.current_node not in store.ql_fotos:
            renpy.screenshot(str(_ql_doc / (store.current_node + '.png')))
            store.ql_fotos.append(store.current_node)
    def ql_say(event, interact=True, **kwargs):
        if event == 'show_done' and interact:
            renpy.show_screen('ql_auto')
    config.all_character_callbacks.append(ql_say)
    def ql_interaccion():
        if renpy.get_screen('nodo_screen') and store.ql_movimientos:
            renpy.show_screen('ql_mover')
    config.interact_callbacks.append(ql_interaccion)
    def ql_mover():
        renpy.hide_screen('ql_mover')
        renpy.end_interaction(store.ql_movimientos.pop(0))
    def ql_carga():
        store.ql_cargado = True
    config.after_load_callbacks.append(ql_carga)
screen ql_auto():
    timer .15 action [Function(ql_foto), Hide('ql_auto'), Function(renpy.end_interaction, True)]
screen ql_mover():
    timer .15 action Function(ql_mover)
screen ql_pausa():
    timer .2 action Return(True)
label ql_menu:
    return
label ql_inicio:
    $ preferences.text_cps = 0
    $ campana_etapa = 'previa'
    $ combate_actual = None
    $ flags['llegada_ciudadela'] = True
    $ flags['irene_bienvenida'] = True
    $ flags['reencuentro_refugiados'] = True
    $ bloque = 'mañana'
    $ dia_ciudadela = 1
    $ party_activa = []
    $ party_reserva = []
    $ flags['dorian_recuperado'] = True
    $ ql_ubicaciones = {pid:nodo_de_npc(pid) for pid in ('elyra','theron','wren','sable','mira','dorian')}
    $ current_node = 'barrio_refugiados'
    # La entrada real del loop, a través del retorno de la pantalla del nodo.
    $ ql_movimientos = [('move', 'templo_refugio'), ('move', 'barrio_refugiados'), ('move', 'gremio'), ('move', 'biblioteca'), ('move', 'muralla'), ('move', 'distrito_artesanal'), ('move', 'herreria_thrain'), ('move', 'distrito_artesanal'), ('move', 'entrada_coliseo'), ('move', 'taberna_marta'), ('move', 'muelle_ciudadela'), ('salir', None)]
    call ciudadela_loop
    python:
        for pid in ('elyra', 'theron', 'wren', 'sable', 'mira', 'dorian'):
            assert flags.get('encuentro_local_' + pid), pid
        assert not flags.get('mision_occam') and not flags.get('mision_coliseo')
        assert not party_activa and not party_reserva and not reparto_conversacion
        assert {pid:nodo_de_npc(pid) for pid in ql_ubicaciones} == ql_ubicaciones
        ql_antes = len(ql_textos)
    # Reentrada y antiguas fechas no repiten ni transportan a otra escena.
    $ ql_movimientos = [('move', 'taberna_marta'), ('move', 'entrada_coliseo'), ('move', 'distrito_artesanal'), ('move', 'muralla'), ('move', 'biblioteca'), ('move', 'gremio'), ('move', 'barrio_refugiados'), ('move', 'templo_refugio'), ('salir', None)]
    call ciudadela_loop
    $ assert len(ql_textos) == ql_antes
    $ current_node = 'templo_refugio'
    scene expression NODOS[current_node]['bg']
    $ dia_ciudadela = 5
    call evento_dia_ciudadela
    $ dia_ciudadela = 7
    call evento_dia_ciudadela
    $ dia_ciudadela = 10
    call evento_dia_ciudadela
    $ dia_ciudadela = 12
    call evento_dia_ciudadela
    $ assert len(ql_textos) == ql_antes
    $ assert renpy.showing(NODOS[current_node]['bg'])
    call screen ql_pausa
    python:
        renpy.save('qa-locales')
        if not ql_cargado:
            flags.pop('encuentro_local_elyra')
            renpy.load('qa-locales')
    $ assert ql_cargado and flags.get('encuentro_local_elyra')
    call revisar_eventos_ciudadela
    $ assert len(ql_textos) == ql_antes
    python:
        # Reclutados y en reserva siguen disponibles; caídos y noche se excluyen.
        for pid,nodo in [('elyra','templo_refugio'),('theron','biblioteca'),('wren','biblioteca'),('sable','herreria_thrain'),('mira','muelle_ciudadela'),('dorian','taberna_marta')]:
            current_node = nodo
            flags.pop('encuentro_local_' + pid, None)
            assert encuentro_local_disponible(pid)
            for sufijo in ('_reclutado', '_reclutada'):
                flags[pid + sufijo] = True
                assert encuentro_local_disponible(pid)
                flags.pop(pid + sufijo)
            caidos[pid] = 1
            assert not encuentro_local_disponible(pid)
            caidos.pop(pid)
            party_reserva.append(pid)
            assert encuentro_local_disponible(pid)
            party_reserva.remove(pid)
            bloque = 'noche'
            assert encuentro_local_disponible(pid) == (pid == 'dorian')
            bloque = 'mañana'
            campana_etapa = 'recuperacion'
            assert not encuentro_local_disponible(pid)
            campana_etapa = 'previa'
            dia_ciudadela = 30
            assert not encuentro_local_disponible(pid)
            dia_ciudadela = 12
            flags['encuentro_local_' + pid] = True
        current_node = 'biblioteca'
        flags.pop('encuentro_local_wren')
        flags['wren_combates_restantes'] = 2
        assert encuentro_local_disponible('wren')
        flags['encuentro_local_wren'] = True
        current_node = 'taberna_marta'
        flags.pop('encuentro_local_dorian')
        flags['dorian_recuperado'] = False
        assert not encuentro_local_disponible('dorian')
        flags['dorian_recuperado'] = True
        flags['encuentro_local_dorian'] = True
    # Mismos encuentros después de reclutar, sin presentarse otra vez.
    $ ql_antes_reclutados = len(ql_textos)
    $ current_node = 'biblioteca'
    $ flags['theron_reclutado'] = True
    $ flags['wren_reclutada'] = True
    $ flags.pop('encuentro_local_theron')
    $ flags.pop('encuentro_local_wren')
    call revisar_eventos_ciudadela
    $ current_node = 'herreria_thrain'
    $ flags['sable_reclutada'] = True
    $ flags.pop('encuentro_local_sable')
    call revisar_eventos_ciudadela
    python:
        nuevos = ql_textos[ql_antes_reclutados:]
        assert not any('Soy Wren' in x or 'Soy Sable' in x or 'Perdona. Theron.' in x for x in nuevos)
        assert any('Ah, eres tú' in x for x in nuevos)
        assert not flags.get('mision_occam') and not flags.get('mision_coliseo')
        assert not party_activa and not party_reserva and not reparto_conversacion
        assert not audio_dialogue_active
        (_ql_doc / 'resultado.json').write_text(_ql_json.dumps({'resultado':'PASS','dialogos':len(ql_textos),'capturas':list(ql_fotos),'movimiento_real':True,'reentrada':True,'fechas_sin_escenas':[5,7,10,12],'guardar_cargar':True,'misiones_equipo_sin_cambios':True,'reclutados_admitidos':True,'dorian_ausente_excluido':True,'caidos_noche_asalto_excluidos':True}, ensure_ascii=False, indent=2))
    $ renpy.quit()
