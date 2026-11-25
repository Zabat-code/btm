# BRAVIESTALE — 92_cabana_base_20261119.rpy
# Ampliación de la cabaña del barranco, oficios de Bram y actividades del grupo.
# Todo el estado vive en flags para no romper partidas antiguas ni el progreso portable.

init python:
    CABANA_COSTE_MEJORA = 500

    CABANA_MEJORAS = [
        {"id": "hombres", "nombre": "Habitación de los hombres",
         "resumen": "El almacén del fondo, separado con tabiques y cuatro camas."},
        {"id": "mujeres", "nombre": "Habitación de las mujeres",
         "resumen": "El otro extremo, con ventana al barranco y sitio para cuatro."},
        {"id": "entrenamiento", "nombre": "Área de entrenamiento",
         "resumen": "El patio trasero, cubierto y con suelo firme para practicar."},
    ]

    # Una actividad consume una franja. Las de especialidad dan +2 la primera vez;
    # las cotidianas, +1. Repetirlas no sube afinidad, pero mantiene la escena viva.
    CABANA_ACTIVIDADES = [
        {"id": "bar", "nombre": "Ir a la taberna de Marta", "bloques": ("noche",), "compania": True},
        {"id": "cena", "nombre": "Cocinar la cena para el grupo", "bloques": ("noche",), "compania": True},
        {"id": "desayuno", "nombre": "Preparar el desayuno", "bloques": ("mañana",), "compania": True},
        {"id": "limpiar", "nombre": "Limpiar la casa", "bloques": ("mañana", "tarde"), "compania": True},
        {"id": "trabajar", "nombre": "Trabajar con Bram", "bloques": ("mañana", "tarde"), "compania": True},
        {"id": "fisico", "nombre": "Entrenar el cuerpo", "bloques": ("mañana", "tarde"), "candidatos": ("dorian", "sable")},
        {"id": "magia", "nombre": "Practicar magia", "bloques": ("mañana", "tarde"), "candidatos": ("mira", "theron")},
        {"id": "patrullar", "nombre": "Patrullar la ciudad", "bloques": ("mañana", "tarde"), "candidatos": ("elyra",)},
        {"id": "biblioteca", "nombre": "Estudiar en la biblioteca", "bloques": ("mañana", "tarde"), "candidatos": ("wren", "theron")},
        {"id": "pescar", "nombre": "Pescar con lanza en el claro", "bloques": ("mañana", "tarde"), "candidatos": ("sable", "elyra", "wren")},
        {"id": "escudo", "nombre": "Bajar en escudo por la ladera", "bloques": ("mañana", "tarde"), "candidatos": ("dorian", "sable", "theron")},
        {"id": "pulso", "nombre": "Echar un pulso en la cabaña", "bloques": ("tarde", "noche"), "candidatos": ("dorian", "theron", "bram")},
        {"id": "tiro", "nombre": "Tiro al blanco en el claro", "bloques": ("mañana", "tarde"), "candidatos": ("sable", "elyra", "wren")},
    ]

    def cabana_mejora(mid):
        return next((m for m in CABANA_MEJORAS if m["id"] == mid), None)

    def cabana_mejora_hecha(mid):
        return bool(store.flags.get("cabana_mejora_" + mid, False))

    def cabana_mejoras_pendientes():
        return [m for m in CABANA_MEJORAS if not cabana_mejora_hecha(m["id"])]

    def cabana_todas_mejoras():
        return not cabana_mejoras_pendientes()

    def cabana_mejoras_opciones():
        ops = []
        for m in cabana_mejoras_pendientes():
            falta = CABANA_COSTE_MEJORA - store.oro
            aviso = "" if falta <= 0 else " · faltan %d" % falta
            ops.append((m["id"], "%s · %d de oro%s" % (m["nombre"], CABANA_COSTE_MEJORA, aviso)))
        return ops

    def cabana_compania_disponible(pid):
        if pid == "bram":
            return bool(campana_disponible("bram", False) and not store.flags.get("bram_muerto"))
        return bool(campana_disponible(pid) and asegurar_recursos(pid)[0].get("hp", 0) > 0)

    def cabana_candidatos(act):
        if act.get("candidatos"):
            pids = list(act["candidatos"])
        else:
            pids = ["mira", "dorian", "theron", "wren", "elyra", "sable"]
        return [pid for pid in pids if cabana_compania_disponible(pid)]

    def cabana_actividad(aid):
        return next((a for a in CABANA_ACTIVIDADES if a["id"] == aid), None)

    def cabana_actividades_opciones():
        ops = []
        for act in CABANA_ACTIVIDADES:
            if store.bloque not in act["bloques"]:
                continue
            if act.get("compania") or act.get("candidatos"):
                if not cabana_candidatos(act):
                    continue
            ops.append((act["id"], ayuda_idioma(act["nombre"], CABANA_ACTIVIDADES_EN.get(act["id"], act["nombre"]))))
        return ops

    def cabana_marcar_actividad(aid, pid):
        clave = "cabana_act_%s_%s" % (aid, pid)
        primera = not store.flags.get(clave, False)
        store.flags[clave] = True
        return primera

    def cabana_cerrar_tanda():
        if store.bloque == "noche":
            restaurar_grupo()
        return dormir_una_tanda()

    def cabana_habitacion_hombres_opciones():
        ops = []
        for pid in ("dorian", "theron"):
            if not cabana_compania_disponible(pid):
                continue
            etiqueta = "Hablar con %s" % nombre_personaje(pid)
            if not store.flags.get("cabana_hab_hombres_" + pid, False):
                etiqueta += " · primera vez"
            ops.append((pid, etiqueta))
        ops.append(("dormir", "Dormir una tanda"))
        return ops

    def cabana_habitacion_mujeres_opciones():
        ops = []
        mira_ok = cabana_compania_disponible("mira")
        elyra_ok = cabana_compania_disponible("elyra")
        if mira_ok and elyra_ok:
            if not store.flags.get("cabana_madres_1", False):
                ops.append(("madres1", "El pelo de Elyra · Mira insiste"))
            elif not store.flags.get("cabana_madres_2", False):
                ops.append(("madres2", "La cocina a oscuras · Elyra insiste"))
            elif (not store.flags.get("cabana_madres_3", False)
                  and store.afinidad.get("mira", 0) >= 15
                  and store.afinidad.get("elyra", 0) >= 15):
                ops.append(("madres3", "Mira no ha dormido"))
        for pid in ("mira", "elyra", "sable", "wren"):
            if cabana_compania_disponible(pid):
                ops.append((pid, "Hablar con %s" % nombre_personaje(pid)))
        ops.append(("dormir", "Dormir una tanda"))
        return ops

    def cabana_aplicar_afinidad(aid, pid, cantidad, especial=False):
        if pid is None:
            return False
        if not cabana_marcar_actividad(aid, pid):
            return False
        modificar_afinidad(pid, cantidad + (1 if especial else 0))
        agregar_diario(cabana_diario_texto(aid, pid))
        return True

    def cabana_diario_texto(aid, pid):
        nombre = nombre_personaje(pid)
        textos = {
            "bar": "Pasé la noche en la taberna de Marta con %s.",
            "cena": "Cociné la cena con %s. Nadie se intoxicó, que ya es algo.",
            "desayuno": "Preparé el desayuno con %s antes de que el resto se levantara.",
            "limpiar": "Limpié la casa con %s. Encontramos más cosas perdidas que polvo.",
            "trabajar": "Trabajé en la forja con Bram y con %s.",
            "fisico": "Entrené con %s hasta que a los dos nos fallaron las piernas.",
            "magia": "Practiqué magia con %s en el claro de la cabaña.",
            "patrullar": "Patrullé las calles con %s.",
            "biblioteca": "Estudié en la biblioteca con %s.",
        }
        return textos.get(aid, "Pasé una franja con %s." ) % nombre


label cabana_ampliacion:
    $ _pendientes = cabana_mejoras_pendientes()
    if not _pendientes:
        scene bg_costa_cabana
        show bram feliz at sprite_dialogo
        bram "La casa ya tiene lo que necesitaba. Si quieres más, tendrás que traerme un plano y otra bolsa de monedas."
        p "¿No te quedas a celebrarlo?"
        bram "El trabajo no se celebra. Se termina."
        hide bram
        return

    scene bg_costa_cabana
    show bram neutral at sprite_dialogo
    if not flags.get("cabana_bram_presupuesto", False):
        $ flags["cabana_bram_presupuesto"] = True
        "Bram recorre la cabaña con la mirada, golpea una viga con los nudillos y escucha lo que responde."
        bram "Se puede separar el almacén en dos cuartos y cubrir el patio. La estructura aguanta."
        p "¿Cuánto?"
        bram "Quinientos por cada uno. Madera, clavos, bisagras y el tiempo de un viejo que ya debería estar descansando."
        p "No es poco."
        bram "No. Pero una casa se paga una vez y se usa todos los días."
        bram "Dime cuál quieres primero. Las otras pueden esperar."
    else:
        bram "¿Qué encargamos ahora? Tengo las manos limpias y la paciencia justa."

    $ _oro_actual = oro
    call screen campana_lista_opciones("Ampliar la cabaña · oro: %d" % _oro_actual, cabana_mejoras_opciones())
    if not _return:
        bram "Piénsalo. La casa no se va a mover de aquí."
        hide bram
        return
    $ _mid = _return
    hide bram
    call cabana_comprar_mejora(_mid)
    return


label cabana_comprar_mejora(mid):
    $ _mejora = cabana_mejora(mid)
    if _mejora is None:
        return
    if oro < CABANA_COSTE_MEJORA:
        scene bg_costa_cabana
        show bram neutral at sprite_dialogo
        bram "Con [oro] monedas no compro ni la mitad de la madera. Vuelve cuando la bolsa pese más."
        p "Lo tendré."
        bram "Eso espero. No me gusta dejar una pared a medio levantar."
        hide bram
        return

    $ oro -= CABANA_COSTE_MEJORA
    $ flags["cabana_mejora_" + mid] = True

    scene bg_costa_cabana
    show bram neutral at sprite_dialogo
    "Bram cuenta las monedas dos veces, sin confiar en la primera. Después guarda el martillo y escupe en las manos."

    if mid == "hombres":
        bram "El almacén del fondo. Levantamos un tabique, ponemos cuatro camas y una puerta que cierre de verdad."
        "Dorian y Theron aparecen a media mañana para cargar tablones. Dorian termina con una astilla en el dedo; Theron termina dibujando en el polvo cómo debería haber sido la viga."
        bram "La puerta no es para encerraros. Es para que el que duerma al otro lado no tenga que oír vuestras discusiones."
        p "¿Y tú?"
        bram "Yo duermo donde haga falta. Eso no ha cambiado."
        "Al caer la tarde, el almacén es un cuarto con cuatro camas, un baúl y una ventana pequeña. Huele a resina y a madera recién cortada."
        $ agregar_diario("Bram separó el almacén en la habitación de los hombres. Cuatro camas y una puerta que cierra.")

    elif mid == "mujeres":
        bram "El otro extremo. Ventana al barranco, cuatro camas y un clavo para colgar lo que no queráis pisar."
        "Mira aparece con una lista de lo que falta. Wren aparece con una lista más corta y más urgente. Elyra trae una silla que nadie sabe de dónde ha salido."
        bram "Una habitación con cuatro mujeres y una sola silla. Esto va a acabar en pelea."
        wren "No. Va a acabar en turnos."
        elyra "Yo voto por la silla de Elyra."
        "Bram clava el último listón y prueba la ventana. Se abre sin chirriar."
        bram "Ya está. El que duerma aquí que abra la ventana antes de que huela a cerrado."
        $ agregar_diario("Bram separó el otro extremo en la habitación de las mujeres. La ventana da al barranco.")

    else:
        bram "El patio trasero. Lo cubrimos, apisonamos el suelo y ponemos un par de postes. Aquí se puede pelear sin romper una cama."
        "Sable prueba el suelo con el pie antes de que esté terminado. Dorian carga piedra. Theron mide dos veces cada poste y una tercera por si acaso."
        bram "Si vas a entrenar aquí, entrena de verdad. Nada de dejar marcas en la pared y decir que fue el viento."
        sable "El viento no golpea así."
        bram "Me alegra que alguien lo entienda."
        "Cuando cae la tarde, el patio tiene techo, suelo firme y una diana de madera colgada del poste del fondo."
        $ agregar_diario("Bram cubrió el patio y lo convirtió en área de entrenamiento. El suelo aguanta golpes.")

    if not flags.get("cabana_bram_estadia", False):
        call cabana_noche_bram
        return

    hide bram
    $ cabana_cerrar_tanda()
    scene bg_costa_cabana
    "La obra queda terminada. Bram recoge las herramientas, se limpia las manos en el delantal y se va antes de que alguien pueda darle las gracias de verdad."
    return


label cabana_noche_bram:
    $ flags["cabana_bram_estadia"] = True
    scene bg_costa_cabana
    show bram neutral at sprite_dialogo
    "Terminan la última pared cuando el sol ya cayó detrás del barranco. Bram mira el camino de vuelta al campamento y no se mueve."
    p "Puedes quedarte. Hay sitio."
    bram "Una noche. Mañana veré."
    "Se sienta en el borde de una viga y se quita el delantal. Por primera vez en todo el día parece cansado."

    scene bg_ladrones_dormitorio
    show bram neutral at sprite_dialogo
    "Bram se sienta en el borde del catre sin quitarse las botas. Mira las vigas nuevas como si las estuviera midiendo."
    bram "Tu madre habría dicho que una casa se nota cuando alguien duerme en ella."
    p "¿Y tú qué dices?"
    bram "Que hace corriente. Mañana lo arreglo."
    "Se tumba vestido. Antes de que puedas apagar la lámpara, ya está roncando."

    $ restaurar_grupo()
    $ dormir_una_tanda()

    scene bg_costa_cabana
    show bram feliz at sprite_dialogo
    "Al despertar, Bram ha dejado el catre ordenado y una lista de tareas sobre la mesa. Está junto a la puerta, con la bolsa al hombro."
    p "¿Ya te vas?"
    bram "El campamento me queda más cerca de la forja. Y si me quedo, esos van a empezar a pedir permiso para reír."
    p "No te entiendo."
    bram "Se comportan mejor cuando creen que no los vigilo. Déjalos. Tienen pocas cosas buenas; no voy a quitarles una."
    bram "Tú quédate con los tuyos. Todavía están todos aquí. Cuando pase el tiempo, cada uno tendrá su casa y su gente, y esto no volverá."
    p "Suena a despedida."
    bram "Suena a consejo. Es lo más parecido que tengo."
    bram "Y no me dejes la puerta abierta. Se llena de hojas."
    hide bram
    $ modificar_afinidad("bram", 3)
    $ agregar_diario("Bram durmió una noche en la cabaña y volvió con los refugiados. Me dijo que aproveche el tiempo con el grupo mientras sigamos juntos.")
    return


label cabana_actividades:
    if not ladrones_historia.get("base", False):
        return
    $ _cab_ops = cabana_actividades_opciones()
    if not _cab_ops:
        "No queda nada razonable por hacer en esta franja."
        return
    call screen campana_lista_opciones("¿Qué hacemos? · %s" % bloque.capitalize(), _cab_ops)
    if not _return:
        return
    $ _aid = _return
    $ _act = cabana_actividad(_aid)
    if _act.get("compania") or _act.get("candidatos"):
        $ _cands = cabana_candidatos(_act)
        if not _cands:
            "No hay nadie disponible para acompañarte."
            return
        call screen campana_lista_opciones("¿Con quién?", [(pid, nombre_personaje(pid)) for pid in _cands])
        if not _return:
            return
        $ _pid = _return
    else:
        $ _pid = None
    $ renpy.call("cabana_act_" + _aid, _pid)
    return


label cabana_act_bar(pid):
    scene bg_taberna
    "Marta deja dos jarros en la mesa antes de que nadie los pida. La noche huele a cerveza, a leña y a gente que no tiene prisa."
    if pid == "mira":
        show mira feliz at sprite_dialogo
        mira "Una sola. Mañana hay vendas que cambiar."
        p "Eso dijiste la última vez."
        mira "Y la última vez funcionó."
        "Bebe despacio, mirando la sala. Cuando cree que no la ves, se te acerca un poco más."
        if afinidad.get("mira", 0) >= 20:
            mira "No mires tanto. Me vas a hacer creer que la noche es importante."
            p "¿No lo es?"
            mira "Ahora sí. Mañana ya veremos."
    elif pid == "dorian":
        show dorian feliz at sprite_dialogo
        dorian "Dos jarros y un pulso. El que pierda paga la siguiente ronda."
        p "No tengo tanta sed."
        dorian "Entonces perderás rápido."
        "Gana él. Paga él. Se queja de las dos cosas durante el resto de la noche."
        if afinidad.get("dorian", 0) >= 20:
            dorian "Oye. Gracias por seguir aquí. No lo digo mucho."
            p "Lo dices ahora."
            dorian "Una vez basta."
    elif pid == "theron":
        show theron neutral at sprite_dialogo
        theron "La acústica de esta sala es pésima. Las vigas devuelven el sonido con retraso."
        p "¿Eso te impide beber?"
        theron "No. Solo quería que lo supieras."
        "Se queda hasta tarde explicando cómo se construyó el techo. Marta le deja hablar porque paga las rondas."
    elif pid == "wren":
        show wren neutral at sprite_dialogo
        wren "Un jarro. Si me quedo dormida aquí, no me despiertes. Ralf tiene la llave."
        p "¿No prefieres volver?"
        wren "Prefiero no pensar durante una hora. Es casi lo mismo."
        "Habla poco. Cuando lo hace, es de Ralf. Cuando se calla, no parece infeliz."
    elif pid == "elyra":
        show elyra feliz at sprite_dialogo
        elyra "He oído que se puede bailar en la mesa."
        p "Marta ha dicho que no."
        elyra "Marta ha dicho que no con la boca. Con los ojos ha dicho que sí."
        "No bailas en la mesa. Bailas al lado. Elyra te pisa dos veces y se ríe de las dos."
        if afinidad.get("elyra", 0) >= 20:
            elyra "Me gusta que esta vez haya un sitio al que volver."
            p "¿Antes no lo había?"
            elyra "Antes había muchos. Ninguno era mío."
    elif pid == "sable":
        show sable neutral at sprite_dialogo
        sable "Tres rondas. La primera por sed, la segunda por costumbre, la tercera por ver quién aguanta."
        p "¿Y si pierdo?"
        sable "Entonces sabrás algo de ti que no sabías."
        "Pierdes la tercera. Sable no se ríe. Te empuja el jarro lleno y dice que la revancha es mañana."

    hide mira
    hide dorian
    hide theron
    hide wren
    hide elyra
    hide sable
    if cabana_aplicar_afinidad("bar", pid, 1):
        "Volvéis a la cabaña sin prisa. El camino del barranco está oscuro, pero ninguno de los dos necesita la linterna."
    else:
        "Ya conocéis el camino. Esta vez habláis menos y os quedáis más."
    $ cabana_cerrar_tanda()
    return


label cabana_act_cena(pid):
    scene bg_sotano_bram
    "La mesa se llena de tablas, cuchillos y restos de lo que había en el almacén. Cocinar para todos es más difícil que cocinar para uno."
    if pid == "mira":
        show mira feliz at sprite_dialogo
        mira "Corta esto en trozos iguales. No es por estética; se cocina mejor."
        p "Están bastante iguales."
        mira "Casi. Dame."
        "Te corrige la postura de la mano, no el cuchillo. Cuando termina, sigue sujetándote un segundo de más."
        mira "Así. Ahora no te cortes."
    elif pid == "dorian":
        show dorian neutral at sprite_dialogo
        dorian "Sé lo que hago. Mi padre me enseñó a cocinar en el campamento."
        p "Eso es una sartén ardiendo."
        dorian "Y eso es parte del proceso."
        "El guiso sabe a humo. Dorian dice que es intencionado. Nadie le cree, pero nadie se queja."
    elif pid == "theron":
        show theron neutral at sprite_dialogo
        theron "La sopa es una ecuación con demasiadas variables. Agua, sal, tiempo y el humor del fuego."
        p "¿Estás midiendo el agua con una regla?"
        theron "Necesito saber cuánto añado para saber cuánto quitó el fuego."
        "La sopa sale bien. Theron lo atribuye al método. Tú sospechas que fue la paciencia."
    elif pid == "wren":
        show wren neutral at sprite_dialogo
        wren "Si esto hierve más de lo necesario, pierde todo lo que tiene. Baja el fuego."
        p "¿Y la sal?"
        wren "La sal se la añades al final. Y no me mires así."
        "La sopa sale con demasiada pimienta. Wren lo niega hasta que prueba el segundo plato."
    elif pid == "elyra":
        show elyra feliz at sprite_dialogo
        elyra "En mi casa se cocinaba así. Sin medir. Si sobraba, se guardaba. Si faltaba, se repartía."
        p "¿Y salía bien?"
        elyra "A veces. Las cenas buenas se recuerdan más que las malas."
        "Echa ingredientes sin contar. De algún modo, funciona. Mientras remueve, tararea algo viejo."
    elif pid == "sable":
        show sable neutral at sprite_dialogo
        sable "Dame el cuchillo."
        p "Voy a..."
        sable "Dámelo."
        "Corta en silencio, con una precisión que no parece doméstica. El guiso sale mejor que el de cualquier otro."
        p "¿Dónde aprendiste?"
        sable "En sitios donde no había tiempo para hacerlo mal."

    hide mira
    hide dorian
    hide theron
    hide wren
    hide elyra
    hide sable
    "El grupo come alrededor de la mesa. Alguien pide repetir. Alguien dice que está malo y pide repetir igual."
    if cabana_aplicar_afinidad("cena", pid, 1):
        if pid == "mira":
            mira "No está mal. Para ser tu primera cena para seis, no está mal."
        elif pid == "dorian":
            dorian "La próxima la hago yo. Sin humo. Bueno, con menos humo."
        elif pid == "theron":
            theron "El método era correcto. La ejecución fue aceptable."
        elif pid == "wren":
            wren "La próxima vez, menos pimienta."
            p "La pimienta la echaste tú."
            wren "Y por eso lo sé."
        elif pid == "elyra":
            elyra "Esto es lo que echaba de menos. No la comida. La mesa llena."
        elif pid == "sable":
            sable "Buen cuchillo. Buen guiso."
    else:
        "Repetís el plato sin decir mucho. La cocina ya no huele a humo, sino a casa."
    $ cabana_cerrar_tanda()
    return


label cabana_act_desayuno(pid):
    scene bg_sotano_bram
    "El sol entra por la ventana nueva. Alguien ha dejado el fuego encendido y una olla con agua."
    if pid == "mira":
        show mira feliz at sprite_dialogo
        mira "Ya he puesto el té. Come algo antes de salir."
        p "Tú no has comido."
        mira "Estoy comiendo."
        "Tiene una taza en la mano. No tiene plato. Los dos lo sabéis."
        mira "No empieces."
    elif pid == "dorian":
        show dorian neutral at sprite_dialogo
        dorian "Huele a pan. ¿Quién ha traído pan?"
        p "Tú, ayer."
        dorian "Entonces tengo buen gusto incluso dormido."
        "Se come tres rebanadas antes de sentarse. La cuarta se la deja a Kael sin decir nada."
    elif pid == "theron":
        show theron neutral at sprite_dialogo
        theron "Estoy leyendo. El desayuno puede esperar."
        p "Se te ha caído mermelada en el libro."
        theron "Eso es una tragedia menor."
        "Limpia la página con cuidado de no romperla. Después se come el pan sin mirarlo."
    elif pid == "wren":
        show wren triste at sprite_dialogo
        wren "Esto es para el dolor de cabeza. No preguntes qué lleva."
        p "¿Y el desayuno?"
        wren "Esto es el desayuno."
        "Bebe algo amargo de un solo trago. Después te prepara un plato sin que se lo pidas."
    elif pid == "elyra":
        show elyra feliz at sprite_dialogo
        elyra "He dormido con la ventana abierta. Se oyen pájaros y, si uno se esfuerza, el mar."
        p "¿Y el desayuno?"
        elyra "Ya he comido. Una manzana. Y otra manzana."
        "Te ofrece la tercera. Es la última."
    elif pid == "sable":
        show sable neutral at sprite_dialogo
        sable "Ya he entrenado. El desayuno es lo segundo."
        p "¿Siempre entrenas antes de comer?"
        sable "Antes de todo."
        "Se sienta, come en silencio y te deja la mitad de lo que hay en su plato."

    hide mira
    hide dorian
    hide theron
    hide wren
    hide elyra
    hide sable
    if cabana_aplicar_afinidad("desayuno", pid, 1):
        "La mañana empieza sin prisa. Fuera, el barranco huele a sal y a hierba mojada."
    else:
        "Otro desayuno más. Ya sabes cómo le gusta el pan, cuánto té aguanta y cuándo prefiere que no hables."
    $ cabana_cerrar_tanda()
    return


label cabana_act_limpiar(pid):
    scene bg_sotano_bram
    "La casa tiene más rincones de los que parecía. Polvo, hojas, herramientas fuera de sitio y una taza que alguien dejó en el alféizar."
    if pid == "mira":
        show mira neutral at sprite_dialogo
        mira "Estos frascos van por fecha. Los que no tengan etiqueta, fuera."
        p "¿Aunque estén llenos?"
        mira "Sobre todo si están llenos."
        "Encuentra tres medicinas caducadas y las tira sin dudar. Después te pide que no se lo cuentes a Wren."
    elif pid == "dorian":
        show dorian feliz at sprite_dialogo
        dorian "Puedo levantar la mesa yo solo."
        p "No hace falta."
        dorian "Ya la he levantado."
        "Una pata se rompe antes de que termine la frase. La arregla con una correa. La correa es más corta que la pata."
        dorian "Ahora tiene carácter."
    elif pid == "theron":
        show theron neutral at sprite_dialogo
        theron "Con una polea y una cuerda se puede mover ese baúl sin que nadie se rompa la espalda."
        p "¿Y el techo?"
        theron "El techo está bien."
        "El techo no estaba bien. La polea arranca una tabla y Theron pasa el resto de la tarde explicando por qué la física no era su aliada ese día."
    elif pid == "wren":
        show wren neutral at sprite_dialogo
        wren "Vinagre. Agua caliente. Y no me pases el trapo por la cara."
        p "No lo estaba haciendo."
        wren "Lo ibas a hacer."
        "Deja la mesa tan limpia que da pena usarla. Después se queja de que el agua sucia no limpia nada y hay que cambiarla tres veces."
    elif pid == "elyra":
        show elyra feliz at sprite_dialogo
        elyra "Mi pendiente. Llevaba semanas buscándolo."
        p "Estaba debajo de la cama."
        elyra "Y ahora está en mi oreja. El orden funciona."
        "Encuentra un mapa, un cuchillo y una carta que no reconoce. Se distrae con cada cosa. Limpiáis la mitad de la casa."
    elif pid == "sable":
        show sable neutral at sprite_dialogo
        sable "La chimenea primero. Si no sale el hollín, todo lo demás da igual."
        p "¿Quieres ayuda?"
        sable "No."
        "Sale de la chimenea cubierta de hollín y con la misma cara de siempre. La casa huele a ceniza limpia."

    hide mira
    hide dorian
    hide theron
    hide wren
    hide elyra
    hide sable
    if cabana_aplicar_afinidad("limpiar", pid, 1):
        "Al final, la casa no está perfecta. Está habitable, que es distinto y probablemente mejor."
    else:
        "La casa aguanta otro día. El polvo también."
    $ cabana_cerrar_tanda()
    return


label cabana_act_trabajar(pid):
    scene bg_forja_interior
    show bram neutral at sprite_dialogo
    "Bram abre la forja antes de que el sol caliente el tejado. Hay carbón que mover, hierro que doblar y un encargo que no puede esperar."
    bram "Si vienes a mirar, ponte al fondo. Si vienes a ayudar, coge el martillo pequeño."

    if pid == "mira":
        show mira feliz at sprite_prota_dialogo
        mira "Tienes una quemadura en la muñeca. No la has sentido porque estabas trabajando."
        bram "No es nada."
        mira "Entonces no te importará que te la cure."
        "Bram gruñe. Mira le limpia la quemadura con una paciencia que no admite discusión. Al final, él deja de apartar la mano."
    elif pid == "dorian":
        show dorian feliz at sprite_prota_dialogo
        dorian "Puedo con más carbón."
        bram "Puedes con el que hay. El que no hay no se puede cargar."
        "Dorian intenta seguir el ritmo del martillo de Bram. Falla tres veces. A la cuarta, Bram baja el ritmo sin decir nada."
    elif pid == "theron":
        show theron neutral at sprite_prota_dialogo
        theron "El fuelle pierde aire por la junta inferior. Si lo ajusto, la temperatura sube un tercio."
        bram "¿Y se puede arreglar sin desmontar media forja?"
        theron "Se puede arreglar desmontando la junta."
        "Lo arregla. Bram lo prueba, no dice nada y le deja el sitio junto al fuego, que es lo más parecido a un cumplido que tiene."
    elif pid == "wren":
        show wren neutral at sprite_prota_dialogo
        wren "Dame la mano."
        bram "Está bien."
        wren "Tienes una grieta en el pulgar que lleva días abierta. No está bien."
        "Le venda la mano con una eficacia que duele de ver. Bram intenta seguir trabajando con la venda puesta. Wren se la cambia sin decir una palabra."
    elif pid == "elyra":
        show elyra feliz at sprite_prota_dialogo
        elyra "Puedo avivar el fuego."
        bram "Con el fuelle, no con magia."
        elyra "Con el fuelle."
        "Lo hace bien. Demasiado bien. Bram la mira como si sospechara que está a punto de prenderle fuego a algo sin permiso. No lo hace. Esa vez."
    elif pid == "sable":
        show sable neutral at sprite_prota_dialogo
        sable "Tus herramientas están desafiladas. Todas."
        bram "Ya lo sé."
        sable "Entonces déjame."
        "Pasa la tarde afilando. Bram prueba una hoja, corta un pelo en el aire y asiente una sola vez. Para él, es una ovación."

    hide mira
    hide dorian
    hide theron
    hide wren
    hide elyra
    hide sable
    "Al final del día, la forja está más limpia, el carbón más bajo y las manos más negras."
    bram "Mañana hay más. El trabajo no se acaba porque uno se canse."
    p "¿Y tú cuándo descansas?"
    bram "Cuando el fuego se apaga."
    $ _primera_companero = cabana_aplicar_afinidad("trabajar", pid, 1, especial=True)
    if cabana_marcar_actividad("trabajar", "bram"):
        $ modificar_afinidad("bram", 1)
    if _primera_companero:
        "Bram te mira de reojo mientras recoge. No dice que hayas hecho bien en traer a alguien. Tampoco hace falta."
    hide bram
    $ cabana_cerrar_tanda()
    return


label cabana_act_fisico(pid):
    if flags.get("cabana_mejora_entrenamiento", False):
        scene bg_costa_cabana
        "El área cubierta junto a la cabaña huele a tierra apisonada y a madera nueva. La diana del fondo tiene más agujeros que centro."
    else:
        scene bg_costa_cabana
        "El claro junto a la cabaña no es un campo de entrenamiento, pero tiene suelo firme y nadie a quien molestar."
    if pid == "dorian":
        show dorian feliz at sprite_dialogo
        dorian "Diez vueltas. El que llegue último prepara el agua."
        p "Siempre ganas tú."
        dorian "Por eso lo propongo."
        "Ganas la primera vuelta por sorpresa. Él gana las dos siguientes. En la última, afloja el paso para que lleguéis juntos y luego lo niega."
        if afinidad.get("dorian", 0) >= 20:
            dorian "No estás tan mal. Para ser el que se cae de los muros."
            p "Eso fue una vez."
            dorian "Fueron tres."
    elif pid == "sable":
        show sable neutral at sprite_dialogo
        sable "No golpees fuerte. Golpea antes."
        p "¿Y si no puedo?"
        sable "Entonces golpea después. Pero no te quedes quieto."
        "Te desarma tres veces. La cuarta te deja el palo y se pone en guardia con las manos."
        sable "Otra vez."
        "Aprendes más en una tarde con ella que en un mes de golpear sacos."

    hide dorian
    hide sable
    if cabana_aplicar_afinidad("fisico", pid, 1, especial=True):
        "Termináis sentados en el suelo, sin aire y sin ganas de hablar. Es una buena forma de terminar una tarde."
    else:
        "El cuerpo ya conoce el ejercicio. La conversación también."
    $ cabana_cerrar_tanda()
    return


label cabana_act_magia(pid):
    scene bg_costa_cabana
    "El claro está lo bastante lejos de la casa como para que un error no queme nada importante. Eso incluye a la casa."
    if pid == "mira":
        show mira neutral at sprite_dialogo
        mira "No es fuerza. Es acuerdo. El agua no te obedece si la empujas."
        p "¿Y si la empujo?"
        mira "Entonces te empuja de vuelta."
        "La esfera de agua tiembla entre tus manos. Mira la sostiene desde abajo, sin tocarla. Cuando por fin se queda quieta, sonríe."
        mira "Otra vez. Sin apretar los dientes."
    elif pid == "theron":
        show theron neutral at sprite_dialogo
        theron "El círculo está torcido. Un círculo torcido no falla: se apaga. Y apagarse es peor que fallar."
        p "¿Por qué?"
        theron "Porque no sabes cuándo va a volver a encenderse."
        "Corrige tu postura con dos dedos en el hombro. La runa arde recta. Theron la mira como si acabara de resolver un problema que llevaba años esperando."

    hide mira
    hide theron
    if cabana_aplicar_afinidad("magia", pid, 1, especial=True):
        "La magia no sale perfecta. Sale tuya. Eso parece bastar por hoy."
    else:
        "Repetís el ejercicio hasta que el sol baja. La magia sigue siendo difícil, pero menos extraña."
    $ cabana_cerrar_tanda()
    return


label cabana_act_patrullar(pid):
    scene bg_muralla_ciudadela
    "La muralla está fría incluso de día. Desde arriba, las calles parecen un mapa que alguien ha dibujado con prisa."
    show elyra feliz at sprite_dialogo
    elyra "Mira esa azotea. Hace dos años había un tendedero. Ahora hay un gallo."
    p "¿Y eso es importante?"
    elyra "Todo cambia. Si no miras, te pierdes el cambio."
    "Camináis sin rumbo fijo. Elyra señala tejados, callejones y una ventana que alguien ha pintado de azul. No hay peligro. Eso también es patrullar."
    if afinidad.get("elyra", 0) >= 20:
        elyra "Cuando era más joven, no me quedaba en ningún sitio el tiempo suficiente para ver qué cambiaba."
        p "¿Y ahora?"
        elyra "Ahora hay una puerta que se cierra por la noche. Me está costando acostumbrarme."
        p "¿En el buen sentido?"
        elyra "En el único que importa."
    hide elyra
    if cabana_aplicar_afinidad("patrullar", pid, 1, especial=True):
        "Volvéis cuando el sol ya está bajo. La ciudad sigue igual y, sin embargo, no del todo."
    else:
        "Otra ronda. Otra ciudad que cambia sin pedir permiso."
    $ cabana_cerrar_tanda()
    return


label cabana_act_biblioteca(pid):
    scene bg_biblioteca
    "La biblioteca huele a papel viejo y a polvo de piedra. Las lámparas están encendidas aunque fuera todavía hay luz."
    if pid == "wren":
        show wren neutral at sprite_dialogo
        wren "Necesito el tratado de fiebres de la estantería del fondo. El que tiene la cubierta rota."
        p "¿Y si no está?"
        wren "Entonces lo habrá cogido alguien que no sabe lo que tiene."
        "Lee durante horas. En un momento dado, se queda dormida sobre el libro. Le pones la capa por encima. Cuando despierta, finge que no se ha dormido y sigue leyendo."
        if afinidad.get("wren", 0) >= 20:
            wren "No se lo digas a Ralf. Se preocupa."
            p "¿Por qué te preocupas tú por él?"
            wren "Porque alguien tiene que hacerlo."
    elif pid == "theron":
        show theron feliz at sprite_dialogo
        theron "Este manuscrito tiene un error. Aquí. En la tercera columna."
        p "¿Y eso es bueno?"
        theron "Es excelente. Significa que alguien lo copió mal y que yo puedo demostrarlo."
        "Te explica el error durante diez minutos. Entiendes la mitad. La otra mitad la entiendes por cómo se le ilumina la cara."
        theron "Si esto llega a Occam, se va a atragantar con su propio té."
        p "¿Y eso te hace feliz?"
        theron "Mucho."
    hide wren
    hide theron
    if cabana_aplicar_afinidad("biblioteca", pid, 1, especial=True):
        "Salís con más preguntas que respuestas. Para algunos, eso es un buen día."
    else:
        "Las páginas se acumulan. Las respuestas también, aunque no siempre sean las que buscabais."
    $ cabana_cerrar_tanda()
    return


label cabana_habitacion_hombres:
    if not flags.get("cabana_mejora_hombres", False):
        return
    while True:
        scene bg_ladrones_dormitorio
        "La puerta nueva todavía huele a resina. Al otro lado, el almacén es un cuarto con cuatro camas, un baúl y una ventana pequeña que da al barranco."
        call screen campana_lista_opciones("Habitación de los hombres", cabana_habitacion_hombres_opciones())
        if not _return:
            return
        if _return == "dormir":
            call cabana_dormir_habitacion
            return
        $ _pid = _return
        call cabana_hab_hombre(_pid)


label cabana_hab_hombre(pid):
    if pid == "dorian":
        show dorian neutral at sprite_dialogo
        "Dorian está sentado en la cama, afilando un cuchillo que no necesita afilar."
        dorian "Si alguna vez llego a caballero, quiero una habitación como esta. Pequeña. Con una puerta."
        p "¿No quieres un castillo?"
        dorian "Un castillo tiene demasiadas puertas. No sabes por dónde va a entrar la gente."
        if afinidad.get("dorian", 0) >= 20:
            dorian "¿Tú crees que sirvo para esto? Para ser el que se queda delante."
            p "Creo que ya lo haces."
            dorian "Eso no es lo mismo que servir."
            p "Para mí sí."
            "Sigue afilando. La hoja ya no puede estar más afilada."
        hide dorian
    elif pid == "theron":
        show theron neutral at sprite_dialogo
        "Theron escribe a la luz de una vela, con el cuaderno apoyado en la rodilla."
        theron "Esta habitación tiene una corriente de aire molesta. He calculado que entra por la junta de la ventana."
        p "¿Y no la cierras?"
        theron "Si la cierro, no puedo medirla."
        if afinidad.get("theron", 0) >= 20:
            theron "En la biblioteca hay silencio. Aquí hay gente. No sabía que iba a preferir lo segundo."
            p "Puedes quedarte."
            theron "Ya lo estoy haciendo."
        hide theron
    $ _primera = cabana_marcar_actividad("hab_hombres", pid)
    if _primera:
        $ modificar_afinidad(pid, 1)
        $ agregar_diario("Compartí un rato en la habitación de los hombres con %s." % nombre_personaje(pid))
    return


label cabana_habitacion_mujeres:
    if not flags.get("cabana_mejora_mujeres", False):
        return
    while True:
        scene bg_ladrones_dormitorio
        "La ventana nueva deja entrar la luz del barranco. Hay cuatro camas, un clavo para las capas y una silla que nadie sabe de dónde ha salido."
        call screen campana_lista_opciones("Habitación de las mujeres", cabana_habitacion_mujeres_opciones())
        if not _return:
            return
        if _return == "dormir":
            call cabana_dormir_habitacion
            return
        if _return == "madres1":
            call cabana_madres_1
            return
        if _return == "madres2":
            call cabana_madres_2
            return
        if _return == "madres3":
            call cabana_madres_3
            return
        $ _pid = _return
        call cabana_hab_mujer(_pid)


label cabana_hab_mujer(pid):
    if pid == "mira":
        show mira neutral at sprite_dialogo
        "Mira está sentada en el borde de la cama, con el pelo recogido y una lista de nombres en la mano."
        mira "Mañana tengo que revisar a los del barrio. Si me olvido de alguien, recuérdamelo."
        p "Te olvidas de ti."
        mira "Esa no está en la lista."
        if afinidad.get("mira", 0) >= 20:
            mira "Quédate un momento. No para hablar. Solo para que la habitación no esté tan vacía."
            "Te sientas. Ella sigue escribiendo. La pluma se mueve más despacio."
        hide mira
    elif pid == "elyra":
        show elyra feliz at sprite_dialogo
        "Elyra está tumbada en la cama, con las botas puestas y los pies fuera."
        elyra "He dormido en posadas, en árboles y una vez en un tejado. Esto es mejor."
        p "¿Por qué?"
        elyra "Porque hay una puerta. Y porque al otro lado hay gente que se preocupa si no vuelvo."
        if afinidad.get("elyra", 0) >= 20:
            elyra "No se lo digas a Mira. Me va a poner una manta y no pienso discutir."
            p "¿Vas a dejar que te la ponga?"
            elyra "Ya lo he dejado. No lo ha visto."
        hide elyra
    elif pid == "sable":
        show sable neutral at sprite_dialogo
        "Sable está sentada en el suelo, con la espalda contra la cama y la espada al lado."
        sable "La cama es blanda. No me acostumbro."
        p "Puedo traer una tabla."
        sable "No. Ya me acostumbraré."
        if afinidad.get("sable", 0) >= 20:
            sable "En otros sitios dormía con una mano en el arma. Aquí no."
            p "¿Es bueno?"
            sable "Es distinto. Aún no sé si es bueno."
        hide sable
    elif pid == "wren":
        show wren triste at sprite_dialogo
        "Wren está sentada en la cama con una manta sobre los hombros y los ojos cerrados."
        wren "Ralf duerme mejor en la posada. Aquí hay demasiado ruido."
        p "¿Quieres volver?"
        wren "No. Quiero que él esté bien. Yo puedo dormir en cualquier sitio."
        if afinidad.get("wren", 0) >= 20:
            "Se queda dormida sentada. La acompañas a la almohada sin despertarla y apagas la vela."
            wren "Gracias."
            p "¿Estabas despierta?"
            wren "Ya no."
        hide wren
    $ _primera = cabana_marcar_actividad("hab_mujeres", pid)
    if _primera:
        $ modificar_afinidad(pid, 1)
        $ agregar_diario("Compartí un rato en la habitación de las mujeres con %s." % nombre_personaje(pid))
    return


label cabana_dormir_habitacion:
    $ restaurar_grupo()
    $ dormir_una_tanda()
    "La casa se queda en silencio. Alguien apaga la última lámpara. Por una vez, nadie tiene que hacer guardia."
    return


# ── Escenas de Mira y Elyra: cada una es madre de la otra en un registro distinto ──

label cabana_madres_1:
    $ flags["cabana_madres_1"] = True
    scene bg_ladrones_dormitorio
    "La puerta de la habitación de las mujeres está entreabierta. Dentro, el suelo es un campo de batalla: botas, flechas, una taza sin dueño y una capa sobre la lámpara."
    show elyra sorprendido at sprite_dialogo
    elyra "Estaba ordenando."
    show mira neutral at sprite_prota_dialogo
    mira "No. Estabas buscando algo y te distrajiste."
    elyra "Eso también es ordenar."
    "Mira aparta una flecha de la almohada con dos dedos, como si fuera una prenda interior."
    mira "¿Cuándo comiste?"
    elyra "Ayer. O anteayer. El tiempo es una convención."
    mira "Siéntate."
    elyra "¿Vas a regañarme?"
    mira "Voy a peinarte. Regañarte lo dejo para cuando termines de comer."
    "Elyra se sienta en el borde de la cama. No protesta de verdad. La persona que nunca se queda quieta se queda quieta para Mira."
    "Mira le separa el pelo con los dedos y empieza a trenzarlo. No hay espejo. No hace falta."
    elyra "Tienes manos de boticaria."
    mira "Y tú el pelo de alguien que ha dormido con la ventana abierta."
    elyra "Me gusta el viento."
    mira "Ya. Y a mí me gusta que no te lo lleves a la cama."
    "Cuando termina, Mira le deja una trenza floja y le pone delante un plato de pan y queso."
    p "¿Y yo?"
    mira "Tú puedes esperar. Ella lleva dos días sin sentarse."
    elyra "No es verdad."
    mira "Come."
    "Elyra come. Mira finge que no la está mirando."
    hide elyra
    hide mira
    $ modificar_afinidad("mira", 1)
    $ modificar_afinidad("elyra", 1)
    $ agregar_diario("Mira le peleó el pelo a Elyra y la obligó a cenar. Ninguna de las dos lo llamó cuidar.")
    $ restaurar_grupo()
    $ dormir_una_tanda()
    return


label cabana_madres_2:
    $ flags["cabana_madres_2"] = True
    scene bg_sotano_bram
    "La cocina está a oscuras. Una lámpara pequeña ilumina la mesa, donde Mira cuenta frascos por tercera vez."
    show mira neutral at sprite_dialogo
    mira "Doce. Deberían ser doce."
    p "Son doce."
    mira "Entonces por qué me salen once."
    show elyra feliz at sprite_prota_dialogo
    elyra "Porque estás contando el mismo dos veces."
    mira "No he dormido lo suficiente para tu lógica."
    elyra "Ya sé. Ven."
    mira "¿Adónde?"
    elyra "A bailar mal en la cocina. Sin música, para no despertar a nadie."
    "Mira la mira como si le hubiera propuesto saltar de un tejado."
    mira "No sé bailar."
    elyra "Mejor. Así no hay expectativas."
    "Elyra le quita el frasco de la mano y se lo deja en la mesa. Le pone una mano en la cintura y la otra en el hombro."
    elyra "Uno. Dos. Uno. Dos."
    "Mira pisa el pie de Elyra. Elyra no se queja. Mira vuelve a pisarlo. Elyra se ríe."
    mira "Esto es ridículo."
    elyra "Sí."
    mira "Mañana tengo que..."
    elyra "Tienes dieciocho años, Mira. Puedes querer cosas que no sirvan para nada."
    "Mira se queda callada. Sigue el paso."
    mira "Eso lo dices porque nunca has tenido que..."
    elyra "Precisamente."
    "No explica qué. No hace falta. Elyra ha enterrado a más gente de la que Mira ha curado."
    "Bailan hasta que la lámpara se queda sin aceite."
    mira "Mañana contaré otra vez."
    elyra "Mañana. Ahora duerme."
    hide mira
    hide elyra
    $ modificar_afinidad("mira", 2)
    $ modificar_afinidad("elyra", 1)
    $ agregar_diario("Elyra sacó a bailar a Mira en la cocina para que dejara de contar frascos. Funcionó.")
    $ restaurar_grupo()
    $ dormir_una_tanda()
    return


label cabana_madres_3:
    $ flags["cabana_madres_3"] = True
    scene bg_ladrones_dormitorio
    "Mira está sentada en el suelo, contra la cama, con un frasco vacío entre las manos. No llora. Eso es lo peor."
    show mira triste at sprite_dialogo
    mira "Esta tarde murió una mujer del barrio. Tenía la misma edad que mi madre."
    p "Hiciste todo lo que sabías."
    mira "Le dije que iba a estar bien."
    p "No mentiste. Lo intentaste."
    mira "Eso no cura a nadie."
    "No tienes respuesta. Te sientas en el suelo con ella."
    show elyra neutral at sprite_prota_dialogo
    "Elyra aparece en la puerta. No hace un chiste. No le da consejos. No la saca a bailar."
    "Se sienta al otro lado y le sostiene la mano."
    elyra "Cuando murió Belios, yo tenía ciento sesenta años. Pensé que ya sabía cómo se hacía."
    mira "¿Y?"
    elyra "No se hace. Se sigue."
    "Mira aprieta la mano. Elyra no la suelta."
    elyra "No tienes que ser la que cura hoy."
    mira "Si no soy esa, no sé qué soy."
    elyra "Ya lo averiguarás. Ahora solo tienes que estar sentada."
    "Se quedan así hasta que la lámpara se apaga."
    p "¿Queréis que me quede?"
    elyra "Trae una manta. Dos."
    "Cuando vuelves, Mira tiene la cabeza apoyada en el hombro de Elyra. Ninguna de las dos está durmiendo."
    hide mira
    hide elyra
    $ modificar_afinidad("mira", 2)
    $ modificar_afinidad("elyra", 2)
    $ agregar_diario("Mira se derrumbó por una paciente que no pudo salvar. Elyra no la consoló con palabras: se quedó sentada con ella.")
    $ restaurar_grupo()
    $ dormir_una_tanda()
    return
