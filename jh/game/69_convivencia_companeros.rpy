# Momentos cotidianos del reparto, autorizados por el autor el 11/10/2026.
default convivencia_momentos = {}
default convivencia_ultima_noche = None

init 975 python:
    CONVIVENCIA_ESCENAS = [
        {"id":"mar_guardia", "contexto":"barco", "reparto":("sable","elyra"), "etapas":{"sable":2}},
        {"id":"mar_frascos", "contexto":"barco", "reparto":("mira","wren")},
        {"id":"aire_costa", "contexto":"avion", "reparto":("elyra","theron")},
        {"id":"aire_nombre", "contexto":"avion", "reparto":("sable","mira"), "etapas":{"sable":2}},
        {"id":"casa_tazas", "contexto":"casa_elyra", "reparto":("elyra","wren")},
        {"id":"casa_regreso", "contexto":"casa_elyra", "reparto":("elyra","wren"), "etapas":{"elyra":4}, "previa":"casa_tazas"},
        {"id":"casa_relevo", "contexto":"casa_wren", "reparto":("sable","wren")},
        {"id":"posada_baile", "contexto":"posada", "reparto":("mira","elyra")},
        {"id":"posada_mapa", "contexto":"posada", "reparto":("sable","dorian"), "flag":"dorian_formacion_regreso"},
        {"id":"refugio_mantas", "contexto":"refugio_aldea", "reparto":("sable","elyra")},
        {"id":"casa_silla", "contexto":"casa_elyra", "reparto":("elyra","theron")},
        {"id":"casa_cucharas", "contexto":"casa_wren", "reparto":("mira","wren","dorian"), "flag":"dorian_formacion_regreso"},
        {"id":"posada_pastel", "contexto":"posada", "reparto":("mira","sable","elyra")},
        {"id":"refugio_ronquidos", "contexto":("refugio_aldea","posada"), "reparto":("dorian","theron")},
        {"id":"familia_remo", "contexto":"familia_sable", "reparto":("sable","marek"), "etapas":{"sable":4}},
        {"id":"madre_escucha", "contexto":"familia_elyra", "reparto":("elyra","alindras"), "etapas":{"elyra":4}},
        {"id":"cena_cocineros", "contexto":("casa_elyra","casa_wren","posada","refugio_aldea"), "reparto":("sable","wren","dorian","theron","elyra")},
        {"id":"posada_samurai", "contexto":"posada", "reparto":("sable","prota"), "etapas":{"sable":2}},
        {"id":"posada_manolimpia", "contexto":"posada", "reparto":("sable","prota"), "etapas":{"sable":2}},
        {"id":"posada_gorrak", "contexto":"posada", "reparto":("sable","gorrak"), "etapas":{"sable":2}},
        {"id":"posada_calles", "contexto":"posada", "reparto":("sable","prota"), "etapas":{"sable":2}},
    ]

    def convivencia_contexto_noche(nodo):
        if nodo in ('taberna_marta','posada_marta'):
            return 'posada'
        if nodo == "lum_casa_elyra" and store.flags.get("elyra_casa_visitada") and campana_disponible("elyra"):
            return "casa_elyra"
        if nodo == "rov_casa_wren" and store.flags.get("ralf_traslado_rovena") and campana_disponible("wren"):
            return "casa_wren"
        if nodo == "escuela_aldenbrock":
            return "refugio_aldea"
        if nodo == "barco_camarotes" and store.barco_estado.get("estado") == "operativo":
            return "barco"
        if NODOS.get(nodo,{}).get("servicio") == "posada":
            return "posada"
        return None

    def convivencia_elegible(escena, contexto):
        if asalto_en_curso() or store.combate_actual is not None:
            return False
        contextos = escena["contexto"]
        if isinstance(contextos, str): contextos = (contextos,)
        if contexto not in contextos or escena["id"] in store.convivencia_momentos:
            return False
        if contexto == "barco" and store.barco_estado.get("estado") != "operativo": return False
        if contexto == "avion" and not store.avion_estado.get("habilitado"): return False
        if contexto in ("casa_elyra", "casa_wren", "posada", "refugio_aldea") and convivencia_contexto_noche(store.current_node) != contexto:
            return False
        if contexto == "familia_sable" and store.current_node != "wyn_casa_orin": return False
        if contexto == "familia_elyra" and store.current_node != "slv_alindras": return False
        for pid in escena["reparto"]:
            if not campana_disponible(pid, pid in ARQUETIPOS) or store.caidos.get(pid,0):
                return False
        for pid, etapa in escena.get("etapas",{}).items():
            if store.arc_stage.get(pid,0) < etapa: return False
        if escena.get("flag") and not store.flags.get(escena["flag"]): return False
        previa = escena.get("previa")
        if previa and (previa not in store.convivencia_momentos or store.dia <= store.convivencia_momentos[previa]):
            return False
        return True

    CONVIVENCIA_PROBABILIDAD_NOCHE = .35

    def convivencia_sorteo_noche():
        return renpy.random.random()

    def convivencia_elegir(contexto, nocturno=False):
        elegibles = [s["id"] for s in CONVIVENCIA_ESCENAS if convivencia_elegible(s,contexto)]
        if not elegibles: return None
        if nocturno:
            ultima = store.convivencia_ultima_noche
            if ultima is not None and store.dia <= ultima + 1:
                return None
            if convivencia_sorteo_noche() >= CONVIVENCIA_PROBABILIDAD_NOCHE:
                return None
            return renpy.random.choice(elegibles)
        return elegibles[0]

    _convivencia_acciones_previas = acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones = list(_convivencia_acciones_previas(nodo))
        if not campana_activa(): return acciones
        if convivencia_contexto_noche(nodo) in ("casa_elyra","casa_wren","refugio_aldea"):
            texto = "Pasar la noche en el refugio provisional" if nodo == "escuela_aldenbrock" else "Pasar la noche en casa"
            acciones.append((texto, "convivencia_descansar_casa"))
        if nodo == "wyn_casa_orin" and convivencia_elegir("familia_sable"):
            acciones.append(("Sable y Marek · Arreglar un remo", "convivencia_familia_sable"))
        if nodo == "slv_alindras" and convivencia_elegir("familia_elyra"):
            acciones.append(("Elyra y Alindras · Conversar sin prisa", "convivencia_familia_elyra"))
        return acciones

label convivencia_descansar_casa:
    $ _conv_contexto_casa = convivencia_contexto_noche(current_node)
    if not campana_activa() or _conv_contexto_casa not in ("casa_elyra","casa_wren","refugio_aldea"):
        return
    menu:
        "Quedarnos hasta la mañana":
            if _conv_contexto_casa == "refugio_aldea":
                "El grupo aparta un rincón de la escuela abandonada y extiende sus mantas para pasar la noche."
            $ bloque = "noche"
            call convivencia_momento(_conv_contexto_casa, nocturno=True)
            $ restaurar_grupo()
            $ avanzar_hasta_manana()
            $ renpy.save("auto-1")
            "Al amanecer, el grupo recoge sus cosas."
        "Seguir el camino":
            pass
    return

label convivencia_familia_sable:
    call convivencia_momento("familia_sable")
    return

label convivencia_familia_elyra:
    call convivencia_momento("familia_elyra")
    return

label convivencia_momento(contexto, nocturno=False):
    $ renpy.dynamic("_conv_id", "kael_presente_dialogo")
    $ _conv_id = convivencia_elegir(contexto, nocturno=nocturno)
    if _conv_id is None:
        return False
    $ kael_presente_dialogo = False
    if contexto == "barco":
        scene bg_barco_camarotes
    elif contexto == "avion":
        scene bg_quazelia
    else:
        scene expression NODOS[current_node]["bg"]
    if _conv_id == "mar_guardia":
        "En el camarote, Sable revisa el pestillo antes de sentarse. Elyra deja una taza junto a ella."
        elyra "¿Estás esperando a alguien o impidiendo que entre todo el mundo?"
        sable "Las dos cosas, si puedo."
        "Una sacudida del casco hace rodar la taza. Elyra la atrapa."
        sable "Me toca revisar la cubierta. Vigila este lado hasta que vuelva."
        elyra "¿Quieres que mire la puerta o que adivine qué te preocupa?"
        sable "La puerta. Si algo cambia, avísame."
        elyra "Eso puedo hacerlo."
        "Cuando Sable regresa, la taza sigue caliente. Elyra le señala el pestillo, que continúa cerrado."
        sable "Gracias. El siguiente turno lo cubro yo. Tú termina lo que estabas haciendo."
        elyra "Estaba disfrutando de estar sentada. Tengo bastante práctica."
    elif _conv_id == "mar_frascos":
        "Mira sujeta una bandeja mientras Wren cuenta los frascos vacíos."
        mira "Podemos revisar lo que falta cuando lleguemos. El barco ya contó dos en el suelo."
        wren "Si la dejamos aquí, alguien va a sentarse encima."
        mira "La guardo yo. Siéntate tú donde pensaba sentarse ese alguien."
        "Wren retiene la bandeja un instante antes de entregársela."
        wren "Los pequeños van separados."
        mira "Ya los separé. Puedes mirar por la ventana sin darme otro trabajo."
        wren "Me estaba quedando sin ideas."
        "Mira sonríe mientras cierra la bolsa. Wren se acomoda junto a la ventana."
    elif _conv_id == "aire_costa":
        "Durante el vuelo, Elyra observa la costa por la ventanilla. Theron comprueba el rumbo."
        elyra "Esa curva parece una cuchara. Antes había un paso más cerca del agua; la marea lo cubría por la tarde."
        theron "El mapa lo marca como terreno firme."
        elyra "Anota la marea. Una vez me tocó volver descalza por ahí."
        "Theron añade la observación sin apartarse de su puesto."
        theron "¿Qué hacías tan cerca del agua?"
        elyra "Había música al otro lado. Valió la pena. Las botas tardaron tres días en secarse."
        theron "Eso no va en el mapa."
        elyra "Lástima. Era la parte que mejor recordaba."
    elif _conv_id == "aire_nombre":
        "Mira prepara unas notas del grupo durante el vuelo. Sable reconoce su nombre en una línea."
        mira "Anoté que antes tenías el Don de Sombra. Si pasa algo, quiero saber con qué contamos."
        sable "Entonces anota lo que puedo hacer ahora. Leer una apertura, cubrir una retirada, pelear sin Don."
        "Mira tacha la primera línea y deja espacio para la nueva."
        mira "Dime si falta algo."
        sable "Mi nombre está bien. Sable."
        mira "También que prefieres que te pregunten antes de decidir por ti."
        sable "Eso debería estar en todas las páginas."
    elif _conv_id == "casa_tazas":
        "En casa de Elyra, Wren abre una alacena buscando dos tazas iguales."
        elyra "No las vas a encontrar. Esa tiene un asa nueva y la otra nunca la tuvo."
        wren "¿Puedo usar esta?"
        elyra "Claro. Lleva años esperando algo más interesante que polvo."
        "Wren le acerca una taza llena. Elyra se sienta antes de escoger qué comprarán para la cena."
        elyra "Quería salir esta noche. Me apetece escuchar música."
        wren "¿Y ahora?"
        elyra "También me apetece esto. Puedo terminar el té y luego decidir."
        wren "Avisa si vas a tardar. No conozco esta casa como tú."
        elyra "Te dejo una nota y te digo a qué hora espero volver. Si cambio de plan, busco cómo avisarte."
        "Elyra acerca papel y tinta en vez de apartar la conversación con otra broma."
    elif _conv_id == "casa_regreso":
        "Wren encuentra una carta junto a las tazas. Elyra seca un derrame con el borde de un paño."
        wren "¿Para tu madre?"
        elyra "Le cuento dónde estaremos y que quiero volver a tomar té con ella. Todavía no sé la fecha; también se lo digo."
        wren "¿Te preguntó por qué tardaste tanto en escribir?"
        elyra "Podría preguntarlo. Voy a tener que leer la respuesta igual."
        "Elyra termina de doblar la carta y vuelve a sentarse."
        elyra "Me sigue gustando irme a conocer cosas. Ahora también quiero que sepan de mí mientras estoy fuera."
        wren "¿Salimos por provisiones mañana?"
        elyra "Sí. Hay un puesto que quiero enseñarte. Y esta vez las tazas pueden esperar una noche sin nosotros."
    elif _conv_id == "casa_relevo":
        "Sable recoge dos platos de la mesa de Wren. Ella se levanta para ayudarla."
        sable "Puedo lavar esto. Si cambias de sitio las cosas, te pregunto."
        wren "El paño limpio está bajo la ventana."
        if flags.get("ralf_vivo", True) and campana_vivo("ralf"):
            wren "Voy a ver si Ralf necesita algo."
            sable "Después puedes sentarte. Cuando terminemos, me vendría bien que revises esta venda."
        else:
            "Wren mira el lugar donde guardó el cuaderno de Ralf y vuelve a dejar el plato."
            sable "Puedo quedarme a tu lado mientras termino. O dejarte espacio."
            wren "Quédate."
        "Sable coloca una silla cerca de la mesa. Wren se sienta y señala dónde está el paño."
        wren "Creí que no te gustaba pedir ayuda."
        sable "Con una venda que no alcanzo, me gusta bastante más que hacerlo mal."
    elif _conv_id == "posada_baile":
        "En la habitación de la posada, Mira aparta una silla y ensaya un paso. Elyra mueve la suya antes de que choque con ella."
        elyra "La silla no necesita aprender. Puedes empezar conmigo."
        mira "Solo el paso. Si te ríes, te toca enseñarlo más despacio."
        elyra "Me reiría aunque saliera bien. Me gusta bailar."
        "Mira vuelve a intentarlo. Esta vez llega al otro lado sin detenerse."
        mira "Quiero hacerlo con música de verdad. Y elegir yo el vestido."
        elyra "Buscamos un sitio cuando tengamos una tarde."
        mira "Y si quiero sentarme a mirar, me siento."
        elyra "Desde luego. Yo voy a seguir bailando hasta que me canse."
    elif _conv_id == "posada_mapa":
        "Dorian extiende el mapa sobre la cama. Sable señala un cruce antes de que él termine de marcar la ruta."
        sable "Yo cubriría la salida por aquí."
        dorian "Entonces el punto de reunión tiene que estar más atrás. ¿Te alcanza con una persona vigilando el otro lado?"
        sable "Sí. Que me avise si necesita moverse."
        "Dorian cambia la marca y le pasa el lápiz para que añada su recorrido."
        sable "Antes habrías dibujado una flecha enorme y dicho que te siguiéramos."
        dorian "Todavía quiero dibujarla. El oficial me hizo explicar qué pasaba después de la punta."
        sable "Puedes ponerla pequeña. Aquí sí sirve."
        "Dorian dibuja la flecha y deja espacio para las anotaciones de los demás."
    elif _conv_id == "refugio_mantas":
        "En el rincón de la escuela que usan como refugio, Elyra sujeta una manta mientras Sable remienda una esquina."
        elyra "Si tiras tanto, vamos a dormir bajo una cinta muy larga."
        sable "Sujeta más cerca."
        "Elyra acerca las manos. Sable afloja el hilo y comprueba la costura."
        elyra "¿Aprendiste esto viajando?"
        sable "Una manta que aguante otra noche sirve aunque nadie sepa quién la arregló."
        elyra "Mañana podemos desayunar fuera. Hay luz incluso en este patio."
        sable "Si hace frío, traes la manta. Voy a querer comprobar mi trabajo."
        "Elyra dobla el borde remendado hacia dentro. Las dos dejan sitio para otra cama."
    elif _conv_id == "casa_silla":
        "Theron examina una silla que cojea. Elyra le pasa una cuña de madera."
        theron "La pata tiene una unión interesante. Si la desmonto..."
        elyra "Si la desmontas, cenamos de pie. Prueba primero eso."
        "Theron coloca la cuña. La silla deja de moverse."
        theron "¿Siempre estuvo aquí?"
        elyra "En ese cajón. Mi padre la guardaba junto a las cosas que pensaba arreglar el fin de semana."
        theron "Entonces todavía podría mejorar la unión."
        elyra "Después de cenar. Puedes sentarte para pensarlo."
        "Theron se sienta con cuidado. Elyra empuja apenas el respaldo y él la mira."
        elyra "Prueba de campo. Parece que funciona."
    elif _conv_id == "casa_cucharas":
        "Mira busca una cuchara. Wren señala las bolsas que Dorian ordenó junto a la mesa."
        mira "¿Por qué está la sal entre los pañuelos?"
        wren "Dijo que iba a organizarlo para encontrar todo más rápido."
        mira "¿Por tamaño? ¿Por lo que usamos primero?"
        "Dorian entra con dos cucharas y una expresión demasiado satisfecha."
        dorian "Por orden alfabético. Pañuelos, pan, sal..."
        wren "Entre pan y sal falta bastante alfabeto."
        dorian "Estaba terminando."
        mira "Las cucharas también empiezan con otra letra."
        "Dorian deja una junto a cada plato."
        dorian "El sistema admite excepciones durante la cena."
        "Wren se ríe antes de apartar la bolsa de sal. Mira sirve el pan en lugar de seguir interrogándolo."
    elif _conv_id == "posada_pastel":
        "Mira y Sable hablan en voz baja mientras doblan sus mantas."
        mira "Elyra le dijo al encargado que solo iba a probar un poquito."
        sable "Lo vi. Un poquito de cada pastel."
        mira "Y se aprendió todos los nombres. Yo apenas recuerdo dónde dejó la llave."
        "Elyra entra con un plato y cierra la puerta con el pie."
        elyra "El de manzana es el mejor. ¿Qué me perdí?"
        sable "Estamos contando tus descubrimientos."
        elyra "Entonces les falta este. Traje para las tres."
        "Mira hace sitio al plato. Sable parte un trozo más pequeño de lo que Elyra considera una muestra suficiente."
        mira "¿Mañana vas a repetir la investigación?"
        elyra "Si aparecen resultados nuevos."
    elif _conv_id == "refugio_ronquidos":
        if contexto == "posada":
            $ renpy.say(None, ayuda_idioma("Dorian levanta la cabeza de su manta. Theron sigue despierto, mirando el techo de la habitación.","Dorian lifts his head from his blanket. Theron is still awake, staring at the ceiling of the room."))
        else:
            "Dorian levanta la cabeza de su manta. Theron sigue despierto, mirando el techo de la escuela."
        dorian "¿Escuchaste ese ruido?"
        theron "Sí. Se repetía a intervalos bastante regulares."
        dorian "¿Una puerta?"
        theron "Se detuvo cuando te despertaste."
        "Dorian vuelve a acomodar la manta, esta vez de lado."
        dorian "Entonces ya lo resolvimos."
        theron "Todavía quería comprobar si cambiaba de tono."
        dorian "Puedes investigar durmiendo."
        "Theron contiene una risa y apaga la lámpara. Dorian tarda un poco más en cerrar los ojos."
    elif _conv_id == "familia_remo":
        "Marek sostiene un remo mientras Sable prueba el borde reparado con los dedos."
        marek "Así se astilla. Antes lo sujetabas más abajo."
        sable "Ahora tengo las manos más grandes. Déjame probar."
        "Marek cambia su agarre para que ella pueda trabajar."
        sable "Sobre Geras. Quiero que me preguntes antes de intentar cuidarme por medio de otra persona."
        marek "Aunque no me guste la respuesta."
        sable "Especialmente entonces."
        "Marek asiente y espera a que Sable termine antes de revisar el borde."
        marek "¿Volvemos a pescar cuando puedas?"
        sable "Sí. Y la próxima conversación la empiezas tú. Yo ya empecé esta."
    elif _conv_id == "madre_escucha":
        "Alindras sirve té. Elyra sostiene la taza sin buscar otra cosa que hacer."
        elyra "Belios cambiaba las palabras de las canciones cuando no las recordaba. A veces arruinaba mis favoritas."
        alindras "¿Se lo decías?"
        elyra "Cada vez. Después me sorprendía cantándolas como él."
        "Alindras escucha hasta que Elyra vuelve a mirar la taza."
        elyra "Puedo contarte otra cosa de él. Pero quiero hablar también de lo que pasó entre nosotras."
        alindras "Te dije que corrías cuando algo dolía. Debí preguntarte qué necesitabas cuando volvías."
        elyra "Yo podría haberte avisado de dónde estaba. La próxima vez lo haré."
        "No acuerdan todas las respuestas. Elyra pregunta si queda más té y Alindras acerca la tetera."
    elif _conv_id == "cena_cocineros":
        "El grupo comparte una mesa mientras termina de preparar la cena. Dorian deja una papa a medio pelar junto a otras dos mucho más pequeñas."
        wren "La cáscara. Te pedí que quitaras la cáscara."
        dorian "Se resistía."
        sable "A mí no me des la olla. No sé cocinar. Puedo lavar lo que usen."
        "Wren reparte una sopa de verduras. Sable prueba una cucharada y mira el plato de Dorian."
        dorian "Está todo bien cocido. Sabe a comida de hospital."
        wren "No le puse condimentos. Están ahí; cada uno puede añadir lo que quiera."
        sable "Si añado algo sin saber, vamos a tener otro problema."
        elyra "Yo habría comprado algo hecho. O aceptado una invitación."
        dorian "¿Nunca aprendiste?"
        elyra "Nunca me interesó. Comía en casa ajena y siempre había algún hombre que quería invitarme a cenar. Me iba bastante bien."
        elyra "Durante los viajes encontraba fruta. Cocinar no llegó a convertirse en un problema."
        "Theron prueba una cucharada y abre sus notas antes de acercarse a los condimentos."
        theron "Seguí una receta para estas verduras. Después probé la mezcla aparte, con cantidades pequeñas."
        "Deja una porción condimentada junto a la olla. Sable la prueba primero."
        sable "Eso está muy bueno. ¿Cuándo aprendiste?"
        theron "Las recetas también tienen medidas, pasos y resultados que puedo repetir. Esta versión salió mejor que la anterior."
        dorian "Yo seguí un paso y casi me quedo sin papa."
        wren "[player_name!q] también cocina bien. En su casa lo hacía muchas veces."
        dorian "Sí. Si estuviera aquí, habría escondido las papas antes de darme un cuchillo."
        elyra "Entonces ya tenemos dos personas a las que aceptar una invitación."
        elyra "Puedes empezar alcanzándome los platos."
        "Elyra los reparte. Sable recoge los utensilios usados y Dorian aparta su última papa para que Wren le muestre cómo pelarla."
    elif _conv_id == "posada_samurai":
        "En la posada, Sable se sienta con la espalda a la pared. Observa la habitación como si midiera distancias."
        sable "Antes era samurái. Servía a un señor, seguía un código, creía que el Don me hacía invencible."
        p "¿Qué pasó?"
        sable "El Don se apagó. Mi señor cayó. Aprendí que la lealtad sin poder es solo una promesa cara."
        "Sable sirve dos copas. Te ofrece una sin ceremonia."
        sable "Ahora peleo por dinero y por costumbre. Y porque una buena pelea dice más de alguien que diez conversaciones."
        p "¿Y la ciudadela? ¿Qué dice esta pelea de ti?"
        sable "Que todavía estoy aquí. Que no necesito un Don para sostenerme. Que puedo elegir."
        "Bebe un trago. No aparta la mirada."
        sable "La próxima vez que dudes de lo que puedes hacer, acuérdate de esta noche."
        "Sable se levanta. Recoge las copas. No limpia el derrame."
        sable "Mañana hay pelea en el coliseo. Si quieres verme ganar, llega temprano."
        "Sale sin despedirse. La puerta se cierra con un golpe seco."
        "Sabes que volverá. Eso es lo único que ella no dice."
    elif _conv_id == "posada_manolimpia":
        "Sable extiende la mano sobre la mesa. Los guantes están apoyados en la silla, limpios y ordenados."
        sable "Cuando perdí el Don, pensé que había perdido todo. La sombra era mi escudo, mi ventaja, mi identidad."
        p "¿Y ahora?"
        sable "Ahora mis manos son suficientes. No necesito magia para esquivar, leer un golpe o devolverlo."
        "Cierra el puño. Los nudillos están curtidos, no decorados."
        sable "La Mano Limpia no es un estilo. Es lo que queda cuando te quitan todo lo demás."
        p "¿Eso te enseña algo?"
        sable "Que el poder que depende de otro se va con él. El que nace de tu cuerpo, nadie te lo quita."
        "Vuelve a ponerse los guantes. El gesto es preciso, sin desperdicio."
        sable "Mañana, si quieres, te enseño a caer sin romperte. Es lo primero que aprende cualquiera que pierde."
        "Se levanta. Se pone el abrigo. En la puerta, se detiene."
        sable "No es magia. Es solo hueso, músculo y saber dónde no estar."
        "Y algo más: saber que te pueden seguir quitando. Y elegir levantarte igual."
    elif _conv_id == "posada_gorrak":
        "Gorrak ocupa dos sillas. Sable se sienta en la mesa, con los pies en el banco."
        gorrak "¿Viste el entrenamiento de los nuevos? Uno de ellos es rápido. Otro es fuerte. Ninguno sabe hacer las dos cosas."
        sable "Entonces pégate con el rápido. Yo me encargo del fuerte."
        gorrak "Eso es fácil. El fuerte siempre cae."
        sable "Sí. Pero te hace sudar mientras cae. Y el rápido se aburre esperando."
        "Gorrak rueda los ojos. Sable apenas sonríe."
        sable "¿Sabes por qué seguimos siendo amigos? Porque nunca me has ganado una apuesta."
        gorrak "Eso no es verdad. Te gané la de los escorpiones."
        sable "Yo te dejé ganar. Estabas apostando tu capa y me dio pena."
        gorrak "¿Sí? Entonces la próxima apuesta es tu espada."
        sable "Tú no sabes afilarla. Ni cómo sostenerla."
        "Los dos ríen. La conversación sigue, más parecida a un combate amistoso que a una charla."
        "Cuando Gorrak se va, Sable se queda mirando la puerta."
        sable "Es ruidoso. Insoportable. Buen amigo."
        "Se sirve otra copa. No brinda."
    elif _conv_id == "posada_calles":
        "En la habitación de la posada, Sable dibuja un mapa sencillo en la servilleta. Calles, plazas, rutas."
        sable "La ciudadela tiene tres niveles. Los que mandan arriba, los que trabajan en el medio, y los que limpian abajo."
        p "¿Y tú dónde estás?"
        sable "En todos. Por eso conozco los atajos."
        "Señala un punto cerca del mercado."
        sable "Aquí puedes comprar sin que te cobren el impuesto de la guardia. Aquí, el pan cuesta la mitad después de las seis."
        "Otro punto, cerca del muelle."
        sable "Aquí nunca preguntan por nombres. Aquí siempre preguntan. Elige según cuánto quieras ser invisible."
        p "¿Por qué me enseñas esto?"
        sable "Porque tú también estás aprendiendo a sobrevivir. Y porque prefiero que vivas."
        "Doble la servilleta y la guarda. No ofrece más detalles."
        sable "Mañana te enseño el resto. Si sigues aquí."
        "Se levanta. Se pone el abrigo."
        sable "No te acostumbres a que te cuente cosas. Esto no es confianza. Es... estrategia."
        "Pero vuelve a mirar la servilleta antes de salir. Y sonríe. Solo un poco."
    $ convivencia_momentos[_conv_id] = dia
    if nocturno:
        $ convivencia_ultima_noche = dia
    scene expression NODOS[current_node]["bg"]
    return True

# Without Kael, two companions share the full scene instead of stacking left.
init 1275 python:
    _conv_posiciones_antes=posiciones_reparto_dialogo
    def posiciones_reparto_dialogo(reparto):
        if (getattr(store,'_conv_id',None) and not store.kael_presente_dialogo
                and 'p' not in reparto and len(reparto)>1
                and all(pid in ('mira','dorian','theron','wren','elyra','sable') for pid in reparto)):
            posiciones={pid:config.screen_width*(i+.5)/len(reparto) for i,pid in enumerate(reparto)}
            posiciones.update(store.puesta_dialogo)
            return posiciones
        return _conv_posiciones_antes(reparto)
