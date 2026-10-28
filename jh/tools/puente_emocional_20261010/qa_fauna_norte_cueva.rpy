# Fixture aislada: reglas, CTB/IA reales, render y guardar/cargar; sin GameShark.
default qn_cargada = False
default qn_real = False
default qn_confusiones = []
init 999 python:
    import json as _qn_json
    import traceback as _qn_traceback
    from pathlib import Path as _qn_Path
    _qn_doc = _qn_Path('/home/gerardo/Desktop/btm/jh/docs/fauna_norte_20261011/qa')
    _qn_doc.mkdir(parents=True, exist_ok=True)
    config.label_overrides['start'] = 'qn_inicio'
    config.label_overrides['_main_menu'] = 'qn_menu'
    def qn_reset(lv, grupo=('mira',), arma='corte'):
        store.nivel = lv
        store.party_activa = list(grupo)
        store.caidos.clear()
        store.recursos_party.clear()
        store.estados_party.clear()
        store.gameshark_god_mode = False
        store.gameshark_one_hit = False
        store.gameshark_bypass_locks = False
        store.ajuste_dificultad = 0
        store.player_don = 'fuego'
        store.arma_elegida = arma
        store.flags['llegada_ciudadela'] = True
        store.flags['dorian_recuperado'] = True
        store.campana_etapa = 'previa'
    def qn_simular(lv, grupo, enemigos, estrategia, semilla):
        renpy.not_infinite_loop(60)
        renpy.random.seed(semilla)
        random.seed(semilla)
        qn_reset(lv, grupo, 'mazas' if estrategia and grupo == ('mira','dorian') else 'corte')
        b = preparar_batalla(enemigos)
        inicio = sum(h.hp for h in b.heroes)
        pasos = 0
        magias = 0
        while heroes_vivos() and enemigos_vivos() and pasos < 250:
            actor = elegir_actor()
            b.turno = actor
            impedido = estado_impide_turno(actor)
            confundido = 'confusion' in actor.estados
            tick_estados(actor)
            accion = 'atacar'
            if actor.vivo and not impedido:
                if confundido and resolver_confusion_turno(actor):
                    pass
                elif actor.es_enemigo:
                    ejecutar_ia_enemigo(actor)
                else:
                    herido = min(heroes_vivos(), key=lambda h:float(h.hp)/h.hp_max)
                    amenaza = any(getattr(e,'cargando_ataque',False) and getattr(e,'objetivo_norte',None) == actor.pid for e in enemigos_vivos())
                    if estrategia and actor.pid == 'mira' and herido.hp < herido.hp_max * .55 and actor.mp >= 5:
                        magia = next(m for m in MAGIAS['mira'] if m['id'] == 'cura')
                        ejecutar_magia(actor, magia, herido)
                        magias += 1
                        accion = 'magic'
                    elif estrategia and amenaza:
                        actor.defendiendo = True
                        accion = 'defender'
                    else:
                        objetivo = min(enemigos_vivos(), key=lambda e:e.hp)
                        if estrategia and actor.pid == 'mira' and actor.mp >= 4:
                            ejecutar_magia(actor, MAGIAS['mira'][0], objetivo)
                            magias += 1
                            accion = 'magic'
                        else:
                            objetivo.recibir_dano(calcular_dano(actor, objetivo), actor)
            consumir_turno(actor, accion)
            pasos += 1
        return {'victoria':bool(heroes_vivos() and not enemigos_vivos()), 'acciones':pasos,
                'hp_restante':sum(h.hp for h in b.heroes), 'hp_inicial':inicio, 'magias':magias}
    def qn_reglas_y_balance():
        qn_reset(8)
        comprobadas = []
        for nodo, formaciones in NORTE_FORMACIONES.items():
            store.current_node = nodo
            assert zona_encuentro_actual() == 'montanas_ciudadela'
            assert NODOS[nodo]['salvaje']
            assert fondo_encuentro_actual() == NODOS[nodo]['bg']
            for semilla in range(30):
                renpy.random.seed(semilla)
                enemigos = generar_encuentro_zona(zona_encuentro_actual())
                assert len(enemigos) == 3
                assert tuple(e.db_id for e in enemigos) in formaciones
                assert all(e.nivel == NORTE_NIVELES[nodo] and e.db_id in FAUNA_NORTE_PERFILES for e in enemigos)
                assert all(renpy.has_image(e.img) for e in enemigos)
            comprobadas.append(nodo)
        # Regla general: tres normales; tutorial previo y roca conservados.
        store.current_node = 'bosque_adela'
        for seed in range(30):
            renpy.random.seed(seed)
            assert len(generar_encuentro_zona('ciudadela')) == 3
        store.campana_etapa = 'ballenar'
        for seed in range(10):
            renpy.random.seed(seed)
            assert len(generar_encuentro_zona('puerto_ballenar')) == 3
        store.campana_etapa = 'previa'
        store.flags['llegada_ciudadela'] = False
        store.nivel = 1
        assert len(generar_encuentro_zona('aldenbrock')) == 1
        store.flags['llegada_ciudadela'] = True
        store.current_node = 'cresta_norte'
        # El calendario y el nivel del jugador no alteran niveles regionales.
        for lv in (1,99):
            store.nivel = lv
            assert generar_encuentro_zona('montanas_ciudadela')[0].nivel == 11
        for nodo,eid in CUEVA_ROCA_NODOS.items():
            store.current_node = nodo
            assert zona_encuentro_actual() == 'subsuelo_roca'
            tipos = set()
            for semilla in range(30):
                renpy.random.seed(semilla)
                es = generar_encuentro_zona(zona_encuentro_actual())
                assert len(es) == 2 and all(e.db_id == eid for e in es)
                assert all(e.nivel == CUEVA_ROCA_PERFILES[eid]['nivel'] for e in es)
                assert all(bestiario_id(e.nombre) == eid for e in es)
                tipos.add(tuple(e.variante_roca for e in es))
            assert tipos == set(CUEVA_ROCA_FORMACIONES)
        store.flags['dorian_recuperado'] = False
        assert not nodo_destino_disponible('cueva_dorian_ciudadela','subsuelo_tramo_1')
        assert not nodo_destino_disponible('cueva_rocas_norte','subsuelo_tramo_7')
        assert probabilidad_encuentro_nodo('subsuelo_tramo_1') == 0
        assert not acciones_arcos_nodo('subsuelo_tramo_5')
        store.flags['dorian_recuperado'] = True
        assert nodo_destino_disponible('cueva_dorian_ciudadela','subsuelo_tramo_1')
        for i in range(1,5):
            assert nodo_destino_disponible('subsuelo_tramo_%d'%i,'subsuelo_tramo_%d'%(i+1))
        assert not nodo_destino_disponible('subsuelo_tramo_5','subsuelo_tramo_6')
        assert any(a[1] == 'subsuelo_dragon_falla' for a in acciones_arcos_nodo('subsuelo_tramo_5'))
        store.flags['dragon_subsuelo_derrotado'] = True
        assert nodo_destino_disponible('subsuelo_tramo_5','subsuelo_tramo_6')
        assert nodo_destino_disponible('subsuelo_tramo_6','subsuelo_tramo_5')
        store.flags['dragon_subsuelo_derrotado'] = False
        qn_reset(8)
        cabra = crear_enemigo_db('cabra_pizarra',8)
        b = preparar_batalla([cabra]); h = b.heroes[0]
        for hero in b.heroes: hero.hp_max = hero.hp = 1000
        assert 'baja la cabeza' in ejecutar_ia_enemigo(cabra)
        objetivo = fauna_norte_objetivo(cabra,heroes_vivos())
        renpy.random.seed(8); random.seed(8)
        desnudo = fauna_norte_golpe(cabra,objetivo,1.65)
        objetivo.defendiendo = True
        renpy.random.seed(8); random.seed(8)
        protegido = fauna_norte_golpe(cabra,objetivo,1.65)
        assert protegido == max(1,desnudo//2)
        ejecutar_ia_enemigo(cabra)
        assert cabra.df < cabra.df_norte_reposo
        ejecutar_ia_enemigo(cabra)
        assert cabra.df == cabra.df_norte_reposo
        lince = crear_enemigo_db('lince_cristal',8)
        b.enemies = [lince]
        b.heroes[1].hp = 250
        ejecutar_ia_enemigo(lince)
        assert lince.objetivo_norte == b.heroes[1].pid
        ejecutar_ia_enemigo(lince)
        antes = lince.mp
        ejecutar_ia_enemigo(lince)
        assert lince.mp == antes - 4
        lince.mp = 0; lince.ai_turn = 2
        assert 'sin PM' in ejecutar_ia_enemigo(lince)
        buitre = crear_enemigo_db('buitre_risco',8)
        b.enemies = [buitre]
        ejecutar_ia_enemigo(buitre)
        lento = next(h for h in b.heroes if 'fangoso' in h.estados)
        d = ctb_delay(lento)
        curar_estados_obj(lento)
        assert ctb_delay(lento) < d
        aplicar_estado_obj(lento,'veneno',3)
        antes = lento.hp; tick_estados(lento)
        assert lento.hp < antes
        curar_estados_obj(lento)
        assert 'veneno' not in lento.estados
        # Confusión realmente golpea y puede acertar a un aliado; inmunidad evita aplicarla.
        b.enemies = [crear_enemigo_db('armadillo_ocre')]
        amigos = False
        for semilla in range(40):
            renpy.random.seed(semilla); random.seed(semilla)
            for hero in b.heroes: hero.hp = 1000; hero.vivo = True
            msg = resolver_confusion_turno(b.heroes[0])
            amigos = amigos or (msg is not None and b.heroes[1].hp < 1000)
        assert amigos
        aplicar_estado_obj(h,'inmunidad',2)
        assert not aplicar_estado_obj(h,'confusion',3)
        diferencias = []
        for eid,perfil in CUEVA_ROCA_PERFILES.items():
            qn_reset(perfil['nivel'],('mira','dorian'))
            roca = crear_enemigo_db(eid); b = preparar_batalla([roca]); h = b.heroes[0]
            datos = []
            for arma in ('corte','mazas'):
                h.arma = arma; renpy.random.seed(33); random.seed(33)
                datos.append(calcular_dano(h,roca))
            renpy.random.seed(33)
            magia = dano_magico(h,roca,10,'fuego')[0]
            assert datos[1] > datos[0] and magia > datos[0]
            diferencias.append({'id':eid,'filo':datos[0],'maza':datos[1],'magia':magia,'df':roca.df,'mdef':roca.mdef})
        balance = []
        escenarios = [('sur_anterior',8,('mira',),('lobo_ceniza','lobo_ceniza'),None),
            ('ladera_cuervos',7,('mira',),('cuervo_montanes',)*3,7),
            ('paso',8,('mira',),('cabra_pizarra','buitre_risco','cuervo_montanes'),8),
            ('linces',8,('mira',),('lince_cristal',)*3,8),
            ('cresta',11,('mira',),('cabra_pizarra','lince_cristal','buitre_risco'),11)]
        for eid,perfil in CUEVA_ROCA_PERFILES.items():
            escenarios.append((eid,perfil['nivel'],('mira','dorian'),(eid,eid),perfil['nivel']))
        escenarios.append(('dragon_falla',20,('mira','dorian'),('dragon_falla',),20))
        for nombre,lv,grupo,ids,lv_enemigo in escenarios:
            for estrategia in (False,True):
                muestras = []
                for semilla in range(10):
                    es = [crear_variante_cueva(eid,i==1) if eid in CUEVA_ROCA_PERFILES else crear_enemigo_db(eid,lv_enemigo) for i,eid in enumerate(ids)]
                    if nombre == 'dragon_falla': es[0].ai_profile = 'dragon_falla'
                    muestras.append(qn_simular(lv,grupo,es,estrategia,semilla))
                balance.append({'escenario':nombre,'nivel_grupo':lv,'estrategia':estrategia,
                    'victorias':sum(m['victoria'] for m in muestras),'muestras':len(muestras),
                    'acciones_promedio':sum(m['acciones'] for m in muestras)/len(muestras),
                    'hp_restante_promedio':sum(m['hp_restante'] for m in muestras)/len(muestras),
                    'hp_inicial':muestras[0]['hp_inicial'], 'magias':sum(m['magias'] for m in muestras)})
        informe = {'resultado':'PASS','nodos_norte':comprobadas,'acceso_y_derrumbe':True,
            'defender_carga':True,'magia_con_coste':True,'veneno_y_antidoto':True,'confusion_con_fuego_amigo':True,
            'mazas_y_magia':diferencias,'balance_simulado':balance,'limite':'Muestras con recursos llenos al iniciar cada combate; no prueba de desgaste de todo el recorrido.'}
        (_qn_doc/'reglas_balance.json').write_text(_qn_json.dumps(informe,ensure_ascii=False,indent=2))
    def qn_pruebas():
        try:
            qn_reglas_y_balance()
        except Exception:
            (_qn_doc/'error.txt').write_text(_qn_traceback.format_exc())
            renpy.quit()
    def qn_cargar():
        if getattr(store,'qn_guardada',False):
            assert store.combate_actual.enemies[0].objetivo_norte == store.qn_objetivo
            assert store.combate_actual.enemies[0].cargando_ataque
            store.qn_cargada = True
            renpy.session['qn_cargada'] = True
    config.after_load_callbacks.append(qn_cargar)
    def qn_auto_say(event,interact=True,**kwargs):
        if event == 'show_done' and interact: renpy.show_screen('qn_auto_say')
    config.all_character_callbacks.append(qn_auto_say)
    _qn_preparar = preparar_batalla
    def preparar_batalla(es,bg='bg_combate_bosque'):
        b = _qn_preparar(es,bg)
        if store.qn_real:
            b.auto = True
            # Fixture: arrancar con el estado para ejercer el gancho del bucle
            # incluso si la formación cae antes del primer eco.
            for h in b.heroes: aplicar_estado_obj(h, 'confusion', 3)
        return b
    _qn_confusion = resolver_confusion_turno
    def resolver_confusion_turno(actor):
        msg = _qn_confusion(actor)
        if store.qn_real and msg: store.qn_confusiones.append(msg)
        return msg
screen qn_auto_say():
    timer .1 action [Hide('qn_auto_say'),Function(renpy.end_interaction,True)]
screen qn_pausa():
    timer .7 action Return(True)
label qn_menu:
    return
label qn_inicio:
    $ preferences.text_cps = 0
    $ renpy.session.pop('qn_cargada', None)
    $ qn_pruebas()
    $ qn_reset(8)
    $ current_node = 'paso_montanoso'
    $ bestiario_encuentros.clear()
    $ bestiario_derrotados.clear()
    $ combate_actual = preparar_batalla([crear_enemigo_db('cabra_pizarra',8),crear_enemigo_db('buitre_risco',8)], NODOS[current_node]['bg'])
    $ assert all(not mostrar_recursos_enemigo(e) for e in combate_actual.enemies)
    $ combate_actual.mensaje = ejecutar_ia_enemigo(combate_actual.enemies[0])
    $ qn_objetivo = combate_actual.enemies[0].objetivo_norte
    $ qn_guardada = True
    show screen battle_hud
    call screen qn_pausa
    $ renpy.screenshot(str(_qn_doc/'norte_carga.png'))
    python:
        renpy.not_infinite_loop(60)
        renpy.save('qa-fauna-carga')
        if not renpy.session.get('qn_cargada'): renpy.load('qa-fauna-carga')
    $ assert qn_cargada
    hide screen battle_hud
    $ qn_guardada = False
    $ qn_reset(14,('mira','dorian'),'mazas')
    $ current_node = 'subsuelo_tramo_2'
    $ combate_actual = preparar_batalla([crear_variante_cueva('murcielago_eco'),crear_variante_cueva('murcielago_eco',True)], NODOS[current_node]['bg'])
    show screen battle_hud
    call screen qn_pausa
    $ renpy.screenshot(str(_qn_doc/'cueva_murcielagos.png'))
    hide screen battle_hud
    $ qn_reset(16,('mira','dorian'),'mazas')
    $ current_node = 'subsuelo_tramo_3'
    $ combate_actual = preparar_batalla([crear_variante_cueva('arana_pedernal'),crear_variante_cueva('arana_pedernal',True)], NODOS[current_node]['bg'])
    show screen battle_hud
    call screen qn_pausa
    $ renpy.screenshot(str(_qn_doc/'cueva_aranas.png'))
    hide screen battle_hud
    $ qn_reset(14,('mira','dorian'),'mazas')
    $ current_node = 'subsuelo_tramo_2'
    $ renpy.random.seed(7)
    $ qn_real = True
    call iniciar_batalla([crear_variante_cueva('murcielago_eco'),crear_variante_cueva('murcielago_eco',True)], NODOS[current_node]['bg'])
    $ assert qn_confusiones
    $ (_qn_doc/'resultado.json').write_text(_qn_json.dumps({'resultado':'PASS','guardar_cargar_carga':qn_cargada,'batalla_real_ganada':bool(_return),'confusiones_bucle_real':list(qn_confusiones),'capturas':['norte_carga.png','cueva_murcielagos.png','cueva_aranas.png']},ensure_ascii=False,indent=2))
    $ renpy.quit()
