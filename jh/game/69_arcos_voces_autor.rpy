# Desarrollo autorizado por el autor, 11 octubre 2026. Estado persistente en flags.
define oficial_mayor_arcos = Character("Oficial mayor", color="#c6b68a")
define dueno_apuestas_arcos = Character("Dueño de la casa de apuestas", color="#d8bb87")
define espiritu_luz_arcos = Character("Espíritu de Luz", color="#eee3ac")
image bg_apuestas_autor = "images/bg/ciudades_20261011/nuevo_bal_1-dia-v1.webp"

init 965 python:
    # Holy se aprende por nivel tardío; la visita conserva el ritual del collar.
    MAGIAS_ESPIRITU["wren"]["magia"]["nivel"] = 56
    def arcos_bendecir_collar():
        if store.current_node != "ext_templo" or not campana_disponible("wren"):
            return False
        if store.flags.get("arco_wren_completado") or not store.flags.get("ralf_vivo", True) or not campana_vivo("ralf"):
            return False
        if store.flags.get("ralf_collar_bendecido"):
            return False
        store.flags["ralf_collar_bendecido"] = True
        agregar_diario("El Espíritu de Luz bendijo el collar de Ralf mientras él vivía. El vínculo ofrece una oportunidad de volver, si Ralf la desea; no obliga a su alma.")
        return True

    def arcos_dorian_formacion():
        return bool(store.flags.get("dorian_en_formacion"))

    _arcos_disponible_anterior = campana_disponible
    def campana_disponible(pid, reclutado=True):
        if pid == "dorian" and arcos_dorian_formacion():
            return False
        return _arcos_disponible_anterior(pid, reclutado)

    _arcos_roster_anterior = campana_roster
    def campana_roster():
        return [p for p in _arcos_roster_anterior() if p != "dorian" or not arcos_dorian_formacion()]

    def arcos_dorian_oferta_disponible():
        return (campana_activa() and store.flags.get("campana_recuperado")
            and store.asalto.get("companeros", {}).get("dorian") == "recuperado"
            and campana_disponible("dorian") and not store.caidos.get("dorian", 0)
            and not store.flags.get("dorian_formacion_regreso"))

    def arcos_dorian_partir():
        if not arcos_dorian_oferta_disponible(): return False
        store.flags["dorian_en_formacion"] = True
        store.flags["dorian_formacion_inicio"] = store.dia
        store.continuidad_personajes["dorian"] = {"estado":"formacion_ciudadela", "causa":"Reconocimiento por la defensa", "lugar":"puertas_ciudadela"}
        store.party_activa[:] = [p for p in store.party_activa if p != "dorian"]
        store.party_reserva[:] = [p for p in store.party_reserva if p != "dorian"]
        iniciar_mision("dorian_formacion", "Un puesto entre los suyos", "El oficial mayor reconoció la defensa de Dorian. Él decidió probar la formación para dirigir una división y se quedó en Ciudadela.", "Visita a Dorian en las puertas de Ciudadela otro día. Probará la formación durante cuatro días; mientras tanto estará fuera del grupo.")
        return True

    def arcos_dorian_regresar():
        if not arcos_dorian_formacion() or not campana_vivo("dorian"):
            return False
        if store.continuidad_personajes.get("dorian", {}).get("estado") != "formacion_ciudadela":
            return False
        if store.dia - store.flags.get("dorian_formacion_inicio", store.dia) < 4:
            return False
        store.flags["dorian_en_formacion"] = False
        store.flags["dorian_formacion_regreso"] = True
        store.flags["dorian_formacion_aprendizaje"] = True
        campana_estado_personaje("dorian", "disponible", "Eligió regresar al grupo", store.current_node)
        if "dorian" not in store.party_reserva and "dorian" not in store.party_activa:
            store.party_reserva.append("dorian")
        completar_mision("dorian_formacion", "Dorian probó la formación y decidió volver. Sigue deseando ser caballero, pero quiere compartir el camino con los suyos.")
        return True

    _arcos_acciones_anteriores = acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones = list(_arcos_acciones_anteriores(nodo))
        if not campana_activa(): return acciones
        if nodo == "ext_templo" and campana_disponible("wren"):
            if not store.flags.get("espiritu_luz_recompensa") or (not store.flags.get("arco_wren_completado") and campana_vivo("ralf") and store.flags.get("ralf_vivo", True) and not store.flags.get("ralf_collar_bendecido")):
                acciones.append(("Wren · Visitar al Espíritu de Luz", "arcos_templo_luz"))
        if nodo == "ciudadela_plaza" and arcos_dorian_oferta_disponible():
            acciones.append(("Dorian · El reconocimiento del oficial mayor", "arcos_dorian_oferta"))
        if nodo == "puertas_ciudadela" and arcos_dorian_formacion() and campana_vivo("dorian") and store.continuidad_personajes.get("dorian",{}).get("estado") == "formacion_ciudadela":
            acciones.append(("Dorian · Visitarlo durante su formación", "arcos_dorian_visita"))
        if nodo == "mercado_ballenar":
            acciones.append(("Casa de apuestas · Hablar con el dueño", "arcos_casa_apuestas"))
        return acciones

label arcos_templo_luz:
    if current_node != "ext_templo" or not campana_disponible("wren"):
        return
    scene bg_templo
    wren "Dicen que aquí la Luz escucha. Necesito algo más que rumores."
    espiritu_luz_arcos "La Luz puede herir para proteger. Con el tiempo dominarás Holy. El diario abre la prueba del templo."
    if not flags.get("wren_visita_espiritu_luz"):
        $ flags["wren_visita_espiritu_luz"] = True
        $ agregar_diario("Wren visitó al Espíritu de Extenia. Holy se aprende por nivel; la invocación se obtiene al superar la prueba del diario.")
    if not flags.get("arco_wren_completado") and flags.get("ralf_vivo", True) and campana_vivo("ralf"):
        wren "Mi hermano tiene un collar como este. Eran de nuestros padres."
        espiritu_luz_arcos "El vínculo permanece. Puedo bendecirlo mientras aún vive. Cuando llegue la despedida, él deberá elegir."
        wren "Quiero que pueda hacerlo."
        $ _arcos_bendicion_nueva = arcos_bendecir_collar()
        if _arcos_bendicion_nueva:
            "Una claridad breve recorre el colgante de Wren. En Rovena, el de Ralf recibe la misma bendición."
    else:
        espiritu_luz_arcos "Una bendición preparada ahora no puede cambiar una despedida que ya ocurrió."
    return

label arcos_wren_revisita:
    if not flags.get("arco_wren_completado") or not campana_disponible("wren"):
        return
    scene bg_caleta_rovena
    if flags.get("ralf_vivo", True) and campana_vivo("ralf"):
        ralf "Hoy no pesqué nada. Ese pez tiene demasiada suerte."
        wren "O demasiada práctica esquivándote."
        ralf "Mañana voy con otra carnada. ¿Me acompañas?"
        wren "Después del desayuno. Y el pan lo traes tú."
    else:
        "El cuaderno sigue junto a la ventana. Wren abre una página donde quedó un pez enorme."
        wren "Hoy traje pan de más otra vez."
        "Parte el sobrante y te acerca un trozo. Se queda mirando el dibujo un rato."
        wren "Puedes quedarte. No hace falta que se te ocurra qué decir."
    return

label arcos_mira_suenos:
    mira "Quiero conocer una ciudad sin empezar buscando su boticaria. Entrar en una tienda porque me gusta un vestido."
    mira "Y aprender a bailar. Bien. Dorian dice que sabe, pero su demostración casi nos cuesta una mesa."
    p "¿Lo tienes todo planeado?"
    mira "Tengo una lista. También tiene cosas que quizá no me gusten cuando las pruebe. Quiero poder descubrirlo."
    mira "A veces me siento culpable por pensar en eso cuando mamá está enferma. Luego ella me pregunta si pienso pasarme la vida contando frascos."
    mira "Me gustaría que un día viniera conmigo. Que discutamos por un color horrible y volvamos riéndonos."
    $ flags["mira_suenos_hablados"] = True
    return

label arcos_mira_compania:
    mira "¿Puedes sentarte conmigo? Hoy me apetece tenerte cerca."
    menu:
        "Sentarme y ofrecerle el brazo":
            "Mira se acomoda a tu lado y se apoya en tu brazo."
            mira "Así. Si empiezas a contar problemas, te cobro la consulta."
            p "Pensaba quedarme callado."
            mira "Qué suerte. Yo tengo bastante que contarte."
        "Sentarme a conversar":
            "Mira hace sitio a su lado."
            mira "Te voy a contar una tontería. No intentes buscarle utilidad."
            mira "Hoy ensayé un paso de baile mientras ordenaba. Un frasco sobrevivió por pura caridad."
        "Ahora tengo que seguir":
            mira "Está bien. Búscame cuando puedas sentarte de verdad."
    return

label arcos_ysolda_acogida:
    if flags.get("ysolda_acogida_hablada"):
        ysolda "¿La casa de acogida? Sigo pensando en ella. Una mesa larga, sopa caliente y nombres que nadie olvide."
        if dia % 2 == 0:
            ysolda "Hoy me acuerdo más de la dueña del orfanato. Tenía paciencia incluso cuando yo no la merecía."
        else:
            ysolda "Hoy imagino el ruido de los niños corriendo por el pasillo. No me asusta; me hace sonreír."
        return
    ysolda "Cuando llegué al orfanato había perdido todo lo que sabía llamar hogar. La dueña me guardó un lugar en la mesa."
    ysolda "No esperaba que yo supiera agradecerlo. Me cuidó igual cuando fui insoportable. Hubo días bastante largos."
    ysolda "Quiero darles eso a otros. Una casa de acogida, alguien que recuerde cómo les gusta la sopa."
    p "¿Y una familia?"
    ysolda "Grande. Con niños, ruido y gente que se quede porque quiere. Me gusta imaginar esa mesa."
    $ flags["ysolda_acogida_hablada"] = True
    $ flags["ysolda_acogida_dia"] = getattr(store, "dia_ciudadela", dia)
    return

label arcos_ysolda_suenos:
    if flags.get("ysolda_canto_hablado"):
        ysolda "¿El teatro? Sigue siendo mi sueño. Una noche, mi nombre, el telón levantándose."
        if dia % 2 == 0:
            ysolda "A veces practico en voz baja para no despertar a nadie. Todavía me da vergüenza que me escuchen."
        else:
            ysolda "Hoy me imagino los aplausos. Suena vanidoso, pero quiero ganármelos."
        return
    ysolda "Quiero abrir esa casa. Pero también hay una cosa que me cuesta decir sin sentirme vanidosa."
    ysolda "Canto cuando tengo tiempo. He practicado mucho más de lo que parece."
    p "Podrías cantar en el teatro."
    ysolda "Eso quiero. Una noche en que me presenten por mi nombre y se levante el telón. Ser una cantante."
    ysolda "Todavía me da vergüenza que me escuchen ensayar. Es bastante absurdo, considerando que quiero llenar una sala."
    ysolda "Y quiero que aplaudan. Ahí está; ya lo dije."
    $ flags["ysolda_canto_hablado"] = True
    $ flags["ysolda_suenos_dia"] = getattr(store, "dia_ciudadela", dia)
    return

label arcos_ysolda_apuestas:
    if flags.get("ysolda_apuestas_recuerdo"):
        ysolda "¿Las apuestas? Me recuerdan a aquel amigo del orfanato. Nos hacía reír con cualquier cosa."
        if dia % 2 == 0:
            ysolda "Sigo diciendo que juego por compañía, pero perder todavía me fastidia bastante."
        else:
            ysolda "A veces lanzo una moneda solo para ver si la suerte quiere hablar conmigo."
        return
    ysolda "Un amigo del orfanato apostaba por cualquier cosa. Quién llegaba primero al patio, a quién le tocaba lavar los platos..."
    ysolda "Nos hacía reír incluso en los días en que nadie tenía ganas. Lo adoptaron y nunca volvimos a vernos."
    ysolda "Cuando una moneda gira me acuerdo de él. Y también me gusta ganar, aunque a veces diga que solo juego para hacer compañía."
    p "¿No te da vergüenza?"
    ysolda "Recordarlo, ninguna. Entretener la mente también hace falta. Lo que me cuesta admitir es cuánto me fastidia perder."
    $ flags["ysolda_apuestas_recuerdo"] = True
    $ flags["ysolda_apuestas_dia"] = getattr(store, "dia_ciudadela", dia)
    return

label arcos_casa_apuestas:
    if current_node != "mercado_ballenar":
        return
    scene bg_apuestas_autor
    if not flags.get("ysolda_amigo_presentado"):
        "En la casa de apuestas, el dueño termina de contar una paga antes de recibirte."
        dueno_apuestas_arcos "Si vienes a jugar, espera a que termine. Si vienes a cobrar, también. Prefiero equivocarme una sola vez."
        p "Soy de Aldenbrock."
        dueno_apuestas_arcos "Aldenbrock... Me suena. ¿Qué ha sido de Ysolda? Me dijeron que una sacerdotisa con ese nombre vivía allí."
        if not campana_vivo("ysolda"):
            p "Murió. Nos ayudó hasta el final."
            $ flags["ysolda_amigo_sabe_muerte"] = True
            "El dueño aparta las monedas y deja la cuenta sin terminar."
            dueno_apuestas_arcos "Gracias por decírmelo. Yo seguía pensando que algún día entraría por esa puerta."
        elif flags.get("ysolda_secuestrada") or continuidad_personajes.get("ysolda", {}).get("estado") == "cautivo":
            p "Está desaparecida. La estamos buscando."
            "El dueño deja de ordenar las monedas."
            dueno_apuestas_arcos "¿Desaparecida? ¿Desde cuándo?"
            p "Desde el ataque. Todavía estamos siguiendo las pistas."
            dueno_apuestas_arcos "Si averiguas algo, vuelve. No voy a cobrarte por ocupar una silla."
        else:
            p "Es ella. La conocemos."
            dueno_apuestas_arcos "Entonces dile que aquí hay alguien que todavía le debe una revancha."
        dueno_apuestas_arcos "Crecimos juntos en un orfanato. Me adoptaron. Nos despedimos creyendo que sería fácil volver a encontrarnos."
        dueno_apuestas_arcos "Nunca volví a verla. Cuando oí lo de Aldenbrock, no supe si era nuestra Ysolda o solo el mismo nombre."
        $ flags["ysolda_amigo_presentado"] = True
        $ agregar_diario("El dueño de la casa de apuestas de Ballenar creció con Ysolda. Lo adoptaron y nunca volvieron a verse; al reconocer Aldenbrock preguntó por ella.")
    if not campana_vivo("ysolda") and not flags.get("ysolda_amigo_sabe_muerte"):
        p "Volví para contarte lo de Ysolda. No sobrevivió."
        "El dueño deja el vaso sobre la mesa y tarda en contestar."
        dueno_apuestas_arcos "Gracias por volver. Quédate un momento, si puedes."
        $ flags["ysolda_amigo_sabe_muerte"] = True

label arcos_casa_apuestas_temas:
    menu:
        "Quiero jugar · Elegir juego y apuesta":
            call casino_juegos
            scene bg_apuestas_autor
        "¿Cómo era antes de ser sacerdotisa?":
            dueno_apuestas_arcos "Juraba que no quería jugar. Después quería revisar las reglas si perdía. Y si ganaba, te repetía el resultado durante una semana."
            dueno_apuestas_arcos "Una vez apostamos quién aguantaba más sin hablar. Perdió por preguntarme si estaba triste. Quería ganar, pero no pudo dejarme tranquilo sin saberlo."
            if flags.get("ysolda_apuestas_recuerdo"):
                p "Ella recuerda que inventabas apuestas para divertirlos."
            else:
                p "¿Jugaban mucho?"
            dueno_apuestas_arcos "Tenía buen público. Ella se reía y luego afirmaba que el chiste era malísimo."
            dueno_apuestas_arcos "Le gustaba estar rodeada de gente. A veces se enfadaba porque todos la buscaban, y cinco minutos después iba a ver por qué nadie la había llamado."
            dueno_apuestas_arcos "Cantaba mientras recogíamos el patio. Si te veía escuchando, empezaba a darte órdenes para disimular."
            dueno_apuestas_arcos "Cuando me adoptaron, apostó que yo lloraría primero. Nunca tuvimos ganas de comprobar quién ganó."
            $ flags["ysolda_amigo_recuerdos"] = True
            $ agregar_diario("Su amigo recuerda a Ysolda competitiva, bromista, pendiente de los demás y tímida al cantar, mucho antes de ser sacerdotisa.")
        "Contarle lo que Ysolda sueña" if flags.get("ysolda_acogida_hablada") or flags.get("ysolda_canto_hablado"):
            if flags.get("ysolda_acogida_hablada"):
                p "Me habló de tener una gran familia y abrir una casa de acogida."
                dueno_apuestas_arcos "Siempre faltaba un sitio en nuestra mesa y ella arrastraba otra silla. No me sorprende que soñara con eso."
            if flags.get("ysolda_canto_hablado"):
                p "También me habló de cantar en un teatro. Aunque fuera una noche."
                if campana_vivo("ysolda"):
                    dueno_apuestas_arcos "Yo compraría una entrada. Sin apostar nada. Bueno... quizá a que esta vez acepta el aplauso."
                else:
                    dueno_apuestas_arcos "Me habría gustado escucharla sin que se escondiera. Habría aplaudido hasta que me mandara callar."
        "Despedirme":
            scene expression NODOS[current_node]["bg"]
            return
    jump arcos_casa_apuestas_temas

label arcos_dorian_oferta:
    if not arcos_dorian_oferta_disponible():
        return
    oficial_mayor_arcos "He leído el informe de la defensa. Tú dirigías a ese grupo de aventureros, ¿verdad?"
    dorian "No exactamente. [player_name!q], Mira... Cada uno hizo su parte. Yo ayudé en la barricada."
    oficial_mayor_arcos "Entonces reconoceré tu parte. Quiero proponerte para la formación de mando de división. Tendrás que prepararte y quedarte aquí."
    dorian "¿Mando de división?"
    "Dorian tarda en preguntar por los horarios. Por una vez, escucha la respuesta entera."
    dorian "Era lo que quería. Siempre. Pero ustedes seguirían sin mí."
    p "Podemos visitarte. Quiero saber qué quieres hacer tú."
    dorian "Probarlo. Si renuncio ahora, voy a imaginar durante años que ya era comandante. Y ni siquiera he empezado."
    menu:
        "Acompañarlo en la despedida":
            dorian "Dile a Mira que sigo debiéndole ese baile. Si se ríe, que se ría delante de mí cuando vuelvan."
            p "No tienes que ganarte un permiso para volver."
            dorian "Lo sé. Cuesta un poco creérselo."
            $ arcos_dorian_partir()
            "Dorian se queda en Ciudadela. Durante su formación estará fuera del grupo."
        "Conversarlo con calma antes de despedirnos":
            dorian "Sí. Quiero contárselo a todos antes de presentarme. Volvamos después."
    return

label arcos_dorian_visita:
    if not arcos_dorian_formacion() or not campana_vivo("dorian") or continuidad_personajes.get("dorian",{}).get("estado") != "formacion_ciudadela":
        return
    if dia <= flags.get("dorian_formacion_inicio", dia):
        dorian "Acabo de llegar. Todavía estoy buscando dónde dejaron mi cama."
    elif not flags.get("dorian_formacion_contacto") and dia - flags.get("dorian_formacion_inicio", dia) < 4:
        "Dorian extiende un mapa lleno de anotaciones. Ha corregido una ruta y marcado dónde podría descansar una patrulla."
        dorian "Hoy me hicieron explicar una retirada. Encontré una salida que no habían visto dos compañeros. Después tuve que explicar cómo llegarían los heridos."
        dorian "Me quedé después de la clase para corregirla. Cuando encajó todo, quise empezar otro ejercicio."
        oficial_mayor_arcos "La primera ruta era buena. La segunda llevaba a todos. Si sigues trabajando así, puedes avanzar en esta formación."
        "Dorian espera a que el oficial se aleje antes de sonreír abiertamente."
        dorian "¿Oíste? Y todavía nos faltan maniobras y relevos. Quiero probarlos."
        dorian "Al terminar fui a contarle a Mira una tontería y me acordé de que no estaba. Antes pensaba en el uniforme. Nunca había imaginado la cena después."
        $ flags["dorian_formacion_contacto"] = dia
        $ actualizar_mision("dorian_formacion", objetivo="Vuelve a hablar con Dorian otro día, cuando haya probado cuatro días de formación. Le gusta aprender y está pensando cómo seguir su camino.")
    elif dia <= flags.get("dorian_formacion_contacto", 0) and dia - flags.get("dorian_formacion_inicio", dia) < 4:
        dorian "Quédate un rato. Hoy no quiero decidirlo mientras todavía estoy pensando."
    elif dia - flags.get("dorian_formacion_inicio", dia) < 4:
        dorian "Todavía quiero probar las maniobras y terminar estos ejercicios. Cuando termine estos cuatro días hablamos."
        dorian "Puedes quedarte a comer. Hoy sí tengo algo que contar antes de preguntar por ustedes."
    else:
        "Dorian dobla un informe de prácticas. El oficial lo alcanza antes de que guarde sus cosas."
        oficial_mayor_arcos "Puedes continuar aquí. Has mejorado y quiero verte trabajar con la siguiente promoción."
        dorian "Gracias. Me costó decidirlo. Quiero regresar con mis compañeros."
        "El oficial le devuelve el informe con las correcciones y le señala qué ejercicios puede seguir practicando fuera."
        dorian "Me salió bien. Podría quedarme. Pensar en marcharme me da pena, y también un poco de miedo a arrepentirme."
        p "¿Ya no quieres ser caballero?"
        dorian "Claro que quiero. Aquí me gustó hacer las cosas bien incluso cuando nadie aplaudía. Quiero seguir aprendiendo."
        dorian "También imaginé que conseguía el rango y ustedes se enteraban por una carta. Me faltaban las personas con las que quería celebrarlo."
        if campana_vivo("mira"):
            dorian "Quiero tener a Mira cerca. Y a ti. Que vean lo que hago, que me digan cuando meto la pata."
        else:
            dorian "Extraño a Mira. Y quiero seguir contigo mientras podamos compartir el camino."
        dorian "Puedo seguir entrenando. El oficial me dejó tareas; parece que volver con mis amigos tampoco me libra de estudiar."
        p "Te haremos preguntas."
        dorian "Ya empezaron a arruinarlo. Vámonos."
        $ arcos_dorian_regresar()
        "Dorian vuelve a estar disponible en el grupo."
    return

label arcos_dorian_ruta:
    if not flags.get("dorian_formacion_regreso") or not campana_disponible("dorian"):
        return
    "Dorian abre el mapa antes de recoger su equipo. Marca una salida y un punto donde detenerse."
    dorian "Podemos llegar por aquí. Si alguien se queda atrás, volvemos a este cruce."
    p "¿También leíste la otra mitad del mapa?"
    dorian "Entera. Hasta la letra pequeña. Me molestó descubrir cuántas veces estaba caminando encima de ella."
    if campana_disponible("mira") and not caidos.get("mira", 0):
        dorian "Mira, ¿cada cuánto te vendría bien una parada para revisar las vendas?"
        mira "Antes de que alguien tenga que pedírmela. Ese cruce sirve."
        dorian "Lo marco. Y después del repaso me debes una crítica del entrenamiento; las del oficial ya me las sé."
    else:
        dorian "Voy a revisar las correas antes de salir. En las prácticas aprendí cuánto tiempo se pierde cuando se rompe una en medio del camino."
    dorian "Todavía quiero ser caballero. Para la próxima práctica te toca llevar el mapa y yo te hago las preguntas."
    return
