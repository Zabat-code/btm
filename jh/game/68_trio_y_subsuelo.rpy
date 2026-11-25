# Historias autorales del trío. Nombres/ubicación del sacerdote: propuestas revisables.
init 870 python:
    from copy import deepcopy as _trio_copiar
    from historias_ciudades import decidir_expedicion, nodo_trio_fael, objetivos_trio
    TRIO_JOVENES = ("arven_rovena","ilis_rovena","fael_wyndmere")

    def trio_estado():
        return store.historias_postdemo_estado.get("trio",{})

    def trio_actualizar(**valores):
        nuevo = _trio_copiar(store.historias_postdemo_estado)
        nuevo["trio"].update(valores)
        store.historias_postdemo_estado = nuevo
        trio_sincronizar_diario()

    def trio_sincronizar_diario():
        # Derived journal hints: no rewards, scene advancement or repeated notices.
        if not campana_activa():
            return
        asegurar_estado_progreso()
        diario = _trio_copiar(store.diario_misiones_secundarias)
        for mid, guia in objetivos_trio(trio_estado()).items():
            if mid not in diario:
                diario[mid] = dict(guia, estado="activa")
            elif diario[mid].get("estado") == "activa":
                diario[mid].update(objetivo=guia["objetivo"], progreso=guia["progreso"])
        if diario != store.diario_misiones_secundarias:
            store.diario_misiones_secundarias = diario

    config.after_load_callbacks.append(trio_sincronizar_diario)

    def trio_arcos_completos():
        t = trio_estado()
        return t.get("arven_sesiones",0)>=3 and t.get("ilis_paso",0)>=4 and t.get("fael_paso",0)>=4

    def trio_lugar(pid):
        fase = trio_estado().get("fase","conocidos")
        if fase == "regresaron" and not trio_estado().get("fiesta_vista"):
            return "taberna_marta"
        if fase in ("formados","duelo","regresaron"):
            return "gremio"
        if fase in ("expedicion","desaparecidos","encuentro_zombi","cerrado"):
            return None
        return PERSONAJES_POSTDEMO[pid]["nodo"]

    for _nid in ("gremio", "coliseo", "taberna_marta"):
        NODOS[_nid]["npcs"] = list(dict.fromkeys(NODOS[_nid]["npcs"] + list(TRIO_JOVENES)))

    _trio_lugar_anterior = nodo_de_npc
    def nodo_de_npc(npc):
        if campana_activa() and npc in TRIO_JOVENES: return trio_lugar(npc)
        return _trio_lugar_anterior(npc)

    _trio_visible_anterior = npc_visible
    def npc_visible(npc):
        if npc in TRIO_JOVENES and campana_activa():
            return trio_lugar(npc) is not None and campana_vivo(npc)
        return _trio_visible_anterior(npc)

    _trio_acciones_anteriores = acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones = list(_trio_acciones_anteriores(nodo))
        if not campana_activa(): return acciones
        t=trio_estado(); fase=t.get("fase","conocidos")
        if fase=="conocidos":
            if nodo=="rov_camino" and t.get("arven_sesiones",0)<3:
                acciones.append(("Índigo · Entrenar para volver en pie","trio_arven"))
            if nodo=="rov_boticaria" and t.get("ilis_paso",0)<4:
                acciones.append(("Clivia · El agua que no cura","trio_ilis"))
            if nodo == nodo_trio_fael(t):
                acciones.append(("Bautista · Volver acompañado","trio_fael"))
            if nodo=="templo_refugio" and trio_arcos_completos():
                acciones.append(("Tres jóvenes · Un equipo para ayudar","trio_formacion"))
        if nodo=="coliseo" and fase in ("formados","duelo","regresaron"):
            acciones.append(("Índigo, Clivia y Bautista · Duelo amistoso","trio_duelo"))
        if nodo=="gremio":
            if fase == "duelo":
                acciones.append(("El encargo del dragón · Hablar con el equipo","trio_expedicion"))
            elif fase=="expedicion":
                acciones.append(("Irene · Noticias de la expedición","trio_noticias"))
            elif fase=="encuentro_zombi":
                acciones.append(("Irene · Entregar las pertenencias","trio_despedida"))
        if nodo=="taberna_marta" and fase=="regresaron" and not t.get("fiesta_vista"):
            acciones.append(("Los tres regresaron · Celebrar","trio_fiesta"))
        if nodo=="subsuelo_tramo_5":
            if fase=="desaparecidos":
                acciones.append(("Buscar al equipo desaparecido","trio_hallazgo"))
            elif not store.flags.get("dragon_subsuelo_derrotado") and fase!="expedicion":
                acciones.append(("Dragón de la Falla · Preparar el enfrentamiento","subsuelo_dragon_falla"))
        return acciones

    # La extensión de fauna se activa tras la demo, conservando 1–4 naturales,
    # la cámara 5 y los tramos 6–7 mineros y su bloqueo hasta abrir el paso.
    _trio_prob_anterior = probabilidad_encuentro_nodo
    def probabilidad_encuentro_nodo(nodo):
        if campana_activa() and nodo in ("subsuelo_tramo_1","subsuelo_tramo_2","subsuelo_tramo_3","subsuelo_tramo_4"):
            return .23
        return _trio_prob_anterior(nodo)

    _trio_zona_anterior = zona_encuentro_actual
    def zona_encuentro_actual():
        if campana_activa() and store.current_node.startswith("subsuelo_tramo_"):
            return "subsuelo_postdemo"
        return _trio_zona_anterior()

    _trio_fondo_anterior = fondo_encuentro_actual
    def fondo_encuentro_actual():
        if campana_activa() and store.current_node.startswith("subsuelo_tramo_"):
            return NODOS[store.current_node]["bg"]
        return _trio_fondo_anterior()

    _trio_encuentro_anterior = generar_encuentro_zona
    def generar_encuentro_zona(zona):
        if zona=="subsuelo_postdemo":
            numero=int(store.current_node.rsplit("_",1)[1])
            ids={1:("armadillo_ocre",),2:("geko_fosil",),3:("arana_pedernal",),4:("escarabajo_cuarzo","salamandra_basalto")}.get(numero,())
            return [crear_enemigo_db(eid) for eid in ids]
        return _trio_encuentro_anterior(zona)

    def trio_combatientes(zombis=False):
        nivel=24
        nombres=tuple(PERSONAJES_POSTDEMO[pid]["nombre"] for pid in TRIO_JOVENES)
        roles=("ladron","mago","curandero")
        resultado=[]
        for pid,nombre,rol in zip(TRIO_JOVENES,nombres,roles):
            imagen = pid + ("_zombi1" if zombis else "1")
            e=campana_enemigo(nombre+" · cuerpo poseído" if zombis else nombre,nivel,imagen,.68,
                "agua" if rol=="mago" else None)
            e.ai_profile="trio_"+rol
            e.trio_zombi=zombis
            e.sin_recompensa=True
            e.exp_recompensa=0
            e.mp=24;e.mp_max=24; e.hp_max=max(30,e.hp_max);e.hp=e.hp_max
            if zombis:
                e.atk=max(1,int(e.atk*.65));e.mag=max(1,int(e.mag*.65))
            resultado.append(e)
        return resultado

    _trio_ia_anterior=ejecutar_ia_enemigo

    def trio_golpe(actor, objetivo, dano, magico=False):
        # Drenar solamente recursos realmente perdidos: sin sobrepasar máximos,
        # ni ganar recursos al fallar, al absorber o contra un objetivo vacío.
        antes_hp = objetivo.hp
        real = objetivo.recibir_dano(dano, actor) if dano > 0 else 0
        perdido = max(0, antes_hp - objetivo.hp)
        drenado = 0
        if getattr(actor,"trio_zombi",False) and perdido:
            if magico:
                drenado = min(objetivo.mp, perdido)
                objetivo.mp -= drenado
                actor.mp = min(actor.mp_max, actor.mp + drenado)
            else:
                drenado = actor.curar(perdido)
        sufijo = " Drena %d %s." % (drenado, "PM" if magico else "PV") if drenado else ""
        return real, sufijo

    def ejecutar_ia_enemigo(actor):
        perfil=getattr(actor,"ai_profile","") or ""
        if perfil in ("dragon_falla", "dragon_falla_revancha"):
            vivos=heroes_vivos()
            if not vivos: return "El dragón golpea la roca vacía."
            actor.ai_turn=getattr(actor,"ai_turn",0)+1
            revancha = getattr(actor, "dragon_revancha", False) or perfil == "dragon_falla_revancha"
            if getattr(actor,"cargando_ataque",False):
                actor.cargando_ataque=False
                objetivo=min(vivos,key=lambda h:h.hp)
                dano=max(1,int(calcular_dano(actor,objetivo)*1.45));objetivo.recibir_dano(dano, actor)
                return "El Dragón de la Falla descarga su acometida contra %s por %d." % (objetivo.nombre,dano)
            if revancha and actor.ai_turn % 4 == 0 and actor.usar_mp(6):
                total = 0
                for h in list(vivos):
                    d = max(1, int(actor.mag * 0.95 - h.mdef * 0.25))
                    h.recibir_dano(d, actor)
                    aplicar_estado_obj(h, "quemadura", 2)
                    total += d
                return "El Dragón de la Falla exhala una llamarada en área (%d daño total)." % total
            if actor.ai_turn%3==0:
                actor.cargando_ataque=True
                return "El dragón apoya las garras y baja la cabeza. Prepara una acometida; defender permite resistirla."
            if revancha and len(vivos) >= 2:
                objetivos = renpy.random.sample(vivos, 2)
                partes = []
                for obj in objetivos:
                    dano = calcular_dano(actor, obj)
                    real = obj.recibir_dano(dano, actor)
                    partes.append("%s (%d)" % (obj.nombre, real))
                return "El Dragón de la Falla azota con sus garras a %s." % " y ".join(partes)
            objetivo=renpy.random.choice(vivos);dano=calcular_dano(actor,objetivo);objetivo.recibir_dano(dano, actor)
            return "El dragón golpea a %s por %d." % (objetivo.nombre,dano)
        if not perfil.startswith("trio_"): return _trio_ia_anterior(actor)
        vivos=heroes_vivos()
        if not vivos: return "El equipo interrumpe la maniobra."
        actor.ai_turn=getattr(actor,"ai_turn",0)+1
        aliados=[e for e in store.combate_actual.enemies if e.vivo]
        if perfil=="trio_curandero":
            herido=min(aliados,key=lambda e:e.hp/e.hp_max)
            if herido.hp<herido.hp_max*.65 and actor.mp>=6:
                actor.mp-=6;herido.curar(max(8,int(herido.hp_max*.16)))
                return "Bautista asiste a %s. Sus suministros son limitados." % herido.nombre
            maga=next((e for e in aliados if e.ai_profile=="trio_mago"),None)
            if maga and getattr(maga,"cargando_ataque",False) and actor.mp>=4:
                actor.mp-=4;maga.defendiendo=True
                return "Bautista protege la preparación de Clivia. Se puede cambiar de objetivo."
        if perfil=="trio_mago":
            if actor.mp<6 or "silencio" in actor.estados:
                actor.cargando_ataque=False
            if actor.mp>=6 and "silencio" not in actor.estados and not getattr(actor,"cargando_ataque",False):
                actor.cargando_ataque=True
                return "Clivia concentra hielo. El siguiente turno puede defenderse o interrumpirse."
            if getattr(actor,"cargando_ataque",False):
                actor.cargando_ataque=False;actor.usar_mp(6)
                objetivo=renpy.random.choice(vivos)
                dano=max(1,int(actor.mag*.85-objetivo.mdef*.3))
                afin = afinidad_elemental_obj(objetivo,"agua")
                if afin == "absorbe":
                    objetivo.curar(dano)
                    return "El hielo de Clivia es absorbido por %s; no drena PM." % objetivo.nombre
                if afin == "nulo":
                    return "El hielo de Clivia no afecta a %s; no drena PM." % objetivo.nombre
                dano,drenaje=trio_golpe(actor,objetivo,dano,magico=True)
                if dano and "congelado" not in objetivo.estados and renpy.random.random()<.2:
                    aplicar_estado_obj(objetivo,"congelado",1)
                return "Clivia dirige el hielo a %s por %d.%s El efecto de congelación es breve." % (objetivo.nombre,dano,drenaje)
        objetivo=min(vivos,key=lambda h:h.hp)
        dano=calcular_dano(actor,objetivo)
        if perfil=="trio_ladron" and actor.ai_turn%3==0:
            dano=max(0,int(dano*1.3))
            mensaje="Índigo aprovecha una abertura contra %s por %d."
        else: mensaje=actor.nombre+" ataca a %s por %d."
        dano,drenaje=trio_golpe(actor,objetivo,dano)
        return (mensaje % (objetivo.nombre,dano)) + drenaje

label trio_arven:
    $ _trio_sesion=trio_estado().get("arven_sesiones",0)
    if _trio_sesion>=3:
        arven_rovena "Ya tengo trabajo acompañando suministros. Todavía practico cómo volver, no solo cómo llegar primero."
        return
    if _trio_sesion==0:
        "Índigo intenta un giro veloz, termina junto al banco y finge que era su punto de llegada."
        arven_rovena "Quiero dejar de robar. Sé llegar a una bolsa antes que otra mano; no sé defenderme cuando me alcanzan."
        p "Podemos practicar sin herirnos. Cada sesión ocupa una tanda."
    elif _trio_sesion==1:
        arven_rovena "Hoy me cubro. Si digo que tengo una idea espectacular, recuérdame por qué vine."
    else:
        arven_rovena "Quiero esperar mi oportunidad. No quiero volver a confundir moverme mucho con salir en pie."
    menu:
        "Practicar · Una tanda, sin muertes ni consumo de suministros":
            pass
        "Volver después":
            return
    $ _trio_recursos=_trio_copiar((recursos_party,caidos,estados_party,inventario))
    $ _trio_arven=campana_enemigo("Índigo · práctica",15+_trio_sesion,"arven_rovena1",.55,None)
    $ _trio_arven.sin_recompensa=True
    $ _trio_arven.exp_recompensa=0
    $ _trio_arven.df=int(_trio_arven.df*(1+_trio_sesion*.2))
    call iniciar_batalla([_trio_arven],NODOS[current_node]["bg"],nonlethal=True)
    $ _trio_ganada=_return
    $ recursos_party,caidos,estados_party,inventario=_trio_recursos
    if campana_disponible("sable"):
        sable "El suelo no te pregunta lo rápido que eres. Aprende a cubrirte antes de demostrar otra cosa."
    elif campana_disponible("dorian"):
        dorian "Prueba a esperar el movimiento. Te juro que el banco no va a escapar."
    if _trio_sesion==0:
        arven_rovena "No siempre puedo terminar antes de recibir un golpe. Lo vi, aunque quisiera correr otra vez."
    elif _trio_sesion==1:
        arven_rovena "Me cubrí hasta impacientarme. La parte de después no voy a fingir que salió bien."
    else:
        arven_rovena "Esta vez llegué al final de pie. Bueno... casi. Buscaré trabajo de escolta de suministros."
    $ trio_actualizar(arven_sesiones=_trio_sesion+1)
    $ avanzar_bloque()
    if _trio_sesion==0:
        $ iniciar_mision("trio_arven","Rápido no significa invencible","Índigo quiere dejar el hurto y aprender a protegerse.","Practica con Índigo en el camino exterior de Rovena.","1/3 sesiones")
    elif _trio_sesion==2:
        $ completar_mision("trio_arven","Índigo eligió usar su agilidad como escolta de suministros.")
    else:
        $ actualizar_mision("trio_arven",progreso="2/3 sesiones")
    return

label trio_ilis:
    $ _trio_paso=trio_estado().get("ilis_paso",0)
    if _trio_paso==0:
        "Clivia cubre un cuenco congelado cuando oye pasos. No hay pacientes en la mesa."
        ilis_rovena "Mis padres quieren que sea sanadora. Cada vez que lo intento sigue saliendo hielo."
        p "¿Qué te gusta hacer con tu don?"
        ilis_rovena "Formarlo sin que se rompa. Nunca pensé que eso pudiera ser una respuesta."
        $ iniciar_mision("trio_ilis","El agua que no cura","Clivia necesita reconocer su capacidad y hablar por sí misma.","Vuelve a conversar con Clivia en la boticaria de Rovena.")
    elif _trio_paso==1:
        "Clivia dirige el hielo hacia un blanco vacío y conserva una forma fina entre los dedos."
        ilis_rovena "Esto sí lo entiendo. No quiero probar otra cura sobre alguien para demostrar que lo intento."
        if campana_disponible("wren"):
            wren "Una capacidad no te obliga a ejercer otra. Atender a alguien exige saber lo que estás haciendo."
        elif campana_disponible("mira"):
            mira "Puedes querer algo que no sea lo que esperaban. Decirlo cuesta; hacerlo a escondidas también."
    elif _trio_paso==2:
        ilis_rovena "Les pediré practicar mi especialidad. No que me llamen sanadora mientras esperan que cambie."
        menu:
            "Acompañarla y dejar que empiece":
                p "Estaré aquí. La primera frase puede ser tuya."
            "Abrir la conversación y darle la palabra":
                p "Clivia quiere explicar algo. Prefiero que lo escuchen de ella."
        "Sus padres la escuchan junto al puesto de atención. Preguntan por su futuro antes de comprender su elección."
        ilis_rovena "No voy a curar por insistir en llamarlo así. Quiero aprender a usar lo que hago bien."
    elif _trio_paso==3:
        "Acuerdan un lugar seguro para practicar y un aprendizaje que no incluya pacientes. La respuesta aún es torpe; Clivia ya no guarda el cuenco al oír pasos."
        ilis_rovena "Puedo seguir siendo tímida. El hielo no necesita que cambie mi voz para funcionar."
        $ completar_mision("trio_ilis","Clivia habló con su familia y practica abiertamente su don de Agua mediante hielo.")
    else:
        return
    $ trio_actualizar(ilis_paso=_trio_paso+1)
    return

label trio_fael:
    $ _trio_paso=trio_estado().get("fael_paso",0)
    if (_trio_paso==1 and current_node!="wyn_templo") or (_trio_paso!=1 and current_node!="wyn_taberna"):
        "Bautista está en la taberna; su maestro Anselmo está en el templo local. El diario indica a quién toca visitar."
        return
    if _trio_paso==0:
        fael_wyndmere "Si gano esta apuesta, vuelvo mañana. Si no gano, también. Tengo preparada esa parte."
        p "No necesitas contarme lo que pasó para decidir un primer paso."
        fael_wyndmere "Pensaba que volver significaba explicarlo todo. No sé hacerlo. Habla con Anselmo si quieres."
        $ iniciar_mision("trio_fael","Volver no significa estar bien","Bautista se alejó de su formación después de un cautiverio sectario.","Habla con Anselmo en el templo local de Wyndmere.")
    elif _trio_paso==1:
        vec_wyn_halen "Antes preparaba material y acompañaba a quien temía esperar. No le pido que sea el de antes."
        p "¿Tiene que explicar su cautiverio para volver?"
        vec_wyn_halen "No. Quiero que sepa que puede volver, incluso si hoy solo ordenamos una mesa."
        $ actualizar_mision("trio_fael",objetivo="Vuelve con Bautista en la taberna de Wyndmere.")
    elif _trio_paso==2:
        "Bautista deja la bebida y escucha antes de responder. Nadie le pide relatar su cautiverio."
        fael_wyndmere "Podría preparar material. Si me bloqueo, quiero poder decirlo sin que todo se acabe."
        menu:
            "Dividir la tarea en pasos pequeños":
                p "Primero una caja. Después decides si sigues."
            "Acompañarlo y darle tiempo cuando lo necesite":
                p "Podemos esperar antes del siguiente paso. No tienes que fingir que ya estás bien."
        "Con Anselmo cerca, Bautista termina una tarea sencilla. Al quedarse inmóvil un momento, pide una pausa y luego continúa."
    elif _trio_paso==3:
        fael_wyndmere "Hoy volví. Mañana puedo necesitar que alguien vuelva conmigo."
        p "Puedes pedirlo."
        fael_wyndmere "Eso quiero aprender a hacer antes de prometer que ya no tengo miedo."
        $ completar_mision("trio_fael","Bautista retomó tareas con Anselmo y acepta ayuda. Su miedo no quedó borrado por una conversación.")
    else:
        return
    $ trio_actualizar(fael_paso=_trio_paso+1)
    return

label trio_formacion:
    if not trio_arcos_completos() or trio_estado().get("fase","conocidos")!="conocidos":
        return
    scene bg_templo_refugio
    "Índigo termina un traslado sin abandonar a quien lleva consigo. Clivia prepara material frío bajo supervisión. Bautista ordena una mesa y pide relevo antes de agotarse."
    arven_rovena "Nos conocimos haciendo viajes de ayuda. Yo llevaba cosas; Clivia me dijo qué no debía sacudir."
    ilis_rovena "Bautista pidió que paráramos cuando faltó una persona para recibirlas."
    fael_wyndmere "Me costó pedirlo. Por eso me gustaría volver a trabajar con ustedes."
    p "¿Van a seguir juntos?"
    arven_rovena "Queremos probar. Y enseñarte que esta vez sabemos cubrirnos."
    "Acuerdan encontrarse en el gremio y proponen un duelo amistoso en el Coliseo. Ninguno exige ganarlo para seguir ayudando."
    $ trio_actualizar(fase="formados")
    $ completar_mision("trio_reencuentro","Los tres se conocieron colaborando en Ciudadela y decidieron formar equipo.") if "trio_reencuentro" in diario_misiones_secundarias else None
    $ agregar_diario("Índigo, Clivia y Bautista formaron equipo ayudando en Ciudadela. Podemos encontrarlos en el gremio y aceptar su duelo en el Coliseo.")
    return

label trio_duelo:
    menu:
        "Duelo de equipo · Sin muertes ni consumo de suministros":
            pass
        "Volver":
            return
    arven_rovena "Me llamo Índigo. Tú me enseñaste a cubrirme. Prepárate... que hoy quiero acabar de pie."
    arven_rovena "Yo busco la abertura. Clivia prepara el hielo; Bautista nos dirá si toca cubrirnos."
    fael_wyndmere "También pueden cambiar de objetivo mientras protejo a Clivia. No vamos a esconder lo que estamos haciendo."
    ilis_rovena "Quiero que vean lo que practiqué."
    $ _trio_recursos=_trio_copiar((recursos_party,caidos,estados_party,inventario))
    call iniciar_batalla(trio_combatientes(),"bg_coliseo",nonlethal=True)
    $ _trio_ganaron=_return
    $ recursos_party,caidos,estados_party,inventario=_trio_recursos
    if _trio_ganaron:
        arven_rovena "Todavía nos queda. Pero ya no me quedé solo cuando intenté ser el primero."
        ilis_rovena "Me dio tiempo a preparar algo. Antes ni siquiera quería mostrarlo."
    else:
        arven_rovena "¡Funcionó! Voy a decirlo una vez más y después dejaré hablar a los otros."
        fael_wyndmere "Pedir ayuda también fue parte del plan. Esa es la parte que quiero repetir."
    if not trio_estado().get("premio_duelo"):
        $ trio_actualizar(premio_duelo=True)
        $ registrar_recompensa("Duelo del equipo",experiencia=300,objetos={"pocion":1})
    if trio_estado().get("fase")=="formados":
        $ trio_actualizar(fase="duelo")
    return

label trio_expedicion:
    if trio_estado().get("fase") != "duelo":
        "Antes de tomar el encargo, el equipo quiere practicar con nosotros en el Coliseo."
        return
    "El encargo describe los rugidos de la cámara profunda. Irene distingue ese dragón del que atacó Ciudadela: esta criatura vive bajo la roca."
    irene "Antes de aceptar, investiguen cómo se entra y cómo se vuelve. La cámara queda tras las cuatro galerías naturales."
    arven_rovena "Queremos tomarlo como equipo. No solo correr hasta una cueva y ver qué pasa."
    ilis_rovena "¿Hay una victoria registrada que podamos estudiar?"
    if flags.get("dragon_falla_vencido_por_prota"):
        irene "La de [player_name!q]. La acometida se anuncia cuando apoya las garras. Prepararon una respuesta y conservaron el regreso."
        fael_wyndmere "Entonces revisamos esa información antes de partir."
    else:
        irene "Todavía no hay una victoria registrada en esa cámara. El encargo exige una preparación que no puedo demostrarles con un relato."
        p "Aún puedo investigar por mi cuenta antes de que tomen el encargo."
    menu:
        "Dejar el encargo pendiente e investigar primero":
            "El equipo sigue disponible. No ha partido ni tiene un plazo secreto."
            return
        "Continuar con la expedición del equipo":
            pass
    $ _trio_rama=decidir_expedicion(trio_estado(),flags.get("dragon_falla_vencido_por_prota",False))
    $ _trio_estado_nuevo=_trio_copiar(historias_postdemo_estado)
    $ _trio_estado_nuevo["trio"]=_trio_rama
    $ historias_postdemo_estado=_trio_estado_nuevo
    if _trio_rama["victoria_previa"]:
        "Los tres consultan el registro de Irene y preparan señales y relevo. Dejan una nota de regreso antes de salir."
    else:
        "Revisan el acceso y parten sin una experiencia anterior contra esa criatura. El gremio anota sus nombres y la cámara que piensan investigar."
    $ trio_actualizar(partida_dia=dia,partida_bloque=bloque)
    $ iniciar_mision("trio_expedicion","El equipo en la cámara profunda","Los tres tomaron el encargo del Dragón de la Falla.","Vuelve a hablar con Irene tras una jornada de viaje del equipo.")
    return

label trio_noticias:
    if trio_estado().get("fase")!="expedicion":
        return
    if dia<=trio_estado().get("partida_dia",dia):
        irene "Todavía están de viaje. La nota de regreso sigue aquí. Cuando pase la jornada, volvemos a comprobarla."
        return
    if trio_estado().get("rama")=="regreso":
        irene "Volvieron los tres. Encontraron al dragón herido después de vuestro combate y consiguieron matarlo. Están en la taberna de Marta; quieren celebrarlo contigo."
        $ flags["dragon_falla_muerto_por_trio"] = True
        $ trio_actualizar(fase="regresaron")
        $ actualizar_mision("trio_expedicion",objetivo="Celebra el regreso con el equipo en la taberna de Marta.")
    else:
        irene "No regresaron. Revisamos los avisos del norte; la última referencia los lleva hacia la cámara profunda."
        p "Iré a buscarlos."
        $ trio_actualizar(fase="desaparecidos")
        $ actualizar_mision("trio_expedicion",objetivo="Busca al equipo en la cámara profunda, después de la galería natural IV.")
    return

label trio_fiesta:
    if trio_estado().get("fase") != "regresaron" or trio_estado().get("fiesta_vista"):
        return
    scene bg_taberna
    "Marta acerca cuatro vasos a una mesa. Por una vez, los tres discuten sobre quién contará primero la vuelta."
    arven_rovena "Esta vez preguntamos antes de hacernos los valientes."
    ilis_rovena "La herida seguía abierta. Preparé el hielo e Índigo consiguió que tuviera tiempo."
    fael_wyndmere "Y alguien tuvo que recordarles que volver también era parte del encargo."
    arven_rovena "¡Somos un gran equipo! Lo repito porque hace poco no habría sabido decirlo."
    p "Ustedes prepararon el viaje. Me alegra que pudieran usar lo que aprendimos."
    "Brindan por haber regresado. La conversación se llena de tareas nuevas y bromas que todavía pueden seguir mañana."
    $ trio_actualizar(fiesta_vista=True)
    $ completar_mision("trio_expedicion","El equipo consultó la victoria anterior, preparó su viaje y regresó con sus tres integrantes.")
    return

label trio_hallazgo:
    if trio_estado().get("fase")!="desaparecidos":
        return
    scene bg_subsuelo_roca_ocre
    "El dragón yace al fondo. Hay heridas y señales de una lucha compartida: los tres consiguieron vencerlo, pero ninguno salió vivo."
    "Índigo se incorpora con el paso que practicó. Bautista se coloca junto a Clivia y ella levanta unas manos que ya no sostienen el hielo como antes."
    p "Los conozco."
    "Los cuerpos responden con una coordinación rota. No hablan; sus gestos no permiten saber qué queda atado a ellos."
    "Al golpear, la carne dañada vuelve a cerrarse. El hielo de Clivia arrastra nuestra energía: sus ataques físicos absorben vida y su magia roba PM."
    if campana_disponible("wren"):
        wren "No es una caída de combate que podamos resolver aquí. Mantente fuera de su alcance."
    $ _trio_zombis=trio_combatientes(True)
    call iniciar_batalla(_trio_zombis,NODOS[current_node]["bg"])
    if not _return:
        return
    "Después, [player_name!q] recoge sus pertenencias para devolverlas. Nadie llama victoria a ese silencio."
    python:
        for _pid in TRIO_JOVENES:
            campana_estado_personaje(_pid,"muerto","Expedición al Dragón de la Falla")
        flags["dragon_subsuelo_derrotado"]=True
        flags["dragon_falla_muerto_por_trio"]=True
        trio_actualizar(fase="encuentro_zombi")
    "Las grietas abiertas durante el combate del dragón dejan paso hacia la galería minera."
    $ actualizar_mision("trio_expedicion",objetivo="Devuelve las pertenencias del equipo a Irene en el gremio.")
    return

label trio_despedida:
    if trio_estado().get("fase")!="encuentro_zombi":
        return
    irene "Tenían muchas cosas por hacer. Voy a guardar sus nombres junto a lo que sí hicieron por los heridos."
    p "Vencieron al dragón. No consiguieron volver."
    irene "Lo dejaré escrito. Sin convertir sus vidas en una advertencia contra ayudar a nadie."
    "Las pertenencias quedan preparadas para sus familias y su maestro. La despedida no entrega una recompensa mayor por haberlos perdido."
    $ trio_actualizar(fase="cerrado")
    $ completar_mision("trio_expedicion","Los tres murieron venciendo al dragón. Encontramos sus cuerpos poseídos y devolvimos sus pertenencias al gremio.")
    return

label subsuelo_dragon_falla:
    if not flags.get("dorian_recuperado"):
        "Primero debemos recuperar a Dorian antes de internarnos en estas galerías."
        return
    if flags.get("dragon_subsuelo_derrotado"):
        return
    "Los rugidos salen de la roca ocre. El dragón duerme junto al derrumbe que separa la cámara de los trabajos mineros."
    "Al despertar apoyará las garras antes de su acometida. Puedes revisar equipo y retirarte antes de acercarte."
    menu:
        "Enfrentarse al dragón":
            pass
        "Prepararse antes":
            return
    $ qsave_prejefe("Dragón de la Falla")
    $ _subsuelo_dragon=crear_enemigo_db("dragon_falla")
    $ _subsuelo_dragon.ai_profile="dragon_falla"
    call iniciar_batalla([_subsuelo_dragon],NODOS[current_node]["bg"])
    if not _return:
        return
    "La última embestida abre la roca del fondo. Al otro lado se ven soportes mineros, distintos de las galerías naturales. El dragón herido se retira por una grieta profunda; ya no impide el paso, pero sus rugidos todavía llegan desde la montaña."
    $ flags["dragon_subsuelo_derrotado"]=True
    $ flags["dragon_falla_vencido_por_prota"]=True
    $ flags["dragon_ceniza_escapo"]=True
    $ flags["dragon_ceniza_encargo"]=False
    $ registrar_recompensa("Paso de la Falla abierto",objetos={"escama_dragon":2},diario="Vencimos al Dragón de la Falla y abrimos el paso 5–6. Irene puede usar esta experiencia cuando el trío prepare su expedición.")
    return

label trio_conversacion(npc):
    if trio_estado().get("fase") in ("formados","duelo","regresaron"):
        if npc=="arven_rovena":
            arven_rovena "Esta vez espero a los otros antes de salir. Se hace menos vistoso; vuelve más gente."
        elif npc=="ilis_rovena":
            ilis_rovena "Puedo enseñarte otra forma de hielo. No es una cura y ya no tengo que esconderla."
        else:
            fael_wyndmere "Hoy pedí relevo antes de agotarme. Una tarea terminada no me obliga a empezar la siguiente sin parar."
    elif npc=="arven_rovena":
        call trio_arven
    elif npc=="ilis_rovena":
        call trio_ilis
    elif npc in ("fael_wyndmere", "vec_wyn_halen"):
        if current_node == nodo_trio_fael(trio_estado()):
            call trio_fael
        elif trio_estado().get("fael_paso", 0) == 1:
            fael_wyndmere "Anselmo está en el templo. Puedes hablar con él antes de volver."
        elif trio_estado().get("fael_paso", 0) >= 4:
            fael_wyndmere "Hoy volví a ayudar. Todavía prefiero hacerlo acompañado."
    return
