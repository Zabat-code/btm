# Objetos nuevos exclusivos de las boticarias y balance autorizado por Gerardo.
init 998 python:
    OBJETOS_RUNAS_DUPLES = {
        'runa_doble_ataque': 'ataque',
        'runa_doble_defensa': 'defensa',
        'runa_doble_velocidad': 'velocidad',
    }
    for _estado_runa in ('runa_ataque_doble', 'runa_defensa_doble', 'runa_velocidad_doble'):
        ESTADOS[_estado_runa] = {'positivo': True, 'turnos': 3, 'persistente': False}

    DESCRIPCIONES_ITEMS_NARRATIVOS.update(
        dupocion='Cura el doble que una poción corriente. Solo se vende en boticarias; no reanima.',
        runa_doble_ataque='Duplica el ataque físico y mágico durante tres turnos en batalla.',
        runa_doble_defensa='Duplica la defensa física y mágica durante tres turnos en batalla.',
        runa_doble_velocidad='Duplica la velocidad durante tres turnos en batalla.')
    NOMBRES_ITEMS.update(
        dupocion='Dupoción', runa_doble_ataque='Runa de Ataque Doble',
        runa_doble_defensa='Runa de Defensa Doble',
        runa_doble_velocidad='Runa de Velocidad Doble')

    def compra_botica_valida(resultado):
        # Valida todo el contrato de botica_aldea_compra, no solo los objetos nuevos.
        # No hay un validador anterior: el fallback False descartaba pociones y venta.
        if not isinstance(resultado, (tuple, list)) or not resultado:
            return False
        if tuple(resultado) == ('vender',):
            return True
        precios = {'pocion': precio_con_carisma(18), 'antidoto': precio_con_carisma(28),
                   'estimulante':70, 'dupocion': precio_con_carisma(18) * 2,
                   'runa_doble_ataque':70, 'runa_doble_defensa':70, 'runa_doble_velocidad':70}
        return (len(resultado) == 3 and isinstance(resultado[0], str) and resultado[0] in precios
                and type(resultado[1]) is int and resultado[1] == precios[resultado[0]]
                and type(resultado[2]) is int and 1 <= resultado[2] <= 10)

    def vender_ingredientes_botica(factor=1.0):
        # Las armas tienen su propio comercio; vender ingredientes no desequipa.
        vendido = 0
        for item, precio in MATERIALES_VENTA.items():
            if item in ARMAS_POR_NOMBRE:
                continue
            cantidad = max(0, store.inventario.get(item, 0))
            if cantidad:
                vendido += cantidad * int(precio * factor)
                store.inventario[item] = 0
        store.oro += vendido
        return vendido

    _botica_items_validos_base = item_combate_valido
    def item_combate_valido(item):
        return item in ('dupocion',) + tuple(OBJETOS_RUNAS_DUPLES) or _botica_items_validos_base(item)

    _botica_item_batalla_base = usar_item_batalla
    def usar_item_batalla(item, objetivo):
        if item == 'dupocion':
            if store.inventario.get(item, 0) <= 0: return False, 'No queda ese objeto.'
            if not objetivo or objetivo.es_enemigo or not objetivo.vivo or objetivo.hp <= 0: return False, 'Elige un aliado vivo.'
            if objetivo.hp >= objetivo.hp_max: return False, 'Ya tiene la salud completa.'
            cura = objetivo.curar(2 * recuperacion_objeto('pocion', objetivo.hp_max))
            store.inventario[item] -= 1; audio_sfx('potion', .55)
            return True, '%s recupera %d PV con la dupoción (%d/%d).' % (objetivo.nombre, cura, objetivo.hp, objetivo.hp_max)
        if item in OBJETOS_RUNAS_DUPLES:
            if store.inventario.get(item, 0) <= 0: return False, 'No queda esa runa.'
            if not objetivo or objetivo.es_enemigo or not objetivo.vivo: return False, 'Elige un aliado vivo.'
            estado = {'runa_doble_ataque':'runa_ataque_doble', 'runa_doble_defensa':'runa_defensa_doble',
                      'runa_doble_velocidad':'runa_velocidad_doble'}[item]
            actor_actual = getattr(getattr(store, 'combate_actual', None), 'turno', None)
            aplicar_estado_obj(objetivo, estado, 4 if actor_actual is objetivo else 3)
            store.inventario[item] -= 1
            return True, '%s recibe %s durante tres turnos.' % (objetivo.nombre, nombre_item_visible(item))
        return _botica_item_batalla_base(item, objetivo)

    _botica_item_fuera_base = usar_item_fuera
    def usar_item_fuera(item, pid):
        if item == 'dupocion':
            if store.inventario.get(item, 0) <= 0: return 'No queda ese objeto.'
            datos, hpmax, _ = asegurar_recursos(pid)
            if datos['hp'] <= 0 or store.caidos.get(pid, 0): return 'Está caído; necesita reanimación.'
            if datos['hp'] >= hpmax: return 'Ya tiene la salud completa.'
            store.inventario[item] -= 1
            antes = datos['hp']; datos['hp'] = min(hpmax, antes + 2*recuperacion_objeto('pocion', hpmax))
            return '%s recuperó %d PV con la dupoción (%d/%d).' % (nombre_personaje(pid), datos['hp']-antes, datos['hp'], hpmax)
        return _botica_item_fuera_base(item, pid)

    _dobles_dano_base = calcular_dano
    def calcular_dano(atacante, defensor):
        a = atacante
        d = defensor
        if 'runa_ataque_doble' in getattr(atacante, 'estados', {}):
            import copy as _runa_copy
            a = _runa_copy.copy(atacante); a.atk *= 2
        if 'runa_defensa_doble' in getattr(defensor, 'estados', {}):
            import copy as _runa_copy
            d = _runa_copy.copy(defensor); d.df *= 2
        dano = _dobles_dano_base(a, d)
        if (dano > 0 and getattr(atacante, 'pid', None) == 'sable'
                and not getattr(atacante, 'es_enemigo', False)
                and not getattr(defensor, 'impacto_critico', False)
                and renpy.random.random() < .15):
            defensor.impacto_critico = True
            dano = int(dano * 1.5)
        return dano

    _dobles_magico_base = dano_magico
    def dano_magico(actor, objetivo, poder, elemento=None, no_elemental=False):
        a = actor; d = objetivo
        if 'runa_ataque_doble' in getattr(actor, 'estados', {}):
            import copy as _runa_copy
            a = _runa_copy.copy(actor); a.mag *= 2
        if 'runa_defensa_doble' in getattr(objetivo, 'estados', {}):
            import copy as _runa_copy
            d = _runa_copy.copy(objetivo); d.mdef *= 2
        return _dobles_magico_base(a, d, poder, elemento, no_elemental)

    _dobles_ctb_base = ctb_delay
    def ctb_delay(actor, accion='atacar'):
        if 'runa_velocidad_doble' not in getattr(actor, 'estados', {}):
            return _dobles_ctb_base(actor, accion)
        import copy as _runa_copy
        a = _runa_copy.copy(actor); a.agi *= 2
        return _dobles_ctb_base(a, accion)

    _destigio_estadisticas_base = asalto_formacion_destigio
    def asalto_formacion_destigio():
        formacion = _destigio_estadisticas_base()
        jefe = next((e for e in formacion if getattr(e, 'asalto_jefe', False)), None)
        if jefe:
            jefe.hp_max = max(1, int(jefe.hp_max * .80))
            jefe.hp = min(jefe.hp, jefe.hp_max)
            jefe.atk = max(1, jefe.atk - 2)
            jefe.mag = max(1, min(jefe.mag - 2, 25))
            jefe.agi = max(1, jefe.agi - 2)
            jefe.prob_critico_jefes = max(0.0, getattr(jefe, 'prob_critico_jefes', 0.0) - .20)
        return formacion

    _dones_stat_base = stat_prota
    def stat_prota(codigo, incluir_arma=True):
        valor = _dones_stat_base(codigo, incluir_arma)
        if store.player_don == 'aire' and codigo in ('sue', 'car', 'per'):
            valor = max(1, int(valor * 1.05 + .5))
        return valor

    _dones_crear_heroe_base = crear_heroe
    def crear_heroe(nombre, hp, mp, atk, df, agi, elemento, arma, img=None,
                    pid=None, mag=1, mdef=1, sab=1, per=1, sue=1):
        if pid == 'prota':
            clave = {'luz':'mag', 'sombra':'atk', 'agua':'mdef', 'tierra':'df'}.get(store.player_don)
            if clave:
                if clave == 'mag': mag = max(1, int(mag * 1.05 + .5))
                elif clave == 'atk': atk = max(1, int(atk * 1.05 + .5))
                elif clave == 'mdef': mdef = max(1, int(mdef * 1.05 + .5))
                elif clave == 'df': df = max(1, int(df * 1.05 + .5))
        return _dones_crear_heroe_base(nombre, hp, mp, atk, df, agi, elemento, arma, img,
                                      pid, mag, mdef, sab, per, sue)

    _dones_calcular_dano_base = calcular_dano
    def calcular_dano(atacante, defensor):
        dano = _dones_calcular_dano_base(atacante, defensor)
        if (dano > 0 and getattr(atacante, 'pid', None) == 'prota'
                and not getattr(atacante, 'es_enemigo', False) and store.player_don == 'fuego'
                and not getattr(defensor, 'impacto_critico', False)
                and renpy.random.random() < .05):
            defensor.impacto_critico = True
            dano = int(dano * 1.5)
        return dano

    DON_DESCRIPCIONES_BONO = {
        'fuego': 'Crítico +5 puntos porcentuales',
        'luz': 'Ataque mágico +5%',
        'sombra': 'Ataque físico +5%',
        'agua': 'Defensa mágica +5%',
        'tierra': 'Defensa física +5%',
        'aire': 'Suerte, carisma y percepción +5%',
    }
    _don_otorgar_base = otorgar_don_nivel5
    def otorgar_don_nivel5(elemento):
        resultado = _don_otorgar_base(elemento)
        bono = DON_DESCRIPCIONES_BONO.get(elemento)
        if bono:
            agregar_diario('Mi Don de %s también mejora mis atributos: %s.' % (elemento.capitalize(), bono))
        return resultado
