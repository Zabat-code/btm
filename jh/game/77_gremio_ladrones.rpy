# Historia autoral: diálogos de rescate, un rehén, tres días y banda pirata.
default ladrones_historia = {"version":1,"fase":"cerrada","rehen":None,"salieron":[],"plan":None,"limite":None,"entrada":False,"base":False,"oleadas":0,"piratas":False,"encuentros_mar":0,"ultimo_viaje":-1,"ultimo_nodo":None,"aviso":None,"premios":[],"grupo_antes":[]}

define ld_rey = Character("Rey de los ladrones", color="#dac79a")
define ld_vigia = Character("Vigilante de la cabaña", color="#cab99b")
define ld_cautivo = Character("Ladrón capturado", color="#c2baaa")
define ld_sabio = Character("Custodio del monasterio", color="#c0c8d1")
define ld_companero = Character("Compañero de viaje", color="#d4c7ac")
image ld_rey1 = "images/sprites/rey_ladrones-anime-v1.webp"
image ld_vigia1 = "images/enemigos/ladron-anime-v2.webp"
image ld_cautivo1 = "images/enemigos/ladron-anime-v2.webp"
image ld_sabio1 = "images/sprites/soldado1.webp"
image ld_companero1 = "images/sprites/civil_artesano-v2.webp"
image ld_rey_combate = "images/sprites/rey_ladrones-anime-v1.webp"

init 987 python:
    import copy as _ld_copy
    import functools as _ld_functools
    LD_NPCS = ("ld_rey","ld_vigia","ld_cautivo","ld_sabio","ld_companero")
    LD_NOMBRES = {"ld_rey":"Rey de los ladrones","ld_vigia":"Vigilante de la cabaña","ld_cautivo":"Ladrón capturado","ld_sabio":"Custodio del monasterio","ld_companero":"Compañero · Plan de rescate"}
    for _ld_pid in LD_NPCS:
        getattr(store,_ld_pid).callback = _ld_functools.partial(mostrar_interlocutor,_ld_pid)
        HORARIOS[_ld_pid] = ["mañana","tarde","noche"]
    NODOS["ladrones_guarida"] = {"bg":"bg_sotano_bram","npcs":["ld_rey","ld_cautivo"],"conexiones":{"norte":"costa_cabana"}}
    renpy.image("ld_ladron_anime", "images/enemigos/ladron-anime-v2.webp")
    renpy.image("bg_ladrones_dormitorio", Transform("images/bg/bg_ladrones_dormitorio-v1.webp", xysize=(1280,720)))
    BG_VARIANTES_NOCTURNAS["bg_ladrones_dormitorio"] = {"constante":True,"dia":"images/bg/bg_ladrones_dormitorio-v1.webp","existente":True}
    NODOS["ladrones_dormitorio"] = {"bg":"bg_ladrones_dormitorio","npcs":[],"conexiones":{"norte":"ladrones_guarida"}}
    NODOS["ladrones_guarida"]["conexiones"]["sur"] = "ladrones_dormitorio"
    MAPAS_CIUDADELA["sur"].update({"ladrones_guarida":(7,3),"ladrones_dormitorio":(7,4)})
    MAPA_NOMBRE["ladrones_dormitorio"] = "Dormitorio bajo la cabaña"
    MAPA_NOMBRE["ladrones_guarida"] = "Guarida bajo la cabaña"
    for _ld_nodo,_ld_npc in (("costa_cabana","ld_vigia"),("ciudadela_plaza","ld_companero"),("biblioteca","ld_sabio")):
        NODOS[_ld_nodo]["npcs"] = [_ld_npc] + NODOS[_ld_nodo].get("npcs",[])
    NODOS_POR_NPC.update(ld_rey="ladrones_guarida",ld_vigia="costa_cabana",ld_cautivo="ladrones_guarida",ld_sabio="biblioteca",ld_companero="ciudadela_plaza")
    ESTADOS["invisible"] = {"positivo":True,"turnos":3,"persistente":False}
    if ICONOS_ESTADOS.get("vuelo"):
        ICONOS_ESTADOS["invisible"]=ICONOS_ESTADOS["vuelo"]

    def ld_imagen_companero(st,at):
        candidatos=ld_estado().get("salieron",[])
        pid=next((p for p in candidatos if campana_disponible(p)),None)
        return renpy.displayable(imagen_interlocutor(pid) if pid else "images/sprites/civil_artesano-v2.webp"),.2
    renpy.image("ld_companero1",DynamicDisplayable(ld_imagen_companero))

    _ld_estado_predeterminado = {
        "version": 1,
        "fase": "cerrada",
        "rehen": None,
        "salieron": [],
        "plan": None,
        "limite": None,
        "entrada": False,
        "base": False,
        "oleadas": 0,
        "piratas": False,
        "encuentros_mar": 0,
        "ultimo_viaje": -1,
        "ultimo_nodo": None,
        "aviso": None,
        "premios": [],
        "grupo_antes": [],
    }

    def ld_estado():
        return getattr(store, "ladrones_historia", None) or _ld_estado_predeterminado

    def ld_reloj():
        return store.dia*3 + ("mañana","tarde","noche").index(store.bloque)

    def ld_ren_terminado():
        return store.fugitivo_estado in ("rescatado","delatado")

    def ld_pendiente():
        return ld_estado()["fase"] in ("trato","plan","rescatado","jefe")

    def ld_rehen(pid):
        return ld_pendiente() and ld_estado().get("rehen") == pid

    _ld_disponible_antes = campana_disponible
    def campana_disponible(pid,reclutado=True):
        return not ld_rehen(pid) and _ld_disponible_antes(pid,reclutado)

    _ld_historia_antes = companero_disponible_historia
    def companero_disponible_historia(pid):
        if "personaje_muerte_definitiva" in globals() and personaje_muerte_definitiva(pid):
            return False
        return not ld_rehen(pid) and _ld_historia_antes(pid)

    def ld_comitiva():
        # Dos activos y, si lo hay, un acompañante de reserva disponible.
        ids = list(dict.fromkeys(store.party_activa+store.party_reserva))
        return [p for p in ids if p in ARQUETIPOS and companero_disponible_historia(p)
            and campana_disponible(p) and not store.caidos.get(p)
            and asegurar_recursos(p)[0]["hp"]>0][:3]

    def ld_restaurar_rehen():
        pid = ld_estado().get("rehen")
        ld_estado()["rehen"] = None
        if pid and campana_vivo(pid) and companero_disponible_historia(pid) and _ld_disponible_antes(pid,False):
            if pid not in store.party_reserva: store.party_reserva.append(pid)
            if pid not in store.party_activa and len(store.party_activa)<MAX_PARTY_SIZE:
                store.party_activa.append(pid)
        return pid

    def ld_ajustar_equipo():
        pid=ld_estado().get("rehen")
        if pid and ld_rehen(pid):
            store.party_activa[:] = [p for p in store.party_activa if p!=pid]
            store.party_reserva[:] = [p for p in store.party_reserva if p!=pid]
    config.interact_callbacks.append(ld_ajustar_equipo)
    config.after_load_callbacks.append(ld_ajustar_equipo)
    _ld_progreso_antes=asegurar_estado_progreso
    def asegurar_estado_progreso():
        resultado=_ld_progreso_antes()
        ld_ajustar_equipo()
        return resultado

    _ld_activar_antes=activar_companero
    def activar_companero(pid):
        if ld_rehen(pid):
            renpy.notify("Ese compañero sigue retenido bajo la cabaña.")
            return False
        return _ld_activar_antes(pid)
    _ld_agregar_antes=agregar_companero
    def agregar_companero(pid):
        if ld_rehen(pid): return False
        return _ld_agregar_antes(pid)

    def ld_actualizar_objetivo():
        if not ld_pendiente(): return
        faltan=max(0,ld_estado()["limite"]-ld_reloj())
        fase=ld_estado()["fase"]; plan=ld_estado().get("plan")
        lugar="Habla con el compañero de viaje en Plaza Central para elegir el plan."
        if fase=="plan":
            lugar="Habla con el vigilante de la cabaña para rescatar al grupo." if plan in ("mira","wren","dorian") else "Habla con el custodio en la biblioteca; el rescate se resolverá en conversación."
        if fase=="rescatado": lugar="Regresa al vigilante de la cabaña para hacer el intercambio."
        if fase=="jefe": lugar="El rey bloquea la salida. Regresa al vigilante de la cabaña para enfrentarlo."
        mid="ladrones_secretos" if fase=="jefe" else "ladrones_rehen"
        progreso="El grupo está libre · El rey bloquea la salida." if fase=="jefe" else "Quedan %d franjas de las 9 acordadas."%faltan
        mision=store.diario_misiones_secundarias.get(mid,{})
        if mision.get("objetivo")!=lugar or mision.get("progreso")!=progreso:
            actualizar_mision(mid,objetivo=lugar,progreso=progreso)

    def ld_premio(mid,xp=0,oro=0):
        if mid in ld_estado()["premios"]: return False
        ld_estado()["premios"].append(mid)
        registrar_recompensa("La cabaña de los ladrones",experiencia=xp,oro=oro)
        return True

    def ld_partir(causa):
        if ld_estado()["fase"] in ("vencidos","partieron"): return False
        habia=ld_pendiente()
        ld_estado()["aviso_habia_rehen"]=bool(ld_estado().get("rehen"))
        ld_restaurar_rehen()
        ld_estado().update(fase="partieron",piratas=True,aviso=causa)
        store.flags["ladrones_piratas"] = True
        if habia:
            completar_mision("ladrones_rehen","La banda liberó al rehén y abandonó la cabaña." if causa=="asalto" else "El plazo terminó. La banda abandonó el trato, soltó al rehén y partió.")
            completar_mision("ladrones_secretos","La banda abandonó su guarida. Su barco permanece oculto y no podemos utilizarlo.")
        return True

    _ld_nombre_antes=nombre_personaje
    def nombre_personaje(pid):
        return LD_NOMBRES.get(pid) or _ld_nombre_antes(pid)

    _ld_lugar_antes=nodo_de_npc
    def nodo_de_npc(pid):
        if pid in LD_NPCS: return NODOS_POR_NPC[pid]
        return _ld_lugar_antes(pid)
    _ld_visible_antes=npc_visible
    def npc_visible(pid):
        if ld_rehen(pid): return False
        if pid in LD_NPCS:
            fase=ld_estado()["fase"]
            if pid=="ld_vigia" and ld_estado().get("plan") in ("mira","wren") and fase in ("plan","rescatado","jefe"): return False
            if pid=="ld_vigia": return ld_ren_terminado() and fase in ("trato","plan","rescatado","jefe","fuga") and not asalto_en_curso()
            if pid=="ld_rey": return fase=="jefe"
            if pid=="ld_companero": return fase in ("trato","plan")
            if pid=="ld_sabio": return fase=="plan" and ld_estado()["plan"] in ("elyra","sable","theron")
            if pid=="ld_cautivo": return fase in ("rescatado","vencidos") and ld_estado().get("rescato_ladron",False)
        return _ld_visible_antes(pid)

    _ld_acciones_antes=acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones=list(_ld_acciones_antes(nodo))
        if nodo in ("costa_cabana","ladrones_guarida","ladrones_dormitorio"):
            if ld_estado()["fase"]=="partieron" and not ld_estado()["base"]:
                acciones.append(("Revisar la cabaña abandonada","ladrones_revisar_casa"))
            elif ld_estado()["base"]:
                acciones.append(("Casa del grupo · Descansar o entrar","ladrones_base"))
        return acciones

    _ld_acceso_antes=nodo_destino_disponible
    def nodo_destino_disponible(origen,destino):
        if destino=="ladrones_dormitorio": return bool(ld_estado()["base"])
        if destino=="ladrones_guarida": return bool(ld_estado()["entrada"])
        return _ld_acceso_antes(origen,destino)

    def ld_avanzar():
        noche=store.bloque=="noche"
        avanzar_bloque()
        if noche and not campana_activa(): store.dia_ciudadela+=1

    def ld_guarda_normal(lv=None):
        e=crear_enemigo_db("ladron_muelle",lv or ld_estado().get("nivel",12))
        e.img="ld_ladron_anime"
        e.nombre="Ladrón de la cabaña"
        e.ai_profile="ld_normal";e.sin_recompensa=True;e.exp_recompensa=0
        return e

    def ld_formacion_rey():
        lv=ld_estado().get("nivel",12)
        rey=campana_enemigo("Rey de los ladrones",lv,"ld_rey_combate",1.0,"sombra","ld_rey")
        rey.hp_max *= 6;rey.hp=rey.hp_max
        rey.mult_dano_jefes = 2.0
        rey.sin_recompensa=True;rey.exp_recompensa=0;rey.evasion_bonus=.30;rey.arma="punzante"
        rey.afinidades_elementales={e:"resiste" if e=="sombra" else "normal" for e in ("fuego","agua","tierra","aire","luz","sombra")}
        enemigos=[rey]
        for i in range(2):
            e=ld_guarda_normal(lv)
            for campo in ("atk","df","agi","mag","mdef","sab","per","sue","nivel","mp","mp_max","evasion_bonus"):
                setattr(e,campo,getattr(rey,campo))
            e.agi = max(1, int(e.agi * 1.40))
            e.img="ld_rey_combate";e.nombre="Rey de los ladrones";e.ai_profile="ld_imitador"
            enemigos.append(e)
        return enemigos

    _ld_perfil_antes=perfil_enemigo_combate
    def perfil_enemigo_combate(i,b):
        enemigo=b.enemies[i]
        if enemigo.vivo and getattr(enemigo,"ai_profile",None) in ("ld_rey","ld_imitador"):
            # Mismo tamaño: la posición o el indicador es_jefe no delata al original.
            return Transform("ld_rey_combate",xysize=(190,340),fit="contain"),190,340
        return _ld_perfil_antes(i,b)

    _ld_dano_antes=calcular_dano
    def calcular_dano(atacante,defensor):
        if "invisible" not in getattr(defensor,"estados",{}): return _ld_dano_antes(atacante,defensor)
        copia=_ld_copy.copy(defensor)
        copia.evasion_bonus=min(.95,getattr(defensor,"evasion_bonus",0)*2)
        return _ld_dano_antes(atacante,copia)

    _ld_ia_antes=ejecutar_ia_enemigo
    def ejecutar_ia_enemigo(actor):
        perfil=getattr(actor,"ai_profile",None)
        if perfil not in ("ld_rey","ld_imitador","ld_normal"): return _ld_ia_antes(actor)
        vivos=heroes_vivos()
        if not vivos: return "La banda deja de atacar."
        actor.ai_turn=getattr(actor,"ai_turn",0)+1
        if perfil=="ld_rey" and actor.ai_turn%5==1:
            aplicar_estado_obj(actor,"invisible",3)
            return "El rey usa Invisibilidad: evasión x2 durante sus próximas tres acciones. Sigue siendo un objetivo visible."
        objetivo=renpy.random.choice(vivos)
        dano=calcular_dano(actor,objetivo)
        if dano<=0: return actor.nombre+" falla el golpe."
        real=objetivo.recibir_dano(dano,actor)
        estado=None
        if perfil=="ld_rey" and real>0 and renpy.random.random()<magia_probabilidad_proteger(objetivo,.5):
            estado=renpy.random.choice(("veneno","sangrado"))
            if not aplicar_estado_obj(objetivo,estado,3): estado=None
        return "%s ataca a %s: %d de daño%s."%(actor.nombre,objetivo.nombre,real," y "+estado if estado else "")

    _ld_recibir_antes=Combatiente.recibir_dano
    def _ld_recibir_dano(self,dano,atacante=None):
        vivo=self.vivo
        resultado=_ld_recibir_antes(self,dano,atacante)
        if vivo and not self.vivo and getattr(self,"ai_profile",None)=="ld_imitador":
            self.img="ld_ladron_anime";self.nombre="Ladrón disfrazado"
            self.ld_revelar=True;self.ld_revelado_hasta=renpy.display.core.get_time()+1.0
        return resultado
    Combatiente.recibir_dano=_ld_recibir_dano
    _ld_reaccion_antes=reaccion_activa
    def reaccion_activa(objetivo):
        return renpy.display.core.get_time()<getattr(objetivo,"ld_revelado_hasta",-100) or _ld_reaccion_antes(objetivo)

label ladrones_revelaciones:
    if combate_actual and any(getattr(e,"ld_revelar",False) for e in combate_actual.enemies):
        python:
            for e in combate_actual.enemies:
                if getattr(e,"ld_revelar",False):
                    e.ld_revelar=False
                    e.ld_revelado_hasta=renpy.display.core.get_time()+1.0
        $ renpy.pause(1.0,hard=True)
    return

label ladrones_eventos:
    $ ld_ajustar_equipo()
    if ladrones_historia["fase"]=="cerrada" and (flags.get("asalto_ciudadela_iniciado") or flags.get("demo_destigio_resuelto")):
        $ ld_partir("asalto")
    elif not flags.get("asalto_ciudadela_iniciado") and dia_ciudadela>=30:
        if ladrones_historia["fase"] not in ("vencidos","partieron"):
            $ ld_partir("asalto")
    elif ld_pendiente() and ladrones_historia.get("rehen") and ld_reloj()>=ladrones_historia["limite"]:
        $ ld_partir("plazo")
    if ladrones_historia.get("aviso"):
        if ladrones_historia["aviso"]=="asalto":
            "Las primeras alarmas llegan hasta la costa. Los ladrones dejan de vigilar a sus cautivos y se retiran hacia una cala oculta."
            if ladrones_historia.get("aviso_habia_rehen"):
                "El compañero retenido alcanza al grupo: lo soltaron al ver aparecer los monstruos."
            "La banda abandona la casa. Su barco no está a la vista."
        elif ladrones_historia["aviso"]=="plazo":
            "Se cumplieron los tres días. El compañero retenido vuelve con una nota: la banda lo dejó salir antes de partir."
            "No esperaron al intercambio. Tendremos que revisar la cabaña vacía."
        elif ladrones_historia["aviso"]=="robo":
            "Llegan noticias del monasterio: faltan las reservas de la ciudad. La banda partió durante la noche."
            "En la costa solo queda la cabaña; nadie encuentra su barco."
        $ agregar_diario("Los ladrones abandonaron la cabaña y partieron en un barco oculto. El grupo está libre; podemos revisar la casa, pero no usar su barco.")
        $ ladrones_historia["aviso"] = None
    if ladrones_historia["fase"]=="fuga" and ld_reloj()>=ladrones_historia["partida"]:
        $ ld_partir("robo")
    $ ld_actualizar_objetivo()
    if ladrones_historia["ultimo_nodo"] != current_node:
        $ ladrones_historia["ultimo_nodo"] = current_node
        if current_node=="costa_cabana" and ladrones_historia["fase"]=="cerrada":
            if not ld_ren_terminado():
                "Está cerrada y no parece que viva nadie. Será mejor regresar a revisar otro día."
            elif flags.get("asalto_ciudadela_iniciado"):
                $ ld_partir("asalto")
            elif len(ld_comitiva())<2:
                "Las ventanas están cerradas. Conviene volver con al menos dos compañeros antes de descansar aquí."
            else:
                call ladrones_captura
    return

label ladrones_asalto:
    if ladrones_historia["fase"] not in ("vencidos","partieron"):
        $ ld_partir("asalto")
        if ladrones_historia.get("aviso_habia_rehen"):
            "Al oír las alarmas, el rey ordena soltar al rehén. La banda huye hacia su barco oculto."
        $ ladrones_historia["aviso"] = None
    return

label ladrones_captura:
    $ _ld_comitiva=ld_comitiva()
    $ ladrones_historia["grupo_antes"]=list(party_activa)
    $ ladrones_historia["nivel"]=max(10,min(18,nivel+2))
    scene bg_costa_cabana
    p "El techo aguanta. Podemos descansar un momento."
    "Dejan las bolsas junto a la pared. La casa parece llevar mucho tiempo sin recibir visitas."
    python:
        for _pid in ["prota"]+_ld_comitiva:
            _datos,_hp,_mp=asegurar_recursos(_pid)
            if not store.caidos.get(_pid): _datos.update(hp=_hp,mp=_mp)
    "Una mano te sujeta antes de que puedas incorporarte. Te cubren la cabeza; bajo los pasos se abre un suelo que no habías visto."
    $ ld_avanzar()
    scene bg_sotano_bram
    "Al quitarte la bolsa, encuentras mesas, camas y sacos. Varias personas continúan cenando mientras otras vigilan al grupo."
    if "elyra" in _ld_comitiva:
        elyra "Tú me invitaste a comer en el puerto. ¿Ahora recibes así a las visitas?"
        ld_vigia "No sabíamos quiénes eran cuando entraron."
        elyra "Y ahora sí. Quita esa cuerda."
    if "sable" in _ld_comitiva:
        sable "Reconozco a dos. En el Coliseo no necesitaban bolsas para mirarme a la cara."
        ld_vigia "Aquí no hay árbitro."
    ld_rey "Dejen sitio. No quiero una bienvenida peor de lo necesario."
    p "Entonces suéltanos."
    ld_rey "A ti, sí. Y podrás llevarte compañía. Uno se queda hasta que vuelvas con un amigo nuestro. Lo tienen injustamente en el monasterio."
    p "¿Nos tomas prisioneros para pedir ayuda?"
    ld_rey "Necesito saber que volverás. Tú necesitas que todos salgan. Podemos acordarlo sin seguir apretando esas cuerdas."
    ld_rey "Los sabios guardan el dinero de la ciudad bajo sus libros. Dicen pensar por todos, pero cuando alguien pide su parte, cierran la puerta. Queremos devolverla a quienes no tienen nada."
    "Alguien protesta porque esa parte también debe pagar las comidas de la banda. El rey lo calla con una mirada y te acerca una silla."
    $ _return = False
    while _return not in _ld_comitiva:
        call screen campana_lista_opciones("Una persona queda como rehén · Elige quién",[(pid,nombre_personaje(pid)) for pid in _ld_comitiva])
    $ ladrones_historia["rehen"]=_return
    $ ladrones_historia["salieron"]=[pid for pid in _ld_comitiva if pid!=_return]
    $ ladrones_historia.update(fase="trato",limite=ld_reloj()+9)
    $ ld_ajustar_equipo()
    $ party_activa[:]=list(ladrones_historia["salieron"])[:MAX_PARTY_SIZE]
    ld_rey "Tres días. Traes a nuestro amigo, recuperas al tuyo. Coman algo antes de salir; no me sirve que se desplomen en el camino."
    "Vuelven a cubrirles la cabeza antes de conducirlos afuera. Conoces la casa, pero no dónde está la puerta."
    $ iniciar_mision("ladrones_rehen","Una persona se queda","La banda de la cabaña exige sacar a un ladrón del monasterio. Retiene a un compañero y da tres días.","Habla con el compañero de viaje en Plaza Central para elegir un plan.")
    $ iniciar_mision("ladrones_secretos","La casa y la promesa","El rey asegura que roba para los pobres. Debemos descubrir qué guarda su base y salir juntos.","Libera al grupo y averigua qué pretende la banda.")
    $ agregar_diario("La cabaña escondía una banda. Nos capturaron mientras descansábamos. Dejaron salir a [player_name!q] con compañía y retienen a "+nombre_personaje(ladrones_historia["rehen"])+". Tenemos tres días, nueve franjas, desde la liberación.")
    $ current_node="costa_cabana"
    return

label ladrones_conversacion(npc):
    if npc=="ld_companero":
        call ladrones_plan
        return
    if npc=="ld_sabio":
        call ladrones_monasterio
        return
    if npc=="ld_cautivo":
        ld_cautivo "Fui a reconocer las reservas, no a pedir ayuda a los sabios. El rey quiere mi información. No se queda a repartir el dinero: tiene un barco escondido."
        p "¿Y los pobres?"
        ld_cautivo "Ese cuento se lo contó a ustedes. A mí me prometió un lugar a bordo."
        return
    if npc=="ld_rey":
        call ladrones_jefe
        return
    if npc=="ld_vigia":
        if ladrones_historia["fase"]=="plan" and ladrones_historia["plan"] in ("mira","wren","dorian"):
            call ladrones_directo
            return
        if ladrones_historia["fase"]=="rescatado":
            call ladrones_intercambio
            return
        if ladrones_historia["fase"]=="jefe":
            call ladrones_jefe
            return
        if ladrones_historia["fase"]=="partieron":
            "El vigilante también se ha marchado. Una tabla levantada deja ver el mecanismo y la inscripción de una runa."
            p "Aquí estaba la entrada."
            $ ladrones_historia["entrada"]=True
            $ ladrones_historia["base"]=True
            $ flags["ladrones_base_conseguida"]=True
            $ current_node="ladrones_guarida"
            "Abajo quedan camas, una mesa y un almacén casi vacío. El barco sigue escondido y no está disponible para el grupo."
            $ agregar_diario("Encontramos el acceso en la cabaña abandonada por la banda. Podemos usarla como refugio; no tenemos su barco.")
            return
        if ladrones_historia["base"]:
            call ladrones_base
            return
        if ladrones_historia["fase"]=="fuga":
            ld_vigia "Todos salieron. Aprovechen eso. Esta noche cerramos la casa."
            return
        ld_vigia "El trato sigue en pie. Vuelvan con el amigo del rey o sigan con su plan."
        return
    return

label ladrones_plan:
    if ladrones_historia["fase"] not in ("trato","plan"):
        return
    if ladrones_historia["entrada"]:
        "Ya abrimos el paso. El grupo mantiene el plan elegido para terminar el rescate."
        return
    $ _ld_opciones=[(pid,nombre_personaje(pid)) for pid in ladrones_historia["salieron"] if campana_disponible(pid) and not caidos.get(pid)]
    if not _ld_opciones:
        "El compañero que salió contigo necesita recuperarse antes de ponerse en marcha."
        return
    $ _ld_plan=_ld_opciones[0][0]
    p "Estamos dentro de Ciudadela. Antes de volver, necesitamos elegir qué vamos a hacer."
    python:
        _ld_propuestas={"elyra":"Puedo conseguir una inspección. No una liberación: tú tendrás que sacarlo mientras hablo con los guardias.","sable":"Entramos al monasterio de noche, lo sacamos y nos vamos. Quien venga con nosotros vigila afuera.","theron":"Dejé notas allí. Si huele a humo, sacarán a quienes estén abajo. Necesito que alguien reconozca al prisionero entre los que salen.","wren":"No voy a llevarles otra persona. Buscaré el mecanismo en la casa; si encuentro la runa, la romperé.","mira":"Volvamos de noche. Alguien tiene que entrar en esa casa; quiero ver dónde pone los pies antes de seguirlo.","dorian":"Volvamos a la casa. Si no quieren mostrarnos la puerta, empezaré a quitar lo que la tapa. Habrá pelea, pero no dejaré a nadie ahí."}
        for _ld_pid,_ld_nombre in _ld_opciones:
            renpy.say(getattr(store,_ld_pid),_ld_propuestas[_ld_pid])
    if len(_ld_opciones)>1:
        call screen campana_lista_opciones("Elegir un plan · El otro compañero ayuda",_ld_opciones)
        if _return not in [pid for pid,n in _ld_opciones]:
            return
        $ _ld_plan=_return
    menu:
        "Seguir este plan":
            pass
        "Prepararnos antes":
            return
    $ ladrones_historia.update(fase="plan",plan=_ld_plan)
    if len(_ld_opciones)>1:
        "El otro compañero vigilará las salidas y ayudará a conducir al rescatado. No ejecutarán dos planes a la vez."
    if _ld_plan in ("mira","wren"):
        "Este rescate directo termina enfrentando al rey después de liberar al compañero. Prepara objetos y equipo antes de volver."
    elif _ld_plan=="dorian":
        "El plan de Dorian hará reaccionar a la banda: tres encuentros de tres ladrones y después el rey."
    $ ld_actualizar_objetivo()
    return

label ladrones_monasterio:
    if ladrones_historia["fase"]!="plan" or ladrones_historia["plan"] not in ("elyra","sable","theron") or not ld_ren_terminado():
        ld_sabio "La escalera inferior no está abierta a las visitas."
        return
    if not campana_disponible(ladrones_historia["plan"]) or caidos.get(ladrones_historia["plan"]):
        "El compañero del plan debe recuperarse antes de continuar."
        return
    ld_sabio "Los dirigentes del monasterio deliberan sobre asuntos de la ciudad. No puedes entrar a sus dependencias como si fueran una posada."
    menu:
        "Llevar adelante el plan de rescate":
            pass
        "Volver después":
            return
    if ladrones_historia["plan"]=="sable":
        "Esperan a la noche cerca de la biblioteca. Sable pide que el otro compañero, si los acompaña, vigile afuera."
        while bloque!="noche":
            $ ld_avanzar()
        call ladrones_eventos
        if not ld_pendiente():
            return
        scene bg_monasterio
        sable "Sin correr. Si nos oyen antes de llegar, no tendremos por dónde sacarlo."
        "[player_name!q] y Sable bajan durante el cambio de vigilancia. Sable mantiene ocupada la puerta mientras [player_name!q] libera al detenido."
    elif ladrones_historia["plan"]=="elyra":
        scene bg_monasterio
        elyra "Vengo con la inspección. Revisaremos también a quienes tienen abajo."
        ld_sabio "Inspeccionar no significa llevarse a un detenido."
        elyra "Por eso les pido que me acompañen. Quiero que me expliquen qué ocurrió aquí."
        "Mientras Elyra alarga las preguntas con los guardias que conoce, [player_name!q] aparta al prisionero del corredor y lo conduce a la salida."
    else:
        scene bg_monasterio
        theron "Dejé un cuaderno. No, el de las notas correctas. El otro pueden conservarlo."
        "En una habitación vacía prende un pequeño fuego. Cuando el humo llega al corredor, avisan para evacuar y apagarlo."
        ld_sabio "¡Saquen a quienes están abajo! ¡Nadie se queda en la escalera!"
        "[player_name!q] reconoce al detenido entre las personas que salen. Theron ayuda a apagar el fuego antes de reunirse con él fuera."
        theron "La evacuación funcionó. No voy a llamarla una buena forma de ordenar los cuadernos."
    ld_cautivo "¿Me llevan otra vez a una celda?"
    p "Alguien quiere que vuelvas. Primero sal de aquí."
    $ ld_avanzar()
    $ ladrones_historia.update(fase="rescatado",rescato_ladron=True)
    $ ld_actualizar_objetivo()
    $ agregar_diario("Sacamos al ladrón del monasterio mediante el plan de "+nombre_personaje(ladrones_historia["plan"])+". Falta volver a la cabaña para liberar al compañero.")
    return

label ladrones_directo:
    if ladrones_historia["fase"]!="plan":
        return
    $ _ld_plan=ladrones_historia["plan"]
    if not campana_disponible(_ld_plan) or caidos.get(_ld_plan):
        "El compañero del plan debe recuperarse antes de entrar."
        return
    menu:
        "Entrar y rescatar al compañero · Combate obligatorio":
            pass
        "Prepararnos antes":
            return
    scene bg_costa_cabana
    if ladrones_historia["entrada"]:
        "La entrada permanece abierta. Retoman el camino hasta donde consiguieron avanzar."
    elif _ld_plan=="mira":
        "Mira espera fuera de la casa hasta la noche. El otro compañero vigila el camino, si está con ella."
        while bloque!="noche":
            $ ld_avanzar()
        call ladrones_eventos
        if not ld_pendiente():
            return
        mira "Ahí. No empujó la pared: habló delante de esa marca. Espera a que termine."
        ld_vigia "La mesa tiene sitio."
        "Una parte del muro gira. Mira espera que los pasos se alejen y repite la clave antes de bajar con [player_name!q]."
    elif _ld_plan=="wren":
        wren "La pared no es lo que parece. El mecanismo está detrás de una alteración."
        "Wren sigue la resonancia hasta una runa. Su magia permite localizarla; luego rompe la marca y el cierre deja de responder."
        wren "Ya podemos pasar. Y ahora vamos a sacar a nuestro compañero."
    else:
        dorian "Puede estar detrás de cualquiera de esas tablas. Voy a quitarlas."
        "Arranca una estantería, golpea el panel de atrás y el suelo responde con un crujido. Una puerta que no había reconocido cae hacia dentro."
        dorian "Esa era."
        ld_vigia "¡Nos rompieron la entrada! ¡Bajen todos!"
    $ ladrones_historia["entrada"]=True
    $ current_node="ladrones_guarida"
    scene bg_sotano_bram
    if _ld_plan=="dorian":
        while ladrones_historia["oleadas"]<3:
            "Tres ladrones bloquean el siguiente tramo. No habrá descanso automático entre los encuentros; puedes usar tus objetos en combate."
            call iniciar_batalla([ld_guarda_normal() for i in range(3)],"bg_sotano_bram",nonlethal=True,derrota_narrativa="ladrones")
            if not _return:
                "Retroceden hasta la casa. Las patrullas que ya vencieron no vuelven a ocupar el paso."
                $ current_node="costa_cabana"
                return
            $ ladrones_historia["oleadas"]+=1
    "Encuentran al compañero retenido. [player_name!q] desata sus manos antes de mirar hacia la sala de las mesas."
    $ _ld_liberado=ld_restaurar_rehen()
    if _ld_liberado:
        $ renpy.say(getattr(store,_ld_liberado),"Sabía que volverían. Vamos a salir juntos.")
    "Junto a la mesa hay listas de las reservas del monasterio y un reparto con plazas de barco. No hay destinatarios pobres ni un plan para quedarse a gobernar."
    ld_rey "Esos papeles no cuentan toda la conversación."
    p "¿También iban a repartir los pasajes entre los pobres?"
    ld_rey "Nos llevamos años esperando una vida mejor. No voy a renunciar a ella porque ahora no te guste mi manera de conseguirla."
    $ ladrones_historia["fase"]="jefe"
    $ completar_mision("ladrones_rehen","Entramos directamente a la base y liberamos al compañero.")
    $ ld_premio("rescate",120)
    call ladrones_jefe
    return

label ladrones_intercambio:
    if ladrones_historia["fase"]!="rescatado":
        return
    scene bg_costa_cabana
    ld_cautivo "Antes de entregarme: no me quiere de vuelta porque seamos grandes amigos. Me mandó a estudiar las reservas. Yo sé qué puertas llevan al dinero."
    ld_cautivo "Tiene un barco escondido. Cuando robe, se irá con los que eligió. Lo de ayudar a los pobres era para ustedes."
    ld_vigia "El rey está esperando. Digan la clave y bajen: la mesa tiene sitio."
    $ ladrones_historia["entrada"]=True
    $ current_node="ladrones_guarida"
    scene bg_sotano_bram
    ld_rey "Mírate. Volviste. Cumplir una promesa todavía sirve para algo."
    "El vigilante desata al compañero retenido. [player_name!q] espera a que llegue a su lado antes de responder."
    $ _ld_liberado=ld_restaurar_rehen()
    $ completar_mision("ladrones_rehen","Rescatamos al ladrón y el rey liberó al compañero en el intercambio.")
    $ ld_premio("rescate",120)
    p "Nos contaron para qué era ese dinero."
    ld_rey "Podemos salir todos de esta sala sin discutir el futuro. Ya recuperaste lo que querías."
    menu:
        "Enfrentar al rey · Jefe difícil":
            $ ladrones_historia["fase"]="jefe"
            call ladrones_jefe
        "Salir con el grupo":
            $ ladrones_historia.update(fase="fuga",partida=ld_reloj()+3)
            $ current_node="costa_cabana"
            $ completar_mision("ladrones_secretos","El rey planea robar las reservas y marcharse. Elegimos salir con el grupo; revisaremos la casa después de su partida.")
            $ ld_premio("secretos",220)
            $ agregar_diario("El rey cumplió el intercambio, pero mintió sobre su causa. Dejamos la banda atrás. Si logra partir, tendremos que reconocer su barco cuando vuelva a cruzarse con nosotros.")
    return

label ladrones_jefe:
    if ladrones_historia["fase"]!="jefe":
        return
    $ ladrones_historia["entrada"]=True
    $ current_node="ladrones_guarida"
    scene bg_sotano_bram
    ld_rey "Los que comen conmigo saben cuándo quedarse. Tú puedes aprenderlo ahora, o seguir poniéndote delante de mi puerta."
    "Dos miembros se colocan a su lado. El mismo rostro aparece en los tres; las vidas de los imitadores siguen siendo las de ladrones normales."
    "Invisibilidad duplica la evasión del rey durante tres acciones suyas. Defender ayuda a resistir; sigue visible y puede recibir golpes. Su daga tiene un 50 por ciento de probabilidad de aplicar un estado; si lo hace, elige veneno o sangrado al 50/50."
    call iniciar_batalla(ld_formacion_rey(),"bg_sotano_bram",nonlethal=True,derrota_narrativa="ladrones")
    if not _return:
        "El grupo retrocede por la entrada abierta. El rey conserva la guarida; puedes volver preparado para terminar el enfrentamiento."
        $ current_node="costa_cabana"
        return
    ld_rey "Dejen las bolsas. Se acabó."
    "Los ladrones se apartan de la mesa. El rey reúne a quienes todavía lo siguen y abandona la costa a pie; no ejecutarán el golpe."
    $ ld_restaurar_rehen()
    $ ladrones_historia.update(fase="vencidos",base=True,piratas=False)
    $ flags["ladrones_base_conseguida"]=True
    $ completar_mision("ladrones_secretos","Descubrimos el engaño y vencimos al rey. La banda abandonó la casa antes de robar las reservas.")
    $ completar_mision("ladrones_rehen","El grupo salió libre de la base.")
    $ ld_premio("secretos",220,80)
    $ agregar_diario("La cabaña queda disponible para el grupo. Conocemos su entrada, pero no la cala donde se oculta el barco: no podemos utilizarlo.")
    return

label ladrones_base:
    if not ladrones_historia["base"]:
        return
    menu:
        "Descansar en nuestra casa una tanda":
            $ current_node="ladrones_dormitorio"
            scene bg_ladrones_dormitorio
            $ bloque="noche"
            call ladrones_noche_casa
            $ restaurar_grupo()
            $ dormir_una_tanda()
            if not campana_activa():
                $ dia_ciudadela+=1
            "La mesa ya no sirve para decidir quién queda encerrado. El grupo descansa en la casa."
        "Ampliar la casa con Bram" if not cabana_todas_mejoras():
            call cabana_ampliacion
        "Elegir una actividad":
            call cabana_actividades
        "Dormir en la habitación de los hombres" if flags.get("cabana_mejora_hombres") and bloque == "noche":
            call cabana_habitacion_hombres
        "Dormir en la habitación de las mujeres" if flags.get("cabana_mejora_mujeres") and bloque == "noche":
            call cabana_habitacion_mujeres
        "Visitar el dormitorio":
            $ current_node="ladrones_dormitorio"
        "Visitar la sala de la base":
            $ current_node="ladrones_guarida"
        "Reunir al grupo después del final" if final_estado.get("terminado") and not flags.get("reunion_base_ladrones"):
            call ladrones_reunion_epilogo
        "Despedirse":
            return
    return

label ladrones_piratas:
    if ladrones_historia["fase"]=="cerrada" and (flags.get("asalto_ciudadela_iniciado") or flags.get("demo_destigio_resuelto")):
        $ ld_partir("asalto")
    if not ladrones_historia["piratas"] or ladrones_historia["encuentros_mar"]>=3:
        return True
    if barco_estado.get("viajes",0)<=ladrones_historia["ultimo_viaje"]:
        return True
    $ ladrones_historia["ultimo_viaje"]=barco_estado.get("viajes",0)
    scene bg_barco_proa
    if ladrones_historia["encuentros_mar"]==0:
        "Un barco sale de una cala y cruza la ruta. Desde su cubierta alguien exige una parte de la carga."
        ld_rey "Nos encontraremos menos cansados si empiezan por bajar las armas."
        if ladrones_historia.get("grupo_antes"):
            p "La hospitalidad de la cabaña ahora viene con velas."
        else:
            maese_ferro "Nos quieren cobrar por pasar. No pienso pagarles por aprender a navegar."
        ld_rey "No necesito que te guste mi bandera. Solo lo que vale tu carga."
    elif ladrones_historia["encuentros_mar"]==1:
        ld_rey "Otro viaje. Me alegra que todavía les vaya bien."
        maese_ferro "Nos va mejor cuando no tenemos que pagarte por pasar."
    else:
        ld_rey "No seguiré persiguiendo un barco que siempre vuelve a plantarme cara. Esta vez terminamos la cuenta."
    menu:
        "Repeler el abordaje":
            pass
        "Maniobrar y continuar el viaje":
            maese_ferro "Sujetemos el rumbo. No pienso regalarles la cubierta."
            "El barco del grupo alcanza el paso abierto. La banda no consigue abordarlo."
            $ ladrones_historia["encuentros_mar"]+=1
            if ladrones_historia["encuentros_mar"]>=3:
                $ ladrones_historia["piratas"]=False
                $ flags["ladrones_piratas"]=False
                "Ferro reconoce sus maniobras. La banda deja de perseguir esta ruta."
            return True
    if ladrones_historia["encuentros_mar"]<2:
        call iniciar_batalla([ld_guarda_normal(max(20,nivel)) for i in range(3)],"bg_barco_combate",nonlethal=True,derrota_narrativa="ladrones")
    else:
        $ ladrones_historia["nivel"]=max(20,min(40,nivel))
        call iniciar_batalla(ld_formacion_rey(),"bg_barco_combate",nonlethal=True,derrota_narrativa="ladrones")
    if not _return:
        "Ferro separa los barcos. El grupo vuelve al puerto de salida para recuperarse."
        return False
    $ ladrones_historia["encuentros_mar"]+=1
    $ ld_premio("piratas_%d"%ladrones_historia["encuentros_mar"],160,25)
    if ladrones_historia["encuentros_mar"]>=3:
        $ ladrones_historia["piratas"]=False
        $ flags["ladrones_piratas"]=False
        "La banda abandona esta ruta. Su barco se aleja sin que nadie del grupo suba a ocuparlo."
    return True

label ladrones_reunion_epilogo:
    if not ladrones_historia["base"] or flags.get("reunion_base_ladrones"):
        return
    scene bg_costa_cabana
    "Tiempo después, la reunión es en la casa que el grupo consiguió junto al barranco. La puerta permanece abierta para quienes vuelven."
    scene bg_sotano_bram
    "Apartan los sacos de la mesa y ponen platos. Los que están vivos y pudieron regresar tienen sitio; recuerdan a quienes ya no pueden hacerlo."
    if campana_disponible("theron"):
        if campana_disponible("dorian"):
            theron "Esta vez cocino yo. Alguien debería vigilar a Dorian cuando encuentre las papas."
        else:
            theron "Esta vez cocino yo. Traje una receta, y pienso respetarla al menos hasta probar la primera cucharada."
    if campana_disponible("dorian"):
        dorian "Hoy no rompo ninguna puerta."
    if campana_disponible("mira"):
        mira "Si necesitan descansar, ya saben dónde está la llave."
    if campana_disponible("wren"):
        wren "Y dónde dejar las bolsas sin que nadie se las lleve."
    if campana_disponible("elyra"):
        elyra "Me gusta más esta bienvenida."
    if campana_disponible("sable"):
        sable "La próxima pelea, en el Coliseo. Aquí se cena."
    $ flags["reunion_base_ladrones"]=True
    $ agregar_diario("Epílogo: nos reunimos en la casa del barranco que conseguimos. El barco de los ladrones nunca fue nuestro.")
    return

label ladrones_revisar_casa:
    if ladrones_historia["fase"]!="partieron" or ladrones_historia["base"]:
        return
    call ladrones_conversacion("ld_vigia")
    return


label ladrones_noche_casa:
    # Una escena nueva por descanso; sin hablar por compañeros ausentes.
    if flags.get("ladrones_noche_dia") == dia:
        return
    $ flags["ladrones_noche_dia"] = dia
    if campana_disponible("mira") and asegurar_recursos("mira")[0]["hp"]>0 and not flags.get("ladrones_noche_mira"):
        $ flags["ladrones_noche_mira"] = True
        mira "Dejé las vendas junto a la lámpara. Aquí podemos encontrarlas sin despertar a todos."
        p "¿Vas a dormir con la luz encendida?"
        mira "Esta noche sí. Ya tuvimos suficiente oscuridad en esta casa."
        p "Entonces dejo la lámpara pequeña. Descansa."
    elif campana_disponible("dorian") and asegurar_recursos("dorian")[0]["hp"]>0 and not flags.get("ladrones_noche_dorian"):
        $ flags["ladrones_noche_dorian"] = True
        "Dorian prueba el catre. La madera protesta antes de que termine de sentarse."
        dorian "Si se rompe, diré que era una trampa de los ladrones."
        p "Había seis camas. Elegiste la que tiene una pata atada con cuerda."
        dorian "Me pareció una cama con experiencia."
        "Cambia de catre con mucho cuidado. Esta vez nadie oye una segunda protesta."
    elif campana_disponible("wren") and asegurar_recursos("wren")[0]["hp"]>0 and not flags.get("ladrones_noche_wren"):
        $ flags["ladrones_noche_wren"] = True
        wren "Aparté los frascos del suelo. Prefiero que el primer ruido de la mañana sea alguien bostezando."
        p "¿Y no alguien pisando tu mochila?"
        wren "Eso también. La mochila tiene más paciencia que yo."
    elif not flags.get("ladrones_noche_casa_tranquila"):
        $ flags["ladrones_noche_casa_tranquila"] = True
        "[player_name!q] revisa el pestillo y baja la llama de las lámparas. El cuarto conserva una luz suave. Por una vez, nadie tiene que hacer guardia frente a una celda."
    return
