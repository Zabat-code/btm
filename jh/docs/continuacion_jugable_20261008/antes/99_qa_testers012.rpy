init 999 python:
    if renpy.os.environ.get('BTM_TESTERS_QA') == '1':
        config.label_overrides['start'] = 'qa_testers012'
        config.label_overrides['_main_menu'] = 'qa_testers012'

    def qa012_captura(path):
        renpy.screenshot(path)

    def qa012_guardar():
        FileSave(1, page='1', confirm=False, action=Notify('Partida guardada correctamente en la ranura 1.'))()

screen qa012_timer():
    timer .5 action Function(qa012_guardar)
    timer 1.0 action Function(qa012_captura, '/tmp/jh-v012-guardado.png')

label qa_testers012:
    python:
        from pathlib import Path
        player_name = 'Lucía'
        assert len(COLORES_DIALOGO) == len(set(COLORES_DIALOGO.values()))
        assert len(COLORES_DIALOGO) >= 60, len(COLORES_DIALOGO)
        assert all(p.show_args.get('dialogue_color') for p in PERSONAJES_TRANSEUNTES.values())
        assert _world_audio_for_node('forja')[2] is None
        assert _world_audio_for_node('forja')[0] is not None
        assert len(MANUAL_SECCIONES) == 38
        assert all(any(t.startswith(c) for t, _ in MANUAL_SECCIONES) for c in ('FUE', 'DEF', 'AGI', 'VIT', 'INT', 'SAB', 'PER', 'SUE', 'CAR', 'VOL'))
        main_menu = True
    show screen main_menu
    pause .5
    $ renpy.screenshot('/tmp/jh-v012-menu.png')
    hide screen main_menu
    $ main_menu = False
    $ preferences.afm_enable = False
    show screen preferences
    pause .5
    $ renpy.screenshot('/tmp/jh-v012-opciones-no.png')
    $ Preference('auto-forward', 'toggle')()
    $ assert preferences.afm_enable
    pause .5
    $ renpy.screenshot('/tmp/jh-v012-opciones-si.png')
    hide screen preferences
    $ preferences.afm_enable = False
    scene bg_forja_interior
    $ renpy.say(bram, 'Hacha. Su cabeza concentra el golpe en el filo: exige un movimiento firme y saber cuándo atacar.', interact=False)
    pause .5
    $ renpy.screenshot('/tmp/jh-v012-bram.png')
    $ renpy.say(mira, 'Lucía, revisa el diario si necesitas recordar nuestro objetivo.', interact=False)
    pause .5
    $ renpy.screenshot('/tmp/jh-v012-mira.png')
    $ renpy.say(nico_orfanato, 'Me llamo Nico.', interact=False)
    pause .5
    $ renpy.screenshot('/tmp/jh-v012-nico.png')
    $ FilePage('1')()
    show screen save
    show screen qa012_timer
    pause 1.5
    hide screen qa012_timer
    $ assert FileLoadable(1, page='1')
    $ assert FileTime(1, page='1', empty='Vacía') != 'Vacía'
    $ assert renpy.get_screen('notify')
    hide screen save
    hide screen notify
    show screen load
    pause .5
    $ renpy.screenshot('/tmp/jh-v012-cargar.png')
    hide screen load
    show screen manual_jugador
    pause .5
    $ renpy.screenshot('/tmp/jh-v012-manual.png')
    hide screen manual_jugador
    python:
        Path('/tmp/jh-v012-testers.txt').write_text('PASS: colores únicos %d, NPC incluidos; música de forja sin brasas; 38 entradas con 10 atributos; interruptor automático sí/no; guardado real con FileSave, notificación solo tras éxito y fecha legible; menús renderizados.\n' % len(COLORES_DIALOGO))
        Path('/tmp/jh-v012-colores.txt').write_text('\n'.join('%s: %s' % item for item in sorted(COLORES_DIALOGO.items())))
    $ renpy.quit()
