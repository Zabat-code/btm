# Entrada, organización de combates y escolta con desenlaces excluyentes.
default fugitivo_estado = "sin_aceptar"
default fugitivo_identidad = False
default fugitivo_reencuentro = False

define showman_coliseo = Character("Bastián", color="#e9c681")
define viajera_coliseo = Character("Viajera", color="#c8b5d7")
define fugitivo_ren = Character("Ren", color="#c8b5d7")
define soldada_coliseo = Character("Guardia del Coliseo", color="#bdcbd7")
define guardia_control_ren = Character("Guardia de la puerta", color="#bdcbd7")
image guardia_control_ren1 = "images/sprites/soldado1.webp"
image showman_coliseo1 = "images/sprites/bastian-v1.webp"
image viajera_coliseo1 = "images/sprites/ren_disfraz-v1.webp"
image fugitivo_ren1 = "images/sprites/ren_revelado-v1.webp"
image guardia_coliseo_izq1 = "images/sprites/soldado1.webp"
image guardia_coliseo_der1 = Transform("images/sprites/soldado1.webp", xzoom=-1)

init 110 python:
    NODOS["ciudadela_plaza"]["conexiones"]["este"] = "entrada_coliseo"
    NODOS["coliseo"]["conexiones"]["oeste"] = "entrada_coliseo"
    NODOS["coliseo"]["npcs"] = [p for p in NODOS["coliseo"]["npcs"] if p != "soldado"]
    if NODOS_POR_NPC.get("soldado") == "coliseo":
        NODOS_POR_NPC.pop("soldado")
    NODOS.update({
        "entrada_coliseo":{"bg":"bg_coliseo", "npcs":["showman_coliseo", "guardia_coliseo_izq", "guardia_coliseo_der", "viajera_coliseo"], "conexiones":{"oeste":"ciudadela_plaza", "este":"coliseo"}},
        "camino_norte_escolta":{"bg":"bg_camino_ciudadela", "npcs":[], "conexiones":{"sur":"muralla", "norte":"campamento_escolta"}},
        "campamento_escolta":{"bg":"bg_bosque_gris", "npcs":[], "conexiones":{"sur":"camino_norte_escolta"}},
    })
    NODOS["muralla"]["conexiones"]["norte"] = "camino_norte_escolta"
    NODOS["muralla"].setdefault("bloqueados", {})["camino_norte_escolta"] = "fugitivo_ruta_abierta"
    MAPA_NOMBRE.update({"entrada_coliseo":"Entrada del Coliseo", "camino_norte_escolta":"Camino del norte", "campamento_escolta":"Campamento de la caravana"})
    MAPA_CIUDAD_GRID["entrada_coliseo"] = (4,2)
    MAPA_CIUDAD_GRID["coliseo"] = (5,2)
    for pid in ("showman_coliseo", "guardia_coliseo_izq", "guardia_coliseo_der", "viajera_coliseo"):
        HORARIOS[pid] = ["mañana", "tarde", "noche"]
        NODOS_POR_NPC[pid] = "entrada_coliseo"
    _visible_antes_fugitivo = npc_visible
    def npc_visible(pid):
        if pid == "viajera_coliseo":
            return store.fugitivo_estado == "encargado"
        return _visible_antes_fugitivo(pid)

    _acciones_antes_fugitivo = acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones = [(texto, etiqueta) for texto, etiqueta in _acciones_antes_fugitivo(nodo)
                    if etiqueta not in ("eventos_coliseo", "coliseo_pelea")]
        if nodo == "campamento_escolta":
            if store.fugitivo_estado == "en_ruta":
                acciones.append(("Acampar con la viajera y esperar la caravana", "campamento_fugitivo"))
            elif store.fugitivo_estado == "acampado":
                acciones.append(("Recibir a la caravana hacia Extenia", "entrega_caravana_fugitivo"))
        return acciones

    def aceptar_escolta_fugitivo():
        if store.fugitivo_estado != "sin_aceptar":
            return False
        store.fugitivo_estado = "encargado"
        iniciar_mision("escolta_bastian", "Un nombre bajo el maquillaje", "Bastián, representante de Gorrak, pide llevar a una viajera hasta una caravana del norte. Hay un fugitivo buscado por 200 monedas.", "Habla con Bastián en la entrada del Coliseo y conoce a la viajera.", "Escolta aceptada · 50 monedas")
        return True

    def comenzar_ruta_fugitivo():
        if store.fugitivo_estado != "encargado":
            return False
        store.fugitivo_estado = "en_ruta"
        store.flags["fugitivo_ruta_abierta"] = True
        actualizar_mision("escolta_bastian", objetivo="Desde la muralla sube por la puerta de las montañas y la ladera hasta el paso; gira al este y luego al norte al campamento. Acampa y espera la caravana; también puedes denunciarlo a la guardia del Coliseo.", progreso="Ren viaja con el grupo, sin ocupar plaza de combate")
        return True

    def resolver_fugitivo(destino):
        # Transición única: no permite cobrar ambos desenlaces, repetir paga
        # ni entregar a alguien que todavía no hemos conocido.
        if destino == "delatado":
            if store.fugitivo_estado not in ("encargado", "en_ruta", "acampado") or not store.fugitivo_identidad:
                return False
            paga = 200
            cierre = "Denuncié a Ren y cobré la recompensa. Bastián sabrá lo ocurrido."
        elif destino == "rescatado":
            if store.fugitivo_estado != "acampado":
                return False
            paga = 50
            cierre = "Ren partió vivo con la caravana hacia Extenia. Recibí las 50 monedas acordadas por Bastián."
        else:
            return False
        store.fugitivo_estado = destino
        completar_mision("escolta_bastian", cierre)
        registrar_recompensa("Escolta de Bastián" if destino == "rescatado" else "Recompensa por Ren", oro=paga)
        return True

label encargo_escolta_bastian:
    if fugitivo_estado == "sin_aceptar":
        irene "Bastián, el presentador y representante de Gorrak, pide escoltar a una viajera. Espera en la entrada del Coliseo. Paga cincuenta monedas al llegar la caravana."
        irene "Estén atentos: un ladrón famoso está prófugo. Lo acusan de robo y de atacar a un empleado del monasterio. Hay doscientas monedas por entregarlo, vivo o muerto."
        irene "Aquí aceptas una escolta, no una cacería. No confundan una sospecha con una prueba."
        menu:
            "Aceptar la escolta de Bastián":
                $ aceptar_escolta_fugitivo()
                irene "Registrado. Habla con él antes de salir; el camino del norte no es el del comerciante Silvan."
            "Ahora no":
                pass
    else:
        irene "La escolta de Bastián tiene sus propias condiciones. La entrega y la paga se realizan con la caravana, después de acampar al norte."
    return

label dialogo_showman_coliseo:
    if fugitivo_estado == "delatado":
        if not flags.get("bastian_inocencia_contada"):
            showman_coliseo "Las doscientas monedas deben sonar precioso. ¿Te contaron lo demás?"
            showman_coliseo "El empleado retiró la acusación de agresión. Lo obligaron a firmarla. Ren tampoco se llevó las joyas: alguien necesitaba un culpable que nadie defendiera."
            showman_coliseo "Era inocente de lo que pusieron en el cartel. A un ladrón de antes le inventaron el crimen de ahora. Yo te pedí llevarlo a salvo."
            $ flags["bastian_inocencia_contada"] = True
            $ agregar_diario("Bastián explicó que Ren fue inculpado: la agresión y el robo del cartel eran falsos. No ha vuelto a confiar en mí.")
        showman_coliseo "¿Vienes a pelear o a ponerle precio a otro amigo mío? Habla rápido."
    elif fugitivo_estado == "rescatado":
        showman_coliseo "La caravana mandó aviso. Gracias por llevarlo hasta allí. No todo el que se sube a mi arena tiene que terminar como espectáculo."
    else:
        showman_coliseo "¡Bienvenidos! Bastián: voz de esta arena y representante de Gorrak. Yo organizo las exhibiciones; él pone los moretones."
    menu:
        "Ver los combates y exhibiciones":
            call eventos_coliseo
            scene expression NODOS[current_node]["bg"]
        "Preguntar por la escolta" if fugitivo_estado in ("sin_aceptar", "encargado"):
            if fugitivo_estado == "sin_aceptar":
                showman_coliseo "Registra el trabajo con Irene. Cincuenta monedas, camino del norte y esperar a una caravana. Después hablamos aquí."
            else:
                showman_coliseo "La viajera está aquí. Hace tiempo participaba en mis eventos. Nos hicimos amigos cuando todavía podía perder un combate sin perder su nombre."
                showman_coliseo "Habla con ella. Antes de salir, necesitas saber a quién llevas."
        "¿Cómo conociste a Gorrak?" if not flags.get("bastian_habla_gorrak"):
            showman_coliseo "Me rompió un banco para mostrar cuánto levantaba. Lo contraté con una condición: que pagara el banco. Todavía discute si la madera ya estaba mala."
            $ flags["bastian_habla_gorrak"] = True
        "¿Cómo funciona el Coliseo?":
            showman_coliseo "Piensa en esto como una liga de club. Empiezas abajo, haces tu nombre y, si peleas bien, te consigo rivales mejores."
            showman_coliseo "A nadie le sirve ver siempre la misma pelea. El público quiere progresos, y yo quiero combates que valgan la entrada."
        "Sobre tu victoria contra Gorrak" if ("gorrak" in coliseo_pruebas_ganadas or victorias_gorrak() >= 1) and not flags.get("bastian_habla_bestias"):
            showman_coliseo "Contra Gorrak peleaste muy bien. No muchos aguantan su ritmo y encima salen de pie con estilo."
            showman_coliseo "Si quieres algo más serio, puedo dejarte pelear con bestias que estamos entrenando en el Coliseo. Es más peligroso, pero el precio es razonable."
            $ flags["bastian_habla_bestias"] = True
        "Hablar con Bastián" if flags.get("sable_reclutada") and not flags.get("bastian_habla_sable"):
            showman_coliseo "Le ganaste a Sable. Con eso te has ganado mi respeto: ahora mismo eres de mis mejores luchadores."
            showman_coliseo "Por el momento no tengo nada más grande que ofrecerte, pero pásate de vez en cuando. A nuestros fans no les conviene olvidarse de ti."
            $ flags["bastian_habla_sable"] = True
            $ agregar_diario("Tras vencer a Sable, Bastián me reconoció como uno de sus mejores luchadores y me pidió aparecer de vez en cuando para mantener al público.")
        "Nos vemos":
            pass
    return

label dialogo_viajera_coliseo:
    if fugitivo_estado != "encargado":
        return
    viajera_coliseo "¿Eres la escolta? Habla bajo. Este vestido oculta mejor una cara que una capucha en una ciudad llena de guardias."
    fugitivo_ren "Me llamo Ren. Sí, el del cartel. Bastián me conoce de sus exhibiciones. No voy a salir contigo fingiendo que no hay peligro."
    $ fugitivo_identidad = True
    menu:
        "Llevarlo al norte; quiero escuchar su versión":
            fugitivo_ren "Gracias. Hay una caravana que cruza a Extenia. Llegan al amanecer, así que tendremos que acampar."
            $ comenzar_ruta_fugitivo()
        "Necesito pensarlo":
            fugitivo_ren "Sigo aquí. No puedo obligarte a confiar en mí."
    return

label dialogo_guardia_fugitivo:
    soldada_coliseo "Controlamos la entrada. El cartel del monasterio ofrece doscientas monedas por el fugitivo, vivo o muerto. Si lo reconoces, avisanos."
    if fugitivo_estado in ("encargado", "en_ruta", "acampado") and fugitivo_identidad:
        menu:
            "Delatar a Ren y cobrar 200 monedas; cancelar su escolta":
                menu:
                    "Confirmar la delación":
                        $ _ren_entregado = resolver_fugitivo("delatado")
                        if _ren_entregado:
                            "El guardia detiene a Ren, le retira la peluca y le ata las manos. No ofrece resistencia."
                            fugitivo_ren "Bastián te pidió una escolta. Supongo que el cartel pagaba más."
                            soldada_coliseo "Identificado. Aquí están las doscientas monedas. Nosotras lo llevaremos ante el magistrado."
                    "No; seguir con la escolta":
                        pass
            "No tengo nada que denunciar":
                pass
    return

label campamento_fugitivo:
    if fugitivo_estado != "en_ruta":
        return
    $ bloque = "noche"
    scene bg_norte_campamento
    show viajera_coliseo1 at sprite_dialogo
    "Ren retira la peluca cuando el fuego queda oculto entre las rocas. La caravana todavía no ha llegado."
    hide viajera_coliseo1
    $ flags["ren_sin_peluca"] = True
    show fugitivo_ren1 at sprite_dialogo
    fugitivo_ren "Entré en el monasterio para robar un tesoro. Joyas, plata... comida y una cama para unos meses. No voy a decirte que fui allí a salvar a nadie."
    fugitivo_ren "Me equivoqué de escalera. Abajo, uno de los dirigentes tenía a un hombre atado. Lo golpeaba y le preguntaba quién lo había mandado a reconocer las reservas."
    fugitivo_ren "Era un ladrón, por lo que alcancé a oír. No lo conocía ni sabía con quién trabajaba. Le oí pedir agua. Cuando intenté abrir la puerta, un empleado me vio la cara. Escapé sin las joyas. Después apareció el cartel."
    $ flags["ren_testimonio_sotano"] = True
    fugitivo_ren "He robado antes. Nunca lastimé a nadie. Ahora dicen que ataqué al que me vio; es más fácil buscar a un ladrón que escuchar lo que vio."
    menu:
        "¿Por qué acudiste a Bastián?":
            fugitivo_ren "Participé en sus eventos cuando faltaban luchadores. Un día perdí hasta las botas. Él me pagó igual y me dejó dormir detrás de la arena. Era el único lugar donde todavía tenía un amigo."
        "¿Tienes pruebas del laboratorio?":
            fugitivo_ren "Mi palabra y lo que vi. No te voy a vender una certeza que no puedo demostrar. Si alguien busca a ese hombre, que recuerde que estaba en el sótano, cerca de las reservas."
        "¿Qué harás en Extenia?":
            fugitivo_ren "Buscar trabajo con la caravana. Sé hacer inventario y reconocer un candado malo. Preferiría cobrar por lo primero."
    "Hacen turnos junto al fuego. Nadie llega durante la noche; al clarear se oyen las ruedas de una caravana."
    hide fugitivo_ren1
    $ restaurar_grupo()
    $ dormir_una_tanda()
    $ dia_ciudadela += 1
    $ fugitivo_estado = "acampado"
    $ actualizar_mision("escolta_bastian", objetivo="Recibe a la caravana en el campamento del norte para terminar la escolta.", progreso="Noche de campamento cumplida")
    call evento_dia_ciudadela
    return

label entrega_caravana_fugitivo:
    if fugitivo_estado != "acampado":
        return
    "La conductora reconoce la contraseña de Bastián y aparta una lona para que Ren suba."
    fugitivo_ren "Si alguna vez llegas a Extenia, búscame entre las caravanas. Me gustaría darte las gracias sin estar escapando."
    $ resolver_fugitivo("rescatado")
    "La conductora entrega las cincuenta monedas que Bastián dejó para la escolta. Ren parte hacia Extenia."
    return

label reencuentro_fugitivo_extenia:
    if fugitivo_estado != "rescatado" or fugitivo_reencuentro:
        return
    scene bg_extenia
    show fugitivo_ren1 at sprite_dialogo
    fugitivo_ren "¡Tú! Ahora cuento cajas, no cerraduras. La caravana cumplió su palabra."
    fugitivo_ren "Bastián escribió: el empleado admitió que lo obligaron a acusarme. No hubo robo ni agresión aquella noche. Del hombre que tenían abajo todavía nadie quiere hablar."
    menu:
        "¿Te vas a quedar aquí?":
            fugitivo_ren "Por ahora. Tengo un catre, un sueldo y alguien que nota si no vuelvo. Es más de lo que creía posible."
        "No olvidé lo que contaste del monasterio":
            fugitivo_ren "Yo tampoco. Ojalá quienes quedaron dentro encuentren una salida sin tener que usar otra cara."
    $ fugitivo_reencuentro = True
    $ agregar_diario("Encontré a Ren en Extenia, trabajando con la caravana. Su acusación fue retirada; su testimonio sobre el detenido del sótano sigue sin aclararse.")
    hide fugitivo_ren1
    return

image soldada_coliseo1 = "images/sprites/soldado1.webp"

init 905 python:
    ENEMIGOS_DB["guardia_patrulla_ren"] = dict(ENEMIGOS_DB["arena_veterano"],
        nombre="Guardia de la puerta", encuentro_aleatorio=False)
    construir_bestiario()

    def elyra_en_control_ren():
        return ("elyra" in store.party_activa and not store.caidos.get("elyra")
            and store.recursos_party.get("elyra",{}).get("hp",1) > 0
            and not store.flags.get("elyra_muerta",False))

    def resolver_control_ren(via):
        if store.flags.get("ren_control_salida") or store.fugitivo_estado != "en_ruta":
            return False
        if via == "soborno":
            if store.oro < 20:
                return False
            store.oro -= 20
        store.flags["ren_control_salida"] = True
        store.flags["ren_control_salida_via"] = via
        actualizar_mision("escolta_bastian", progreso="Control de salida superado · " + via)
        return True

    def guardias_control_ren():
        guardias = [crear_enemigo_db("guardia_patrulla_ren",7) for _ in range(3)]
        for guardia in guardias:
            guardia.sin_recompensa = True
        return guardias

label control_salida_ren:
    if current_node != "puerta_montanas" or fugitivo_estado != "en_ruta" or flags.get("ren_control_salida"):
        return
    $ limpiar_reparto()
    $ flags["ren_sin_peluca"] = False
    scene expression NODOS[current_node]["bg"]
    $ audio_dialogue_mode(True, "guardia_control_ren")
    guardia_control_ren "¡Un momento! ¿Adónde se dirigen? Buscamos a un sospechoso. Nadie entra ni sale sin revisión."
    if elyra_en_control_ren():
        elyra "Ya he revisado al grupo. Llevamos a esta señora a Extenia, para que la vea un médico. Está perdida y tiene algunos problemas de memoria."
        guardia_control_ren "¿Cómo se llama, señora?"
        viajera_coliseo "Beeee."
        "El guardia mira a Elyra. Ren sostiene la expresión más solemne que consigue detrás de la peluca."
        guardia_control_ren "Eso no me parece un nombre."
        elyra "No es tan severo como parece. Será mejor que salgamos antes de que se vaya la caravana. Yo respondo por ellos."
        guardia_control_ren "Está bien, Elyra. Pero que no se separen del grupo."
        $ resolver_control_ren("elyra")
    else:
        menu:
            "Negociar el paso · 20 monedas" if oro >= 20:
                p "Tenemos mucha prisa. ¿Veinte monedas ayudan a que la revisión termine pronto?"
                guardia_control_ren "La señora parece necesitar descanso. No hagan esperar a la caravana."
                $ resolver_control_ren("soborno")
            "Decir que es mi prima y vamos a visitar a su abuela política":
                p "Es mi prima. Escapó conmigo y vamos a visitar a su abuela política en Extenia. La acogerá hasta que las cosas se calmen."
                if carisma > 5:
                    guardia_control_ren "No me cuenten el asunto familiar entero. Vayan juntos y lleguen antes del anochecer."
                    $ resolver_control_ren("carisma")
                else:
                    guardia_control_ren "La prima, la abuela política... Eso suena inventado. Los tres, rodeen al grupo. Vamos a comprobar esa historia."
                    viajera_coliseo "Creo que mi abuela acaba de mudarse."
                    $ limpiar_reparto()
                    $ audio_dialogue_mode(False)
                    call iniciar_batalla(guardias_control_ren(), NODOS["puerta_montanas"]["bg"], nonlethal=True, derrota_narrativa="ren_control")
                    if _return:
                        $ resolver_control_ren("huida")
                        $ current_node = "sendero_montana"
                        $ nodos_visitados.append(current_node) if current_node not in nodos_visitados else None
                        $ limpiar_reparto()
                        scene expression NODOS[current_node]["bg"]
                        $ audio_dialogue_mode(True, "fugitivo_ren")
                        "Cruzamos la puerta corriendo antes de que llegue otra patrulla."
                        p "Solo los dejamos inconscientes. Espero que se olviden de nosotros..."
                        fugitivo_ren "Si preguntan, mi prima corría mucho."
                    else:
                        $ current_node = "muralla"
            "Volver a la ciudad y preparar el viaje":
                p "Volveremos cuando estemos listos para la revisión."
                $ current_node = "muralla"
    $ limpiar_reparto()
    $ audio_dialogue_mode(False)
    scene expression NODOS[current_node]["bg"]
    return
