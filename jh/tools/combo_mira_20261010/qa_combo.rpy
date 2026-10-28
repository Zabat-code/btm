# Se instala solo en la copia temporal: reglas, pantallas y ciclo de batalla real.
default qc_modo = "reglas"
default qc_lineas = []
default qc_aprendizajes = 0
default qc_cancelaciones = 0
default qc_turnos_cedidos = 0
default qc_carga_ok = False
default qc_triple_carga_ok = False
default qc_triple_turnos = 0

init 999 python:
    import json as _qc_json
    from pathlib import Path as _qc_Path
    _qc_out = _qc_Path('/home/gerardo/Desktop/btm/jh/docs/combo_mira_20261010/qa')
    config.label_overrides['start'] = 'qc_inicio'
    config.label_overrides['_main_menu'] = 'qc_menu'
    config.label_overrides['dialogo_mira'] = 'qc_charla_umbral'

    def qc_say(event, interact=True, **kwargs):
        if event == 'show_done' and interact:
            vista = renpy.get_screen('say')
            texto = str(vista.scope.get('what', ''))
            store.qc_lineas.append(texto)
            if texto.startswith('Combo aprendido:'):
                store.qc_aprendizajes += 1
            if texto.startswith('¡Este tipo no se muere!'):
                renpy.show_screen('qc_capturar_triple')
            else:
                renpy.show_screen('qc_seguir')
    config.all_character_callbacks.append(qc_say)

    def qc_reglas():
        store.nivel = 5
        store.afinidad['mira'] = 14
        store.flags['ataque_aldea'] = False
        store.caidos.clear()
        store.tecnicas_desbloqueadas[:] = []
        assert not puede_aprender_combo_mira()
        store.afinidad['mira'] = 15
        assert puede_aprender_combo_mira()
        store.flags['ataque_aldea'] = True
        assert not puede_aprender_combo_mira()
        store.flags['llegada_ciudadela'] = True
        assert puede_aprender_combo_mira()
        store.flags['ataque_aldea'] = False
        store.flags['llegada_ciudadela'] = False
        store.tecnicas_desbloqueadas.append('kael_mira_auxilios')
        assert not puede_aprender_combo_mira()
        store.afinidad['mira'] = 0
        b = BattleState()
        b.heroes = [crear_heroe('Kael',100,8,12,8,8,'fuego','corte','combate_prota','prota',12,8,99),
                    crear_heroe('Mira',120,8,10,8,9,'agua','corte','combate_mira','mira',12,8,7),
                    crear_heroe('Dorian',140,8,15,10,7,'tierra','corte','combate_dorian','dorian',8,8,4)]
        b.enemies = [crear_enemigo('Rival QA',9999,0,1,1,1,'tierra','impacto')]
        store.combate_actual = b
        b.heroes[0].hp, b.heroes[1].hp, b.heroes[2].hp = 10, 20, 30
        cura = next(m for m in magias_actor(b.heroes[1]) if m['id'] == 'cura')
        esperado = []
        for h in b.heroes:
            b.heroes[1].mp = 5
            ejecutar_magia(b.heroes[1],cura,h)
            esperado.append(h.hp)
        b.heroes[0].hp, b.heroes[1].hp, b.heroes[2].hp = 10, 20, 30
        b.heroes[0].mp = b.heroes[1].mp = 8
        combo = next(c for c in combos_disponibles(b.heroes[0]) if c['id']=='kael_mira_auxilios')
        b.heroes[0].ctb, b.heroes[1].ctb = 0, 1
        ejecutar_combo(combo,b.heroes[0])
        assert [h.hp for h in b.heroes] == esperado
        assert [h.mp for h in b.heroes[:2]] == [4,4]
        assert b.heroes[1].turnos_combo_pendientes == 1
        assert not any(c['id']=='kael_mira_auxilios' for c in combos_disponibles(b.heroes[0]))
        foto = [(h.ctb,h.turnos_combo_pendientes) for h in b.heroes]
        assert len(preview_ctb(6)) == 6 and preview_ctb(0) == []
        assert foto == [(h.ctb,h.turnos_combo_pendientes) for h in b.heroes]
        assert consumir_turno_combo_pendiente(b.heroes[1])
        assert b.heroes[1].ctb == 1+ctb_delay(b.heroes[1],'skill')
        assert not consumir_turno_combo_pendiente(b.heroes[1])
        for h in b.heroes[:2]:
            h.mp = 8
        ejecutar_combo(combo,b.heroes[1])
        assert [h.mp for h in b.heroes[:2]] == [4,4]
        assert b.heroes[0].turnos_combo_pendientes == 1
        b.heroes[0].turnos_combo_pendientes = 0
        for pid in (0,1):
            b.heroes[0].mp = b.heroes[1].mp = 8
            b.heroes[pid].mp = 3
            antes = [(h.hp,h.mp,h.turnos_combo_pendientes) for h in b.heroes]
            assert not combos_disponibles(b.heroes[0])
            ejecutar_combo(combo,b.heroes[0])
            assert antes == [(h.hp,h.mp,h.turnos_combo_pendientes) for h in b.heroes]
        b.heroes[0].mp = b.heroes[1].mp = 8
        b.heroes[1].vivo = False
        assert not combos_disponibles(b.heroes[0])
        b.heroes[1].vivo = True
        b.heroes[1].estados = {'sueno':2}
        assert not combos_disponibles(b.heroes[0])
        b.heroes[1].estados = {}
        b.heroes[2].hp = 0
        b.heroes[2].vivo = False
        inventario_antes = dict(store.inventario)
        ejecutar_combo(combo,b.heroes[0])
        assert not b.heroes[2].vivo and b.heroes[2].hp == 0
        assert dict(store.inventario) == inventario_antes
        return {'costes':[4,4],'curacion_igual_a_mira':True,'no_reanima':True,
                'sin_cobro_parcial':True,'ambos_iniciadores':True,'repetible_tras_ceder_turno':True,
                'sin_pocion':True,'aprendizaje_permanente':True,'preview_no_muta':True}

    def qc_carga():
        if renpy.session.get('qc_cargando_triple'):
            renpy.session['qc_cargando_triple'] = False
            assert store.flags['combo_triple_puente']
            assert all(store.recursos_party[pid]['hp'] == 1 for pid in ('prota','mira'))
            assert all(store.recursos_party[pid]['mp'] == 0 for pid in ('prota','mira','dorian'))
            assert not any(store.caidos.get(pid,0) for pid in ('prota','mira','dorian'))
            store.qc_triple_carga_ok = True
        if renpy.session.get('qc_cargando'):
            renpy.session['qc_cargando'] = False
            b = store.combate_actual
            assert [h.mp for h in b.heroes[:2]] == [4,4]
            assert b.heroes[1].turnos_combo_pendientes == 1
            assert 'kael_mira_auxilios' in store.tecnicas_desbloqueadas
            store.qc_carga_ok = True
    config.after_load_callbacks.append(qc_carga)

    _qc_preparar = preparar_batalla
    def qc_batalla(enemigos, bg='bg_combate_bosque'):
        b = _qc_preparar(enemigos,bg)
        b.auto = store.qc_modo == 'aprende_batalla' or store.qc_modo.startswith('troll_')
        for e in b.enemies:
            e.ctb = 100000
            if b.auto: e.hp = 1
        for h in b.heroes:
            h.hp = max(1,h.hp_max//3)
            h.mp = 8
            h.ctb = 0 if h.pid == 'prota' else 1
        if store.qc_modo.startswith('troll_'):
            superviviente = store.qc_modo.split('_', 1)[1]
            for h in b.heroes:
                h.hp = 30 if h.pid == superviviente else 0
                h.vivo = h.hp > 0
                h.mp = 0
                h.atk = 99999
                if not h.vivo: store.caidos[h.pid] = 1
        return b
    preparar_batalla = qc_batalla

    _qc_ceder = consumir_turno_combo_pendiente
    def qc_ceder(actor):
        resultado = _qc_ceder(actor)
        if resultado and store.qc_modo == 'triple_turnos':
            b = store.combate_actual
            assert actor.pid in ('mira','dorian')
            assert [h.mp for h in b.heroes] == [4,4,4]
            store.qc_triple_turnos += 1
            if store.qc_triple_turnos == 2:
                for e in b.enemies:
                    e.hp = 0
                    e.vivo = False
        if resultado and store.qc_modo == 'turnos':
            b = store.combate_actual
            assert actor.pid == 'mira' and actor.turnos_combo_pendientes == 0
            kael = next(h for h in b.heroes if h.pid=='prota')
            assert kael.ctb == ctb_delay(kael,'skill')
            assert [h.mp for h in b.heroes] == [4,4]
            store.qc_turnos_cedidos += 1
            for e in b.enemies:
                e.hp = 0
                e.vivo = False
        return resultado
    consumir_turno_combo_pendiente = qc_ceder

    def qc_interact():
        (_qc_out/'progreso.txt').write_text('%s\n%s\n%s' % (store.qc_modo, renpy.get_filename_line(), str([(n, bool(renpy.get_screen(n))) for n in ('say','battle_menu','battle_combo_menu','choice')])))
        if store.qc_modo not in ('turnos','triple_turnos'): return
        b = store.combate_actual
        if renpy.get_screen('battle_combo_menu'):
            renpy.show_screen('qc_elegir')
        elif renpy.get_screen('battle_menu'):
            if store.qc_cancelaciones and store.qc_modo == 'turnos':
                assert [h.mp for h in b.heroes] == [8,8] and b.turno.ctb == 0
            renpy.show_screen('qc_comando')
    config.interact_callbacks.append(qc_interact)

    def qc_elegir():
        renpy.hide_screen('qc_elegir')
        if not store.qc_cancelaciones:
            store.qc_cancelaciones += 1
            renpy.end_interaction(None)
        else:
            assert renpy.screenshot(str(_qc_out/'selector.png'))
            cid = 'kael_mira_dorian' if store.qc_modo == 'triple_turnos' else 'kael_mira_auxilios'
            combo = next(c for c in combos_disponibles(store.combate_actual.turno) if c['id']==cid)
            renpy.end_interaction(combo)

screen qc_seguir():
    timer .03 action [Hide('qc_seguir'), Function(renpy.end_interaction,True)]
screen qc_capturar_triple():
    timer .2 action [Function(renpy.screenshot,str(_qc_out/'triple.png')),Hide('qc_capturar_triple'),Function(renpy.end_interaction,True)]
screen qc_checkpoint():
    timer .05 action Return(True)
screen qc_comando():
    timer .1 action [Hide('qc_comando'), Function(renpy.end_interaction,'combo')]
screen qc_elegir():
    timer .4 action Function(qc_elegir)

label qc_menu:
    return
label qc_charla_umbral:
    $ modificar_afinidad('mira',1)
    return
label qc_inicio:
    $ preferences.text_cps = 0
    $ player_name = 'Kael'
    $ player_don = 'fuego'
    $ arma_elegida = 'corte'
    $ current_node = 'casa_mira'
    $ qc_resultado = qc_reglas()
    $ qc_modo = 'guardada'
    call screen qc_checkpoint
    if not qc_carga_ok:
        $ renpy.save('qa-combo-pendiente')
        $ renpy.session['qc_cargando'] = True
        $ combate_actual.heroes[1].turnos_combo_pendientes = 0
        $ combate_actual.heroes[0].mp = 0
        $ renpy.load('qa-combo-pendiente')
    $ assert qc_carga_ok
    $ combate_actual = None
    $ tecnicas_desbloqueadas[:] = []
    $ afinidad['mira'] = 14
    $ qc_modo = 'charla'
    call conversacion_npc('mira')
    $ assert qc_aprendizajes == 1 and 'kael_mira_auxilios' in tecnicas_desbloqueadas
    call aprender_combo_kael_mira
    $ assert qc_aprendizajes == 1
    $ party_activa[:] = ['mira']
    $ current_node = 'claro_entrenamiento'
    $ qc_modo = 'turnos'
    call iniciar_batalla([crear_enemigo('Rival QA',9999,0,1,1,1,'tierra','impacto')],'bg_claro_entrenamiento')
    $ assert _return and qc_cancelaciones == 1 and qc_turnos_cedidos == 1
    $ tecnicas_desbloqueadas.remove('kael_mira_auxilios')
    $ afinidad['mira'] = 15
    $ qc_modo = 'aprende_batalla'
    call iniciar_batalla([crear_enemigo('Rival QA',10,0,1,1,1,'tierra','impacto')],'bg_claro_entrenamiento')
    $ assert _return and qc_aprendizajes == 2
    # Se agotan de verdad los PV del troll con dos caídos y los tres sin PM.
    $ flags['ataque_aldea'] = True
    $ party_activa[:] = ['mira','dorian']
    $ qc_supervivientes = ['prota','mira','dorian']
    while qc_supervivientes:
        $ qc_vivo = qc_supervivientes.pop(0)
        $ qc_modo = 'troll_' + qc_vivo
        $ flags.pop('combo_triple_puente',None)
        $ caidos.clear()
        $ qc_troll = crear_troll_puente()
        call iniciar_batalla([qc_troll],'bg_bosque_gris')
        $ assert _return and sum(h.vivo for h in b.heroes) == 1
        call combo_triple_troll_guion(b, qc_troll)
        python:
            assert qc_troll.vivo and qc_troll.hp == 1
            assert all(h.vivo and h.mp == 0 for h in b.heroes)
            assert all(h.hp == (30 if h.pid == qc_vivo else 1) for h in b.heroes)
            assert all(recursos_party[h.pid]['hp'] == h.hp and recursos_party[h.pid]['mp'] == 0 for h in b.heroes)
            assert not any(caidos.get(h.pid,0) for h in b.heroes)
            assert len(flags['combo_triple_puente_resultado']['magias']) == 3
            assert flags['combo_triple_puente_resultado']['dano'] > 0
            assert combate_actual is None and not dialogo_ilustrado
        call combo_triple_troll_guion(b,qc_troll)
    call screen qc_checkpoint
    if not qc_triple_carga_ok:
        $ renpy.save('qa-triple-puente')
        $ renpy.session['qc_cargando_triple'] = True
        $ recursos_party['mira']['hp'] = 0
        $ caidos['mira'] = 1
        $ flags['combo_triple_puente'] = False
        $ renpy.load('qa-triple-puente')
    $ assert qc_triple_carga_ok
    call secuencia_puente_ilustrada
    $ assert not dialogo_ilustrado and audio_puente_fase == 'huida'
    # Volver a caer después del puente: regalo único, reanimación y mochila llena.
    $ caidos['mira'] = 1
    $ recursos_party['mira']['hp'] = 0
    $ inventario['bateria'] = 10
    $ flags.pop('karmilla_bateria_regalada',None)
    $ current_node = 'casa_karmilla_exterior'
    scene bg_casa_karmilla_exterior
    show karmilla_civil at sprite_dialogo
    call karmilla_bateria_auxilio
    python:
        assert flags['karmilla_bateria_regalada']
        assert not caidos.get('mira',0) and recursos_party['mira']['hp'] == max(1,maximos_personaje('mira')[0]//4)
        assert inventario['bateria'] == 10 and recursos_party['mira']['mp'] == 0
        assert caido_llegada_karmilla() is None
        antes = dict(recursos_party['mira'])
        usar_item_fuera('bateria','mira')
        assert antes == dict(recursos_party['mira']) and inventario['bateria'] == 10
        caidos['mira'] = 1
        recursos_party['mira']['hp'] = 0
        assert bateria_regalada_karmilla('mira') is None
        assert inventario['bateria'] == 10 and caidos['mira'] == 1
        usar_item_fuera('bateria','mira')
        assert inventario['bateria'] == 9 and not caidos.get('mira',0)
        flags.pop('karmilla_bateria_regalada',None)
        caidos['prota'] = 1
        recursos_party['prota']['hp'] = 0
        assert caido_llegada_karmilla() == 'prota'
        bateria_regalada_karmilla('prota')
        assert not caidos.get('prota',0) and recursos_party['prota']['hp'] > 0
        assert inventario['bateria'] == 9
        # El Dorian desaparecido nunca dispara un auxilio imposible en la casa.
        caidos['dorian'] = 1
        recursos_party['dorian']['hp'] = 0
        assert caido_llegada_karmilla() is None
    # Técnica normal después del rescate: jamás reanima ni llama a la escena.
    python:
        caidos.clear()
        flags['dorian_perdido'] = True
        flags['dorian_recuperado'] = True
        flags['llegada_ciudadela'] = True
        party_activa[:] = ['mira','dorian']
        datos_escena = dict(flags['combo_triple_puente_resultado'])
        contador_escena = sum(linea.startswith('¡Este tipo no se muere!') for linea in qc_lineas)
        qb = BattleState()
        qb.heroes = [crear_heroe(pid,100,8,20,10,10,el,'corte',None,pid,20,10,8) for pid,el in (('prota','fuego'),('mira','agua'),('dorian','tierra'))]
        qb.enemies = [crear_enemigo('Rival QA',99999,0,1,1,1,'tierra','impacto')]
        combate_actual = qb
        flags['dorian_recuperado'] = False
        assert not any(c['id']=='kael_mira_dorian' for c in combos_disponibles(qb.heroes[0]))
        flags['dorian_recuperado'] = True
        for iniciador in qb.heroes:
            for h in qb.heroes:
                h.hp = 20; h.mp = 8; h.turnos_combo_pendientes = 0
            hp_enemigo = qb.enemies[0].hp
            triple = next(c for c in combos_disponibles(iniciador) if c['id']=='kael_mira_dorian')
            ejecutar_combo(triple,iniciador)
            assert [h.mp for h in qb.heroes] == [4,4,4]
            assert [h.hp for h in qb.heroes] == [20,20,20]
            assert qb.enemies[0].hp < hp_enemigo
            assert all(h.turnos_combo_pendientes == (0 if h is iniciador else 1) for h in qb.heroes)
        for invalido in qb.heroes:
            for h in qb.heroes:
                h.mp = 8; h.turnos_combo_pendientes = 0
            invalido.mp = 3
            antes = [(h.hp,h.mp) for h in qb.heroes]
            ejecutar_combo(triple,qb.heroes[0])
            assert antes == [(h.hp,h.mp) for h in qb.heroes]
            assert not any(c['id']=='kael_mira_dorian' for c in combos_disponibles(qb.heroes[0]))
            invalido.mp = 8; invalido.hp = 0; invalido.vivo = False
            ejecutar_combo(triple,qb.heroes[0])
            assert invalido.hp == 0 and not invalido.vivo
            invalido.hp = 20; invalido.vivo = True
        combate_actual = None
        restaurar_grupo()
    $ qc_modo = 'triple_turnos'
    call iniciar_batalla([crear_enemigo('Rival QA',99999,0,1,1,1,'tierra','impacto')],'bg_bosque_gris')
    $ assert _return and qc_triple_turnos == 2
    $ assert dict(flags['combo_triple_puente_resultado']) == datos_escena
    $ assert sum(linea.startswith('¡Este tipo no se muere!') for linea in qc_lineas) == contador_escena
    $ assert not dialogo_ilustrado and not renpy.get_screen('triple_puente_reparto')
    $ flags['combo_triple_puente'] = False
    $ qc_antes_guardia = [(h.hp,h.mp) for h in b.heroes]
    call combo_triple_troll_guion(b,qc_troll)
    $ assert ejecutar_triple_puente(b,qc_troll) is None
    $ assert not flags['combo_triple_puente'] and qc_antes_guardia == [(h.hp,h.mp) for h in b.heroes]
    $ flags['combo_triple_puente'] = True
    $ qc_resultado.update(triple_normal_costes=[4,4,4],triple_normal_tres_iniciadores=True,triple_normal_dos_turnos_cedidos=qc_triple_turnos,triple_normal_no_repite_escena=True,triple_normal_bloquea_caidos_y_sin_pm=True,triple_sin_mp_con_dos_caidos=True,tres_supervivientes_posibles=True,troll_sigue_vivo=True,caidos_vuelven_con_un_pv=True,secuencia_puente=True,karmilla_regalo_unico=True,bateria_fuera_combate=True,mochila_llena=True,guardar_cargar_triple=qc_triple_carga_ok)
    $ qc_resultado.update(resultado='PASS',guardar_cargar=qc_carga_ok,cancelar_sin_coste=True,turno_real_cedido=qc_turnos_cedidos,aprendizaje_charla_y_batalla=True)
    $ (_qc_out/'resultado.json').write_text(_qc_json.dumps(qc_resultado,ensure_ascii=False,indent=2)+'\n')
    $ (_qc_out/'dialogos.json').write_text(_qc_json.dumps(qc_lineas,ensure_ascii=False,indent=2)+'\n')
    $ renpy.quit()
