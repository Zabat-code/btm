# Arcos optativos: se ofrecen en sus lugares, no se completan al viajar.
default campana_bote_sable = False

init 840 python:
    def campana_invitar(pid):
        if not campana_disponible(pid) or store.caidos.get(pid,0):
            return None
        anterior = list(store.party_activa)
        store.party_activa[:] = [p for p in anterior if p != pid][:1] + [pid]
        return anterior

    def campana_restaurar_invitacion(anterior):
        if anterior is not None:
            store.party_activa[:] = [p for p in anterior if campana_disponible(p)][:MAX_PARTY_SIZE]
        campana_normalizar_equipo()

    _campana_acciones_sin_arcos = acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones = list(_campana_acciones_sin_arcos(nodo))
        if not campana_activa(): return acciones
        if nodo == "casa_mira_regreso" and campana_disponible("mira") and not store.flags.get("mira_madre_curada"):
            acciones.append(("Mira · Volver a la casa","campana_mira_casa"))
        if nodo == "casa_dorian_regreso" and campana_disponible("dorian"):
            acciones.append(("Dorian · Visitar a su familia","campana_dorian_familia"))
        if nodo == "ext_taberna" and campana_disponible("dorian") and not store.flags.get("arco_dorian_completado"):
            acciones.append(("Dorian · El hombre de la mesa del fondo","campana_dorian_hector"))
        if nodo == "forja_aldenbrock" and campana_vivo("bram") and store.flags.get("caballeros_desaparecidos_conocidos"):
            if not store.flags.get("bram_sotano_completado"):
                acciones.append(("Bram · La puerta bajo la forja","campana_bram_sotano"))
            elif not store.flags.get("bram_caballeros_resueltos"):
                acciones.append(("Bram · Investigar la patrulla","campana_bram_caballeros"))
            elif not store.flags.get("arco_bram_completado"):
                acciones.append(("Bram y Thrain · Elegir el próximo trabajo","campana_bram_oficio"))
        if nodo == "rov_casa_wren" and campana_disponible("wren") and store.flags.get("ralf_traslado_rovena") and not store.flags.get("arco_wren_completado"):
            acciones.append(("Wren y Ralf · Pasar un rato en casa","campana_wren_ralf"))
        elif nodo == "rov_casa_wren" and campana_disponible("wren") and store.flags.get("arco_wren_completado"):
            acciones.append(("Wren · Volver a casa","arcos_wren_revisita"))
        if nodo == "wyn_casa_orin" and campana_disponible("sable") and not store.flags.get("arco_sable_completado"):
            acciones.append(("Sable · Volver a la mesa familiar","campana_sable_familia"))
        if nodo == "wyn_varadero" and campana_disponible("sable") and store.arc_stage.get("sable",0)>=3 and not store.flags.get("arco_sable_completado"):
            acciones.append(("Sable y Marek · Salir a pescar","campana_sable_bote"))
        if nodo == "lum_casa_elyra" and campana_disponible("elyra") and not store.flags.get("elyra_casa_visitada"):
            acciones.append(("Elyra · Abrir la casa","campana_elyra_casa"))
        if nodo == "slv_alindras":
            if not store.flags.get("alindras_cura_aprendida"):
                acciones.append(("Alindras · Pedir ayuda para las alteraciones","campana_alindras_cura"))
            if campana_disponible("elyra") and store.flags.get("elyra_casa_visitada") and not store.flags.get("alindras_hablada"):
                acciones.append(("Elyra · Hablar con su madre","campana_elyra_madre"))
        if nodo == "lum_cementerio" and campana_disponible("elyra") and store.flags.get("alindras_hablada") and not store.flags.get("arco_elyra_completado"):
            acciones.append(("Elyra · La carta y la tumba de Belios","campana_elyra_belios"))
        if nodo == "monasterio_eruditos" and campana_disponible("theron") and store.flags.get("theron_quazelia") and not store.flags.get("theron_final_occam"):
            acciones.append(("Theron · Volver ante Occam","campana_theron_occam"))
        return acciones

    _campana_visibles_sin_ralf = npc_visible
    def npc_visible(npc):
        if campana_activa() and npc == "ralf" and campana_region() == "ROV" and not store.flags.get("ralf_traslado_rovena"):
            return False
        return _campana_visibles_sin_ralf(npc)

    _campana_batalla_sin_bote = preparar_batalla
    def preparar_batalla(enemigos,bg="bg_combate_bosque"):
        b = _campana_batalla_sin_bote(enemigos,bg)
        if store.campana_bote_sable:
            b.heroes[:] = [h for h in b.heroes if h.pid == "sable"]
        return b

    _campana_ia_sin_marek = ejecutar_ia_enemigo
    def ejecutar_ia_enemigo(actor):
        if getattr(actor,"ai_profile",None) != "marino_marek":
            return _campana_ia_sin_marek(actor)
        vivos = heroes_vivos()
        if not vivos: return "El monstruo golpea el bote vacío."
        actor.ai_turn = getattr(actor,"ai_turn",0) + 1
        sable_obj = next((h for h in vivos if h.pid == "sable"),vivos[0])
        if getattr(actor,"cargando_ataque",False):
            actor.cargando_ataque = False
            defendida = sable_obj.defendiendo
            dano = int(calcular_dano(actor,sable_obj)*1.8)
            if not defendida and not store.flags.get("marek_mortal"):
                store.flags["marek_mortal"] = True
                sable_obj.recibir_dano(max(1,dano//4))
                return "Marek se interpone ante el golpe crítico dirigido a Sable. Queda gravemente herido."
            sable_obj.recibir_dano(dano)
            return "Sable cubre la acometida anunciada. Marek conserva su lugar en el bote."
        if actor.ai_turn % 3 == 0:
            actor.cargando_ataque = True
            return "El monstruo se hunde bajo el bote: prepara una acometida contra Sable. Defender evitará que Marek tenga que cubrirla."
        dano = calcular_dano(actor,sable_obj)
        sable_obj.recibir_dano(dano)
        return "El monstruo golpea a Sable por %d." % dano

label campana_conversacion(npc):
    call ejecutar_conversacion_estandar(npc, "campana_conversacion_temas")
    return

label campana_conversacion_temas(npc):
    if npc in LD_NPCS:
        call ladrones_conversacion(npc)
        $ despedir_conversacion()
        return
    if campana_region() == "ALD_REGRESO" and npc in ALDEA_REPARTO_RETORNO:
        call campana_aldea_habitante(npc)
        return
    if not campana_disponible(npc,False):
        "No está disponible para conversar."
        return
    if npc in PERSONAJES_POSTDEMO or any(npc in a["foco"] for a in ARCOS_CIUDADES.values()):
        call historias_conversacion(npc)
        return
    call campana_conversacion_original(npc)
    return

label campana_conversacion_original(npc):
    if not campana_disponible(npc,False):
        "No está disponible para conversar."
        return
    if npc == "theron" and avion_estado.get("habilitado"):
        menu:
            "Elegir destino en el avión":
                call campana_viaje_avion
            "Conversar":
                theron "Podemos cambiar la ruta. Prefiero revisar una decisión a corregir sus consecuencias durante el vuelo."
            "Volver":
                pass
    elif npc == "maese_ferro":
        if barco_estado.get("estado") == "destruido":
            maese_ferro "No volveré a ver ese casco. Pero sigo aquí. Necesitarán a alguien que les diga cuándo el mar no está para bravatas."
        else:
            maese_ferro "El barco está listo. Puedes subir desde el muelle y revisar la ruta en la proa."
    elif npc == "ree":
        if campana_etapa == "quazelia_curso":
            call campana_leccion_vuelo
        else:
            ree "Preparación, observación y una salida disponible. El resto mejora con la práctica."
    elif npc == "alindras":
        call campana_alindras_cura
    elif npc == "hector":
        if campana_disponible("dorian") and not flags.get("arco_dorian_completado"):
            call campana_dorian_hector
        elif not campana_vivo("dorian"):
            hector "No sé qué decir después de eso. Gracias por traerme la noticia. No quería seguir preguntando a cada viajero."
        else:
            hector "Cuando puedan volver, avisen. Prefiero una noticia corta a otro mes imaginando qué pasó."
    elif npc == "ralf":
        if flags.get("arco_wren_completado"):
            ralf "Estoy cambiando la lista. Algunas cosas ya las hice. Otras resultaron bastante aburridas."
            ralf "Pescar todavía no. Ese pez me debe una conversación."
        else:
            ralf "Wren ya tiene una lista de cosas que no debo hacer. Estoy preparando una lista de cosas que sí."
    elif npc == "orin":
        orin "Hay una silla de sobra. No hace falta que tengan algo importante que contar para sentarse."
    elif npc == "marek":
        marek "Las redes se secan aquí. Si las apartas, avisa; después termino buscándolas en cualquier lado."
    elif npc == "mira":
        menu:
            "¿Qué te gustaría hacer cuando esto se calme?":
                call arcos_mira_suenos
            "Quedarme un rato contigo":
                call arcos_mira_compania
            "Cómo va la preparación":
                mira "Podemos hablar mientras termino esto. Si ves que cuento los frascos, espera un momento antes de hacerme reír."
    elif npc == "dorian":
        if flags.get("dorian_formacion_regreso"):
            call arcos_dorian_ruta
        else:
            dorian "¿Otra ruta? Bien. Esta vez leí el mapa. La mitad, por lo menos."
    elif npc == "wren":
        wren "Revisé las vendas. Revisa tú que podamos volver antes de necesitar más."
    elif npc == "elyra":
        elyra "Tenemos tiempo para mirar alrededor. Esa es mi parte favorita de tener un plan."
    elif npc == "sable":
        sable "Si hay algo que decir, dilo. Si no, podemos caminar sin llenar el silencio."
    elif npc in ("perrin", "lia") and viajeros_gestiona(npc):
        call estudiantes_viajeros_visita(npc)
    elif campana_region() == "BAL":
        call conversacion_npc_ballenar(npc)
    elif campana_region() == "ALD_REGRESO":
        if npc == "bram":
            bram "La forja seguirá aquí. El trabajo lo iremos eligiendo."
    else:
        call conversacion_npc_ciudadela(npc)
    return

label campana_mira_casa:
    if not campana_disponible("mira"):
        return
    $ _camp_equipo_mira = campana_invitar("mira")
    if _camp_equipo_mira is None:
        "Mira necesita recuperarse antes de entrar."
        return
    if not flags.get("mira_madre_congelada"):
        if "mira_regreso_casa" not in campana_escenas:
            call mira_etapa3
            $ campana_cerrar_escena("mira_regreso_casa")
        mira "Mamá me reconoce por momentos. Si conseguimos contenerla, podremos buscar un tratamiento."
        $ _camp_echidna = campana_enemigo("Echidna",16,"campana_echidna",1.5,"agua")
        call iniciar_batalla([_camp_echidna],"bg_casa_mira")
        if _return:
            mira "Quieto. No hace falta otro golpe."
            "El hielo rodea a Miranda y frena la alteración. Mira se queda junto a ella hasta comprobar que todavía respira."
            $ flags["mira_madre_congelada"] = True
    elif flags.get("alindras_cura_aprendida"):
        $ flags["true_dispel_mira"] = True
        if not flags.get("mira_madre_curada"):
            call mira_etapa4
            $ campana_cerrar_escena("mira_curacion",experiencia=1300)
    else:
        mira "Está estable. Necesitamos aprender cómo retirar la alteración sin hacerle más daño."
    $ campana_restaurar_invitacion(_camp_equipo_mira)
    return

label campana_dorian_familia:
    if "dorian_familia_regreso" in campana_escenas:
        dorian "Nadia reconoció mi voz. Todavía me aferro a eso."
        return
    scene bg_casa_dorian
    show nadia1 at sprite_dialogo_orientado("nadia")
    show tomas1 at sprite_dialogo_orientado("tomas"):
        xpos 940
    "Nadia levanta la cabeza cuando oye a Dorian. Tomas se aparta de la ventana; ambos conservan algo de sus gestos aunque sus cuerpos hayan cambiado."
    if flags.get("hacha_hector_recuperada"):
        "Nadia huele el mango del hacha y la sigue con la mirada. Dorian la guarda sin poder hablar."
        $ flags["dorian_cree_mato_hector"] = True
    call dorian_etapa2
    $ campana_cerrar_escena("dorian_familia_regreso")
    return

label campana_dorian_hector:
    if not campana_disponible("dorian") or flags.get("arco_dorian_completado"):
        return
    call dorian_etapa4
    $ campana_cerrar_escena("dorian_hector",experiencia=1400)
    return

label campana_bram_sotano:
    if not campana_vivo("bram") or flags.get("bram_sotano_completado"):
        return
    call bram_etapa2
    return

label campana_bram_caballeros:
    if not campana_vivo("bram") or flags.get("bram_caballeros_resueltos"):
        return
    scene bg_bosque_gris
    bram "No era una patrulla pequeña. Busca dónde pudieron detenerse, no solo dónde cayó la última espada."
    "Los restos llevan hasta unas figuras con la ropa de los caballeros. Caminan sin responder a sus nombres."
    bram "Ya no son quienes vinieron. Abre paso; después recuperamos sus placas."
    $ _camp_zombis = [crear_enemigo_db("caballero_zombi"),crear_enemigo_db("caballero_zombi")]
    call iniciar_batalla(_camp_zombis,"bg_bosque_gris")
    if not _return:
        return
    "Bram recoge las placas. No deja ninguna debajo de las armas."
    scene bg_sotano_bram
    bram "Esto era mío antes de venir a la aldea. Puedes usarlo."
    $ nivel_arma[arma_elegida] = max(nivel_arma.get(arma_elegida,1),3)
    scene bg_bosque_gris
    "Antes de volver, padre e hijo se detienen ante la tumba de Diara."
    p "¿Todavía la extrañas?"
    bram "Todos los días."
    p "¿Cómo seguiste?"
    bram "Tú estabas ahí al día siguiente."
    $ flags["bram_caballeros_resueltos"] = True
    $ arc_stage["bram"] = 3
    $ completar_mision("bram_caballeros","Recuperamos las placas de los caballeros. Bram volvió con nosotros a la tumba de Diara.")
    $ campana_cerrar_escena("bram_caballeros",experiencia=1600)
    return

label campana_bram_oficio:
    if flags.get("arco_bram_completado"):
        return
    call bram_final_extenia
    $ campana_cerrar_escena("bram_oficio")
    return

label campana_wren_ralf:
    if not flags.get("ralf_traslado_rovena") or not flags.get("ralf_vivo") or not campana_disponible("wren"):
        return
    if "wren_casa" not in campana_escenas:
        call wren_etapa2
        $ flags["wren_visita_dia"] = dia
        $ campana_cerrar_escena("wren_casa")
    elif not flags.get("wren_medicina_preparada"):
        wren "El preparado de Alraune sigue pendiente. Podemos volver a Ciudadela; ya sabemos dónde buscar."
        $ iniciar_mision_alraune()
    elif "wren_autonomia" not in campana_escenas and dia > flags.get("wren_visita_dia",dia):
        call wren_etapa3
        $ flags["wren_visita_dia"] = dia
        $ campana_cerrar_escena("wren_autonomia")
    elif "wren_autonomia" in campana_escenas and dia > flags.get("wren_visita_dia",dia):
        "Ralf está cansado. Wren ha dejado una silla junto a su cama."
        if not flags.get("ralf_collar_bendecido"):
            wren "Nos hablaron del Espíritu de Luz en el templo de Extenia. Quiero preguntar por estos colgantes antes de despedirme de cualquier esperanza."
            "La bendición solo puede prepararse mientras Ralf vive. Iniciar su última despedida ahora cerrará esa posibilidad."
        menu:
            "Quedarse con Ralf · Su último deseo":
                call wren_etapa4
                if flags.get("arco_wren_completado"):
                    $ campana_cerrar_escena("wren_final",experiencia=1600)
            "Continuar la visita sin iniciar la despedida":
                ralf "Déjame el cuaderno cerca. Hoy no escribiré mucho."
                return
    else:
        ralf "Hoy estoy leyendo. Mañana podemos ver qué queda de la lista."
    return

label campana_sable_familia:
    if not campana_disponible("sable") or "sable_familia" in campana_escenas:
        return
    call sable_etapa3
    $ campana_cerrar_escena("sable_familia")
    return

label campana_sable_bote:
    if flags.get("arco_sable_completado") or not campana_disponible("sable"):
        return
    if not flags.get("marek_vivo",True):
        "La salida con Marek ya no está disponible."
        return
    $ _camp_equipo_sable = campana_invitar("sable")
    if _camp_equipo_sable is None:
        return
    $ _camp_arma_sable = armas_equipo.get("sable")
    $ armas_equipo["sable"] = "manolimpia"
    $ campana_recuperar("sable")
    scene bg_bahia_wyndmere
    "Sable deja las armas en tierra. Marek empuja el bote hasta el agua y tarda en decidir dónde sentarse."
    marek "Nunca me avergoncé de ti. Me avergonzaba de mí."
    sable "No parecía."
    marek "No sabía cómo parecer orgulloso."
    sable "Quiero pescar contigo. Lo de Geras todavía tenemos que hablarlo."
    marek "Debí hablar contigo antes de contratarlo. Me toca escuchar lo que tengas que decir."
    sable "Y llámame Sable. Es el nombre que elegí."
    marek "Sable. Alcánzame ese remo."
    "Una criatura golpea el bote. Sable se incorpora mientras Marek trata de mantenerlo lejos de las rocas."
    "Sable combate sola. Cuando la criatura anuncie su acometida, Defender evitará que Marek tenga que interponerse."
    $ qsave_prejefe("Sable y Marek · bote")
    $ campana_bote_sable = True
    $ _camp_marino = campana_enemigo("Monstruo Marino",22,"hist_enemy_monstruo_marino",.9,"agua","marino_marek")
    call iniciar_batalla([_camp_marino],"bg_barco_combate")
    $ campana_bote_sable = False
    python:
        if _camp_arma_sable is None: armas_equipo.pop("sable",None)
        else: armas_equipo["sable"] = _camp_arma_sable
    $ campana_restaurar_invitacion(_camp_equipo_sable)
    if not _return:
        return
    if flags.get("marek_mortal"):
        call campana_marek_despedida
    else:
        marek "Sigues agarrando mal la caña."
        sable feliz "Te voy a tirar al agua."
        $ flags["marek_vivo"] = True
    $ flags["arco_sable_completado"] = True
    $ arc_stage["sable"] = 4
    $ campana_cerrar_escena("sable_bote",experiencia=1800)
    return

label campana_marek_despedida:
    if "marek_despedida" in campana_escenas:
        return
    "Sable rema sin responder a nada. Las pociones detienen parte de la sangre, pero Marek deja de respirar antes de llegar al muelle."
    if campana_disponible("wren"):
        wren "Dame espacio."
        "Wren intenta reanimarlo. La magia no encuentra respuesta."
    "En el templo, el encargado termina el ritual y baja las manos."
    "—No puedo traerlo de vuelta. Lo siento."
    sable "…La gente muere. Eso no hace que duela menos."
    $ flags["marek_vivo"] = False
    $ campana_estado_personaje("marek","muerto","Protegió a Sable en el bote")
    $ campana_cerrar_escena("marek_despedida")
    return

label campana_elyra_casa:
    if not campana_disponible("elyra") or flags.get("elyra_casa_visitada"):
        return
    call elyra_etapa2
    return

label campana_alindras_cura:
    if flags.get("alindras_cura_aprendida"):
        alindras "Retiren la alteración antes de tratar las secuelas. Cuidar también consiste en aceptar el ritmo que queda."
        return
    alindras "Trajeron registros y nombres, no solo una petición para que resolvamos su guerra. Puedo ayudar con esas alteraciones."
    if campana_disponible("elyra"):
        elyra "Gracias, mamá. No sabía cómo pedirte que ayudases a tanta gente que no conoces."
        alindras "No hace falta conocerlos para que importe lo que les hicieron."
    else:
        p "¿Aunque Elyra no haya venido a pedirlo?"
        alindras "La decisión es mía. Y quienes necesitan tratamiento no eligieron lo que les hicieron."
    "Alindras enseña a retirar la capa mágica activa y escribe un procedimiento para que el grupo lo lleve a la aldea. No puede devolver a quienes murieron."
    $ flags["alindras_cura_aprendida"] = True
    $ flags["true_dispel_mira"] = True
    $ flags["true_dispel_wren"] = True
    $ inventario["notas_alindras"] = 1
    $ agregar_diario("Alindras proporcionó un tratamiento para retirar las alteraciones activas. Sus notas permiten regresar a los aldeanos supervivientes; no curan el pasado ni reviven a los muertos.")
    return

label campana_elyra_madre:
    if not campana_disponible("elyra") or flags.get("alindras_hablada"):
        return
    call elyra_etapa3
    return

label campana_elyra_belios:
    if not campana_disponible("elyra") or flags.get("arco_elyra_completado"):
        return
    call elyra_etapa4
    $ campana_cerrar_escena("elyra_belios",experiencia=1600)
    return

label campana_theron_occam:
    if not campana_disponible("theron") or not flags.get("theron_quazelia") or flags.get("theron_final_occam"):
        return
    call theron_regreso_occam
    $ arc_stage["theron"] = 4
    $ campana_cerrar_escena("theron_occam",experiencia=1600)
    return

label campana_tablon:
    "El registro recoge los nombres y lugares donde hacen falta manos. Los encargos no son requisitos para continuar la historia."
    $ _campana_ciudad_tablon=campana_ciudad_actual()
    $ _campana_historias_tablon=[mid for mid,a in ARCOS_CIUDADES.items() if a['ciudad']==_campana_ciudad_tablon and progreso_arco(historias_postdemo_estado,mid)['paso']<4 and requisitos_cumplidos(a,historias_postdemo_estado,ARCOS_CIUDADES,historias_condiciones())]
    if _campana_historias_tablon:
        call screen campana_lista_opciones("Historias y avisos de la ciudad",[(mid,ARCOS_CIUDADES[mid]['titulo']) for mid in _campana_historias_tablon])
        if _return:
            $ _campana_aviso_mid=_return
            $ _campana_aviso_destino=historias_objetivo(_campana_aviso_mid)
            "[_campana_aviso_destino]"
            if _campana_aviso_mid not in diario_misiones_secundarias:
                $ iniciar_mision(_campana_aviso_mid,ARCOS_CIUDADES[_campana_aviso_mid]['titulo'],ARCOS_CIUDADES[_campana_aviso_mid]['prosa'],_campana_aviso_destino)
    if renpy.has_label("campana_secundarias_tablon"):
        call expression "campana_secundarias_tablon"
    return
