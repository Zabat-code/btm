# Cierre de demo: estado persistente, rescates y reglas exclusivas del asalto.
default asalto = {}
default asalto_contexto_dano = "directo"
default asalto_gorrak_temporal = False
default demo_limite_ciudadela = False

init 120 python:
    import time as asalto_time
    import math as asalto_math

    ASALTO_NODOS = ("ciudadela_plaza", "avenida_principal", "puertas_ciudadela", "muralla", "gremio", "taberna_marta", "barrio_refugiados", "distrito_artesanal", "herreria_thrain", "templo_refugio", "botica_old_nessa", "biblioteca", "monasterio_eruditos", "entrada_coliseo", "coliseo", "muelle_ciudadela", "orfanato_ciudadela")
    ASALTO_SEGUROS = ("templo_refugio", "monasterio_eruditos")
    ASALTO_GUARDIANES = {
        "taberna_marta": ("Sabueso de brasas", "fuego", "asalto_sabueso", 13, 2.7),
        "muelle_ciudadela": ("Serpiente mareal", "agua", "asalto_serpiente", 13, 2.7),
        "barrio_refugiados": ("Coloso de raíz", "tierra", "asalto_coloso", 14, 2.9),
        "coliseo": ("Grifo de tormenta", "aire", "asalto_grifo", 14, 2.9),
        "muralla": ("Grifo de avanzada", "aire", "asalto_grifo", 10, .8),
    }
    ASALTO_DESTINOS = {"wren":"taberna_marta", "mira":"barrio_refugiados", "dorian":"barrio_refugiados", "elyra":"muralla"}
    _asalto_clock = {"ultimo":None}

    def asalto_muerto(pid):
        # Caído/reanimable no equivale a muerte permanente por guion.
        return bool(store.flags.get(pid+"_muerto") or store.flags.get(pid+"_muerta") or pid in getattr(store,"personajes_muertos", []))

    def asalto_capaz(pid):
        if asalto_muerto(pid) or store.caidos.get(pid,0):
            return False
        return asegurar_recursos(pid)[0]["hp"] > 0

    def asalto_en_curso():
        return store.asalto.get("fase") == "rescate"

    def asalto_aliados():
        return [pid for pid,estado in store.asalto.get("companeros",{}).items() if estado == "recuperado" and asalto_capaz(pid)]

    def asalto_roster_inicial():
        return [pid for pid in ARQUETIPOS if (pid in store.party_activa or pid in store.party_reserva or store.flags.get(pid+"_reclutado") or store.flags.get(pid+"_reclutada")) and not asalto_muerto(pid)]

    def asalto_preparar():
        roster = asalto_roster_inicial()
        civiles = {}
        ubicaciones = {}
        # Inventario de residentes reales, sin el límite de cuatro sprites del nodo.
        for pid in NODOS_POR_NPC:
            if pid in ARQUETIPOS or pid in ("gorrak", "ysolda") or asalto_muerto(pid):
                continue
            lugar = nodo_de_npc(pid)
            if lugar in ASALTO_NODOS:
                ubicaciones[pid] = lugar
                civiles[pid] = "a_salvo" if lugar in ASALTO_SEGUROS else "pendiente"
        ubicaciones["ralf"] = "taberna_marta"
        if not asalto_muerto("ralf"):
            civiles["ralf"] = "pendiente"
        ubicaciones["aprendiz_sacerdote"] = "templo_refugio"
        civiles["aprendiz_sacerdote"] = "a_salvo"
        for grupo,lugar in (("publico_coliseo","coliseo"),("familias_refugiadas","barrio_refugiados"),("huespedes_posada","taberna_marta"),("trabajadores_muelle","muelle_ciudadela"),("ninos_orfanato","orfanato_ciudadela")):
            civiles[grupo] = "pendiente"
            ubicaciones[grupo] = lugar
        store.asalto = {"fase":"preparacion", "restante":600.0, "companeros":{pid:("incapacitado" if not asalto_capaz(pid) else "separado" if pid in ASALTO_DESTINOS else "recuperado") for pid in roster}, "civiles":civiles, "ubicaciones":ubicaciones, "despejados":[], "equipo_anterior":list(store.party_activa), "delegaciones":[], "resultado":{}, "alerta_minuto":False}
        for pid,estado in store.asalto["companeros"].items():
            if estado=="incapacitado":
                store.asalto["resultado"][pid] = {"estado":"herido_previo"}
        store.flags["asalto_ciudadela_iniciado"] = True
        store.flags["ciudadela_salida_lista"] = False
        store.party_activa[:] = [pid for pid in ("sable","theron") if pid in roster and asalto_capaz(pid)]
        store.party_reserva[:] = [pid for pid in roster if store.asalto["companeros"][pid] == "recuperado"]
        _asalto_clock["ultimo"] = None

    def asalto_pausado():
        return bool(getattr(renpy.context(),"_menu",False) or renpy.get_screen("asalto_pausa") or any(renpy.get_screen(s) for s in ("save","load","preferences","history","help","confirm")))

    def asalto_reloj_actualizar(ahora=None):
        ahora = asalto_time.monotonic() if ahora is None else ahora
        ultimo = _asalto_clock["ultimo"]
        _asalto_clock["ultimo"] = ahora
        if not asalto_en_curso() or asalto_pausado() or ultimo is None:
            return
        store.asalto["restante"] = max(0.0, store.asalto["restante"] - max(0.0, ahora-ultimo))

    def asalto_reloj_tick():
        asalto_reloj_actualizar()
        if asalto_en_curso():
            # Retener el tiempo real del call screen al cargar, no su inicio.
            renpy.retain_after_load()
            renpy.block_rollback()
        if asalto_en_curso() and store.asalto["restante"] <= 0:
            store.asalto["fase"] = "vencido"
            renpy.jump("asalto_tiempo_agotado")
        renpy.restart_interaction()

    def asalto_reloj_texto():
        segundos = int(asalto_math.ceil(store.asalto.get("restante",0)))
        return "%02d:%02d" % (segundos//60, segundos%60)

    def asalto_reloj_reanudar():
        _asalto_clock["ultimo"] = None

    config.after_load_callbacks.append(asalto_reloj_reanudar)
    config.overlay_screens.append("asalto_reloj")

    def asalto_nombre(pid):
        if pid in POBLACION_CIUDADELA:
            return POBLACION_CIUDADELA[pid][0]
        nombres = {"publico_coliseo":"Público del Coliseo", "familias_refugiadas":"Familias refugiadas", "huespedes_posada":"Huéspedes de la posada", "trabajadores_muelle":"Trabajadores del muelle", "ninos_orfanato":"Niños del orfanato", "aprendiz_sacerdote":"Nerea", "viuda_marina":"Rebeca", "mercader_escolta":"Silvan", "bardo_desmemoriado":"Leandro"}
        return nombres.get(pid, pid.replace("_"," ").capitalize())

    def asalto_personas_nodo(nodo):
        return [pid for pid,ubicacion in store.asalto.get("ubicaciones",{}).items() if ubicacion == nodo and store.asalto["civiles"].get(pid) == "pendiente"]

    def asalto_figuras_nodo(nodo):
        figuras = [pid for pid,lugar in ASALTO_DESTINOS.items() if lugar==nodo and store.asalto.get("companeros",{}).get(pid)=="separado" and not asalto_muerto(pid)]
        if nodo=="coliseo" and nodo not in store.asalto.get("despejados",[]):
            figuras.insert(0,"gorrak")
        figuras += [pid for pid in asalto_personas_nodo(nodo) if renpy.has_image(pid+"1")]
        return list(dict.fromkeys(figuras))[:3]

    def asalto_evacuados():
        return sum(estado == "a_salvo" for estado in store.asalto.get("civiles",{}).values())

    def asalto_evacuacion(pid,destino):
        if destino not in ASALTO_SEGUROS or store.asalto.get("civiles",{}).get(pid) != "pendiente":
            return False
        origen = store.asalto["ubicaciones"].get(pid)
        if origen in ASALTO_GUARDIANES and origen not in store.asalto["despejados"]:
            return False
        store.asalto["civiles"][pid] = "a_salvo"
        store.asalto["resultado"][pid] = {"estado":"a_salvo", "refugio":destino}
        return True

    def asalto_resolver_rescate(nodo):
        if not asalto_en_curso() or store.asalto["restante"] <= 0:
            return False
        if nodo not in store.asalto["despejados"]:
            store.asalto["despejados"].append(nodo)
        for pid,destino in ASALTO_DESTINOS.items():
            if destino == nodo and store.asalto["companeros"].get(pid) == "separado" and not asalto_muerto(pid):
                store.asalto["companeros"][pid] = "recuperado"
                if pid not in store.party_reserva:
                    store.party_reserva.append(pid)
                if asalto_capaz(pid) and len(store.party_activa)<2:
                    store.party_activa.append(pid)
        destino_seguro = "templo_refugio" if nodo in ("barrio_refugiados","taberna_marta","muelle_ciudadela") else "monasterio_eruditos"
        for pid in asalto_personas_nodo(nodo):
            asalto_evacuacion(pid,destino_seguro)
        return True

    def asalto_elegir_equipo(pids):
        disponibles = asalto_aliados()
        elegidos = list(dict.fromkeys(pid for pid in pids if pid in disponibles))[:2]
        store.party_activa[:] = elegidos
        store.party_reserva[:] = disponibles

    def asalto_cerrar_rescates():
        store.asalto["fase"] = "jefe"
        for pid,estado in list(store.asalto["civiles"].items()):
            if estado == "pendiente":
                store.asalto["civiles"][pid] = "herido_grave"
                store.asalto["resultado"][pid] = {"estado":"herido_grave", "destino_por_revisar":True}
        for pid,estado in list(store.asalto["companeros"].items()):
            if estado == "separado":
                store.asalto["companeros"][pid] = "herido_grave"
                store.asalto["resultado"][pid] = {"estado":"herido_grave", "destino_por_revisar":True}
                asegurar_recursos(pid)[0]["hp"] = 0
                store.caidos[pid] = 1
        asalto_elegir_equipo(store.party_activa)
        store.flags["asalto_resultados"] = dict(store.asalto["resultado"])

    def asalto_guardian(nodo):
        nombre,elemento,sprite,lv,mhp = ASALTO_GUARDIANES[nodo]
        fila = fila_progresion("prota",lv)
        e = crear_enemigo(nombre,int(fila["hp"]*mhp),70,int((5+fila["fue"])*.95),int((3+fila["def"])*.75),int(fila["agi"]*.9),elemento,"impacto",True,sprite)
        e.nivel = lv
        e.mag = int((5+fila["int"])*1.0)
        e.mdef = int((3+fila["vol"])*.75)
        e.ai_profile = "asalto_guardian"
        e.sin_recompensa = True
        return e

    def asalto_incursion():
        e = crear_enemigo_db(renpy.random.choice(["goblin_merodeador","lobo_ceniza","jabalí_acorazado","ent_joven"]))
        e.sin_recompensa = True
        return [e]

    def asalto_dragón():
        fila = fila_progresion("prota",12)
        e = crear_enemigo("Dragón de ceniza",int(fila["hp"]*2.5),80,int((5+fila["fue"])*1.1),int((3+fila["def"])*.85),fila["agi"],"fuego","impacto",True,"asalto_dragon")
        e.nivel = 12
        e.mag = 26
        e.mdef = 18
        e.ai_profile = "asalto_guardian"
        e.victoria_hp_ratio = .35
        e.asalto_retirada = True
        e.sin_recompensa = True
        return e

    def asalto_formacion_destigio():
        d = crear_enemigo("Forastero",1100,120,24,18,22,"sombra","impacto",True,"destigio_asalto")
        d.nivel = 16
        d.mag = 32
        d.mdef = 20
        d.ai_profile = "asalto_destigio"
        d.sin_recompensa = True
        d.asalto_jefe = True
        guardias = [crear_enemigo_db(eid) for eid in ("goblin_merodeador","lobo_ceniza","jabalí_acorazado","ent_joven","goblin_merodeador","lobo_ceniza")]
        for e in guardias:
            e.sin_recompensa = True
            e.asalto_secuaz = True
        d.asalto_reserva = guardias[2:]
        return guardias[:2]+[d]

    def asalto_jefe(b=None):
        b = b or store.combate_actual
        return next((e for e in b.enemies if getattr(e,"asalto_jefe",False)),None) if b else None

    def asalto_protegido(e):
        return getattr(e,"asalto_jefe",False) and store.combate_actual is not None and any(x.vivo and getattr(x,"asalto_secuaz",False) for x in store.combate_actual.enemies)

    def asalto_objetivos_directos():
        return [e for e in enemigos_vivos() if not asalto_protegido(e)]

    _asalto_preparar_base = preparar_batalla
    def preparar_batalla(lista_enemigos,bg="bg_combate_bosque"):
        b = _asalto_preparar_base(lista_enemigos,bg)
        if store.asalto_gorrak_temporal:
            f = fila_progresion("prota",14)
            g = crear_heroe("Gorrak",int(f["hp"]*1.5),0,5+f["fue"]+10,3+f["def"]+8,f["agi"],"tierra","impacto","gorrak1","gorrak_temporal")
            g.nivel = 14
            g.ctb = ctb_inicial(g)
            b.heroes = b.heroes[:2]+[g]
        if asalto_jefe(b):
            b.asalto_exposicion = 0
            b.mensaje = "El Forastero está protegido: solo magia de área lo alcanza. Elimina sus escoltas para abrir dos acciones de ataque directo."
        return b

    _asalto_fin_base = fin_batalla_check
    def fin_batalla_check():
        b = store.combate_actual
        d = asalto_jefe(b)
        if d:
            if all(not h.vivo for h in b.heroes):
                b.perdida = True; b.fase = "ended"
                return True
            guardias = [e for e in b.enemies if getattr(e,"asalto_secuaz",False) and e.vivo]
            if getattr(d,"asalto_derrotado",False) or (not guardias and not d.asalto_reserva):
                b.ganada = True; b.fase = "ended"; b.exp_ganada = 0
                return True
            if not guardias:
                if not getattr(b,"asalto_exposicion_abierta",False):
                    b.asalto_exposicion = 2
                    b.asalto_exposicion_abierta = True
                    b.mensaje = "¡El Forastero está al alcance! Dos acciones antes de que lleguen más secuaces."
                elif b.asalto_exposicion <= 0:
                    nuevos = d.asalto_reserva[:2]
                    d.asalto_reserva = d.asalto_reserva[2:]
                    tick = max((h.ctb for h in b.heroes),default=0)
                    for e in nuevos:
                        e.ctb = tick+ctb_delay(e)
                    b.enemies = nuevos+[d]
                    registrar_encuentros_batalla(nuevos, b)
                    b.asalto_exposicion_abierta = False
                    b.mensaje = "El Forastero llama a otros dos secuaces. Quedan %d por llegar." % len(d.asalto_reserva)
            return False
        return _asalto_fin_base()

    _asalto_consumir_base = consumir_turno
    def consumir_turno(actor,accion):
        _asalto_consumir_base(actor,accion)
        b = store.combate_actual
        if b and asalto_jefe(b) and actor in b.heroes and getattr(b,"asalto_exposicion_abierta",False):
            b.asalto_exposicion = max(0,b.asalto_exposicion-1)

    _asalto_dano_base = Combatiente.recibir_dano
    def asalto_recibir_dano(self,dano,atacante=None):
        no_mortal = getattr(self,"asalto_jefe",False) or getattr(self,"asalto_retirada",False)
        one_hit = getattr(store,"gameshark_one_hit",False)
        if getattr(self,"asalto_jefe",False):
            if asalto_protegido(self) and store.asalto_contexto_dano != "area":
                return 0
        if no_mortal and one_hit:
            dano = max(dano,self.hp)
        if getattr(self,"asalto_jefe",False):
            if dano >= self.hp and not self.defendiendo:
                self.asalto_derrotado = True
                dano = max(0,self.hp-1)
        if atacante and getattr(atacante,"ai_profile",None) == "asalto_destigio" and self.pid == "prota" and store.player_don == "sombra":
            dano = max(1,int(dano*1.5))
        if getattr(self,"asalto_retirada",False):
            dano = min(dano,max(0,self.hp-1))
        # La retirada narrativa también se respeta en la build de playtest.
        if no_mortal:
            store.gameshark_one_hit = False
        try:
            return _asalto_dano_base(self,dano,atacante)
        finally:
            store.gameshark_one_hit = one_hit
    Combatiente.recibir_dano = asalto_recibir_dano

    _asalto_magico_base = dano_magico
    def dano_magico(actor,objetivo,poder,elemento=None,no_elemental=False):
        dano,absorbido = _asalto_magico_base(actor,objetivo,poder,elemento,no_elemental)
        if getattr(objetivo,"asalto_jefe",False) and elemento == "sombra" and not no_elemental and dano>0:
            dano = max(1,int(dano*.35))
        return dano,absorbido

    _asalto_magia_base = ejecutar_magia
    def ejecutar_magia(actor,magia,objetivo=None):
        if objetivo is not None and asalto_protegido(objetivo) and not magia.get("area") and magia.get("tipo") in ("ofensiva","debuff","debuff_fisico","analizar"):
            return "El Forastero está fuera de alcance detrás de sus escoltas."
        anterior = store.asalto_contexto_dano
        store.asalto_contexto_dano = "area" if magia.get("area") and magia.get("tipo") == "ofensiva" else "directo"
        try:
            return _asalto_magia_base(actor,magia,objetivo)
        finally:
            store.asalto_contexto_dano = anterior

    _asalto_ia_base = ejecutar_ia_enemigo
    def ejecutar_ia_enemigo(actor):
        perfil = getattr(actor,"ai_profile",None)
        if perfil not in ("asalto_destigio","asalto_guardian"):
            return _asalto_ia_base(actor)
        vivos = heroes_vivos()
        if not vivos:
            return "No hay objetivo."
        actor.ai_turn = getattr(actor,"ai_turn",0)+1
        if getattr(actor,"cargando_ataque",False):
            actor.cargando_ataque = False
            if not pagar_magia_enemiga(actor):
                return ataque_enemigo_sin_magia(actor,vivos)
            total = sum(h.recibir_dano(max(1,int(actor.mag*1.25-h.mdef*.3)),actor) for h in vivos)
            return actor.nombre+" libera su ataque anunciado (%d daño)." % total
        if actor.ai_turn%4 == 0 and actor.mp>=4 and "silencio" not in actor.estados:
            actor.cargando_ataque = True
            return actor.nombre+" prepara un ataque sobre todo el grupo. ¡Defiéndanse!"
        objetivo = renpy.random.choice(vivos)
        dano = max(1,int(actor.mag*1.0-objetivo.mdef*.25)) if actor.ai_turn%2 == 0 and pagar_magia_enemiga(actor) else calcular_dano(actor,objetivo)
        real = objetivo.recibir_dano(dano,actor)
        return "%s golpea a %s por %d." % (actor.nombre,objetivo.nombre,real)

    _asalto_guardar_base = guardar_recursos_combate
    def guardar_recursos_combate(actor):
        if actor.pid == "gorrak_temporal":
            store.caidos.pop(actor.pid,None)
            return
        _asalto_guardar_base(actor)

    _asalto_wren_base = cerrar_combate_wren
    def cerrar_combate_wren(b):
        if store.asalto.get("fase") in ("rescate","vencido","jefe"):
            return None
        return _asalto_wren_base(b)

    def asalto_limpiar_combate():
        b = store.combate_actual
        if b:
            for h in b.heroes:
                guardar_recursos_combate(h)
                h.estados = {}
        for pantalla in ("battle_hud","battle_menu","battle_target","battle_ally_target","battle_item_menu","battle_magic_menu","impacto_combate","notify","asalto_equipo","asalto_suministros","asalto_nodo","choice"):
            renpy.hide_screen(pantalla)
        store.combate_actual = None
        store.asalto_gorrak_temporal = False
        store.frases_bajas_pendientes[:] = []
        # Evita volver a una pila de diálogos/batallas que el reloj interrumpió.
        renpy.set_return_stack([])

    def asalto_despertar_recursos():
        datos,hm,mm = asegurar_recursos("prota")
        store.caidos.pop("prota",None)
        datos["hp"] = max(1,int(hm*.15))
        datos["mp"] = min(datos["mp"],int(mm*.15))
        store.flags["kael_herido_tras_asalto"] = True

screen asalto_reloj():
    zorder 150
    if asalto_en_curso() and not main_menu:
        timer .1 repeat True modal True action Function(asalto_reloj_tick)
        frame:
            xalign 1.0 ypos (70 if combate_actual is not None else 185)
            background marco_combate_don(220, 90) padding (12,8)
            vbox:
                text ("RESCATE · " + asalto_reloj_texto()) size 20 color ("#ff7777" if asalto.get("restante",0)<60 else "#fff0ce")
                text ("A salvo: %d personas/grupos" % asalto_evacuados()) size 14 color "#ddcfb5"
                textbutton "Pausa" text_size 14 action Show("asalto_pausa")

screen asalto_pausa():
    modal True
    zorder 200
    on "show" action Function(asalto_reloj_reanudar)
    on "hide" action Function(asalto_reloj_reanudar)
    add Solid("#000a")
    frame:
        align (.5,.5) padding (30,24)
        background marco_combate_don(500, 300)
        vbox:
            spacing 12
            text "Rescate en pausa" size 28
            textbutton "Continuar" action Hide("asalto_pausa")
            textbutton "Guardar" action ShowMenu("save")
            textbutton "Cargar" action ShowMenu("load")
            textbutton "Opciones" action ShowMenu("preferences")
    key "game_menu" action Hide("asalto_pausa")

screen asalto_nodo(nodo):
    $ info = NODOS[nodo]
    $ bloqueado = nodo in ASALTO_GUARDIANES and nodo not in asalto.get("despejados",[])
    for i,pid in enumerate(asalto_figuras_nodo(nodo)):
        if renpy.has_image(pid+"1"):
            add imagen_combate(pid+"1",190,390) xpos (650+i*185) ypos 620 xanchor .5 yanchor 1.0
    for direccion,destino in info.get("conexiones",{}).items():
        if destino in ASALTO_NODOS:
            $ fx,fy = FLECHA_POS[direccion]
            textbutton FLECHA_GLYPH[direccion]:
                pos (fx,fy) anchor (.5,.5) text_size 40
                action Return(("move",destino))
    frame:
        xpos 90 ypos 20 padding (12,8) background marco_combate_don(220, 80)
        vbox:
            text MAPA_NOMBRE.get(nodo,nodo.replace("_"," ").capitalize()) size 22 color "#fff1ce"
            text ("Zona segura" if nodo in ASALTO_SEGUROS else "Ciudad bajo ataque") size 16 color "#e3b88b"
    frame:
        xpos 100 ypos 280 xsize 460 padding (18,14) background marco_combate_don(460, 250)
        vbox:
            spacing 8
            if bloqueado:
                text "Una criatura impide evacuar este lugar." color "#f2c4b2"
                textbutton ("Ayudar a Gorrak y al público" if nodo=="coliseo" else "Ayudar a Elyra y la defensa" if nodo=="muralla" and asalto.get("companeros",{}).get("elyra")=="separado" else "Abrir paso y rescatar a los atrapados") action Return(("rescatar",nodo))
            viewport:
                ymaximum 190 mousewheel True scrollbars "vertical"
                vbox:
                    for pid in asalto_personas_nodo(nodo):
                        textbutton ("Hablar: " + asalto_nombre(pid)) action Return(("evacuar",pid))
            if not bloqueado and not asalto_personas_nodo(nodo):
                text "Aquí ya no queda nadie esperando evacuación." size 17 color "#d4c8b6"
    hbox:
        xpos 120 ypos 640 spacing 20
        textbutton "Elegir equipo" action Return(("equipo",None))
        textbutton "Suministros" action Return(("suministros",None))
        textbutton "Pausa" action Show("asalto_pausa")

screen asalto_equipo(limite=2):
    modal True
    zorder 30
    default elegidos = []
    frame:
        align (.5,.5) xsize 600 padding (24,20)
        background marco_combate_don(600, 400)
        vbox:
            spacing 10
            text ("Elige %d compañero(s) para combatir" % limite) size 24
            if limite == 1:
                text "[player_name!q] y Gorrak van al frente. Los demás ayudan a evacuar." size 17
            for pid in asalto_aliados():
                textbutton (("✓ " if pid in elegidos else "") + pid.capitalize()):
                    sensitive (pid in elegidos or len(elegidos)<limite)
                    action (SetScreenVariable("elegidos",[p for p in elegidos if p!=pid]) if pid in elegidos else SetScreenVariable("elegidos",elegidos+[pid]))
            textbutton "Combatir con los elegidos" action Return(elegidos)
    key "game_menu" action Show("asalto_pausa")

screen asalto_suministros():
    modal True
    zorder 30
    frame:
        align (.5,.5) xsize 660 padding (24,20)
        background marco_combate_don(660, 400)
        vbox:
            spacing 8
            text "Suministros · el reloj sigue contando" size 24
            for pid in ["prota"]+asalto_aliados():
                $ datos,hm,mm = asegurar_recursos(pid)
                text ("%s · HP %d/%d · PM %d/%d" % (nombre_personaje(pid),datos["hp"],hm,datos["mp"],mm)) size 18
                hbox:
                    spacing 12
                    text ("Pociones: %d · Tónicos: %d" % (inventario.get("pocion",0),inventario.get("eter",0))) size 14
                    textbutton "Usar poción" action [Function(asalto_usar_suministro,"pocion",pid)]
                    textbutton "Usar tónico" action [Function(asalto_usar_suministro,"eter",pid)]
            textbutton "Volver" action Return()
    key "game_menu" action Show("asalto_pausa")

init 120 python:
    def asalto_usar_suministro(item,pid):
        renpy.notify(usar_item_fuera(item,pid))
        renpy.restart_interaction()

    # Fichas de los enemigos del asalto: misma fuente numérica que las escenas.
    for nodo,(nombre,elemento,sprite,lv,mhp) in ASALTO_GUARDIANES.items():
        eid = sprite if nodo!="muralla" else "asalto_grifo_avanzada"
        fila = fila_progresion("prota",lv)
        ENEMIGOS_DB[eid] = {"nombre":nombre,"zona":"ciudadela","job":"bestia","nivel":lv,"elemento":elemento,"arma":"impacto","jefe":True,"encuentro_aleatorio":False,"drops":[],"sprite":sprite,"hp":int(fila["hp"]*mhp),"mp":70,"atk":int((5+fila["fue"])*.95),"df":int((3+fila["def"])*.75),"agi":int(fila["agi"]*.9),"mag":int((5+fila["int"])*1.0),"mdef":int((3+fila["vol"])*.75),"afin":{e:"resiste" for e in ("fuego","agua","tierra","aire","luz","sombra")}}
        BESTIARIO_FLAVOR[eid] = "Bloqueó una ruta de evacuación durante el ataque a Ciudadela. Prepara un ataque fuerte sobre todo el grupo; conviene defenderse cuando lo anuncia."
    ENEMIGOS_DB["asalto_dragon"] = {"nombre":"Dragón de ceniza","zona":"ciudadela","job":"bestia","nivel":12,"elemento":"fuego","arma":"impacto","jefe":True,"encuentro_aleatorio":False,"drops":[],"sprite":"asalto_dragon","afin":{e:"resiste" for e in ("fuego","agua","tierra","aire","luz","sombra")}}
    BESTIARIO_FLAVOR["asalto_dragon"] = "Una criatura alada del camino exterior. Se retira al quedar gravemente herida; derrotarla no significa haberla matado."
    validar_catalogo(CATALOGO_ENEMIGOS)
    construir_bestiario()
