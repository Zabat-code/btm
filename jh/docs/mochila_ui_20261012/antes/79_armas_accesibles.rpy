# Armas concretas visibles en el recorrido, comercio y ataque de compañeros.
init 998 python:
    EQUIPO_ARMAS.update({
        'hacha_hierro':('impacto',{'fue':2,'vit':1}),
        'maza_hierro':('mazas',{'fue':2,'def':1}),
    })
    NOMBRES_ITEMS.update(hacha_hierro='Hacha de hierro',maza_hierro='Maza de hierro')
    CATALOGO_ENEMIGOS['items'].update(hacha_hierro='Hacha de hierro',maza_hierro='Maza de hierro')
    ARSENAL_PODER = {
        'daga_oxidada':1, 'espada_bandido':2, 'arco_curvo':3, 'tridente_triton':3,
        'hacha_hierro':3, 'maza_hierro':3, 'daga_fina':4, 'guante_orco':5,
        'lanza_costera':5, 'espada_militar':5, 'espada_reforzada':6, 'lanza_pesada':6,
        'arco_centauro':7, 'martillo_acorazado':8, 'arco_elfico':9, 'arma_quazelia':11,
    }
    ARSENAL_PRECIOS = {
        'daga_oxidada':20, 'espada_bandido':48, 'arco_curvo':60, 'tridente_triton':65,
        'hacha_hierro':50, 'maza_hierro':45, 'daga_fina':90, 'guante_orco':150,
        'lanza_costera':140, 'espada_militar':180, 'espada_reforzada':260, 'lanza_pesada':260,
        'arco_centauro':240, 'martillo_acorazado':320, 'arco_elfico':420, 'arma_quazelia':650,
    }
    _basicas_arsenal=('espada_bandido','daga_oxidada','hacha_hierro','maza_hierro','arco_curvo')
    ARSENAL_TIENDAS = {
        'ALD':_basicas_arsenal,
        'CID':_basicas_arsenal+('tridente_triton',),
        'ALD_REGRESO':_basicas_arsenal+('espada_reforzada',),
        'BAL':('espada_bandido','daga_fina','arco_curvo','lanza_costera'),
        'ROV':('tridente_triton','arco_curvo','lanza_costera'),
        'WYN':('hacha_hierro','guante_orco','lanza_pesada'),
        'LUM':('arco_centauro','arco_elfico'),
        'SLV':('arco_elfico','martillo_acorazado'),
        'EXT':('espada_militar','espada_reforzada','lanza_pesada','martillo_acorazado'),
        'QAZ':('arma_quazelia','espada_militar','espada_reforzada'),
    }
    RECETAS_FORJA.update({
        'espada_bandido':{'materiales':{'chatarra':2,'madera_dura':1},'oro':12},
        'hacha_hierro':{'materiales':{'chatarra':3,'madera_dura':1},'oro':14},
        'maza_hierro':{'materiales':{'chatarra':2,'placa_osea':1},'oro':12},
        'arco_curvo':{'materiales':{'madera_dura':2,'cuero_duro':1},'oro':12},
    })
    FORJA_COMPRA.update(hacha_hierro=20,maza_hierro=18)
    # Goblins llevan objetos robados. La fauna de montaña conserva sus materiales.
    ARSENAL_DROPS = {
        'goblin_ratero':(('daga_oxidada',.18,8),),
        'goblin_merodeador':(('espada_bandido',.22,26),('hacha_hierro',.12,20)),
    }
    for _eid,_drops in ARSENAL_DROPS.items():
        _tabla=list(ENEMIGOS_DB[_eid]['drops'])
        for _item,_prob,_valor in _drops:
            if not any(d['item']==_item for d in _tabla):
                _tabla.append({'item':_item,'probabilidad':_prob,'cantidad_min':1,'cantidad_max':1,'valor':_valor})
        ENEMIGOS_DB[_eid]['drops']=_tabla

    def arsenal_poder(pid):
        return ARSENAL_PODER.get(equipo_objeto(pid),0)

    _arsenal_opciones_anteriores=equipo_opciones
    def equipo_opciones(pid):
        opciones=_arsenal_opciones_anteriores(pid)
        piezas=sorted((it for it in opciones if it in EQUIPO_ARMAS),key=lambda it:-ARSENAL_PODER.get(it,0))
        return piezas+[it for it in opciones if it not in EQUIPO_ARMAS]

    _arsenal_preparar_anterior=preparar_batalla
    def preparar_batalla(enemigos,bg='bg_combate_bosque'):
        b=_arsenal_preparar_anterior(enemigos,bg)
        if not getattr(b,'teatro_audicion',False):
            for h in b.heroes:
                h.arma_objeto=equipo_objeto(h.pid)
                h.poder_arma=arsenal_poder(h.pid)
                h.atk+=h.poder_arma
        return b

    def arsenal_atq(pid,item=None):
        if item is None:
            item=equipo_objeto(pid) or arma_personaje(pid)
        familia,bonos=EQUIPO_ARMAS.get(item,(item,{}))
        fue=stat_prota('fue',False) if pid=='prota' else stats_companero(pid,False).get('fue',1)
        fue=min(STAT_MAX,fue+bonus_arma(familia).get('fue',0)+bonos.get('fue',0))
        return int((5+fue)*mult_fatiga())+ARSENAL_PODER.get(item,0)

    _arsenal_etiqueta_anterior=equipo_etiqueta
    def equipo_etiqueta(item):
        texto=_arsenal_etiqueta_anterior(item)
        return texto+(' · ATQ +%d'%ARSENAL_PODER[item] if item in ARSENAL_PODER else '')

    _arsenal_botin_anterior=recompensa_enemigo
    def recompensa_enemigo(e):
        items,monedas=_arsenal_botin_anterior(e)
        eid=getattr(e,'db_id',None)
        if eid is None and str(e.nombre).lower()=='goblin': eid='goblin_merodeador'
        # Primer botín concreto garantizado al ganar a un goblin tras el arma inicial.
        # La bandera se confirma al RECIBIR la pieza, no al calcular probabilidades.
        if (eid in ARSENAL_DROPS and store.flags.get('arma_inicial')
            and not store.flags.get('arsenal_arma_descubierta')
            and not any(store.inventario.get(it,0)>0 for it in EQUIPO_ARMAS)
            and not any(it in EQUIPO_ARMAS for it,cant,valor in items)):
            items=list(items)+[('espada_bandido',1,26)]
        return items,monedas

    _arsenal_recibir_anterior=recibir_botin_combate
    def recibir_botin_combate(item,cantidad):
        real=_arsenal_recibir_anterior(item,cantidad)
        if real and item in EQUIPO_ARMAS:
            store.flags['arsenal_arma_descubierta']=True
            renpy.notify(nombre_item_visible(item)+' · Mochila → Armas para equipar a cualquier compañero.')
        return real

    def arsenal_lugar_valido():
        return ((store.current_node in ('forja','herreria_thrain','forja_aldenbrock')
            or NODOS.get(store.current_node,{}).get('servicio')=='herreria')
            and nodo_abierto_por_horario(store.current_node))

    def arsenal_stock():
        if store.current_node=='forja': region='ALD'
        elif store.current_node=='herreria_thrain': region='CID'
        else: region=campana_region()
        return ARSENAL_TIENDAS.get(region,()) if arsenal_lugar_valido() else ()

    def arsenal_comprar(item):
        if item not in arsenal_stock(): return False
        precio=precio_con_carisma(ARSENAL_PRECIOS[item])
        return bool(comprar_cantidad(item,precio,1))

    def arsenal_receta_texto(item):
        receta=RECETAS_FORJA[item]
        materiales=', '.join('%s ×%d/%d'%(nombre_item_visible(it),cant,store.inventario.get(it,0)) for it,cant in receta['materiales'].items())
        return materiales+' · %d monedas'%receta.get('oro',0)

    def arsenal_recetas_ordenadas():
        return sorted(RECETAS_FORJA,key=lambda it:(not puede_craftear(RECETAS_FORJA[it]),ARSENAL_PODER.get(it,0),it))

    def arsenal_forjar(item):
        if not arsenal_lugar_valido() or item not in RECETAS_FORJA or store.inventario.get(item,0)>=10: return False
        return craftear(item,RECETAS_FORJA)

    def arsenal_cantidad_vendible(item):
        usadas=sum(equipo_objeto(pid)==item for pid in equipo_roster()) if item in EQUIPO_ARMAS else 0
        return max(0,store.inventario.get(item,0)-usadas)

    _arsenal_acciones_anteriores=acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones=list(_arsenal_acciones_anteriores(nodo))
        if (nodo in ('forja','herreria_thrain','forja_aldenbrock') or NODOS.get(nodo,{}).get('servicio')=='herreria') and nodo_abierto_por_horario(nodo):
            acciones.append(('Armería · Comprar armas concretas','arsenal_comercio'))
            acciones.append(('Forja · Elegir receta','arsenal_forja'))
        return acciones
    MANUAL_SECCIONES.append(('Encontrar y mejorar armas',
        'Los goblins pueden dejar armas; después del arma inicial, el primer botín concreto está garantizado si aún no has conseguido una. Las herrerías ofrecen armas concretas por región y recetas básicas con materiales de la aldea. Mochila → Armas permite equipar activos y reservas, ver ATQ actual y previsto y sus bonos. ATQ + de la pieza aumenta el golpe físico además de sus atributos, incluso en arcos. No cambia el Don ni garantiza ganar: defensa, estados y ventajas de familia siguen influyendo. Vender materiales ya no vende armas completas; en venta individual se protegen copias equipadas.'))

label arsenal_comercio:
    if not arsenal_lugar_valido():
        return
    while True:
        call screen arsenal_tienda
        $ _arsenal_item=_return
        if _arsenal_item not in arsenal_stock():
            return
        if arsenal_comprar(_arsenal_item):
            $ renpy.notify('Compraste '+nombre_item_visible(_arsenal_item)+'. Equípala desde Mochila → Armas.')

label arsenal_forja:
    if not arsenal_lugar_valido():
        return
    while True:
        call screen arsenal_recetas
        $ _arsenal_item=_return
        if _arsenal_item not in RECETAS_FORJA:
            return
        if arsenal_forjar(_arsenal_item):
            $ renpy.notify('Forjaste '+nombre_item_visible(_arsenal_item)+'. La pieza está en la mochila.')

screen arsenal_tienda():
    style_prefix "combate_don"
    modal True
    zorder 60
    add Solid('#000000aa')
    frame:
        align (.5,.45) xsize 890 ysize 610 padding (34,22) background marco_combate_don(890,610)
        vbox:
            spacing 12
            text 'ARMERÍA · Armas para el grupo' size 28 color '#eed8b2'
            text 'Oro: [oro] · Una copia por personaje · Equipa desde Mochila → Armas' size 17
            viewport:
                ymaximum 390 mousewheel True scrollbars 'vertical'
                vbox:
                    spacing 14
                    for item in arsenal_stock():
                        $ precio=precio_con_carisma(ARSENAL_PRECIOS[item])
                        vbox:
                            text equipo_etiqueta(item) size 18 xmaximum 805 color '#eed8b2'
                            textbutton ('Comprar · %d monedas · tienes %d/10'%(precio,inventario.get(item,0))):
                                xsize 420 ysize 44 padding (24,8)
                                background marco_combate_don(420,44,"boton")
                                hover_background marco_combate_don(420,44,"activo")
                                text_size 18
                                action Return(item) sensitive (limite_compra(item,precio)>0)
            textbutton 'Volver':
                xsize 420 ysize 44 padding (24,8)
                background marco_combate_don(420,44,"boton")
                hover_background marco_combate_don(420,44,"activo")
                text_size 18
                action Return(False)
    key 'game_menu' action Return(False)

screen arsenal_recetas():
    style_prefix "combate_don"
    modal True
    zorder 60
    add Solid('#000000aa')
    frame:
        align (.5,.45) xsize 920 ysize 610 padding (34,22) background marco_combate_don(920,610)
        vbox:
            spacing 12
            text 'FORJA · Elige la pieza' size 28 color '#eed8b2'
            text 'Oro: [oro] · Las recetas muestran coste y materiales necesarios/disponibles.' size 17
            viewport:
                ymaximum 390 mousewheel True scrollbars 'vertical'
                vbox:
                    spacing 14
                    for item in arsenal_recetas_ordenadas():
                        vbox:
                            text equipo_etiqueta(item) size 18 xmaximum 830 color '#eed8b2'
                            text arsenal_receta_texto(item) size 15 xmaximum 830
                            textbutton ('Forjar · tienes %d/10'%inventario.get(item,0)):
                                xsize 420 ysize 44 padding (24,8)
                                background marco_combate_don(420,44,"boton")
                                hover_background marco_combate_don(420,44,"activo")
                                text_size 18
                                action Return(item) sensitive (puede_craftear(RECETAS_FORJA[item]) and inventario.get(item,0)<10)
            textbutton 'Volver':
                xsize 420 ysize 44 padding (24,8)
                background marco_combate_don(420,44,"boton")
                hover_background marco_combate_don(420,44,"activo")
                text_size 18
                action Return(False)
    key 'game_menu' action Return(False)
