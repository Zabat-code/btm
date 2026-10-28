# renpy
# BRAVIESTALE — bestiario regional, jobs enemigos, loot y crafting

init python:
    JOB_ENEMIGO = {
        "tanque": {"hp":1.35,"atk":.90,"df":1.45,"agi":.70,"mag":.70,"mdef":1.15},
        "guerrero":{"hp":1.10,"atk":1.20,"df":1.05,"agi":1.00,"mag":.60,"mdef":.90},
        "berserker":{"hp":1.05,"atk":1.40,"df":.70,"agi":1.05,"mag":.40,"mdef":.70},
        "ladron":{"hp":.85,"atk":.95,"df":.70,"agi":1.45,"mag":.40,"mdef":.75},
        "arquero":{"hp":.90,"atk":1.05,"df":.75,"agi":1.20,"mag":.50,"mdef":.80},
        "mago":{"hp":.75,"atk":.45,"df":.55,"agi":.95,"mag":1.45,"mdef":1.20},
        "curandero":{"hp":.85,"atk":.45,"df":.75,"agi":.90,"mag":1.10,"mdef":1.30},
        "saboteador":{"hp":.90,"atk":.80,"df":.75,"agi":1.25,"mag":1.00,"mdef":.90},
        "monje":{"hp":1.00,"atk":1.15,"df":.90,"agi":1.15,"mag":.35,"mdef":.80},
        "bestia":{"hp":1.20,"atk":1.15,"df":.90,"agi":1.10,"mag":.30,"mdef":.70},
        "maquinista":{"hp":1.00,"atk":.90,"df":1.10,"agi":.90,"mag":1.10,"mdef":1.05},
        "oscuro":{"hp":1.10,"atk":1.15,"df":1.00,"agi":1.05,"mag":1.15,"mdef":1.15},
    }

    # Afinidades indican probabilidad de sufrir estados del elemento.
    # normal=20%, resiste=10%, debil=60%, nulo=0%, absorbe=0%+absorción.
    from datos_enemigos import validar_catalogo, probabilidad_drop
    import json
    with renpy.file("data/enemigos.json") as _archivo_enemigos:
        CATALOGO_ENEMIGOS = json.load(_archivo_enemigos)
    validar_catalogo(CATALOGO_ENEMIGOS)
    ENEMIGOS_DB = CATALOGO_ENEMIGOS["enemigos"]

    FORMACIONES_ZONA = {
        "aldenbrock":[
            ["jabalí_acorazado","goblin_merodeador"],
            ["ent_joven","lobo_ceniza"],
            ["lobo_ceniza","lobo_ceniza"],
        ],
        "caleta_rovena":[
            ["cangrejo_colosal","sirena_errante"],
            ["triton_costero","harpia_salina"],
        ],
        "puerto_ballenar":[
            ["bandido_costero","ladron_muelle"],
            ["sectario_sombra","arpia_negra"],
        ],
        "bahia_wyndmere":[
            ["orco_pescador","manticora_costera"],
            ["tiburon_arena_menor","orco_pescador"],
        ],
        "lumenia":[
            ["alraune_joven","centauro_bosque"],
            ["satiro_errante","centauro_bosque"],
        ],
        "slevferia":[["espiritu_raiz","centauro_bosque"]],
        "extenia":[
            ["caballero_extenia","mago_corte"],
            ["soldado_extenia","dragontino_militar"],
        ],
        "continente_olvidado":[
            ["ciclope_mutado","sombra_humana"],
            ["quimera_miasma","basilisco_ceniza"],
        ],
        "quazelia":[
            ["automata_guardia","dron_quazelia"],
            ["automata_guardia","torreta_veltes"],
        ],
    }

    ZONAS_ENEMIGOS = {}
    for _eid, _d in ENEMIGOS_DB.items():
        if not _d.get("encuentro_aleatorio", True):
            continue
        ZONAS_ENEMIGOS.setdefault(_d["zona"], []).append(_eid)

    # Arte ya existente conectado a los encuentros que le corresponden.
    # Los enemigos sin arte final conservan el placeholder hasta que se
    # produzca su sprite definitivo.
    SPRITES_ENEMIGOS_DB = {
        "goblin_ratero": "goblin1",
        "goblin_merodeador": "goblin1",
        "lobo_ceniza": "lobo_salvaje1",
        "troll_bosque": "troll1",
        "alraune_joven": "alraune1",
    }

    def _escala_enemigo(nivel_base):
        # Nivel regional fijo: entrenar permite superar a los enemigos de esa zona.
        return max(1, min(100, int(nivel_base)))

    def crear_enemigo_db(eid, nivel_objetivo=None):
        d = ENEMIGOS_DB[eid]
        lv = _escala_enemigo(d["nivel"] if nivel_objetivo is None else nivel_objetivo)
        job = JOB_ENEMIGO[d["job"]]
        curva = fila_progresion("prota", lv)
        hp0 = curva["hp"] * .48
        atk0 = (5 + curva["fue"]) * .75
        df0 = (3 + curva["def"]) * .70
        agi0 = curva["agi"] * .85
        mag0 = (5 + curva["int"]) * .75
        mdef0 = (3 + curva["vol"]) * .70

        e = crear_enemigo(
            d["nombre"],
            d.get("hp", int(hp0*job["hp"])), d.get("mp", int(8+lv*.8)),
            d.get("atk", int(atk0*job["atk"])), d.get("df", int(df0*job["df"])), d.get("agi", int(agi0*job["agi"])),
            d["elemento"], d["arma"], d.get("jefe", False), d.get("sprite")
        )
        e.job = d["job"]
        e.mag = d.get("mag", int(mag0*job["mag"]))
        e.mdef = d.get("mdef", int(mdef0*job["mdef"]))
        e.nivel = lv
        e.exp_recompensa = d.get("exp", max(10, int(exp_requerida(lv) * .12 * job["hp"])))
        e.afinidades_elementales.update({
            "fuego":"normal","agua":"normal","tierra":"normal",
            "aire":"normal","luz":"normal","sombra":"normal"
        })
        e.afinidades_elementales.update(d.get("afin", {}))
        e.db_id = eid
        e.evasion_bonus = d.get("evasion", .05 if eid == "lobo_ceniza" else 0.0)
        return e

    def generar_encuentro_zona(zona):
        # Aldenbrock funciona como zona de aprendizaje. Los primeros niveles nunca
        # generan parejas de enemigos de nivel 4-6 contra un Kael recién creado.
        if zona == "aldenbrock" and store.nivel <= 3:
            eid = renpy.random.choice(["lobo_ceniza", "goblin_ratero"])
            e = crear_enemigo_db(eid)
            e.hp_max = max(18, int(e.hp_max * .72)); e.hp = e.hp_max
            e.atk = max(4, int(e.atk * .78))
            e.df = max(2, int(e.df * .85))
            e.agi = max(4, int(e.agi * .90))
            return [e]

        formaciones = FORMACIONES_ZONA.get(zona, [])
        # Las formaciones dobles de Aldenbrock aparecen después de que el jugador
        # ya tuvo tiempo de elegir Don, ganar stats y entender el combate.
        permitir_formacion = not (zona == "aldenbrock" and store.nivel < 6)
        if permitir_formacion and formaciones and renpy.random.random() < .72:
            ids = renpy.random.choice(formaciones)
            return [crear_enemigo_db(eid) for eid in ids]
        ids = list(ZONAS_ENEMIGOS.get(zona, []))
        if zona == "aldenbrock" and store.nivel < 6:
            ids = [x for x in ids if x in ("lobo_ceniza", "goblin_ratero", "goblin_merodeador", "jabalí_acorazado")]
        if not ids:
            return []
        cantidad = 1 if store.nivel < 18 else (2 if store.nivel < 35 else renpy.random.choice([2,3]))
        elegidos=[]; roles=set()
        for _ in range(cantidad):
            candidatos=[x for x in ids if ENEMIGOS_DB[x]["job"] not in roles] or ids
            eid=renpy.random.choice(candidatos)
            elegidos.append(crear_enemigo_db(eid)); roles.add(ENEMIGOS_DB[eid]["job"])
        return elegidos

    def recompensa_enemigo(e):
        eid = getattr(e, "db_id", None)
        if not eid:
            # Algunos combates del tutorial crean enemigos manualmente en vez
            # de usar crear_enemigo_db. Les asignamos su tabla equivalente.
            _nombre = str(getattr(e, "nombre", "")).lower()
            _manuales = {
                "lobo": "lobo_ceniza",
                "lobo salvaje": "lobo_ceniza",
                "lobo líder del huerto": "lobo_ceniza",
                "goblin": "goblin_merodeador",
                "troll del bosque": "troll_bosque",
                "alraune": "alraune_joven",
            }
            eid = _manuales.get(_nombre)
        if not eid or eid not in ENEMIGOS_DB:
            return [], 1
        d = ENEMIGOS_DB[eid]
        items = []
        suerte_bonus = min(.12, store.suerte*.001) + bonus_pasivo("elyra","suerte_pct")
        for drop in d["drops"]:
            if drop.get("requiere_flag") and not store.flags.get(drop["requiere_flag"]):
                continue
            if drop.get("excluye_flag") and store.flags.get(drop["excluye_flag"]):
                continue
            if renpy.random.random() < probabilidad_drop(drop["probabilidad"], suerte_bonus):
                cantidad = renpy.random.randint(drop["cantidad_min"], drop["cantidad_max"])
                items.append((drop["item"], cantidad, drop["valor"]))
        if "oro_min" in d or "oro_max" in d:
            oro = renpy.random.randint(d.get("oro_min", 0), d.get("oro_max", d.get("oro_min", 0)))
        elif eid == "goblin_ratero":
            oro = 10
        else:
            oro = renpy.random.randint(1, max(2, int(d["nivel"]*.12)))
        oro = int(oro * (1.0 + bonus_pasivo("sable","oro_pct")))
        return items, max(0, oro)

    NOMBRES_ITEMS = {
        "eter": "Tónico",
        "piel_gris": "Piel gris",
        "colmillo_lobo": "Colmillo de lobo",
        "flor_azul_montana": "Flor azul de la montaña",
        "manzana_corven": "Manzana golpeada",
        "pagina_apuntes_aldric": "Página de apuntes corregida",
        "cinta_azul_iglesia": "Cinta azul de ofrenda",
        "frasco_miranda": "Frasco de Miranda",
        "herramienta_granjero": "Herramienta del granjero",
        "placa_osea": "Placa ósea",
        "cuero_duro": "Cuero duro",
        "daga_oxidada": "Daga oxidada",
        "chatarra": "Chatarra",
        "savia_viva": "Savia viva",
        "madera_dura": "Madera dura",
        "hueso_troll": "Hueso de troll",
        "mineral_bruto": "Mineral bruto",
        "tridente_triton": "Tridente de tritón",
        "escama_azul": "Escama azul",
        "caparazon_duro": "Caparazón duro",
        "pinza_gigante": "Pinza gigante",
        "pluma_salina": "Pluma salina",
        "arco_curvo": "Arco curvo",
        "perla_turbia": "Perla turbia",
        "cristal_marino": "Cristal marino",
        "espada_bandido": "Espada de bandido",
        "tela_gruesa": "Tela gruesa",
        "daga_fina": "Daga fina",
        "bolsa_robada": "Bolsa robada",
        "polvo_sombra": "Polvo de sombra",
        "runa_rota": "Runa rota",
        "guante_orco": "Guante de orco",
        "cuero_salado": "Cuero salado",
        "aguijon_manticora": "Aguijón de mantícora",
        "piel_manchada": "Piel manchada",
        "diente_arena": "Diente de arena",
        "aleta_dura": "Aleta dura",
        "petalo_alraune": "Pétalo de alraune",
        "raiz_viva": "Raíz viva",
        "arco_centauro": "Arco de centauro",
        "madera_elfica": "Madera élfica",
        "cuerno_satiro": "Cuerno de sátiro",
        "hierba_lunar": "Hierba lunar",
        "cristal_espiritual": "Cristal espiritual",
        "savia_eterea": "Savia etérea",
        "acero_extenia": "Acero de Extenia",
        "espada_militar": "Espada militar",
        "placa_acero": "Placa de acero",
        "escudo_roto": "Escudo roto",
        "cristal_fuego": "Cristal de fuego",
        "tela_arcana": "Tela arcana",
        "escama_dragon": "Escama de dragón",
        "lanza_pesada": "Lanza pesada",
        "nucleo_miasma": "Núcleo de Miasma",
        "carne_mutada": "Carne mutada",
        "ojo_basilisco": "Ojo de basilisco",
        "escama_ceniza": "Escama de ceniza",
        "hueso_ciclope": "Hueso de cíclope",
        "mineral_miasma": "Mineral de Miasma",
        "polvo_miasma": "Polvo de Miasma",
        "fragmento_alma": "Fragmento de alma",
        "circuito_antiguo": "Circuito antiguo",
        "aleacion_ligera": "Aleación ligera",
        "placa_cerberus": "Placa de Cerberus",
        "servo_reforzado": "Servo reforzado",
        "lente_precision": "Lente de precisión",
        "cañon_compacto": "Cañón compacto",
    }

    def nombre_item_visible(item):
        """Convierte IDs internos en nombres legibles para el jugador."""
        return NOMBRES_ITEMS.get(item, str(item).replace("_", " ").strip().capitalize())

    NOMBRES_ITEMS.update(CATALOGO_ENEMIGOS["items"])

    def agregar_item_limitado(item, cantidad=1):
        actual = store.inventario.get(item, 0)
        nuevo = min(10, actual + cantidad)
        store.inventario[item] = nuevo
        return nuevo - actual

    # Boticario compra ingredientes/alquimia; Forja compra armas, metal y piezas.
    BOTICARIO_COMPRA = {
        "savia_viva":7,"perla_turbia":14,"hierba_lunar":12,"petalo_alraune":11,
        "raiz_viva":13,"savia_eterea":18,"polvo_sombra":10,"polvo_miasma":20,
        "ojo_basilisco":28,"fragmento_alma":40,"carne_mutada":5,
    }
    FORJA_COMPRA = {
        "daga_oxidada":8,"chatarra":2,"placa_osea":5,"madera_dura":4,
        "tridente_triton":22,"caparazon_duro":8,"arco_curvo":20,"espada_bandido":26,
        "daga_fina":24,"guante_orco":28,"arco_centauro":34,"madera_elfica":16,
        "acero_extenia":18,"placa_acero":22,"espada_militar":42,"escama_dragon":30,
        "lanza_pesada":46,"mineral_miasma":38,"circuito_antiguo":34,
        "aleacion_ligera":38,"placa_cerberus":44,"servo_reforzado":40,
        "lente_precision":50,"cañon_compacto":62,
    }

    RECETAS_RUNAS = {
        "runa_fuego":{"materiales":{"cristal_fuego":1,"chatarra":1},"oro":4},
        "runa_agua":{"materiales":{"cristal_marino":1,"escama_azul":1},"oro":4},
        "runa_tierra":{"materiales":{"mineral_bruto":1,"placa_osea":1},"oro":4},
        "runa_aire":{"materiales":{"cristal_viento":1,"pluma_salina":1},"oro":4},
        "runa_luz":{"materiales":{"cristal_espiritual":1,"hierba_lunar":1},"oro":7},
        "runa_sombra":{"materiales":{"polvo_sombra":2,"runa_rota":1},"oro":8},
    }

    RECETAS_FORJA = {
        "espada_reforzada":{"materiales":{"acero_extenia":2,"madera_dura":1},"oro":28},
        "lanza_costera":{"materiales":{"tridente_triton":1,"madera_dura":1},"oro":24},
        "martillo_acorazado":{"materiales":{"placa_acero":2,"mineral_bruto":2},"oro":32},
        "arco_elfico":{"materiales":{"madera_elfica":2,"pluma_salina":1},"oro":34},
        "arma_quazelia":{"materiales":{"aleacion_ligera":2,"circuito_antiguo":2,"lente_precision":1},"oro":60},
    }

    def puede_craftear(receta):
        if store.oro < receta.get("oro",0): return False
        for item, cant in receta.get("materiales",{}).items():
            if store.inventario.get(item,0) < cant: return False
        return True

    def craftear(nombre, tabla):
        receta = tabla.get(nombre)
        if not receta or not puede_craftear(receta): return False
        for item, cant in receta["materiales"].items():
            store.inventario[item] -= cant
        store.oro -= receta.get("oro",0)
        agregar_item_limitado(nombre,1)
        return True


init python:
    def ejecutar_ia_enemigo(actor):
        vivos = heroes_vivos()
        if not vivos:
            return actor.nombre + " no encuentra objetivo."
        actor.ai_turn = getattr(actor, "ai_turn", 0) + 1
        profile = getattr(actor, "ai_profile", None)

        if profile == "troll":
            objetivo = renpy.random.choice(vivos)
            if actor.ai_turn % 3 == 0:
                actor.defendiendo = True
                return "El Troll endurece su postura."
            d = max(1, int(calcular_dano(actor, objetivo)*1.15))
            objetivo.recibir_dano(d)
            return "El Troll golpea lentamente a %s por %d." % (objetivo.nombre,d)

        if profile == "karmilla":
            objetivo = min(vivos, key=lambda h:h.hp)
            golpes = 3 if actor.ai_turn % 3 else 4
            total = 0
            for _ in range(golpes):
                d=max(1,int(calcular_dano(actor,objetivo)*.48)); objetivo.recibir_dano(d); total+=d
                if not objetivo.vivo: break
            return "Karmilla encadena %d golpes (%d daño)." % (golpes,total)

        if profile == "gorrak":
            objetivo = renpy.random.choice(vivos)
            if actor.ai_turn % 2 == 0:
                aplicar_estado_obj(actor,"fuerza",2)
                return "Gorrak toma impulso y aumenta su fuerza."
            d=max(1,int(calcular_dano(actor,objetivo)*1.30)); objetivo.recibir_dano(d)
            return "Gorrak descarga un golpe pesado por %d." % d

        if profile == "lothar":
            objetivo=renpy.random.choice(vivos)
            if actor.hp < actor.hp_max*.45 and actor.ai_turn % 2 == 0:
                for h in vivos:
                    d=max(1,int(actor.mag*.55-h.mdef*.20)); h.recibir_dano(d)
                return "La Quimera libera magia sobre todo el grupo."
            d=max(1,int(calcular_dano(actor,objetivo)*1.18)); objetivo.recibir_dano(d)
            return "Lothar embiste a %s por %d."%(objetivo.nombre,d)

        if profile == "morwena":
            # Cada tres turnos vuela: alta evasión conceptual + estados Aire/Sombra.
            if actor.ai_turn % 3 == 0:
                actor.evasion_bonus = .30
                aplicar_estado_obj(actor,"prisa",2)
                return "Morwena alza el vuelo. Su evasión aumenta."
            objetivo=renpy.random.choice(vivos)
            estado=renpy.random.choice(["confusion","desorientado","maldicion","vulnerable"])
            aplicar_estado_obj(objetivo,estado,2)
            d=max(1,int(actor.mag*.85-objetivo.mdef*.25)); objetivo.recibir_dano(d)
            return "Morwena usa Aire y Sombra: %d daño + %s."%(d,estado)

        if profile in ("destigio_ciudadela","destigio_final"):
            # Ataque fuerte anunciado: un turno para reaccionar.
            if getattr(actor,"cargando_ataque",False):
                actor.cargando_ataque=False
                total=0
                for h in vivos:
                    d=max(1,int(actor.mag*1.20-h.mdef*.30)); h.recibir_dano(d); total+=d
                return "Destigio libera el ataque anunciado (%d daño total)."%total
            if actor.ai_turn % 4 == 0:
                actor.cargando_ataque=True
                return "Destigio concentra energía. El próximo ataque será devastador."
            if profile=="destigio_final" and actor.ai_turn % 5 == 0:
                for h in vivos:
                    h.estados={e:v for e,v in h.estados.items() if not es_estado_positivo(e)}
                return "Destigio disipa los efectos positivos del grupo."
            objetivo=renpy.random.choice(vivos)
            estado=renpy.random.choice(["quemadura","frio","desorientado","pesado","maldicion"])
            aplicar_estado_obj(objetivo,estado,2)
            d=max(1,int(actor.mag*.80-objetivo.mdef*.22)); objetivo.recibir_dano(d)
            return "Destigio lanza magia cambiante: %d daño + %s."%(d,estado)

        job = getattr(actor, "job", "guerrero")

        # Curandero: se cura si está herido, si no apoya.
        if job == "curandero" and actor.hp < actor.hp_max*.55:
            actor.curar(max(8, int(actor.hp_max*.18)))
            return actor.nombre + " se cura."

        # Saboteador: busca aplicar estados antes de atacar.
        if job == "saboteador" and renpy.random.random() < .45:
            objetivo = renpy.random.choice(vivos)
            estado = renpy.random.choice(["ceguera","debilidad","vulnerable"])
            aplicar_estado_obj(objetivo, estado, 2)
            return actor.nombre + " aplica " + estado + "."

        # Mago: daño mágico y estado elemental.
        if job == "mago" and actor.mp >= 4 and renpy.random.random() < .70:
            objetivo = min(vivos, key=lambda h:h.mdef)
            actor.mp -= 4
            d = max(1, int(actor.mag*1.2 - objetivo.mdef*.45))
            objetivo.recibir_dano(d)
            _estado = {"fuego":"quemadura","agua":"frio","aire":"desorientado","tierra":"pesado","sombra":"maldicion"}.get(actor.elemento)
            if _estado and renpy.random.random() < .20:
                aplicar_estado_obj(objetivo, _estado)
            return "%s usa magia por %d." % (actor.nombre,d)

        # Tanque: a veces se defiende.
        if job == "tanque" and renpy.random.random() < .28:
            actor.defendiendo = True
            return actor.nombre + " adopta postura defensiva."

        # Ladrón/arquero priorizan al más frágil.
        if job in ("ladron","arquero"):
            objetivo = min(vivos, key=lambda h:h.hp)
        else:
            objetivo = renpy.random.choice(vivos)

        d = calcular_dano(actor, objetivo)
        objetivo.recibir_dano(d)
        return "%s ataca a %s por %d." % (actor.nombre, objetivo.nombre, d)
