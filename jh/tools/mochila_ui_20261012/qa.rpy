init 999 python:
    import json as um_json
    from pathlib import Path as UmPath
    UM_OUT=UmPath('/home/gerardo/Desktop/Braviestale-Interfaz-revision-20261012')
    UM_OUT.mkdir(exist_ok=True)
    config.label_overrides['start']='um_inicio'
    config.label_overrides['_main_menu']='um_menu'
    config.save_directory='braviestale-ui-mapa-revision-aislada'
    def um_foto(nombre):
        renpy.screenshot(str(UM_OUT/(store.um_don+'-'+nombre+'.png')))
    def um_miranda(items=None):
        if renpy.get_screen('choice'):
            if not store.um_comprado:
                um_foto('boticaria-compra')
            option=next(i for i in items if i.caption.startswith('Comprar poción') if not store.um_comprado) if not store.um_comprado else next(i for i in items if i.caption=='Volver')
            store.um_comprado=True
            renpy.end_interaction(option.action.value)
        elif renpy.get_screen('say'):
            renpy.end_interaction(True)
    def um_forja():
        if renpy.get_screen('arsenal_tienda'):
            if not store.um_comprado:
                um_foto('forja-compra')
                store.um_item=arsenal_stock()[0]
                store.um_comprado=True
                renpy.end_interaction(store.um_item)
            else:
                assert store.oro < store.um_oro
                assert store.inventario[store.um_item] > 0
                renpy.end_interaction(False)
    def um_dialogo():
        um_foto('dialogo-normal')
        renpy.end_interaction(True)
screen um_espera():
    timer 1 action Return()
screen um_forja_auto():
    timer 1 repeat True action Function(um_forja)
screen um_dialogo_auto():
    timer 1 action Function(um_dialogo)
label um_menu:
    return
label um_inicio:
    $ renpy.set_physical_size((1280,720))
    $ config.developer=False
    $ um_tienda=False
    $ um_resultados=[]
    $ um_dones=['sombra','tierra']
    $ um_indice=0
    while um_indice<len(um_dones):
        python:
            um_don=um_dones[um_indice];player_don=um_don;player_name='Kael';nivel=8
            party_activa=['mira','dorian'];recursos_party={};caidos={};estados_party={};flags={}
            current_node='forja';oro=500;inventario={};armas_equipo={};armas_objetos_equipo={}
        scene bg_forja_interior
        show bram neutral at sprite_dialogo
        show prota neutral at sprite_prota_dialogo
        show screen quick_menu
        show screen um_dialogo_auto
        bram "¿Ya decidiste qué camino quieres tomar, hijo?"
        hide screen um_dialogo_auto
        show screen hud_exploracion
        show screen boton_mochila
        call screen um_espera
        $ um_foto('exploracion')
        hide screen hud_exploracion
        hide screen boton_mochila
        $ um_comprado=False
        $ um_oro=oro
        show screen um_forja_auto
        call arsenal_comercio
        hide screen um_forja_auto
        hide screen notify
        scene bg_boticaria_interior
        show miranda1 at sprite_dialogo
        show prota neutral at sprite_prota_dialogo
        $ current_node='boticaria'
        $ um_comprado=False
        $ um_tienda=True
        $ um_oro=oro
        call tienda_miranda
        $ um_tienda=False
        $ assert oro < um_oro and inventario.get('pocion',0)>0
        python:
            um_casos=[('coliseo-tres-enemigos',['gorrak','goblin_ratero','goblin_ratero'],True),('gorrak-repetido-sin-ficha',['gorrak'],True),('gorrak-sin-ficha',['gorrak'],False),('duende-con-ficha',['goblin_ratero'],True)]
            um_caso=0
        while um_caso<len(um_casos):
            python:
                nombre,ids,con_ficha=um_casos[um_caso]
                b=preparar_batalla([crear_enemigo_db(eid) for eid in ids],'bg_combate_coliseo')
                b.turno=b.heroes[0];b.mensaje='Elige tu próxima acción.'
                for e in b.enemies:e.encuentros_previos=1 if con_ficha else 0
            scene bg_combate_coliseo
            show screen battle_hud
            show screen ritual_ritmo
            show screen quick_menu
            show screen battle_menu(b.heroes[0])
            call screen um_espera
            python:
                for i,e in enumerate(b.enemies):
                    assert mostrar_recursos_enemigo(e)==(con_ficha and not e.es_jefe)
                    assert bool(renpy.get_widget('battle_hud','combate-ficha-enemigo-%d'%i))==(con_ficha and not e.es_jefe)
                    assert posicion_ficha_enemigo_combate(i,b)==posicion_enemigo_combate(i,b)
                um_foto(nombre)
            hide screen battle_menu
            hide screen battle_hud
            hide screen ritual_ritmo
            $ combate_actual=None
            $ um_caso+=1
        python:
            b=preparar_batalla([crear_enemigo_db('goblin_ratero')],'bg_combate_coliseo')
            b.enemies[0].encuentros_previos=2
            um_turno=0
        scene bg_combate_coliseo
        show screen battle_hud
        while um_turno<len(b.heroes):
            $ b.turno=b.heroes[um_turno]
            show screen battle_menu(b.turno)
            call screen um_espera
            $ um_foto('turno-'+str(um_turno))
            hide screen battle_menu
            $ um_turno+=1
        hide screen battle_hud
        $ combate_actual=None
        python:
            for eid,d in ENEMIGOS_DB.items():
                if d.get('jefe'):
                    rival=crear_enemigo_db(eid);rival.encuentros_previos=100
                    assert not mostrar_recursos_enemigo(rival),eid
            current_node='forja';flags={};oro=500
            inventario={'pocion':3,'antidoto':2,'estimulante':1}
            um_tabs=[t[0] for t in MOCHILA_TABS]
            um_tab_i=0
        scene bg_forja_interior
        while um_tab_i<len(um_tabs):
            $ um_tab=um_tabs[um_tab_i]
            show screen pantalla_mochila(um_tab)
            call screen um_espera
            $ um_foto('mochila-'+um_tab)
            $ assert renpy.get_widget('pantalla_mochila','mochila-tab-'+um_tab) is not None
            hide screen pantalla_mochila
            $ um_tab_i+=1
        python:
            current_node='sendero_montana';flags['llegada_ciudadela']=True
            nodos_visitados=['forja','plaza','ciudadela_plaza','puerta_montanas','sendero_montana']
            v=vista_mapa_continental(current_node)
            assert set(v['puntos'])==set(nodos_visitados)
            cx,cy=v['puntos'][current_node]
            assert cx-v['scroll_x']==342 and cy-v['scroll_y']==177
            assert 'mina_refugio' not in v['puntos'] and 'extenia' not in v['puntos']
        show screen pantalla_mochila('mapa')
        call screen um_espera
        python:
            view=renpy.get_widget('pantalla_mochila','mapa-continente')
            assert abs(view.xadjustment.value-v['scroll_x'])<1
            assert abs(view.yadjustment.value-v['scroll_y'])<1
            assert renpy.get_widget('pantalla_mochila','mapa-nodo-mina_refugio') is None
            um_foto('mapa-continente')
        hide screen pantalla_mochila
        $ um_resultados.append({'don':um_don,'dialogo':True,'forja_compra':True,'botica_compra':True,'fichas_primera_segunda':True,'mapa_centrado_sin_desconocidos':True})
        $ um_indice+=1
    python:
        for region,nodo in [('islas','puerto_ballenar'),('lumensia','lumenia'),('quazelia','qaz_plaza'),('perdido','fin_llegada')]:
            current_node=nodo;nodos_visitados=[nodo]
            v=vista_mapa_continental(nodo)
            assert list(v['puntos'])==[nodo],(region,v)
        (UM_OUT/'RESULTADO.json').write_text(um_json.dumps({'estado':'PASS','pruebas':um_resultados,'limite':'Capturas y compras del motor real en copia aislada; no prueba de balance ni recorrido completo.'},ensure_ascii=False,indent=2))
    $ renpy.quit()
