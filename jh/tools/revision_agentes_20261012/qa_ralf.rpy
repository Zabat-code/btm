# Derivada del arnés del 11; expectativas reconciliadas con magia75.
default qa_arcos_resultados = []
init 999 python:
    config.label_overrides['start'] = 'qa_arcos_autor'
    config.label_overrides['_main_menu'] = 'qa_arcos_autor'
    def qa_arcos_tick():
        if renpy.get_screen('choice'):
            items = renpy.get_screen('choice').scope['items']
            caption = store.flags.get('qa_menu')
            chosen = next((i for i in items if i.caption == caption), None)
            if chosen:
                if caption in ('¿Cómo era antes de ser sacerdotisa?', 'Contarle lo que Ysolda sueña'):
                    store.flags['qa_menu'] = 'Despedirme'
                return renpy.run(chosen.action)
            raise AssertionError('Menú no previsto: '+str([i.caption for i in items]))
        if renpy.get_screen('say'): return renpy.end_interaction(True)
screen qa_arcos_auto():
    timer .015 repeat True action Function(qa_arcos_tick)
label qa_arcos_autor:
    show screen qa_arcos_auto
    python:
        from pathlib import Path
        campana_etapa = 'mundo_abierto'
        current_node = 'rov_casa_wren'
        flags.update(wren_reclutada=True, ralf_vivo=True, ralf_traslado_rovena=True, arco_wren_completado=False)
        party_activa[:] = ['wren','mira']
        party_reserva[:] = ['wren','mira','dorian']
        flags.update(mira_reclutada=True,dorian_reclutado=True)
        continuidad_personajes.clear()
        asalto['fase'] = 'terminado'
        asalto['companeros'] = {'wren':'recuperado','mira':'recuperado','dorian':'recuperado'}
        caidos['wren'] = 0
        caidos['dorian'] = 0
    call wren_etapa2
    call wren_etapa3
    $ assert flags['ralf_proyecto_pesca'] and flags['ralf_salida_elegida'] and arc_stage['wren'] == 3
    call wren_etapa4
    python:
        assert not flags['ralf_vivo'] and not campana_vivo('ralf')
        assert flags['arco_wren_completado'] and arc_stage['wren'] == 4
        assert definitiva_disponible('wren')
        _qa_afinidad = afinidad['wren']
    call wren_etapa4
    $ assert afinidad['wren'] == _qa_afinidad
    $ qa_arcos_resultados.append('Ralf sin bendición: muerte, continuidad, Fénix y repetición sin recompensa extra')
    $ current_node = 'ext_templo'
    call arcos_templo_luz
    $ assert not flags.get('ralf_collar_bendecido')
    $ qa_arcos_resultados.append('Visita tardía no revive ni bendice al fallecido')
    python:
        flags.update(ralf_vivo=True,arco_wren_completado=False)
        flags.pop('ralf_muerto',None)
        continuidad_personajes.pop('ralf',None)
        flags.pop('ralf_collar_bendecido',None)
        flags.pop('ralf_bendicion_consumida',None)
        flags['espiritu_luz_recompensa'] = False
        arc_stage['wren'] = 3
        nivel = 25
    call arcos_templo_luz
    python:
        assert flags['ralf_collar_bendecido']
        assert not any(m['id']=='holy' for m in magias_actor(type('QAActor',(),{'pid':'wren'})()))
        assert not arcos_bendecir_collar()
        current_node = 'rov_casa_wren'
    call wren_etapa4
    $ assert flags['ralf_vivo'] and campana_vivo('ralf') and flags['ralf_bendicion_consumida'] and flags['ralf_destino_arco']=='vida'
    $ _qa_afinidad = afinidad['wren']
    call wren_etapa4
    $ assert afinidad['wren'] == _qa_afinidad
    call arcos_wren_revisita
    $ qa_arcos_resultados.append('Ralf bendecido: vive, collar consumido; visita nivel25 no enseña Holy')
    python:
        import json
        nivel=56
        assert any(m['id']=='holy' for m in magias_actor(type('QAActor',(),{'pid':'wren'})()))
        Path(config.basedir,'resultado.json').write_text(json.dumps({'estado':'PASS','pruebas':list(qa_arcos_resultados)+['Holy disponible al nivel56 sin alterar la bendición narrativa']},ensure_ascii=False,indent=2))
    $ renpy.quit()
