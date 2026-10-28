default qt_etapa = 0
default qt_resultados = {}
default qt_dialogos = False
init 999 python:
    import json as qt_json
    from pathlib import Path as qt_Path
    import os as qt_os
    config.label_overrides['start']='qt_preview' if qt_os.environ.get('QT_UI_ONLY') else 'qt_inicio'
    config.label_overrides['_main_menu']='qt_menu'
    qt_dir=qt_Path(config.basedir).parent
    def qt_trace(nombre,anormal): print('QA label',nombre,flush=True)
    config.label_callback=qt_trace
    def qt_carga(): renpy.session['qt_cargada']=True
    config.after_load_callbacks.append(qt_carga)
    def qt_click():
        if store.qt_dialogos and renpy.get_screen('say'): renpy.end_interaction(True)
    qt_preparar=preparar_batalla
    def preparar_batalla(enemigos,bg='bg_combate_bosque'):
        b=qt_preparar(enemigos,bg)
        if enemigos and enemigos[0].nombre=='Ensayo contador real':
            b.auto=True
            b.heroes[0].atk=999
            for e in b.enemies: e.hp_max=e.hp=2; e.agi=1; e.es_jefe=False
        return b
    def qt_rebase():
        store.tiempo_arcos_snapshot=None; store.tiempo_reloj_snapshot=None; store.tiempo_dias_snapshot=None
        tiempo_iniciar()
    def qt_foto(nombre): renpy.screenshot(str(qt_dir/(nombre+'.png')))
screen qt_checkpoint():
    timer .3 action Return()
screen qt_clicker():
    zorder 200
    timer .1 repeat True action Function(qt_click)
label qt_menu:
    return
label qt_inicio:
    python:
        flags['llegada_ciudadela']=True
        campana_etapa='previa'; current_node='biblioteca'
        dia=4; dia_ciudadela=3; bloque='mañana'
        party_activa=[]; caidos={}; recursos_party={}; oro=200
        qt_rebase()
        assert tiempo_peleas_acumuladas==0
        # Guardada anterior: el progreso existente no crea deuda retroactiva.
        arc_stage['mira']=3
        qt_rebase(); tiempo_actualizar()
        assert (dia,bloque,dia_ciudadela)==(4,'mañana',3)
        arc_stage['mira']=0; qt_rebase()
    $ qt_dialogos=True
    show screen qt_clicker
    call mira_etapa1
    hide screen qt_clicker
    $ qt_dialogos=False
    $ assert bloque=='mañana'
    $ tiempo_actualizar()
    $ assert bloque=='tarde'
    $ tiempo_actualizar()
    $ assert bloque=='tarde'
    $ qt_dialogos=True
    show screen qt_clicker
    call mira_etapa1
    hide screen qt_clicker
    $ qt_dialogos=False
    $ tiempo_actualizar()
    $ assert bloque=='tarde'
    python:
        # Escena campaña y etapa son el MISMO evento.
        arc_stage['mira']=3
        campana_escenas.append('mira_regreso_casa')
        flags['mira_madre_congelada']=True
        tiempo_actualizar()
        assert bloque=='noche'
        # Entrenamiento que ya gastó tanda, sin cargo duplicado.
        trio_actualizar(arven_sesiones=1)
        avanzar_bloque()
        tiempo_actualizar()
        assert (dia,bloque,dia_ciudadela)==(5,'mañana',4)
        # Los scripts heredados que ya actualizan Ciudadela no suman dos días.
        avanzar_hasta_manana(); dia_ciudadela+=1
        tiempo_actualizar()
        assert (dia,bloque,dia_ciudadela)==(6,'mañana',5)
        # Dos eventos genéricos reales, dos tandas.
        historias_postdemo_estado['arcos']['BAL-01']={'paso':2}
        tiempo_actualizar()
        assert bloque=='noche'
        qt_resultados['arcos']='etapa real, repetición gratis, alias sin duplicado, entrenamiento con coste previo, dos pasos genéricos, migración sin retroactividad'
        qt_resultados['reloj']='medianoche sincroniza ambos días; dormir heredado no suma doble'
        tiempo_peleas_acumuladas=0; tiempo_tandas_batalla_pendientes=0
        bloque='mañana'; qt_rebase()
        qt_n=0
    $ qt_dialogos=True
    show screen qt_clicker
    while qt_n<9:
        $ qt_e=crear_enemigo('Ensayo contador real',2,0,1,1,1,'tierra','manolimpia',False,'lobo_salvaje1')
        $ qt_e.sin_recompensa=True
        call iniciar_batalla([qt_e],'bg_combate_bosque',nonlethal=True)
        $ qt_n+=1
        $ assert tiempo_peleas_acumuladas==qt_n and tiempo_tandas_batalla_pendientes==0
        $ tiempo_actualizar()
        $ assert bloque=='mañana'
    $ qt_etapa=1
    call screen qt_checkpoint
    $ renpy.save('tandas-nueve')
    if not renpy.session.get('qt_cargada'):
        $ tiempo_peleas_acumuladas=0
        $ renpy.load('tandas-nueve')
    $ assert tiempo_peleas_acumuladas==9
    $ qt_e=crear_enemigo('Ensayo contador real',2,0,1,1,1,'tierra','manolimpia',False,'lobo_salvaje1')
    $ qt_e.sin_recompensa=True
    call iniciar_batalla([qt_e],'bg_combate_bosque',nonlethal=True)
    hide screen qt_clicker
    $ qt_dialogos=False
    $ assert tiempo_peleas_acumuladas==0 and tiempo_tandas_batalla_pendientes==1 and bloque=='mañana'
    $ tiempo_actualizar()
    $ assert bloque=='tarde' and tiempo_tandas_batalla_pendientes==0
    python:
        # Reentrada del cierre no vuelve a contar el mismo combate.
        qt_b=BattleState(); tiempo_contar_pelea(qt_b); tiempo_contar_pelea(qt_b)
        assert tiempo_peleas_acumuladas==1
        qt_b=BattleState(); qt_b.teatro_audicion=True; tiempo_contar_pelea(qt_b)
        assert tiempo_peleas_acumuladas==1
        avanzar_hasta_manana(); tiempo_actualizar()
        assert tiempo_peleas_acumuladas==1
        qt_resultados['peleas']='10 combates ejecutados por iniciar_batalla/battle_end; 9 sin coste, décimo una tanda; guardar/cargar conserva resto; idempotencia y teatro excluido; dormir conserva resto'
        dia_ciudadela=29; bloque='noche'; qt_rebase()
        tiempo_tandas_batalla_pendientes=1; tiempo_actualizar()
        assert dia_ciudadela==30 and bloque=='mañana'
        assert not flags.get('asalto_ciudadela_iniciado')
        qt_resultados['dia30']='el avance nuevo alcanza el umbral existente; no dispara asalto dentro del cierre de batalla'
        asalto['fase']='rescate'; tiempo_tandas_batalla_pendientes=1; qt_clock=tiempo_reloj()
        tiempo_actualizar()
        assert tiempo_tandas_batalla_pendientes==1 and tiempo_reloj()==qt_clock
        asalto['fase']='terminado'; tiempo_actualizar()
        assert tiempo_tandas_batalla_pendientes==0 and tiempo_reloj()==qt_clock+1
        # Runas: seis elementos, una copia, sin PM; inmunidad y absorción.
        current_node='bosque_gris'; campana_etapa='previa'; caidos={}
        b=preparar_batalla([crear_enemigo('Blanco runas',9999,0,1,1,1,'tierra','manolimpia')])
        h=b.heroes[0]; b.turno=h; h.mp=7; h.mag=60; h.nivel=15
        for el in ('fuego','agua','tierra','aire','luz','sombra'):
            e=b.enemies[0]; e.hp=e.hp_max; e.estados={}
            inventario['runa_'+el]=1
            usado,msg=usar_item_batalla('runa_'+el,e)
            assert usado and inventario['runa_'+el]==0 and h.mp==7 and e.hp<e.hp_max,el
        e=b.enemies[0]; e.hp=e.hp_max//2; qt_hp=e.hp; e.afinidades_elementales['fuego']='nulo'; inventario['runa_fuego']=1
        ok,msg=usar_item_batalla('runa_fuego',e)
        assert ok and e.hp==qt_hp and inventario['runa_fuego']==0
        e.afinidades_elementales['fuego']='absorbe'; inventario['runa_fuego']=1
        ok,msg=usar_item_batalla('runa_fuego',e)
        assert ok and e.hp>qt_hp and inventario['runa_fuego']==0
        qt_resultados['runas']='seis elementos ejecutados; consume copia, no PM, respeta nulo y absorbe'
        for el in ('fuego','agua','tierra','aire','luz','sombra'): inventario['runa_'+el]=1
    scene bg_combate_bosque
    show screen battle_item_menu(actor=b.heroes[0])
    call screen qt_checkpoint
    $ qt_foto('runas-menu')
    hide screen battle_item_menu
    python:
        combate_actual=None
        party_activa=['mira']; party_reserva=['sable']
        armas_poseidas=['corte','punzante','mazas','impacto','proyectil']; inventario['espada_militar']=1
        armas_objetos_equipo={}
        antes_mira=stats_companero('mira')['fue']
        equipo_equipar('mira','espada_militar')
        assert equipo_objeto('mira')=='espada_militar' and arma_personaje('mira')=='corte'
        assert stats_companero('mira')['fue']>=antes_mira
        assert 'espada_militar' not in equipo_opciones('prota')
        equipo_equipar('mira','manolimpia'); equipo_equipar('prota','espada_militar')
        assert equipo_objeto('prota')=='espada_militar' and arma_elegida=='corte'
        assert stat_prota('fue')-_equipo_stat_original('fue')==3
        equipo_equipar('sable','punzante')
        assert arma_personaje('sable')=='punzante'
        b=preparar_batalla([crear_enemigo('Control equipo',9999,0,1,1,1,'tierra','manolimpia')])
        assert b.heroes[0].arma=='corte' and b.heroes[1].arma=='manolimpia'
        assert len(EQUIPO_ARMAS)==14
        combate_actual=None
        qt_resultados['armas']='14 objetos de equipo, familias, activos y reserva; copias limitadas; cambiar familia llega al combatiente'
    scene bg_herreria_thrain
    show screen mochila_equipo
    call screen qt_checkpoint
    $ qt_foto('armas-menu')
    hide screen mochila_equipo
    python:
        (qt_dir/'RESULTADOS.json').write_text(qt_json.dumps(dict(qt_resultados),ensure_ascii=False,indent=2)+'\n')
    $ renpy.quit()

label qt_preview:
    python:
        party_activa=['mira']; party_reserva=['sable']
        armas_poseidas=['corte','punzante','mazas','impacto','proyectil']
        inventario['espada_militar']=1
        equipo_equipar('prota','espada_militar')
    scene bg_herreria_thrain
    show screen pantalla_mochila(tab_inicial='equipo')
    call screen qt_checkpoint
    $ qt_foto('armas-mochila')
    hide screen pantalla_mochila
    $ renpy.quit()
