init 999 python:
    def qa_ciudadela_carga_comprobar():
        from pathlib import Path
        assert store.current_node == 'avenida_principal', (store.current_node, store.nodos_visitados,store.flags.get('llegada_ciudadela'))
        assert store.nodos_visitados.count('avenida_principal') == 1
        assert 'ciudadela_plaza' not in store.nodos_visitados
        assert store.bardo_lugares_comentados == ['avenida_principal']
        assert store.diario_objetivo_principal['destinos'] == ['avenida_principal']
        assert NODOS['gremio']['conexiones'] == CIUDADELA_AUTOR_RUTAS['gremio']
        assert NODOS['ciudadela_plaza'] is NODOS['avenida_principal']
        Path(config.basedir, 'guardada-cargada.txt').write_text('PASS: migración comprobada dentro de la carga real.\n')
    config.after_load_callbacks.append(qa_ciudadela_carga_comprobar)

label qa_revision_saltar_menu:
    return

screen qa_ciudadela_punto_guardada():
    zorder 1000
    timer .05 action Return(True)

screen qa_ciudadela_captura():
    zorder 1000
    timer .4 action Return(True)

label qa_ciudadela_autor:
    if renpy.os.path.exists(config.basedir+'/guardada-cargada.txt'):
        jump qa_ciudadela_autor_resultado
    $ renpy.pause(.05, hard=True, checkpoint=True)
    if renpy.os.path.exists(config.basedir+'/guardada-cargada.txt'):
        jump qa_ciudadela_autor_resultado
    python:
        import json
        from pathlib import Path
        flags['llegada_ciudadela'] = True
        flags['orfanato_abierto'] = True
        gameshark_bypass_locks = False
        bloque = 'mañana'
        current_node = 'puertas_ciudadela'
        dia_ciudadela = 10
        ciudad = set(CIUDADELA_AUTOR_POSICIONES)
        assert len(ciudad) == 17
        assert 'ciudadela_plaza' not in MAPAS_CIUDADELA['ciudad']
        assert MAPA_CIUDAD_GRID == CIUDADELA_AUTOR_POSICIONES
        inversa = {'norte':'sur','sur':'norte','este':'oeste','oeste':'este'}
        for nid in ciudad:
            x,y=CIUDADELA_AUTOR_POSICIONES[nid]
            for direccion,destino in NODOS[nid]['conexiones'].items():
                assert NODOS[destino]['conexiones'].get(inversa[direccion]) == nid,(nid,destino)
                if destino in ciudad:
                    dx,dy=CIUDADELA_AUTOR_POSICIONES[destino]
                    assert {'norte':(0,-1),'sur':(0,1),'este':(1,0),'oeste':(-1,0)}[direccion] == (dx-x,dy-y),(nid,direccion,destino)
        flags['acceso_monasterio'] = True
        assert ciudad <= nodos_alcanzables_desde('puertas_ciudadela')
        for entrada in ('gremio','templo_refugio'):
            flags['orfanato_abierto'] = False
            assert not nodo_destino_disponible(entrada,'orfanato_ciudadela')
            flags['orfanato_abierto'] = True
            assert nodo_destino_disponible(entrada,'orfanato_ciudadela')
        assert NODOS['camino_exterior_ciudadela']['conexiones']['norte']=='puertas_ciudadela'
        assert not NODOS['camino_exterior_ciudadela']['salvaje']
        for entrada,destino in (('puertas_ciudadela','camino_exterior_ciudadela'),('camino_exterior_ciudadela','bosque_sendero_oeste'),('bosque_sendero_oeste','bosque_adela')):
            assert nodo_destino_disponible(entrada,destino)
        flags['dorian_recuperado']=True
        flags['dragon_subsuelo_derrotado']=False
        assert not nodo_destino_disponible('subsuelo_tramo_5','subsuelo_tramo_6')
        assert not nodo_destino_disponible('subsuelo_tramo_6','subsuelo_tramo_5')
        assert NODOS['bosque_adela']['bloqueados']['cueva_dorian_ciudadela']=='cueva_dorian_abierta'
        flags['demo_destigio_resuelto']=False
        flags['asalto_ciudadela_iniciado']=False
        dia_ciudadela=29
        assert not ciudadela_defensa_disponible('avenida_principal')
        dia_ciudadela=30
        assert ciudadela_defensa_disponible('avenida_principal')
        flags['demo_destigio_resuelto']=True
        assert not ciudadela_defensa_disponible('avenida_principal')
        flags['demo_destigio_resuelto']=False
        assert nodo_de_npc('perrin') == 'avenida_principal'
        assert nodo_de_npc('lia') == 'avenida_principal'
        assert nodo_de_npc('dorian') == 'avenida_principal'
        assert NODOS_POR_NPC['vendedora_plaza'] == 'avenida_principal'
        current_node='avenida_principal'
        visibles=npcs_visibles_nodo(current_node)+ciudadela_personas_adicionales(current_node)
        for npc in ('perrin','lia','dorian','vendedora_plaza'):
            if npc_visible(npc): assert npc in visibles,npc
        dia_ciudadela=10
        current_node='ciudadela_plaza'
        nodos_visitados[:]=['ciudadela_plaza','avenida_principal','puertas_ciudadela']
        historial_nodos_recorridos[:]=['puertas_ciudadela','ciudadela_plaza']
        bardo_lugares_comentados[:]=['ciudadela_plaza']
        diario_objetivo_principal={'titulo':'Prueba de guardada antigua','destinos':['ciudadela_plaza']}
        # Simula un mapa viejo serializado en una partida antes de la revisión.
        NODOS['gremio']['conexiones']={'este':'ciudadela_plaza'}
        config.interact_callbacks.remove(ciudadela_normalizar_alias)
    call screen qa_ciudadela_punto_guardada
    if renpy.os.path.exists(config.basedir+'/guardada-cargada.txt'):
        jump qa_ciudadela_autor_resultado
    $ config.interact_callbacks.insert(0,ciudadela_normalizar_alias)
    $ renpy.save('qa-ciudadela-anterior')
    if current_node == 'ciudadela_plaza':
        $ renpy.load('qa-ciudadela-anterior')
    jump qa_ciudadela_autor_resultado

label qa_ciudadela_autor_resultado:
    python:
        import json
        from pathlib import Path
        assert Path(config.basedir, 'guardada-cargada.txt').exists()
        campana_ir('ciudadela_plaza')
        assert current_node=='avenida_principal'
        dia_ciudadela=30
        renpy.show_screen('nodo_screen','ciudadela_plaza')
    scene expression NODOS[current_node]['bg']
    call screen qa_ciudadela_captura
    $ renpy.screenshot(config.basedir+'/avenida-evento.png')
    hide screen nodo_screen
    python:
        salida=Path(config.basedir)/'mapa-pass.json'
        salida.write_text(json.dumps({'resultado':'PASS','nodos_ciudad':17,'validaciones':['geometría','rutas de ida y vuelta','conexión con el bosque','permisos de ambas entradas del orfanato','bloqueo del dragón','evento de día 30 en Avenida','NPC antiguos de plaza accesibles','guardar y cargar con ID antiguo','objetivo e historial migrados'], 'posiciones':CIUDADELA_AUTOR_POSICIONES,'rutas':CIUDADELA_AUTOR_RUTAS},ensure_ascii=False,indent=2))
    $ renpy.quit()
