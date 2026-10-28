# renpy
# BRAVIESTALE — buffs/debuffs
init python:
    ESTADOS = {
        # FUEGO
        "calor":{"positivo":False,"turnos":3,"persistente":False},
        "quemadura":{"positivo":False,"turnos":4,"persistente":True},
        "incendio":{"positivo":False,"turnos":3,"persistente":True},

        # AGUA / HIELO
        "mojado":{"positivo":False,"turnos":3,"persistente":False},
        "frio":{"positivo":False,"turnos":3,"persistente":False},
        "congelado":{"positivo":False,"turnos":99,"persistente":False},

        # AIRE
        "mareo":{"positivo":False,"turnos":3,"persistente":False},
        "desorientado":{"positivo":False,"turnos":3,"persistente":False},
        "confusion":{"positivo":False,"turnos":2,"persistente":False},

        # TIERRA
        "pesado":{"positivo":False,"turnos":3,"persistente":False},
        "aturdido":{"positivo":False,"turnos":1,"persistente":False},
        "paralisis":{"positivo":False,"turnos":3,"persistente":False},

        # SOMBRA
        "vulnerable":{"positivo":False,"turnos":3,"persistente":False},
        "maldicion":{"positivo":False,"turnos":5,"persistente":True},
        "eclipse":{"positivo":False,"turnos":3,"persistente":True},

        # GENERALES
        "veneno":{"positivo":False,"turnos":5,"persistente":True},
        "ceguera":{"positivo":False,"turnos":3,"persistente":False},
        "fangoso":{"positivo":False,"turnos":3,"persistente":False},
        "condena":{"positivo":False,"turnos":3,"persistente":True},
        "sueno":{"positivo":False,"turnos":3,"persistente":False},
        "sangrado":{"positivo":False,"turnos":3,"persistente":True},
        "debilidad":{"positivo":False,"turnos":3,"persistente":False},

        # POSITIVOS / LUZ
        "prisa":{"positivo":True,"turnos":3,"persistente":False},
        "escudo":{"positivo":True,"turnos":3,"persistente":False},
        "coraza":{"positivo":True,"turnos":3,"persistente":False},
        "regeneracion":{"positivo":True,"turnos":3,"persistente":False},
        "fuerza":{"positivo":True,"turnos":3,"persistente":False},
        "claridad":{"positivo":True,"turnos":3,"persistente":False},
        "inmunidad":{"positivo":True,"turnos":2,"persistente":False},
        "bendicion":{"positivo":True,"turnos":3,"persistente":False},
        "santuario":{"positivo":True,"turnos":3,"persistente":False},
        "contragolpe":{"positivo":True,"turnos":2,"persistente":False},
        "vuelo":{"positivo":True,"turnos":2,"persistente":False},
        "foco":{"positivo":True,"turnos":1,"persistente":False},
    }

    def es_estado_positivo(e):
        return bool(ESTADOS.get(e, {}).get("positivo", False))

    def aplicar_estado_obj(obj, estado, turnos=None):
        if estado not in ESTADOS: return False
        if not hasattr(obj, "estados"): obj.estados = {}
        if (not es_estado_positivo(estado)) and "inmunidad" in obj.estados: return False
        mismo = [e for e in obj.estados if es_estado_positivo(e) == es_estado_positivo(estado)]
        if estado not in obj.estados and len(mismo) >= 3:
            del obj.estados[mismo[0]]
        obj.estados[estado] = int(turnos or ESTADOS[estado]["turnos"])
        if estado == "prisa":
            obj.prisa_recien_aplicada = obj is getattr(store.combate_actual, "turno", None)
        if not hasattr(obj, "fuentes_estados"):
            obj.fuentes_estados = {}
        obj.fuentes_estados[estado] = getattr(store.combate_actual, "turno", None)
        return True

    def curar_estados_obj(obj, modo="remedio"):
        if not hasattr(obj, "estados"): return
        if modo == "purificacion":
            obj.estados = {e:t for e,t in obj.estados.items() if es_estado_positivo(e)}
        else:
            for e in ["veneno","quemadura","sangrado","ceguera","fangoso"]:
                obj.estados.pop(e, None)

    def tick_estados(obj):
        if not hasattr(obj, "estados"): obj.estados = {}
        mensajes = []
        for estado, turnos in list(obj.estados.items()):
            if estado == "prisa":
                continue  # Se descuenta al gastar una acción, en consumir_turno.
            fuente = getattr(obj, "fuentes_estados", {}).get(estado)
            if estado == "veneno":
                d=max(1,int(obj.hp_max*.05)); obj.recibir_dano(d, fuente); mensajes.append("Veneno -%d"%d)
            elif estado == "quemadura":
                d=max(1,int(obj.hp_max*.03)); obj.recibir_dano(d, fuente); mensajes.append("Quemadura -%d"%d)
            elif estado == "incendio":
                d=max(1,int(obj.hp_max*.06)); obj.recibir_dano(d, fuente); mensajes.append("Incendio -%d"%d)
            elif estado == "eclipse":
                d=max(1,int(obj.hp_max*.04)); obj.recibir_dano(d, fuente); mensajes.append("Eclipse -%d"%d)
            elif estado == "sangrado":
                d=max(1,int(obj.hp_max*.03)); obj.recibir_dano(d, fuente); mensajes.append("Sangrado -%d"%d)
            elif estado == "regeneracion":
                c=max(1,int(obj.hp_max*.05)); obj.curar(c); mensajes.append("Regeneración +%d"%c)
            elif estado == "condena" and turnos <= 1:
                obj.recibir_dano(obj.hp_max, fuente); mensajes.append("Condena")
            obj.estados[estado] = turnos-1
            if obj.estados.get(estado,0) <= 0: obj.estados.pop(estado,None)
        return mensajes

    def estado_impide_turno(obj):
        estados = getattr(obj, "estados", {})
        if "congelado" in estados: return True
        if "sueno" in estados: return True
        if "aturdido" in estados: return True
        if "paralisis" in estados and renpy.random.random() < .65: return True
        return False

    def guardar_estados_persistentes(pid, estados):
        store.estados_party.setdefault(pid,{})
        store.estados_party[pid]={e:t for e,t in estados.items() if ESTADOS.get(e,{}).get("persistente",False)}

    def cargar_estados_persistentes(pid):
        return dict(store.estados_party.get(pid,{}))

    def limpiar_estados_persistentes(pid, modo="remedio"):
        datos=store.estados_party.setdefault(pid,{})
        if modo=="templo":
            datos.clear()
        else:
            for e in ["veneno","quemadura","sangrado"]:
                datos.pop(e,None)
