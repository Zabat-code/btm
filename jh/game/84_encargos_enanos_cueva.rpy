# Arco de la mina (post dragón de la falla): Grogf, Maura, Brummel, Torkeyn.
default mina_caza_conteo = {}
default mina_caza_objetivo = {"armadillo_ocre": 5, "murcielago_eco": 5, "arana_pedernal": 5, "escarabajo_cuarzo": 5}

# Guardias fijos del corredor minero. Reutilizan el arte original del soldado.
define guardia_mina_entrada = Character("Guardia de la entrada", color="#b0bec5")
define guardia_mina_galeria = Character("Guardia de la galería", color="#b0bec5")
image guardia_mina_entrada1 = "images/sprites/soldado1.webp"
image guardia_mina_galeria1 = "images/sprites/soldado1.webp"

init 995 python:
    import functools as _mina_functools

    # Reparto de la mina con arte propio: Maura (`maura1`), Brummel
    # (`enano_minero2`, el joven de la bufanda) y Torkeyn (`enano_minero3`, el
    # de la barba trenzada y el farol). Grogf ya tiene retrato en
    # 02_personajes. `enano_minero1` (pico al cinto) queda libre para otro
    # enano del arco.
    renpy.image("maura1", "images/sprites/maura1.webp")
    renpy.image("maura_mina1", "images/sprites/maura1.webp")
    renpy.image("brummel1", "images/sprites/enano_minero2.webp")
    renpy.image("torkeyn1", "images/sprites/enano_minero3.webp")

    # El instalador de callbacks de 59_dialogos_visibles corre en init 600 y
    # solo engancha personajes cuya imagen ya existe en ese momento. Estos tres
    # retratos se registran aquí (995), así que sin este refuerzo sus líneas de
    # diálogo nunca actualizarían el reparto y no se vería su retrato.
    for _mina_pid in ("maura_mina", "brummel", "torkeyn"):
        _mina_personaje = getattr(store, _mina_pid, None)
        if isinstance(_mina_personaje, renpy.character.ADVCharacter):
            _mina_personaje.display_args = dict(_mina_personaje.display_args)
            _mina_personaje.display_args["callback"] = _mina_functools.partial(
                mostrar_interlocutor, _mina_pid)

init 892 python:
    def _elyra_presente_mina():
        return "elyra" in getattr(store, "party_activa", []) or "elyra" in getattr(store, "party_reserva", [])

    def mina_rehabitada():
        return bool(store.flags.get("dragon_falla_vencido_por_prota") or store.flags.get("dragon_subsuelo_derrotado"))

    def mina_caza_total(tipo):
        return int(store.mina_caza_conteo.get(tipo, 0))

    def mina_caza_completa():
        obj = getattr(store, "mina_caza_objetivo", {}) or {}
        for k, v in obj.items():
            if mina_caza_total(k) < int(v):
                return False
        return True

    def _mina_registrar_bajas_caza(bajas=None):
        # Llamar tras una victoria. `combate_actual` ya es None cuando
        # `iniciar_batalla` retorna, así que lo normal es pasar la lista de
        # especies que se combatieron; sin ella el contador nunca avanzaba.
        if not store.flags.get("mina_caza_activa"):
            return
        if bajas is None:
            b = getattr(store, "combate_actual", None)
            if not b:
                return
            bajas = [getattr(e, "db_id", None) or getattr(e, "pid", None)
                     for e in getattr(b, "enemies", []) if not getattr(e, "vivo", True)]
        for eid in bajas:
            if eid in store.mina_caza_objetivo:
                store.mina_caza_conteo[eid] = min(store.mina_caza_objetivo[eid], mina_caza_total(eid) + 1)
        if mina_caza_completa():
            store.flags["mina_caza_completa"] = True

    # wrapper para ejecutar_encargo_gremio result tracking done in labels; but random/mission fights: hook battle end? easier in labels.

    def _mina_plaza_minero_visible():
        if not mina_rehabitada():
            return False
        if estado_encargo_gremio("mina_herramientas") == "aceptado" and not store.flags.get("mina_herramientas_contacto_plaza"):
            return True
        return False

    # Mostrar minero en plaza al aceptar herramientas
    _mina_npcs_visibles_antes = npcs_visibles_nodo
    def npcs_visibles_nodo(nodo_id):
        res = list(_mina_npcs_visibles_antes(nodo_id))
        if nodo_id == "ciudadela_plaza" and _mina_plaza_minero_visible() and "torkeyn" not in res:
            res.append("torkeyn")
        return res[:4]

    _mina_nodo_npc_antes = nodo_de_npc
    def nodo_de_npc(npc):
        if npc == "torkeyn" and _mina_plaza_minero_visible():
            return "ciudadela_plaza"
        if npc in ("grogf","maura","brummel","torkeyn") and store.flags.get("mina_rehabitada_presencia"):
            # La cuadrilla vive en el refugio de mineros, al fondo del corredor.
            return "mina_refugio"
        return _mina_nodo_npc_antes(npc)

    _mina_acciones_antes = acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones = list(_mina_acciones_antes(nodo))
        if not mina_rehabitada():
            return acciones
        # contacto plaza
        if nodo == "ciudadela_plaza" and _mina_plaza_minero_visible():
            acciones.append(("Minero de la falla · Hablar", "mina_contacto_plaza"))
        # descanso nocturno / convivencia en el refugio
        if nodo == "mina_refugio" and store.flags.get("mina_rehabitada_presencia") and store.bloque == "noche":
            if estado_encargo_gremio("mina_herramientas") in ("aceptado","resuelto","cobrado"):
                acciones.append(("Cenar y dormir con los mineros", "mina_noche_descanso"))
        # El regreso del dragón ya se ofrece como encargo del gremio en el
        # tramo 5 (ver ENCARGOS_GREMIO), no hace falta duplicarlo aquí.
        return acciones

init 996 python:
    # La cuadrilla vive y descansa en el refugio de mineros. El corredor que
    # va de la galería del minero viejo a la entrada queda libre de encuentros.
    for _nid in ("mina_entrada", "mina_tunel_1", "mina_tunel_2", "mina_refugio",
                 "cueva_rocas_norte", "subsuelo_tramo_6", "subsuelo_tramo_7"):
        NODOS[_nid].pop("salvaje", None)

    for _nid, _pid in (("mina_entrada", "guardia_mina_entrada"),
                       ("subsuelo_tramo_6", "guardia_mina_galeria")):
        _npcs = NODOS[_nid].setdefault("npcs", [])
        if _pid not in _npcs:
            _npcs.append(_pid)
        NODOS_POR_NPC[_pid] = _nid
        HORARIOS[_pid] = ["mañana", "tarde", "noche"]

    # La cuadrilla se ve en su refugio cuando ya vive en la mina.
    NODOS["mina_refugio"]["npcs"] = ["grogf", "maura", "brummel", "torkeyn"]

    # El arte de Brummel y Torkeyn mide 1024 px de alto (Maura y Grogf, 1536).
    # Este ajuste iguala su estatura aparente en la pantalla de exploración.
    ESCALA_NPC_NODO = {"brummel": 1.30, "torkeyn": 1.30}

    _mina_npc_visible_antes = npc_visible
    def npc_visible(npc):
        if npc in ("guardia_mina_entrada", "guardia_mina_galeria"):
            return mina_rehabitada() and store.bloque in HORARIOS.get(npc, ["mañana", "tarde", "noche"])
        return _mina_npc_visible_antes(npc)

label mina_contacto_plaza:
    if not _mina_plaza_minero_visible():
        return
    $ flags["mina_herramientas_contacto_plaza"] = True
    torkeyn "¿Ustedes son los del gremio? Grogf dijo que vendrían. La mina volvió a hacer ruido de trabajo, no de monstruo."
    torkeyn "Thrain tiene algo preparado para nosotros. Si pasan por la forja, llévenlo a la entrada de la cueva. Allá hablamos."
    return

# 1) Herramientas
label encargo_mina_herramientas:
    if estado_encargo_gremio("mina_herramientas") != "aceptado":
        return
    if not flags.get("mina_herramientas_cargamento"):
        "Antes de ir a la mina, debes recoger el cargamento en la herrería de Thrain."
        return
    scene bg_mina_entrada
    "En la entrada de la mina hay un soldado de guardia (reutilizando vigilancia) y movimiento de carretas."
    show soldado1 at left
    "Guardia" "Pasen con cuidado. Desde que cayó el dragón, estos enanos no han parado de trabajar."
    hide soldado1
    grogf "Soy Grogf. Esta es mi gente y este es mi frente. Traen el encargo de Thrain, ¿cierto?"
    p "Picos, herramientas y una carta."
    grogf "Bien. Pueden dejarlo ahí. Maura, revísalo."
    maura_mina "Soy Maura. Cuentas, comida, turnos y que esto no se caiga a pedazos cuando ellos se emocionan con la piedra."
    maura_mina "Tú eres Brummel, preséntate sin gruñir. Y tú, Torkeyn, deja de mirar el cargamento como si fuera a escaparse."
    brummel "Brummel. Minero. Ahorro para una casa y una granja; aquí el trabajo es duro, pero paga."
    torkeyn "Torkeyn. Pico y roca, sé hacer eso. Lo demás lo aprendo despacio."
    maura_mina "Pago recibido y anotado. Y gracias por traerlo; caminar hasta la ciudad con todo esto habría sido medio día perdido."
    if _elyra_presente_mina():
        show elyra neutral at right
        grogf "Tú... orejas largas. No eres bienvenida en mi galería. Demasiados de los míos recuerdan lo que su gente se llevó."
        maura_mina "Grogf, basta. Están en medio de la nada, trajeron ayuda y vinieron con su grupo. No le negaré cama ni agua a nadie bajo mi techo."
        grogf "..."
        grogf "Está con ustedes. Por hoy, eso alcanza. Pero no me pidas sonrisas."
        elyra "No necesito tu sonrisa. Solo paso."
        maura_mina "Eso. Y ahora todos adentro: hay comida caliente y mañana hay turno."
        hide elyra
        $ flags["elyra_tension_mina"] = True
    else:
        grogf "Cuéntenle a Irene que la mina respira otra vez. Y si traen oídos, tengo historias de piedra que no caben en un informe."
    "Maura reparte platos sin preguntar quién tiene más hambre. Brummel aparta herramientas para que no estorben; Torkeyn acerca los bancos. Por un rato, parecen una familia cansada pero entera."
    menu:
        "Pasar la noche en la casa de los mineros":
            call mina_noche_convivencia
        "Despedirse por ahora":
            pass
    $ flags["mina_herramientas_entregada"] = True
    $ flags["mina_rehabitada_presencia"] = True
    $ resolver_encargo_gremio("mina_herramientas")
    return

label mina_noche_convivencia:
    if store.bloque != "noche":
        maura_mina "Si quieren quedarse, vuelvan al caer la noche. De día aquí se trabaja."
        return
    scene bg_mina_refugio
    "La noche en el refugio de los mineros es más cálida de lo que parece: lámparas bajas, sopa espesa y botas alineadas junto a la pared."
    maura_mina "Coman. Quien trabaja en mi mesa come, y quien come mañana rinde. No hay discusión."
    grogf "Y quien ronca, que avise. Brummel lleva la cuenta de todo, hasta de eso."
    brummel "Alguien tiene que llevarla. Si no, Torkeyn jura que picó el doble."
    torkeyn "Piqué lo que había que picar. Cuando suene la campana de descanso, ya verán quién cae primero."
    if _elyra_presente_mina() and not store.flags.get("mina_elyra_perdonada_noche"):
        maura_mina "Hay sitio. Elyra, esa manta es tuya. Grogf, mírala como huésped o duermes sentado."
        grogf "Aceptado."
        "Elyra guarda silencio, pero toma la manta. La tensión baja un poco."
        $ flags["mina_elyra_perdonada_noche"] = True
    "Duermes unas horas entre el murmullo de la roca y el cansancio honesto de la jornada."
    $ restaurar_grupo()
    $ dormir_una_tanda()
    return

label mina_noche_descanso:
    if store.bloque != "noche":
        "En el refugio no hay nadie en turno. Vuelve de noche si quieres compartir mesa y descanso."
        return
    call mina_noche_convivencia
    return

label dialogo_guardia_mina_entrada:
    if not mina_rehabitada():
        return
    guardia_mina_entrada "La mina está abierta para el gremio y para los mineros. Nadie más pasa sin escolta."
    if store.flags.get("dragon_falla_regreso_derrotado"):
        guardia_mina_entrada "Desde que cayó el dragón por segunda vez, esto está más tranquilo. Los enanos trabajan y yo vigilo."
    elif store.flags.get("mina_herramientas_entregada"):
        guardia_mina_entrada "La cuadrilla ya está adentro. Si vienes a ayudar, habla con Grogf; si vienes a curiosear, vuelve por donde viniste."
    else:
        guardia_mina_entrada "Los enanos volvieron a la mina. Yo me quedo aquí para que las bestias no les corten la salida."
    return

label dialogo_guardia_mina_galeria:
    if not mina_rehabitada():
        return
    guardia_mina_galeria "Este es el tramo donde el minero viejo estuvo solo demasiado tiempo. Ahora hay una cuadrilla, y yo."
    if store.flags.get("mina_caza_completa"):
        guardia_mina_galeria "Con la galería despejada, hasta el silencio suena raro. Pero es un buen silencio."
    else:
        guardia_mina_galeria "Si oyes algo en la roca, avísame. Yo me encargo de que no llegue a los que duermen detrás."
    return

label dialogo_mineros_refugio(npc):
    if npc == "grogf":
        grogf "La roca no perdona prisas. Aquí abajo, un turno bien hecho vale más que diez discursos."
    elif npc == "maura":
        maura_mina "Si te quedas a comer, te sientas y comes. En esta mesa no se trabaja."
    elif npc == "brummel":
        brummel "Estoy ahorrando para una casa con una ventana que dé al cielo. Suena tonto para un minero."
    elif npc == "torkeyn":
        torkeyn "Aprendo rápido. El pico ya no me pesa; las conversaciones sí."
    return

# 2) Cacería 5x4
label encargo_mina_caceria:
    if estado_encargo_gremio("mina_caceria") != "aceptado":
        return
    if not store.flags.get("mina_caza_activa"):
        $ store.flags["mina_caza_activa"] = True
        $ store.mina_caza_conteo = {k:0 for k in store.mina_caza_objetivo}
    $ _pend = [k for k,v in store.mina_caza_objetivo.items() if mina_caza_total(k) < v]
    if not _pend and mina_caza_completa():
        grogf "Eso fue limpiar a conciencia. La galería respira mejor."
        $ flags["mina_caza_completa"] = True
        $ flags["mina_caza_activa"] = False
        $ resolver_encargo_gremio("mina_caceria")
        return
    brummel "Siguen saliendo bichos por el otro lado: armadillos, murciélagos de eco, arañas de pedernal y escarabajos de cuarzo. Cinco de cada uno y podremos trabajar sin saltar a cada ruido."
    $ _msg = ", ".join([("%s %d/5" % (ENEMIGOS_DB[k]["nombre"], mina_caza_total(k))) for k in ["armadillo_ocre","murcielago_eco","arana_pedernal","escarabajo_cuarzo"]])
    "Progreso: [_msg]."
    menu:
        "Patrullar la cueva (buscar enemigos)":
            $ _mina_rivales = [renpy.random.choice(["armadillo_ocre","murcielago_eco","arana_pedernal","escarabajo_cuarzo"]), renpy.random.choice(["armadillo_ocre","murcielago_eco","arana_pedernal","escarabajo_cuarzo"])]
            $ _enemigos = [crear_enemigo_db(_mina_rivales[0]), crear_enemigo_db(_mina_rivales[1])]
            call iniciar_batalla(_enemigos, "bg_combate_cueva")
            if _return:
                $ _mina_registrar_bajas_caza(_mina_rivales)
                if mina_caza_completa():
                    "Has eliminado suficientes enemigos de cada tipo."
                    $ flags["mina_caza_activa"] = False
                    $ resolver_encargo_gremio("mina_caceria")
        "Volver luego":
            pass
    return

# 3) Día de San Jorsten
label encargo_mina_san_jorsten:
    if estado_encargo_gremio("mina_san_jorsten") != "aceptado":
        return
    scene bg_combate_cueva
    maura_mina "Hoy no se pica. Es el Día de San Jorsten Vardjord: el primer portador del don de la Tierra. Jornada de descanso obligatoria."
    grogf "Piedra en reposo, manos en alto. La tradición no se negocia. ¿Nos llevan a la ciudad o tengo que cargar yo con estos tres?"
    brummel "Yo solo quiero ver algo que no sea gris."
    torkeyn "Y comer sin tragar polvo."
    # Mañana - Coliseo
    scene bg_coliseo
    "Mañana en el Coliseo. La arena ruge por el duelo de exhibición entre Sable y Gorrak."
    grogf "¡Vamos, Gorrak! ¡Pisa firme como quien conoce la roca!"
    brummel "¡Sable es más rápida, mírenla! ¡No le va a dar!"
    torkeyn "Apuesto por Sable. Se mueve como si ya hubiera visto el golpe antes."
    maura_mina "Es solo ruido y sudor... —se inclina hacia adelante— ...aunque tiene buen juego de pies."
    "Sable se impone en el intercambio final. Gorrak levanta el puño reconociendo el golpe."
    maura_mina "¡Eso! ¡Así se termina una pelea!" 
    grogf "Bah. Gorrak la tuvo. Pero fue buen combate."
    # Tarde - mercado (distrito artesanal de la Ciudadela)
    scene bg_avenida_comercial
    "Tarde en la zona comercial. Maura arrastra a Grogf entre puestos; Brummel y Torkeyn se quedan atrás mirando el bullicio."
    maura_mina "Si compro aquí ahorro el viaje de la semana. Tú carga, Grogf, que para eso tienes espalda."
    grogf "Cargo porque te quiero, no porque me convenza el precio."
    torkeyn "Brummel, habla tú. Yo solo digo que ese puesto tiene buen pan."
    brummel "Eh... hola. ¿Siempre hay tanta gente por aquí?"
    "Vendedora" "Solo cuando hay quien se anima a saludar. Tú, el de la sonrisa tímida —¿Torkeyn, era?— pásate mañana. Te debo una explicación de esas especias."
    torkeyn "¿A mí? Sí. Claro. Mañana."
    brummel "Yo... eh, bien. Buena charla, supongo."
    # Noche - taberna
    scene bg_taberna
    "Noche en la taberna. Música, jarras y un cansancio distinto, del bueno."
    "Grogf y Maura bailan torpemente pero felices, como quien recuerda un festival de hace años."
    "Brummel charla animado con la vendedora del mercado en una mesa cercana, prometiéndose una cita."
    if "elyra" in getattr(store, "party_activa", []) and companero_disponible_historia("elyra"):
        "Torkeyn, con el orgullo herido, se deja caer en la barra junto a Elyra."
        torkeyn "Otra ronda. La última la gano yo."
        elyra "Eso dijiste hace dos rondas. Pero admiro la fe."
    elif "sable" in getattr(store, "party_activa", []) and companero_disponible_historia("sable"):
        "Torkeyn, con el orgullo herido, se deja caer en la barra junto a Sable."
        torkeyn "¿Competimos a ver quién aguanta más?"
        sable "Si pierdes, no culpes a la piedra. Culpa a tu orgullo."
    else:
        "Torkeyn se queda en la barra, mirando su jarra con resignación cómica, mientras Brummel ríe a lo lejos."
    "Es un día simple y raro: sin picos, sin polvo, con la ciudad haciéndoles sitio."
    $ flags["mina_san_jorsten_completado"] = True
    $ resolver_encargo_gremio("mina_san_jorsten")
    return

# 4) Regreso del dragón
label mina_regreso_dragon:
    if estado_encargo_gremio("mina_regreso_dragon") != "aceptado":
        return
    scene bg_mina_entrada
    show soldado1 at left
    "Guardia" "¡Por fin llegan! El dragón volvió... me alcanzó en la entrada, pero los mineros lo están frenando dentro."
    hide soldado1
    "Desde las galerías llegan rugidos, fuego y el choque de metal contra escamas."
    grogf "¡Torkeyn, mantén la izquierda! ¡Brummel, no te separes!"
    brummel "¡Si se mueve, lo pico! ¡Eso es todo mi plan!"
    torkeyn "¡No es buen plan, pero es el que hay!"
    maura_mina "¡Atrás, bestia maldita! ¡Esta mina ya pagó bastante!"
    "Te abres paso hasta la cámara. Los tres enanos contienen al Dragón de la Falla, exhaustos pero en pie."
    menu:
        "Entrar al combate":
            pass
        "Retroceder para prepararte":
            return
    $ qsave_prejefe("Dragón de la Falla (regreso)")
    $ _subsuelo_dragon = crear_enemigo_db("dragon_falla")
    $ _subsuelo_dragon.ai_profile = "dragon_falla_revancha"
    $ _subsuelo_dragon.dragon_revancha = True
    # revancha: +50% vida
    $ _subsuelo_dragon.hp_max = int(_subsuelo_dragon.hp_max * 1.5)
    $ _subsuelo_dragon.hp = _subsuelo_dragon.hp_max
    $ _subsuelo_dragon.mp = max(_subsuelo_dragon.mp, 24)
    $ _subsuelo_dragon.mp_max = max(_subsuelo_dragon.mp_max, 24)
    $ _subsuelo_dragon.mag = max(getattr(_subsuelo_dragon, "mag", 10), 18)
    call iniciar_batalla([_subsuelo_dragon], NODOS[current_node]["bg"])
    if not _return:
        return
    "El dragón se desploma y la grieta vuelve a estremecerse. Esta vez no queda fuerza para regresar."
    $ flags["dragon_falla_regreso_derrotado"] = True
    $ flags["dragon_subsuelo_derrotado"] = True
    if "elyra" in getattr(store, "party_activa", []) and companero_disponible_historia("elyra"):
        grogf "Elyra... peleaste por mi gente. Fui duro contigo por viejas heridas que no son tuyas. Lo siento."
        elyra "Las heridas pesan. Pero hoy elegiste otra cosa. Acepto tus disculpas."
        $ flags["elyra_grogf_reconciliados"] = True
    maura_mina "Brummel. Torkeyn. Se quedaron. Podían correr y no lo hicieron."
    maura_mina "No voy a dejar de ser dura con ustedes... pero estoy orgullosa. Y agradecida."
    brummel "Solo hicimos lo que había que hacer."
    torkeyn "Sí. Aunque mi plan siga siendo malo."
    python:
        if "proyectil" not in store.armas_poseidas:
            store.armas_poseidas.append("proyectil")
        if "corte" not in store.armas_poseidas:
            store.armas_poseidas.append("corte")
        store.nivel_arma["proyectil"] = max(store.nivel_arma.get("proyectil", 1), 14)
        store.nivel_arma["corte"] = max(store.nivel_arma.get("corte", 1), 14)
    # La paga del encargo la entrega Irene al cobrar (80 monedas y dos
    # pociones); aquí solo queda la experiencia del combate y las armas.
    $ registrar_recompensa("Defensa de la mina", experiencia=120, diario="Rechazamos el regreso del Dragón de la Falla. La mina quedó a salvo y recibimos un arco y una espada de nivel 14.")
    $ resolver_encargo_gremio("mina_regreso_dragon")
    return
