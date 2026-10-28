init 999 python:
    import json
    config.label_overrides['_main_menu']='qa_menu'
    config.label_overrides['start']='qa_start'
    qa_out='/home/gerardo/Desktop/btm/jh/docs/cueva_preparacion_20261013/'
    qa_seen=[]
    class QAEmpty: pass
    def qa_buttons(d):
        yield d
        for child in d.visit():
            if child is not None:
                for item in qa_buttons(child): yield item
    def qa_select():
        s=renpy.get_screen('pantalla_mochila')
        button=next(d for d in qa_buttons(s) if getattr(getattr(d,'action',None),'value',None)=='mira')
        renpy.run(button.action)
    def qa_check():
        s=renpy.get_screen('pantalla_mochila')
        button=next(d for d in qa_buttons(s) if getattr(getattr(d,'action',None),'value',None)=='mira')
        assert button.action.get_selected()
        qa_seen.append('selector_mira_local_PASS')
    def qa_record_drop(*args,**kwargs): qa_seen.append(kwargs['objetos'])
    def qa_roll(): return qa_roll_value
screen qa_trigger():
    zorder 200
    timer .3 action Function(qa_select)
    timer .6 action Function(qa_check)
    timer .8 action [Function(renpy.screenshot,qa_out+'armas-mira.png'),Return(False)]
screen qa_return(value):
    zorder 200
    timer .3 action Return(value)
label qa_menu:
    return
label qa_start:
    $ party_activa=['mira']
    $ combate_actual=None
    scene bg_combate_cueva
    show screen qa_trigger
    call screen pantalla_mochila('equipo')
    hide screen qa_trigger
    python:
        antes=arma_personaje('prota')
        inventario['maza_hierro']=1
        # Familia genérica disponible: comprobar asignación independiente.
        opcion=equipo_opciones('mira')[0]
        equipo_equipar('mira',opcion)
        assert arma_personaje('prota')==antes
        old_rng=renpy.random.random;old_reward=registrar_recompensa
        renpy.random.random=qa_roll;registrar_recompensa=qa_record_drop
        qa_roll_value=.249999;recompensa_sendero_refugio(True)
        qa_roll_value=.25;recompensa_sendero_refugio(True)
        qa_roll_value=0.;recompensa_sendero_refugio(False)
        renpy.random.random=old_rng;registrar_recompensa=old_reward
        assert qa_seen.count({'pocion':1})==1
    show screen qa_return(('move','cueva_refugio'))
    call sendero_refugio_entrenamiento
    hide screen qa_return
    $ assert _return is True
    $ current_node='sendero_refugio_entrenamiento'
    show screen sendero_refugio_preparacion
    $ renpy.pause(.4)
    $ renpy.screenshot(qa_out+'sendero.png')
    hide screen sendero_refugio_preparacion
    $ open(qa_out+'resultado.json','w').write(json.dumps({'selector':qa_seen,'retorno_cueva':True,'pocion_umbral_25':True}))
    $ renpy.quit()
