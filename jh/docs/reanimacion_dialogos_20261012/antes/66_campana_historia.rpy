# Columna principal: decisiones de Gerardo y enlaces nuevos para revisión.
define jefe_ballenar = Character("Jefe del consejo", color="#c9b387", what_outlines=[(1,"#544332",0,0)])
define enlace_quazelia = Character("Coordinadora", color="#b7cbe0", what_outlines=[(1,"#3b526c",0,0)])

init 820 python:
    def campana_enemigo(nombre, lv, img, escala=1.0, elemento="sombra", perfil=None):
        f = fila_progresion("prota",lv)
        e = crear_enemigo(nombre,int(f["hp"]*.95*escala),int(f["mp"]*.65),int((5+f["fue"])*.85),int((3+f["def"])*.68),max(8,int(f["agi"]*.90)),elemento,"impacto",True,img)
        e.nivel = lv
        e.mag = int((5+f["int"])*.82)
        e.mdef = int((3+f["vol"])*.68)
        e.exp_recompensa = int(exp_requerida(lv)*.50)
        e.ai_profile = perfil
        return e

    def campana_ropa_cautivos():
        ids = [pid for pid in store.party_activa[:MAX_PARTY_SIZE] if campana_disponible(pid)]
        store.flags["companeros_capturados"] = list(ids)
        store.flags["morwena_companeros_capturados"] = bool(ids)
        for pid in ids:
            campana_estado_personaje(pid,"cautivo","Capturado en la reunión","wyn_base_celdas")
        return ids

label campana_recuperarse:
    if campana_etapa != "recuperacion":
        return
    scene bg_templo_refugio
    show aprendiz_sacerdote1 at sprite_dialogo
    aprendiz_sacerdote "Ya puedes sentarte. Caminar hasta el templo no significa que estés listo para otra pelea."
    p "Ysolda está ahí fuera."
    aprendiz_sacerdote "Lo sé. Y te necesitará de pie. Hoy descansas aquí."
    menu:
        "Aceptar el tratamiento y descansar dos días":
            $ avanzar_hasta_manana()
            $ avanzar_hasta_manana()
            python:
                for _pid in ["prota"] + campana_roster():
                    if campana_vivo(_pid):
                        campana_estado_personaje(_pid,"disponible","Recuperado tras el asalto")
                        campana_recuperar(_pid)
                for _pid,_dato in list(continuidad_personajes.items()):
                    if _dato.get("estado") == "herido_asalto" and campana_vivo(_pid):
                        campana_estado_personaje(_pid,"disponible","Estabilizado en el templo")
                flags["kael_herido_tras_asalto"] = False
                flags["campana_recuperado"] = True
                flags["puente_reparado"] = True
            "Las jornadas pasan entre vendas, caldo y sueño. Los heridos graves siguen bajo atención; los compañeros que pueden viajar vuelven a reunirse."
        "Volver más tarde":
            hide aprendiz_sacerdote1
            return
    hide aprendiz_sacerdote1
    show sacerdote_ciudadela1 at sprite_dialogo
    sacerdote_ciudadela "Nos faltan manos, medicina y comida. Sin Ysolda, apenas alcanzamos a atender a quienes ya están aquí."
    p "Puedo buscar ayuda."
    sacerdote_ciudadela "Empieza por escuchar. El puente fue reparado; una patrulla de Extenia cruzó hacia tu aldea y no volvió."
    p "¿Podrían haber encontrado a Ysolda?"
    sacerdote_ciudadela "No tenemos noticias. Ve con cuidado. Si encuentras sanadores o suministros, recuérdales que los necesitamos."
    hide sacerdote_ciudadela1
    "Tobbin alcanza al grupo antes de que salga. Lleva una lista doblada que ha pasado por demasiadas manos."
    tobbin "En la costa también desaparece gente. Varios son curadores. Dicen que la secta anda detrás de eso."
    p "¿La misma que recluta por aquí?"
    tobbin "Eso dicen. Una sospecha no es una prueba, pero al menos tienes dónde preguntar."
    $ campana_cerrar_escena("recuperacion",oro=30,objetos={"pocion":2,"eter":1})
    $ agregar_diario("Tras recuperarnos, supimos que el puente fue reparado y una patrulla desapareció en Aldenbrock. El templo necesita ayuda; Tobbin relaciona los secuestros de sanadores con la secta.")
    $ campana_fijar_etapa("regreso_aldea")
    $ renpy.save("campana-recuperacion")
    return

label campana_regreso_aldea:
    if not flags.get("puente_reparado"):
        "El puente todavía no permite cruzar."
        return
    if "regreso_aldea" not in campana_escenas:
        scene bg_puente_troll
        "Las tablas nuevas todavía tienen el color claro de la madera recién cortada. Al otro lado no se oye el ruido de la aldea."
        p "Vamos a comprobarlo. Si alguien sigue allí, necesita saber que no está solo."
        $ flags["regreso_aldenbrock"] = True
        $ campana_cerrar_escena("regreso_aldea")
    $ campana_ir("entrada_aldenbrock")
    return

label campana_volver_ciudadela:
    $ campana_ir("llegada_puente_ciudadela")
    return

label campana_karmilla_final:
    if campana_etapa != "regreso_aldea":
        return
    scene bg_plaza_aldenbrock
    "Hay puertas arrancadas y restos de carros en la plaza. Las huellas de la patrulla terminan junto a un rastro de plumas."
    if campana_disponible("mira"):
        mira "Eso no lo dejó ningún animal del bosque."
    "Karmilla sale de una calle estrecha. Lleva la misma ropa; su cuerpo rejuvenecido parece demasiado pequeño para las alas."
    karmilla "No se acerquen. No puedo…"
    "La advertencia se convierte en un chillido."
    $ qsave_prejefe("Karmilla · regreso a Aldenbrock")
    $ _camp_karmilla = campana_enemigo("Karmilla Arpía",15,"campana_karmilla",1.6,perfil="karmilla")
    call iniciar_batalla([_camp_karmilla],"bg_plaza_aldenbrock")
    if not _return:
        return
    "Sus alas se cierran contra el suelo. Las plumas pierden color y, bajo ellas, vuelve a verse una anciana."
    karmilla "Perdón. Intenté que fueran animales. Después… ya no podía distinguir."
    p "Los soldados que vinieron…"
    karmilla "Fui yo. No llegaron a la aldea."
    "Intenta llevarse una mano al pecho y no alcanza. [player_name!q] se arrodilla a su lado."
    karmilla "Morwena. Mi hermana sigue con los experimentos. No dejen que…"
    "La frase queda sin terminar. Su respiración se apaga."
    $ flags["karmilla_muerta"] = True
    $ flags["caballeros_desaparecidos_conocidos"] = True
    p "Si sigue experimentando, tal vez sepa cómo detener las alteraciones. Tenemos que encontrarla."
    if campana_disponible("mira"):
        mira "Tal vez. Primero quiero ver quién queda aquí."
    $ campana_cerrar_escena("karmilla_final",experiencia=900,oro=25)
    $ iniciar_mision("bram_caballeros","Los soldados que no volvieron","Karmilla confesó haber atacado a la patrulla. Bram puede acompañarnos a recuperar sus restos.","Habla con Bram en la forja de Aldenbrock y revisa el sendero al este.")
    $ agregar_diario("Karmilla murió pidiendo disculpas. Mencionó a Morwena y sus experimentos; esperamos que pueda explicar cómo tratar a los aldeanos, pero aún no tenemos una cura.")
    $ campana_fijar_etapa("ballenar")
    return

label campana_obtener_barco:
    if "barco_obtenido" in campana_escenas:
        $ campana_ir("barco_proa")
        return
    scene bg_muelle_ballenar
    gorrak "El Coliseo está vacío. Mi público está en los catres del templo. No voy a esperar aquí a que vuelvan por su cuenta."
    if campana_disponible("sable"):
        sable "¿Vas a anunciar también el viaje?"
        gorrak "Solo si tú dejas de interrumpir las partes importantes."
    maese_ferro "El consejo de Ballenar necesita noticias de Ciudadela. Puso este barco a disposición del viaje de ayuda. Dos mástiles y espacio para todos."
    gorrak "Yo organizo la cubierta. Ferro decide cómo cruzamos el mar."
    maese_ferro "Así empieza a gustarme el acuerdo."
    p "Buscaremos recursos para el templo y noticias de los secuestrados."
    "Las pertenencias del grupo quedan en los camarotes. Nadie tiene que ceder su puesto de combate a la tripulación."
    if campana_disponible("wren") and flags.get("ralf_vivo",True):
        wren "Ralf puede viajar si va en un camarote y lo reviso durante la travesía. En Rovena tenemos casa y alguien que puede quedarse con él."
        p "¿Eso es lo que quiere él?"
        ralf "Quiere. Estoy justo aquí."
        wren "Sí. Ya lo hablamos. Dos veces, porque la primera incluyó correr por la cubierta."
        $ flags["ralf_traslado_rovena"] = True
    $ barco_estado.update(estado="operativo",capitan="gorrak",viajes=0)
    $ flags["barco_operativo"] = True
    $ campana_puerto = "CID"
    $ campana_cerrar_escena("barco_obtenido",objetos={"pocion":2,"eter":2})
    $ campana_ir("barco_proa")
    $ agregar_diario("Gorrak y Ferro se incorporaron como tripulación del barco de ayuda. Nuestra primera escala es Ballenar; el consejo allí espera noticias.")
    return

label campana_consejo_ballenar:
    if campana_etapa != "ballenar":
        return
    scene bg_puerto_ballenar
    jefe_ballenar "Recibimos su mensaje. Quisiéramos mandar sanadores, pero varios de los nuestros también desaparecieron."
    p "¿La secta?"
    jefe_ballenar "Dos testigos la nombran. Los demás solo recuerdan gente preguntando quién sabía curar. No voy a decirles que tenemos una prueba completa."
    jefe_ballenar "En Rovena anuncian una reunión. Averigüen dónde llevan a los secuestrados. Si los encuentran, organizaremos ayuda para Ciudadela."
    p "¿Qué debemos buscar?"
    jefe_ballenar "Un registro de embarques y las reuniones que preparan cerca de los almacenes. No persigan a cualquier vecino que escuche un sermón."
    $ flags["rovena_ruta_abierta"] = True
    $ campana_cerrar_escena("consejo_ballenar",experiencia=900,oro=40)
    $ campana_fijar_etapa("rovena")
    return

label campana_investigar_rovena:
    if "investigacion_rovena" in campana_escenas:
        "El registro señala la pasarela, al sur del camino exterior."
        return
    scene bg_caleta_rovena
    "Los nombres de tres sanadores figuran en el registro. Junto a cada nombre hay una fecha y un espacio en blanco para el regreso."
    p "¿Trabajaban juntos?"
    "La encargada niega con la cabeza. Solo los une haber recibido la misma invitación."
    "—Los fieles esperan a quienes vuelven por la pasarela. Si preguntan por un turno, dicen que todos sirven al mismo propósito."
    if campana_disponible("wren"):
        wren "Conozco esa pasarela. Está demasiado apartada para pedir ayuda a alguien."
    $ flags["rovena_investigada"] = True
    $ campana_cerrar_escena("investigacion_rovena")
    $ fijar_objetivo_principal("La reunión de Rovena","Tres nombres desaparecieron tras recibir la misma invitación.","Ve al sur del camino exterior: pasarela de almacenes.",destinos=["rov_pasarela"])
    return

label campana_emboscada_secta:
    if not flags.get("rovena_investigada"):
        "Antes de seguir estas huellas, conviene preguntar en el registro."
        return
    if "emboscada_secta" in campana_escenas:
        return
    scene bg_caleta_rovena
    if campana_disponible("mira") or campana_disponible("wren"):
        "Dos fieles reconocen las bolsas de curación y cierran el paso. Otro observa la salida de la pasarela."
        "—Las sanadoras vienen con nosotros. Los demás pueden marcharse."
    else:
        "Dos fieles salen de detrás de los almacenes. Vieron al grupo preguntar por los desaparecidos."
        "—No necesitan seguir buscando. Vengan y les explicaremos."
    p "Entonces explíquenlo desde ahí. Sin cerrar la salida."
    $ _camp_sectarios = [crear_enemigo_db("sectario_sombra",18),crear_enemigo_db("bandido_costero",17)]
    call iniciar_batalla(_camp_sectarios,"bg_caleta_rovena")
    if not _return:
        return
    "Entre sus pertenencias hay ropa doblada y un mapa de la reunión. Las anotaciones describen los turnos, el saludo y una salida trasera."
    $ flags["secta_disfraz"] = True
    $ inventario["ropa_sectaria"] = 1
    $ inventario["mapa_reunion_secta"] = 1
    $ campana_cerrar_escena("emboscada_secta",experiencia=1400)
    $ campana_fijar_etapa("infiltracion")
    return

label campana_pistas_secta:
    scene bg_caleta_rovena
    "Desde la tienda de tejidos se ve llegar a varios fieles. Saludan diciendo «El cuerpo no es el límite»."
    "Los recién llegados llevan telas, frascos y vendas al depósito antes de sentarse. El mapa marca una puerta al oeste del salón."
    "Una anotación insiste: si cambian los turnos, quien vigila el pasillo vuelve primero a los depósitos."
    $ secta_infiltracion["pistas"] = ["saludo","carga","salida","turnos"]
    $ agregar_diario("Reunión: saludo «El cuerpo no es el límite»; los recién llegados ayudan en los depósitos; salida al oeste. El vigilante vuelve al depósito cuando cambian los turnos.")
    return

label campana_infiltracion:
    if campana_etapa != "infiltracion":
        return
    scene bg_caleta_rovena
    "La ropa prestada huele a humedad. Un fiel levanta la mirada cuando el grupo entra."
    $ secta_infiltracion["sospecha"] = 0
    menu:
        "El cuerpo no es el límite":
            "El fiel repite el saludo y sigue contando los frascos."
        "Morwena nos envió":
            "—No la esperábamos hasta después. ¿Cuándo hablaron con ella?"
            $ secta_infiltracion["sospecha"] += 1
        "Venimos a escuchar":
            "—Primero les asignaremos un turno."
            $ secta_infiltracion["sospecha"] += 1
    menu:
        "Ayudar a llevar la carga a los depósitos":
            "El grupo se mezcla con quienes preparan el salón. Desde allí puede vigilar la salida."
        "Sentarse cerca de la mesa de Morwena":
            "El vigilante les pide que se aparten. Ha empezado a recordar sus caras."
            $ secta_infiltracion["sospecha"] += 1
    "Morwena aparece entre los fieles. Deja de hablar y olfatea el aire."
    morwena "Karmilla. Alguien aquí estuvo con mi hermana."
    morwena "Cierren el salón. Busquen a los recién llegados."
    menu:
        "Salir al oeste mientras cambia la guardia":
            $ _camp_salida_correcta = True
        "Atravesar la puerta principal":
            $ _camp_salida_correcta = False
    if secta_infiltracion["sospecha"] == 0 and _camp_salida_correcta:
        "El vigilante vuelve al depósito. El grupo sale por la puerta trasera antes de que distribuyan las descripciones."
        $ secta_infiltracion["resultado"] = "escape"
        $ flags["companeros_capturados"] = []
        $ flags["morwena_companeros_capturados"] = False
    else:
        $ _camp_capturados = campana_ropa_cautivos()
        if _camp_capturados:
            $ _camp_nombres = ", ".join(nombre_personaje(p) for p in _camp_capturados)
            "Los fieles separan a [_camp_nombres] junto al pasillo. [player_name!q] consigue salir por una ventana hacia la calle trasera."
            $ secta_infiltracion["resultado"] = "captura"
        else:
            "[player_name!q] pierde el disfraz en el forcejeo, pero consigue salir a la calle. Nadie del grupo quedó dentro."
            $ secta_infiltracion["resultado"] = "retirada_sola"
    $ flags["secta_conocida"] = True
    $ flags["secta_sigue_grupo"] = True
    $ campana_cerrar_escena("infiltracion",experiencia=1200)
    $ campana_ir("rov_salida_trasera")
    $ campana_fijar_etapa("base_secta")
    $ fijar_objetivo_principal("Tras el mapa escondido","El salón ha sido evacuado. Hay que seguir el traslado.","Regresa al salón y revisa los papeles abandonados.",destinos=["rov_reunion"])
    return

label campana_mapa_base:
    if "mapa_base" in campana_escenas:
        return
    scene bg_caleta_rovena
    "Quedan vendas vacías y bancos volcados. Al levantar la tabla de un atril aparece un mapa costero doblado."
    "Marca una cala de Wyndmere y una entrada detrás del rompeolas. Los registros anotan el traslado de pacientes."
    $ flags["mapa_base_secta"] = True
    $ flags["wyndmere_ruta_abierta"] = True
    $ inventario["mapa_base_secta"] = 1
    $ campana_cerrar_escena("mapa_base")
    $ campana_fijar_etapa("base_secta")
    return

label campana_base_entrada:
    if flags.get("base_entrada_despejada"):
        "La entrada sigue despejada."
        return
    "Un guardia de la secta se interpone entre el grupo y los depósitos."
    call iniciar_batalla([crear_enemigo_db("sectario_sombra",21)],"bg_templo_ballenar")
    if _return:
        $ flags["base_entrada_despejada"] = True
        $ campana_cerrar_escena("base_entrada",experiencia=850)
    return

label campana_base_depositos:
    if flags.get("base_depositos_despejados"):
        return
    "Entre las cajas hay jaulas abiertas. Una criatura derriba una de ellas al oír pasos."
    call iniciar_batalla([crear_enemigo_db("arpia_negra",22),crear_enemigo_db("sectario_sombra",21)],"bg_templo_ballenar")
    if _return:
        $ flags["base_depositos_despejados"] = True
        $ campana_cerrar_escena("base_depositos",experiencia=1000,objetos={"pocion":2})
    return

label campana_rescatar_cautivos:
    if flags.get("base_celdas_abiertas"):
        return
    "Las llaves cuelgan junto a una lista de tratamientos. No hay permiso de salida anotado para ninguno de los pacientes."
    $ _camp_liberados = list(flags.get("companeros_capturados",[]))
    python:
        flags["companeros_capturados"] = []
        flags["morwena_companeros_capturados"] = False
        for _pid in _camp_liberados:
            if campana_vivo(_pid):
                campana_estado_personaje(_pid,"disponible","Liberado en la base")
                campana_recuperar(_pid,.65)
                if len(party_activa)<MAX_PARTY_SIZE: activar_companero(_pid)
        flags["base_celdas_abiertas"] = True
        flags["sanadores_liberados"] = True
    if _camp_liberados:
        "Los compañeros salen de las celdas junto a los sanadores. Después de revisar sus heridas, el grupo vuelve a organizarse."
    else:
        "Los sanadores salen de las celdas. El grupo prepara una ruta hasta el barco."
    "Uno de ellos entrega una pequeña bolsa de provisiones. Los demás necesitan tiempo antes de poder viajar a Ciudadela."
    $ campana_cerrar_escena("celdas",objetos={"pocion":3,"eter":2,"reanimador":1})
    return

label campana_morwena:
    if campana_etapa != "base_secta" or flags.get("morwena_derrotada"):
        return
    scene bg_templo_ballenar
    morwena "¿Todavía buscan una respuesta que les guste?"
    p "Vamos a sacar a los que quedan. Y vas a decirnos dónde está Destigio."
    morwena "No sabes ni lo que estás mirando. Primero Karmilla, ahora mis registros. Todo lo que tocan lo arruinan."
    "Las garras de Morwena arrancan astillas de la mesa. Abre las alas sin apartar la mirada del grupo."
    $ qsave_prejefe("Morwena · base de Wyndmere")
    $ _camp_morwena = campana_enemigo("Morwena — Grifo",23,"campana_morwena",2.0,"aire","morwena")
    call iniciar_batalla([_camp_morwena],"bg_templo_ballenar")
    if not _return:
        return
    morwena "Que se pudra su aldea. No entienden nada…"
    "Su diario queda debajo del cuerpo. La primera página conserva el nombre de un orfanato de Extenia."
    "Los apuntes hablan de Destigio como científico de la corte. No hay un tratamiento para Aldenbrock entre sus fórmulas."
    $ flags["morwena_derrotada"] = True
    $ flags["morwena_muerta"] = True
    $ flags["morwena_diario_2"] = True
    $ inventario["diario_morwena_2"] = 1
    $ flags["extenia_ruta_abierta"] = True
    $ flags["ayuda_sanadores_ciudadela"] = True
    $ campana_cerrar_escena("morwena",experiencia=2800,oro=80)
    $ agregar_diario("Liberamos a los sanadores. El diario de Morwena sitúa a Destigio en la corte de Extenia; no contiene la cura que esperábamos. El consejo organizará el envío de ayuda a Ciudadela.")
    $ campana_fijar_etapa("extenia")
    return

label campana_acceso_palacio:
    if campana_etapa != "extenia":
        return
    scene bg_extenia
    menu:
        "Usar la invitación de Bram" if flags.get("bram_herrero_real") and campana_vivo("bram"):
            bram "Esta vez entraremos por la puerta. Quédate cerca y deja que hable con el encargado."
            $ flags["palacio_ruta"] = "bram"
        "Usar la invitación de Thrain" if flags.get("thrain_compite_herrero_real") and campana_vivo("thrain"):
            thrain "Tengo herramientas que entregar. Ustedes cargan las cajas y procuran parecer menos interesados en los guardias."
            $ flags["palacio_ruta"] = "thrain"
        "Conseguir uniformes de la guardia":
            "El grupo observa el patio de servicio y toma uniformes del equipo dejado junto al lavado."
            p "Las insignias tienen que quedar igual que las suyas. Entramos juntos."
            $ inventario["uniformes_extenia"] = 1
            $ flags["palacio_ruta"] = "uniformes"
        "Prepararse primero":
            return
    $ flags["palacio_acceso"] = True
    $ campana_cerrar_escena("palacio_acceso")
    $ campana_fijar_etapa("palacio")
    $ campana_ir("ext_guardia")
    return

label campana_guardia_palacio:
    if flags.get("palacio_guardia_resuelta"):
        return
    if flags.get("palacio_ruta") in ("bram","thrain"):
        "La invitación permite cruzar el primer control. Cedric espera en el corredor."
        $ flags["palacio_guardia_resuelta"] = True
        $ campana_ir("ext_corredor")
        return
    "El capitán pide una contraseña que no figura en los uniformes. Los soldados cierran el paso."
    "Si pierdes esta pelea, el grupo será encarcelado. La historia continúa desde el calabozo."
    call iniciar_batalla([crear_enemigo_db("soldado_extenia",25),crear_enemigo_db("caballero_extenia",25)],"bg_extenia",derrota_narrativa="calabozo")
    if _return:
        $ flags["palacio_guardia_resuelta"] = True
        $ campana_ir("ext_corredor")
    else:
        $ flags["palacio_encarcelados"] = True
        $ campana_ir("ext_calabozo")
    return

label campana_cedric_libera:
    if not flags.get("palacio_encarcelados"):
        "La celda está vacía."
        return
    cedric "Bajen la voz. Si quisiera dejarlos aquí, no habría traído la llave."
    p "¿Qué quieres a cambio?"
    cedric "Que salgan con información. Ese científico ya decide quién puede hablar con el rey."
    "Cedric abre el paso de servicio y deja vendas junto a la puerta. El grupo vuelve a ponerse en pie."
    python:
        for _pid in ["prota"] + campana_presentes():
            campana_recuperar(_pid,.45)
        flags["palacio_guardia_resuelta"] = True
        flags["palacio_encarcelados"] = False
    $ campana_cerrar_escena("cedric_libera")
    $ campana_ir("ext_pasaje")
    return

label campana_cedric_armas:
    if "cedric_armas" in campana_escenas:
        cedric "El laboratorio está al oeste. No se queden aquí esperando otra invitación."
        return
    cedric "Buscan a una sanadora. He visto llegar un contenedor al laboratorio."
    p "¿La viste?"
    cedric "No. Pero él ordenó que nadie lo abriera."
    "Cedric deja sobre el banco armas del almacén de la corte."
    cedric "Úsenlas. Si quieren averiguar algo, tendrán que seguir caminando."
    python:
        for _arma in ("corte","punzante","proyectil"):
            if _arma not in armas_poseidas: armas_poseidas.append(_arma)
            nivel_arma[_arma] = max(nivel_arma.get(_arma,1),4)
        flags["cedric_ayuda"] = True
    $ campana_cerrar_escena("cedric_armas",objetos={"pocion":2,"eter":2})
    return

label campana_laboratorio:
    if campana_etapa != "palacio":
        return
    scene bg_extenia
    "La puerta del laboratorio está abierta. Destigio termina de escribir una línea y cierra el cuaderno con un dedo."
    destigio "Se tardaron menos de lo previsto. Morwena solía entregarme resultados muy constantes. Tendré que revisar mis expectativas."
    p "¿Dónde está Ysolda?"
    destigio "Viva. Su cuerpo tolera algo que destruye a los otros. Sería absurdo precipitar el cambio y perderla."
    p "No es un espécimen."
    destigio "Ysolda. Lo sé. Me pides que ese nombre pese más que la posibilidad de dejar de consumirme. Comprenderás que no lo haga."
    "Se marcha por la puerta de la corte. Nadie del grupo consigue alcanzarlo antes de que la guardia la cierre."
    "En un cajón hay diarios escritos con distintas manos. Las fechas continúan entre un cuerpo y el siguiente."
    "Los primeros apuntes describen un cuerpo de minero: aprender sus costumbres, pasar inadvertido, alimentarse. Después aparecen mediciones de un envejecimiento demasiado rápido."
    "Entre los registros del científico del reino hay listas de prisioneros. Una misma anotación los distribuye entre alimentación y ensayos, sin detenerse en sus nombres."
    "Una página del Continente Olvidado tiene dos entradas tachadas: dos cuerpos perdidos al intentar controlar el Miasma. Debajo, la presión del lápiz ha rasgado el papel."
    "La siguiente nota repite: 'No regresar sin resolver la incompatibilidad. Recuperar la potencia anterior. Eliminar los límites del huésped.'"
    "Sobre la gran batalla solo figura hambre y destrucción. No hay un plan de conquista escrito detrás de aquel caos."
    if flags.get("sombra_libro_entregado", False):
        "El libro antiguo que entregaste al forastero está junto a esos registros, abierto por un capítulo sobre el alma."
        p "Era para esto."
    "En otro cajón encuentras un cuaderno con el nombre de Ysolda. Es su diario personal, separado de los registros de Destigio."
    "Una entrada habla de una casa de acogida: 'Quiero que quien llegue encuentre una mesa con sitio. Como la que hubo para mí. Tal vez algún día tenga una familia tan grande que necesite dos.'"
    "Entre esas páginas hay versos corregidos muchas veces: 'Hoy volví a practicar bajito. Una noche en el teatro. Solo una. Y que no me tiemble la voz.'"
    "En el margen de una cuenta de gastos dejó una nota: 'Esto no cuenta como apostar. Casi.'"
    p "Tenemos que sacarla de aquí. Todavía quiere hacer todas estas cosas."
    $ flags["ysolda_diario_laboratorio_visto"] = True
    "El grupo guarda el diario aparte. Las notas de Destigio señalan el origen de la gran batalla: el Continente Olvidado. Necesita volver allí."
    $ flags["ysolda_viva"] = True
    $ flags["ysolda_muerta"] = False
    $ flags["ysolda_poseida"] = False
    $ flags["destigio_registros"] = True
    $ inventario["diarios_destigio"] = 1
    $ campana_cerrar_escena("laboratorio_extenia",experiencia=2500)
    $ agregar_diario("Destigio confirmó que Ysolda vive y aún no realizó el cambio de cuerpo. Sus registros describen cuerpos que envejecen rápidamente y dos perdidos por el Miasma; busca recuperar su potencia sin límites de huésped en el Continente Olvidado. Encontramos también el diario personal de Ysolda: una casa de acogida, una gran familia y una noche cantando en el teatro.")
    $ campana_fijar_etapa("rey_escape")
    return

label campana_rey:
    if campana_etapa != "rey_escape":
        return
    scene bg_extenia
    "A través de una puerta entreabierta, el grupo ve a Destigio dejar un anillo en la mano del rey. Habla en voz baja; no se alcanza a distinguir la orden."
    "Al retroceder, una bota tropieza con el soporte de una lámpara. El metal golpea el suelo."
    destigio "Ocúpate de ellos. Mi transporte ya está listo."
    "Lothar se levanta. Desde el balcón se ve despegar el dirigible."
    $ qsave_prejefe("Lothar · palacio de Extenia")
    $ _camp_lothar = campana_enemigo("Rey Lothar",27,"campana_lothar_humano",1.2,"luz")
    call iniciar_batalla([_camp_lothar],"bg_extenia")
    if not _return:
        return
    "El rey se dobla sobre sí mismo. Su silueta crece, se rompe y vuelve a levantarse con demasiadas extremidades."
    $ _camp_quimera = campana_enemigo("Lothar Quimera",28,"campana_lothar",1.8,"sombra","lothar")
    call iniciar_batalla([_camp_quimera],"bg_extenia")
    if not _return:
        return
    "Cedric entra mientras la quimera intenta incorporarse. Su golpe termina el movimiento."
    cedric "No tenemos tiempo. Las puertas de arriba ya están cerradas."
    "Más soldados se acercan por el corredor. Cedric señala una compuerta de mantenimiento."
    $ flags["lothar_muerto"] = True
    $ flags["rey_derrotado"] = True
    $ flags["cedric_rey"] = True
    $ flags["rumbo_dirigible_observado"] = True
    $ campana_cerrar_escena("rey_escape",experiencia=4000,oro=90)
    $ campana_fijar_etapa("persecucion")
    return

label campana_salida_cloacas:
    "El aire salado llega antes que la luz. La salida desemboca junto a los amarres de servicio. Ferro está esperando con la pasarela preparada."
    maese_ferro "Los vimos salir por el otro lado de la ciudad. No parecía un buen momento para preguntar."
    p "Destigio partió hacia el Continente Olvidado. Tenemos sus diarios y vimos el rumbo del dirigible."
    maese_ferro "No alcanzaremos una nave aérea. Pero podemos seguir ese rumbo. Primero suban."
    $ campana_ir("ext_muelle")
    return
