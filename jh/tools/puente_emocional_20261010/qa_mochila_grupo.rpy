# Prueba aislada: resultados de Function y continuidad de la misma pantalla.
default qm_paso = 0
default qm_retornos = []
init 999 python:
    from pathlib import Path as _qm_Path
    import json as _qm_json
    _qm_doc = _qm_Path('/home/gerardo/Desktop/btm/jh/docs/mochila_grupo_20261011/qa')
    _qm_doc.mkdir(parents=True, exist_ok=True)
    config.label_overrides['start'] = 'qm_inicio'
    config.label_overrides['_main_menu'] = 'qm_menu'
    def qm_tick():
        vista = renpy.get_screen('pantalla_mochila')
        assert vista and vista.scope['tab'] == 'party'
        pasos = [('mira',False),('mira',True),('wren',True),('mira',False),('wren',True)]
        paso = store.qm_paso
        if paso == 1: assert 'mira' not in store.party_activa and 'mira' in store.party_reserva
        if paso == 2: assert 'mira' in store.party_activa
        if paso == 3: assert len(store.party_activa) == MAX_PARTY_SIZE and 'wren' not in store.party_activa
        if paso == 4: assert 'mira' not in store.party_activa
        if paso == 5:
            assert 'wren' in store.party_activa and 'mira' in store.party_reserva
            assert renpy.screenshot(str(_qm_doc/'grupo-sigue-abierto.png'))
            return 'cerrar'
        pid, activar = pasos[paso]
        resultado = renpy.run(Function(cambiar_grupo_mochila, pid, activar))
        assert resultado is None, (pid, activar, resultado)
        store.qm_retornos.append({'pid':pid, 'activar':activar, 'resultado':resultado})
        store.qm_paso += 1
        return resultado
screen qm_auto():
    timer .3 repeat True action Function(qm_tick)
label qm_menu:
    return
label qm_inicio:
    $ combate_actual = None
    $ flags.update(dorian_perdido=False, wren_combates_restantes=0, mira_reclutada=True, wren_reclutada=True)
    $ party_activa[:] = ['mira','theron']
    $ party_reserva[:] = ['mira','theron','wren','elyra','dorian','sable']
    scene bg_gremio_aventureros
    show screen qm_auto
    call screen pantalla_mochila('party')
    hide screen qm_auto
    $ assert _return == 'cerrar' and qm_paso == 5
    $ (_qm_doc/'resultado.json').write_text(_qm_json.dumps({'resultado':'PASS', 'operaciones_sin_cerrar':qm_retornos, 'grupo_final':list(party_activa)}, ensure_ascii=False, indent=2)+'\n')
    $ renpy.quit()
