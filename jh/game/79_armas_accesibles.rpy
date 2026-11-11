# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 79_armas_accesibles.rpy
#  Sistema de armas: 10 niveles × 6 familias × 3 variantes
#  Venta directa (sin crafteo) + compra de materiales al 75%
# ════════════════════════════════════════════════════════════════

init 998 python:
    import json
    from comercio_regional import catalogo_armas as catalogo_regional_armas, permite_runas as _arsenal_permite_runas
    with renpy.file("data/armas_sistema.json") as _f:
        _armas_data = json.load(_f)
    ARMAS_SISTEMA = _armas_data["armas"]
    NIVELES_STATS = {fam: {int(nivel): stats for nivel, stats in niveles.items()} for fam, niveles in _armas_data["niveles_stats"].items()}
    PRECIOS_NIVEL = {int(nivel): precio for nivel, precio in _armas_data["precios_nivel"].items()}
    FAMILIAS_DATA = _armas_data["familias"]

    from arsenal_nombres_20261031 import EN as ARSENAL_NOMBRES_EN
    def arsenal_nombre_visible(item):
        if _preferences.language=='english' and item in ARSENAL_NOMBRES_EN:return ARSENAL_NOMBRES_EN[item]
        return nombre_item_visible(item)

    # Mapa de todas las armas por familia y nivel
    # Cada entrada: (nombre_interno, familia, nivel, variante, nombre_visible, stats)
    TODAS_ARMAS = []
    for _familia, _niveles in ARMAS_SISTEMA.items():
        for _nivel_str, _armas in _niveles.items():
            _nivel = int(_nivel_str)
            for _variante, _nombre in enumerate(_armas):
                _stats_base = FAMILIAS_DATA[_familia]["stats"]
                _stats_nivel = {k: int(v * (1 + (_nivel - 1) * 0.12)) for k, v in _stats_base.items()}
                TODAS_ARMAS.append({
                    "nombre_interno": _nombre.lower().replace(" ", "_").replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ú", "u").replace("ñ", "n"),
                    "familia": _familia,
                    "nivel": _nivel,
                    "variante": _variante,
                    "nombre_visible": _nombre,
                    "stats": _stats_nivel,
                    "precio": PRECIOS_NIVEL[_nivel],
                    "stats_combate": NIVELES_STATS[_familia][_nivel],
                })

    # Mapa de búsqueda por nombre interno
    ARMAS_POR_NOMBRE = {a["nombre_interno"]: a for a in TODAS_ARMAS}

    # Armas básicas existentes (niveles 1-3)
    _basicas_arsenal = ('espada_bandido', 'daga_oxidada', 'hacha_hierro', 'maza_hierro', 'arco_curvo')

    # Poder y precios generados desde el sistema de armas
    ARSENAL_PODER = {a["nombre_interno"]: a["stats_combate"] for a in TODAS_ARMAS}
    ARSENAL_PRECIOS = {a["nombre_interno"]: a["precio"] for a in TODAS_ARMAS}

    # Materiales que se pueden vender en forja/boticaria
    MATERIALES_VENTA = {
        # Materiales de forja
        "chatarra": 2, "placa_osea": 5, "madera_dura": 4, "cuero_duro": 3,
        "tridente_triton": 22, "caparazon_duro": 8, "arco_curvo": 20, "espada_bandido": 26,
        "daga_fina": 24, "guante_orco": 28, "arco_centauro": 34, "madera_elfica": 16,
        "acero_extenia": 18, "placa_acero": 22, "espada_militar": 42, "escama_dragon": 30,
        "lanza_pesada": 46, "mineral_miasma": 38, "circuito_antiguo": 34,
        "aleacion_ligera": 38, "placa_cerberus": 44, "servo_reforzado": 40,
        "lente_precision": 50, "cañon_compacto": 62,
        # Materiales de boticaria
        "savia_viva": 7, "perla_turbia": 14, "hierba_lunar": 12, "petalo_alraune": 11,
        "raiz_viva": 13, "savia_eterea": 18, "polvo_sombra": 10, "polvo_miasma": 20,
        "ojo_basilisco": 28, "fragmento_alma": 40, "carne_mutada": 5,
        # Drops de semi-befes
        "aguijon_manticora": 45, "mineral_miasma": 38, "cristal_marino": 35,
    }

    # Consumibles que vende la boticaria
    CONSUMIBLES_BOTICARIA = {
        "pocion": 15, "eter": 25, "antidoto": 12, "tonico": 30,
        "elixir_menor": 50, "elixir_mayor": 120, "balsamo": 20,
        "estimulante": 40, "pocion_hierbas": 18, "pocion_mayor": 60,
    }

    # Runas que se venden directamente (sin crafteo)
    RUNAS_VENTA = {'runa_doble_ataque':70, 'runa_doble_defensa':70, 'runa_doble_velocidad':70}

    # Registro anterior conservado por compatibilidad; el surtido activo usa comercio_regional.
    # Niveles 1-3: forja de Bram (Aldenbrock)
    # Registro histórico: el catálogo vigente limita Ciudadela a 9 y reserva 10 a Quazelia.
    ARSENAL_TIENDAS = {
        'ALD': _basicas_arsenal,
        'CID': _basicas_arsenal + ('tridente_triton',),
        'ALD_REGRESO': _basicas_arsenal + ('espada_reforzada',),
        'BAL': ('espada_bandido', 'daga_fina', 'arco_curvo', 'lanza_costera'),
        'ROV': ('tridente_triton', 'arco_curvo', 'lanza_costera'),
        'WYN': ('hacha_hierro', 'guante_orco', 'lanza_pesada'),
        'LUM': ('arco_centauro', 'arco_elfico'),
        'SLV': ('arco_elfico', 'martillo_acorazado'),
        'EXT': ('espada_militar', 'espada_reforzada', 'lanza_pesada', 'martillo_acorazado'),
        'QAZ': ('arma_quazelia', 'espada_militar', 'espada_reforzada'),
    }

    # Venta de línea principal: un ID canónico por arma, variantes reservadas al botín.
    # La región limita el surtido y la progresión del jugador abre los niveles superiores.
    def armas_visibles_en(nodo):
        region = {'forja':'ALD', 'herreria_thrain':'CID', 'forja_aldenbrock':'ALD_REGRESO'}.get(nodo)
        if region is None:
            ficha = NODOS.get(nodo, {})
            if ficha.get('servicio') != 'herreria':
                return []
            region = ficha.get('region_campana')
        return catalogo_regional_armas(TODAS_ARMAS, region, getattr(store, 'nivel', 1))

    def arsenal_lugar_valido():
        return ((store.current_node in ('forja', 'herreria_thrain', 'forja_aldenbrock')
            or NODOS.get(store.current_node, {}).get('servicio') == 'herreria')
            and nodo_abierto_por_horario(store.current_node))

    def arsenal_stock():
        """Armas disponibles para comprar en el nodo actual."""
        return armas_visibles_en(store.current_node)

    def arsenal_comprar(item):
        """Comprar un arma directamente (sin crafteo)."""
        _arma = ARMAS_POR_NOMBRE.get(item)
        if not _arma or not arsenal_lugar_valido():
            return False
        if _arma not in armas_visibles_en(store.current_node):
            return False
        precio = precio_con_carisma(_arma["precio"])
        return comprar_cantidad(item, precio, 1) == 1

    def arsenal_vender_arma(item):
        """Vender un arma al 75% de su precio."""
        _arma = ARMAS_POR_NOMBRE.get(item)
        if not _arma:
            return False
        if store.inventario.get(item, 0) <= 0:
            return False
        # No vender si está equipada
        usadas = sum(equipo_objeto(pid) == item for pid in equipo_roster())
        if store.inventario.get(item, 0) - usadas <= 0:
            return False
        precio_venta = int(_arma["precio"] * 0.75)
        store.inventario[item] -= 1
        store.oro += precio_venta
        return True

    def arsenal_vender_material(item):
        """Vender un material al 75% de su valor."""
        if item not in MATERIALES_VENTA:
            return False
        if not arsenal_lugar_valido() or arsenal_cantidad_vendible(item) <= 0:
            return False
        precio_venta = int(MATERIALES_VENTA[item] * 0.75)
        store.inventario[item] -= 1
        store.oro += precio_venta
        return True

    def arsenal_runas_stock():
        region = NODOS.get(store.current_node, {}).get('region_campana')
        if not arsenal_lugar_valido() or not _arsenal_permite_runas(region):
            return {}
        return RUNAS_VENTA

    def arsenal_comprar_runa(runa):
        stock = arsenal_runas_stock()
        if runa not in stock:
            return False
        return comprar_cantidad(runa, precio_con_carisma(stock[runa]), 1) == 1

    def arsenal_cantidad_vendible(item):
        usadas = sum(equipo_objeto(pid) == item for pid in equipo_roster()) if item in ARMAS_POR_NOMBRE or item in EQUIPO_ARMAS else 0
        return max(0, store.inventario.get(item, 0) - usadas)

    _arsenal_acciones_anteriores=acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones=list(_arsenal_acciones_anteriores(nodo))
        # No añadir opciones de armería/forja como acciones de nodo:
        # Bram y Thrain ya tienen estas opciones dentro de sus menús de diálogo.
        return acciones

    MANUAL_SECCIONES.append(('Encontrar y mejorar armas',
        'Las forjas venden armas directamente por niveles (1-10). Niveles 1-3 en Aldenbrock, 4+ en Ciudadela según tu nivel. Los materiales de enemigos se venden al 75% en forja o boticaria. Las runas se compran directamente. Toda batalla da EXP y objetos, incluso si el enemigo escapa.'))

label arsenal_comercio:
    if not arsenal_lugar_valido():
        return
    while True:
        call screen arsenal_tienda
        $ _arsenal_item = _return
        if not isinstance(_arsenal_item, str) or _arsenal_item not in ARMAS_POR_NOMBRE:
            return
        if arsenal_comprar(_arsenal_item):
            $ renpy.notify(ayuda_idioma('Compraste ','Bought ')+arsenal_nombre_visible(_arsenal_item)+ayuda_idioma('. Equípala desde Mochila → Armas.','. Equip it from Bag → Weapons.'))

label arsenal_venta_materiales:
    if not arsenal_lugar_valido():
        return
    while True:
        call screen arsenal_venta
        $ _arsenal_item = _return
        if not isinstance(_arsenal_item, str) or _arsenal_item not in MATERIALES_VENTA:
            return
        if arsenal_vender_material(_arsenal_item):
            $ renpy.notify(ayuda_idioma('Vendiste ','Sold ')+arsenal_nombre_visible(_arsenal_item)+ayuda_idioma(' por ',' for ')+str(int(MATERIALES_VENTA[_arsenal_item]*0.75))+ayuda_idioma(' monedas.',' coins.'))

label arsenal_runas:
    if not arsenal_lugar_valido():
        return
    while True:
        call screen arsenal_runas_tienda
        $ _arsenal_item = _return
        if not isinstance(_arsenal_item, str) or _arsenal_item not in RUNAS_VENTA:
            return
        if arsenal_comprar_runa(_arsenal_item):
            $ renpy.notify('Compraste ' + nombre_item_visible(_arsenal_item) + '.')

screen arsenal_tienda():
    style_prefix "combate_don"
    modal True
    zorder 60
    frame:
        xalign .5 ypos 225 xsize 1180 ysize 440 padding (24,16) background marco_combate_don(1180,440)
        vbox:
            spacing 6
            text ayuda_idioma(comercio_titulo('herreria'),'Armory') size 24 color '#eed8b2'
            text (ayuda_idioma('Oro: %d · Compra una unidad por clic · Equipa desde Mochila → Armas','Gold: %d · Buy one at a time · Equip from Bag → Weapons') % oro) size 17
            viewport:
                ysize 295 mousewheel True scrollbars 'vertical'
                vbox:
                    spacing 8
                    for item in arsenal_stock():
                        $ precio = precio_con_carisma(item["precio"])
                        hbox:
                            spacing 20
                            fixed:
                                xsize 660 ysize 48
                                text arsenal_nombre_visible(item['nombre_interno']) + ' · ' + ayuda_idioma(item['familia'],{'corte':'slashing','punzante':'piercing','mazas':'maces','impacto':'impact','proyectil':'ranged','manolimpia':'unarmed'}.get(item['familia'],item['familia'])) + ayuda_idioma(' Nv.',' Lv.') + str(item['nivel']) size 18 xmaximum 660 color '#eed8b2'
                            textbutton (ayuda_idioma('Comprar · %d oro · tienes %d/10','Buy · %d gold · owned %d/10') % (precio, inventario.get(item["nombre_interno"], 0))):
                                xsize 400 ysize 44 padding (18,8)
                                background marco_combate_don(400,44,"boton")
                                hover_background marco_combate_don(400,44,"activo")
                                text_size 18
                                action Return(item["nombre_interno"]) sensitive (limite_compra(item["nombre_interno"], precio) > 0)
            textbutton ayuda_idioma('Volver','Back'):
                xsize 420 ysize 44 padding (24,8)
                background marco_combate_don(420,44,"boton")
                hover_background marco_combate_don(420,44,"activo")
                text_size 18
                action Return(False)
    key 'game_menu' action Return(False)

screen arsenal_venta():
    style_prefix "combate_don"
    modal True
    zorder 60
    frame:
        xalign .5 ypos 225 xsize 1180 ysize 440 padding (24,16) background marco_combate_don(1180,440)
        vbox:
            spacing 6
            text ayuda_idioma('VENDER MATERIALES · 75% del valor base','SELL MATERIALS · 75% of base value') size 24 color '#eed8b2'
            text (ayuda_idioma('Oro: %d · Elige una unidad · La última copia equipada se conserva','Gold: %d · Choose one at a time · The last equipped copy is protected') % oro) size 17
            viewport:
                ysize 295 mousewheel True scrollbars 'vertical'
                vbox:
                    spacing 8
                    if not any(inventario.get(it,0)>0 for it in MATERIALES_VENTA):
                        text ayuda_idioma('No tienes materiales para vender.','You have no materials to sell.') size 20 color '#eed8b2'
                    for item in sorted(MATERIALES_VENTA.keys()):
                        $ cant = inventario.get(item, 0)
                        if cant > 0:
                            $ precio_venta = int(MATERIALES_VENTA[item] * 0.75)
                            hbox:
                                spacing 20
                                fixed:
                                    xsize 660 ysize 48
                                    text arsenal_nombre_visible(item) + ayuda_idioma(' · tienes %d; disponibles %d',' · owned %d; available %d') % (cant,arsenal_cantidad_vendible(item)) size 18 xmaximum 660 color '#eed8b2'
                                textbutton (ayuda_idioma('Vender 1 · %d oro','Sell 1 · %d gold') % precio_venta):
                                    xsize 400 ysize 44 padding (18,8)
                                    background marco_combate_don(400,44,"boton")
                                    hover_background marco_combate_don(400,44,"activo")
                                    text_size 18
                                    action Return(item) sensitive (arsenal_cantidad_vendible(item) > 0)
            textbutton ayuda_idioma('Volver','Back'):
                xsize 420 ysize 44 padding (24,8)
                background marco_combate_don(420,44,"boton")
                hover_background marco_combate_don(420,44,"activo")
                text_size 18
                action Return(False)
    key 'game_menu' action Return(False)

screen arsenal_runas_tienda():
    style_prefix "combate_don"
    modal True
    zorder 60
    frame:
        xalign .5 ypos 410 xsize 1180 ysize 255 padding (24,16) background marco_combate_don(1180,255)
        vbox:
            spacing 6
            text 'RUNAS · Compra directa' size 24 color '#eed8b2'
            text 'Oro: [oro] · Las runas se compran directamente (sin crafteo)' size 17
            viewport:
                ysize 112 mousewheel True scrollbars 'vertical'
                vbox:
                    spacing 8
                    for runa in sorted(arsenal_runas_stock()):
                        $ precio = precio_con_carisma(RUNAS_VENTA[runa])
                        hbox:
                            spacing 20
                            fixed:
                                xsize 660 ysize 48
                                text nombre_item_visible(runa) + ' · tienes %d' % inventario.get(runa, 0) size 18 xmaximum 660 color '#eed8b2'
                            textbutton ('Comprar · %d monedas' % precio):
                                xsize 400 ysize 44 padding (18,8)
                                background marco_combate_don(400,44,"boton")
                                hover_background marco_combate_don(400,44,"activo")
                                text_size 18
                                action Return(runa) sensitive (store.oro >= precio)
            textbutton 'Volver':
                xsize 420 ysize 44 padding (24,8)
                background marco_combate_don(420,44,"boton")
                hover_background marco_combate_don(420,44,"activo")
                text_size 18
                action Return(False)
    key 'game_menu' action Return(False)
