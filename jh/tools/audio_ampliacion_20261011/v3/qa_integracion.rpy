# Fixture sólo en la copia de pruebas; nunca se añade a JH/game.
default qav3_etapa = 0
default qav3_resultados = {}

init 999 python:
    from pathlib import Path as _qav3_Path
    from types import SimpleNamespace as _qav3_NS
    import json as _qav3_json
    config.label_overrides['start'] = 'qav3_inicio'
    config.label_overrides['_main_menu'] = 'qav3_menu'
    def qav3_carga_completada():
        renpy.session['qav3_carga_' + str(store.qav3_etapa)] = True
    config.after_load_callbacks.append(qav3_carga_completada)
    _qav3_callback_anterior = config.label_callback
    def qav3_trazar_label(nombre, anormal):
        if _qav3_callback_anterior:
            _qav3_callback_anterior(nombre, anormal)
        print('QA audio V3 label:', nombre, flush=True)
    config.label_callback = qav3_trazar_label
    def qav3_esperar_musica(archivo):
        if renpy.music.get_playing(channel='music') == archivo:
            renpy.end_interaction(True)

label qav3_menu:
    return

screen qav3_checkpoint():
    timer .03 action Return()

screen qav3_espera_musica(archivo):
    timer .05 repeat True action Function(qav3_esperar_musica, archivo)
    timer 6.0 action Return(False)

label qav3_inicio:
    python:
        qav3_resultados['temas'] = list(AUDIO_V3_TEMAS)
        assert len(AUDIO_V3_TEMAS) == 14
        for key in AUDIO_V3_TEMAS:
            assert renpy.loadable(AUDIO_MUSIC[key]), key
            assert getattr(audio,key) == AUDIO_MUSIC[key], key
        regiones = {}
        for node,data in NODOS.items():
            region = data.get('region_campana')
            if region in AUDIO_V3_REGIONES and node not in AUDIO_V3_CUEVAS:
                expected = AUDIO_V3_REGIONES[region]
                assert _world_audio_for_node(node)[0] == AUDIO_MUSIC[expected], node
                regiones[region] = regiones.get(region,0)+1
        assert set(regiones) == set(AUDIO_V3_REGIONES), regiones
        qav3_resultados['nodos_regionales'] = regiones
        for node in AUDIO_V3_CUEVAS:
            assert _world_audio_for_node(node)[0] == AUDIO_MUSIC['cavern_depths'], node
        for node in ('ciudadela_plaza','avenida_principal','plaza','casa_mira','puente_troll'):
            assert _world_audio_for_node(node) == _audio_v3_world_anterior(node), node
        current_node = 'subsuelo_tramo_5'
        dragon = crear_enemigo_db('dragon_falla')
        qav3_dragon = _qav3_NS(enemies=[dragon],nonlethal=False)
        assert audio_battle_theme(qav3_dragon) == 'battle_dragon'
        current_node = 'fin_contenedor'
        for perfil in ('destigio_final','lucifer_campana'):
            jefe = campana_enemigo('Prueba',40,'campana_destigio',perfil=perfil)
            assert audio_battle_theme(_qav3_NS(enemies=[jefe],nonlethal=False)) == 'battle_miasma'
        demo = _qav3_NS(enemies=[_qav3_NS(es_jefe=True,db_id='destigio',ai_profile=None)],nonlethal=False)
        assert audio_battle_theme(demo) == 'battle_boss'
        qav3_dragon.nonlethal = True
        assert audio_battle_theme(qav3_dragon) == 'coliseum_duel'
        qav3_dragon.nonlethal = False
        current_node = 'coliseo'
        assert audio_battle_theme(qav3_dragon) == 'coliseum_duel'
        qav3_resultados['seleccion_jefes'] = 'dragón real, dos perfiles finales, demo y duelo conservados'
    python:
        qav3_pendientes = list(AUDIO_V3_TEMAS)
    while qav3_pendientes:
        $ qav3_key = qav3_pendientes.pop(0)
        $ _audio_play('music',AUDIO_MUSIC[qav3_key],True,0.,0.,.4)
        $ renpy.pause(.15,hard=True)
        $ assert renpy.music.get_playing(channel='music') == AUDIO_MUSIC[qav3_key], qav3_key
    python:
        current_node = 'puerto_ballenar'
        audio_dialogue_mode(False)
        audio_scene_start('sea_voyage')
        current_node = 'rov_embarcadero'
        audio_sync_world()
        assert audio_requested['music'] == AUDIO_MUSIC['sea_voyage']
        audio_scene_end()
        assert audio_requested['music'] == AUDIO_MUSIC['rovena_tide']
        audio_dialogue_mode(True,'mira')
        assert audio_requested['music'] == AUDIO_MUSIC['mira_water']
        audio_dialogue_mode(False)
        assert audio_requested['music'] == AUDIO_MUSIC['rovena_tide']
        current_node = 'subsuelo_tramo_5'
        audio_battle_start(qav3_dragon)
        assert audio_requested['music'] == AUDIO_MUSIC['battle_dragon']
        audio_restore_world()
        assert audio_requested['music'] == AUDIO_MUSIC['cavern_depths']
        qav3_resultados['retornos'] = 'puerto/barco/otro puerto, interlocutor/mundo, jefe/cueva'
    if qav3_etapa < 1:
        $ current_node = 'slv_alindras'
        $ audio_scene_start('flight_horizon')
        $ qav3_etapa = 1
        call screen qav3_checkpoint
        $ renpy.save('qa-v3-vuelo')
        if not renpy.session.get('qav3_carga_1'):
            $ audio_scene_music = None
            $ current_node = 'gremio'
            $ renpy.load('qa-v3-vuelo')
    call screen qav3_espera_musica(AUDIO_MUSIC['flight_horizon'])
    $ assert _return, (renpy.music.get_playing(channel='music'),dict(audio_requested))
    python:
        assert current_node == 'slv_alindras'
        assert audio_scene_music == 'flight_horizon'
        assert renpy.music.get_playing(channel='music') == AUDIO_MUSIC['flight_horizon'], (renpy.music.get_playing(channel='music'),dict(audio_requested),audio_scene_music)
        audio_scene_end()
        assert audio_requested['music'] == AUDIO_MUSIC['slevferia_veil']
    if qav3_etapa < 2:
        python:
            current_node = 'subsuelo_tramo_5'
            combate_actual = BattleState()
            combate_actual.enemies = [crear_enemigo_db('dragon_falla')]
            audio_battle_start(combate_actual)
            qav3_etapa = 2
        call screen qav3_checkpoint
        $ renpy.save('qa-v3-jefe')
        if not renpy.session.get('qav3_carga_2'):
            $ combate_actual = None
            $ current_node = 'gremio'
            $ renpy.load('qa-v3-jefe')
    call screen qav3_espera_musica(AUDIO_MUSIC['battle_dragon'])
    $ assert _return, (renpy.music.get_playing(channel='music'),dict(audio_requested))
    $ assert renpy.music.get_playing(channel='music') == AUDIO_MUSIC['battle_dragon']
    $ combate_actual = None
    if qav3_etapa < 3:
        $ current_node = 'casa_karmilla_interior'
        $ audio_puente_cambiar('refugio')
        $ qav3_etapa = 3
        call screen qav3_checkpoint
        $ renpy.save('qa-v3-lluvia')
        if not renpy.session.get('qav3_carga_3'):
            $ audio_puente_fase = None
            $ current_node = 'puerto_ballenar'
            $ renpy.load('qa-v3-lluvia')
    call screen qav3_espera_musica(None)
    $ assert _return
    $ renpy.pause(1.3,hard=True)
    python:
        assert current_node == 'casa_karmilla_interior'
        assert audio_puente_fase == 'refugio'
        assert renpy.music.get_playing(channel='music') is None
        assert renpy.music.get_playing(channel='ambience') == AUDIO_AMBIENCE['rain_soft']
        assert GOTERA_KARMILLA_INTERVALO == 90.0
        qav3_resultados['guardar_cargar'] = ['vuelo → Slevferia','jefe dragón','refugio sin música, lluvia suave, gotera 90 s']
        qav3_resultados['resultado'] = 'PASS: 14 temas reproducidos y contextos restaurados en RenPy'
        _qav3_Path(config.basedir,'RESULTADO_QA.json').write_text(_qav3_json.dumps(qav3_resultados,ensure_ascii=False,indent=2)+'\n')
    $ renpy.quit()
