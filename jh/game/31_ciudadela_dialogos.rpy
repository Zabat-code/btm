# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 31_ciudadela_dialogos.rpy
#  Diálogos, eventos por día y loop de la Ciudadela
# ════════════════════════════════════════════════════════════════

default dia_ciudadela = 1

define sacerdote_ciudadela = Character("Sacerdote del Templo", color="#d6c9a5")

label dialogo_ysolda_ciudadela:
    call ysolda_comenta_falsa_alarma
    if not flags.get("ysolda_boche_sacerdote", False):
        $ flags["ysolda_boche_sacerdote"] = True
        call evento_sacerdote_clasista

    ysolda "Perdona si tardo en responder. Hoy faltan manos para todo."
    menu:
        "¿Cómo están los refugiados?":
            ysolda "Peor de lo que les digo. Mejor de lo que temía."
            ysolda "Mientras tengan comida, un sitio donde dormir y alguien que recuerde sus nombres, podemos seguir."
        "¿Alguien vio a Dorian?" if flags.get("dorian_perdido", False) and not flags.get("dorian_recuperado", False) and not flags.get("buscar_dorian", False):
            ysolda "Adela, una mujer que vive junto al sendero de las rocas, oyó gruñidos cerca de una cueva. La patrulla encontró tela de Aldenbrock por allí."
            ysolda "No sé si es de Dorian. Dejé el aviso con Irene. Investigad con cuidado: cerraron la cueva por temor a un troll."
            if "mira" in party_activa:
                mira "Vamos. No podemos dejar ese rastro sin mirar."
            $ aceptar_busqueda_dorian_cueva()
            return
        "¿Hay un lugar donde pueda dormir?":
            ysolda "Sí. Yo llevo la lista de camas y mantas. No es una posada, pero nadie de Aldenbrock va a dormir en la calle mientras pueda evitarlo."
            call dormir_refugio_ysolda
            return
        "¿Puedes resucitar a mis compañeros?":
            call resucitar_en_templo_ciudadela
            return
        "¿Necesitas ayuda con suministros?" if not flags.get("ysolda_pociones_refugiados", False):
            call ysolde_mision_pociones
            return
        "¿Perdiste algo durante la huida?" if not flags.get("ysolda_libros_recuperados", False):
            call ysolda_mision_libros_cueva
            return
        "¿Por qué te gusta ayudar a los niños?" if not flags.get("ysolda_acogida_hablada", False):
            call arcos_ysolda_acogida
        "¿Qué sueñas para ti?" if flags.get("ysolda_acogida_hablada", False) and not flags.get("ysolda_canto_hablado", False) and dia_ciudadela != flags.get("ysolda_acogida_dia", -1):
            call arcos_ysolda_suenos
        "¿De dónde viene tu afición a apostar?" if flags.get("ysolda_canto_hablado", False) and not flags.get("ysolda_apuestas_recuerdo", False) and dia_ciudadela != flags.get("ysolda_suenos_dia", -1):
            call arcos_ysolda_apuestas
        "Charlar un rato con Ysolda" if flags.get("ysolda_acogida_hablada", False) and flags.get("ysolda_ultimo_charla_dia_c", -1) != dia_ciudadela and (not flags.get("ysolda_canto_hablado", False) or not flags.get("ysolda_apuestas_recuerdo", False) or dia_ciudadela == flags.get("ysolda_acogida_dia", -1) or dia_ciudadela == flags.get("ysolda_suenos_dia", -1)):
            $ flags["ysolda_ultimo_charla_dia_c"] = dia_ciudadela
            if not flags.get("ysolda_canto_hablado", False):
                ysolda "Hoy hay demasiado trabajo. Si vuelves otro día con más calma, te cuento algo que casi nunca digo en voz alta."
            elif not flags.get("ysolda_apuestas_recuerdo", False):
                ysolda "Prometo contarte más otro día. Ahora mismo los refugiados me necesitan despierta."
            elif dia_ciudadela % 2 == 0:
                ysolda "Gracias por quedarte un momento. Entre tanto ruido, una charla breve ayuda."
            else:
                ysolda "Hoy he visto a los niños reír un poco. Con eso me basta para seguir."
            return
        "¿Jugamos algo?":
            ysolda "Me gustaría, de verdad. Pero estoy demasiado ocupada con los refugiados."
            ysolda "Cuando esto se calme, te gano dos veces para compensar."
        "¿En qué piensas?" if bloque == "noche" and flags.get("ataque_aldea", False) and not flags.get("ysolda_recuerdo_elric", False):
            $ flags["ysolda_recuerdo_elric"] = True
            ysolda "A estas horas Elric estaría recogiendo flores para dejarlas en la iglesia al amanecer."
            ysolda "Sus favoritas eran las azules de la montaña. Siempre volvía con las manos llenas y la túnica hecha un desastre."
            "Ysolda baja la voz."
            ysolda "Oro para que San Redia te acoja y estés en paz, Elric."
        "Explorar los sótanos de los templos" if nivel >= 15:
            call menu_espiritus_elementales
            return
        "Gracias":
            ysolda "Descansa cuando puedas. Ayudar agotado sigue siendo estar agotado."
            return
    return

label dormir_refugio_ysolda:
    $ restaurar_grupo()
    $ dormir_una_tanda()
    $ dia_ciudadela += 1
    call evento_dia_ciudadela
    $ renpy.save("auto-1")
    "Ysolda encuentra un catre libre y te entrega una manta doblada."
    ysolda "No es cómodo, pero está seco. Si alguien llega herido durante la noche, quizá tenga que despertarte."
    "Duermes entre los refugiados. Al despertar, ya pasó una tanda."
    return

label evento_sacerdote_clasista:
    $ _boche_interlocutor = interlocutor_nodo_actual or "ysolda"
    $ iniciar_conversacion_nodo(_boche_interlocutor)
    python:
        for _boche_pid in ("ysolda", "sacerdote_ciudadela"):
            if _boche_pid not in reparto_conversacion:
                reparto_conversacion.append(_boche_pid)
                imagenes_conversacion[_boche_pid] = imagen_interlocutor(_boche_pid)
        presentar_reparto_dialogo("sacerdote_ciudadela")
    sacerdote_ciudadela "Hermana Ysolda, el templo no puede seguir gastando recursos consagrados en cualquiera que llegue sin una moneda."
    ysolda "Son refugiados, no clientes."
    sacerdote_ciudadela "Muchos son jornaleros. Gente sin posición, sin donaciones, sin—"
    ysolda "Sin casa. La perdieron. Esa es la parte que importa."
    sacerdote_ciudadela "Pero las provisiones del templo—"
    ysolda "Mañana puedes explicarle a San Redia por qué una manta guardada en un armario era más sagrada que una persona temblando de frío."
    "El sacerdote aprieta la mandíbula."
    ysolda "Mientras encuentras las palabras, trae dos mantas del almacén."
    sacerdote_ciudadela "...Sí, hermana."
    $ limpiar_reparto()
    $ renpy.hide("sacerdote_escena")
    $ renpy.hide("ysolda_escena")
    $ iniciar_conversacion_nodo(getattr(store, "_boche_interlocutor", None) or "ysolda")
    return

label dialogo_sacerdote_ciudadela:
    if not flags.get("ysolda_boche_sacerdote", False):
        call evento_sacerdote_clasista
        $ flags["ysolda_boche_sacerdote"] = True
    sacerdote_ciudadela "¿Necesitas algo?"
    menu:
        "¿Te molestan los refugiados?" if not flags.get("sacerdote_clase_refugiados", False):
            $ flags["sacerdote_clase_refugiados"] = True
            sacerdote_ciudadela "Me preocupa el orden. Los templos no funcionan solo con buenas intenciones."
            p "Ysolda parece pensar distinto."
            "El sacerdote acomoda la manga de su túnica con más cuidado del necesario."
            sacerdote_ciudadela "La hermana Ysolda tiene... autoridad para decidir ciertas excepciones."
            p "Eso sonó a que todavía estás recibiendo el sermón."
            sacerdote_ciudadela "No fue un sermón."
            "Pausa."
            sacerdote_ciudadela "Fue bastante peor."
        "¿Por qué obedeces a Ysolda?" if flags.get("ysolda_boche_sacerdote", False) and not flags.get("sacerdote_respeto_ysolda", False):
            $ flags["sacerdote_respeto_ysolda"] = True
            sacerdote_ciudadela "Porque lleva más años de oficio y tiene mayor rango. Fue consagrada a los catorce, al recibir la Luz de una sacerdotisa de Lumensia. Su experiencia cuenta, y lo que ha hecho por esta gente también."
            "Lo dice mirando hacia otro lado, como si admitirlo en tu cara costara demasiado."
            sacerdote_ciudadela "No confundas orgullo con ceguera."
        "Nada":
            sacerdote_ciudadela "Entonces procuraré volver a mis funciones."
            return
    return

label resucitar_en_templo_ciudadela:
    python:
        _caidos_rev = [pid for pid in list(store.caidos.keys()) if store.caidos.get(pid, 0) and not ("personaje_muerte_definitiva" in globals() and personaje_muerte_definitiva(pid))]
        _caidos_perm = [pid for pid in list(store.caidos.keys()) if store.caidos.get(pid, 0) and ("personaje_muerte_definitiva" in globals() and personaje_muerte_definitiva(pid))]
    if not _caidos_rev:
        if _caidos_perm:
            ysolda "Hay pérdidas que ni la Luz ni mis manos pueden deshacer."
        else:
            ysolda "No tienes compañeros caídos."
        return
    if oro < 60:
        ysolda "Necesitas 60 monedas para la resurrección."
        return
    $ oro -= 60
    ysolda "El templo oficial cobra más. Yo solo pido lo necesario para comida, vendas y refugio."
    ysolda "Que la Luz los devuelva."
    python:
        for _pid in _caidos_rev:
            store.caidos.pop(_pid, None)
            if hasattr(store, "caidos_tiempo"):
                store.caidos_tiempo.pop(_pid, None)
    $ restaurar_grupo()
    return

label dialogo_mira_ciudadela:
    # Primera escena contextual del refugio: enseña que "ayudar" también exige leer el ambiente.
    if current_node == "barrio_refugiados" and not flags.get("mira_refugio_delicado_visto", False):
        call mira_refugio_trabajo_delicado
        return

    if current_node == "barrio_refugiados":
        if flags.get("mira_refugio_forzado_desastre", False) and not flags.get("mira_refugio_disculpa", False):
            "Mira levanta la vista cuando te acercas. Después mira deliberadamente el frasco azul que casi rompiste la última vez."
            mira "Antes de que preguntes: sí, todavía estoy enojada un poquito."
        else:
            "Mira está entre cajas de vendas, frascos y listas de nombres."
            mira "Si vienes a ayudar, primero mira qué estoy haciendo. Esa parte suele ahorrar accidentes."
    elif current_node == "templo_refugio":
        call dialogos_contexto_companeros("templo_saludo")
    else:
        mira "Estoy ayudando donde haga falta. Hoy parece que hace falta en todas partes."

    menu:
        "¿Qué cambia al atender en el templo?" if current_node == "templo_refugio":
            call mira_templo_atencion

        "Disculparme por insistir" if flags.get("mira_refugio_forzado_desastre", False) and not flags.get("mira_refugio_disculpa", False):
            $ flags["mira_refugio_disculpa"] = True
            p "Lo del frasco fue culpa mía. Dijiste que era delicado y seguí insistiendo."
            "Mira sigue escribiendo durante dos líneas más antes de dejar la pluma."
            mira feliz "Gracias. No por disculparte. Por entender qué hiciste mal."
            mira "Ahora sí puedes ayudar: lleva estas vendas a la mesa del fondo. Sin creatividad."
            $ modificar_afinidad("mira", 2)
            $ agregar_diario("Me disculpé con Mira por forzar una ayuda que no necesitaba. Esta vez esperé instrucciones.")

        "Ayudarla con los suministros" if current_node == "barrio_refugiados" and not flags.get("mira_refugio_suministros", False):
            $ flags["mira_refugio_suministros"] = True
            p "¿Qué hago?"
            mira "Separa lo útil de lo que alguien guardó por lástima. Una venda con moho no mejora por buenas intenciones."
            "Trabajáis un rato sin hablar. Mira revisa tu montón y mueve dos cosas al suyo."
            p "¿Eso era una prueba?"
            mira "No. Pero la reprobaste igual."
            $ modificar_afinidad("mira", 1)
            $ agregar_diario("Ayudé a Mira a ordenar suministros para los refugiados. Incluso agotada, sigue pendiente de que nada útil se desperdicie.")

        "[[PER 6] Parece que necesitas silencio, no otra mano" if current_node == "barrio_refugiados" and percepcion >= 6 and not flags.get("mira_refugio_percepcion", False):
            $ flags["mira_refugio_percepcion"] = True
            p "No te falta una mano. Te falta que nadie toque nada durante cinco minutos."
            "Mira deja de mover el mortero. Te mira, primero sorprendida y después divertida."
            mira "Qué desagradable que me conozcas tanto."
            p "Puedo irme."
            mira "No. Quédate. Pero en modo decorativo."
            $ modificar_afinidad("mira", 2)

        "¿Qué te gustaría hacer cuando esto se calme?":
            call arcos_mira_suenos

        "Quedarme un rato contigo":
            call arcos_mira_compania

        "¿Cómo estás?":
            "Mira tarda en responder; primero termina de doblar una venda."
            mira "Funcionando. Pregúntame otra vez cuando deje de haber gente esperando algo."
            p "Eso no respondió la pregunta."
            mira "Precisamente."
            $ modificar_afinidad("mira", 1)

        "¿Pensaste en volver a Aldenbrock?" if not flags.get("arco_mira_iniciado",False) and not flags.get("regreso_aldenbrock",False):
            mira "Sí."
            "Sus dedos dejan de ordenar los frascos durante apenas un instante."
            mira "Pero no quiero volver sola."
            menu:
                "Voy contigo":
                    $ modificar_afinidad("mira", 3)
                    $ flags["arco_mira_iniciado"] = True
                    mira "Bien. Entonces no lo pienso discutir más."
                "Todavía no puedo prometerlo":
                    mira "Está bien. Prefiero eso a una promesa que no puedas cumplir."

        "Nos vemos":
            if current_node == "barrio_refugiados":
                mira "Sí, sí. Abandóname con mis treinta y siete vendas y mi gloriosa vida social."
                "No levanta la vista, pero está sonriendo."
            else:
                mira "Trae manos la próxima vez. Las tuyas sirven a ratos."
            return
    return

label mira_refugio_trabajo_delicado:
    $ flags["mira_refugio_delicado_visto"] = True
    "Mira sostiene un frasco sobre una mesa improvisada. Con la otra mano mide gotas en un recipiente tan pequeño que hasta respirar cerca parece mala idea."
    p "¿Necesitas ayuda?"
    mira "La agradezco. Pero ahora mismo estoy con algo delicado. Dame un minuto."

    menu:
        "Ayudar de todas formas":
            p "Puedo sostener eso."
            mira "[player_name!q], dije que—"
            "Extiendes la mano justo cuando Mira gira el frasco. Los dos intentan corregir el movimiento al mismo tiempo."
            "Una línea azul cruza la mesa. El olor medicinal llena el aire."
            "Mira cierra los ojos. Cuenta hasta tres."
            mira enojada "Fantástico. Acabamos de convertir media hora de trabajo en una mancha muy cara."
            p "Puedo limpiarlo."
            mira "Eso también puedo hacerlo sola. Esta vez, por favor, créeme."
            $ flags["mira_refugio_forzado_desastre"] = True
            $ modificar_afinidad("mira", -2)
            $ agregar_diario("Insistí en ayudar a Mira cuando trabajaba con una mezcla delicada y terminé arruinándola. A veces ayudar empieza por escuchar.")

        "Quedarme mirando":
            p "Está bien. Me quedo quieto."
            mira "Eso quiero verlo."
            "Mira vuelve al mortero. Durante unos segundos solo se oye vidrio, piedra y gente hablando al otro lado del refugio."
            mira "¿Te acuerdas de los dos chicos de la escuela que juraban que papá los odiaba?"
            p "Los que copiaban hasta los errores."
            mira "Esos. Resulta que uno terminó de ayudante del molinero y el otro sigue diciendo que el examen estaba mal redactado."
            p "Tal vez lo estaba."
            mira "No empieces. Papá podía escuchar una crítica a sus exámenes desde tres calles de distancia."
            "Sonríe sin dejar de trabajar."
            mira "A veces me pregunto cómo terminamos siendo amigos tú, Dorian y yo. Nuestras casas eran rarísimas de maneras completamente distintas."
            mira "Si hubieras podido elegir de niño... ¿habrías preferido crecer en casa de Dorian o en la mía?"
            menu:
                "En casa de Dorian":
                    p "La de Dorian. Siempre había comida y alguien discutiendo."
                    mira "Sí. Héctor podía convertir pedir la sal en entrenamiento militar."
                    mira "Pero Nadia nunca dejaba que nadie se fuera con hambre."
                    $ flags["mira_charla_casa_elegida"] = "dorian"
                "En tu casa":
                    p "La tuya. Había libros, pociones y siempre estaba pasando algo raro."
                    mira "Eso es una descripción muy amable de crecer entre papá y mamá."
                    mira "Uno corregía cómo pensabas. La otra corregía cómo te habías lastimado mientras pensabas."
                    $ flags["mira_charla_casa_elegida"] = "mira"
                "En la mía":
                    p "La mía. Bram habla poco, pero nunca tuve que preguntarme si estaba ahí."
                    "Mira deja el frasco en la mesa con cuidado."
                    mira "Sí. Eso siempre me gustó de tu casa. Incluso cuando nadie decía nada, no se sentía vacía."
                    $ flags["mira_charla_casa_elegida"] = "kael"
            mira "Listo. Ya puedes volver a moverte."
            p "¿Aprobé el modo decorativo?"
            mira "Con honores."
            $ flags["mira_refugio_charla_pasado"] = True
            $ modificar_afinidad("mira", 2)
            $ agregar_diario("Mientras Mira trabajaba hablamos de nuestras familias y de cómo crecimos juntos. A veces quedarse quieto ayuda más que intervenir.")

        "[[INT 6] Pasarle solo lo que pida" if intelecto >= 6:
            p "Dime qué necesitas y no toco nada más."
            "Mira te mira por encima del frasco."
            mira "Mortero pequeño. Después la tira limpia. En ese orden."
            "Esperas cada indicación antes de moverte. La mezcla cambia lentamente de azul oscuro a transparente."
            mira "Eso sí es ayudar."
            p "Voy a anotarlo para la próxima."
            mira "Por favor. En letras grandes."
            $ flags["mira_refugio_ayuda_precisa"] = True
            $ modificar_afinidad("mira", 2)

        "Mejor vuelvo luego":
            p "Está bien. Vuelvo cuando no estés operando una bomba líquida."
            mira "No es una bomba."
            "Pausa."
            mira "...pero sí, mejor."
            p "Qué despedida tan cálida."
            mira "Estoy ocupada, [player_name!q]. Siéntete querido por tu cuenta cinco minutos."
            "Cuando ya te estás alejando, escuchas:"
            mira "Y vuelve."
            $ flags["mira_refugio_se_fue"] = True
    return

label dialogo_dorian_ciudadela:
    if flags.get("hacha_hector_recuperada") and not flags.get("dorian_hacha_misterio_hablado"):
        dorian "Encontré un hacha nueva. Bueno... nueva para mí."
        p neutral "¿La que llevaba el troll?"
        "Dorian aprieta la correa que la sujeta. El mango está envuelto en tela."
        dorian triste "Sí. No quiero hablar de eso todavía."
        "Su mirada vuelve al envoltorio antes de cambiar de tema."
        $ flags["dorian_hacha_misterio_hablado"] = True
    if not flags.get("dorian_recuperado", False):
        dorian "Todavía no estoy listo para volver. Necesito saber de mi padre."
        return

    if current_node == "ciudadela_plaza":
        dorian "Esta ciudad tiene demasiada gente caminando como si supiera adónde va. Me pone nervioso."
    elif current_node == "barrio_refugiados":
        dorian "Mira estaba aquí esta mañana. Le dije que se fuera a descansar un rato. No me creyó hasta que empecé a cargar cajas."
    elif current_node in ("taberna_marta", "posada_marta"):
        dorian "Si vienes a decirme que esto cuenta como entrenamiento, te compro una bebida. Si vienes a juzgarme, te la compras tú."
    else:
        dorian "¿Qué pasa?"

    while True:
        menu:
            "Quedarme un rato" if not flags.get("dorian_silencio_ciudadela", False):
                $ flags["dorian_silencio_ciudadela"] = True
                "No hace falta hablar. Con Dorian, a veces compartir el espacio cuenta como conversación."
                if current_node in ("taberna_marta", "posada_marta"):
                    "Dorian empuja una jarra vacía hacia un lado para hacerte sitio."
                    dorian "¿Te acuerdas cuando juramos que a los veinte ya íbamos a tener la vida resuelta?"
                    p "Todavía no tengo veinte."
                    dorian "Perfecto. Nos quedan meses."
                $ modificar_afinidad("dorian", 1)

            "¿Todo bien?":
                dorian "No. Pero hoy estoy mejor que ayer. Me alcanza."
                p "Respuesta sorprendentemente adulta."
                dorian "No te acostumbres."

            "[[PER 6] Estás haciendo tiempo" if percepcion >= 6 and current_node == "ciudadela_plaza" and not flags.get("dorian_plaza_espera", False):
                $ flags["dorian_plaza_espera"] = True
                p "No estás paseando. Estás haciendo tiempo."
                dorian "¿Ahora lees mentes?"
                p "No. Llevas tres vueltas mirando la misma calle."
                "Dorian mira hacia el refugio."
                dorian "Mira no acepta relevos si cree que puede terminar sola. Si aparezco demasiado temprano, me echa."
                p "Entonces esperas a que esté demasiado cansada para discutir."
                dorian "Eso se llama estrategia."
                $ modificar_afinidad("dorian", 2)

            "¿Qué piensas de que yo lleve la voz?" if flags.get("dorian_reclutado", False) and not flags.get("dorian_liderazgo_kael", False):
                $ flags["dorian_liderazgo_kael"] = True
                dorian "Que te toca hacer la parte aburrida."
                p "Gran voto de confianza."
                dorian "[player_name!q], te conozco desde que intentaste convencer a Bram de que una ventana rota era ventilación estratégica."
                dorian "Si creyera que no puedes hacerlo, te lo diría."
                "Se encoge de hombros como si no acabara de darte una respuesta mucho más seria de lo que pretendía."
                $ modificar_afinidad("dorian", 2)

            "Nos vemos":
                dorian "No tardes."
                return

label dialogo_thrain:
    thrain "¿Traes algo que forjar?"
    menu:
        "Mostrarle mi espada" if flags.get("arma_inicial", False) and not flags.get("thrain_reconoce_bram", False):
            $ flags["thrain_reconoce_bram"] = True
            "Thrain toma el arma, la gira una vez y pasa el pulgar por la unión de la hoja con la empuñadura."
            thrain "Esto no lo hizo un aficionado. ¿Quién fue?"
            p "Mi padre. Bram, el herrero de Aldenbrock."
            thrain "Bram... el nombre no. La mano, sí. Mira esta unión: no pelea contra el metal; lo convence."
            "Devuelve la espada con más cuidado del que usó para tomarla."
            thrain "Si está entre los refugiados, mándalo aquí. Me sobra trabajo y me faltan manos que no me hagan llorar por el material."
            $ iniciar_mision("trabajo_bram_ciudadela", "Trabajo para Bram", "Thrain reconoció la calidad del trabajo de Bram y le ofreció un puesto en su herrería.", "Habla con Bram en el barrio de refugiados.", "Oferta de Thrain")
            $ agregar_diario("Thrain elogió la espada de Bram y dijo que podría darle trabajo en la Ciudadela.")
            return
        "¿Cómo funciona la forja?":
            thrain "Vendo armas por niveles. Las básicas siempre están; las avanzadas dependen de tu nivel."
            thrain "Algunos enemigos dejan armas completas; otras piezas sirven como materiales."
            thrain "Si no quieres usarlas, también compro materiales de forja al 75%%."
        "Comprar armas para el grupo":
            call arsenal_comercio
        "Vender materiales de forja":
            call arsenal_venta_materiales
        "¿Hace mucho que trabajas aquí?":
            p "¿Llevas mucho tiempo en esta herrería?"
            thrain "Unos cuantos años. Al principio reparaba bisagras y herramientas; las armas vinieron después."
            p "Entonces conoces bien a los vecinos."
            thrain "Conozco lo que rompen. Hay quien dobla la misma azada todos los meses y todavía le echa la culpa al suelo."
            p "¿Y sigues arreglándosela?"
            thrain "Claro. De algo hay que vivir."
        "[forja_titulo_inspeccion()]" if forja_inspeccion_permitida():
            call forja_thrain_inspeccion
        "No, gracias":
            return
    return

label dialogo_bram_ciudadela:
    if flags.get("bram_trabajo_thrain", False):
        if flags.get("bram_ciudadela_saludo_dia", -1) != dia_ciudadela:
            $ flags["bram_ciudadela_saludo_dia"] = dia_ciudadela
            if bloque == "mañana":
                bram "Buenos días, [player_name!q]. Ya empecé temprano; Thrain no cree mucho en perder la mañana."
            elif bloque == "tarde":
                bram "Buenas. Día pesado, pero sacar trabajo adelante sienta bien."
            else:
                bram "Buenas noches. Ya cerré lo del día. Mañana se sigue."
        elif bloque == "noche":
            bram "Thrain trabaja como si quisiera ganarle una discusión al metal. Me cae bien."
        else:
            bram "No pensé que acabaría trabajando en otra forja tan pronto. Pero las manos ocupadas piensan menos tonterías."
        menu:
            "¿Cómo va el día?" if flags.get("bram_ciudadela_charla_dia", -1) != dia_ciudadela:
                $ flags["bram_ciudadela_charla_dia"] = dia_ciudadela
                if bloque == "mañana":
                    bram "Va bien. Mejor tener algo que hacer desde temprano."
                elif bloque == "tarde":
                    bram "Duro, pero útil. Si al final del día hay comida y techo para los nuestros, compensa."
                else:
                    bram "Más tranquilo. Ya era hora de aflojar un poco."
                $ modificar_afinidad("bram", 1)
            "¿Qué tal con Thrain?" if not flags.get("bram_charla_thrain", False):
                $ flags["bram_charla_thrain"] = True
                bram "Trabaja fuerte y habla claro. No hace falta adivinarle nada, y eso se agradece."
                bram "No es lo mismo que mi forja, pero se aprende rápido cuando el otro sabe lo que hace."
                $ modificar_afinidad("bram", 2)
            "¿Cómo llevas estar lejos de casa?" if flags.get("bram_charla_thrain", False) and not flags.get("bram_charla_ciudadela", False) and dia_ciudadela != flags.get("bram_charla_thrain_dia", -2):
                $ flags["bram_charla_ciudadela"] = True
                bram "Se extraña, claro. Pero quedarse de brazos cruzados no ayuda a nadie."
                bram "Mientras pueda trabajar y traer algo de vuelta, sé para qué estoy aquí."
                $ modificar_afinidad("bram", 2)
            "[forja_titulo_ayuda()]" if forja_bram_ofertas():
                call forja_bram_ayuda
            "Luego hablamos":
                return
        $ if flags.get("bram_charla_thrain", False) and flags.get("bram_charla_thrain_dia", -1) == -1: flags["bram_charla_thrain_dia"] = dia_ciudadela
        return
    if flags.get("bram_ciudadela_saludo_dia", -1) != dia_ciudadela:
        $ flags["bram_ciudadela_saludo_dia"] = dia_ciudadela
        if bloque == "mañana":
            bram "Buenos días, hijo. Dormí lo que se pudo. ¿Tú cómo estás?"
        elif bloque == "tarde":
            bram "Buenas. Día pesado para todos, pero aquí seguimos."
        else:
            bram "Buenas noches. Mejor hablar ahora; mañana habrá que moverse otra vez."
    else:
        bram "No te preocupes por mí. Hay gente que perdió más que una casa."
    menu:
        "Thrain vio mi espada y elogió tu trabajo" if flags.get("thrain_reconoce_bram", False):
            p "El herrero de la Ciudadela vio la espada. Dijo que conocía una buena mano cuando la veía."
            bram "¿Eso dijo?"
            p "También dijo que necesita ayuda. Deberías ir. Aquí casi nadie tiene dinero para pagarte nada."
            "Bram mira alrededor del refugio antes de responder."
            bram "No me gusta dejar esto así... pero conseguir trabajo también significa poder traer comida de vuelta."
            bram "Está bien. Mañana voy a hablar con él."
            $ flags["bram_trabajo_thrain"] = True
            $ completar_mision("trabajo_bram_ciudadela", "Thrain le dio trabajo a Bram. Ahora Bram trabaja en la herrería de la Ciudadela y puede ayudar económicamente a los refugiados.")
            $ agregar_diario("Bram aceptó la oferta de Thrain. Durante el día trabajará en la herrería y por la noche volverá con los refugiados.")
            return
        "¿Cómo estás?":
            bram "Cansado. Pero entero. Por ahora alcanza."
        "¿Cómo va el día?" if flags.get("bram_ciudadela_charla_dia", -1) != dia_ciudadela:
            $ flags["bram_ciudadela_charla_dia"] = dia_ciudadela
            if bloque == "mañana":
                bram "Lento, pero vamos saliendo adelante. Eso ya es algo."
            elif bloque == "tarde":
                bram "Pesado. Hay mucho que arreglar y poca calma, pero no me voy a quedar quieto."
            else:
                bram "Mejor ahora que hace unas horas. Al menos pude sentarme un rato."
            $ modificar_afinidad("bram", 1)
        "¿En qué piensas cuando todo se complica?" if not flags.get("bram_charla_resiste", False):
            $ flags["bram_charla_resiste"] = True
            bram "En hacer lo siguiente que haga falta. Comer, arreglar, cuidar. Una cosa detrás de otra."
            bram "No sirve de mucho darle vueltas a lo que no puedo cambiar hoy."
            p "Eso suena duro."
            bram "Lo es. Pero también es lo que nos mantiene en pie."
            $ modificar_afinidad("bram", 2)
        "[forja_titulo_ayuda()]" if forja_bram_ofertas():
            call forja_bram_ayuda
        "Luego hablamos":
            return
    return

label dialogo_marta:
    marta "¿Qué vas a tomar? El agua es gratis. Si pides alcohol, te aviso cuánto te costará antes de servirlo."
    while True:
        $ _trago_precio, _trago_mp = condiciones_trago()
        menu:
            "La comida que desaparece" if pan_orfanato != "completada":
                call encargo_pan_marta
            "¿Cómo van las entregas al orfanato?" if pan_orfanato == "completada":
                marta "Nico viene de día. Nerea me pasa los nombres nuevos y yo separo las raciones antes de contar lo que queda para vender."
            "Agua":
                marta "Aquí tienes. Eso no arregla una mala noche, pero ayuda."
            "Bebida · [_trago_precio] monedas · [_trago_mp] PM":
                $ _trago_resultado, _trago_mensaje = consumir_trago()
                "[_trago_mensaje]"
                if _trago_resultado == "desmayo":
                    call despertar_por_alcohol
                    return
            "¿Sabes algo?":
                marta "Si buscas rumores, Tobbin es tu hombre. Si buscas trabajo, Irene. Y si ves a una mujer con un pañuelo azul, preguntale si necesita ayuda; lleva días mirando hacia el camino de la montaña."
            "Nada, gracias":
                return
    return

label dialogo_tobbin:
    tobbin "¿Rumores?"
    menu:
        "¿Hay algún peligro en la ciudad del que deba preocuparme?":
            tobbin "Dicen que unos fanáticos secuestran gente que camina sola de noche. No sé cuánto hay de cierto, pero no probaría suerte."
            tobbin "De su líder nadie sabe gran cosa. En los rumores siempre aparecen cuervos cerca de donde pasa."
            p "¿Lo has visto?"
            tobbin "No. Por eso te digo que son rumores. Mejor anda acompañado."
            $ flags["secta_conocida"] = True
            $ agregar_diario("Se rumorea que una secta secuestra viajeros. Nadie ha identificado a su líder; se habla de cuervos.")
        "¿Qué sabes de Sable?":
            tobbin "La viajera? Dicen que ganó 10 peleas en el Coliseo."
            tobbin "Nadie sabe de dónde viene."
        "Nada, gracias":
            tobbin "Cuando quieras."
            return
    return

label dialogo_old_nessa:
    old_nessa "Bienvenido. ¿Qué necesitas? También tengo dupociones: cuestan el doble que una poción y curan el doble. Las boticarias somos las únicas que las vendemos; no sirven para reanimar."
    $ flags["dialogo_pociones_explicadas"] = True
    $ flags["dialogo_dupocion_explicada"] = True
    while True:
        $ _pp=precio_con_carisma(20)
        $ _pa=precio_con_carisma(30)
        $ _pb=95
        $ _pd=_pp*2
        $ _qp = inventario.get("pocion", 0)
        $ _qa = inventario.get("antidoto", 0)
        $ _qb = inventario.get("bateria", 0)
        $ _qt = inventario.get("eter", 0)
        menu:
            "Monedas: [oro] · Pociones: [_qp]/10 · Tónicos: [_qt]/10 · Antídotos: [_qa]/10 · Baterías: [_qb]/10"
            "El preparado para Milo" if milo_tratamiento in ("nessa", "savia"):
                call nessa_preparado_milo
            "Investigar cómo refinar tónicos" if tonico_nessa_estado == "sin_aceptar":
                call encargo_tonicos_nessa
            "Consultar el encargo de esencias · [tonico_nessa_ents]/20" if tonico_nessa_estado == "en_curso":
                call encargo_tonicos_nessa
            "Entregar las esencias de los 20 ents" if tonico_nessa_estado == "listas":
                call encargo_tonicos_nessa
            "Comprar tónico (45 oro)" if tonico_nessa_estado == "completada" and oro >= 45 and inventario.get("eter",0) < 10:
                call compra_old_nessa("eter", 45)
            "Comprar poción ([_pp] oro)" if oro >= _pp and inventario.get("pocion",0) < 10:
                call compra_old_nessa("pocion", _pp)
            "Comprar dupoción ([_pd] oro)" if oro >= _pd and inventario.get("dupocion",0) < 10:
                call compra_old_nessa("dupocion", _pd)
            "Comprar antídoto ([_pa] oro)" if oro >= _pa and inventario.get("antidoto",0) < 10:
                call compra_old_nessa("antidoto", _pa)
            "Comprar estimulante (70 oro)" if oro >= 70 and inventario.get("estimulante",0)<10:
                call compra_old_nessa("estimulante",70)
            "Comprar runa de Ataque Doble (70 oro)" if oro >= 70 and inventario.get("runa_doble_ataque",0)<10:
                call compra_old_nessa("runa_doble_ataque",70)
            "Comprar runa de Defensa Doble (70 oro)" if oro >= 70 and inventario.get("runa_doble_defensa",0)<10:
                call compra_old_nessa("runa_doble_defensa",70)
            "Comprar runa de Velocidad Doble (70 oro)" if oro >= 70 and inventario.get("runa_doble_velocidad",0)<10:
                call compra_old_nessa("runa_doble_velocidad",70)
            "Comprar desfibrilador (1000 oro)" if oro>=1000 and not inventario.get("desfibrilador",0):
                $ comprar_desfibrilador()
                old_nessa "La máquina es reutilizable. Cada reanimación consume una batería."
            "Retirar baterías de tu inventario anterior" if flags.get("baterias_reserva_migracion",0) and inventario.get("bateria",0)<10:
                $ _retiradas=retirar_baterias_anteriores()
                old_nessa "Aquí tienes tus [_retiradas] baterías."
            "Comprar batería ([_pb] oro)" if oro >= _pb and inventario.get("bateria",0) < 10:
                call compra_old_nessa("bateria", _pb)
            "Vender ingredientes":
                $ _vendido = vender_ingredientes_botica(.75)
                old_nessa "Te pago [_vendido] monedas."
            "Nada, gracias":
                return

label dialogo_lyanwe:
    lyanwe "Bienvenido a la biblioteca."
    menu:
        "¿Puedo estudiar aquí?":
            call lyanwe_estudiar
            return
        "¿Quién eres?" if not flags.get("lyanwe_habla_slevferia",False):
            lyanwe "Lyanwe. Bibliotecaria. Nací en Slevferia."
            p "¿Y elegiste vivir aquí?"
            "Lyanwe cierra el libro antes de responder."
            lyanwe "Elegí vivir entre humanos. No todos en mi hogar consideran que haya sido una elección sensata."
            lyanwe "Pero una biblioteca que solo conserva lo que ya conoce termina pareciéndose demasiado a un mausoleo."
            $ flags["lyanwe_habla_slevferia"] = True
            $ agregar_diario("Lyanwe nació en Slevferia, pero eligió vivir entre humanos y trabajar en la biblioteca de la Ciudadela.")
        "¿Slevferia es un país?" if flags.get("lyanwe_habla_slevferia", False) and not flags.get("lyanwe_explica_slevferia", False):
            $ flags["lyanwe_explica_slevferia"] = True
            "Lyanwe levanta una ceja."
            lyanwe "No exactamente. Esa es una palabra humana intentando encerrar algo que no funciona como sus fronteras."
            lyanwe "Para nosotros es hogar. El lugar donde lo físico y lo espiritual se tocan. Con eso basta por ahora."
        "¿Conoces a Theron?" if flags.get("theron_reclutado", False):
            lyanwe "Sí. Es... interesante."
            lyanwe "Pero no es mi tipo."
            $ agregar_diario("Lyanwe dice que Theron no es su tipo.")
        "Nos vemos":
            lyanwe "Vuelve cuando quieras."
            return
    return

label lyanwe_estudiar:
    $ ganar_exp(5)
    lyanwe "Bien. Repasemos."
    return

label dialogo_theron:
    if flags.get("theron_desbloqueado", False) and not flags.get("theron_reclutado", False):
        theron "Ya terminé con el diario. Si quieres a alguien que piense las cosas antes de lanzarse, podemos hablar."
        menu:
            "¿Quieres unirte al equipo?":
                call reclutar_theron
            "Lo hablamos luego":
                return
        return
    if flags.get("theron_reclutado", False):
        if flags.get("theron_saludo_dia", -1) != dia_ciudadela:
            $ flags["theron_saludo_dia"] = dia_ciudadela
            if bloque == "mañana":
                theron "Buenos días, [player_name!q]. Dormí lo justo, pero el plan de hoy ya está más claro."
            elif bloque == "tarde":
                theron "Buenas, [player_name!q]. Si vas a cambiar algo del recorrido, mejor dime ahora y lo ajustamos."
            else:
                theron "Buenas noches. A esta hora prefiero revisar lo hecho y dejar listo lo de mañana."
        elif bloque == "mañana":
            theron "Todavía estoy poniendo orden en mis notas. Dime."
        elif bloque == "tarde":
            theron "Tengo un rato. Si necesitas algo práctico, adelante."
        else:
            theron "Noche tranquila, por fin. ¿Qué necesitas?"

        menu:
            "¿Cómo va el día?" if flags.get("theron_charla_dia", -1) != dia_ciudadela:
                $ flags["theron_charla_dia"] = dia_ciudadela
                if bloque == "mañana":
                    theron "Bien, dentro de lo que cabe. Un té caliente, unas notas claras y ya arranca mejor."
                elif bloque == "tarde":
                    theron "Avanzando. No todo sale a la primera, pero al menos sé qué ajustar."
                else:
                    theron "Cansado, pero en paz. A veces cerrar el cuaderno a tiempo también cuenta."
                $ modificar_afinidad("theron", 1)
            "¿Qué haces para despejarte?" if not flags.get("theron_charla_habitos", False):
                $ flags["theron_charla_habitos"] = True
                theron "Caminar un rato, si el sitio es seguro. O reparar cosas pequeñas que tengan arreglo."
                p "¿Cosas pequeñas?"
                theron "Bisagras, cierres, herramientas desalineadas. Ayuda pensar en algo que responda cuando lo arreglas bien."
                "Hace una pausa breve."
                theron "También me gusta el frío. Donde crecí, el aire despejado te obliga a ir al punto."
                $ modificar_afinidad("theron", 2)
            "¿Te acostumbraste al grupo?" if not flags.get("theron_grupo_costumbre", False):
                $ flags["theron_grupo_costumbre"] = True
                $ flags["theron_grupo_costumbre_dia"] = dia_ciudadela
                theron "Me llevó un tiempo. Ustedes improvisan más de lo que yo haría, pero también se cuidan."
                theron "Ya sé a quién avisarle antes, quién necesita un empujón y quién solo necesita que le hablen claro."
                p "Eso suena bastante a conocernos."
                theron feliz "Suena a trabajar juntos sin tropezar tanto. Que ya es bastante."
                $ modificar_afinidad("theron", 2)
            "¿Cómo manejas estar equivocado?" if flags.get("theron_grupo_costumbre", False) and not flags.get("theron_equivocado", False) and dia_ciudadela != flags.get("theron_grupo_costumbre_dia", -2):
                $ flags["theron_equivocado"] = True
                $ flags["theron_equivocado_dia"] = dia_ciudadela
                theron "Mal, al principio. Luego intento entender en qué me equivoqué y arreglarlo."
                theron "A veces el fallo está en los datos, a veces en el método... y a veces en que yo quería tener razón."
                p "¿Y eso último cómo se corrige?"
                theron "Con tiempo y con gente que te lo diga sin rodeos. No es cómodo, pero ayuda."
                $ modificar_afinidad("theron", 3)
            "[[INT 7] ¿Y si tu premisa está mal?" if intelecto >= 7 and not flags.get("theron_discusion_metodo", False):
                $ flags["theron_discusion_metodo"] = True
                p "Tu plan asume que todos entenderán lo mismo. Dorian suele preguntar antes de actuar."
                "Theron se queda pensando un momento."
                theron sorprendido "Eso cambia las cosas. Si pregunta, hay menos margen de error."
                p "Entonces tu cálculo era un poco pesimista."
                theron neutral "Conservador. Pero sí, puedo ajustarlo."
                "Anota algo al margen con una sonrisa pequeña."
                $ modificar_afinidad("theron", 2)
            "Ayudarte a hablar con Lyanwe" if not flags.get("mision_theron_lyanwe", False) and check_descubrimiento("car", 9, "theron_lyanwe"):
                theron triste "Sí. Me vendría bien ayuda con eso. No es mi terreno más cómodo."
                $ flags["mision_theron_lyanwe"] = True
                $ agregar_diario("Theron pidió ayuda para hablar con Lyanwe.")
                call theron_lyanwe_rechazo
            "¿Qué te molestó más de la expulsión?" if flags.get("theron_equivocado", False) and not flags.get("theron_expulsion_dolor", False) and dia_ciudadela != flags.get("theron_equivocado_dia", -2):
                $ flags["theron_expulsion_dolor"] = True
                "Theron deja de mover los papeles."
                theron "Que nadie se detuviera a revisar. No esperaba que todos estuvieran de acuerdo conmigo, pero sí que alguien preguntara."
                p "Eso pesa."
                theron "Sí. Mucho. Pero seguir adelante también es una forma de responder."
                "Vuelve a ordenar sus notas con calma."
                $ modificar_afinidad("theron", 3)
            "¿Cómo ves el camino que queda?" if not flags.get("theron_charla_futuro", False):
                $ flags["theron_charla_futuro"] = True
                theron "Complicado, pero no imposible. Prefiero ir paso a paso: saber dónde estamos, qué falta y qué podemos resolver hoy."
                p "Suena práctico."
                theron "Es lo que mejor me funciona. Si puedo ayudar a que el grupo llegue entero, ya es bastante."
                $ modificar_afinidad("theron", 2)
            "Seguir viaje":
                return
        return

    if current_node == "monasterio_eruditos":
        if bloque == "mañana":
            theron "Buenos días. Si vienes por Occam, mejor tener las ideas claras antes de hablar con él."
        else:
            theron "Buenas. Si Occam te dijo que mi teoría estaba incompleta, recuerda: incompleta no es lo mismo que equivocada."
    elif bloque == "mañana":
        theron "Buenos días. Estoy intentando que este índice coincida con los estantes. No va tan rápido como quisiera."
    elif bloque == "tarde":
        theron "Buenas. Si buscas el catálogo, está en la mesa de Lyanwe. Yo sigo con mis referencias."
    else:
        theron "Buenas noches. A esta hora la biblioteca al menos deja pensar."
    menu:
        "¿Qué buscas?":
            theron "Un diccionario antiguo para revisar unos apuntes. Soy Theron; trabajo con textos y magia."
            p "[player_name!q]. ¿Los apuntes son tuyos?"
            theron "La investigación sí. Occam la presentó como suya. Antes de acusarlo quiero contrastar fechas y registros."
            theron "Los originales están en el monasterio. Aquí puedo preparar la consulta, pero no sacarlos."
            $ agregar_diario("Theron busca el diario de Occam.")
        "[[INT 6] ¿Qué prueba demostraría que el hallazgo era tuyo?" if intelecto >= 6 and not flags.get("theron_prueba_autoria", False):
            $ flags["theron_prueba_autoria"] = True
            "Theron levanta la vista. Esta vez la pregunta le interesa de verdad."
            theron "Fechas, método y una nota que solo tiene sentido si conoces el experimento original."
            p "Entonces no necesitas una discusión. Necesitas pruebas claras."
            theron "Exacto. Gracias por decirlo así."
            $ modificar_afinidad("theron", 2)
        "¿Qué necesitas?":
            theron "Acceder al diario de Occam en el archivo del monasterio. Si me ayudas, empezamos por mis referencias y luego vamos allá."
            theron "Me vendría bien trabajar con alguien que vaya al punto."
            $ iniciar_mision_theron()
        "Nos vemos":
            theron "Claro. Cuando quieras."
            return
    return

label dialogo_wren_otros:
    call dialogo_wren
    return

label contratos_wren:
    call dialogo_wren
    return

label dialogo_elyra:
    if flags.get("elyra_reclutada", False):
        if flags.get("elyra_saludo_dia", -1) != dia_ciudadela:
            $ flags["elyra_saludo_dia"] = dia_ciudadela
            if bloque == "mañana":
                elyra "Buenos días. El sol está decente y nadie me ha pedido nada solemne. Buen comienzo."
            elif bloque == "tarde":
                elyra "Buenas. Si el plan es caminar sin discutir el sentido del universo, me apunto."
            else:
                elyra "Buenas noches. Hora ideal para pensar tonterías importantes, como dónde se come bien."
        elif bloque == "mañana":
            elyra "Todavía estoy decidiendo si el día merece mi entusiasmo. De momento va ganando."
        elif bloque == "tarde":
            elyra "¿Sí? Dime que vienes con algo interesante o al menos con un sitio a donde ir."
        else:
            elyra "A estas horas todo suena más profundo. No te fíes."

        menu:
            "¿Cómo va el día?" if flags.get("elyra_charla_dia", -1) != dia_ciudadela:
                $ flags["elyra_charla_dia"] = dia_ciudadela
                if bloque == "mañana":
                    elyra "Bastante bien. Vi a alguien tropezar con dignidad y desde entonces todo me parece prometedor."
                elif bloque == "tarde":
                    elyra "Vivo, libre y con hambre. Tres buenas noticias."
                else:
                    elyra "Tranquilo. Me gusta la noche: nadie espera que corras, solo que no te caigas."
                $ modificar_afinidad("elyra", 1)
            "¿En qué piensas cuando miras el camino?" if not flags.get("elyra_charla_camino", False):
                $ flags["elyra_charla_camino"] = True
                elyra "En comida, en camas decentes y en si esa nube tiene forma de pan o de dragón borracho."
                p "Muy filosófico."
                elyra "Claro. Un sabio dijo que la vida es corta. No recuerdo quién, pero tenía toda la razón."
                "Se encoge de hombros, contenta."
                elyra "Prefiero preguntarme qué hay a la vuelta que quedarme quieta esperando la respuesta perfecta."
                $ modificar_afinidad("elyra", 2)
            "¿Qué te gusta hacer por placer?" if flags.get("elyra_charla_camino", False) and not flags.get("elyra_charla_gustos", False) and dia_ciudadela != flags.get("elyra_charla_camino_dia", -2):
                $ flags["elyra_charla_gustos"] = True
                elyra "Bañarme cuando el agua está rica, probar fruta nueva y escuchar historias malas contadas con mucha pasión."
                p "¿Historias malas?"
                elyra "Las buenas te enseñan algo. Las malas te hacen reír. Yo necesito las dos para sobrevivir."
                "Piensa un segundo."
                elyra "Ah, y caminar sin que nadie me explique por qué no debería. Eso también me gusta mucho."
                $ modificar_afinidad("elyra", 2)
            "¿Siempre viajaste así?" if not flags.get("elyra_charla_viaje", False):
                $ flags["elyra_charla_viaje"] = True
                elyra "No. Antes esperaba permiso para irme, como si el mundo fuera a firmarme un papel."
                p "¿Y qué cambió?"
                elyra "Me cansé de esperar. Hice la mochila, me equivoqué con media ruta y aun así llegué a sitios bonitos."
                elyra "Desde entonces, si algo me llama, voy. Y si sale mal, al menos tengo una anécdota."
                $ modificar_afinidad("elyra", 2)
            "¿Extrañas tu casa?" if flags.get("elyra_charla_viaje", False) and not flags.get("elyra_charla_casa", False) and dia_ciudadela != flags.get("elyra_charla_viaje_dia", -2):
                $ flags["elyra_charla_casa"] = True
                elyra "A veces. Echo de menos algunas voces, alguna comida, alguna sombra buena para dormir."
                elyra "Pero no extraño sentir que cada paso mío tenía que tener permiso. Eso se lo quedó otro."
                p "¿Y ahora?"
                elyra "Ahora me quedo porque quiero. Y si mañana quiero irme a ver qué hay detrás de una colina, también."
                $ modificar_afinidad("elyra", 2)
            "Hablar de la carta" if (current_node in ("lumenia", "lumensia", "plaza_lumenia") or flags.get("llegada_lumensia", False)):
                call elyra_carta_lumensia
            "Luego hablamos":
                elyra "Vale. Si ves algo curioso, me avisas."
                return
        $ if flags.get("elyra_charla_camino", False) and flags.get("elyra_charla_camino_dia", -1) == -1: flags["elyra_charla_camino_dia"] = dia_ciudadela
        $ if flags.get("elyra_charla_viaje", False) and flags.get("elyra_charla_viaje_dia", -1) == -1: flags["elyra_charla_viaje_dia"] = dia_ciudadela
        return
    if not flags.get("elyra_presentada", False):
        "Una mujer en la muralla señala una correa desatada de tu mochila."
        elyra "Eso se te va a caer. Y por la cara que tienes, dentro hay algo que te dolería perder."
        p "Gracias. Soy [player_name!q]."
        elyra "Elyra. Vine a mirar el camino. A veces es más interesante que la gente."
        $ flags["elyra_presentada"] = True
    elif flags.get("encuentro_local_elyra", False):
        elyra "[player_name!q]. ¿Ya te perdiste menos hoy?"
    else:
        if bloque == "mañana":
            elyra "Buenos días, [player_name!q]. ¿La mochila sigue viva?"
        elif bloque == "tarde":
            elyra "[player_name!q]. Buen momento para no hacer nada urgente."
        else:
            elyra "[player_name!q]. Noche bonita para caminar sin prisa."
    menu:
        "¿Qué miras desde aquí?":
            elyra "Los caminos. Me gusta pensar que cada uno lleva a una cena distinta."
            p "¿Y a algo más?"
            elyra "Seguro. Pero empecemos por lo importante."
        "[[PER 6] Pareces reconocer a alguien" if percepcion >= 6 and not flags.get("elyra_lectura_ambiente",False):
            $ flags["elyra_lectura_ambiente"] = True
            elyra "No, era otra cara. Pero me recordó que el mundo es pequeño y raro."
            p "¿Eso te alegra o te preocupa?"
            elyra "Me entretiene. Que ya es bastante."
        "¿Viajarías con nosotros?" if elyra_grupo_completo():
            elyra "Ya reuniste a los demás. Bien, así no me pierdo el espectáculo."
            elyra "Voy. Suena más divertido que quedarme mirando pasar carros."
            $ flags["elyra_reclutada"] = True
            $ agregar_companero("elyra")
            $ modificar_afinidad("elyra",10)
            $ agregar_diario("Elyra decidió viajar con nosotros después de conocer al grupo. Sus asuntos personales pueden esperar hasta Lumensia.")
        "¿Qué hace falta para organizar un viaje?" if not elyra_grupo_completo():
            elyra "Reúne a Mira, Dorian, Theron, Wren y Sable. Yo llego al final, como el postre."
        "Nos vemos":
            if bloque == "noche":
                elyra "Que duermas. O que encuentres algo mejor que dormir."
            else:
                elyra "Nos vemos. No hagas nada demasiado sensato sin mí."
            pass
    return

label dialogo_sable:
    if flags.get("sable_reclutada", False):
        if flags.get("sable_saludo_dia", -1) != dia_ciudadela:
            $ flags["sable_saludo_dia"] = dia_ciudadela
            if bloque == "mañana":
                sable "Buenos días. Ya calenté un poco las manos. Si hay que moverse, estoy lista."
            elif bloque == "tarde":
                sable "Buenas. El día sigue en pie, y nosotros también. Eso ya es algo."
            else:
                sable "Buenas noches. A esta hora prefiero un sitio tranquilo y una bebida sin prisas."
        elif bloque == "mañana":
            sable "Mañana tranquila. Mejor aprovecharla."
        elif bloque == "tarde":
            sable "Sigo aquí. ¿Necesitas algo?"
        else:
            sable "Noche larga. Habla si quieres."

        menu:
            "¿Cómo va el día?" if flags.get("sable_charla_dia", -1) != dia_ciudadela:
                $ flags["sable_charla_dia"] = dia_ciudadela
                if bloque == "mañana":
                    sable "Bien. Nada como empezar con el cuerpo despierto y la cabeza en su sitio."
                elif bloque == "tarde":
                    sable "Sin sorpresas grandes. A veces eso es lo mejor que puede pasar."
                else:
                    sable "Calma, por ahora. La noche se lleva mejor cuando no hay que correr."
                $ modificar_afinidad("sable", 1)
            "¿Qué cuidas de tu técnica?" if not flags.get("sable_charla_oficio", False):
                $ flags["sable_charla_oficio"] = True
                sable "Las manos, la respiración y el ritmo. Si eso falla, la fuerza no sirve de mucho."
                "Flexiona los dedos despacio, como quien revisa una herramienta conocida."
                sable "También cuido mis vendas. Es un hábito tonto, pero me recuerda que cada golpe tiene su preparación."
                p "¿Un ritual?"
                sable "Llámalo como quieras. A mí me ayuda a empezar bien."
                $ modificar_afinidad("sable", 2)
            "¿Extrañas ser samurái?" if not flags.get("sable_extraña_samurai", False):
                $ flags["sable_extraña_samurai"] = True
                $ flags["sable_extraña_samurai_dia"] = dia_ciudadela
                "Sable mira su copa un momento antes de responder."
                sable "No sé si lo extraño. Hay cosas que haría otra vez y otras que no."
                sable "Ahora elijo yo. Eso pesa, pero también es mío."
                p "¿Elegir es más difícil que obedecer?"
                sable "A veces sí. Pero prefiero cargar con eso."
                $ modificar_afinidad("sable", 3)
            "¿Qué te gusta hacer cuando no peleas?" if flags.get("sable_extraña_samurai", False) and not flags.get("sable_charla_gustos", False) and dia_ciudadela != flags.get("sable_extraña_samurai_dia", -2):
                $ flags["sable_charla_gustos"] = True
                sable "Comer bien, si se puede. Y escuchar música desde lejos, sin tener que bailar."
                p "¿No bailas?"
                sable "No si puedo evitarlo. Pero reconocer una buena canción sí sé."
                "Sonríe apenas."
                sable "Y me gusta ver trabajar a los artesanos. Hay peleas que se ganan antes, en cómo preparas lo tuyo."
                $ modificar_afinidad("sable", 2)
            "¿Quieres entrenar un rato?" if not flags.get("sable_entrenar", False):
                $ flags["sable_entrenar"] = True
                $ flags["sable_entrenar_dia"] = dia_ciudadela
                sable "Aquí no. Si rompemos algo, Marta me mira feo una semana."
                "Se levanta, aparta una silla y marca un espacio pequeño con el pie."
                sable "Solo técnica, sin golpes fuertes. Si algo duele, paramos y lo corregimos."
                "Después vuelve a sentarse y bebe agua con calma."
                sable "Así está mejor. Moverse limpia la cabeza."
                $ modificar_afinidad("sable", 2)
            "¿Qué te trae a la Ciudadela?" if flags.get("sable_entrenar", False) and not flags.get("sable_ciudadela_motivo", False) and dia_ciudadela != flags.get("sable_entrenar_dia", -2):
                $ flags["sable_ciudadela_motivo"] = True
                sable "Un sitio donde trabajar y pasar desapercibida. Eso ya vale bastante."
                sable "La gente aquí tiene miedo, pero sigue con su día. Me resulta... familiar."
                $ modificar_afinidad("sable", 2)
            "Nos vemos":
                sable "Cuídate."
                return
        return

    if current_node in ("taberna_marta", "posada_marta") and not flags.get("sable_copas", False):
        if bloque == "noche":
            sable "Si vas a quedarte ahí, lo normal es invitar un trago. Puedes pedir uno para ti y otro para mí."
        else:
            sable "Si vas a sentarte, invita algo de beber. Hablar en seco es más aburrido."
        $ _sable_precio, _sable_costo_mp = condiciones_trago()
        $ _sable_dos = _sable_precio * 2
        menu:
            "Invitar dos bebidas · [_sable_dos] monedas" if oro >= _sable_dos:
                $ _sable_bebida, _sable_msg = consumir_trago()
                if _sable_bebida == "error":
                    "[_sable_msg]"
                    return
                $ oro -= _sable_precio
                $ flags["sable_copas"] = True
                if _sable_bebida == "desmayo":
                    call despertar_por_alcohol
                    return
                sable "Así está mejor. ¿Qué te trae por aquí?"
                p "Buscaba un sitio donde sentarme un rato."
                sable "Buen motivo. Siéntate."
                $ modificar_afinidad("sable",2)
            "Esta noche no voy a beber":
                sable "Está bien. Entonces déjame tranquila con mi copa."
                return
    else:
        if bloque == "mañana":
            sable "¿Qué quieres tan temprano?"
        elif bloque == "tarde":
            sable "¿Qué necesitas?"
        else:
            sable "Habla."
    menu:
        "Invitarle un par de copas" if current_node in ("taberna_marta", "posada_marta") and not flags.get("sable_copas", False) and oro >= 4:
            $ oro -= 4
            $ flags["sable_copas"] = True
            "La primera copa afloja el silencio. La segunda hace que Sable deje de vigilar la puerta."
            sable "Bien. Eres menos aburrido de lo que parecías."
            p "¿Eso es un cumplido?"
            sable "Casi. No te acostumbres."
            $ modificar_afinidad("sable", 2)
        "[[VOL 6] No apartar la mirada" if voluntad >= 6 and flags.get("sable_copas", False) and not flags.get("sable_voluntad_mirada", False):
            $ flags["sable_voluntad_mirada"] = True
            "Sable sostiene tu mirada un segundo de más, esperando que apartes la vista."
            "No lo haces."
            sable "Hm. Bien."
            $ modificar_afinidad("sable", 2)
        "¿Quién eres?":
            p "Soy [player_name!q]. Todavía me pierdo entre estas calles."
            sable "Sable. La plaza ayuda a orientarse. Y a ver quién pasa más de una vez."
        "¿Conoces a Gorrak?" if not flags.get("sable_habla_gorrak", False):
            $ flags["sable_habla_gorrak"] = True
            sable "Sí. Gorrak no sabe entrar sin hacer ruido."
            sable "Hicimos exhibiciones juntos. Él calienta al público; yo intento que no olvide que los golpes duelen de verdad."
            sable "Es pesado, pero es buen amigo. No se lo digas."
            $ agregar_diario("Sable y Gorrak son amigos y han participado juntos en combates de exhibición del Coliseo.")
        "¿Por qué peleas en el Coliseo?":
            sable "Por dinero, por práctica y porque en una pelea la gente se muestra tal cual."
            if flags.get("sable_copas", False):
                sable "Ya vi que sabes escuchar. Ahora falta ver cómo te mueves."
            sable "Gánale dos veces a Gorrak. Después hablamos de pelear tú y yo."
            $ flags["mision_coliseo"] = True
        "Nos vemos":
            sable "Cuando quieras."
            return
    return

label dialogo_sargento_dariek:
    if not flags.get("dariek_presentado", False):
        $ flags["dariek_presentado"] = True
        sargento_dariek "Soy el sargento Dariek. Estoy al mando de los soldados destacados aquí y respondo por ellos ante el monasterio."
        if "elyra" in party_activa and not flags.get("dariek_elyra_excusa", False):
            $ flags["dariek_elyra_excusa"] = True
            sargento_dariek "¿No estabas asignada a la muralla?"
            show elyra neutral at sprite_dialogo
            elyra "Estaba escoltando a [player_name!q]. Se pierde hasta en los pasillos y alguien tenía que evitar que pidiera direcciones a una estatua."
            p "Eso solo pasó una vez."
            elyra "Una vez que yo viera."
            hide elyra
        sargento_dariek "Si buscas trabajo, nos vendría bien más gente. Últimamente los problemas aumentan en número y dificultad."
    else:
        sargento_dariek "[player_name!q]. Si quieres servir como soldado, puedo hablarlo contigo. Hacen falta manos firmes."
    menu:
        "¿Qué necesitan los soldados?":
            sargento_dariek "Refuerzos, sobre todo. Patrullas, vigilancia y apoyo cuando las cosas se complican."
            sargento_dariek "No prometo que sea tranquilo, pero el trabajo es necesario."
        "Me lo pensaré":
            sargento_dariek "Bien. Si decides ayudar, aquí me encuentras."
        "Nos vemos":
            return
    return


label dialogo_greg:
    if not flags.get("greg_presentado", False):
        $ flags["greg_presentado"] = True
        greg "Greg. Aventurero de rango alto, si eso te tranquiliza. Llevo tiempo tomando encargos grandes y, cuando no hay nada que merezca la pena, me quedo aquí vagueando."
        greg "Irene lleva el tablón; yo llevo los golpes y las lecciones. Si vas empezando, pregunta antes de cobrar por heroísmo."

    if flags.get("greg_saludo_dia", -1) != dia_ciudadela:
        $ flags["greg_saludo_dia"] = dia_ciudadela
        if bloque == "mañana":
            greg "Mañana tranquila. Aprovecha para preparar equipo; mis trabajos serios suelo hacerlos de noche."
        else:
            greg "Buenas. Si buscas pelea fácil, no la tengo. Si buscas no morir en una difícil, puedo contarte algo."

    menu:
        "¿Algún consejo para una misión?" if estado_encargo_gremio("manticora") == "aceptado" or estado_encargo_gremio("sirena") == "aceptado" or estado_encargo_gremio("ciclope") == "aceptado":
            if estado_encargo_gremio("manticora") == "aceptado" and not flags.get("greg_consejo_manticora", False):
                $ flags["greg_consejo_manticora"] = True
                greg "La Mantícora Alfa no avisa dos veces. Una vez peleé con una y repitió el mismo truco varias veces seguidas: pega duro al principio y castiga a quien se descuida."
                greg "Mi consejo: estrategia rápida. No alargues el combate buscando el golpe perfecto; entra preparado, golpea con cabeza y ten curas a mano."
            elif estado_encargo_gremio("sirena") == "aceptado" and not flags.get("greg_consejo_sirena", False):
                $ flags["greg_consejo_sirena"] = True
                greg "La Sirena Matriarca suele curarse. No es una pelea de lucirse, es una batalla de resistencia: a ver quién se cansa primero."
                greg "Lleva recursos, mantén el ritmo y no te desesperes si ves que recupera fuerzas. Paciencia y aguante."
            elif estado_encargo_gremio("ciclope") == "aceptado" and not flags.get("greg_consejo_ciclope", False):
                $ flags["greg_consejo_ciclope"] = True
                greg "Al Cíclope Acorazado no lo tumbas repitiendo el mismo golpe como si nada. Su armadura está ahí por algo."
                greg "Observa sus defensas, cambia el plan si hace falta y no gastes todo en los primeros turnos."
            else:
                greg "Ya te dije lo importante. Prepara equipo, cura a tiempo y no subestimes el encargo que aceptaste."
        "¿Diez goblins? ¿En serio?" if estado_encargo_gremio("goblins") != "disponible" and not flags.get("greg_consejo_goblins", False):
            $ flags["greg_consejo_goblins"] = True
            greg "Diez goblins. Diez. El gremio antes pagaba por docenas y aun así no alcanzaba para las curas."
            greg "No te confíes: son bajitos, ruidosos y siempre traen amigos. Como los clientes."
            greg "Pero es un buen primer trabajo. Si no puedes con diez goblins, mejor dedícate a contar cestas."
        "¿Qué opinas de Silvan?" if estado_encargo_gremio("escolta") != "disponible" and not flags.get("greg_consejo_silvan", False):
            $ flags["greg_consejo_silvan"] = True
            greg "Silvan es un buen hombre de negocios. El problema es que los animales lo odian."
            greg "Y eso dice mucho. Quien se lleva mal con los animales no puede ser del todo buena persona."
            greg "A mí un caballo me mordió una vez. El caballo tenía razón."
        "Odio las misiones de escolta" if estado_encargo_gremio("escolta") != "disponible" and not flags.get("greg_consejo_escolta", False):
            $ flags["greg_consejo_escolta"] = True
            greg "Bienvenido al club. Nadie las quiere: caminas lento, el cliente se mete donde no debe y si se muere a mitad de camino, el papeleo es un caos."
            greg "Y siempre son gente encantadora. El otro día uno me pidió que le cargara el equipaje y también su opinión."
            greg "Pero pagan. Y de vez en cuando el cliente resulta ser decente. De vez en cuando."
        "Lo del registro robado" if estado_encargo_gremio("objeto") != "disponible" and not flags.get("greg_consejo_objeto", False):
            $ flags["greg_consejo_objeto"] = True
            greg "Un goblin se llevó el libro donde apuntamos quién cobra qué. Es el robo más peligroso que ha habido aquí en meses."
            greg "Olvídate de la espada un rato: si ese cuaderno no vuelve, Irene nos cobra a todos."
        "¿Crees que encontremos algo en la mina?" if estado_encargo_gremio("mina_herramientas") != "disponible" and not flags.get("greg_consejo_mina_herramientas", False):
            $ flags["greg_consejo_mina_herramientas"] = True
            greg "Herramientas para los enanos. Trabajo honesto: pesado, sucio y sin canciones épicas."
            greg "Aunque dicen que hace siglos los dioses bendijeron unas armas de poder inmenso y las dejaron tiradas por el mundo."
            greg "Si en uno de esos encargos que parecen rutina te encuentras un mapa roto, no lo tires. Podría llevar a una de esas armas de poder inmenso."
            greg "Y si no, siempre te queda un pico. También sirve para matar."
        "La cacería de la cueva" if estado_encargo_gremio("mina_caceria") == "aceptado" and not flags.get("greg_consejo_mina_caceria", False):
            $ flags["greg_consejo_mina_caceria"] = True
            greg "Cinco de cada bicho. Eso no es una cacería, es hacer inventario."
            greg "Lleva curas, veneno y paciencia. Y no te metas en un túnel estrecho con algo que tenga más patas que sentido común."
        "El Día de San Jorsten" if estado_encargo_gremio("mina_san_jorsten") != "disponible" and not flags.get("greg_consejo_mina_san_jorsten", False):
            $ flags["greg_consejo_mina_san_jorsten"] = True
            greg "Un día libre obligatorio para los mineros. El único gremio donde la tradición sirve para que nadie trabaje."
            greg "Acompáñalos y no discutas con Grogf por la cerveza. Lo hice una vez. Aprendí a hablar enano y a pedir disculpas en el mismo idioma."
        "El dragón volvió" if estado_encargo_gremio("mina_regreso_dragon") == "aceptado" and not flags.get("greg_consejo_mina_dragon", False):
            $ flags["greg_consejo_mina_dragon"] = True
            greg "¿Otra vez? Ese dragón tiene menos dignidad que un goblin con peluca."
            greg "En serio: si vuelve, entra con todo. No es una exhibición del Coliseo; ahí no hay público que te aplauda si pierdes."
            greg "Y si ganas, que Irene te pague doble. O al menos que te pague."
        "Sobre el Dragón de la Falla" if flags.get("dragon_subsuelo_derrotado") and not flags.get("greg_habla_dragon", False):
            $ flags["greg_habla_dragon"] = True
            greg "¿En serio tumbaste al Dragón de la Falla? ...Vale. Me sorprende."
            greg "No voy a llamarte novato por ahora. Quien sale vivo de eso se ha ganado algo más que una paga."
        "Sobre Wren" if flags.get("wren_reclutada") and not flags.get("greg_habla_wren", False):
            $ flags["greg_habla_wren"] = True
            greg "Te acabas de llevar a la mejor sanadora que hemos conocido por aquí. Cuídenla."
            greg "Lo digo en serio: si le pasa algo por descuido, más de uno en el gremio querrá vengarla."
        "Recluté a Sable" if flags.get("sable_reclutada") and not flags.get("greg_sable_reclutada_hablada", False):
            $ flags["greg_sable_reclutada_hablada"] = True
            greg "¿Convenciste a Sable para viajar contigo? ...Entonces sí que tienes agallas."
            greg "Si aguantaste su filo y su carácter, no eres un novato afortunado. Eres fuerte."
            greg "Ven a verme al Coliseo cuando quieras. Te reto a un combate de verdad."
            $ flags["greg_desafio_disponible"] = True
        "Hablemos de lo que pasó" if (flags.get("wren_muerte_definitiva") or flags.get("sable_muerte_definitiva")) and not flags.get("greg_venganza_resuelta", False):
            $ _greg_ira = "Wren" if flags.get("wren_muerte_definitiva") else "Sable"
            greg "No vuelvo a ver a [_greg_ira]. Y tú sigues aquí."
            menu:
                "No pude evitarlo":
                    greg "..."
                    greg "Quizá. Pero no me pidas que me quede tranquilo. Vete, antes de que diga algo de lo que me arrepienta."
                    $ flags["greg_venganza_resuelta"] = True
                "Si quieres desquitarte, aquí estoy":
                    greg "No digas eso si no lo dices en serio."
                    # Placeholder: combate de venganza se activará con sistema de muerte definitiva
                    greg "Hoy no. Pero no lo olvido."
                    $ flags["greg_venganza_resuelta"] = True
        "¿Qué haces cuando no hay trabajo interesante?" if not flags.get("greg_charla_vagueo", False):
            $ flags["greg_charla_vagueo"] = True
            greg "Vaguear con dignidad. Afilar las tomahawks, escuchar rumores y dejar que Irene se pelee con el papeleo."
            greg "Salgo de noche, cuando el encargo vale la pena. De día prefiero no gastar energía en cosas aburridas."
        "¿Cómo va el gremio?" if flags.get("greg_charla_dia", -1) != dia_ciudadela:
            $ flags["greg_charla_dia"] = dia_ciudadela
            greg "Igual que siempre: gente que entra con ganas y sale con moretones. Los que escuchan, vuelven."
            if bloque == "mañana":
                greg "A esta hora todo parece posible. Espera a la tarde."
            else:
                greg "A esta hora ya se sabe quién preparó bien el día."
        "Nos vemos":
            greg "Cuídate ahí fuera. Los novatos valientes llenan demasiadas historias tristes."
            return
    jump dialogo_greg


label dialogo_occam_monasterio:
    occam "Si Theron te mandó a corregirme, dile que la fila empieza detrás de veinte años de publicaciones."
    menu:
        "Theron dice que le robaste un descubrimiento" if flags.get("mision_occam", False):
            occam "Theron confunde una buena intuición con una demostración. Si quiere reclamarla, que traiga pruebas."
            occam "Y no, eso no significa que esté equivocado. Significa que todavía no terminó el trabajo."
            $ agregar_diario("Occam niega haber robado el descubrimiento de Theron y exige pruebas de autoría.")
        "¿Qué hacen en este monasterio?":
            occam "Estudiar cosas que la biblioteca presta con mala cara y cosas que directamente prefiere no prestar."
            occam "También discutir. Theron destaca especialmente en esa disciplina."
        "¿Siempre discuten así?":
            occam "No. A veces dormimos."
        "Nos vemos":
            return
    return

label ciudadela_loop:
    if campana_activa():
        jump campana_loop
    if current_node not in NODOS:
        $ current_node = "puertas_ciudadela"
    $ flags["llegada_ciudadela"] = True

    while True:
        $ tiempo_actualizar()
        call ladrones_eventos
        $ normalizar_ubicacion_actual()
        call migrar_busqueda_dorian_cueva
        if dia_ciudadela >= 30 and not flags.get("asalto_ciudadela_iniciado") and not flags.get("demo_destigio_resuelto"):
            jump asalto_inicio_ciudadela
        if asalto_en_curso():
            jump asalto_exploracion
        $ audio_sync_world()
        scene expression NODOS[current_node]["bg"]
        call comentario_bardo_lugar
        if current_node == "barrio_refugiados" and not flags.get("reencuentro_refugiados", False):
            call encuentro_refugiados_aldenbrock
        if current_node == "gremio" and not flags.get("irene_bienvenida", False):
            call bienvenida_irene
        call retaguardia_explicar_si_procede
        call screen nodo_screen(current_node)
        $ choice = _return

        if choice is None or choice == ("salir", None):
            return

        if choice[0] == "npc":
            $ npc = choice[1]
            call conversacion_npc_ciudadela(npc)

        elif choice[0] == "move":
            $ destino = choice[1]
            if not nodo_destino_disponible(current_node, destino):
                $ renpy.notify(NODOS[current_node].get("aviso_bloqueo", "El paso está cerrado."))
            else:
                $ current_node = destino
                if current_node not in nodos_visitados:
                    $ nodos_visitados.append(current_node)
                call revisar_eventos_ciudadela
                if NODOS[current_node].get("salvaje", False):
                    call encuentro_salvaje

        elif choice[0] == "dormir":
            call dormir_ciudadela

        elif choice[0] == "esperar":
            $ _bloque_antes = bloque
            $ avanzar_bloque()
            if _bloque_antes == "noche":
                $ dia_ciudadela += 1
                if demo_limite_ciudadela and not flags.get("demo_noche_ciudadela"):
                    call demo_noche_ciudadela
                call evento_dia_ciudadela
            $ renpy.notify(nombre_tanda())

        elif choice[0] == "mochila":
            # La Ciudadela usa la misma mochila persistente que Aldenbrock.
            # Antes el botón devolvía al loop sin consumir la acción.
            call pantalla_mochila_abrir

        elif choice[0] == "historia":
            $ etiqueta_historia = choice[1]
            call expression etiqueta_historia
        elif choice[0] == "encargo_gremio":
            $ _mid_encargo = choice[1]
            call ejecutar_encargo_gremio(_mid_encargo)

    return

label conversacion_npc_ciudadela(npc):
    if npc in LD_NPCS:
        call ladrones_conversacion(npc)
        return
    $ audio_dialogue_mode(True, npc)
    $ iniciar_conversacion_nodo(npc)
    call reaccion_rescate_dorian(npc)
    if npc in ("old_nessa", "thrain", "marta"):
        call pista_anillo_cliente(npc)
    if npc == "lyanwe":
        call pista_cartas_refugio(npc)
    if npc in ("marta", "lyanwe", "occam"):
        call pista_bardo_npc(npc)
    call ejecutar_conversacion_estandar(npc, "temas_npc_ciudadela")
    if npc == "mira":
        call aprender_combo_kael_mira
    call aprender_combo_freemium(npc)
    $ limpiar_reparto()
    $ audio_dialogue_mode(False)
    return

label temas_npc_ciudadela(npc):
    if npc == "irene":
        call conversacion_irene
    elif npc == "ysolda":
        call dialogo_ysolda_ciudadela
    elif npc == "thrain":
        call dialogo_thrain
    elif npc == "lyanwe":
        call dialogo_lyanwe
    elif npc == "marta":
        call dialogo_marta
    elif npc == "mira":
        show mira neutral at sprite_dialogo
        call dialogo_mira_ciudadela
        hide mira
    elif npc == "dorian":
        if flags.get("dorian_recuperado", False):
            call dialogo_dorian_ciudadela
        else:
            call recuperar_dorian
    elif npc == "milo_orfanato":
        call dialogo_milo_orfanato
    elif npc == "nico_orfanato":
        call dialogo_nico_orfanato
    elif npc == "wren":
        call dialogo_wren
    elif npc == "elyra":
        call dialogo_elyra
    elif npc == "sable":
        call dialogo_sable
    elif npc == "theron":
        call dialogo_theron
    elif npc == "tobbin":
        call dialogo_tobbin
    elif npc == "old_nessa":
        call dialogo_old_nessa
    elif npc == "bram":
        call dialogo_bram_ciudadela
    elif npc == "sacerdote_ciudadela":
        call dialogo_sacerdote_ciudadela
    elif npc == "sargento_dariek":
        call dialogo_sargento_dariek
    elif npc == "greg":
        call dialogo_greg
    elif npc == "occam":
        call dialogo_occam_monasterio
    elif npc in ("perrin", "lia"):
        call dialogo_estudiantes_ciudadela(npc)
    elif npc == "mercader_escolta":
        call dialogo_mercader_silvan
    elif npc == "showman_coliseo":
        call dialogo_showman_coliseo
    elif npc == "bardo_desmemoriado":
        call dialogo_bardo_leandro
    elif npc == "marido_bardo":
        call enfrentamiento_marido_bardo
    elif npc == "minero_galeria":
        call dialogo_minero_galeria
    elif npc == "vecina_cueva":
        call dialogo_adela_cueva
    elif npc == "viajera_coliseo":
        call dialogo_viajera_coliseo
    elif npc in ("guardia_coliseo_izq", "guardia_coliseo_der"):
        call dialogo_guardia_fugitivo
    elif npc == "viuda_marina":
        call dialogo_viuda_rebeca
    elif npc == "aprendiz_sacerdote":
        call dialogo_aprendiz_nerea
    elif npc in POBLACION_CIUDADELA:
        call dialogo_transeunte_ciudadela(npc)
    elif npc in ("guardia_puerta", "guardia_puerta_sur", "guardia_muralla", "vecina_elfa", "cargador_orco", "artesano_enano", "refugiada_costurera", "soldado"):
        call dialogo_habitante_ciudadela(npc)
    elif npc == "gorrak":
        call dialogo_gorrak_coliseo
    return

label dormir_ciudadela:
    if demo_limite_ciudadela and not flags.get("demo_noche_ciudadela"):
        call demo_noche_ciudadela
    if current_node in ("taberna_marta", "posada_marta"):
        if oro < 10:
            marta "La habitación cuesta diez monedas. El agua es gratis; la cama, no."
            return
        $ oro -= 10
        $ restaurar_grupo()
        marta "Arriba, segunda puerta. Si escuchas a Tobbin roncar, la tercera."
    else:
        $ restaurar_grupo()
    call convivencia_momento(convivencia_contexto_noche(current_node), nocturno=True)
    $ dormir_una_tanda()
    $ dia_ciudadela += 1
    call evento_dia_ciudadela
    $ renpy.save("auto-1")
    $ _audio_play("music", AUDIO_MUSIC["rest"], False, .2, .05, .55)
    "Descansaste una tanda. La Ciudadela sigue adelante cuando vuelves a abrir los ojos."
    $ audio_restore_world()
    return

label evento_dia_ciudadela:
    if dia_ciudadela == 2:
        "Día 2. Se abre el Gremio de Aventureros."
    elif dia_ciudadela == 15:
        scene bg_ciudadela_plaza
        "Día 15. Panfletos de la secta en la plaza."
        $ flags["secta_conocida"] = True
    elif dia_ciudadela == 18:
        scene bg_ciudadela_plaza
        "Llega un mensajero desde Puerto Ballenar."
        "La secta está reclutando en las ciudades costeras."
        "El consejo decide que el próximo paso es Puerto Ballenar."
        $ flags["expedicion_puerto_ballenar"] = True
    elif dia_ciudadela == 25:
        scene bg_templo
        "Día 25. Consejo de guerra en el templo."
        ysolda "El mensajero confirmó: la secta opera desde Puerto Ballenar."
        if demo_limite_ciudadela:
            ysolda "Pero Puerto Ballenar tendrá que esperar. Algo se acerca a la Ciudadela; lo presiento."
        else:
            ysolda "Partiremos en 5 días."
    elif dia_ciudadela == 30 and demo_limite_ciudadela:
        $ flags["ciudadela_salida_lista"] = False
        $ flags["asalto_ciudadela_pendiente"] = True
    elif dia_ciudadela == 30 and not flags.get("ciudadela_salida_lista", False):
        $ flags["ciudadela_salida_lista"] = True
        "Día 30. El grupo ya tiene información suficiente para seguir hacia Puerto Ballenar."
        "Nadie te obliga a partir hoy. Los asuntos pendientes de la Ciudadela siguen abiertos."
        $ agregar_diario("La ruta hacia Puerto Ballenar está lista. Podemos partir desde la Puerta Principal cuando decidamos cerrar nuestros asuntos en la Ciudadela.")
    call integrar_arcos_ciudadela
    return

label revisar_eventos_ciudadela:
    call control_salida_ren
    # Encuentros incidentales al entrar; dormir no cambia de lugar al jugador.
    call encuentros_locales_ciudadela
    call ysolda_canto_nocturno_si_procede
    return

label fin_capitulo_ciudadela:
    if not demo_limite_ciudadela:
        if flags.get("demo_destigio_resuelto"):
            $ campana_preparar_recuperacion()
            jump campana_loop
        jump destigio_ciudadela
    scene bg_puerta_norte
    "El consejo decide investigar la secta antes de cruzar a Extenia."
    "El primer destino es Puerto Ballenar, la ciudad costera principal."
    "El grupo parte al amanecer."
    $ flags["expedicion_puerto_ballenar"] = True
    jump capitulo_puerto_ballenar
    return

label dialogo_recepcionista_gremio:
    call irene_tablon
    return
