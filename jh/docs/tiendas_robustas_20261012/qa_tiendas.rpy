init 999 python:
    import json
    config.label_overrides['start']='qa_inicio'
    config.label_overrides['_main_menu']='qa_menu'
    qa_results=[]
    def qa_control():
        s=renpy.get_screen('botica_aldea_compra')
        if s:
            s.scope['cantidades']['pocion']=10
            pass
    def qa_resultado():
        open('/home/gerardo/Desktop/btm/jh/docs/tiendas_robustas_20261012/RESULTADO.json','w').write(json.dumps(qa_results))
    def qa_foto(n):
        renpy.screenshot('/home/gerardo/Desktop/btm/jh/docs/tiendas_robustas_20261012/'+n+'.png')
screen qa_salida(valor):
    zorder 200
    timer .8 action Return(valor)
screen qa_bool_salida():
    zorder 200
    timer .3 id "bool" action Return(True)
    timer .7 id "salida" action Return(False)
screen qa_max():
    zorder 200
    timer .5 id "foto1" action Function(qa_foto,'cantidad-1')
    timer .8 id "max" action Function(qa_control)
    timer 1.2 id "foto10" action Function(qa_foto,'cantidad-10')
    timer 1.5 id "compra" action Return(('pocion',18,10))
screen qa_captura(nombre):
    zorder 200
    timer .6 id nombre action [Function(qa_foto,nombre), Return(False)]
label qa_menu:
    return
label qa_inicio:
    $ oro=1000
    $ inventario={'pocion':0}
    python:
        for v in [True,False,None,(),('pocion',18,True),('pocion',0,10),('pocion',18,99)]:
            assert not compra_botica_valida(v)
        assert compra_botica_valida(('pocion',precio_con_carisma(18),10))
        assert comprar_cantidad('pocion',18,True)==0 and oro==1000
        qa_results.append('invalidos_sin_compra_PASS')
    scene bg_botica
    show screen qa_salida(True)
    call screen botica_aldea_compra
    hide screen qa_salida
    $ assert _return is True
    $ qa_results.append('retorno_booleano_reproducido_PASS')
    show screen qa_max
    call screen botica_aldea_compra
    hide screen qa_max
    $ assert _return==('pocion',18,10)
    $ assert comprar_cantidad(*_return)==10 and oro==820
    $ qa_results.append('pantalla_maximo_compra10_PASS')
    show screen qa_bool_salida
    call tienda_miranda
    hide screen qa_bool_salida
    $ qa_results.append('despedida_PASS')
    $ inventario={'pocion':0}
    $ current_node='boticaria'
    $ iniciar_conversacion_nodo('miranda')
    $ renpy.pause(.6)
    show screen botica_aldea_compra
    call screen qa_captura('boticaria-dialogo-1')
    $ SetDict(renpy.get_screen('botica_aldea_compra').scope['cantidades'],'pocion',10)()
    call screen qa_captura('boticaria-dialogo-10')
    hide screen botica_aldea_compra
    $ limpiar_reparto()
    scene bg_forja
    $ current_node='forja'
    $ iniciar_conversacion_nodo('bram')
    $ renpy.pause(.6)
    show screen arsenal_tienda
    call screen qa_captura('forja-dialogo-catalogo')
    hide screen arsenal_tienda
    show screen arsenal_recetas
    call screen qa_captura('forja-dialogo-recetas')
    hide screen arsenal_recetas
    $ qa_results.append('catalogos_render_PASS')
    $ qa_resultado()
    $ renpy.quit()
