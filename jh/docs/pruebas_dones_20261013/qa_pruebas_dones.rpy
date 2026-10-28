default qa_choice = 1
init 1200 python:
    import json
    config.label_overrides['_main_menu']='qa_menu'
    config.label_overrides['start']='qa_start'
    config.label_overrides['presentar_don_recibido']='qa_presentar'
    qa_results=[]
label qa_menu:
    return
label qa_presentar:
    $ qa_results.append('presentacion')
    return
label qa_start:
    python:
        player_don=None;puntos_stat=0;oro=1000;inventario={};flags={};diario_misiones_secundarias={};misiones_completadas=[]
        current_node='forja';bloque='mañana';combate_actual=None
        iniciar_mision('don_fuego','Bram','Forjar','Forjar')
        assert not completar_prueba_don('fuego')
        inventario.update(chatarra=2,madera_dura=1)
        assert arsenal_forjar('espada_bandido')
        assert flags['prueba_bram_arma_forjada']
        qa_results.append('forja_real_y_materiales_PASS')
    $ qa_choice=1
    call don_fuego
    $ assert player_don is None and puntos_stat==1
    call don_fuego
    $ assert player_don is None and puntos_stat==1
    $ qa_choice=0
    call don_fuego
    $ assert player_don=='fuego' and puntos_stat==1
    python:
        qa_results.append('rechazar_volver_confirmar_sin_duplicar_PASS')
        iniciar_mision('don_agua','Aldric','Suministros','Suministros')
        inventario.update(estimulante=1,antidoto=0,pocion=3)
        assert not completar_prueba_don('agua')
        assert inventario['pocion']==3 and inventario['estimulante']==1
        inventario['antidoto']=1
    call don_agua
    $ assert player_don=='fuego' and puntos_stat==2
    $ assert inventario['estimulante']==0 and inventario['antidoto']==0 and inventario['pocion']==2
    call don_agua
    $ assert puntos_stat==2 and inventario['pocion']==2
    python:
        iniciar_mision('don_tierra','Nadia','Huerto','Huerto');flags['prueba_tierra_superada']=True
        iniciar_mision('don_luz','Ysolda','Actos','Actos');tinte_luz=4
        iniciar_mision('don_sombra','Forastero','Prueba','Prueba');flags['sombra_prueba_superada']=True
        iniciar_mision('don_aire','Soldado','Pago','Pago');oro_antes=oro
    call don_tierra
    call don_luz
    call don_sombra
    call don_aire
    $ assert puntos_stat==6 and player_don=='fuego' and oro==oro_antes-100
    call don_aire
    $ assert puntos_stat==6 and oro==oro_antes-100
    python:
        assert all(prueba_don_completada(e) for e in PRUEBAS_DON)
        qa_results.append('seis_puntos_un_don_cobro_unico_PASS')
        diario_misiones_secundarias['don_luz'].update(estado='cerrada',objetivo='Ruta cerrada: ya elegiste otro Don.')
        sincronizar_rutas_don()
        assert diario_misiones_secundarias['don_luz']['estado']=='activa'
        qa_results.append('migracion_rutas_cerradas_PASS')
        tutorial_objetos_devueltos=[];tutorial_objetos_recuperados=[]
        inventario['frasco_miranda']=1;oro_antes=oro
        devolver_objeto_tutorial('frasco_miranda')
        assert 5<=oro-oro_antes<=10
        oro_pagado=oro;devolver_objeto_tutorial('frasco_miranda');assert oro==oro_pagado
        iniciar_mision('dorian_goblins','Reto','Reto','Reto')
        completar_mision('dorian_goblins');cantidad=inventario.get('estimulante',0)
        assert cantidad==1
        completar_mision('dorian_goblins');assert inventario.get('estimulante')==cantidad
        qa_results.append('perdidos_y_dorian_pagos_unicos_PASS')
        oro=1000;flags['encargos_mira_completados']=False;entregas_mira=list(ENTREGAS_MIRA);inventario['pocion']=0
        iniciar_mision('entregas_mira','Mira','Entregar','Entregar')
    call terminar_encargos_mira
    call terminar_encargos_mira
    $ assert inventario['pocion']==1
    $ qa_results.append('mira_una_pocion_PASS')
    $ qa_choice=0
    call soldado_vender_espada
    $ assert inventario.get('espada_militar',0)==1 and player_don=='fuego'
    $ qa_results.append('venta_soldado_con_don_no_aire_PASS')
    $ flags['forastero_partio']=False
    $ assert npc_visible('forastero')
    $ qa_results.append('forastero_visible_con_otro_don_PASS')
    $ open('/home/gerardo/Desktop/btm/jh/docs/pruebas_dones_20261013/resultado.json','w').write(json.dumps(qa_results))
    $ renpy.quit()
