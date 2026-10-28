# Servicios regionales. IDs de inventario, nodos y partidas se conservan.
init 999 python:
    from comercio_regional import botica as _com_botica, titulo as _com_policy_titulo, nombre_local as _com_nombre

    def comercio_region(nodo=None):
        nodo = nodo or store.current_node
        region = NODOS.get(nodo, {}).get('region_campana')
        return {'BASE':'WYN','PALACIO':'EXT','ALD_REGRESO':'ALD_REGRESO'}.get(region,region) or {'forja':'ALD','herreria_thrain':'CID'}.get(nodo,'CID')

    def comercio_titulo(servicio):
        return _com_policy_titulo(comercio_region(),servicio)

    def comercio_abierto(servicio):
        return NODOS.get(store.current_node,{}).get('servicio') == servicio and nodo_abierto_por_horario(store.current_node)

    def comercio_stock_botica():
        return _com_botica(comercio_region(),store.flags) if comercio_abierto('botica') else {}

    def comercio_nombre(item):
        return _com_nombre(comercio_region(),item,nombre_item_visible(item))

    def comercio_precio(item):
        stock=comercio_stock_botica()
        if item not in stock:return 0
        if item=='dupocion':return precio_con_carisma(stock['pocion'])*2
        return stock[item] if item in ('estimulante','bateria','desfibrilador') else precio_con_carisma(stock[item])

    def comercio_limite(item):
        precio=comercio_precio(item)
        if precio<=0:return 0
        cap=1 if item=='desfibrilador' else 10
        return max(0,min(cap-store.inventario.get(item,0),store.oro//precio))

    def comercio_comprar(item,cantidad=1):
        cantidad=min(max(0,int(cantidad)),comercio_limite(item))
        if cantidad<=0:return 0
        return comprar_cantidad(item,comercio_precio(item),cantidad)

    def comercio_venta_stock(tipo):
        servicio='botica' if tipo=='botica' else 'herreria'
        if not comercio_abierto(servicio):return {}
        filas={}
        for item,base in MATERIALES_VENTA.items():
            if tipo=='botica' and item in ARMAS_POR_NOMBRE:continue
            usadas=sum(equipo_objeto(pid)==item for pid in equipo_roster())
            if store.inventario.get(item,0)-usadas>0:
                filas[item]=int(base*.75)
        return filas

    def comercio_vender(tipo,item):
        tabla=comercio_venta_stock(tipo)
        if item not in tabla:return False
        store.inventario[item]-=1
        store.oro+=tabla[item]
        return True

    # The old node ID stays valid for saves and paths; its service is medical.
    if 'qaz_memorial' in NODOS:
        NODOS['qaz_memorial']['nombre']='Centro médico del Memorial'
        MAPA_NOMBRE['qaz_memorial']='Centro médico del Memorial'

    _comercio_acciones_antes=acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones=list(_comercio_acciones_antes(nodo))
        region=comercio_region(nodo)
        if region=='QAZ':
            acciones=[('Recibir atención médica de urgencia' if label=='campana_templo_curacion' else 'Revisar equipo de precisión' if label=='campana_herreria' else 'Comprar suministros médicos' if label=='campana_boticaria' else text,label) for text,label in acciones]
        elif region=='EXT':
            acciones=[('Revisar equipo militar y de alta gama' if label=='campana_herreria' else 'Comprar suministros médicos y militares' if label=='campana_boticaria' else text,label) for text,label in acciones]
        return acciones

screen comercio_boticaria():
    on 'show' action Hide('notify')
    modal True
    zorder 60
    add Solid('#080808a8')
    frame:
        align (.5,.5)
        xsize 1000
        ysize 590
        padding (28,22)
        background marco_combate_don(1000,590)
        vbox:
            spacing 8
            text comercio_titulo('botica') size 24 color '#eed8b2'
            text 'Monedas: [oro] · Los suministros conservan sus usos en la mochila.' size 17
            viewport:
                ysize 285
                mousewheel True
                draggable True
                scrollbars 'vertical'
                vbox:
                    spacing 10
                    for _item in comercio_stock_botica():
                        $ _precio=comercio_precio(_item)
                        $ _nombre=comercio_nombre(_item)
                        $ _cantidad=inventario.get(_item,0)
                        $ _cap=1 if _item=='desfibrilador' else 10
                        hbox:
                            spacing 18
                            text _nombre size 19 xsize 470 yalign .5
                            textbutton ('%d monedas · %d/%d' % (_precio,_cantidad,_cap)) text_size 18 action Return(('comprar',_item)) sensitive comercio_limite(_item)>0
            textbutton 'Vender ingredientes' action Return(('vender',None)) text_size 19
            textbutton 'Volver' action Return(False) text_size 19
    key 'game_menu' action Return(False)
