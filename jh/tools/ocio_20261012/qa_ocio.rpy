default qo_resultados = {}
default qo_etapa = 0
default qo_batalla_modo = None
default qo_secuencia = []
default qo_dialogos = False
default qo_menus = []

init 999 python:
    import json as qo_json
    from pathlib import Path as qo_Path
    config.label_overrides['start'] = 'qo_inicio'
    config.label_overrides['_main_menu'] = 'qo_menu'
    qo_dir = qo_Path(config.basedir).parent
    def qo_carga():
        renpy.session['qo_carga_'+str(store.qo_etapa)] = True
    config.after_load_callbacks.append(qo_carga)
    qo_preparar = preparar_batalla
    def preparar_batalla(enemigos,bg='bg_combate_bosque'):
        b = qo_preparar(enemigos,bg)
        if getattr(b,'teatro_audicion',False) and store.qo_batalla_modo:
            b.auto = True
            if store.qo_batalla_modo == 'riesgo':
                b.heroes[0].hp = 21
                b.heroes[0].agi = 1
                for e in b.enemies: e.agi = 100; e.ctb = 0
                b.heroes[0].ctb = 1000
        return b
    def qo_trace(nombre,anormal):
        print('QA label',nombre,flush=True)
    config.label_callback=qo_trace
    def qo_driver():
        if store.qo_secuencia:
            nombre,valor = store.qo_secuencia[0]
            if renpy.get_screen(nombre):
                print('QA screen',nombre,valor,flush=True)
                store.qo_secuencia.pop(0)
                if nombre == 'casino_elegir_mano' and valor == 'GANAR':
                    r = store.casino_ronda
                    valor = r['moneda'] if r['juego']=='moneda' else 'siete' if sum(r.get('dados',[]))==7 else 'bajo' if sum(r.get('dados',[]))<7 else 'alto'
                renpy.end_interaction(True if valor is None else valor)
                return
        if store.qo_menus and renpy.get_screen('choice'):
            for i in renpy.get_screen('choice').scope['items']:
                if i.caption.startswith(store.qo_menus[0]):
                    store.qo_menus.pop(0)
                    print('QA menu',i.caption,flush=True)
                    renpy.end_interaction(renpy.run(i.action))
                    return
        if store.qo_dialogos and renpy.get_screen('say'): renpy.end_interaction(True)
    def qo_foto(nombre):
        renpy.screenshot(str(qo_dir/(nombre+'.png')))
    def qo_musica(archivo):
        if renpy.music.get_playing(channel='music') == archivo: renpy.end_interaction(True)
    def qo_assert_restaurado():
        for k,v in store.qo_antes.items(): assert getattr(store,k)==v, k
        assert store.combate_actual is None and not store.teatro_audicion_activa and store.teatro_respaldo is None

screen qo_control():
    zorder 200
    timer .1 repeat True action Function(qo_driver)
screen qo_checkpoint():
    timer .35 action Return()
screen qo_espera(archivo):
    timer .05 repeat True action Function(qo_musica,archivo)
    timer 6. action Return(False)

label qo_menu:
    return
label qo_inicio:
    python:
        campana_etapa='ballenar'
        current_node='mercado_ballenar'
        oro=1000
        party_activa=['mira']
        flags['mira_reclutada']=True
        caidos={}
        recursos_party={}
        asegurar_recursos('prota'); asegurar_recursos('mira')
        assert NODOS['ext_herreria']['conexiones']['norte']==TEATRO_NODO
        assert NODOS[TEATRO_NODO]['conexiones']['sur']=='ext_herreria'
        assert CAMPANA_MAPAS['EXT'][TEATRO_NODO]==(4,1)
        assert ('Casa de apuestas · Jugar','casino_juegos') in acciones_arcos_nodo(current_node)
        assert ('Teatro · Entrar','teatro_entrar') in acciones_arcos_nodo('ext_herreria')
        assert len(TEATRO_CHISTES)==8
        assert teatro_mira_disponible()
        caidos['mira']=1
        assert not teatro_mira_disponible()
        caidos={}
        party_activa=[]
        assert not teatro_mira_disponible()
        party_activa=['mira']
        assert len(teatro_musicas_lista())==46
        assert len({k for k,n in teatro_musicas_lista()})==46
        for k,n in teatro_musicas_lista(): assert renpy.loadable(AUDIO_MUSIC[k]),k
        for invalid in (0,-1,True,'abc',1001): assert not casino_abrir_ronda('moneda',invalid)
        assert oro==1000
        for game in CASINO_TITULOS:
            assert casino_abrir_ronda(game,37)
            assert not casino_abrir_ronda(game,1)
            r=casino_ronda
            choice=r['moneda'] if game=='moneda' else ('bajo' if sum(r['dados'])<7 else 'siete' if sum(r['dados'])==7 else 'alto') if game=='dados' else str(r['bola']) if game=='cubiletes' else 'mayor' if r['segunda']>r['primera'] else 'menor'
            balance=oro
            res=casino_cobrar(choice)
            assert oro==balance+res['pago']
            assert casino_cobrar(choice)==res and oro==balance+res['pago']
        qo_resultados['apuestas']='4 juegos; importe libre; invalidos rechazados; cargo y cobro únicos'
        qo_resultados['accesos']='Mercado Ballenar y Teatro norte herrería Extenia'
    scene bg_apuestas_autor
    show screen casino_elegir_juego
    call screen qo_checkpoint
    $ qo_foto('casino-juegos')
    hide screen casino_elegir_juego
    $ casino_importe_texto='73'
    show screen casino_elegir_apuesta('dados')
    call screen qo_checkpoint
    $ qo_foto('casino-apuesta')
    hide screen casino_elegir_apuesta
    $ casino_abrir_ronda('cartas',73)
    show screen casino_elegir_mano(casino_ronda)
    call screen qo_checkpoint
    $ qo_foto('casino-cartas')
    hide screen casino_elegir_mano
    $ casino_cobrar('retirarse')
    show screen casino_resultado(casino_ronda)
    call screen qo_checkpoint
    $ qo_foto('casino-resultado')
    hide screen casino_resultado
    show screen qo_control
    $ qo_cuenta_previa=casino_estado['partidas']
    $ qo_oro_previo=oro
    $ qo_secuencia=[('casino_elegir_juego','dados'),('casino_elegir_apuesta',None),('casino_elegir_juego','moneda'),('casino_elegir_apuesta','73'),('casino_elegir_mano','GANAR'),('casino_resultado',None),('casino_elegir_juego',None)]
    call casino_juegos
    $ assert not qo_secuencia
    $ assert casino_estado['partidas']==qo_cuenta_previa+1 and oro==qo_oro_previo+73
    $ flags['ysolda_amigo_presentado']=True
    $ qo_menus=['Quiero jugar','Despedirme']
    $ qo_secuencia=[('casino_elegir_juego',None)]
    call arcos_casa_apuestas
    $ assert not qo_menus and not qo_secuencia
    hide screen qo_control
    $ casino_abrir_ronda('cubiletes',49)
    $ qo_guardada=_ocio_copia(casino_ronda)
    $ qo_guardada_oro=oro
    $ qo_etapa=1
    call screen qo_checkpoint
    $ renpy.save('ocio-apuesta')
    if not renpy.session.get('qo_carga_1'):
        $ casino_ronda=None
        $ oro=0
        $ renpy.load('ocio-apuesta')
    $ assert casino_ronda==qo_guardada and oro==qo_guardada_oro
    $ casino_cobrar(str(casino_ronda['bola']))
    $ assert oro==qo_guardada_oro+98
    $ qo_resultados['guardar_apuesta']='mano y cargo conservados tras cargar, sin redibujar ni doble cobro'
    $ current_node='ext_herreria'
    $ qo_menus=['Escuchar las músicas','Salir del teatro']
    $ qo_secuencia=[('teatro_sala_musica',None)]
    show screen qo_control
    call teatro_entrar
    $ assert current_node=='ext_herreria' and not qo_menus and not qo_secuencia
    $ assert not teatro_escuchando and audio_scene_music is None
    hide screen qo_control
    $ current_node=TEATRO_NODO
    scene bg_teatro_extenia
    $ teatro_escuchando=True
    $ audio_scene_start('extenia_frontier')
    $ teatro_reproducir('main_theme')
    call screen qo_espera(AUDIO_MUSIC['main_theme'])
    $ assert _return
    show screen teatro_sala_musica
    call screen qo_checkpoint
    $ qo_foto('teatro-musica')
    hide screen teatro_sala_musica
    $ teatro_cambiar_repeticion()
    $ assert not teatro_repetir
    $ teatro_cambiar_repeticion()
    $ assert teatro_repetir
    $ teatro_reproducir('lumensia_wind')
    $ qo_etapa=2
    call screen qo_checkpoint
    $ renpy.save('ocio-musica')
    if not renpy.session.get('qo_carga_2'):
        $ teatro_escuchando=False
        $ audio_scene_music=None
        $ renpy.load('ocio-musica')
    call screen qo_espera(AUDIO_MUSIC['lumensia_wind'])
    $ assert _return
    $ assert teatro_escuchando and audio_scene_music=='lumensia_wind'
    $ teatro_escuchando=False
    $ audio_scene_end()
    $ assert audio_requested['music']==AUDIO_MUSIC['extenia_frontier']
    $ qo_resultados['musica']='46 archivos disponibles; antiguo y V3 reproducidos; repetir y guardar/cargar; retorno a Extenia'
    $ qo_dialogos=True
    show screen qo_control
    call teatro_funcion_payaso
    $ assert flags['teatro_payaso_visto'] and _teatro_chiste==8
    call teatro_poesia_mira
    $ assert flags['teatro_mira_poesia']
    $ qo_resultados['funciones']='8 chistes y poesía completa ejecutados; Mira requiere presencia viva en el grupo'
    $ qo_dialogos=False
    hide screen qo_control
    python:
        qo_antes={k:_ocio_copia(getattr(store,k)) for k in TEATRO_RESPALDAR}
        for key in ('oro','inventario','nivel','exp','afinidad','combates_ganados','party_activa','party_reserva'):
            if hasattr(store,key): qo_antes[key]=_ocio_copia(getattr(store,key))
        actores=teatro_preparar_audicion()
        b=preparar_batalla(actores,'bg_teatro_extenia')
        assert len(b.heroes)==1 and len(b.enemies)==3
        assert b.heroes[0].hp==100 and b.heroes[0].mp==0
        assert b.heroes[0].recibir_dano(500,b.enemies[0])==0
        assert b.heroes[0].hp==100 and b.teatro_cancelada=='riesgo' and 'prota' not in caidos
        assert fin_batalla_check()
        teatro_cerrar_audicion(b)
        qo_assert_restaurado()
        actores=teatro_preparar_audicion(); b=preparar_batalla(actores,'bg_teatro_extenia')
        b.heroes[0].defendiendo=True
        assert b.heroes[0].recibir_dano(20,b.enemies[0])==10 and b.heroes[0].hp==90
        teatro_cancelar_audicion(); teatro_cerrar_audicion(b); qo_assert_restaurado()
        actores=teatro_preparar_audicion(); b=preparar_batalla(actores,'bg_teatro_extenia')
    scene bg_teatro_extenia
    show screen battle_hud
    show screen teatro_menu_batalla(b.heroes[0])
    call screen qo_checkpoint
    $ qo_foto('teatro-audicion')
    hide screen teatro_menu_batalla
    hide screen battle_hud
    $ qo_etapa=3
    call screen qo_checkpoint
    $ renpy.save('ocio-audicion')
    if not renpy.session.get('qo_carga_3'):
        $ teatro_cerrar_audicion(b)
        $ renpy.load('ocio-audicion')
    $ assert teatro_audicion_activa and combate_actual.teatro_audicion and teatro_respaldo
    $ teatro_cancelar_audicion('retirada')
    jump qo_salida_guardada
label qo_salida_guardada:
    call battle_end
    $ assert _return is False
    $ qo_assert_restaurado()
    $ qo_batalla_modo='ganar'
    $ qo_dialogos=True
    $ qo_menus=['Probar la escena']
    show screen qo_control
    call teatro_audicion
    $ assert flags['teatro_audicion_aprobada'] and not qo_menus
    $ qo_dialogos=False
    hide screen qo_control
    $ qo_assert_restaurado()
    $ qo_batalla_modo='riesgo'
    $ actores=teatro_preparar_audicion()
    call iniciar_batalla(actores,'bg_teatro_extenia',nonlethal=True,derrota_narrativa='teatro')
    $ assert _return is False
    $ qo_assert_restaurado()
    python:
        qo_batalla_modo=None
        b=preparar_batalla([crear_enemigo('Prueba control',30,0,10,6,10,'tierra','impacto')],'bg_combate_bosque')
        h=b.heroes[0]
        h.hp=30; h.hp_max=100; h.defendiendo=False; h.estados={}
        assert h.recibir_dano(11,b.enemies[0])==11 and h.hp==19
        assert not getattr(b,'teatro_audicion',False)
        combate_actual=None
        qo_resultados['audicion']='victoria y cancelación en combate real; arma falsa, PV ensayo; daño letal evitado y defensa correcta; guardado/carga y retirada; sin cambios en recursos/recompensas/bestiario/XP; combate normal intacto'
        (qo_dir/'RESULTADOS.json').write_text(qo_json.dumps(dict(qo_resultados),ensure_ascii=False,indent=2)+'\n')
    $ renpy.quit()
