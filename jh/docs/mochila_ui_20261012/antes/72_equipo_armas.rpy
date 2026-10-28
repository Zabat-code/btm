# Equipo visible, familias heredadas y armas de botín/forja con copias limitadas.
default armas_objetos_equipo = {}

init 930 python:
    EQUIPO_ARMAS = {
        "espada_bandido":("corte",{"fue":1}),
        "espada_militar":("corte",{"fue":3,"def":1}),
        "espada_reforzada":("corte",{"fue":4,"def":2}),
        "daga_oxidada":("corte",{"agi":1}),
        "daga_fina":("corte",{"agi":3,"sue":2}),
        "lanza_pesada":("punzante",{"fue":4,"per":2}),
        "lanza_costera":("punzante",{"fue":3,"per":3}),
        "tridente_triton":("punzante",{"per":2}),
        "martillo_acorazado":("mazas",{"fue":4,"def":3}),
        "guante_orco":("manolimpia",{"fue":3,"agi":1}),
        "arco_curvo":("proyectil",{"per":2}),
        "arco_centauro":("proyectil",{"per":3,"agi":1}),
        "arco_elfico":("proyectil",{"per":4,"agi":3}),
        "arma_quazelia":("proyectil",{"per":5,"int":3}),
    }
    if not any(t[0]=="equipo" for t in MOCHILA_TABS):
        MOCHILA_TABS.insert(4,("equipo","Armas","⚔"))

    def equipo_roster():
        return list(dict.fromkeys(["prota"]+[p for p in store.party_activa+store.party_reserva if p in ARQUETIPOS]))

    def equipo_objeto(pid):
        item=store.armas_objetos_equipo.get(pid)
        if item not in EQUIPO_ARMAS: return None
        propietarios=sorted(p for p,it in store.armas_objetos_equipo.items() if it==item and p in equipo_roster())
        cantidad=store.inventario.get(item,0)
        return item if pid in propietarios[:cantidad] else None

    def equipo_opciones(pid):
        propia=ARMAS_PERSONAJE.get(pid,(None,"manolimpia"))[1] if pid!='prota' else store.arma_elegida
        familias=list(dict.fromkeys(["manolimpia"]+list(store.armas_poseidas)+([propia] if propia else [])))
        items=[]
        for item in EQUIPO_ARMAS:
            usados=sum(equipo_objeto(p)==item for p in equipo_roster() if p!=pid)
            if store.inventario.get(item,0)>usados: items.append(item)
        return familias+items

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
        return EQUIPO_ARMAS[item][0] if item else _equipo_arma_original(pid)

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

screen mochila_equipo():
    default personaje = "prota"
    vbox:
        spacing 8
        text "ARMAS" size 26 color "#d8c39a"
        text "Activos y reservas · cambiar equipo conserva la mochila abierta" size 13 color "#bbb39e"
        hbox:
            spacing 8
            for pid in equipo_roster():
                textbutton (player_name if pid == "prota" else pid.capitalize()) text_size 14 action SetScreenVariable("personaje",pid)
        text ("Equipada: "+equipo_nombre(personaje)) size 18 color "#e6c987"
        text ("Ataque físico actual: %d · Las piezas muestran el ataque previsto al equiparlas." % arsenal_atq(personaje)) size 13 color "#bbb39e"
        viewport:
            ysize 376 xsize 690 scrollbars "vertical" mousewheel True
            vbox:
                spacing 7
                for item in equipo_opciones(personaje):
                    textbutton (equipo_etiqueta(item)+"\nATQ %d → %d" % (arsenal_atq(personaje),arsenal_atq(personaje,item))) text_size 15 xmaximum 662 action Function(equipo_equipar,personaje,item) selected (item == (equipo_objeto(personaje) or arma_personaje(personaje)))
