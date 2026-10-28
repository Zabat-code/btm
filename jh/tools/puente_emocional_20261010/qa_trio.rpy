# Copia aislada: elecciones reales, costes, límites, combate y guardar/cargar.
default qt_opciones = []
default qt_menus = []
default qt_textos = []
default qt_batallas = []
default qt_guardar_soborno = False
default qt_fallo_guardias = False
init 999 python:
    import json as _qt_json
    from pathlib import Path as _qt_Path
    _qt_doc = _qt_Path('/home/gerardo/Desktop/btm/jh/docs/trio_20261011/qa')
    _qt_doc.mkdir(parents=True,exist_ok=True)
    config.label_overrides['start'] = 'qt_inicio'
    config.label_overrides['_main_menu'] = 'qt_menu'
    def qt_say(event, interact=True, **kwargs):
        if event == 'show_done' and interact: renpy.show_screen('qt_say')
    config.all_character_callbacks.append(qt_say)
    def qt_avanzar():
        vista = renpy.get_screen('say')
        if vista:
            texto = str(vista.scope.get('what',''))
            store.qt_textos.append(texto)
            for prefix,archivo in [('Quiero dejar de robar','indigo_dialogo.png'),('Mis padres quieren','azucena_dialogo.png'),('Si gano esta apuesta','bautista_dialogo.png')]:
                if texto.startswith(prefix): renpy.screenshot(str(_qt_doc/archivo))
        renpy.hide_screen('qt_say')
        renpy.end_interaction(True)
    def qt_tiempo_dialogo():
        vista = renpy.get_screen('say')
        texto = str(vista.scope.get('what','')) if vista else ''
        return .8 if texto.startswith(('Quiero dejar de robar','Mis padres quieren','Si gano esta apuesta')) else .05
    def qt_interact():
        if renpy.get_screen('choice'): renpy.show_screen('qt_elegir')
    config.interact_callbacks.append(qt_interact)
    def qt_elegir():
        renpy.hide_screen('qt_elegir')
        vista = renpy.get_screen('choice')
        assert vista and store.qt_opciones
        caption = store.qt_opciones.pop(0)
        items = vista.scope['items']
        item = next((i for i in items if i.caption == caption),None)
        assert item is not None, (caption,[i.caption for i in items])
        store.qt_menus.append([i.caption for i in items])
        if caption == 'Negociar el paso · 20 monedas':
            renpy.screenshot(str(_qt_doc/'ren_control_opciones.png'))
        return renpy.run(item.action)
    def qt_reset(grupo=('mira','dorian')):
        store.nivel = 10
        store.party_activa = list(grupo)
        store.recursos_party.clear(); store.caidos.clear(); store.estados_party.clear()
        store.player_don = 'fuego'; store.arma_elegida = 'corte'
        store.gameshark_god_mode = False; store.gameshark_one_hit = False
        store.gameshark_bypass_locks = False; store.ajuste_dificultad = 0
        store.campana_etapa = 'previa';store.current_node = 'puerta_montanas'
        store.flags['llegada_ciudadela'] = True
        store.flags['dorian_recuperado'] = True
        store.flags.pop('ren_control_salida',None)
        store.flags.pop('ren_control_salida_via',None)
        store.fugitivo_estado = 'en_ruta';store.fugitivo_identidad = True
        store.oro = 100; store.carisma = 1
        store.qt_guardar_soborno = False; store.qt_fallo_guardias = False
        limpiar_reparto()
    _qt_preparar = preparar_batalla
    def preparar_batalla(es,bg='bg_combate_bosque'):
        b = _qt_preparar(es,bg)
        b.auto = True
        store.qt_batallas.append([getattr(e,'db_id',None) for e in es])
        if store.qt_fallo_guardias:
            # Fixture de la rama de derrota; no es prueba de balance.
            for h in b.heroes:
                h.recibir_dano(h.hp + 1)
        return b
    def qt_bajas(cantidad):
        b = preparar_batalla([crear_enemigo_db('goblin_ratero') for _ in range(cantidad)])
        for e in b.enemies: e.recibir_dano(e.hp + 1)
        b.ganada = True
        contar_goblins_encargo(b)
        return b
screen qt_say():
    timer qt_tiempo_dialogo() action Function(qt_avanzar)
screen qt_elegir():
    timer .3 action Function(qt_elegir)
screen qt_pausa():
    timer .3 action Return(True)
label qt_menu:
    return
label qt_inicio:
    $ preferences.text_cps = 0
    $ qt_reset(('mira','dorian'))
    $ nivel = 24
    $ campana_etapa = 'mundo_abierto'
    $ historias_postdemo_estado = {'version':1,'arcos':{},'visitas':{},'trio':{}}
    $ qt_opciones = ['Practicar · Una tanda, sin muertes ni consumo de suministros']*3
    $ current_node = 'rov_camino'
    scene expression NODOS[current_node]["bg"]
    call trio_arven
    call trio_arven
    call trio_arven
    $ assert trio_estado()['arven_sesiones'] == 3 and not qt_opciones
    $ current_node = 'rov_boticaria'
    scene expression NODOS[current_node]["bg"]
    call trio_ilis
    call trio_ilis
    $ qt_opciones = ['Acompañarla y dejar que empiece']
    call trio_ilis
    call trio_ilis
    $ assert trio_estado()['ilis_paso'] == 4 and not qt_opciones
    $ current_node = 'wyn_taberna'
    scene expression NODOS[current_node]["bg"]
    call trio_fael
    $ current_node = 'wyn_templo'
    scene expression NODOS[current_node]["bg"]
    call trio_fael
    $ current_node = 'wyn_taberna'
    scene expression NODOS[current_node]["bg"]
    $ qt_opciones = ['Dividir la tarea en pasos pequeños']
    call trio_fael
    call trio_fael
    $ assert trio_arcos_completos() and not qt_opciones
    $ current_node = 'templo_refugio'
    scene expression NODOS[current_node]["bg"]
    call trio_formacion
    $ assert trio_estado()['fase'] == 'formados'
    $ current_node = 'gremio'
    scene expression NODOS[current_node]["bg"]
    $ assert not any(label == 'trio_expedicion' for texto,label in acciones_arcos_nodo(current_node))
    call trio_expedicion
    $ assert trio_estado()['fase'] == 'formados'
    $ current_node = 'coliseo'
    scene expression NODOS[current_node]["bg"]
    $ qt_opciones = ['Duelo de equipo · Sin muertes ni consumo de suministros']
    call trio_duelo
    $ assert trio_estado()['fase'] == 'duelo'
    $ assert len(qt_batallas[-1]) == 3
    $ qt_arcos_finales = _trio_copiar(historias_postdemo_estado)
    $ flags['dragon_falla_vencido_por_prota'] = True
    $ flags['dragon_subsuelo_derrotado'] = True
    $ current_node = 'gremio'
    scene expression NODOS[current_node]["bg"]
    $ qt_opciones = ['Continuar con la expedición del equipo']
    call trio_expedicion
    $ assert trio_estado()['rama'] == 'regreso'
    $ dia += 1
    call trio_noticias
    $ assert trio_estado()['fase'] == 'regresaron'
    $ assert all(trio_lugar(pid) == 'taberna_marta' for pid in TRIO_JOVENES)
    $ assert not any(label == 'trio_fiesta' for texto,label in acciones_arcos_nodo('gremio'))
    $ assert any(label == 'trio_fiesta' for texto,label in acciones_arcos_nodo('taberna_marta'))
    $ current_node = 'taberna_marta'
    scene expression NODOS[current_node]["bg"]
    call trio_fiesta
    $ assert trio_estado()['fiesta_vista'] and flags['dragon_falla_muerto_por_trio']
    $ qt_textos_antes = len(qt_textos)
    call trio_fiesta
    $ assert len(qt_textos) == qt_textos_antes
    # Rama amarga: el desenlace depende de la información al partir.
    $ historias_postdemo_estado = _trio_copiar(qt_arcos_finales)
    $ flags['dragon_falla_vencido_por_prota'] = False
    $ flags['dragon_subsuelo_derrotado'] = False
    $ flags['dragon_falla_muerto_por_trio'] = False
    $ current_node = 'gremio'
    scene expression NODOS[current_node]["bg"]
    $ qt_opciones = ['Continuar con la expedición del equipo']
    call trio_expedicion
    $ assert trio_estado()['rama'] == 'desaparecidos'
    $ flags['dragon_falla_vencido_por_prota'] = True
    $ dia += 1
    call trio_noticias
    $ assert trio_estado()['fase'] == 'desaparecidos'
    $ current_node = 'subsuelo_tramo_5'
    scene expression NODOS[current_node]["bg"]
    $ qt_zombis = trio_combatientes(True)
    python:
        combate_actual = preparar_batalla(qt_zombis)
        h = combate_actual.heroes[0]
        ladron,maga,sanador = combate_actual.enemies
        ladron.hp -= 25
        hp_antes = ladron.hp
        golpe,txt = trio_golpe(ladron,h,10)
        assert ladron.hp == hp_antes + 10 and 'Drena 10 PV' in txt
        maga.mp = 2
        h.mp = 5
        golpe,txt = trio_golpe(maga,h,12,True)
        assert h.mp == 0 and maga.mp == 7 and 'Drena 5 PM' in txt
        # Drenaje limitado por PV disponibles, defensa y tope de recursos.
        h.hp = 3; h.vivo = True; ladron.hp = ladron.hp_max - 20
        hp_antes = ladron.hp
        trio_golpe(ladron,h,99)
        assert ladron.hp == hp_antes + 3
        h.hp = 40; h.vivo = True; h.defendiendo = True
        hp_antes = ladron.hp
        trio_golpe(ladron,h,10)
        assert h.hp == 35 and ladron.hp == min(ladron.hp_max,hp_antes + 5)
        h.mp = 10; maga.mp = maga.mp_max
        trio_golpe(maga,h,4,True)
        assert h.mp == 6 and maga.mp == maga.mp_max
        # Equipo vivo usa las mismas habilidades, sin apropiarse de recursos.
        vivos = trio_combatientes(False)
        vivos[0].hp -= 10
        antes = vivos[0].hp
        trio_golpe(vivos[0],h,4)
        assert vivos[0].hp == antes
        # IA conserva carga de hielo y asistencia, y consume PM reales.
        combate_actual = preparar_batalla(trio_combatientes(True))
        h = combate_actual.heroes[0]
        maga = combate_actual.enemies[1]; maga.hp -= 20; maga.mp = 8
        assert 'concentra hielo' in ejecutar_ia_enemigo(maga)
        h.hp = h.hp_max; h.mp = 30
        texto = ejecutar_ia_enemigo(maga)
        assert 'Drena' in texto and maga.mp <= maga.mp_max
        maga.hp = int(maga.hp_max * .50)
        assert 'asiste' in ejecutar_ia_enemigo(combate_actual.enemies[2])
        recursos_party.clear(); caidos.clear(); estados_party.clear()
        combate_actual = None
    $ combate_actual = preparar_batalla(trio_combatientes(True),NODOS[current_node]['bg'])
    scene expression NODOS[current_node]['bg']
    show screen battle_hud
    call screen qt_pausa
    $ renpy.screenshot(str(_qt_doc/'trio_zombi_batalla.png'))
    hide screen battle_hud
    $ combate_actual = None
    call screen qt_pausa
    $ renpy.save('qa-trio-desaparecidos') if not renpy.session.get('qt_cargada') else None
    if not renpy.session.get('qt_cargada'):
        $ renpy.session['qt_cargada'] = True
        $ renpy.load('qa-trio-desaparecidos')
    $ assert trio_estado()['fase'] == 'desaparecidos' and trio_estado()['rama'] == 'desaparecidos'
    call trio_hallazgo
    $ assert trio_estado()['fase'] == 'encuentro_zombi'
    $ assert all(not campana_vivo(pid) for pid in TRIO_JOVENES)
    $ assert flags['dragon_subsuelo_derrotado'] and flags['dragon_falla_muerto_por_trio']
    $ current_node = 'gremio'
    scene expression NODOS[current_node]["bg"]
    call trio_despedida
    $ assert trio_estado()['fase'] == 'cerrado'
    $ assert not qt_opciones
    $ (_qt_doc/'resultado.json').write_text(_qt_json.dumps({'resultado':'PASS','misiones_individuales':True,'duelo_previo':True,'fiesta_taberna_unica':True,'rama_fijada_al_partir_guardar_cargar':True,'zombis_fisico_pv_magia_pm_topes':True,'magia_y_asistencia_conservadas':True,'busqueda_y_despedida':True,'batallas':list(qt_batallas),'textos':list(qt_textos),'limite':'Grupo de nivel 24, recursos completos entre muestras; combates reales abreviados por el modo Auto sin GameShark. No prueba de balance de campaña completa.'},ensure_ascii=False,indent=2))
    $ renpy.quit()
