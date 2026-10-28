# Exclusivo de /tmp: reglas reales, pantallas, aprendizaje y ciclo de combate.
default qf_lineas = []
default qf_cola = []
default qf_modo = "reglas"
default qf_turnos = 0
default qf_acciones = 0
default qf_carga = False

init 999 python:
    import json as qf_json
    from pathlib import Path as qf_Path
    qf_out = qf_Path('/home/gerardo/Desktop/btm/jh/docs/combos_freemium_20261010/qa')
    config.label_overrides['start'] = 'qf_inicio'
    config.label_overrides['_main_menu'] = 'qf_menu'

    def qf_seguir(event, interact=True, **kwargs):
        if event == 'show_done' and interact:
            store.qf_lineas.append(str(renpy.get_screen('say').scope.get('what', '')))
            renpy.show_screen('qf_seguir')
    config.all_character_callbacks.append(qf_seguir)

    qf_objetivo_real = elegir_objetivo_combate
    def qf_objetivo(actor, objetivos, pantalla):
        if store.qf_cola:
            indice = store.qf_cola.pop(0)
            return None if indice is None else objetivos[indice]
        return qf_objetivo_real(actor, objetivos, pantalla)
    elegir_objetivo_combate = qf_objetivo

    def qf_grupo(pid):
        b = BattleState()
        b.auto = True
        b.heroes = [crear_heroe('Kael',500,100,12,8,8,'fuego','corte','combate_prota','prota',12,8,8),
                    crear_heroe(pid.capitalize(),500,100,12,8,8,'fuego','corte','combate_'+pid,pid,12,8,8)]
        for h in b.heroes: h.nivel = 5
        b.turno = b.heroes[0]
        b.enemies = [crear_enemigo('Rival QA',99999,0,1,1,1,'tierra','impacto')]
        store.combate_actual = b
        return b

    def qf_combo(pid):
        return next(c for c in COMBOS_FREEMIUM if pid in c['miembros'])

    def qf_reglas():
        store.nivel = 5
        store.player_don = 'fuego'
        store.flags.clear()
        store.caidos.clear()
        store.tecnicas_desbloqueadas[:] = [c['id'] for c in COMBOS_FREEMIUM]
        resultados = {}
        # Los costes y turnos deben ser iguales desde cualquiera de los dos.
        for pid in ('sable','theron','elyra','wren'):
            for iniciador in (0,1):
                b = qf_grupo(pid)
                store.inventario.clear()
                store.inventario.update(runa_fuego=2,eter=10,bateria=10,tonico=10,fenix=10)
                actor = b.heroes[iniciador]
                b.turno = actor
                combo = qf_combo(pid)
                assert participantes_combo_inicial(combo, actor)
                antes = dict(store.inventario)
                ejecutar_combo(combo, actor)
                costos = {'sable':[8,4],'theron':[6,8],'elyra':[0,8],'wren':[4,10]}[pid]
                assert [h.mp for h in b.heroes] == [100-c for c in costos]
                otro = b.heroes[1-iniciador]
                assert otro.turnos_combo_pendientes == 1
                assert consumir_turno_combo_pendiente(otro)
                assert not consumir_turno_combo_pendiente(otro)
                if pid == 'elyra':
                    antes['runa_fuego'] -= 1
                assert dict(store.inventario) == antes
                for indice in (0,1):
                    b = qf_grupo(pid)
                    b.heroes[indice].mp = combo['costos'][b.heroes[indice].pid]-1
                    foto = [(h.hp,h.mp,h.ctb,h.turnos_combo_pendientes) for h in b.heroes]
                    assert not participantes_combo_inicial(combo,b.heroes[0])
                    ejecutar_combo(combo,b.heroes[0])
                    assert foto == [(h.hp,h.mp,h.ctb,h.turnos_combo_pendientes) for h in b.heroes]
                    assert not b.combo_ejecutado
                for problema in ('caido','sueno','pendiente'):
                    b = qf_grupo(pid)
                    if problema == 'caido': b.heroes[1].vivo=False; b.heroes[1].hp=0
                    if problema == 'sueno': b.heroes[1].estados['sueno']=3
                    if problema == 'pendiente': b.heroes[1].turnos_combo_pendientes=1
                    assert not participantes_combo_inicial(combo,b.heroes[0])
            resultados[pid] = {'ambos_iniciadores':True,'costos':costos,'turno_companero':True,'rechaza_caidos_sin_pm_incapacitados':True}
        # Orden exacto de golpes sin depender del azar de daño.
        b = qf_grupo('sable')
        golpes = []
        recibir = b.enemies[0].recibir_dano
        def registrar(dano, atacante=None):
            golpes.append((atacante.pid, bool(b.enemies[0].impacto_critico)))
            return recibir(dano,atacante)
        b.enemies[0].recibir_dano = registrar
        ejecutar_combo(qf_combo('sable'),b.heroes[0])
        assert golpes == [('sable',True),('sable',True),('prota',False),('prota',False)]
        del b.enemies[0].recibir_dano
        b = qf_grupo('sable'); b.enemies[0].hp=1
        ejecutar_combo(qf_combo('sable'),b.heroes[0])
        assert not b.enemies[0].vivo
        resultados['sable']['orden_criticos_normales_y_no_golpea_cadaver']=True
        # Dos curas con una unidad, objetivos independientes y cancelación.
        b=qf_grupo('elyra'); b.heroes[0].hp=b.heroes[1].hp=1
        store.inventario.clear(); store.inventario.update(pocion=1,eter=5,bateria=5,fenix=5,tonico=5)
        assert objetos_combo_elyra(b.heroes[1]) == ['pocion']
        store.qf_cola[:] = [0,1]
        ejecutar_combo(qf_combo('elyra'),b.heroes[0])
        assert [h.hp for h in b.heroes] == [151,151]
        assert store.inventario['pocion']==0 and b.heroes[1].mp==94
        assert not objetos_combo_elyra(b.heroes[1])
        for seleccion in ([0,0],[0,None],[None]):
            b=qf_grupo('elyra'); b.heroes[0].hp=b.heroes[1].hp=1
            store.inventario['pocion']=1
            store.qf_cola[:]=seleccion
            ejecutar_combo(qf_combo('elyra'),b.heroes[0])
            if seleccion == [None]:
                assert not b.combo_ejecutado and store.inventario['pocion']==1 and b.heroes[1].mp==100
            else:
                assert store.inventario['pocion']==0 and b.heroes[1].mp==94
                assert b.heroes[0].hp == (301 if seleccion == [0,0] else 151)
        b=qf_grupo('elyra'); store.inventario.clear(); store.inventario['antidoto']=1
        for h in b.heroes: h.estados={'veneno':5}
        store.qf_cola[:]=[0,0] # Segundo índice 0 ahora es Elyra, ya filtrada Kael.
        ejecutar_combo(qf_combo('elyra'),b.heroes[0])
        assert all('veneno' not in h.estados for h in b.heroes) and store.inventario['antidoto']==0
        for reaccion in ('normal','nulo','absorbe','inmune'):
            b=qf_grupo('elyra'); enemigo=b.enemies[0]; enemigo.hp_max=99999; enemigo.hp=90000
            if reaccion == 'inmune': enemigo.inmune_estados=True
            else: enemigo.afinidades_elementales['fuego']=reaccion
            store.inventario.clear(); store.inventario['runa_fuego']=1
            b.heroes[1].mp=7
            assert not objetos_combo_elyra(b.heroes[1])
            b.heroes[1].mp=8
            ejecutar_combo(qf_combo('elyra'),b.heroes[0])
            assert b.heroes[1].mp==0 and store.inventario['runa_fuego']==0
            assert ('quemadura' in enemigo.estados) == (reaccion=='normal')
            if reaccion=='nulo': assert enemigo.hp==90000
            if reaccion=='absorbe': assert enemigo.hp>90000, (enemigo.hp,enemigo.hp_max,enemigo.afinidades_elementales)
        resultados['elyra'].update(un_objeto_dos_objetivos=True,mismo_objetivo=True,antidoto_doble=True,tonicos_y_reanimadores_excluidos=True,cancelacion_antes_gratis_despues_pagada=True,runas_estado_garantizado_respetan_inmunidad_y_absorcion=True)
        # Prisa sobrevive al lanzamiento, turno cedido y tick; dura 3 acciones.
        b=qf_grupo('wren'); combo=qf_combo('wren')
        ejecutar_combo(combo,b.heroes[0])
        consumir_turno(b.heroes[0],'skill')
        assert all(h.estados['prisa']==3 for h in b.heroes)
        tick_estados(b.heroes[1])
        assert consumir_turno_combo_pendiente(b.heroes[1])
        assert b.heroes[1].estados['prisa']==3
        for h in b.heroes:
            for restantes in (2,1,0):
                tick_estados(h); consumir_turno(h,'atacar')
                assert h.estados.get('prisa',0)==restantes
        b=qf_grupo('wren'); h=b.heroes[1]
        aplicar_estado_obj(h,'prisa',3); consumir_turno(h,'atacar')
        aplicar_estado_obj(h,'prisa',3)
        assert h.estados['prisa']==3
        h.estados['ceguera']=3; tick_estados(h)
        assert h.estados['ceguera']==2 and h.estados['prisa']==3
        resultados['wren'].update(tres_acciones_efectivas=True,refresca_no_acumula=True,otros_estados_sin_cambiar=True)
        # Veinte muestras completas, costes no se duplican por lanzar magia.
        store.flags['theron_combo_muestras']=0
        for i in range(20):
            b=qf_grupo('theron')
            ejecutar_combo(qf_combo('theron'),b.heroes[0])
            assert [h.mp for h in b.heroes]==[94,92]
        assert store.flags['theron_combo_muestras']==20
        b=qf_grupo('theron'); ejecutar_combo(qf_combo('theron'),b.heroes[0])
        assert store.flags['theron_combo_muestras']==20
        store.combate_actual=None
        return resultados

    def qf_load():
        if renpy.session.get('qf_load'):
            renpy.session['qf_load']=False
            b=store.combate_actual
            assert b.heroes[1].estados['prisa']==3 and b.heroes[1].turnos_combo_pendientes==1
            assert [h.mp for h in b.heroes]==[96,90]
            store.qf_carga=True
    config.after_load_callbacks.append(qf_load)

    qf_preparar_real=preparar_batalla
    def qf_preparar(enemigos,bg='bg_combate_bosque'):
        b=qf_preparar_real(enemigos,bg)
        if store.qf_modo=='batalla':
            b.auto=True
            for h in b.heroes: h.mp=100; h.ctb=0 if h.pid=='prota' else 1
            for e in b.enemies: e.ctb=999999
        return b
    preparar_batalla=qf_preparar
    qf_comando_real=comando_auto
    def qf_comando(actor):
        if store.qf_modo=='batalla':
            store.qf_acciones+=1
            if store.qf_acciones==1:
                recordar_comando(actor,'combo',detalle=qf_combo('wren'))
                return 'combo'
            assert store.qf_turnos==1
            if store.qf_acciones<4:
                return 'defender'
            actor.atk=999999
            return 'atacar'
        return qf_comando_real(actor)
    comando_auto=qf_comando
    qf_ceder_real=consumir_turno_combo_pendiente
    def qf_ceder(actor):
        valor=qf_ceder_real(actor)
        if valor and store.qf_modo=='batalla':
            store.qf_turnos+=1
            assert actor.pid=='wren' and actor.estados['prisa']==3
        return valor
    consumir_turno_combo_pendiente=qf_ceder

    def qf_interaccion():
        if store.qf_modo=='pantalla' and renpy.get_screen('battle_combo_elyra_objetos'):
            renpy.show_screen('qf_objetos')
        elif store.qf_modo=='pantalla' and (renpy.get_screen('battle_ally_target') or renpy.get_screen('battle_target')):
            renpy.show_screen('qf_target')
    config.interact_callbacks.append(qf_interaccion)

screen qf_seguir():
    timer .02 action [Hide('qf_seguir'),Function(renpy.end_interaction,True)]
screen qf_checkpoint():
    timer .03 action Return(True)
screen qf_objetos():
    timer .3 action [Function(renpy.screenshot,str(qf_out/'objetos_elyra.png')),Hide('qf_objetos'),Function(renpy.end_interaction,'pocion')]
screen qf_target():
    timer .15 action [Hide('qf_target'),Function(renpy.end_interaction,objetivos_combo_elyra('pocion')[0])]

label qf_menu:
    return
label qf_inicio:
    $ preferences.text_cps=0
    $ current_node='biblioteca'
    $ qf_resultado=qf_reglas()
    $ party_activa[:]=['wren']
    $ party_reserva[:]=['sable','theron','elyra']
    $ tecnicas_desbloqueadas[:]=[]
    python:
        for pid in ('sable','theron','elyra','wren'):
            afinidad[pid]=14
            assert not puede_aprender_combo_freemium(pid)
            afinidad[pid]=15
            assert puede_aprender_combo_freemium(pid)
    call aprender_combo_freemium('sable')
    call aprender_combo_freemium('theron')
    call aprender_combo_freemium('elyra')
    call aprender_combo_freemium('wren')
    $ assert len(tecnicas_desbloqueadas)==4
    $ assert flags['theron_combo_conclusion']
    $ qf_antes=len(qf_lineas)
    call aprender_combo_freemium('theron')
    $ assert qf_antes==len(qf_lineas)
    $ assert sum(l.startswith('Combo aprendido:') for l in qf_lineas)==4
    $ qf_resultado['aprendizaje_15_permanente_y_conclusion_20_unica']=True
    $ limpiar_reparto()
    $ qf_modo='pantalla'
    $ b=qf_grupo('elyra')
    $ b.auto=False
    $ b.heroes[0].hp=b.heroes[1].hp=1
    $ inventario.clear()
    $ inventario.update(pocion=1,eter=10,bateria=10)
    scene bg_bosque_gris
    show screen battle_hud
    $ ejecutar_combo(qf_combo('elyra'),b.heroes[0])
    $ assert inventario['pocion']==0 and b.heroes[0].hp==301 and b.heroes[1].mp==94
    hide screen battle_hud
    $ qf_modo='guardada'
    $ b=qf_grupo('wren')
    $ ejecutar_combo(qf_combo('wren'),b.heroes[0])
    $ consumir_turno(b.heroes[0],'skill')
    call screen qf_checkpoint
    if not qf_carga:
        $ renpy.save('qa-freemium')
        $ renpy.session['qf_load']=True
        $ combate_actual.heroes[1].estados.clear()
        $ combate_actual.heroes[1].turnos_combo_pendientes=0
        $ renpy.load('qa-freemium')
    $ assert qf_carga
    $ combate_actual=None
    $ qf_modo='batalla'
    call iniciar_batalla([crear_enemigo('Rival QA',99999,0,1,1,1,'tierra','impacto')],'bg_bosque_gris')
    $ assert _return and qf_turnos==1
    $ qf_resultado.update(resultado='PASS',guardar_cargar_prisa_y_turno=True,batalla_real_turno_cedido=qf_turnos,pantallas_objetos_y_objetivos=True)
    $ (qf_out/'resultado.json').write_text(qf_json.dumps(qf_resultado,ensure_ascii=False,indent=2)+'\n')
    $ (qf_out/'dialogos.json').write_text(qf_json.dumps(qf_lineas,ensure_ascii=False,indent=2)+'\n')
    $ renpy.quit()
