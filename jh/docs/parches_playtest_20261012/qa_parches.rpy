init 999 python:
    import json as pq_json
    from pathlib import Path as PqPath
    PQ=PqPath('/home/gerardo/Desktop/btm/jh/docs/parches_playtest_20261012');PQ.mkdir(exist_ok=True)
    config.label_overrides['start']='pq_inicio'
    config.label_overrides['_main_menu']='pq_menu'
    def pq_foto(nombre):renpy.screenshot(str(PQ/(nombre+'.png')))
screen pq_pausa(nombre):
    zorder 200
    timer .5 id nombre action [Function(pq_foto,nombre),Return()]
label pq_menu:
    return
label pq_inicio:
    python:
        player_name='Kael';nivel=12;player_don='sombra';party_activa=['mira','dorian'];party_reserva=['wren'];caidos={};recursos_party={};estados_party={}
        flags.update(dorian_recuperado=True,tutorial_don_obtenido=True);current_node='subsuelo_tramo_6';bloque='mañana';restaurar_grupo()
        assert aviso_exploracion_nodo(current_node)
        flags['dragon_subsuelo_derrotado']=True
        assert nodo_destino_disponible(current_node,'subsuelo_tramo_5')
        assert not aviso_exploracion_nodo(current_node)
        inventario={'pocion':0};oro=1000
        assert comprar_cantidad('pocion',18,10)==10 and oro==820
        assert comprar_cantidad('pocion',18,10)==0 and oro==820
        antes=dict(inventario);usar_item_fuera('pocion','prota');assert dict(inventario)==antes
        recursos_party['mira']['hp']-=30
    scene bg_botica
    show screen seleccionar_objetivo_fuera
    call screen pq_pausa('objetivos-salud')
    hide screen seleccionar_objetivo_fuera
    show screen botica_aldea_compra
    call screen pq_pausa('botica-cantidad')
    hide screen botica_aldea_compra
    scene bg_mina_tunel_2
    show screen nodo_screen('subsuelo_tramo_6')
    call screen pq_pausa('reloj-paso-abierto')
    hide screen nodo_screen
    python:
        fugitivo_estado='rescatado';ladrones_historia.update(fase='plan',plan='mira',entrada=True,base=True)
        assert not npc_visible('ld_vigia')
        ladrones_historia['plan']='wren';assert not npc_visible('ld_vigia')
        ladrones_historia['plan']='dorian';assert npc_visible('ld_vigia')
        assert nodo_destino_disponible('ladrones_guarida','ladrones_dormitorio')
        current_node='ladrones_dormitorio';bloque='noche'
    scene bg_ladrones_dormitorio
    call ladrones_noche_casa
    python:
        assert flags.get('ladrones_noche_mira')
        dia+=1
    call ladrones_noche_casa
    python:
        assert flags.get('ladrones_noche_dorian')
        dia+=1
    call ladrones_noche_casa
    python:
        assert flags.get('ladrones_noche_wren')
        arma_elegida='corte';b=preparar_batalla([crear_enemigo_db('goblin_ratero')],'bg_combate_coliseo');b.turno=b.heroes[0]
        pq_familias=list(POSES_ARMAS);pq_i=0
    while pq_i<len(pq_familias):
        python:
            a=b.heroes[0];a.arma=pq_familias[pq_i];a.pose_arte='base'
        scene bg_combate_coliseo
        show screen battle_hud
        call screen pq_pausa('kael-'+a.arma+'-base')
        $ a.pose_arte='defensa'
        call screen pq_pausa('kael-'+a.arma+'-defensa')
        $ a.pose_arte='dano'
        call screen pq_pausa('kael-'+a.arma+'-dano')
        $ a.pose_arte='ataque'
        call screen pq_pausa('kael-'+a.arma+'-ataque')
        $ ritual_actor_activo=a
        show screen ritual_secuencia(visual=RitualVisual(a,[b.enemies[0]],{'elemento':'sombra'},1000))
        # Render the actual magic pose as an overlay for scale comparison.
        hide screen ritual_secuencia
        $ a.pose_arte='magia'
        $ ritual_actor_activo=None
        call screen pq_pausa('kael-'+a.arma+'-magia')
        hide screen battle_hud
        $ pq_i+=1
    python:
        pq_actores=['mira','dorian','theron','wren','elyra','sable'];pq_j=0
    while pq_j<len(pq_actores):
        python:
            party_activa=[pq_actores[pq_j]]
            b=preparar_batalla([crear_enemigo_db('goblin_ratero')],'bg_combate_coliseo')
            a=b.heroes[-1];a.arma=RITUAL_ARMAS[a.pid];b.turno=a
        scene bg_combate_coliseo
        show screen battle_hud
        call screen pq_pausa('magia-'+a.pid+'-normal')
        $ ritual_actor_activo=a
        show screen ritual_secuencia(visual=RitualVisual(a,[b.enemies[0]],{'tipo':'ofensiva','elemento':a.elemento},1.5))
        $ renpy.pause(.4,hard=True)
        $ pq_foto('magia-'+a.pid+'-cast')
        hide screen ritual_secuencia
        $ ritual_actor_activo=None
        hide screen battle_hud
        $ pq_j+=1
    python:
        assert not magia_aura_permitida(crear_enemigo('Arpía',100,10,10,10,10,'aire','impacto',False,'karmilla1'))
        assert not magia_aura_permitida(crear_enemigo_db('cuervo_montanes'))
        guardia=crear_enemigo_db('ladron_muelle');assert magia_aura_permitida(guardia)
        e=crear_enemigo_db('lobo_ceniza',12);combate_actual=b;b.enemies=[e]
        assert hasattr(e,'magia_natural')
        if not getattr(e,'ai_profile',None):
            antes=e.mp;e.turno_magia_natural=2;ejecutar_ia_enemigo(e);assert e.mp==antes-2
        PQ.joinpath('RESULTADO.json').write_text(pq_json.dumps({'estado':'PASS','compras10':True,'curacion_previa':True,'paso_dragon':True,'vigia_planes':True,'dormitorio_noches3':True,'poses_familias6':True,'aura_criaturas':True},indent=2))
    $ renpy.quit()

label pq_capture(nombre):
    $ renpy.pause(.4,hard=True)
    $ pq_foto(nombre)
    return
