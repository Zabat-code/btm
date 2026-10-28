init 999 python:
    from pathlib import Path as SmokePath
    import json as SmokeJson
    import os as SmokeOs
    SMOKE_OUT=SmokePath(SmokeOs.environ['DEMO_QA_OUT']);SMOKE_OUT.mkdir(parents=True,exist_ok=True)
    config.label_overrides['_main_menu']='demo_smoke_menu'
    config.overlay_screens.append('demo_smoke_auto')
    def smoke_auto():
        if renpy.get_screen('elegir_nombre'):return 'Kael'
        if renpy.get_screen('say'):return True
        if renpy.get_screen('nodo_screen'):
            assert current_node=='forja',current_node
            assert not config.developer
            renpy.screenshot(str(SMOKE_OUT/'forja.png'))
            (SMOKE_OUT/'resultado.json').write_text(SmokeJson.dumps({'estado':'PASS','inicio_real':True,'forja':True,'no_developer':True,'solo_rpa':SmokePath(config.basedir,'game/jh.rpa').exists()},indent=2))
            renpy.quit()
    def smoke_error(*args):
        (SMOKE_OUT/'fallo.txt').write_text(''.join(args[0].format()))
        SmokeOs._exit(1)
    config.exception_handler=smoke_error
screen demo_smoke_auto():
    zorder 500
    timer .12 repeat True action Function(smoke_auto)
label demo_smoke_menu:
    show screen main_menu
    $ renpy.pause(.4,hard=True)
    $ renpy.screenshot(str(SMOKE_OUT/'menu.png'))
    hide screen main_menu
    return
