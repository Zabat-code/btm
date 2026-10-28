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
    $ player_don='fuego'
    $ flags={'tutorial_don_obtenido':True}
    $ current_node='claro_entrenamiento'
    $ bloque='mañana'
    $ combate_actual=None
    $ oro=1000
    $ inventario={}
    $ assert npc_visible('soldado')
    $ qa_choice=1
    call soldado_vender_espada
    $ assert npc_visible('soldado') and oro==1000 and not flags.get('soldado_espada_vendida')
    $ oro=0
    $ qa_choice=0
    call soldado_vender_espada
    $ assert npc_visible('soldado') and not flags.get('soldado_espada_vendida')
    $ oro=1000
    $ sesion_conversacion={'npc':'soldado','cerrada':False,'menu':None,'entrando':False,'saludos':[]}
    call soldado_vender_espada
    $ assert inventario['espada_militar']==1 and not npc_visible('soldado')
    $ assert sesion_conversacion['cerrada']
    $ assert 'soldado' not in npcs_visibles_nodo('claro_entrenamiento')
    $ sesion_conversacion=None
    $ qa_oro=oro
    call soldado_vender_espada
    $ assert oro==qa_oro and inventario['espada_militar']==1
    $ flags['llegada_ciudadela']=True
    $ current_node='muralla'
    $ assert npc_visible('soldado')
    $ open('/home/gerardo/Desktop/btm/jh/docs/soldado_venta_salida_20261013/resultado.json','w').write(json.dumps({'cancelar_conserva':True,'sin_oro_conserva':True,'compra_oculta':True,'cierra_conversacion':True,'no_repite_venta':True,'ciudadela_conservada':True}))
    $ renpy.quit()
