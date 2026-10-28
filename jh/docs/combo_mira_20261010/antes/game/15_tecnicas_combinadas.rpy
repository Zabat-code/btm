# renpy
# BRAVIESTALE — Dual Tech evolutivas y Triple Tech ofensivas.

init python:
    DUAL_TECHS = [
        {"id":"dorian_mira","miembros":["dorian","mira"],"nombre":"Guardia de Marea"},
        {"id":"mira_wren","miembros":["mira","wren"],"nombre":"Manos Sanadoras"},
        {"id":"dorian_theron","miembros":["dorian","theron"],"nombre":"Acero Incandescente"},
        {"id":"mira_theron","miembros":["mira","theron"],"nombre":"Choque Térmico"},
        {"id":"dorian_wren","miembros":["dorian","wren"],"nombre":"Bastión Sagrado"},
        {"id":"sable_elyra","miembros":["sable","elyra"],"nombre":"Marca Fantasma"},
        {"id":"elyra_theron","miembros":["elyra","theron"],"nombre":"Sabotaje Arcano"},
    ]
    TRIPLE_TECHS = [
        {"id":"triple_acero","miembros":["prota","dorian","sable"],"nombre":"Tríada de Acero"},
        {"id":"triple_arcana","miembros":["prota","mira","theron"],"nombre":"Tríada Arcana"},
        {"id":"triple_caza","miembros":["prota","elyra","sable"],"nombre":"Cacería Perfecta"},
        {"id":"triple_luz","miembros":["prota","mira","wren"],"nombre":"Juicio de Vida"},
    ]

    def pid_actor(actor):
        return getattr(actor,"pid",actor.nombre.lower())

    def nivel_dual(c):
        vals=[store.afinidad.get(pid,100 if pid=="prota" else 0) for pid in c["miembros"]]
        a=min(vals)
        if a>=90 and all(store.flags.get("arco_%s_completado"%pid,True if pid=="prota" else False) for pid in c["miembros"]): return 3
        if a>=70: return 2
        if a>=40: return 1
        return 0

    def combos_disponibles(actor):
        if not store.combate_actual: return []
        aid=pid_actor(actor); vivos=[pid_actor(h) for h in store.combate_actual.heroes if h.vivo]
        out=[]
        for c in DUAL_TECHS:
            if aid in c["miembros"] and all(x in vivos for x in c["miembros"]):
                lv=nivel_dual(c)
                if lv: out.append(dict(c,tipo="dual",tier=lv))
        for c in TRIPLE_TECHS:
            if aid in c["miembros"] and all(x in vivos for x in c["miembros"]):
                if all(store.afinidad.get(x,100 if x=="prota" else 0)>=75 for x in c["miembros"]):
                    out.append(dict(c,tipo="triple",tier=1))
        return out

    def ejecutar_combo(combo, actor):
        cid=combo["id"]; tier=combo.get("tier",1); b=store.combate_actual
        if combo["tipo"]=="triple":
            obj=enemigos_vivos()[0] if enemigos_vivos() else None
            if not obj: return "No hay objetivo."
            poder=sum(max(h.atk,h.mag) for h in heroes_vivos() if pid_actor(h) in combo["miembros"])
            d=max(1,int(poder*(1.45+.12*tier)-obj.df*.25-obj.mdef*.25)); obj.recibir_dano(d, actor)
            for h in heroes_vivos():
                if pid_actor(h) in combo["miembros"]: h.ctb += int(ctb_delay(h,"skill")*.80)
            return "%s causa %d de daño no elemental."%(combo["nombre"],d)

        dur=1+tier
        if cid=="dorian_mira":
            for h in heroes_vivos():
                h.curar(max(5,int(h.hp_max*(.04+.03*tier)))); aplicar_estado_obj(h,"escudo",dur)
            return "Guardia de Marea: cura ligera + protección."
        if cid=="mira_wren":
            for h in heroes_vivos():
                h.curar(max(8,int(h.hp_max*(.08+.04*tier)))); curar_estados_obj(h,"purificacion")
            return "Manos Sanadoras: cura y limpia estados."
        if cid=="dorian_theron":
            for h in heroes_vivos(): aplicar_estado_obj(h,"fuerza",dur)
            return "Acero Incandescente aumenta la fuerza del grupo."
        if cid=="mira_theron":
            for e in enemigos_vivos():
                aplicar_estado_obj(e,"frio",dur); aplicar_estado_obj(e,"quemadura",dur)
            return "Choque Térmico aplica Frío y Quemadura."
        if cid=="dorian_wren":
            for h in heroes_vivos(): aplicar_estado_obj(h,"escudo",dur); aplicar_estado_obj(h,"coraza",dur)
            return "Bastión Sagrado refuerza ambas defensas."
        if cid=="sable_elyra":
            for e in enemigos_vivos(): aplicar_estado_obj(e,"vulnerable",dur); aplicar_estado_obj(e,"ceguera",dur)
            return "Marca Fantasma abre al enemigo a críticos."
        if cid=="elyra_theron":
            for e in enemigos_vivos(): aplicar_estado_obj(e,"debilidad",dur); aplicar_estado_obj(e,"desorientado",dur)
            return "Sabotaje Arcano reduce el control enemigo."
        return "Técnica combinada."
