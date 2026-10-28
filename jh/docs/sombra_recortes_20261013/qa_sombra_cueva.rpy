init 999 python:
    import json
    config.label_overrides['_main_menu']='qa_menu'
    config.label_overrides['start']='qa_start'
    qa_out='/home/gerardo/Desktop/btm/jh/docs/sombra_recortes_20261013/'
    class QASombra(renpy.Displayable):
        def render(self,w,h,st,at):
            return RitualVisual(qa_actor,[b.enemies[0]],{'elemento':'sombra','tipo':'ofensiva'},1.).render(w,h,.76,at)
screen qa_atlas():
    for i,pose in enumerate(['base','ataque','defensa','magia','dano','recuperacion']):
        add imagen_combate(kael_pose_arma(qa_actor,pose),205,395) xpos (i*205) ypos 210
label qa_menu:
    return
label qa_start:
    $ player_don='sombra'
    $ party_activa=['mira']
    $ b=preparar_batalla([crear_enemigo('Karmilla',440,30,12,8,20,'sombra','corte',True,'karmilla_alterada')],'bg_combate_cueva')
    $ qa_actor=b.heroes[0]
    $ qa_actor.arma='impacto'
    scene bg_combate_cueva
    show screen qa_atlas
    $ renpy.pause(.5)
    $ renpy.screenshot(qa_out+'hacha-seis-poses.png')
    hide screen qa_atlas
    show screen battle_hud
    $ ritual_actor_activo=qa_actor
    show screen ritual_secuencia(visual=QASombra())
    $ renpy.pause(.5)
    $ renpy.screenshot(qa_out+'sombra-contra-karmilla.png')
    hide screen ritual_secuencia
    hide screen battle_hud
    $ ritual_actor_activo=None
    python:
        recursos_party['prota']={'hp':1,'mp':0}
        recursos_party['mira']={'hp':1,'mp':0}
        caidos={}
        restaurar_grupo()
        for pid in ('prota','mira'):
            datos,hp,mp=asegurar_recursos(pid)
            assert datos['hp']==hp and datos['mp']==mp
    $ current_node='cueva_refugio'
    show screen descanso_cueva_mira
    $ renpy.pause(.5)
    $ renpy.screenshot(qa_out+'cueva-descanso.png')
    $ open(qa_out+'resultado.json','w').write(json.dumps({'render_sombra':'PASS','poses_hacha':6,'restaurar_kael_mira':'PASS'}))
    $ renpy.quit()
