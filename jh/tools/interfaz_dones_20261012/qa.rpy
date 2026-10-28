init 999 python:
    import json as ui_json
    from pathlib import Path as UIPath
    UI_OUT=UIPath('/home/gerardo/Desktop/btm/jh/docs/interfaz_dones_20261012/qa')
    UI_OUT.mkdir(exist_ok=True)
    config.label_overrides['start']='ui_qa_start'
    config.label_overrides['_main_menu']='ui_qa_menu'
    config.save_directory='jh-ui-dones-aislada'
    def ui_qa_foto(nombre):
        renpy.screenshot(str(UI_OUT/(nombre+'.png')))
    def ui_qa_click():
        widget=renpy.get_widget('battle_menu','combate-accion-'+store.ui_accion)
        assert widget is not None
        return renpy.run(widget.action)
    def ui_qa_combate_tick():
        if renpy.get_screen('battle_menu'):
            renpy.end_interaction(renpy.run(renpy.get_widget('battle_menu','combate-accion-atacar').action))
        elif renpy.get_screen('battle_target'):
            renpy.end_interaction(store.combate_actual.enemies[0])
        elif renpy.get_screen('say'):
            renpy.end_interaction(True)
    def ui_qa_carga():
        if getattr(store,'ui_cargar',False):
            renpy.jump('ui_qa_cargado')
    config.after_load_callbacks.append(ui_qa_carga)

screen ui_qa_wait():
    timer .5 action Return()
screen ui_qa_clicker():
    zorder 500
    timer .5 action Function(ui_qa_click)
screen ui_qa_bot():
    zorder 500
    timer .12 repeat True action Function(ui_qa_combate_tick)
label ui_qa_menu:
    return
label ui_qa_start:
    $ renpy.pause(.1,hard=True)
    $ renpy.set_physical_size((1280,720))
    $ config.developer=False
    python:
        nivel=65;player_name='Kael';player_don=None;party_activa=['mira','dorian']
        recursos_party={};caidos={};estados_party={};armas_equipo={};armas_objetos_equipo={};flags={}
        tecnicas_desbloqueadas=['kael_mira_auxilios'];inventario['pocion']=10
        enemigos=[crear_enemigo_db('goblin_ratero') for i in range(3)]
        b=preparar_batalla(enemigos,'bg_combate_coliseo')
        b.turno=b.heroes[0]
        for e in b.enemies:e.encuentros_previos=2
        b.mensaje='Elige tu próxima acción.'
        b.heroes[1].estados={'mojado':3,'prisa':3}
        b.enemies[0].estados={'veneno':3}
        ui_resultados=[]
    scene bg_combate_coliseo
    show screen battle_hud
    show screen ritual_ritmo
    show screen quick_menu
    $ ui_indice=0
    while ui_indice<len(COMBATE_DONES):
        $ player_don=COMBATE_DONES[ui_indice]
        $ assert don_interfaz_combate()==player_don
        $ ui_nombre=player_don or 'sin-don'
        show screen battle_menu(b.heroes[0])
        call screen ui_qa_wait
        $ ui_qa_foto(ui_nombre)
        hide screen battle_menu
        $ ui_resultados.append(ui_nombre)
        $ ui_indice+=1
    python:
        for e in b.enemies:e.encuentros_previos=0
    call screen ui_qa_wait
    python:
        assert renpy.get_widget('battle_hud','combate-ficha-enemigo-0') is None
        assert not mostrar_recursos_enemigo(b.enemies[0])
    $ ui_qa_foto('primer-encuentro')
    $ b=preparar_batalla([crear_enemigo_db('goblin_ratero') for i in range(6)],'bg_combate_coliseo')
    $ b.turno=b.heroes[0]
    python:
        for e in b.enemies:e.encuentros_previos=2
        b.heroes[1].estados={'mojado':3,'prisa':3}
    show screen battle_menu(b.heroes[0])
    call screen ui_qa_wait
    $ ui_qa_foto('seis-enemigos')
    hide screen battle_menu
    $ b.enemies=b.enemies[:3]
    python:
        ui_acciones=['atacar','magic','combo','objeto','defender','huir']
        ui_i=0
    while ui_i<len(ui_acciones):
        $ ui_accion=ui_acciones[ui_i]
        show screen ui_qa_clicker
        call screen battle_menu(b.heroes[0])
        $ assert _return==ui_accion,(_return,ui_accion)
        hide screen ui_qa_clicker
        $ ui_i+=1
    show screen battle_magic_menu(b.heroes[0])
    call screen ui_qa_wait
    $ ui_qa_foto('magia')
    hide screen battle_magic_menu
    show screen battle_item_menu(b.heroes[0])
    call screen ui_qa_wait
    $ ui_qa_foto('objetos')
    hide screen battle_item_menu
    show screen battle_combo_menu(b.heroes[0],combos_disponibles(b.heroes[0]))
    call screen ui_qa_wait
    $ ui_qa_foto('combos')
    hide screen battle_combo_menu
    show screen battle_target(b.enemies)
    call screen ui_qa_wait
    $ ui_qa_foto('objetivos')
    hide screen battle_target
    $ b.heroes[1].hp=0
    $ b.heroes[1].vivo=False
    show screen battle_ally_target(b.heroes)
    call screen ui_qa_wait
    $ ui_qa_foto('aliado-caido')
    hide screen battle_ally_target
    $ player_don='fuego'
    $ b.enemies[0].estados={}
    $ b.mensaje='Mensaje largo: '+('Mira y Dorian están preparados para su siguiente acción. '*9)
    $ renpy.notify('Aviso: el grupo recupera su formación y conserva los estados.')
    call screen ui_qa_wait
    $ ui_qa_foto('mensaje-largo')
    python:
        assert not iconos_estados_ocultos(b)
        ritual_actor_activo=b.heroes[0]
        assert iconos_estados_ocultos(b)
        ritual_actor_activo=None
        ui_cargar=True
    call screen ui_qa_wait
    $ renpy.save('interfaz-don')
    $ player_don='agua'
    $ renpy.load('interfaz-don')
label ui_qa_cargado:
    $ assert player_don=='fuego'
    $ assert don_interfaz_combate()=='fuego'
    call screen ui_qa_wait
    $ ui_qa_foto('carga-fuego')
    hide screen battle_hud
    hide screen ritual_ritmo
    python:
        ui_cargar=False;caidos={};recursos_party={};combate_actual=None
        gameshark_god_mode=True;gameshark_one_hit=True;party_activa=[]
    show screen ui_qa_bot
    call iniciar_batalla([crear_enemigo_db('goblin_ratero')],bg='bg_combate_coliseo')
    hide screen ui_qa_bot
    $ assert combate_actual is None
    $ (UI_OUT/'RESULTADO.json').write_text(ui_json.dumps({'estado':'PASS','variantes':ui_resultados,'botones':ui_acciones,'guardar_cargar':True,'batalla_real':True,'iconos_ocultacion':True,'primer_encuentro_sin_ficha':True,'seis_enemigos':True,'nota':'Victoria asistida exclusivamente en fixture aislada; sin certificación de balance.'},ensure_ascii=False,indent=2))
    $ renpy.quit()
