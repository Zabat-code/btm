init 999 python:
    if renpy.os.environ.get('BTM_UI_QA') == '1':
        config.label_overrides['start'] = 'qa_interfaz_demo'
        config.label_overrides['_main_menu'] = 'qa_interfaz_demo'

    def qa_pulsar_nombre():
        renpy.set_screen_variable('nombre', 'Lucía', screen='elegir_nombre')
        renpy.restart_interaction()

    def qa_captura_nombre():
        renpy.screenshot("/tmp/jh-nombre-corregido.png")

    def qa_confirmar_nombre():
        raiz = renpy.get_screen('elegir_nombre')
        pendientes = [raiz]
        while pendientes:
            widget = pendientes.pop()
            if isinstance(widget, renpy.display.behavior.Button) and isinstance(widget.action, Return):
                return renpy.run(widget.action)
            pendientes.extend(widget.visit())
        raise AssertionError('No se encontró Continuar')

screen qa_interfaz_timer():
    timer .5 action Function(qa_pulsar_nombre)
    timer 1.0 action Function(qa_captura_nombre)
    timer 1.5 action Function(qa_confirmar_nombre)

label qa_interfaz_demo:
    show screen qa_interfaz_timer
    call screen elegir_nombre
    hide screen qa_interfaz_timer
    $ assert _return == 'Lucía', repr(_return)
    $ player_name = _return
    $ assert renpy.substitute('¡[player_name!q]!') == '¡Lucía!'
    $ assert renpy.translate_string('Are you sure you want to quit?') == '¿Seguro que quieres salir?'
    show screen main_menu
    pause .5
    $ renpy.screenshot('/tmp/jh-menu-corregido.png')
    hide screen main_menu
    show screen help
    pause .5
    $ renpy.screenshot('/tmp/jh-ayuda-corregida.png')
    hide screen help
    $ renpy.say(bram, '[player_name!q]. Cuando bajes, pasá por la forja.', interact=False)
    pause .5
    $ renpy.screenshot('/tmp/jh-dialogo-nombre.png')
    $ open('/tmp/jh-interfaz-demo.txt', 'w').write('PASS: pantalla de nombre renderizada; nombre Lucía confirmado ejecutando acción del botón Continuar; interpolación y confirmación de salida en español; menú, ayuda y diálogo renderizados.\n')
    $ renpy.quit()
