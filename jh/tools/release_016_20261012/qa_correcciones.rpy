init 999 python:
    import json as cq_json
    from pathlib import Path as CqPath
    CQ_OUT=CqPath('/home/gerardo/Desktop/btm/jh/docs/release_016_20261012/correcciones');CQ_OUT.mkdir(exist_ok=True)
    config.label_overrides['start']='cq_inicio'
    config.label_overrides['_main_menu']='cq_menu'
    def cq_foto(nombre):
        renpy.screenshot(str(CQ_OUT/(nombre+'.png')))
screen cq_pausa():
    timer .5 action Return()
screen cq_foto_punos():
    timer .4 action Function(cq_foto,'kael-punos-impacto')
label cq_menu:
    return
label cq_inicio:
    python:
        nivel=12;player_don='sombra';player_name='Kael';arma_elegida='manolimpia'
        flags={'dorian_recuperado':True};party_activa=['mira','dorian'];party_reserva=[]
        estados_party={};recursos_party={};caidos={};current_node='templo';restaurar_grupo()
        assert not any(label=='ritual_diario_elemental' for titulo,label in acciones_arcos_nodo('templo'))
        flags['regreso_aldenbrock']=True
        assert any(label=='ritual_diario_elemental' for titulo,label in acciones_arcos_nodo('templo'))
        flags['regreso_aldenbrock']=False
    call ritual_diario_elemental
    python:
        cq_grupos=[[],['mira'],['mira','dorian']];cq_i=0
    while cq_i<len(cq_grupos):
        python:
            party_activa=cq_grupos[cq_i]
            b=preparar_batalla([crear_enemigo_db('goblin_ratero')],'bg_combate_bosque')
            b.turno=b.heroes[0]
        scene bg_combate_bosque
        show screen battle_hud
        show screen battle_menu(b.turno)
        call screen cq_pausa
        $ cq_foto('fichas-'+str(len(b.heroes)))
        hide screen battle_menu
        hide screen battle_hud
        $ combate_actual=None
        $ cq_i+=1
    python:
        party_activa=['mira']
        b=preparar_batalla([crear_enemigo_db('goblin_ratero')],'bg_combate_bosque')
        b.turno=b.heroes[0];a=b.heroes[0];m=b.heroes[1]
    scene bg_combate_bosque
    show screen battle_hud
    call screen cq_pausa
    python:
        base=renpy.render(imagen_combate(m.img,205,395),1280,720,0,0).get_size()[1]
        pose=renpy.render(ritual_pose(m,0),1280,720,0,0).get_size()[1]
        assert abs(.84*base-pose)<=1,(base,pose)
        _,_,_,h0=RITUAL_CROPS[RITUAL_POSES['mira'][0]][0]
        for paso in range(6):
            archivo,orden=RITUAL_POSES['mira'];h=RITUAL_CROPS[archivo][orden[paso]][3]
            real=renpy.render(ritual_pose(m,paso),1280,720,0,0).get_size()[1]
            assert abs(real-h*.84*float(base)/h0)<=1,(paso,real)
        assert SPRITES_COMBATE_ARMAS.get(('prota','manolimpia'))
    $ persistent.ritmo_rituales='completa'
    show screen cq_foto_punos
    $ ritual_accion_fisica(a,b.enemies[0])
    hide screen cq_foto_punos
    $ assert not ritual_punos_activo and ritual_actor_activo is None
    $ cq_foto('kael-punos-base')
    $ ritual_actor_activo=m
    show screen ritual_secuencia(visual=RitualVisual(m,[b.enemies[0]],{'elemento':'agua'},2.8))
    call screen cq_pausa
    $ cq_foto('mira-magia')
    hide screen ritual_secuencia
    $ ritual_actor_activo=None
    call screen cq_pausa
    $ cq_foto('mira-base')
    python:
        (CQ_OUT/'RESULTADO.json').write_text(cq_json.dumps({'resultado':'PASS','diario_solo_regreso':True,'grupos':[1,2,3],'mira_altura_base':base,'mira_pose_base':pose,'mira_factor_uniforme':True,'kael_punos_movimiento_impacto':True,'limpieza_animacion':True},indent=2))
        renpy.quit()
