init 1200 python:
    import json
    from pathlib import Path
    config.label_overrides['_main_menu']='qa_menu'
    config.label_overrides['start']='qa_start'
    def qa_trace(name):
        open('/tmp/btm-qa-last.txt','w').write(str(renpy.get_filename_line())+' '+str(name))
    config.statement_callbacks.append(qa_trace)
    qa_out=Path('/home/gerardo/Desktop/btm/jh/docs/auditoria_producto_20261013')
    def qa_capture(name):
        renpy.screenshot(str(qa_out/(name+'.png')))
    qa_step=0
    def qa_tick_recovery():
        view=renpy.get_screen("seleccionar_objetivo_fuera")
        if not view:return
        store.qa_step+=1
        return renpy.run(Return("dorian" if store.qa_step<=2 else False))
    def qa_session():
        return {'npc':'ysolda','cerrada':False,'menu':None,'entrando':False,'saludos':[]}
screen say(who, what, dialogue_color="#9da7b5"):
    timer .01 action Return()
screen choice(items):
    timer .01 action items[0].action
screen qa_capture_screen(name):
    zorder 999
    timer .4 action [Function(qa_capture,name), Return(False)]
label qa_menu:
    return
label qa_start:
    $ flags={}
    $ combate_actual=None
    $ party_activa[:]=['mira','dorian']
    $ party_reserva[:]=[]
    $ current_node='templo'
    $ bloque='noche'
    $ sesion_conversacion=qa_session()
    call robar_libro_forastero
    $ assert sesion_conversacion['cerrada']
    $ sesion_conversacion=qa_session()
    $ bloque='noche'
    call cena_familia_dorian
    $ assert sesion_conversacion['cerrada']
    $ sesion_conversacion=qa_session()
    $ bloque='noche'
    call cena_unica_bram
    $ assert sesion_conversacion['cerrada']
    $ sesion_conversacion=qa_session()
    $ bloque='noche'
    call dialogo_familia_mira
    $ assert sesion_conversacion['cerrada']
    $ sesion_conversacion=None
    $ bestiario_encuentros['goblin_ratero']=1
    $ qa_old=boceto_bestiario('goblin_ratero')
    call entrega_camara_perrin
    $ qa_new=boceto_bestiario('goblin_ratero')
    $ assert qa_old.filename!=qa_new.filename and 'bocetos120' in qa_new.filename
    $ inventario['pocion']=5
    $ rr,hm,mm=asegurar_recursos('mira')
    $ rr['hp']=1
    $ usar_item_fuera('pocion','mira')
    $ usar_item_fuera('pocion','mira')
    $ assert inventario['pocion']==3 and rr['hp']>1
    $ rr['hp']=hm
    $ usar_item_fuera('pocion','mira')
    $ assert inventario['pocion']==3
    scene bg_forja_interior
    show screen seleccionar_objetivo_fuera('pocion', mensaje='Mira recuperó salud. Puedes usar otra poción o elegir a otro compañero.')
    call screen qa_capture_screen('recuperacion')
    hide screen seleccionar_objetivo_fuera
    show screen botica_aldea_compra
    call screen qa_capture_screen('botica')
    hide screen botica_aldea_compra
    $ (qa_out/'audio_activo.json').write_text(json.dumps(dict(AUDIO_MUSIC),indent=2))
    $ (qa_out/'qa_flujos.json').write_text(json.dumps({'cuatro_cierres_narrativos':True,'camara_cambia_boceto':True,'pociones_repetibles':True,'no_consume_salud_completa':True},indent=2))
    $ oro=50
    $ assert not casino_abrir_ronda('moneda', False) and oro==50
    $ assert not casino_abrir_ronda('moneda', True) and oro==50
    $ qa_familias=list(POSES_ARMAS)
    while qa_familias:
        $ qa_familia=qa_familias.pop(0)
        show screen qa_poses(qa_familia)
        call screen qa_capture_screen('poses-'+qa_familia)
        hide screen qa_poses
    $ qa_pids=list(RITUAL_POSES)
    while qa_pids:
        $ qa_pid=qa_pids.pop(0)
        $ qa_actor=crear_heroe(qa_pid,100,100,10,10,10,'agua',RITUAL_ARMAS[qa_pid],('combate_prota' if qa_pid=='prota' else 'combate_'+qa_pid if renpy.has_image('combate_'+qa_pid) else qa_pid+'1'),qa_pid)
        show screen qa_rituales(qa_actor)
        call screen qa_capture_screen('rituales-'+qa_pid)
        hide screen qa_rituales
    $ qa_step=0
    $ inventario['pocion']=5
    $ asegurar_recursos('dorian')[0]['hp']=1
    show screen qa_auto_recovery
    call recuperacion_repetida('pocion')
    hide screen qa_auto_recovery
    $ assert qa_step==3 and inventario['pocion']==3
    $ (qa_out/'qa_recuperacion_repetida.json').write_text(json.dumps({'selecciones':qa_step,'pociones_consumidas':2,'salida_sin_consumo':True}))
    $ qa_tabs=[tab for tab,_,_ in MOCHILA_TABS]
    while qa_tabs:
        $ qa_tab=qa_tabs.pop(0)
        show screen pantalla_mochila(qa_tab)
        call screen qa_capture_screen('mochila-'+qa_tab)
        hide screen pantalla_mochila
    $ nivel=100
    $ party_activa[:]=['mira','wren']
    $ flags['wren_reclutada']=True
    $ flags['wren_combates_restantes']=10
    show screen pantalla_mochila('magia')
    call screen qa_capture_screen('magia-nivel100')
    hide screen pantalla_mochila
    $ (qa_out/'qa_final.json').write_text(json.dumps({'estado':'PASS','pestanas':len(MOCHILA_TABS),'familias_armas':len(POSES_ARMAS),'rituales':len(RITUAL_POSES),'limite':'Capturas y escenarios aislados; no recorrido completo.'}))
    python:
        qa_renderes=0
        qa_b=BattleState();qa_b.bg_combate='bg_combate_coliseo';combate_actual=qa_b
        qa_e=crear_enemigo('Prueba',10000,100,10,10,10,'tierra','impacto',False,'goblin1');qa_b.enemies=[qa_e]
        for qa_pid in RITUAL_POSES:
            qa_img='combate_prota' if qa_pid=='prota' else ('combate_'+qa_pid if renpy.has_image('combate_'+qa_pid) else qa_pid+'1')
            qa_a=crear_heroe(qa_pid,100,100,10,10,10,'agua',RITUAL_ARMAS[qa_pid],qa_img,qa_pid)
            qa_b.heroes=[qa_a];qa_b.turno=qa_a
            for qa_el in ('fuego','agua','tierra','aire','luz','sombra'):
                for qa_t in (.01,.2,.4,.6,.8,.99):
                    visual=RitualVisual(qa_a,[qa_e],{'elemento':qa_el,'tipo':'ofensiva'},1.)
                    visual.render(1280,720,qa_t,qa_t)
                    qa_renderes+=1
        combate_actual=None
        (qa_out/'qa_matriz_rituales.json').write_text(json.dumps({'renderes':qa_renderes,'actores':8,'dones':6,'fases':6,'estado':'PASS render completo sin excepciones','limite':'No equivale a revisar visualmente cada combinación en combate.'}))
    $ renpy.quit()

screen qa_poses(familia):
    zorder 500
    add Solid("#36404b")
    text ("Kael · " + familia + " · escala de combate") xpos 20 ypos 30 size 28
    for pose, indice in POSES_INDICES.items():
        $ img = "kael_arma_%s_%s" % (familia,pose)
        if renpy.has_image(img):
            add imagen_combate(img,205,395) xpos (105+indice*210) ypos 530 xanchor .5 yanchor 1.0
            text pose xpos (105+indice*210) ypos 560 xanchor .5 size 20

screen qa_rituales(actor):
    zorder 500
    add Solid("#36404b")
    text ("Ritual · " + actor.pid) xpos 20 ypos 30 size 28
    for i in range(6):
        add ritual_pose(actor,i) xpos (105+i*210) ypos 530 xanchor .5 yanchor 1.0
        text str(i) xpos (105+i*210) ypos 560 xanchor .5 size 20

screen qa_auto_recovery():
    zorder 1000
    timer .2 repeat True action Function(qa_tick_recovery)
