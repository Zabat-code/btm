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
        "¿Por qué te gusta ayudar a los niños?":
            call arcos_ysolda_acogida
        "¿Qué sueñas para ti?":
            call arcos_ysolda_suenos
        "¿De dónde viene tu afición a apostar?":
            call arcos_ysolda_apuestas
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
    $ avanzar_hasta_manana()
    $ dia_ciudadela += 1
    call evento_dia_ciudadela
    $ renpy.save("auto-1")
    "Ysolda encuentra un catre libre y te entrega una manta doblada."
    ysolda "No es cómodo, pero está seco. Si alguien llega herido durante la noche, quizá tenga que despertarte."
    "Duermes entre los refugiados. Cuando abres los ojos, ya es de mañana."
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
    if not any(pid in store.caidos for pid in store.caidos if store.caidos[pid] > 0):
        ysolda "No tienes compañeros caídos."
        return
    if oro < 60:
        ysolda "Necesitas 60 monedas para la resurrección."
        return
    $ oro -= 60
    ysolda "El templo oficial cobra más. Yo solo pido lo necesario para comida, vendas y refugio."
    ysolda "Que la Luz los devuelva."
    $ caidos.clear()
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
            $ _vendido = 0
            python:
                for _it,_precio in MATERIALES_VENTA.items():
                    if _it in EQUIPO_ARMAS:
                        continue
                    _cant = inventario.get(_it,0)
                    if _cant > 0:
                        _vendido += _cant*int(_precio*0.75)
                        inventario[_it] = 0
            $ oro += _vendido
            thrain "Te pago [_vendido] monedas por todo."
        "¿Hace mucho que trabajas aquí?":
            p "¿Llevas mucho tiempo en esta herrería?"
            thrain "Unos cuantos años. Al principio reparaba bisagras y herramientas; las armas vinieron después."
            p "Entonces conoces bien a los vecinos."
            thrain "Conozco lo que rompen. Hay quien dobla la misma azada todos los meses y todavía le echa la culpa al suelo."
            p "¿Y sigues arreglándosela?"
            thrain "Claro. De algo hay que vivir."
        "No, gracias":
            return
    return

label dialogo_bram_ciudadela:
    if flags.get("bram_trabajo_thrain", False):
        if bloque == "noche":
            bram "Thrain trabaja como si quisiera ganarle una discusión al metal. Me cae bien."
        else:
            bram "No pensé que acabaría trabajando en otra forja tan pronto. Pero las manos ocupadas piensan menos tonterías."
        return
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
        theron "El trabajo con el diario terminó. Si necesitas un compañero que analice antes de improvisar, podemos hablar."
        menu:
            "¿Quieres unirte al equipo?":
                call reclutar_theron
            "Lo hablamos luego":
                return
        return
    if flags.get("theron_reclutado", False):
        theron "[player_name!q]. Si cambiamos el itinerario, prefiero que me lo digas tú."
        theron "No es devoción al liderazgo. Es eficiencia: seis personas recibiendo seis versiones del plan producen una catástrofe estadísticamente predecible."
        menu:
            "[[INT 7] ¿Y si tu premisa está mal?" if intelecto >= 7 and not flags.get("theron_discusion_metodo", False):
                $ flags["theron_discusion_metodo"] = True
                p "Tu cálculo supone que todos interpretan el plan de forma independiente. Dorian directamente me pregunta qué hacer."
                "Theron abre la boca. La cierra."
                theron sorprendido "Eso reduce variables."
                p "Entonces tu catástrofe estaba inflada."
                theron neutral "Mi formulación era conservadora."
                p "Estaba mal."
                "Theron acomoda sus papeles con demasiada precisión."
                theron enojado "...parcialmente mal. No abuses del momento."
                $ modificar_afinidad("theron", 2)
            "¿Te acostumbraste al grupo?" if not flags.get("theron_grupo_costumbre", False):
                $ flags["theron_grupo_costumbre"] = True
                theron "A 'acostumbrarse' se le concede demasiado valor."
                theron "Sé quién interrumpe, quién improvisa, quién necesita que una instrucción se repita y quién finge no necesitarla."
                p "Eso suena bastante a conocernos."
                theron feliz "Suena a supervivencia logística."
                "No niega la sonrisa mínima que se le escapa."
                $ modificar_afinidad("theron", 1)
            "Ayudarte a hablar con Lyanwe" if not flags.get("mision_theron_lyanwe", False) and check_descubrimiento("car", 9, "theron_lyanwe"):
                theron triste "Necesito... ayuda para decirle algo."
                $ flags["mision_theron_lyanwe"] = True
                $ agregar_diario("Theron pidió ayuda para hablar con Lyanwe.")
                call theron_lyanwe_rechazo
            "¿Qué te molestó más de la expulsión?" if not flags.get("theron_expulsion_dolor", False):
                $ flags["theron_expulsion_dolor"] = True
                "Theron se detiene. Sus dedos dejan de moverse sobre los papeles."
                theron "La expulsión fue un procedimiento. Doloroso, pero predecible."
                theron "Lo que no fue predecible es que nadie cuestionara su versión. Ni una sola persona."
                p "¿Ni siquiera los que te conocían?"
                theron "Especialmente los que me conocían. Eso fue... estadísticamente inesperado."
                "Vuelve a sus papeles. Los alinea con demasiada precisión."
                theron "Pero eso ya pasó. Y yo sigo aquí. Los dos hechos coexisten."
                $ modificar_afinidad("theron", 3)
            "¿Cómo manejas estar equivocado?" if not flags.get("theron_equivocado", False):
                $ flags["theron_equivocado"] = True
                "Theron abre la boca. La cierra. La vuelve a abrir."
                theron "Esa pregunta asume que tengo un método. No lo tengo."
                theron "Cuando descubro que estaba mal, primero busco el error en los datos. Después en el método. Después en mis premisas."
                p "¿Y si el error está en ti?"
                theron "Entonces... tengo un problema."
                "Se acomoda las gafas. No las necesita; es un gesto."
                theron "Pero descubrir que mis premisas eran incorrectas también es progreso. Un tipo de progreso incómodo, pero progreso."
                p "¿Incómodo?"
                theron "Es como... caerse del caballo y descubrir que el caballo también se equivocaba."
                $ modificar_afinidad("theron", 3)
            "¿Qué significa ser erudito para ti?" if not flags.get("theron_erudito_significado", False):
                $ flags["theron_erudito_significado"] = True
                theron "Un erudito es alguien que no acepta 'porque sí' como respuesta."
                theron "Cada afirmación debe tener una fuente. Cada fuente debe tener un contexto. Cada contexto debe ser verificable."
                p "¿Y si no encuentras la fuente?"
                theron "Entonces tienes una hipótesis. Y una hipótesis no es un hecho. Es una pregunta con ambiciones."
                "Sonríe apenas."
                theron "Occam decía que mis ambiciones no estaban documentadas. Tenía razón en eso."
                $ modificar_afinidad("theron", 3)
            "Te ves incómodo con el grupo" if not flags.get("theron_incomodo_grupo", False):
                $ flags["theron_incomodo_grupo"] = True
                theron "¿Incómodo? No. El grupo es... ruidoso. Impredecible. Emocional."
                theron "Pero he observado que el ruido produce resultados. Solo que no puedo predecirlos con antelación."
                p "¿Y eso te molesta?"
                theron "Me obliga a ajustar mis modelos. Constantemente."
                "Pausa."
                theron "A veces... el caos es más eficiente que mi planificación. No sé si eso es admirable o aterrador."
                p "¿Las dos cosas?"
                theron "Las dos cosas."
                $ modificar_afinidad("theron", 3)
            "Seguir viaje":
                return
        return

    if current_node == "monasterio_eruditos":
        theron "Si Occam te dijo que mi teoría era incompleta, recuerda que 'incompleta' y 'equivocada' no son sinónimos."
    else:
        theron "Buenas. Si buscas el catálogo, está en la mesa de Lyanwe. Yo llevo media mañana intentando que este índice coincida con los estantes."
    menu:
        "¿Qué buscas?":
            theron "Un diccionario antiguo para comprobar la traducción de unos apuntes. Soy Theron; trabajo con textos y experimentos de magia."
            p "[player_name!q]. ¿Los apuntes son tuyos?"
            theron "La investigación sí. Pero Occam la presentó como suya. Antes de acusarlo necesito contrastar las fechas de su diario con mis registros."
            theron "Los originales están en el monasterio. Aquí puedo preparar la solicitud de consulta, pero no recuperar el documento."
            $ agregar_diario("Theron busca el diario de Occam.")
        "[[INT 6] ¿Qué prueba demostraría que el hallazgo era tuyo?" if intelecto >= 6 and not flags.get("theron_prueba_autoria", False):
            $ flags["theron_prueba_autoria"] = True
            "Theron deja de hojear el libro. Por primera vez parece que la pregunta le interesa más que su propia respuesta."
            theron "Fecha, metodología y una anotación que solo tiene sentido si conoces el experimento original."
            p "Entonces no necesitas ganar una discusión. Necesitas una cadena de evidencia."
            theron "Exactamente."
            "Te mira con una consideración nueva."
            $ modificar_afinidad("theron", 2)
        "¿Qué necesitas?":
            theron "El diario de Occam está en el archivo del monasterio. Necesito ayuda para solicitar acceso y encontrar la entrada del experimento."
            theron "Si te interesa, empecemos por revisar mis referencias. Después podremos hablar de trabajar juntos."
            $ iniciar_mision_theron()
        "Nos vemos":
            theron "Cuando quieras."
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
        elyra "Estaba mirando el camino. Hay algo tranquilizador en saber que siempre lleva a otro sitio."
        menu:
            "¿Siempre viajaste así?":
                elyra "No. Al principio esperaba que alguien me dijera cuándo irme. Después descubrí que esa persona también estaba esperando."
                p "¿Y empezaste a caminar?"
                elyra "Con una mochila demasiado pesada. Aprendí ambas lecciones en el mismo viaje."
            "Hablar de la carta" if current_node in ("lumenia", "lumensia", "plaza_lumenia") or flags.get("llegada_lumensia", False):
                call elyra_carta_lumensia
            "Luego hablamos":
                pass
        return
    if not flags.get("elyra_presentada", False):
        "Una mujer en la muralla señala una correa desatada de tu mochila."
        elyra "Antes de que pierdas algo: llevas eso abierto. Los guardias ya encontraron tres bolsas iguales esta semana."
        p "Gracias. Soy [player_name!q]."
        elyra "Elyra. Si necesitas ayuda con el paso, pregunta a la guardia de la puerta. Yo solo estoy aprovechando la vista."
        $ flags["elyra_presentada"] = True
    elif flags.get("encuentro_local_elyra", False):
        elyra "[player_name!q]. ¿Ya te orientas un poco mejor por la ciudad?"
    else:
        elyra "[player_name!q]. ¿La mochila sigue entera?"
    menu:
        "¿Qué miras desde aquí?":
            elyra "Los caminos. Cada carro viene de algún sitio y alguien cree que al llegar va a empezar de nuevo."
            p "¿Funciona?"
            elyra "A veces. Otras veces solo cambia la vista. Pero vale la pena mirar."
        "[[PER 6] Pareces reconocer a alguien" if percepcion >= 6 and not flags.get("elyra_lectura_ambiente",False):
            $ flags["elyra_lectura_ambiente"] = True
            elyra "Un gesto tuyo me recordó a alguien. Es una historia larga. No hace falta que cargues con ella para saludarme."
        "¿Viajarías con nosotros?" if elyra_grupo_completo():
            elyra "Ya reuniste a Mira, Dorian, Theron, Wren y hasta Sable. Bien: me estaba guardando el último sitio."
            elyra "Puedo ir. Me interesa conocer el camino con ustedes."
            $ flags["elyra_reclutada"] = True
            $ agregar_companero("elyra")
            $ modificar_afinidad("elyra",10)
            $ agregar_diario("Elyra decidió viajar con nosotros después de conocer al grupo. Sus asuntos personales pueden esperar hasta Lumensia.")
        "¿Qué hace falta para organizar un viaje?" if not elyra_grupo_completo():
            elyra "Primero reúne a Mira, Dorian, Theron, Wren y Sable. Yo me uno al final; alguien tiene que comprobar que no dejaste a nadie atrás."
        "Nos vemos":
            pass
    return

label dialogo_sable:
    if flags.get("sable_reclutada", False):
        sable "¿Listo para la próxima pelea?"
        menu:
            "Tomar algo sin hablar de trabajo" if current_node in ("taberna_marta", "posada_marta") and not flags.get("sable_copa_sin_agenda", False) and oro >= 2:
                $ oro -= 2
                $ flags["sable_copa_sin_agenda"] = True
                "Pides dos bebidas. Sable espera la pregunta que no llega."
                sable "¿Nada?"
                p "Nada."
                sable "Raro."
                "Bebe. Pasan unos segundos."
                sable "Me gusta raro."
                $ modificar_afinidad("sable", 2)
            "¿Gorrak siempre es así?" if not flags.get("sable_gorrak_show", False):
                $ flags["sable_gorrak_show"] = True
                sable "No. A veces tiene público. Entonces es peor."
                p "Son amigos."
                sable "Eso no invalida el diagnóstico."
            "¿Por qué perdiste tu Don?" if flags.get("sable_copas", False) and not flags.get("sable_don_perdido", False):
                $ flags["sable_don_perdido"] = True
                "Sable se sirve otra copa. No te ofrece."
                sable "No es una bonita historia."
                "Bebe antes de continuar."
                sable "Tenía un Don. Lo perdí. Ahora no lo tengo."
                p "¿Y ahora?"
                sable "Ahora me las arreglo sin él."
                "No dice cómo. No lo necesita."
                $ modificar_afinidad("sable", 3)
            "¿Extrañas tu vida como samurái?" if flags.get("sable_don_perdido", False) and not flags.get("sable_extraña_samurai", False):
                $ flags["sable_extraña_samurai"] = True
                "Sable no responde de inmediato. Mira la copa."
                sable "No sé si 'extrañas' es la palabra correcta."
                sable "Hay cosas que haría de nuevo. Otras que jamás."
                "Señala tu copa, no la tuya."
                sable "Eso que haces tú, preguntar, dudar, elegir... yo lo hago cada día. Y pesa más que cualquier armadura."
                p "¿Elegir es más difícil que obedecer?"
                sable "No es más difícil. Es más tuyo."
                "Vuelve a mirar la copa."
                sable "A veces echo de menos no tener que elegir. Pero no lo suficiente como para volver atrás."
                $ modificar_afinidad("sable", 3)
            "¿Qué te trae a la Ciudadela?" if not flags.get("sable_ciudadela_motivo", False):
                $ flags["sable_ciudadela_motivo"] = True
                "Sable mira por la ventana. La plaza está abajo, con gente que vuelve a casa."
                sable "Es un sitio donde nadie hace preguntas que no quiere responder."
                p "¿Y tú?"
                sable "Yo tengo las mías. Pero aquí las dejo en la puerta."
                "Vuelve a mirar la plaza."
                sable "La gente aquí tiene miedo. Pero camina igual. Eso... lo entiendo."
                $ modificar_afinidad("sable", 2)
            "¿Quieres pelear un rato?" if not flags.get("sable_entrenar", False):
                $ flags["sable_entrenar"] = True
                sable "No en la posada. Rompería los muebles y después me tocaría pagar."
                "Sable se levanta, coge una silla y la mueve para despejar un espacio."
                sable "Con los puños. Si duele, es que estás haciendo algo mal."
                "Está en reto. No bromea."
                "Cuando terminas, Sable se sienta. Bebe agua, no alcohol."
                sable "Pelear no es lo mismo que beber. Pelear es... honesto. No esconde nada."
                sable "¿Sabes por qué sigo aquí? Porque mientras peleo, no pienso en lo que perdí."
                $ modificar_afinidad("sable", 2)
            "Nos vemos":
                return
        return

    if current_node in ("taberna_marta", "posada_marta") and not flags.get("sable_copas", False):
        sable "Si vas a quedarte mirando, lo normal es invitar un trago. Esto es un bar. Puedes pedir uno para ti y otro para mí."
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
                sable "Así comienza una conversación. ¿Qué te trae por aquí?"
                p "Buscaba un sitio donde sentarme sin hacer una fila."
                sable "Eso ya es un buen motivo."
                $ modificar_afinidad("sable",2)
            "Esta noche no voy a beber":
                sable "Qué aburrido. Entonces déjame beber en paz."
                return
    else:
        sable "¿Qué quieres?"
    menu:
        "Invitarle un par de copas" if current_node in ("taberna_marta", "posada_marta") and not flags.get("sable_copas", False) and oro >= 4:
            $ oro -= 4
            $ flags["sable_copas"] = True
            "La primera copa compra silencio. La segunda consigue que Sable deje de mirar la puerta cada vez que alguien entra."
            sable "Bien. Eres menos aburrido de lo que parecías desde la otra mesa."
            p "¿Eso es un cumplido?"
            sable "No te emociones. Apenas es una evaluación preliminar."
            $ modificar_afinidad("sable", 2)
        "[[VOL 6] No apartar la mirada" if voluntad >= 6 and flags.get("sable_copas", False) and not flags.get("sable_voluntad_mirada", False):
            $ flags["sable_voluntad_mirada"] = True
            "Sable sostiene tu mirada un segundo demasiado largo, como si esperara que fueras tú quien rompa primero."
            "No lo haces."
            sable "Hm."
            p "¿Qué?"
            sable "Nada. Actualicé la evaluación."
            $ modificar_afinidad("sable", 2)
        "¿Quién eres?":
            p "Soy [player_name!q]. Todavía me pierdo entre estas calles."
            sable "Sable. La plaza sirve para orientarse. Y para encontrar a todo el que también se perdió."
        "¿Conoces a Gorrak?" if not flags.get("sable_habla_gorrak", False):
            $ flags["sable_habla_gorrak"] = True
            sable "Claro. Gorrak es incapaz de entrar en una habitación si puede hacer una entrada."
            sable "Hicimos exhibiciones juntos. Él entretiene al público; yo intento que recuerde que una actuación sigue doliendo si te golpean de verdad."
            sable "Es ruidoso, insoportable y buen amigo. No se lo repitas."
            $ agregar_diario("Sable y Gorrak son amigos y han participado juntos en combates de exhibición del Coliseo.")
        "¿Por qué peleas en el Coliseo?":
            sable "Por dinero. Por costumbre. Y porque una buena pelea dice más de alguien que diez conversaciones."
            if flags.get("sable_copas", False):
                sable "Ya comprobé que puedes sentarte y escuchar. Falta ver si puedes mantenerte en pie."
            sable "Ganale dos veces a Gorrak. Después podemos medirnos tú y yo."
            $ flags["mision_coliseo"] = True
        "Nos vemos":
            sable "Cuando quieras."
            return
    return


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
    $ avanzar_hasta_manana()
    $ dia_ciudadela += 1
    call evento_dia_ciudadela
    $ renpy.save("auto-1")
    $ _audio_play("music", AUDIO_MUSIC["rest"], False, .2, .05, .55)
    "Descansaste. La Ciudadela ya está despierta cuando vuelves a abrir los ojos."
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
