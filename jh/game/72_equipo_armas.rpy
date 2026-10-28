# Equipo visible, familias heredadas y armas de botín/forja con copias limitadas.
default armas_objetos_equipo = {}

init 999 python:
    # Generar EQUIPO_ARMAS desde el sistema de armas completo
    # Cada arma: {nombre_interno: (familia, {stats})}
    EQUIPO_ARMAS = {}
    for _arma in TODAS_ARMAS:
        EQUIPO_ARMAS[_arma["nombre_interno"]] = (
            _arma["familia"],
            _arma["stats"]
        )
    if not any(t[0]=="equipo" for t in MOCHILA_TABS):
        MOCHILA_TABS.insert(4,("equipo","Armas","⚔"))

    def equipo_roster():
        return list(dict.fromkeys(["prota"]+[p for p in store.party_activa+store.party_reserva if p in ARQUETIPOS]))

    def equipo_compatible(pid, item):
        familia = EQUIPO_ARMAS[item][0] if item in EQUIPO_ARMAS else item
        return pid in ('prota', 'sable') or familia == ARMAS_PERSONAJE.get(pid, (None, 'manolimpia'))[1]

    def equipo_objeto(pid):
        item=store.armas_objetos_equipo.get(pid)
        if item not in EQUIPO_ARMAS or not equipo_compatible(pid, item): return None
        propietarios=sorted(p for p,it in store.armas_objetos_equipo.items() if it==item and p in equipo_roster() and equipo_compatible(p, item))
        cantidad=store.inventario.get(item,0)
        return item if pid in propietarios[:cantidad] else None

    def equipo_opciones(pid):
        propia=ARMAS_PERSONAJE.get(pid,(None,"manolimpia"))[1] if pid!='prota' else store.arma_elegida
        familias=list(dict.fromkeys(["manolimpia"]+list(store.armas_poseidas)+([propia] if propia else [])))
        items=[]
        for item in EQUIPO_ARMAS:
            usados=sum(equipo_objeto(p)==item for p in equipo_roster() if p!=pid)
            if store.inventario.get(item,0)>usados: items.append(item)
        return [item for item in familias+items if equipo_compatible(pid, item)]

    def equipo_nombre(pid):
        item=equipo_objeto(pid)
        return nombre_item_visible(item) if item else ARMAS_NOMBRES.get(arma_personaje(pid),arma_personaje(pid))

    def equipo_etiqueta(item):
        if item not in EQUIPO_ARMAS: return ARMAS_NOMBRES.get(item,item)
        familia,bonus=EQUIPO_ARMAS[item]
        nombre=nombre_item_visible(item)
        return nombre+' · '+ARMAS_NOMBRES.get(familia,familia)+' · '+', '.join('%s +%d'%(s.upper(),v) for s,v in bonus.items())

    _equipo_arma_original=arma_personaje
    def arma_personaje(pid):
        item=equipo_objeto(pid)
        if item:
            return EQUIPO_ARMAS[item][0]
        familia = _equipo_arma_original(pid)
        return familia if equipo_compatible(pid, familia) else ARMAS_PERSONAJE.get(pid, (None, 'manolimpia'))[1]

    def arsenal_atq(pid, item=None):
        # Previsualización pura: la misma FUE/fatiga que preparar_batalla,
        # sin equipar temporalmente, consumir objetos ni tocar guardadas.
        if item is None:
            fuerza = stat_prota('fue') if pid == 'prota' else stats_companero(pid).get('fue', 1)
        else:
            familia, bonos = EQUIPO_ARMAS.get(item, (item, {}))
            base = stat_prota('fue', False) if pid == 'prota' else stats_companero(pid, False).get('fue', 1)
            fuerza = max(1, min(STAT_MAX, base + bonus_arma(familia).get('fue', 0) + bonos.get('fue', 0)))
        return int((5 + fuerza) * mult_fatiga())

    def equipo_equipar(pid,item):
        if store.combate_actual is not None or pid not in equipo_roster() or item not in equipo_opciones(pid):
            return
        store.armas_objetos_equipo.pop(pid,None)
        familia=item
        if item in EQUIPO_ARMAS:
            store.armas_objetos_equipo[pid]=item
            familia=EQUIPO_ARMAS[item][0]
        if pid=='prota': store.arma_elegida=familia
        else: store.armas_equipo[pid]=familia
        renpy.restart_interaction()
        # Function debe devolver None para conservar la mochila abierta.

    def equipar_companero(pid,arma):
        equipo_equipar(pid,arma)

    def equipar_prota_mochila(arma):
        equipo_equipar('prota',arma)

    _equipo_stat_original=stat_prota
    def stat_prota(codigo,incluir_arma=True):
        valor=_equipo_stat_original(codigo,incluir_arma)
        item=equipo_objeto('prota') if incluir_arma else None
        return min(STAT_MAX,valor+(EQUIPO_ARMAS[item][1].get(codigo,0) if item else 0))

    _equipo_stats_original=stats_companero
    def stats_companero(pid,incluir_arma=True):
        valores=_equipo_stats_original(pid,incluir_arma)
        item=equipo_objeto(pid) if incluir_arma else None
        if item:
            for s,v in EQUIPO_ARMAS[item][1].items(): valores[s]=min(STAT_MAX,valores.get(s,1)+v)
        return valores

    _equipo_naufragio_original=campana_aplicar_naufragio
    def campana_aplicar_naufragio():
        antes=dict(store.armas_objetos_equipo)
        resultado=_equipo_naufragio_original()
        if resultado:
            store.naufragio_estado['armas_objetos_equipo']=antes
            store.armas_objetos_equipo.clear()
        return resultado
    MANUAL_SECCIONES += [("Equipo de armas", "La pestaña Armas equipa al protagonista, compañeros activos y reservas, incluida Wren contratada. Las armas de botín y forja usan copias reales del inventario: una copia no se equipa a dos personas. Las familias antiguas siguen disponibles. Sus bonificaciones figuran junto al arma. Cambiar armas no cambia el Don; ciertas técnicas exigen una familia. El naufragio conserva maestrías y pierde el equipo según la historia.")]

screen mochila_equipo(tema="equipo"):
    style_prefix "mochila"
    default personaje = "prota"
    vbox:
        spacing 8
        text "ARMAS" size 26 color tinta_mochila(tema)
        text "Activos y reservas · cambiar equipo conserva la mochila abierta" size 13 color tinta_mochila(tema)
        hbox:
            spacing 8
            for pid in equipo_roster():
                textbutton (player_name if pid == "prota" else pid.capitalize()) id ("equipo_selector_"+pid) text_size 14 action SetLocalVariable("personaje",pid) selected (personaje == pid)
        text (nombre_personaje(personaje)+" · Equipada: "+equipo_nombre(personaje)) size 18 color tinta_mochila(tema)
        text ("Ataque físico actual: %d · Las piezas muestran el ataque previsto al equiparlas." % arsenal_atq(personaje)) size 13 color tinta_mochila(tema)
        viewport:
            ysize 376 xsize 690 scrollbars "vertical" mousewheel True
            vbox:
                spacing 7
                for item in equipo_opciones(personaje):
                    textbutton (equipo_etiqueta(item)+"\nATQ %d → %d" % (arsenal_atq(personaje),arsenal_atq(personaje,item))) text_size 15 xmaximum 662 action Function(equipo_equipar,personaje,item) selected (item == (equipo_objeto(personaje) or arma_personaje(personaje)))
