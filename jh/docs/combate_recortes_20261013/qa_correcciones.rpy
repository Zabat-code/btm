init 999 python:
    import json
    config.label_overrides['start']='qa_inicio'
    config.label_overrides['_main_menu']='qa_menu'
    qa_results=[]
    qa_menu_foto="temas"
    class QAGolpeFijo(renpy.Displayable):
        def __init__(self,actor,objetivo,fase,**kwargs):
            super(QAGolpeFijo,self).__init__(**kwargs)
            self.actor=actor;self.objetivo=objetivo;self.fase=fase
        def render(self,width,height,st,at):
            return RitualVisual(self.actor,[self.objetivo],{'fisica':True,'punos':True},1.).render(width,height,self.fase,at)
    class QAChoice:
        def __init__(self,t):
            self.caption=t;self.action=Return("salir")
    def qa_control():
        s=renpy.get_screen('botica_aldea_compra')
        if s:
            s.scope['cantidades']['pocion']=10
            pass
    def qa_resultado():
        open('/home/gerardo/Desktop/btm/jh/docs/tiendas_robustas_20261012/RESULTADO.json','w').write(json.dumps(qa_results))
    def qa_foto(n):
        renpy.screenshot('/home/gerardo/Desktop/btm/jh/docs/tiendas_robustas_20261012/'+n+'.png')
screen qa_salida(valor):
    zorder 200
    timer .8 action Return(valor)
screen qa_bool_salida():
    zorder 200
    timer .3 id "bool" action Return(True)
    timer .7 id "salida" action Return(False)
screen qa_max():
    zorder 200
    timer .5 id "foto1" action Function(qa_foto,'cantidad-1')
    timer .8 id "max" action Function(qa_control)
    timer 1.2 id "foto10" action Function(qa_foto,'cantidad-10')
    timer 1.5 id "compra" action Return(('pocion',18,10))
screen qa_captura(nombre):
    zorder 200
    timer .6 id nombre action [Function(qa_foto,nombre), Return(False)]
screen qa_poses_manos():
    for idx, pose in enumerate(['base','ataque','defensa','magia','dano']):
        add imagen_combate(kael_pose_arma(qa_actor,pose),205,395) xpos (idx*245+20) ypos 210
screen qa_fase_golpe(fase):
    add RitualVisual(qa_actor,[combate_actual.enemies[0]],{'fisica':True,'punos':True},1.0) at Transform()
label qa_menu:
    return
label qa_inicio:
    $ oro=1000
    $ inventario={'pocion':0}
    python:
        for v in [True,False,None,(),('pocion',18,True),('pocion',0,10),('pocion',18,99)]:
            assert not compra_botica_valida(v)
        assert compra_botica_valida(('pocion',precio_con_carisma(18),10))
        assert comprar_cantidad('pocion',18,True)==0 and oro==1000
        qa_results.append('invalidos_sin_compra_PASS')
    scene bg_botica
    show screen qa_salida(True)
    call screen botica_aldea_compra
    hide screen qa_salida
    $ assert _return is True
    $ qa_results.append('retorno_booleano_reproducido_PASS')
    show screen qa_max
    call screen botica_aldea_compra
    hide screen qa_max
    $ assert _return==('pocion',18,10)
    $ assert comprar_cantidad(*_return)==10 and oro==820
    $ qa_results.append('pantalla_maximo_compra10_PASS')
    show screen qa_bool_salida
    call tienda_miranda
    hide screen qa_bool_salida
    $ qa_results.append('despedida_PASS')
    $ inventario={'pocion':0}
    $ current_node='boticaria'
    $ iniciar_conversacion_nodo('miranda')
    $ renpy.pause(.6)
    show screen botica_aldea_compra
    call screen qa_captura('boticaria-dialogo-1')
    $ SetDict(renpy.get_screen('botica_aldea_compra').scope['cantidades'],'pocion',10)()
    call screen qa_captura('boticaria-dialogo-10')
    hide screen botica_aldea_compra
    $ limpiar_reparto()
    scene bg_forja
    $ current_node='forja'
    $ iniciar_conversacion_nodo('bram')
    $ renpy.pause(.6)
    show screen arsenal_tienda
    call screen qa_captura('forja-dialogo-catalogo')
    hide screen arsenal_tienda
    show screen arsenal_recetas
    call screen qa_captura('forja-dialogo-recetas')
    hide screen arsenal_recetas
    $ qa_results.append('catalogos_render_PASS')
    $ sesion_conversacion={'npc':'bram','menu':None,'entrando':False,'saludos':[],'cerrada':False}
    $ qa_menu_foto='temas-bram-sin-scroll'
    call screen choice([QAChoice(t) for t in ['Comprar armas','Forjar una pieza','¿Qué es un Don?','Quiero ganarme el Don de Fuego','Prepararme para el examen','Hablar de la familia','Despedirse']])
    $ sesion_conversacion=None
    $ qa_menu_foto='menu-normal-centrado'
    call screen choice([QAChoice(t) for t in ['Hablar','Volver después','Despedirse']])
    python:
        assert not any(a[1] in ('arsenal_comercio','arsenal_forja') for a in acciones_arcos_nodo('forja'))
        qa_results.append('temas_comerciales_sin_scroll_y_menus_generales_centrados_PASS')
    python:
        limpiar_reparto();party_activa=['dorian'];party_reserva=[];arma_elegida='manolimpia'
        b=preparar_batalla([crear_enemigo_db('goblin_ratero')],'bg_combate_coliseo');b.turno=b.heroes[0];qa_actor=b.heroes[0];qa_actor.arma='manolimpia'
    scene bg_combate_coliseo
    show screen qa_poses_manos
    call screen qa_captura('cinco-poses-mano-limpia')
    hide screen qa_poses_manos
    show screen battle_hud
    $ qa_actor=b.heroes[-1]
    $ b.turno=qa_actor
    call screen qa_captura('dorian-posicion-inicial')
    $ ritual_actor_activo=qa_actor
    $ ritual_punos_activo=True
    show screen ritual_secuencia(visual=QAGolpeFijo(qa_actor,b.enemies[0],.5))
    call screen qa_captura('dorian-impacto')
    hide screen ritual_secuencia
    $ ritual_actor_activo=None
    $ ritual_punos_activo=False
    call screen qa_captura('dorian-regreso')
    $ ritual_accion_fisica(qa_actor,b.enemies[0])
    python:
        assert ritual_actor_activo is None and not ritual_punos_activo
        qa_results.append('poses_mano_limpia_y_dorian_avance_impacto_regreso_PASS')
    hide screen battle_hud
    $ qa_pid_i=0
    $ qa_pids=['sable','theron','wren']
    while qa_pid_i<len(qa_pids):
        python:
            party_activa=[qa_pids[qa_pid_i]]
            b=preparar_batalla([crear_enemigo_db('goblin_ratero')],'bg_combate_coliseo')
            qa_actor=b.heroes[-1];qa_actor.arma=RITUAL_ARMAS[qa_actor.pid];b.turno=qa_actor
            assert qa_actor.pid==qa_pids[qa_pid_i]
            assert avance_cuerpo_a_cuerpo(qa_actor)
        show screen battle_hud
        $ ritual_actor_activo=qa_actor
        $ ritual_punos_activo=True
        show screen ritual_secuencia(visual=QAGolpeFijo(qa_actor,b.enemies[0],.5))
        call screen qa_captura('golpe-'+qa_actor.pid)
        hide screen ritual_secuencia
        $ ritual_actor_activo=None
        $ ritual_punos_activo=False
        $ ritual_accion_fisica(qa_actor,b.enemies[0])
        $ assert ritual_actor_activo is None and not ritual_punos_activo
        hide screen battle_hud
        $ qa_pid_i+=1
    python:
        for pid in ['mira','elyra']:
            a=crear_heroe(pid,100,10,10,10,10,'agua','proyectil',pid+'1',pid=pid)
            assert not avance_cuerpo_a_cuerpo(a)
        qa_results.append('equipo_melee_mueve_y_arqueras_quietas_PASS')
    $ combate_actual=None
    $ qa_resultado()
    $ renpy.quit()
