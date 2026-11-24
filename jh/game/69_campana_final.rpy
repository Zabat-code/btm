# Desenlace fijo del autor. La victoria libera a Ysolda; no depende de días.
init 830 python:
    CAMPANA_SPRITES = {
        "campana_karmilla":"images/enemigos/catalogo120/karmilla_arpia-v1.webp",
        "campana_morwena":"images/enemigos/catalogo120/morwena-v1.webp",
        "campana_lothar":"images/enemigos/catalogo120/lothar-v1.webp",
        "campana_lothar_humano":"images/sprites/lothar1.webp",
        "campana_destigio":"images/enemigos/catalogo120/destigio_ascendido-v1.webp",
        "campana_lucifer":"images/enemigos/lucyfer-fase3.webp",
        "campana_echidna":"images/enemigos/catalogo120/echidna-v1.webp",
    }
    for _imagen,_archivo in CAMPANA_SPRITES.items():
        if renpy.loadable(_archivo):
            renpy.image(_imagen,_archivo)
    # Destigio de Extenia usa el cuerpo anterior de aldea aprobado por el autor.
    if not renpy.loadable(CAMPANA_SPRITES.get("campana_destigio", "")):
        renpy.image("campana_destigio","images/enemigos/destigio1.webp")

    _campana_ia_anterior = ejecutar_ia_enemigo
    _campana_estado_anterior = aplicar_estado_obj
    def aplicar_estado_obj(obj,estado,*args,**kwargs):
        if getattr(obj,"inmune_estados",False):
            return False
        return _campana_estado_anterior(obj,estado,*args,**kwargs)

    def ejecutar_ia_enemigo(actor):
        if getattr(actor,"ai_profile",None) != "lucifer_campana":
            return _campana_ia_anterior(actor)
        vivos = heroes_vivos()
        if not vivos: return "Lucyfer pierde de vista al grupo."
        actor.ai_turn = getattr(actor,"ai_turn",0) + 1
        if getattr(actor,"cargando_ataque",False):
            actor.cargando_ataque = False
            if not pagar_magia_enemiga(actor):
                return ataque_enemigo_sin_magia(actor,vivos)
            total = 0
            for h in vivos:
                dano = max(1,int(actor.mag*2.0-h.mdef*.35))
                total += h.recibir_dano(dano)
            return "Lucyfer descarga la energía anunciada: %d de daño al grupo." % total
        if actor.ai_turn % 4 == 0 and actor.mp>=4 and "silencio" not in actor.estados:
            actor.cargando_ataque = True
            return "Lucyfer concentra Luz y Sombra. El próximo golpe alcanzará al grupo; defender reduce el daño."
        objetivo = renpy.random.choice(vivos)
        dano = calcular_dano(actor,objetivo)
        objetivo.recibir_dano(dano)
        if actor.ai_turn % 3 == 0:
            estado = renpy.random.choice(("ceguera","debilidad","silencio"))
            aplicar_estado_obj(objetivo,estado,2)
            return "Lucyfer golpea a %s por %d y provoca %s durante dos turnos." % (objetivo.nombre,dano,estado)
        return "Lucyfer golpea a %s por %d." % (objetivo.nombre,dano)

label campana_marcar_salida:
    if "ruta_final" in campana_escenas:
        "Las marcas de salida siguen en su sitio."
        return
    "El grupo identifica las rocas que se ven desde el claro y marca el regreso antes de avanzar."
    p "Si tenemos que salir deprisa, nos encontramos aquí. Nadie vuelve solo a buscar una mochila."
    $ flags["ruta_escape_preparada"] = True
    $ campana_cerrar_escena("ruta_final")
    return

label campana_preparacion_final:
    "El laboratorio empieza al otro lado. Hasta entrar en la sala del contenedor puedes regresar al avión."
    menu:
        "Descansar y revisar suministros antes de entrar":
            python:
                for _pid in ["prota"] + campana_presentes(): campana_recuperar(_pid)
            if "suministros_final" not in campana_escenas:
                $ campana_cerrar_escena("suministros_final",objetos={"pocion":2,"eter":2,"bateria":1})
            $ renpy.save("antes-final")
            "El grupo está preparado. Partida guardada antes del combate final."
        "Volver":
            pass
    return

label campana_combate_final:
    if final_estado.get("terminado"):
        "El laboratorio quedó destruido."
        return
    if campana_etapa != "continente_final":
        return
    menu:
        "Entrar en la sala · Iniciar el tramo final":
            $ renpy.save("antes-final")
        "Prepararme primero":
            return
    scene bg_continente_olvidado
    # New battle module only; keep A's entry gates and epilogue calls below.
    if btm_b_route(dia, avion_estado)["late"]:
        "El contenedor está abierto y vacío. El Miasma ocupa la sala."
    elif final_estado.get("fase", 0) == 0 and not final_estado.get("btm_b"):
        "El contenedor está junto al lago de Miasma. Ysolda permanece inmóvil detrás del cristal."
        p "Ysolda."
        destigio "No abras el contenedor. Dos cuerpos se perdieron antes de que pudiera medir esta reacción. El de ella está resistiendo."
        p "Se acabó. Aléjate del contenedor."
        destigio "Quieren llevársela y dejarme esperando a que este cuerpo se agote. No aceptaré ese resultado."
    call btm_b_run_final
    if not _return:
        return
    $ campana_fijar_etapa("despedida")
    call campana_despedida
    call campana_creditos
    return

label campana_despedida:
    if "despedida_ysolda" in campana_escenas:
        return
    # Old native saves may return past the new phase loop; farewell cannot
    # certify a pending final. Shared entry catches all old battle call sites.
    if campana_etapa == "despedida" and btm_b_farewell_needs_battle():
        call btm_b_run_final
        if not _return:
            $ campana_fijar_etapa("continente_final")
            return
    "La forma colosal se queda inmóvil y el Miasma empieza a ceder. Por un instante, Ysolda consigue mirar al grupo con sus propios ojos."
    ysolda "Ahora. Salgan."
    p "¡Espera!"
    ysolda "Holy."
    $ audio_magic({"elemento":"luz","tipo":"ofensiva"})
    scene white
    with Dissolve(.3)
    "La Luz nace dentro del cuerpo compartido y atraviesa el Miasma. Los restos del laboratorio caen sobre la grieta."
    scene bg_continente_olvidado
    if flags.get("ruta_escape_preparada"):
        "Las marcas permiten encontrar el paso entre el polvo. El grupo vuelve hacia el claro sin perderse entre las ruinas."
    else:
        "El aire de la grieta señala una abertura hacia el exterior. El grupo consigue atravesarla entre los escombros."
    "Una silueta se levanta detrás. El Miasma que la rodea se deshace y Ysolda cae sobre las piedras."
    "De su cuerpo sale un humo negro. La voz de Destigio se rompe mientras intenta reunirse."
    destigio "No… Otro cuerpo. Tiene que haber otro…"
    "El humo se dispersa antes de alcanzar otro huésped. La voz se apaga."
    $ flags["destigio_muerto"] = True
    $ flags["almas_liberadas"] = True
    $ flags["ysolda_poseida"] = False
    $ _camp_ysolda_vive = avion_estado.get("ruta_directa_ysolda", False) and (dia - avion_estado.get("dia_obtencion", dia)) < 15
    if _camp_ysolda_vive:
        $ flags["ysolda_sacrificada"] = False
        $ flags["ysolda_muerta"] = False
        $ flags["ysolda_muerto"] = False
        $ flags["ysolda_viva"] = True
        $ flags["ysolda_secuestrada"] = False
        "[player_name!q] llega hasta Ysolda. El pulso sigue."
        ysolda "Sabía que vendrían."
        ysolda "Todavía estoy aquí. No pienso desperdiciarlo."
        $ campana_estado_personaje("ysolda","disponible","Rescatada a tiempo")
        $ agregar_diario("El grupo llegó al Continente Olvidado sin desviarse. Ysolda recuperó su voluntad y lanzó Holy desde el cuerpo compartido. Destigio fue destruido y ella sobrevivió.")
    else:
        $ flags["ysolda_sacrificada"] = True
        "[player_name!q] llega hasta Ysolda y le sostiene la mano. La magia ha dejado un daño que el cuerpo ya no puede soportar."
        p "Te encontramos. Podemos llevarte…"
        ysolda "Me encontraron. Me sacaron de allí."
        "[player_name!q] intenta responder y empieza a llorar. Ysolda aprieta sus dedos con la fuerza que le queda."
        ysolda "Sé valiente, [player_name!q]. Eres capaz de muchas cosas. No tienes que hacerlas todas solo."
        ysolda "Gracias por salvarme."
        "El apretón se afloja. [player_name!q] se queda a su lado. Nadie le pide que se levante todavía."
        $ flags["ysolda_muerta"] = True
        $ flags["ysolda_viva"] = False
        $ flags["ysolda_secuestrada"] = False
        $ campana_estado_personaje("ysolda","muerto","Sacrificio final")
        $ agregar_diario("Ysolda recuperó su voluntad y lanzó Holy desde el cuerpo compartido. Destigio fue destruido definitivamente. Ella murió tras despedirse y agradecer que la hubiéramos liberado.")
    $ final_estado["terminado"] = True
    $ flags["escape_continente"] = True
    $ campana_cerrar_escena("despedida_ysolda")
    # The ordinary ending goes directly to credits; its postgame flight list
    # does not return to FINAL, so show this existing consequence on escape.
    call cierre_brotes_continente
    return

label campana_reunion_final:
    call reunion_final
    return

label campana_creditos:
    if "creditos_campana" not in campana_escenas:
        scene black
        centered "BRAVIESTALE"
        "El regreso no borra lo ocurrido. En Ciudadela, los heridos reciben la ayuda que fue posible reunir."
        if not campana_vivo("gorrak"):
            "En el Coliseo, el nombre de Gorrak queda entre las historias que cuentan quienes volvieron."
        call cierre_epilogos_grupo
        call ladrones_reunion_epilogo
        if c17_fiesta_lista():
            menu:
                "Reunirnos ahora para la fiesta de completitud":
                    call campana_reunion_final
                "Continuar los asuntos pendientes y reunirnos después":
                    pass
        centered "Historia y dirección\nZabat-code\n\nBraviestale · JH"
        $ campana_cerrar_escena("creditos_campana")
    $ campana_fijar_etapa("terminada")
    $ campana_ir("qaz_plaza")
    $ renpy.save("campana-completada")
    menu:
        "Continuar los asuntos pendientes después del final":
            if flags.get("ysolda_viva", False):
                "La exploración continúa después de la despedida. Ysolda sobrevivió; Gorrak permanece muerto y el barco destruido no vuelve. El avión permite regresar a las ciudades."
            else:
                "La exploración continúa después de la despedida. Ysolda y Gorrak permanecen muertos; el barco destruido no vuelve. El avión permite regresar a las ciudades."
            return
        "Cargar la partida anterior al tramo final" if renpy.can_load("antes-final"):
            $ renpy.load("antes-final")
        "Nueva partida":
            $ renpy.full_restart()
    return
