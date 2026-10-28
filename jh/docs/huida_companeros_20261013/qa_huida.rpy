init 1100 python:
    import json
    import faulthandler
    qa_stack=open("/tmp/qa-huida-stack.txt","w")
    faulthandler.dump_traceback_later(12,file=qa_stack)
    config.label_overrides['_main_menu']='qa_menu'
    config.label_overrides['start']='qa_start'
    qa_out='/home/gerardo/Desktop/btm/jh/docs/huida_companeros_20261013/'
    def qa_walk(d):
        yield d
        for child in d.visit():
            if child is not None:
                for item in qa_walk(child): yield item
    def qa_press(screen_name,value):
        for d in qa_walk(renpy.get_screen(screen_name)):
            a=getattr(d,'action',None)
            if isinstance(a,Return) and a.value==value:
                return renpy.run(a)
        raise AssertionError(value)
screen qa_capture(name):
    zorder 210
    timer .4 action [Function(renpy.screenshot,qa_out+name+'.png'),Return(False)]
screen qa_click(screen_name,value):
    zorder 200
    timer .4 action Function(qa_press,screen_name,value)
label qa_menu:
    return
label qa_start:
    $ open('/tmp/qa-huida-step.txt','w').write('start')
    $ party_activa=['mira']
    $ party_reserva=['dorian']
    $ bloque='mañana'
    python:
        for pid in ['mira','dorian']:
            caidos.pop(pid,None)
            recursos_party[pid]={'hp':1,'mp':0}
            assert not companero_caido_exploracion(pid)
            recursos_party[pid]['hp']=0
            assert companero_caido_exploracion(pid) and not npc_visible(pid)
            recursos_party[pid]['hp']=1
            caidos[pid]=1
            assert not npc_visible(pid)
            caidos.pop(pid)
            assert not companero_caido_exploracion(pid)
        assert not companero_caido_exploracion('bram')
    $ open('/tmp/qa-huida-step.txt','a').write('health_pass')
    scene bg_bosque_gris
    $ player_don='sombra'
    show screen nodo_huida
    call screen qa_capture('huida')
    hide screen nodo_huida
    show screen qa_click('nodo_huida','mochila')
    call screen nodo_huida
    $ assert _return=='mochila'
    hide screen qa_click
    show screen qa_click('nodo_huida','seguir')
    call screen nodo_huida
    $ assert _return=='seguir'
    hide screen qa_click
    show screen qa_click('nodo_huida','volver')
    call screen nodo_huida
    $ assert _return=='volver'
    hide screen qa_click
    $ huida_sin_regreso=True
    show screen nodo_huida
    call screen qa_capture('huida-sin-retorno')
    $ assert not any(isinstance(getattr(d,'action',None),Return) and d.action.value=='volver' for d in qa_walk(renpy.get_screen('nodo_huida')))
    hide screen nodo_huida
    scene bg_casa_karmilla_interior
    $ recursos_party['mira']['hp']=0
    show screen nodo_casa_karmilla
    call screen qa_capture('casa-mira')
    $ assert not any(isinstance(getattr(d,'action',None),Return) and d.action.value=='mira' for d in qa_walk(renpy.get_screen('nodo_casa_karmilla')))
    $ renpy.screenshot(qa_out+'casa-mira-caida.png')
    $ recursos_party['mira']['hp']=1
    $ renpy.restart_interaction()
    call screen qa_capture('casa-mira')
    $ assert any(isinstance(getattr(d,'action',None),Return) and d.action.value=='mira' for d in qa_walk(renpy.get_screen('nodo_casa_karmilla')))
    $ open(qa_out+'resultado.json','w').write(json.dumps({'ocultar_activos_reservas':True,'retornos_mochila_flechas':True,'sin_retroceso':True,'mira_reaparece':True}))
    $ renpy.quit()
