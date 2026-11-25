# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 21_aldenbrock_dialogos.rpy
#  Diálogos de todos los NPCs de Aldenbrock
# ════════════════════════════════════════════════════════════════

label dialogo_bram:
    if not flags.get("bram_cumpleanos_hablado", False):
        $ flags["bram_cumpleanos_hablado"] = True
        bram feliz "Ya era hora de que bajaras. Feliz cumpleaños, hijo."
        "Bram aparta una hoja recién terminada y limpia el hollín de sus manos en el delantal."
        bram "Hoy no voy a elegir por ti. Ya tienes edad para decidir qué Don quieres perseguir."
        bram "Habla con la gente. Cada portador te va a vender su elemento como si fuera el único que sirve para algo."
        bram "Escúchalos. Después decide por ti mismo."
    else:
        if flags.get("bram_saludo_dia", -1) != dia:
            $ flags["bram_saludo_dia"] = dia
            if bloque == "mañana":
                bram "Buenos días, hijo. La forja ya está caliente; si necesitas algo, dilo."
            elif bloque == "tarde":
                bram "Buenas, [player_name!q]. Día largo, pero todavía queda trabajo útil."
            else:
                bram "Buenas noches. A esta hora se baja el ritmo, por fin."
        elif player_don is not None:
            bram "¿Cómo te estás acostumbrando a tu Don, hijo?"
        else:
            bram "¿Ya decidiste qué camino quieres tomar, hijo?"
    if not flags.get("bram_etapa1", False):
        $ flags["bram_etapa1"] = True
        call bram_etapa1
    if not flags.get("arma_inicial", False):
        bram "Antes de que salgas a demostrar nada, elige un arma. No todos pelean igual, y quiero que empieces con algo que encaje contigo."
        bram "No mires cuál parece más impresionante. Piensa en cómo te mueves, qué distancia quieres y cuánto castigo estás dispuesto a aguantar."
        menu:
            "Espada — Corte (FUE +4, AGI +2)":
                $ arma_bram = "corte"
                bram "Espada. Equilibrada, rápida y directa. Buena elección si quieres fuerza sin volverte lento."
            "Lanza — Punzante (FUE +2, PER +4)":
                $ arma_bram = "punzante"
                bram "Lanza. Alcance y precisión. Te va a premiar si aprendes a leer al enemigo."
            "Maza — Mazas (FUE +5, DEF +2)":
                $ arma_bram = "mazas"
                bram "Maza. Menos elegante, más segura. Golpeas fuerte y aguantas mejor."
            "Hacha — Impacto (FUE +6, VIT +2)":
                $ arma_bram = "impacto"
                bram "Hacha. Su cabeza concentra el golpe en el filo: exige un movimiento firme y saber cuándo atacar. Esta te da más fuerza y vitalidad. La maza, en cambio, favorece la fuerza y la defensa."
        $ armas_poseidas.append(arma_bram) if arma_bram not in armas_poseidas else None
        $ flags["arma_inicial"] = True
        bram feliz "Ya es tuya. Puedes equiparla desde la mochila, o seguir peleando a puño limpio."
        $ agregar_diario("Bram me dejó elegir mi primera arma por mi cumpleaños. Insistió en que eligiera por cómo peleo, no por cuál se ve mejor colgada en una pared.")
        if not flags.get("espada_para_soldado", False) and not flags.get("espada_soldado_entregada", False):
            $ flags["espada_para_soldado"] = True
            "Bram señala la otra hoja sobre el banco: la que terminaron juntos esa mañana."
            bram "Y esa no es tuya. Llévasela al soldado del campo de entrenamiento."
            bram "De paso, habla con la gente. Si vas a elegir un Don, por lo menos entérate de qué estás eligiendo."
            $ agregar_diario("Bram me pidió llevar al soldado la espada que terminamos juntos y me recomendó hablar con los aldeanos antes de elegir un Don.")
    menu:
        "¿Cómo va el día?" if flags.get("bram_charla_dia", -1) != dia:
            $ flags["bram_charla_dia"] = dia
            if bloque == "mañana":
                bram "Bien. Cuando el hierro responde temprano, el resto del día va más derecho."
            elif bloque == "tarde":
                bram "Cansado, pero contento. Las piezas salieron como debían."
            else:
                bram "Tranquilo. Ya terminé lo urgente; ahora toca guardar herramientas y descansar."
            $ modificar_afinidad("bram", 1)
        "¿Qué es lo que más te gusta de la forja?" if not flags.get("bram_charla_oficio", False):
            $ flags["bram_charla_oficio"] = True
            bram "Que las cosas no mienten. Si calientas mal, se nota. Si haces bien el trabajo, también."
            bram "Me gusta eso: ver el problema, ponerle manos y dejarlo resuelto."
            p "Suena sencillo."
            bram "No lo es. Pero es honesto, y con eso me basta."
            $ modificar_afinidad("bram", 2)
        "¿Qué haces cuando no estás en la forja?" if flags.get("bram_charla_oficio", False) and not flags.get("bram_charla_gustos", False) and dia != flags.get("bram_charla_oficio_dia", -2):
            $ flags["bram_charla_gustos"] = True
            $ flags["bram_charla_oficio_dia"] = dia
            bram "Comer caliente, sentarme un rato y revisar que en casa no falte nada."
            bram "No necesito mucho más. Si puedo cerrar el día sabiendo que cumplí, duermo bien."
            p "¿Nada que hagas por gusto?"
            bram "A veces arreglar una herramienta vieja solo porque sí. No todo tiene que ser encargo."
            $ modificar_afinidad("bram", 2)
        "Comprar armas":
            call arsenal_comercio
        "Vender materiales":
            call arsenal_venta_materiales
        "Prepararme para el examen: Dones y armas" if preparando_examen_aldric():
            call examen_pista_bram
            return
        "Entregar el paquete de Mira" if puede_entregar_mira("bram"):
            bram "Esto me viene bien después de trabajar en la forja. Dale las gracias a Mira."
            $ entregar_encargo_mira("bram")
            return
        "Mostrarle la flor azul de la montaña" if inventario.get("flor_azul_montana", 0) > 0 and not flags.get("talk_bram_madre", False):
            $ flags["talk_bram_madre"] = True
            $ devolver_objeto_tutorial("flor_azul_montana")
            p feliz "Encontré esto en el camino. Pensé que quizá te serviría para algo."
            "Bram deja de ordenar las herramientas. Mira la flor durante unos segundos más de lo necesario."
            bram "Tu madre llenaba la casa con estas."
            p triste "¿Diara?"
            bram "Sí. Las azules de la montaña. Decía que eran más bonitas porque había que subir demasiado para encontrarlas."
            "Parece dispuesto a continuar, pero cambia de idea. Cierra la mano alrededor del mango del martillo hasta que los nudillos se le aclaran."
            bram "Tenías ocho años cuando murió. Recuerdas menos de lo que quisiera."
            menu:
                "No tienes que contármelo todo ahora, papá.":
                    p "No tienes que contármelo todo ahora, papá."
                    "Bram afloja la mano. Por un momento parece que va a mirarte."
                    bram "Ya lo sé, hijo."
                "¿Te ayudo a terminar esa pieza?":
                    p "¿Te ayudo a terminar esa pieza?"
                    bram "Sujeta las tenazas. Lejos del filo."
                    "Te hace sitio junto al banco. Esta vez no corrige cómo colocas las manos."
                "Quedarme a su lado sin insistir":
                    "Te quedas junto al banco. Bram acomoda la flor lejos de las chispas antes de levantar el martillo."
            "El primer golpe contra el metal suena más fuerte de lo normal."
            bram "Seguí. Todavía tenemos trabajo."
            $ agregar_diario("Una flor azul hizo que Bram recordara a Diara. Eran sus favoritas, pero hablar de ella todavía le cuesta.")
        "¿Qué es un Don?" if not flags.get("talk_bram_don", False):
            $ flags["talk_bram_don"] = True
            bram "Los Antiguos fueron el origen, pero un Don no aparece por una ceremonia."
            bram "Solo puede transmitírtelo alguien que ya lo porta y sabe cómo hacerlo."
            bram "Fuego, Tierra, Agua, Aire, Luz y Sombra. Una vez eliges, no hay vuelta atrás."
            bram "Yo porto Fuego. Si te interesa mi prueba, pregúntame. Ser mi hijo no te la va a ahorrar."
            $ agregar_diario("Los Dones se transmiten de un portador a otro. Solo puedo recibir uno.")
        "Hablar de la prueba de Fuego ya completada" if prueba_don_completada("fuego") and (player_don is None or not flags.get("prueba_don_punto_fuego")):
            call don_fuego
            return
        "Quiero ganarme el Don de Fuego" if prueba_don_dialogo_disponible("fuego",flags,diario_misiones_secundarias):
            call bram_presentar_prueba_armas
            return
        "Probé los puños, la espada, la lanza y el hacha" if diario_misiones_secundarias.get("don_fuego", {}).get("estado") == "activa" and requisitos_prueba_don("fuego"):
            bram "Eso quería ver. Ya sabes que cambiar de arma cambia también lo que te exige el combate."
            call don_fuego
            return
        "Aún estoy con tu prueba" if diario_misiones_secundarias.get("don_fuego", {}).get("estado") == "activa" and not requisitos_prueba_don("fuego"):
            $ sincronizar_prueba_bram()
            bram "Puños, espada, lanza y hacha. Un enemigo derrotado por ti con cada una, en combates que ganes. Revisa qué te falta en el diario; la magia y los golpes de tus compañeros no cuentan para esta prueba."
            return
        "[forja_titulo_ayuda()]" if forja_bram_ofertas():
            call forja_bram_ayuda
        "Luego hablamos":
            bram "Aquí voy a estar."
            return
    return

label dialogo_mira:
    if not flags.get("encargos_mira_aceptados", False):
        if dia % 3 == 0:
            mira feliz "¡[player_name]! Llegaste justo cuando necesitaba otro par de manos."
        elif dia % 3 == 1:
            mira "Ah, [player_name]. ¿Vienes a ver si sigo rodeada de frascos o a contarme algo interesante?"
        else:
            mira feliz "Hola. Iba a salir un momento a tomar aire, pero puedo quedarme a charlar."
    elif len(entregas_mira) < 3 and not flags.get("encargos_mira_completados", False):
        if dia % 2 == 0:
            mira "¿Cómo van los repartos? Los destinos siguen en tu diario."
        else:
            mira "Ah, [player_name]. ¿Sigues con vida y con mis paquetes en su sitio?"
    elif not flags.get("encargos_mira_completados", False) and len(entregas_mira) >= 3:
        mira feliz "¡Volviste! Si ya terminaste las entregas, cuéntame antes de que se me ocurra otra cosa."
    elif dia % 4 == 0:
        mira "Hola. Hoy el mostrador puede sobrevivir unos minutos sin mí."
    elif dia % 4 == 1:
        mira feliz "Mira quién aparece. ¿Vienes a portarte bien o a darme material para contarle a Greta?"
    elif dia % 4 == 2:
        mira "¿Qué has visto hoy? Yo solo he visto vendas, frascos y la misma mesa."
    else:
        mira "Me alegra verte. Hoy el día se me estaba haciendo largo."
    if not flags.get("mira_etapa1", False):
        $ flags["mira_etapa1"] = True
        call mira_etapa1
    menu:
        "Prepararme para el examen: Cuidar al grupo" if preparando_examen_aldric():
            call examen_pista_mira
            return
        "¿Me ayudas a revisar la carta de Elric?" if estado_carta_elric() == "recibida" and inventario.get("carta_elric", 0) > 0:
            call mira_revisar_carta_elric
            return
        "¿Tienes algún encargo para entregar?" if not flags.get("encargos_mira_aceptados", False):
            call aceptar_encargos_mira
            return
        "Ya hice las tres entregas" if len(entregas_mira) == 3 and not flags.get("encargos_mira_completados", False):
            call terminar_encargos_mira
            return
        "Revisar las entregas pendientes" if flags.get("encargos_mira_aceptados", False) and len(entregas_mira) < 3:
            $ sincronizar_misiones_aldea()
            mira neutral "Los destinos pendientes están anotados en tu diario. Vuelve después de entregar los tres paquetes."
            return
        "Nadia me pidió encargarme del lobo del huerto" if flags.get("prueba_tierra_aceptada", False) and not flags.get("prueba_tierra_superada", False) and flags.get("ayuda_tierra", "ninguna") not in ("mira", "ambos"):
            mira enojada "Entonces voy contigo. Si Nadia dijo que podías pedir ayuda, no hay premio por fingir que no la necesitas."
            $ flags["ayuda_tierra"] = "ambos" if flags.get("ayuda_tierra") == "dorian" else "mira"
            $ actualizar_mision("don_tierra", objetivo="Enfrenta al lobo grande del huerto. Mira se ofreció a acompañarte.", progreso="Ayuda: " + flags["ayuda_tierra"].capitalize())
            $ modificar_afinidad("mira", 1)
            return
        "¿Qué estás preparando?" if not flags.get("talk_mira_trabajo", False):
            $ flags["talk_mira_trabajo"] = True
            mira "Pociones. Entre los que salen al bosque, los entrenamientos y la gente que cree que una venda arregla todo, nunca sobran."
            p "Eso último sonó dirigido a alguien."
            mira feliz "Si te reconociste, no es mi culpa."
            menu:
                "¿Y tú cuándo descansas?":
                    p "¿Y tú cuándo descansas?"
                    "Mira termina de tapar el frasco antes de responder."
                    mira "Cuando termino. Ya sé qué cara estás poniendo. Puedes ayudarme con las hierbas en vez de ponerla."
                "Podrías poner mi nombre en la etiqueta.":
                    p "Podrías poner mi nombre en la etiqueta."
                    mira feliz "En la advertencia, quizá: mantener fuera del alcance de [player_name]."
                "¿Qué debería llevar si salgo al bosque?":
                    p "¿Qué debería llevar si salgo al bosque?"
                    mira "Una poción para recuperar salud si te hieren. No esperes a no poder sostener el frasco para usarla."
                    mira "Y antídotos. Mi madre puede explicarte qué trata cada preparado. No todos sirven para lo mismo."
                    $ flags["dialogo_pociones_explicadas"] = True
            $ agregar_diario("Mira está preparando pociones para los entrenamientos y para quienes salen al bosque.")
        "¿Puedo ayudarte?" if not flags.get("talk_mira_ayuda", False):
            $ flags["talk_mira_ayuda"] = True
            mira "Lleva estas hierbas al fondo. Y no toques el frasco azul."
            p "¿Qué hace?"
            mira enojada "Que tengas más ganas de tocarlo no cuenta como ayuda."
            $ agregar_diario("Ayudé a Mira con la botica. El frasco azul sigue siendo una pésima idea.")
            $ modificar_afinidad("mira", 2)
        "Hablar de dulces":
            if not flags.get("mira_dulces_hablado", False):
                $ flags["mira_dulces_hablado"] = True
                mira feliz "¿Dulces? No debería admitirlo, pero sí. Mucho."
                mira "Cuando era pequeña intentaba probar un poquito de cada cosa. Greta todavía me acusa de eso."
                p "¿Greta?"
                mira "Ella ve todo lo que pasa en el pueblo. Y, por desgracia, también recuerda lo que comes."
                $ modificar_afinidad("mira", 1)
            elif dia % 2 == 0:
                mira "Hoy estaría perfecta una tarta de miel. O cualquier cosa que no huela a hierbas."
            else:
                mira feliz "Si Greta consigue algo dulce, no pienso compartirlo contigo. Bueno... quizá un poco."
        "¿Qué andáis tramando Greta y tú?" if flags.get("mira_dulces_hablado", False) and flags.get("mira_greta_charla_dia", -1) != dia:
            $ flags["mira_greta_charla_dia"] = dia
            if dia % 3 == 0:
                mira "Nada. Greta solo me cuenta cosas que dice que no le interesan. Es su forma de ser amable."
                p "Eso suena a mucho trabajo."
                mira "Para ella no. Escuchar es su deporte favorito."
            elif dia % 3 == 1:
                mira feliz "Ayer me guardó un dulce antes de que desapareciera. Dice que fue casualidad, pero no le creo."
            else:
                mira "Me dijo que parezco más cansada de lo que admito. Le dije que ella parece más curiosa de lo que admite."
                p "¿Y quién ganó?"
                mira "Greta. Siempre gana cuando se trata de observar a la gente."
            $ modificar_afinidad("mira", 1)
        "Mostrarle la página corregida" if inventario.get("pagina_apuntes_aldric", 0) > 0 and not flags.get("mira_recuerdo_escuela", False):
            $ flags["mira_recuerdo_escuela"] = True
            $ devolver_objeto_tutorial("pagina_apuntes_aldric")
            p "¿Reconoces la letra?"
            "Mira apenas mira la página antes de soltar una risa corta."
            mira "La de papá. Ese círculo enorme significa que alguien escribió una barbaridad."
            p "¿Yo?"
            mira "Probablemente. Dorian copiaba mal; tú inventabas respuestas con una seguridad admirable."
            p "Eso también es una habilidad."
            mira "Sí. Una que casi hace que nos castiguen a los tres."
            $ agregar_diario("Una vieja corrección de Aldric nos recordó las tardes de escuela de Mira, Dorian y yo.")
            $ modificar_afinidad("mira", 1)
        "¿Quieres entrenar?" if player_don is not None:
            call entrenar_con_mira
            return
        "Luego vuelvo":
            mira "Cuídate. Y si vuelves, intenta no traer solo problemas."
            return
    return

label dialogo_dorian:
    if dia >= 5 and not flags.get("hector_busqueda_aceptada", False) and not flags.get("llegada_ciudadela", False):
        call pedir_busqueda_hector
    show dorian neutral at sprite_dialogo_orientado("dorian")
    if dia % 4 == 0:
        dorian "¿Qué pasa, [player_name]? ¿Vienes a competir por algo o solo a saludar?"
    elif dia % 4 == 1:
        dorian "Llegas a tiempo. Estaba buscando una excusa para dejar de contar repeticiones."
    elif dia % 4 == 2:
        dorian feliz "Eh, [player_name]. Si vienes a entrenar, avisa; si vienes a hablar, también."
    else:
        dorian "Mi padre ya dio por terminada la lección de hoy. Aprovecha antes de que cambie de idea."
    if not flags.get("dorian_etapa1", False):
        $ flags["dorian_etapa1"] = True
        call dorian_etapa1
    show dorian neutral at sprite_dialogo_orientado("dorian")
    menu:
        "Prepararme para el examen: Agilidad y entrenamiento" if preparando_examen_aldric():
            call examen_pista_dorian
            return
        "¿Quieres unirte a mi equipo?" if flags.get("dorian_reclutamiento_disponible", False) and not flags.get("dorian_reclutado", False):
            call reclutar_dorian
            return
        "Nadia me pidió encargarme del lobo del huerto" if flags.get("prueba_tierra_aceptada", False) and not flags.get("prueba_tierra_superada", False) and flags.get("ayuda_tierra", "ninguna") not in ("dorian", "ambos"):
            dorian "¿Y pensabas ir sin mí? Vamos. Ese huerto alimenta a media aldea."
            $ flags["ayuda_tierra"] = "ambos" if flags.get("ayuda_tierra") == "mira" else "dorian"
            $ actualizar_mision("don_tierra", objetivo="Enfrenta al lobo grande del huerto. Dorian se ofreció a acompañarte.", progreso="Ayuda: " + flags["ayuda_tierra"].capitalize())
            $ modificar_afinidad("dorian", 1)
            return
        "¿Todavía quieres ser caballero?" if not flags.get("talk_dorian_estado", False):
            $ flags["talk_dorian_estado"] = True
            dorian feliz "Más que ayer. Menos que mañana."
            dorian triste "Mi padre cree que debería pasar cada minuto entrenando. Yo creo que debería aprender a respirar entre golpes."
            menu:
                "No tienes que demostrarlo a cada minuto.":
                    p "No tienes que demostrarlo a cada minuto."
                    dorian "Díselo a él. Si se lo digo yo, parece una excusa."
                    p "Te lo estoy diciendo a ti."
                    "Dorian baja la mirada y asiente una vez."
                "Podríamos contar las siestas como entrenamiento.":
                    p "Podríamos contar las siestas como entrenamiento."
                    dorian feliz "Claro. Tú ya tendrías rango de comandante."
                    p "Alguien tiene que dar ejemplo."
                "¿Y si eliges algo concreto que quieras mejorar?":
                    p "¿Y si eliges algo concreto que quieras mejorar?"
                    dorian "La guardia después de atacar. Mi padre siempre me encuentra ese hueco."
                    dorian "Eso sí puedo practicar. Y luego parar, aunque le cueste creerlo."
            $ agregar_diario("Dorian sigue decidido a convertirse en caballero, aunque la presión de Héctor le pesa.")
        "¿Y tu Don de Tierra?" if not flags.get("talk_dorian_don", False):
            $ flags["talk_dorian_don"] = True
            dorian "Lo recibí de mi familia. Pero un Don no te convierte en caballero."
            dorian enojado "Eso tengo que ganármelo yo."
            $ agregar_diario("Dorian recibió Tierra de su familia y quiere que su mérito como caballero sea propio.")
            $ modificar_afinidad("dorian", 2)
        "¿Cómo va el entrenamiento?" if flags.get("dorian_charla_entreno_dia", -1) != dia:
            $ flags["dorian_charla_entreno_dia"] = dia
            if dia % 3 == 0:
                dorian "Hoy trabajé la guardia después de atacar. Mi padre dice que todavía dejo huecos, pero ya son más pequeños."
            elif dia % 3 == 1:
                dorian feliz "Bastante bien. Conseguí aguantar el ritmo sin terminar tirado en el suelo. Eso cuenta como victoria."
            else:
                dorian "Pesado. Pero prefiero estar cansado por entrenar que por no haber hecho nada."
            $ modificar_afinidad("dorian", 1)
        "¿Qué quieres hacer cuando seas caballero?" if not flags.get("dorian_charla_futuro", False):
            $ flags["dorian_charla_futuro"] = True
            dorian "Proteger a los míos. Y demostrar que puedo ganarme el título sin que nadie me lo regale."
            p "¿Y después?"
            dorian "Después veré qué se puede hacer con una armadura decente y algo de dinero. No tengo todo decidido."
            dorian feliz "Pero quiero elegir mi camino, no que otro lo elija por mí."
            $ agregar_diario("Dorian quiere ser caballero para proteger a su gente y ganarse su propio lugar, más allá de la presión de Héctor.")
            $ modificar_afinidad("dorian", 1)
        "¿Nos cubrimos las espaldas?" if flags.get("dorian_charla_espalda_dia", -1) != dia and (flags.get("dorian_reclutado", False) or dorian_reto_estado in ("jugador_gana", "dorian_gana") or flags.get("talk_dorian_estado", False)):
            $ flags["dorian_charla_espalda_dia"] = dia
            if (flags.get("ultima_batalla_victoria", False) and any(caidos.get(pid, 0) > 0 for pid in caidos)) or not flags.get("ultima_batalla_victoria", True):
                dorian "La última no salió limpia. Si te ves en apuros, avísame; prefiero cubrirte a recogerte después."
                p "Lo mismo digo."
                dorian "Bien. Entonces no hagas tonterías solo."
            elif flags.get("ultima_batalla_victoria", False):
                dorian "Salió bien, pero no me gusta confiarme. Tú vigilas un lado y yo el otro."
                p "Como siempre."
                dorian feliz "Como siempre."
            else:
                dorian "Si te metes en problemas, no mires atrás preguntándote si voy. Voy."
                p "Yo también te cubro."
                dorian "Eso ya lo sé. Solo quería decirlo."
            $ modificar_afinidad("dorian", 1)
        "Charlamos un rato" if flags.get("dorian_charla_dia", -1) != dia:
            $ flags["dorian_charla_dia"] = dia
            if dia % 4 == 0:
                dorian "Hoy vi a Greta arreglando una silla rota. Juró que la madera estaba mal, pero yo la vi subirse a ella ayer."
                p "¿Y le dijiste algo?"
                dorian feliz "¿Para qué? Greta siempre gana esas discusiones."
            elif dia % 4 == 1:
                dorian "Mi madre dice que como si mañana fueran a cerrar la taberna. No pienso contradecirla."
            elif dia % 4 == 2:
                dorian "Estuve pensando en hacer una apuesta tonta con alguien del pueblo, pero no estabas cerca para perder."
                p "Qué considerado."
            else:
                dorian "A veces entrenar es lo más fácil del día. Lo difícil es no discutir con mi padre después."
            $ modificar_afinidad("dorian", 1)
        "Enseñarle la manzana golpeada" if inventario.get("manzana_corven", 0) > 0 and not flags.get("dorian_recuerdo_corven", False):
            $ flags["dorian_recuerdo_corven"] = True
            $ devolver_objeto_tutorial("manzana_corven")
            p "Mira lo que encontré."
            dorian sorprendido "No."
            p "Ni siquiera la viste."
            dorian "Es una manzana. Cada vez que apareces con una manzana termina mal."
            p "Corven."
            "Dorian intenta mantener la cara seria y fracasa."
            dorian feliz "Nos encontró arriba del árbol con seis en los bolsillos. Bram tuvo que pagarle el doble."
            p "Tú dijiste que eran gratis porque crecían solas."
            dorian feliz "Tenía nueve años. Mi teoría económica necesitaba trabajo."
            $ agregar_diario("Una manzana nos recordó cuando Dorian y yo robamos fruta de Corven y Bram tuvo que pagar por nosotros.")
            $ modificar_afinidad("dorian", 1)
        "Los goblins están robando cosas del pueblo" if dorian_reto_estado == "no_iniciado" and flags.get("goblins_roban_objetos", False):
            p "El soldado dice que los goblins están metiéndose en los huertos y llevándose cualquier cosa que encuentran."
            "Dorian deja de sonreír durante medio segundo. Después vuelve esa expresión que [player_name!q] conoce demasiado bien."
            dorian "Entonces hay que sacarlos de ahí."
            p "Esa parte sonó sensata."
            dorian "El que derribe más goblins decide quién lleva la voz cuando salgamos de Aldenbrock."
            p "Ahí está. Ya me parecía raro."
            dorian "¿Qué? Si vamos a limpiar el problema, al menos hagámoslo interesante."
            $ dorian_reto_estado = "activo"
            $ dorian_goblins_matados = 0
            $ iniciar_mision("dorian_goblins", "La apuesta de los goblins", "Los goblins que están robando pertenencias de Aldenbrock también se convirtieron en una competencia entre Dorian y yo. El que derribe más se gana el derecho de presumir... y de decidir quién lleva la voz del grupo al partir.", "Caza goblins mientras recuperas las pertenencias del pueblo. Cuando tengas cuatro podrás volver o arriesgarte por el quinto.", "0/5")
            return
        "Salir a cazar goblins" if dorian_reto_estado == "activo" and dorian_goblins_matados < 4:
            call caza_goblin_dorian
            return
        "Ir por el quinto goblin" if dorian_reto_estado == "activo" and dorian_goblins_matados == 4:
            call quinto_goblin_dorian
            return
        "Volver con cuatro y dar por terminado el reto" if dorian_reto_estado == "activo" and dorian_goblins_matados == 4:
            $ dorian_reto_estado = "dorian_gana"
            $ dorian_goblins_final = 5
            dorian "Llegaste tarde. Cinco."
            p "Yo tenía cuatro."
            dorian "Entonces pierdes por uno. El peor número posible."
            $ completar_mision("dorian_goblins", "Volví con cuatro goblins abatidos. Dorian llegó primero a cinco y ganó el reto por uno.")
            $ agregar_diario("Dorian ganó el reto de goblins: 5 a 4.")
            dorian "Y antes de que lo preguntes: no pienso organizar rutas, provisiones y todas esas cosas. Gané la apuesta, no un trabajo administrativo."
            p "Entonces, ¿yo sigo decidiendo?"
            dorian "Sí. Pero ahora sé que te gané."
            $ flags["dorian_reclutamiento_disponible"] = True
            return
        "¿Quieres entrenar?" if player_don is not None:
            call entrenar_con_dorian
            return
        "Nos vemos":
            dorian "No tardes."
            return
    return

label caza_goblin_dorian:
    scene bg_claro_entrenamiento
    "Sigues huellas pequeñas, restos de sacos abiertos y objetos abandonados hacia los senderos cercanos a Aldenbrock."
    "Los goblins que están robando al pueblo no son precisamente discretos."
    $ _goblin_reto = crear_enemigo_db("goblin_ratero")
    call iniciar_batalla([_goblin_reto])
    if _return:
        $ dorian_goblins_matados += 1
        $ actualizar_mision("dorian_goblins", progreso=str(dorian_goblins_matados) + "/5")
        if dorian_goblins_matados < 4:
            "Otro goblin menos. Entre sus cosas buscas cualquier pertenencia que pueda volver a manos de alguien de Aldenbrock."
            "Dorian también sigue cazando en algún lugar del bosque."
        else:
            "Cuatro. Si Dorian todavía no llegó a cinco, queda una sola oportunidad de ganarle."
            $ actualizar_mision("dorian_goblins", objetivo="Decide si vas por el quinto goblin o vuelves con Dorian.", progreso="4/5")
    else:
        "El reto puede esperar. Vuelves antes de que la cacería se convierta en una estupidez."
    return

label quinto_goblin_dorian:
    scene bg_claro_entrenamiento
    "Con cuatro goblins abatidos, sigues el rastro de uno más. Si lo consigues ahora, Dorian todavía estará en cuatro."
    $ _goblin_quinto = crear_enemigo_db("goblin_ratero")
    call iniciar_batalla([_goblin_quinto])
    if _return:
        $ dorian_goblins_matados = 5
        $ dorian_goblins_final = 4
        $ dorian_reto_estado = "jugador_gana"
        $ completar_mision("dorian_goblins", "Conseguí el quinto goblin antes que Dorian. Cuando regresé, él llevaba cuatro.")
        $ agregar_diario("Gané el reto de Dorian: 5 goblins contra sus 4.")
        $ modificar_afinidad("dorian", 3)
        dorian "...Cinco."
        p "¿Cuántos llevabas tú?"
        dorian "Cuatro. Está bien, jefe. No pongas esa cara: habrá revancha."
        $ flags["dorian_reclutamiento_disponible"] = True
    else:
        $ dorian_reto_estado = "dorian_gana"
        $ dorian_goblins_final = 5
        $ completar_mision("dorian_goblins", "No conseguí el quinto goblin. Dorian completó su quinta caza antes que yo.")
        $ agregar_diario("Dorian ganó el reto de goblins; yo me quedé en 4.")
        dorian "Cinco. Te dije que no iba a esperar."
        "Dorian disfruta la victoria unos tres segundos antes de mirar las provisiones que [player_name!q] dejó ordenadas."
        dorian "...Igual tú sigues llevando la ruta. Yo gané la caza; no quiero convertirme en secretario del grupo."
        $ flags["dorian_reclutamiento_disponible"] = True
    return

label dialogo_miranda:
    if bloque == "tarde":
        miranda "[player_name], si vienes por Mira está al fondo. Si vienes por vendas, dime que esta vez no te caíste del mismo muro."
    else:
        miranda "[player_name]. Mira está en casa ahora; yo me quedé a cargo de la botica. ¿Qué necesitas?"
    if tema_dupocion_disponible(flags):
        miranda "También tengo una poción reforzada, en la estantería de arriba. Si la necesitas, pregunta antes de llevártela."
    menu:
        "Prepararme para el examen: pociones y PM" if preparando_examen_aldric():
            call examen_pista_miranda
            return
        "Devolverle el frasco robado" if inventario.get("frasco_miranda", 0) > 0 and not flags.get("objeto_miranda_devuelto", False):
            $ flags["objeto_miranda_devuelto"] = True
            $ devolver_objeto_tutorial("frasco_miranda")
            p "¿Esto es tuyo? Se lo quité a un goblin."
            "Miranda lo sostiene contra la luz y gira el frasco entre dos dedos."
            miranda "Sí. Y, por algún milagro, el pequeño desgraciado no lo abrió."
            p "¿Qué había dentro?"
            miranda "Algo que te habría enseñado a no tocar frascos ajenos mucho más rápido que yo."
            $ agregar_diario("Recuperé uno de los frascos que los goblins robaron de la botica de Miranda.")
            return
        "¿Qué me recomiendas llevar al bosque?" if not conoce_pociones(flags):
            call miranda_explicar_pociones
        "¿Y esa poción reforzada?" if tema_dupocion_disponible(flags):
            $ flags["dialogo_dupocion_explicada"] = True
            miranda "Es una poción reforzada: cura el doble que una poción normal y cuesta el doble. Solo la vendemos en las boticarias. No reanima a nadie; úsala en un aliado vivo."
            $ agregar_diario("La dupoción cuesta el doble de una poción corriente y restaura el doble de salud. Se vende en las boticarias y no reanima a un caído.")
        "Comprar o vender suministros":
            if not flags.get("talk_miranda_botica", False):
                $ flags["talk_miranda_botica"] = True
                miranda "Pociones, antídotos, ingredientes. Elegí lo que necesites y no llenes la mochila con frascos por deporte."
                $ agregar_diario("Miranda mantiene la botica abastecida y compra ingredientes de alquimia.")
            call tienda_miranda
            return
        "¿Cómo está Mira?" if not flags.get("talk_miranda_nombre", False):
            $ flags["talk_miranda_nombre"] = True
            miranda "Ocupada, terca y convencida de que dormir es opcional. O sea: Mira."
        "Luego vuelvo":
            miranda "Dile a Bram que todavía me debe un frasco."
            return
    return

label tienda_miranda:
    while True:
        call screen botica_aldea_compra
        $ _compra = _return
        if _compra == "despedirse":
            $ despedir_conversacion()
            return
        if _compra is None or isinstance(_compra, bool):
            return
        if compra_botica_valida(_compra) and _compra[0] == "vender":
            $ _vendido = vender_ingredientes_botica()
            miranda "Te pago [_vendido] monedas por los ingredientes."
        elif compra_botica_valida(_compra):
            $ _comprados = comprar_cantidad(_compra[0], _compra[1], _compra[2])
            if _comprados:
                $ audio_sfx("shop_buy", .50)
    return

screen botica_aldea_compra():
    style_prefix "combate_don"
    modal True
    default cantidades = {"pocion":1, "antidoto":1, "estimulante":1, "dupocion":1, "runa_doble_ataque":1, "runa_doble_defensa":1, "runa_doble_velocidad":1}
    frame:
        xalign .5 ypos 190 xsize 1180 ysize 460
        padding (24,16)
        background marco_combate_don(1180,460)
        vbox:
            spacing 8
            text "Boticaria · Oro: [oro]" size 24 color "#f1e5c8"
            for _it, _precio in [("pocion", precio_con_carisma(18)), ("antidoto", precio_con_carisma(28)), ("estimulante",70), ("dupocion",precio_con_carisma(18)*2), ("runa_doble_ataque",70), ("runa_doble_defensa",70), ("runa_doble_velocidad",70)]:
                $ _maximo = limite_compra(_it, _precio)
                $ _cantidad = min(cantidades[_it], max(1,_maximo))
                hbox:
                    spacing 12
                    fixed:
                        xsize 300 ysize 36
                        text ("%s · %d/10" % (nombre_item_visible(_it),inventario.get(_it,0))) xmaximum 300 size 18 color "#f1e5c8"
                    textbutton "−" xsize 48 ysize 36 text_size 20 action SetDict(cantidades,_it,max(1,_cantidad-1)) sensitive _cantidad>1
                    fixed:
                        xsize 48 ysize 36
                        text str(_cantidad) xalign .5 yalign .5 size 20 color "#f1e5c8"
                    textbutton "+" xsize 48 ysize 36 text_size 20 action SetDict(cantidades,_it,_cantidad+1) sensitive _cantidad<_maximo
                    textbutton "Máx." xsize 90 ysize 36 text_size 20 action SetDict(cantidades,_it,max(1,_maximo)) sensitive _maximo>0
                    textbutton ("Comprar · %d oro" % (_cantidad*_precio)) xsize 260 ysize 36 text_size 20 action Return((_it,_precio,_cantidad)) sensitive _maximo>0
            hbox:
                spacing 30
                textbutton "Vender ingredientes" action Return(("vender",))
                textbutton "Volver a hablar" action Return(False)
                textbutton "Despedirse" action Return("despedirse")
    key "game_menu" action Return(False)

label dialogo_aldric:
    if not flags.get("aldric_cumpleanos", False):
        $ flags["aldric_cumpleanos"] = True
        aldric "Feliz cumpleaños, [player_name]. Ya tienes edad para elegir un Don. Ahora me gustaría saber si también tienes conocimientos suficientes para usarlo sin hacerte daño."
        p "¿Eso era una felicitación o una amenaza?"
        aldric "Una invitación. Diez preguntas: Dones, combate y lo que creemos saber del mundo. Siete correctas para aprobar."
        aldric "Si aceptas, vuelve mañana. Hoy pregunta a los vecinos: saber escuchar también se aprende. Tomás hará la prueba contigo."
    else:
        aldric "[player_name!q]. ¿Vienes preparado o vienes a improvisar?"
    menu:
        "Acepto el examen de mañana" if not flags.get("aldric_examen_aceptado", False) and not flags.get("aldric_examen_aprobado", False):
            $ aceptar_examen_aldric()
            aldric "Mañana, en la escuela. Busca a Ysolda, Bram, Miranda y el soldado. No quiero respuestas memorizadas sin entenderlas."
            return
        "Recuérdame cómo prepararme" if flags.get("aldric_examen_aceptado", False) and not flags.get("aldric_examen_aprobado", False):
            aldric "Diez preguntas, siete aciertos. Ysolda conoce la fe y las almas; Bram, los Dones y las armas; Miranda, las pociones y los PM; el soldado, el combate y el descanso."
            if dia < flags.get("aldric_examen_dia", dia):
                aldric "La prueba es mañana. Hoy todavía tienes tiempo para preguntar."
            return
        "Estoy listo para el examen" if examen_aldric_disponible():
            call examen_aldric
            return
        "Recoger los objetos que me guardaste" if flags.get("aldric_premio_pendiente", 0) > 0:
            $ _entregado = entregar_premio_examen_aldric()
            if _entregado:
                aldric "Aquí tienes. Te guardé lo que no cabía en tu mochila."
            else:
                aldric "Sigues sin espacio para estos objetos. Vuelve cuando puedas llevarlos."
            return
        "Hablar de la prueba de Agua ya completada" if prueba_don_completada("agua") and (player_don is None or not flags.get("prueba_don_punto_agua")):
            call don_agua
            return
        "¿Qué Don podrías enseñarme?" if not conoce_don_portador('agua',flags,diario_misiones_secundarias):
            aldric "Agua. Pero antes de transmitírtelo quiero saber si distingues entre prepararte y llenar una mochila al azar."
            p "Eso también sonó a examen."
            aldric "Vas aprendiendo. Si te interesa, pregunta por la prueba de Agua."
            $ flags['dialogo_aldric_don_agua']=True
        "Quiero ganarme el Don de Agua" if prueba_don_dialogo_disponible("agua",flags,diario_misiones_secundarias):
            aldric "Agua no significa blandura. Significa adaptarse sin perderse."
            aldric "Tráeme un estimulante alquímico, un antídoto y una poción. Quiero comprobar que sabes prepararte para situaciones distintas."
            $ iniciar_mision("don_agua", "La prueba de Aldric", "Aldric puede transmitirme el Don de Agua. Quiere comprobar que sé prepararme y administrar recursos antes de entregármelo.", "Entrega un estimulante alquímico, un antídoto y una poción a Aldric.", "0/3 objetos")
            return
        "Traje los tres suministros" if diario_misiones_secundarias.get("don_agua", {}).get("estado") == "activa" and materiales_aldric_listos():
            call don_agua
            return
        "Revisar la prueba de Agua" if diario_misiones_secundarias.get("don_agua", {}).get("estado") == "activa" and not materiales_aldric_listos():
            $ sincronizar_rutas_don()
            aldric "Un estimulante alquímico, un antídoto y una poción. Necesito uno de cada, no tres iguales."
            return
        "Estudiar una tanda (+1 intelecto)" if player_don is not None and estudios_aldric < 5:
            call estudiar_con_aldric
            return
        "Hablar de las runas con Aldric" if player_don is not None and estudios_aldric >= 5:
            aldric "Ya te enseñé lo que tenía. Lo demás lo aprenderás fuera de esta escuela."
            return
        "Me voy":
            aldric "Milagro."
            return
    return

label dialogo_ysolda:
    call ysolda_comenta_falsa_alarma
    if current_node == "templo" and bloque == "noche" and flags.get("sombra_robo_aceptado", False) and not flags.get("sombra_libro_robado", False) and not flags.get("sombra_libro_entregado", False):
        menu:
            "Mentir: hay alguien herido en el Bosque Gris, creo que va a morir":
                call robar_libro_forastero
                return
            "Hablar de otra cosa":
                pass
    $ sincronizar_rutas_don()
    if diario_misiones_secundarias.get("don_luz", {}).get("estado") == "activa":
        ysolda "Tu prueba de Luz lleva [tinte_luz]/4. Cuentan los objetos devueltos a Miranda, al templo y al granjero, y haber protegido el huerto. También podemos hacer las tareas del templo."
    ysolda "Buenos días, [player_name]. ¿Necesitas algo?"
    menu:
        "Prepararme para el examen: Redia y las almas" if preparando_examen_aldric():
            call examen_pista_ysolda
            return
        "Entregar la carta de Elric, revisada por Mira" if estado_carta_elric() == "corregida" and inventario.get("carta_elric", 0) > 0:
            call ysolda_recibir_carta_elric
            return
        "Devolver la cinta azul de la iglesia" if inventario.get("cinta_azul_iglesia", 0) > 0 and not flags.get("objeto_ysolda_devuelto", False):
            $ flags["objeto_ysolda_devuelto"] = True
            $ devolver_objeto_tutorial("cinta_azul_iglesia")
            p "Un goblin tenía esto."
            "Ysolda reconoce la cinta por el pequeño nudo cosido en uno de los extremos."
            ysolda "Elric las usa para marcar los ramos que prepara para la iglesia."
            "La dobla con cuidado y la guarda dentro de su manga."
            ysolda "Va a jurar que no estaba preocupado por haberla perdido."
            p "¿Y estaba preocupado?"
            ysolda "Muchísimo."
            $ agregar_diario("Recuperé una cinta que Elric usa para preparar los ramos de la iglesia.")
            return
        "Mostrarle la cinta azul de ofrenda" if inventario.get("cinta_azul_iglesia", 0) > 0 and not flags.get("ysolda_cinta_elric", False):
            $ flags["ysolda_cinta_elric"] = True
            $ devolver_objeto_tutorial("cinta_azul_iglesia")
            p "Encontré esta cinta. ¿Es de la iglesia?"
            ysolda "Sí. Elric las ata a los cestos cuando sube por flores. Dice que así no mezcla las ofrendas con las hierbas del camino."
            "Ysolda sonríe con una paciencia que parece muy practicada."
            ysolda "Sus favoritas son las azules de la montaña. Asegura que es por San Redia. Yo sospecho que simplemente le gustan."
            $ agregar_diario("Las cintas azules del templo las usa Elric cuando recoge flores de montaña para la iglesia.")
        "¿Qué pasa cuando alguien muere?" if not flags.get("ysolda_lore_muerte", False):
            $ flags["ysolda_lore_muerte"] = True
            ysolda "Primero muere el cuerpo. El alma no desaparece con él."
            ysolda "Durante un tiempo sigue ligada por personas, promesas, lugares u objetos."
            ysolda "Si cruza por completo, no debemos forzarla a volver."
            $ agregar_diario("Ysolda explicó el tránsito del alma y el peligro de reanimar un cuerpo sin su alma original.")
        "Hablar de la prueba de Luz ya completada" if prueba_don_completada("luz") and (player_don is None or not flags.get("prueba_don_punto_luz")):
            call don_luz
            return
        "¿Cuál es tu Don?" if not conoce_don_portador('luz',flags,diario_misiones_secundarias):
            ysolda "Luz. Y sí, podría transmitírtelo. Pero no quiero que lo elijas solo porque suena como algo que haría una buena persona."
            ysolda "Si de verdad te interesa, hablaremos de una prueba. Lo que hagas por los demás me dice más que una promesa."
            $ flags['dialogo_ysolda_don_luz']=True
        "Quiero ganarme el Don de Luz" if prueba_don_dialogo_disponible("luz",flags,diario_misiones_secundarias):
            ysolda "No te voy a pedir que recites una oración. Quiero ver qué haces cuando ayudar cuesta algo."
            $ iniciar_mision("don_luz", "La prueba de Ysolda", "Ysolda puede transmitirme el Don de Luz. No quiere palabras: quiere ver decisiones en las que proteger a otros tenga un costo real.", "Continúa las cuatro tareas de Ysolda. También cuentan devolver objetos a Miranda, al templo y al granjero, y proteger el huerto.", str(tinte_luz) + "/4")
            return
        "Hablar de la prueba de Luz" if diario_misiones_secundarias.get("don_luz", {}).get("estado") == "activa" and tinte_luz < 4:
            $ actualizar_mision("don_luz", progreso=str(tinte_luz) + "/4")
            call prueba_concreta_luz
            return
        "Terminé la prueba de Luz" if diario_misiones_secundarias.get("don_luz", {}).get("estado") == "activa" and tinte_luz >= 4:
            call don_luz
            return
        "¿Por qué te gusta ayudar a los niños?" if not flags.get("ysolda_acogida_hablada", False):
            call arcos_ysolda_acogida
        "¿Qué sueñas para ti?" if flags.get("ysolda_acogida_hablada", False) and not flags.get("ysolda_canto_hablado", False) and dia != flags.get("ysolda_acogida_dia", -1):
            call arcos_ysolda_suenos
        "Charlar un rato con Ysolda" if flags.get("ysolda_acogida_hablada", False) and (not flags.get("ysolda_canto_hablado", False) or dia == flags.get("ysolda_acogida_dia", -1)) and flags.get("ysolda_ultimo_charla_dia", -1) != dia:
            $ flags["ysolda_ultimo_charla_dia"] = dia
            if not flags.get("ysolda_canto_hablado", False):
                ysolda "Hoy tengo poco tiempo, pero me alegra verte. Si vuelves otro día, te cuento algo más."
            elif dia % 2 == 0:
                ysolda "Gracias por pasar. A veces basta con una conversación tranquila para que el día pese menos."
            else:
                ysolda "Hoy el templo está más calmado. Es raro, pero se agradece."
            return
        "¿Jugamos algo?" if oro >= 5 and not any(store.caidos.get(pid, 0) > 0 for pid in store.caidos):
            ysolda "Una partida. Cinco monedas. Y no pongas esa cara; ser sacerdotisa no me obliga a dejarte ganar."
            call apuesta_moneda_ysolda
        "¿Puedes curar a mis compañeros?" if any(store.caidos.get(pid, 0) > 0 for pid in store.caidos):
            call resucitar_en_templo
            return
        "Ahora no. Necesito pensarlo." if any(store.caidos.get(pid, 0) > 0 for pid in store.caidos):
            ysolda "Entiendo. Pero no retrases demasiado la decisión: un cuerpo caído no espera para siempre."
            return
        "Gracias":
            ysolda "Cuídate. Y come algo antes de salir."
            return
    return

label dialogo_soldado:
    soldado "[player_name!q]. Si vas al bosque, mira el cielo antes que tus botas. El viento avisa antes que los animales."
    menu:
        "Prepararme para el examen: descanso y compañeros" if preparando_examen_aldric():
            call examen_pista_soldado
            return
        "Comprar una espada de práctica (50 oro)" if player_don is not None and "corte" not in armas_poseidas:
            if oro >= 50:
                $ oro -= 50
                $ armas_poseidas.append("corte")
                $ flags["arma_recibida"] = True
                soldado "No gana peleas sola, pero te servirá para comenzar."
                $ renpy.notify("Obtuviste una espada de práctica.")
            else:
                soldado "Cuesta cincuenta monedas. Tienes [oro]."
            return

        "Entregar el paquete de Mira" if puede_entregar_mira("soldado"):
            soldado "Vendas. Siempre hacen falta. Gracias por traerlas."
            $ entregar_encargo_mira("soldado")
            return
        "Entregar la espada de Bram" if flags.get("espada_para_soldado", False) and not flags.get("espada_soldado_entregada", False):
            $ flags["espada_soldado_entregada"] = True
            $ flags["espada_para_soldado"] = False
            p "Bram dijo que esto era para ti."
            "El soldado toma la espada, prueba el peso y hace un par de cortes cortos al aire."
            soldado "Sí. Ese viejo todavía sabe lo que hace."
            "La admisión le dura menos que el movimiento de muñeca."
            soldado "Ya que viniste: cuidado con los huertos y el borde del Bosque Gris."
            soldado "Hay goblins metiendo mano donde no deben. Herramientas, comida, papeles, cualquier cosa que puedan cargar."
            p "¿Son peligrosos?"
            soldado "Estos no mucho. El problema es que son muchos, rápidos y bastante idiotas para volver por lo que dejaron."
            soldado "Si encuentras pertenencias del pueblo, devolvelas. La gente anda buscando media vida entre los matorrales."
            $ flags["goblins_roban_objetos"] = True
            $ iniciar_mision("objetos_robados_aldenbrock", "Lo que se llevaron los goblins", "Una banda de goblins débiles está robando pertenencias de Aldenbrock y escondiéndose entre los huertos y el Bosque Gris.", "Derrota goblins, recupera las pertenencias y averigua a quién pertenecen.", "Recuperados 0/6 · Devueltos 0/6")
            $ agregar_diario("El soldado advirtió que varios goblins están robando objetos en los huertos y el Bosque Gris. Devolverlos puede ayudar a los vecinos.")
            return
        "Comprar una espada militar" if player_don is not None:
            call soldado_vender_espada
            return
        "¿Qué Don tienes?" if not flags.get("talk_soldado_don", False):
            $ flags["talk_soldado_don"] = True
            soldado "Aire. No necesito hacer espectáculo con él para que sea útil."
            soldado "Ligero los pasos, cambio una caída, gano distancia. Con eso alcanza."
            menu:
                "Debe de ayudar cuando alguien necesita salir de un apuro.":
                    p "Debe de ayudar cuando alguien necesita salir de un apuro."
                    soldado "Ayuda más llegar antes del apuro. Pero sí: a veces una mano rápida vale más que una espada."
                "Qué lástima. Esperaba verte volar por encima de la taberna.":
                    p "Qué lástima. Esperaba verte volar por encima de la taberna."
                    soldado "Y yo esperaba una guardia tranquila. Mira qué decepción para los dos."
                "Entonces te sirve para colocarte antes que el rival.":
                    p "Entonces te sirve para colocarte antes que el rival."
                    soldado "Eso. Si puedes apartarte del golpe, no tienes que presumir de aguantarlo."
            $ agregar_diario("El Soldado porta el Don de Aire y lo usa principalmente para movilidad y control.")
        "Hablar de la prueba de Aire ya completada" if prueba_don_completada("aire") and (player_don is None or not flags.get("prueba_don_punto_aire")):
            call don_aire
            return
        "Quiero ganarme el Don de Aire" if prueba_aire_disponible(flags, diario_misiones_secundarias):
            soldado "Entonces aprende primero a financiar tus propias decisiones. Equipo, comida, reparaciones: todo cuesta."
            soldado "Junta cien monedas. Cuando puedas hacerlo sin pedir rescate a Bram, hablamos."
            $ iniciar_mision("don_aire", "El precio del Soldado", "El Soldado está dispuesto a transmitirme el Don de Aire por 100 monedas. No pretende que sea una lección moral: quiere cobrar.", "Reúne 100 monedas y vuelve con el Soldado.", str(oro) + "/100")
            return
        "Tengo las 100 monedas" if diario_misiones_secundarias.get("don_aire", {}).get("estado") == "activa" and oro >= 100:
            call don_aire
            return
        "Revisar la prueba de Aire" if diario_misiones_secundarias.get("don_aire", {}).get("estado") == "activa" and oro < 100:
            $ actualizar_mision("don_aire", progreso=str(oro) + "/100")
            soldado "[oro] de cien. No cuentes lo que todavía no tienes."
            return
        "Nos vemos":
            soldado "Vuelve entero. Es más fácil que explicarle a Bram lo contrario."
            return
    return

label dialogo_greta:
    greta "[player_name!q]. Ven, que justo estaba intentando no enterarme de nada."
    menu:
        "Prepararme para el examen: Rumores y pruebas" if preparando_examen_aldric():
            call examen_pista_greta
            return
        "¿Qué hay de nuevo?":
            call greta_rumor_diario
            return
        "¿Qué pasó los otros días?" if flags.get("talk_greta_chisme", False):
            $ flags["talk_greta_chisme"] = True
            greta "Nada. El pueblo está tranquilísimo."
            "Greta mira hacia un lado, como comprobando que nadie más escucha."
            greta "Mira lleva dos noches ordenando frascos, Dorian volvió a discutir con Héctor y el soldado debe dinero en la taberna."
            p "Eso son tres cosas."
            greta "Yo dije que intentaba no enterarme."
            $ agregar_diario("Greta sabe casi todo lo que pasa en Aldenbrock y niega con bastante poca convicción que sea chismosa.")
        "¿Cómo está el huerto?" if not flags.get("talk_greta_huerto", False):
            $ flags["talk_greta_huerto"] = True
            greta "El huerto bien. El granjero, menos bien."
            greta "Los lobos le están dejando las plantas como si hubieran aprendido agricultura por venganza."
            $ agregar_diario("Greta confirmó que los lobos están afectando el huerto.")
        "¿Y tú qué haces todo el día?" if not flags.get("talk_greta_que", False):
            $ flags["talk_greta_que"] = True
            greta "Trabajo, compro, vendo, escucho. Sobre todo escucho."
            p "Eso último explica muchas cosas."
            greta "Y todavía no escuchaste la mitad."
        "Me voy":
            greta "Claro. Yo no vi nada, no escuché nada y definitivamente no voy a contar que viniste."
            return
    return

label dialogo_elric:
    if flags.get("sombra_libro_robado", False) or flags.get("sombra_libro_entregado", False):
        elric "Estoy buscando un libro antiguo. Ysolda lo necesita, aunque no me dice para qué. Si lo ves, avísame."
    else:
        elric "Ysolda me pidió ordenar el archivo antes del próximo servicio. Siempre encuentro una tarea más cuando termino la anterior."
    menu:
        "Prepararme para el examen: Fe y cuidado" if preparando_examen_aldric():
            call examen_pista_elric
            return
        "¿Necesitas ayuda con tu carta para Ysolda?" if estado_carta_elric() == "pendiente":
            call elric_encargo_carta
            return
        "Estoy esperando la revisión de Mira" if estado_carta_elric() == "recibida":
            elric "Gracias. Prefiero que Mira la lea primero. Cuando intento corregirla yo, acaba siendo una página más larga."
            return
        "Mira ya corrigió tu carta" if estado_carta_elric() == "corregida":
            elric "Entonces ya puedes llevársela a Ysolda. No voy a preguntar cuántas frases tachó."
            return
        "Ysolda recibió tu carta" if estado_carta_elric() == "entregada":
            call elric_agradecer_carta
            return
        "¿Cómo va tu aprendizaje?" if estado_carta_elric() == "completada":
            elric "Hoy ayudé a cambiar las vendas sin que Ysolda tuviera que recordarme cada paso. Parece poca cosa... para quien no necesita esas vendas."
            return
        "¿Por qué quieres ser sacerdote?":
            elric "Al principio quería que ella me tomara en serio."
            elric "Ahora... creo que de verdad quiero ser bueno en esto."
            $ modificar_afinidad("mira", 0)
        "Nos vemos":
            return
    return

label dialogo_granjero:
    granjero "Mmm... [player_name]. Pisas fuerte hoy."
    menu:
        "Prepararme para el examen: Proteger el huerto" if preparando_examen_aldric():
            call examen_pista_granjero
            return
        "Cobrar la recompensa de los lobos (50 oro)" if lobos_matados >= 3 and diario_misiones_secundarias.get("lobos_huerto", {}).get("estado") == "completada" and not flags.get("lobos_recompensa_pagada"):
            $ flags["lobos_recompensa_pagada"] = True
            $ registrar_recompensa("La manada del huerto", oro=50)
            granjero "Te debía estas cincuenta monedas. Gracias por proteger los cultivos."
            return

        "Devolver la herramienta robada" if inventario.get("herramienta_granjero", 0) > 0 and not flags.get("objeto_granjero_devuelto", False):
            $ flags["objeto_granjero_devuelto"] = True
            $ devolver_objeto_tutorial("herramienta_granjero")
            p "Encontré esto entre las cosas de un goblin."
            "El granjero la reconoce antes de que [player_name!q] termine de extender la mano."
            granjero "Mi podadera."
            "Pasa el pulgar por una muesca del mango y su expresión se afloja apenas."
            granjero "La hizo Bram hace años. Pensé que ya podía despedirme de ella."
            granjero "Gracias. Llévate también esta madera dura; Bram puede usarla para el mango de un arma."
            $ flags["granjero_madera_forja"] = True
            $ registrar_recompensa("Recompensa del granjero", objetos={"hierba": 1, "madera_dura": 1}, diario="El granjero agradeció que devolviera la herramienta de Bram.")
            $ agregar_diario("Devolví al granjero una herramienta hecha por Bram que los goblins habían robado.")
            return
        "La madera para la forja" if flags.get("objeto_granjero_devuelto", False) and not flags.get("granjero_madera_forja", False):
            granjero "Te debía un agradecimiento por mi herramienta. Esta madera dura puede servirle a Bram para un mango."
            $ flags["granjero_madera_forja"] = True
            $ registrar_recompensa("Madera para la forja", objetos={"madera_dura": 1})
            return
        "Trabajar una tarde — 40 monedas" if bloque == "tarde" and flags.get("granjero_trabajo_dia", 0) != dia:
            granjero "Si vas a quedarte, agarra esa pala. Las plantas no se impresionan con Dones."
            "Pasas la tarde cargando agua, retirando maleza y enderezando cercas. Cuando terminas, tienes tierra hasta donde no sabías que llegaba la tierra."
            $ registrar_recompensa("Trabajo del granjero", oro=40)
            $ flags["granjero_trabajo_dia"] = dia
            granjero "Bien trabajado. Cuarenta monedas. Y no digas que nunca te pagué por ensuciarte."
            $ avanzar_bloque()
            $ agregar_diario("Trabajé una tarde en el huerto y gané 40 monedas.")
            return
        "¿Hay lobos?" if not flags.get("talk_granjero_lobos", False):
            $ flags["talk_granjero_lobos"] = True
            granjero "Una manada de tres ronda los cultivos. El grande ya se metió hasta el huerto; los otros dos lo siguen desde el bosque."
            granjero "Nadia también lo vio. Si vas a hablar con ella, seguro te dirá lo mismo: primero saca al grande de aquí."
            $ agregar_diario("Una manada de tres lobos amenaza el huerto. El líder grande es el peligro inmediato; Nadia también está pendiente del problema.")
        "Me ocupo de la manada" if not mision_lobos:
            granjero "Bien. Primero el grande si todavía sigue vivo. Después quedan los otros dos."
            $ mision_lobos = True
            $ iniciar_mision("lobos_huerto", "Lobos en el huerto", "Una manada de tres lobos ronda los cultivos. El líder grande entra hasta el huerto; los otros dos permanecen cerca del bosque.", "Elimina la manada que amenaza el huerto.", str(lobos_matados) + "/3")
            return
        "¿Cómo va el huerto?" if mision_lobos and lobos_matados < 3:
            $ actualizar_mision("lobos_huerto", progreso=str(lobos_matados) + "/3")
            granjero "Quedan [3-lobos_matados]."
            return
        "Los lobos ya no están" if mision_lobos and lobos_matados >= 3 and diario_misiones_secundarias.get("lobos_huerto", {}).get("estado") == "activa":
            granjero "Lo sé. La tierra volvió a quedarse quieta. Gracias."
            $ completar_mision("lobos_huerto", "Los tres lobos del huerto fueron eliminados y los cultivos vuelven a estar seguros.")
            $ registrar_recompensa("La manada del huerto", oro=50)
            $ flags["lobos_recompensa_pagada"] = True
            granjero "Cincuenta monedas, como corresponde. Me devolviste algo más que tres cercas intactas."
            $ agregar_diario("El huerto vuelve a estar tranquilo después de eliminar a los tres lobos.")
            return
        "Hablar del río y la pesca" if not flags.get("granjero_rio_hablado", False):
            $ flags["granjero_rio_hablado"] = True
            $ renpy.say(granjero, ayuda_idioma("El claro de abajo tiene agua limpia. Las sombras que ves no son el pez: es el sitio donde estuvo hace un instante.", "The clearing below has clean water. The shadows you see aren't the fish: they're where it was a moment ago."))
            $ renpy.say(granjero, ayuda_idioma("Los chicos del pueblo pescan allí con lanza. Tres clases de sombra: la que se queda, la que cruza y la que casi no se ve. Cuenta antes de lanzar.", "The village kids fish there with spears. Three kinds of shadow: one that lingers, one that crosses, and one you can barely see. Count before you throw."))
            $ agregar_diario(ayuda_idioma("El granjero me enseñó a leer las sombras del río antes de lanzar la lanza.", "The farmer taught me to read the river shadows before throwing the spear."))
            return
        "Aprender a pescar con lanza" if flags.get("granjero_rio_hablado", False):
            call cabana_act_pescar(None)
            return
        "¿Cómo era el huerto antes?" if not flags.get("granjero_huerto_historia", False):
            $ flags["granjero_huerto_historia"] = True
            $ renpy.say(granjero, ayuda_idioma("Antes había más cerca de la casa. Mi padre decía que un huerto se cuida como se cuida a alguien que no puede hablar. Yo me reía. Ya no me río.", "It used to be closer to the house. My father said a garden is tended like someone who can't speak. I laughed then. I don't laugh now."))
            $ renpy.say(granjero, ayuda_idioma("Cuando los lobos llegaron, lo primero que pensé no fue en la cosecha. Fue en quién se quedaría sin comer si yo fallaba.", "When the wolves came, the first thing I thought of wasn't the harvest. It was who would go hungry if I failed."))
            $ agregar_diario(ayuda_idioma("El granjero me contó cómo era el huerto antes y por qué le importa tanto.", "The farmer told me what the garden used to be like and why it matters so much to him."))
            return
        "Probar el escudo en la senda":
            call cabana_act_escudo(None)
            return
        "Echar un pulso":
            call cabana_act_pulso(None)
            return
        "Adiós":
            granjero "Mmm..."
            return
    return

label dialogo_hector:
    if dia == 2 and bloque == "mañana":
        hector "Ya salgo a trabajar al bosque. Dile a Nadia que llevé la comida. Nos vemos a la vuelta."
    hector "Hola, [player_name]."
    menu:
        "Prepararme para el examen: Armas y defensa" if preparando_examen_aldric():
            call examen_pista_hector
            return
        "¿Cómo estás?" if not flags.get("talk_hector_estado", False):
            $ flags["talk_hector_estado"] = True
            "Héctor acomoda un tronco contra la pared antes de contestar."
            hector "Trabajando. Si me siento cinco minutos, alguien recuerda otra cosa que necesita madera."
            hector "Hoy reparé la silla de Greta por tercera vez. Dice que la madera es mala. La vi usarla para alcanzar el tejado."
            p "¿Le dijiste algo?"
            hector "Sí: que para el próximo tejado le fabrico una escalera y me ahorro una discusión."
            $ agregar_diario("Héctor está ocupado. Quiere que Dorian entrene.")
        "¿Sabes algo de los lobos?" if not flags.get("talk_hector_lobos", False):
            $ flags["talk_hector_lobos"] = True
            hector "El grande no huye con los demás. Mira dónde pisas: entre las raíces ni siquiera yo puedo correr con un hacha."
            hector "Y pide compañía. Volver con ayuda no tiene nada de vergonzoso."
            $ agregar_diario("Héctor dice que el lobo grande es rápido.")
        "Adiós":
            hector "Suerte."
            return
    return

label dialogo_tomas:
    tomas "¡[player_name]!"
    menu:
        "¿Cómo te fue en el examen?" if flags.get("tomas_examen_hecho", False) and not flags.get("tomas_resultado_hablado",False):
            tomas "Me quemé. Tres de diez. Aldric dice que tendré que estudiar en verano."
            p "¿Qué fue lo más difícil?"
            tomas "La parte entre la primera pregunta y la última."
            p "Podemos repasar juntos."
            tomas "Vale. Pero no le digas a Dorian que confundí los PM con el precio de las manzanas."
            $ flags["tomas_resultado_hablado"] = True
            return
        "¿También vas al examen de Aldric?" if preparando_examen_aldric():
            tomas "Sí. Dorian dice que no improvise. Eso suele decirlo después de improvisar él."
            tomas "Nos vemos en la escuela. ¿Tú ya preguntaste a los vecinos?"
            return
        "¿Qué haces?" if not flags.get("talk_tomas_hacer", False):
            $ flags["talk_tomas_hacer"] = True
            tomas "Estudiando."
            if flags.get("tomas_examen_hecho", False):
                tomas "Ahora me toca estudiar en verano. Me quemé en el examen de Aldric."
            elif preparando_examen_aldric():
                tomas "Tengo la misma prueba que tú. Aldric quiere siete de diez."
            else:
                tomas "Aldric está preparando un examen. No me gusta cómo sonríe cuando corrige preguntas."
            $ agregar_diario("Tomás está estudiando para un examen.")
        "¿Quieres contarme un secreto?" if not flags.get("talk_tomas_secreto", False):
            $ flags["talk_tomas_secreto"] = True
            tomas "Dorian practica cuando cree que nadie lo mira."
            tomas "Y cuando falla una vez, repite diez. Después dice que era calentamiento."
            p "Eso sí parece Dorian."
            tomas "Sí. Lo que no dice es por qué lo hace."
            $ agregar_diario("Tomás dice que Dorian tiene miedo de no ser suficiente.")
            $ modificar_afinidad("dorian", 1)
        "Suerte":
            tomas "Gracias."
            return
    return

label dialogo_nadia:
    nadia "[player_name!q], cuidado con ese cesto. Las semillas no distinguen entre una bota y un desastre natural."
    menu:
        "Prepararme para el examen: Materiales y botín" if preparando_examen_aldric():
            call examen_pista_nadia
            return
        "Entregar el paquete de Mira" if puede_entregar_mira("nadia"):
            nadia "El remedio de Mira. Justo lo que esperaba. Gracias, [player_name!q]."
            $ entregar_encargo_mira("nadia")
            return
        "Hablar de la prueba de Tierra ya completada" if prueba_don_completada("tierra") and (player_don is None or not flags.get("prueba_don_punto_tierra")):
            call don_tierra
            return
        "¿Qué Don usas?" if not conoce_don_portador('tierra',flags,diario_misiones_secundarias):
            nadia "Tierra. Puedo transmitírtelo, pero primero quiero ver cómo te ocupas de un problema que afecta a otros."
            nadia "Si vas a pedir mi prueba, no vengas pensando que demostrar fuerza y cuidar de los tuyos son lo mismo."
            $ flags['dialogo_nadia_don_tierra']=True
        "Quiero ganarme el Don de Tierra" if prueba_don_dialogo_disponible("tierra",flags,diario_misiones_secundarias):
            nadia "Entonces empieza por algo que sí importa. El lobo grande de la manada se metió en el huerto."
            nadia "Puedes ir solo o pedir ayuda. Si quieres compañía, habla con Dorian o con Mira antes de enfrentarlo."
            $ flags["prueba_tierra_aceptada"] = True
            $ flags["ayuda_tierra"] = "ninguna"
            $ iniciar_mision("don_tierra", "La prueba de Nadia", "Nadia puede transmitirme el Don de Tierra. Para ella, proteger no significa lucirse: significa resolver el problema sin olvidar a quienes dependen de ti.", "Derrota al lobo grande del huerto. Puedes hablar con Dorian o Mira para pedir ayuda.", "Ayuda: ninguna")
            return
        "Recuérdame la prueba" if flags.get("prueba_tierra_aceptada", False) and not flags.get("prueba_tierra_superada", False):
            if flags.get("ayuda_tierra", "ninguna") == "ninguna":
                nadia "Ve al huerto y enfrenta al líder. Si quieres ayuda antes, habla con Dorian o con Mira."
            else:
                nadia "Ya tienes compañía. Ve al huerto; el líder de la manada sigue ahí."
            return
        "Volví por el Don de Tierra" if flags.get("prueba_tierra_superada", False) and diario_misiones_secundarias.get("don_tierra", {}).get("estado") == "activa":
            nadia "Bien. No importa si pediste ayuda. Saber cuándo hacerlo también es cuidar de los tuyos."
            call don_tierra
            return
        "¿Cómo está la familia?" if not flags.get("talk_nadia_familia", False):
            $ flags["talk_nadia_familia"] = True
            nadia "La familia crece; la mesa no. Estoy pensando en pedirle a Héctor otra, pero primero tendría que conseguir que dejara de repararle sillas a todo el pueblo."
            nadia "Dorian intenta cargar con toda la familia él solo y luego finge que no."
            $ agregar_diario("Nadia ve en Dorian un protector, aunque él intente cargar con más responsabilidad de la que le corresponde.")
        "Adiós":
            nadia "Cuidado con el camino."
            return
    return

label dialogo_forastero:
    if flags.get("forastero_partio", False):
        "El forastero ya se ha marchado."
        return
    forastero "¿Qué quieres preguntar?"
    menu:
        "Prepararme para el examen: La Sombra y los elementos" if preparando_examen_aldric():
            call examen_pista_forastero
        "¿Quién eres?" if not flags.get("talk_forastero_quien", False):
            $ flags["talk_forastero_quien"] = True
            forastero "Un investigador. Esta aldea está resultando más interesante de lo previsto. Familias distintas, respuestas distintas… hay mucho que aprender."
            p "¿Un científico?"
            forastero "Científico. Sí, esa palabra me gusta. Permite hacer preguntas sin que todos esperen una plegaria."
        "Volver a hablar del Don de Sombra" if flags.get("sombra_prueba_superada") and (player_don is None or not flags.get("prueba_don_punto_sombra")):
            call don_sombra
            return
        "Quiero aprender de ti" if not flags.get("sombra_prueba_aceptada", False):
            forastero "Tres preguntas y un encargo. Después comprobaremos tu reacción en combate. Puedo transmitirte un Don; me interesa saber qué harás con él."
            menu:
                "Acepto":
                    $ flags["sombra_prueba_aceptada"] = True
                    $ iniciar_mision("don_sombra", "Las preguntas del forastero", "Un científico viajero me propone tres dilemas y un encargo a cambio del Don de Sombra.", "Responde sus tres preguntas.", "0/4")
                    call preguntas_forastero
                "Ahora no":
                    pass
        "Continuar las preguntas" if flags.get("sombra_prueba_aceptada", False) and len(flags.get("sombra_respuestas", [])) < 3:
            call preguntas_forastero
        "Hablar del encargo" if len(flags.get("sombra_respuestas", [])) == 3 and not flags.get("sombra_robo_aceptado", False):
            forastero "La iglesia conserva un libro antiguo sobre el alma. Ysolda no me permitirá estudiarlo. Traémelo y podremos terminar tu prueba."
            forastero "Hazlo de noche. Durante el día Ysolda lo lleva siempre encima; por la noche lo guarda en un cajón de su escritorio."
            forastero "Ella quiere protegerlo. Yo necesito lo que contiene. Puedes decidir que su permiso importa más; entonces no habrá encargo."
            menu:
                "Acepto robar el libro":
                    $ flags["sombra_robo_aceptado"] = True
                    $ actualizar_mision("don_sombra", objetivo="Ve de noche a la iglesia, distrae a Ysolda y roba el libro de su escritorio.", progreso="3/4")
                "No voy a hacerlo":
                    forastero "Entonces hemos terminado por ahora."
        "Entregar el libro antiguo" if flags.get("sombra_libro_robado", False):
            $ flags["sombra_libro_robado"] = False
            $ flags["sombra_libro_entregado"] = True
            forastero "Excelente. Lo has conservado intacto. Ahora falta la prueba de combate: observaré cómo reaccionas cuando no puedes imponerte por fuerza."
            call batalla_prueba_forastero
        "Adiós":
            return
    return

label dialogo_loba:
    loba "..."
    "La loba te observa. Hay algo demasiado humano en sus ojos."
    if flags.get("regreso_aldenbrock", False):
        "Reconoce el olor de la familia de Dorian y de sus pertenencias."
    return

label prueba_tierra_huerto:
    $ _ayuda_tierra = flags.get("ayuda_tierra", "ninguna")
    if _ayuda_tierra == "ninguna":
        "El lobo grande levanta la cabeza entre los cultivos. Esta vez estás solo."
    elif _ayuda_tierra == "ambos":
        "Dorian y Mira llegan contigo al huerto. El lobo grande se interpone entre el grupo y los cultivos."
    else:
        "[_ayuda_tierra.capitalize()] llega contigo al huerto. El lobo grande ya los vio."
    $ _party_antes_tierra = list(party_activa)
    $ _reserva_antes_tierra = list(party_reserva)
    if _ayuda_tierra in ("dorian", "ambos") and "dorian" not in party_activa:
        $ party_activa.append("dorian")
    if _ayuda_tierra in ("mira", "ambos") and "mira" not in party_activa:
        $ party_activa.append("mira")
    scene bg_huerto_plantacion
    $ _lobo_tierra = crear_enemigo("Lobo Líder del Huerto", 34, 0, 7, 3, 6, "tierra", "corte", False, "lobo_salvaje1")
    call iniciar_batalla([_lobo_tierra])
    $ _resultado_tierra = _return
    $ party_activa[:] = _party_antes_tierra
    $ party_reserva[:] = _reserva_antes_tierra
    if _resultado_tierra:
        $ flags["prueba_tierra_superada"] = True
        if not flags.get("lobo_lider_huerto_derrotado", False):
            $ flags["lobo_lider_huerto_derrotado"] = True
            $ lobos_matados = min(3, lobos_matados + 1)
        $ actualizar_mision("don_tierra", "El líder de la manada ya no amenaza el huerto. Nadia querrá saber cómo resolví el problema.", "Vuelve con Nadia.", "Completado")
        if mision_lobos:
            $ actualizar_mision("lobos_huerto", progreso=str(lobos_matados) + "/3")
        "El líder cae. Los otros lobos se dispersan hacia el borde del bosque."
    return

label entrenar_con_mira:
    if caidos.get("mira", 0):
        mira "Primero necesito recuperarme. Vayamos al templo antes de entrenar."
        return
    scene bg_claro_entrenamiento
    show mira neutral at sprite_dialogo
    show prota1 as prota_sprite at sprite_prota_dialogo
    "Mira te espera en el claro de entrenamiento."
    mira "Si quieres, te explico la magia antes de empezar."
    menu:
        "Explícame la magia":
            mira "La magia consume PM. Dormir los recupera."
            mira "Los elementos buscan provocar estados; no existe una rueda simple de 'esto gana a aquello'."
            mira "Las curas pueden usarse fuera del combate. Los buffs, no."
        "Entrenemos":
            pass
    mira "¿Listo para entrenar?"
    $ enemigos = [crear_enemigo("Goblin", 25, 0, 8, 3, 6, "tierra", "impacto", False, "goblin1")]
    $ _grupo_antes_entrenamiento = grupo_entrenamiento("mira")
    call iniciar_batalla(enemigos, "bg_claro_entrenamiento", nonlethal=True)
    $ restaurar_grupo_temporal(_grupo_antes_entrenamiento)
    show mira neutral at sprite_dialogo
    show prota1 as prota_sprite at sprite_prota_dialogo
    if _return:
        "¡Bien hecho!"
        $ registrar_recompensa("Entrenamiento de Mira", oro=10, experiencia=15)
        $ modificar_afinidad("mira", 1)
        mira "Buen trabajo, [player_name]."
    else:
        "Necesitas descansar."
    return

label entrenar_con_dorian:
    if caidos.get("dorian", 0):
        dorian "Primero necesito recuperarme. Vayamos al templo antes de entrenar."
        return
    scene bg_claro_entrenamiento
    show dorian neutral at sprite_dialogo_orientado("dorian")
    show prota1 as prota_sprite at sprite_prota_dialogo
    dorian "Antes de pelear: el arma importa tanto por sus stats como por su estilo."
    dorian "Cambiar tu build puede cambiar cómo resuelves una pelea."
    "Dorian te espera en el claro de entrenamiento."
    dorian "¿Listo para entrenar?"
    $ enemigos = [crear_enemigo("Lobo", 30, 0, 8, 3, 7, "tierra", "corte", False, "lobo_salvaje1")]
    $ _grupo_antes_entrenamiento = grupo_entrenamiento("dorian")
    call iniciar_batalla(enemigos, "bg_claro_entrenamiento", nonlethal=True)
    $ restaurar_grupo_temporal(_grupo_antes_entrenamiento)
    show dorian neutral at sprite_dialogo_orientado("dorian")
    show prota1 as prota_sprite at sprite_prota_dialogo
    if _return:
        "¡Bien hecho!"
        $ registrar_recompensa("Entrenamiento de Dorian", oro=10, experiencia=15)
        $ modificar_afinidad("dorian", 1)
        dorian "Buen trabajo, [player_name]."
    else:
        "Necesitas descansar."
    return

label estudiar_con_aldric:
    scene bg_escuela_interior
    if bloque == "tarde" and not flags.get("estudio_tarde_interrumpido", False):
        call estudio_interrupcion
        return
    if estudios_aldric >= 5:
        aldric "Ya no me quedan runas que enseñarte. Busca otra forma de aprender."
        return
    "Dedicas una tanda completa a estudiar con Aldric."
    aldric "Bien. Repasemos las runas."
    $ ganar_exp(10)
    $ intelecto += 1
    $ estudios_aldric += 1
    $ avanzar_bloque()
    aldric "Bien hecho. Tu intelecto mejora."
    $ renpy.say(None, ayuda_idioma("Sesiones con Aldric: %d de 5.", "Sessions with Aldric: %d of 5.") % estudios_aldric)
    return

label resucitar_en_templo:
    scene bg_templo
    python:
        _caidos_rev = [pid for pid in list(store.caidos.keys()) if store.caidos.get(pid, 0) and not ("personaje_muerte_definitiva" in globals() and personaje_muerte_definitiva(pid))]
        _caidos_perm = [pid for pid in list(store.caidos.keys()) if store.caidos.get(pid, 0) and ("personaje_muerte_definitiva" in globals() and personaje_muerte_definitiva(pid))]
    if not _caidos_rev:
        if _caidos_perm:
            ysolda "Hay pérdidas que ni la Luz ni mis manos pueden deshacer."
        else:
            ysolda "No tienes compañeros caídos."
        return
    ysolda "En Aldenbrock no voy a cobrarte por devolver a alguien con vida."
    python:
        for _pid in _caidos_rev:
            store.caidos.pop(_pid, None)
            if hasattr(store, "caidos_tiempo"):
                store.caidos_tiempo.pop(_pid, None)
    $ restaurar_grupo()
    return


label dialogo_perrin:
    if current_node == "escuela" and not flags.get("camara_perrin", False):
        call entrega_camara_perrin
    perrin "Estoy anotando todo. Algún día esto va a ser un bestiario de verdad."
    menu:
        "Prepararme para el examen: Observar criaturas" if preparando_examen_aldric():
            call examen_pista_perrin
            return
        "¿Por qué un bestiario?":
            perrin "Quiero entrar a un gremio de aventureros, pero tengo diecisiete y todavía no desperté un Don."
            perrin "Así que mientras tanto observo, aprendo y vendo información."
        "¿Intercambias objetos?":
            perrin "Si traes cantidades de cosas comunes, a veces puedo conseguirte algo mejor. Tengo buen ojo para los tratos."
            $ flags["perrin_intercambios"] = True
            call trueques_perrin
        "¿Qué son los stats?":
            perrin "Fuerza, defensa, agilidad y todo eso. Lía dice que explico demasiado."
        "Nada":
            return
    return

label dialogo_lia:
    lia "Perrin llama a esto investigación. Yo lo llamo vacaciones con demasiados monstruos."
    menu:
        "Prepararme para el examen: Prepararse y pedir ayuda" if preparando_examen_aldric():
            call examen_pista_lia
            return
        "¿Por qué lo sigues?":
            lia "Porque siempre lo he hecho. Y porque alguien tiene que recordarle comer cuando ve una huella interesante."
        "Cambiar materiales por armas":
            call trueques_lia
        "¿Qué opinas de los Dones?":
            lia "Son útiles y peligrosos. Tener uno no te hace buena persona y no tenerlo no te vuelve inútil."
        "Nada":
            return
    return
