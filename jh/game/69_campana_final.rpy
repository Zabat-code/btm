# Desenlace fijo del autor. La victoria libera a Ysolda; no depende de días.
init 830 python:
    CAMPANA_SPRITES = {
        "campana_karmilla":"images/enemigos/catalogo120/karmilla_arpia-v1.png",
        "campana_morwena":"images/enemigos/catalogo120/morwena-v1.png",
        "campana_lothar":"images/enemigos/catalogo120/lothar-v1.png",
        "campana_lothar_humano":"images/sprites/lothar1.png",
        "campana_destigio":"images/enemigos/catalogo120/destigio-v1.png",
        "campana_lucifer":"images/enemigos/catalogo120/destigio_ascendido-v1.png",
        "campana_echidna":"images/enemigos/catalogo120/echidna-v1.png",
    }
    for _imagen,_archivo in CAMPANA_SPRITES.items():
        if renpy.loadable(_archivo):
            renpy.image(_imagen,_archivo)
    # Destigio de Extenia usa el cuerpo anterior de aldea aprobado por el autor.
    if not renpy.has_image("campana_destigio"):
        renpy.image("campana_destigio","images/enemigos/destigio1.png")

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
        if not vivos: return "Lucifer pierde de vista al grupo."
        actor.ai_turn = getattr(actor,"ai_turn",0) + 1
        if getattr(actor,"cargando_ataque",False):
            actor.cargando_ataque = False
            if not pagar_magia_enemiga(actor):
                return ataque_enemigo_sin_magia(actor,vivos)
            total = 0
            for h in vivos:
                dano = max(1,int(actor.mag*2.0-h.mdef*.35))
                total += h.recibir_dano(dano)
            return "Lucifer descarga la energía anunciada: %d de daño al grupo." % total
        if actor.ai_turn % 4 == 0 and actor.mp>=4 and "silencio" not in actor.estados:
            actor.cargando_ataque = True
            return "Lucifer concentra Luz y Sombra. El próximo golpe alcanzará al grupo; defender reduce el daño."
        objetivo = renpy.random.choice(vivos)
        dano = calcular_dano(actor,objetivo)
        objetivo.recibir_dano(dano)
        if actor.ai_turn % 3 == 0:
            estado = renpy.random.choice(("ceguera","debilidad","silencio"))
            aplicar_estado_obj(objetivo,estado,2)
            return "Lucifer golpea a %s por %d y provoca %s durante dos turnos." % (objetivo.nombre,dano,estado)
        return "Lucifer golpea a %s por %d." % (objetivo.nombre,dano)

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
    "El contenedor está junto a una grieta de Miasma. Ysolda permanece inmóvil detrás del cristal."
    p "Ysolda."
    destigio "No abras el contenedor. Dos cuerpos se perdieron antes de que pudiera medir esta reacción. El de ella está resistiendo."
    p "Se acabó. Aléjate del contenedor."
    destigio "Quieren llevársela y dejarme esperando a que este cuerpo se agote. No aceptaré ese resultado."
    if final_estado.get("fase",0) < 1:
        $ _camp_destigio1 = campana_enemigo("Destigio",38,"campana_destigio",1.5,"sombra","destigio_final")
        call iniciar_batalla([_camp_destigio1],"bg_combate_final")
        if not _return:
            return
        $ final_estado["fase"] = 1
    "Destigio reúne más energía. La piel de sus manos se abre antes de que termine el gesto."
    destigio "La degradación se ha acelerado… No. Todavía no."
    "Su siguiente paso deja una mancha oscura. El grupo lo ha obligado a usar más de lo que puede soportar."
    if final_estado.get("fase",0) < 2:
        $ _camp_destigio2 = campana_enemigo("Destigio · huésped quebrado",39,"campana_destigio",1.7,"sombra","destigio_final")
        call iniciar_batalla([_camp_destigio2],"bg_combate_final")
        if not _return:
            return
        $ final_estado["fase"] = 2
    "Destigio pierde una rodilla contra el suelo. Mira el contenedor y arrastra hacia él el cuerpo que se deshace."
    destigio "No voy a morir dentro de esto."
    "Se lanza al Miasma con el contenedor. El cristal revienta y una figura alada se incorpora entre la Luz y la Sombra."
    $ flags["ysolda_poseida"] = True
    "Lucifer es inmune a la magia elemental y a los estados. Los golpes físicos y los ataques sin elemento pueden dañarlo; curar y defender siguen funcionando."
    if final_estado.get("fase",0) < 3:
        $ _camp_lucifer = campana_enemigo("Lucifer",40,"campana_lucifer",2.1,"luz","lucifer_campana")
        $ _camp_lucifer.afinidades_elementales = {e:"nulo" for e in ("fuego","agua","tierra","aire","luz","sombra")}
        $ _camp_lucifer.inmune_estados = True
        call iniciar_batalla([_camp_lucifer],"bg_combate_final")
        if not _return:
            return
        $ final_estado["fase"] = 3
    $ campana_fijar_etapa("despedida")
    call campana_despedida
    call campana_creditos
    return

label campana_despedida:
    if "despedida_ysolda" in campana_escenas:
        return
    "La figura alada se queda inmóvil. Por un instante, Ysolda consigue mirar al grupo con sus propios ojos."
    ysolda "Ahora. Salgan."
    p "¡Espera!"
    ysolda "Holy."
    $ audio_magic({"elemento":"luz","tipo":"ofensiva"})
    scene white
    with Dissolve(.3)
    "La Luz nace dentro del cuerpo compartido. El suelo se abre y el techo cae sobre la grieta."
    scene bg_continente_olvidado
    if flags.get("ruta_escape_preparada"):
        "Las marcas permiten encontrar el paso entre el polvo. El grupo vuelve hacia el claro sin perderse entre las ruinas."
    else:
        "El aire de la grieta señala una abertura hacia el exterior. El grupo consigue atravesarla entre los escombros."
    "Una silueta se levanta detrás. Sus alas se deshacen y Ysolda cae sobre las piedras."
    "De su cuerpo sale un humo negro. La voz de Destigio se rompe mientras intenta reunirse."
    destigio "No… Otro cuerpo. Tiene que haber otro…"
    "El humo se dispersa antes de alcanzar otro huésped. La voz se apaga."
    $ flags["destigio_muerto"] = True
    $ flags["ysolda_poseida"] = False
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
    $ final_estado["terminado"] = True
    $ flags["escape_continente"] = True
    $ campana_cerrar_escena("despedida_ysolda")
    $ agregar_diario("Ysolda recuperó su voluntad y lanzó Holy desde el cuerpo compartido. Destigio fue destruido definitivamente. Ella murió tras despedirse y agradecer que la hubiéramos liberado.")
    return

label campana_creditos:
    if "creditos_campana" not in campana_escenas:
        scene black
        centered "BRAVIESTALE"
        "El regreso no borra lo ocurrido. En Ciudadela, los heridos reciben la ayuda que fue posible reunir. En el Coliseo, el nombre de Gorrak queda entre las historias que cuentan quienes volvieron."
        if campana_disponible("mira"):
            if flags.get("mira_madre_curada"):
                "Mira vuelve a sentarse junto a Miranda. Las tareas siguen allí; esta vez puede compartirlas."
            else:
                "Mira conserva sus apuntes de tratamiento. Aún tiene preguntas que quiere resolver."
        if campana_disponible("dorian"):
            if flags.get("arco_dorian_completado"):
                "Dorian encuentra tiempo para escuchar a Héctor sin prepararse una respuesta. Después discuten por cómo apilar leña."
            else:
                "Dorian sigue pensando en su familia. Ya sabe que no tiene que buscarla solo."
        if dorian_sable_epilogo_conjunto():
            $ flags["dorian_con_sable_epilogo"] = True
            "Dorian y Sable comparten una bebida y discuten sobre entrenamiento. No necesitan convertirse en pareja para entenderse."
        if campana_disponible("wren"):
            "Wren revisa sus bolsas antes de volver con Ralf. Deja que alguien más cargue una de ellas."
        if campana_disponible("theron"):
            "Theron conserva las correcciones junto a sus notas antiguas. No arranca las páginas donde se equivocó."
        if campana_disponible("elyra"):
            "Elyra vuelve a abrir una ventana que había dejado cerrada. Hay lugares a los que todavía quiere regresar."
        if campana_disponible("sable"):
            "Sable se queda un rato junto al muelle. Cuando está lista, busca al grupo."
        call ladrones_reunion_epilogo
        centered "Historia y dirección\nZabat-code\n\nBraviestale · JH"
        $ campana_cerrar_escena("creditos_campana")
    $ campana_fijar_etapa("terminada")
    $ campana_ir("qaz_plaza")
    $ renpy.save("campana-completada")
    menu:
        "Continuar los asuntos pendientes después del final":
            "La exploración continúa después de la despedida. Ysolda y Gorrak permanecen muertos; el barco destruido no vuelve. El avión permite regresar a las ciudades."
            return
        "Cargar la partida anterior al tramo final" if renpy.can_load("antes-final"):
            $ renpy.load("antes-final")
        "Nueva partida":
            $ renpy.full_restart()
    return
