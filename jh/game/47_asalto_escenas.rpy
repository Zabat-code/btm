# Ataque del día 30: rescate, Forastero y fin de demo.

label asalto_inicio_ciudadela:
    if flags.get("asalto_ciudadela_iniciado") or flags.get("demo_destigio_resuelto"):
        return
    scene expression NODOS[current_node]["bg"]
    "La Ciudadela despierta con su ruido de siempre: carros, voces y el olor del pan recién hecho."
    "Por un momento, parece un día como cualquier otro."
    call ladrones_asalto
    $ asalto_preparar()
    play sound "audio/sfx/world/campanas_asalto.wav"
    "Una campanada corta la mañana. Después otra. Y otra, demasiado deprisa."
    soldado "¡A las murallas! ¡Se acercan monstruos por el norte!"
    "Una sombra cruza los tejados. Criaturas aladas sueltan otras bestias dentro de la ciudad. Los gritos empiezan antes de que [player_name!q] pueda contarlas."
    if asalto["companeros"].get("wren") == "separado":
        wren "¡Ralf está arriba, en la posada! Tengo que llegar hasta él."
        "Wren corre hacia la taberna, apartando a quienes huyen en dirección contraria."
    if asalto["companeros"].get("mira") == "separado":
        mira "¡Los refugiados! Hay familias que ni siquiera pueden caminar solas."
    if asalto["companeros"].get("dorian") == "separado":
        dorian "Voy al refugio. No pienso dejarles pasar por allí."
    if asalto["companeros"].get("mira") == "separado" or asalto["companeros"].get("dorian") == "separado":
        "El camino al barrio de refugiados desaparece tras una nube de polvo y gente corriendo."
    if asalto["companeros"].get("elyra") == "separado":
        soldado "¡Elyra! ¡Te necesitan en la muralla! ¡Al frente, ahora!"
        elyra "[player_name!q], ayuden abajo. Voy con ellos."
        "Dos soldados abren paso y Elyra los sigue hacia la defensa."
    if "sable" in asalto_aliados():
        sable "¡[player_name!q]! Mírame. Respira. Yo voy contigo."
    if "theron" in asalto_aliados():
        theron "El monasterio y el templo tienen muros gruesos y patios interiores. Son los lugares más seguros. Mandemos allí a la gente."
    else:
        soldado "¡Lleven a los civiles al templo o al monasterio! ¡Mantengan abiertas esas rutas!"
    $ current_node = "ciudadela_plaza"
    scene bg_ciudadela_plaza
    "Hay gente atrapada por toda la Ciudadela. Tus compañeros también están luchando."
    "Rescata a quienes puedas y recupera a tu equipo. El reloj sigue contando durante diálogos y combates. Puedes detenerlo con Pausa."
    $ asalto["fase"] = "rescate"
    $ asalto_reloj_reanudar()
    $ agregar_diario("La Ciudadela está bajo ataque. Hay diez minutos para recuperar compañeros y evacuar civiles al templo o al monasterio.")
    $ renpy.block_rollback()
    jump asalto_exploracion

label asalto_exploracion:
    while asalto_en_curso():
        $ renpy.block_rollback()
        $ audio_sync_world()
        scene expression NODOS[current_node]["bg"]
        call screen asalto_nodo(current_node)
        $ _asalto_accion,_asalto_objeto = _return
        if _asalto_accion == "move":
            $ current_node = _asalto_objeto
            if current_node not in nodos_visitados:
                $ nodos_visitados.append(current_node)
            if current_node not in ASALTO_SEGUROS and renpy.random.random()<.16:
                "Una criatura cae entre los tejados y te corta el paso."
                call iniciar_batalla(asalto_incursion(),NODOS[current_node]["bg"])
        elif _asalto_accion == "rescatar":
            call asalto_rescate_lugar(_asalto_objeto)
        elif _asalto_accion == "evacuar":
            call asalto_hablar_civil(_asalto_objeto)
        elif _asalto_accion == "equipo":
            call screen asalto_equipo(2)
            $ asalto_elegir_equipo(_return)
        elif _asalto_accion == "suministros":
            call screen asalto_suministros
    jump asalto_tiempo_agotado

label asalto_hablar_civil(pid):
    p "¡Estamos bajo ataque! ¡Rápido, corran al templo o al monasterio!"
    if current_node in ASALTO_GUARDIANES and current_node not in asalto["despejados"]:
        "La criatura bloquea la salida. Primero hay que abrirles paso."
        return
    menu:
        "Mandarlos al templo":
            $ asalto_evacuacion(pid,"templo_refugio")
        "Mandarlos al monasterio":
            $ asalto_evacuacion(pid,"monasterio_eruditos")
    "Encuentran una salida y corren hacia el refugio indicado."
    return

label asalto_rescate_lugar(lugar):
    if lugar in asalto["despejados"]:
        return
    $ _asalto_presentes = [pid for pid,nodo in ASALTO_DESTINOS.items() if nodo==lugar and asalto["companeros"].get(pid)=="separado" and not asalto_muerto(pid)]
    if lugar == "taberna_marta":
        "El monstruo ha derribado mesas y bloquea la escalera de la posada. Hay huéspedes atrapados arriba."
        if "wren" in _asalto_presentes:
            wren "¡No te acerques a mi hermano!"
            "Wren contiene a la criatura al pie de la escalera. Ralf sigue arriba."
    elif lugar == "barrio_refugiados":
        "La criatura avanza entre catres y mantas. Las familias se amontonan detrás de una barricada improvisada."
        if "mira" in _asalto_presentes:
            mira "¡[player_name!q]! ¡Hay niños detrás! No podemos dejarla avanzar."
        if "dorian" in _asalto_presentes:
            dorian "¡Por fin! Me estaba quedando sin ideas y sin barricada."
    elif lugar == "muelle_ciudadela":
        "Los trabajadores no pueden salir del muelle: una criatura se enrosca entre los postes y amenaza a los que intentan cruzar."
    elif lugar == "muralla":
        "Una bestia alada ha caído sobre el paso de ronda. Los defensores están separados por los escombros."
        if "elyra" in _asalto_presentes:
            elyra "¡Aquí! ¡Ayúdame a cerrar esta brecha y podré bajar con ustedes!"
    elif lugar == "coliseo":
        "Gorrak se planta entre el monstruo y las gradas. Cada golpe lo hace retroceder, pero no deja de cubrir al público."
        gorrak "¡Atrás! ¡Nadie toca a mi público!"
        if victorias_gorrak()>0:
            gorrak "[player_name!q]… hoy no somos rivales. Te concedo el honor de combatir a mi lado. Como colegas."
        else:
            gorrak "Tú, aventurero. Hoy no peleamos por un premio. Te concedo el honor de combatir a mi lado. Como colega."
        call screen asalto_equipo(1)
        $ _asalto_equipo_previo = list(party_activa)
        $ _asalto_elegido = list(_return)
        $ _asalto_evacuan = [pid for pid in asalto_aliados() if pid not in _asalto_elegido]
        $ asalto["delegaciones"].append({"lugar":"coliseo","combate":list(_asalto_elegido),"evacuacion":list(_asalto_evacuan)})
        if _asalto_evacuan:
            $ _asalto_nombres = ", ".join(pid.capitalize() for pid in _asalto_evacuan)
            "[_asalto_nombres] ayudan al público a bajar de las gradas mientras ustedes contienen a la criatura. La salida aún está bloqueada."
        $ party_activa[:] = _asalto_elegido
        $ asalto_gorrak_temporal = True
    call iniciar_batalla([asalto_guardian(lugar)],NODOS[lugar]["bg"])
    $ _asalto_ganado = _return
    if lugar == "coliseo":
        $ asalto_gorrak_temporal = False
        $ asalto_elegir_equipo(_asalto_equipo_previo)
    if not _asalto_ganado:
        "La salida sigue bloqueada. Todavía puedes volver a intentarlo."
        return
    $ asalto_resolver_rescate(lugar)
    p "¡Rápido! ¡Al templo o al monasterio!"
    "La gente cruza el paso despejado rumbo al refugio."
    if "wren" in _asalto_presentes:
        "Ralf sale con los huéspedes de la posada, camino al templo."
        wren "Está a salvo. Voy contigo."
    if "mira" in _asalto_presentes:
        mira "Ya pueden salir. Vamos, aún queda gente."
    if "dorian" in _asalto_presentes:
        dorian "Ahora sí. Dime dónde hace falta otra barricada."
    if "elyra" in _asalto_presentes:
        soldado "¡La brecha está cubierta! ¡Elyra, ayúdalos en la ciudad!"
        elyra "Voy con ustedes."
    if lugar == "coliseo":
        gorrak "Bien peleado, colega. Yo cubro a los últimos. Ve donde te necesiten."
    return

label asalto_tiempo_agotado:
    $ asalto_limpiar_combate()
    $ asalto_cerrar_rescates()
    $ current_node = "ciudadela_plaza"
    scene bg_ciudadela_plaza_destruida
    "Un rugido se impone sobre las campanas."
    show asalto_dragon_jinete at asalto_dragon_llegada
    if flags.get("dragon_ceniza_escapo"):
        p "Ese dragón… Es el que se nos escapó."
    "Sobre el dragón viaja una figura encapuchada. La criatura desciende hacia la plaza y su aliento prende los tejados."
    hide asalto_dragon_jinete
    show destigio_asalto at sprite_dialogo
    "El hombre salta a tierra. El dragón remonta el vuelo, dejando atrás humo y piedra ardiendo."
    if "sable" in asalto_aliados():
        sable "Él está dirigiendo esto. Si lo detenemos, quizá acabemos con el ataque."
    elif "theron" in asalto_aliados():
        theron "Las criaturas responden a él. Hay que romper ese mando."
    else:
        p "Los monstruos lo siguen. Si lo detenemos, quizá termine esto."
    call screen asalto_equipo(2)
    $ asalto_elegir_equipo(_return)
    if player_don == "luz":
        forastero "Esa Luz… Necesito comprobar si procede de ti."
    elif player_don == "sombra":
        forastero "El hijo del herrero. Qué grato volver a encontrarte. Veamos qué has aprendido del Don que te dejé."
        "[player_name!q] reconoce la voz del forastero. Su Don responde con un dolor que no había sentido antes."
        "La Sombra apenas dañará al Forastero. Por el vínculo, sus ataques te harán más daño. Puedes detenerlo eliminando a todos sus secuaces."
    if "sable" in party_activa and asalto_capaz("sable"):
        forastero "Sigues en pie. Te di por fallido demasiado pronto. Habrá que corregir esa anotación."
        sable "¡Monstruo bastardo! Esta vez acabaré contigo."
        "El Forastero observa los brazos de Sable y ladea la cabeza, atento a su postura."
        forastero "Adelante. Quiero comprobar qué cambió desde la última vez."
    forastero "Vengan."
    "Los monstruos que atacaban las calles se reúnen delante de él."
    hide destigio_asalto
    $ qsave_prejefe("Forastero — asalto del día 30")
    call iniciar_batalla(asalto_formacion_destigio(),"bg_ciudadela_plaza_destruida")
    if not _return:
        "Los secuaces te cortan la retirada. El ataque aún no ha terminado."
        jump destigio_ciudadela
    jump asalto_holy

label destigio_ciudadela:
    # Compatibilidad de accesos antiguos: nunca adelantar el ataque al día 3.
    if dia_ciudadela<30:
        "La Ciudadela continúa con su actividad cotidiana."
        return
    if not flags.get("asalto_ciudadela_iniciado"):
        jump asalto_inicio_ciudadela
    if asalto.get("fase")=="jefe":
        call iniciar_batalla(asalto_formacion_destigio(),"bg_ciudadela_plaza_destruida")
        if _return:
            jump asalto_holy
        jump destigio_ciudadela
    if asalto_en_curso():
        jump asalto_exploracion
    return

label asalto_holy:
    $ _demo_dialogo_ilustrado_anterior = dialogo_ilustrado
    $ dialogo_ilustrado = True
    scene bg_ciudadela_plaza_destruida
    show demo_ysolda_conjuro at demo_ysolda_entrada
    $ renpy.pause(1.1, hard=True)
    ysolda "¡[player_name!q], abajo!"
    "Ysolda se interpone entre el grupo y Destigio. La Luz se concentra en sus manos."
    ysolda "Holy."
    $ audio_magic({"elemento":"luz","tipo":"ofensiva"})
    $ demo_ocultar_hud = True
    window hide
    show demo_holy_esfera at demo_holy_expansion
    $ renpy.pause(2.0, hard=True)
    scene white
    $ renpy.pause(.35, hard=True)
    scene expression im.Scale("images/cg/holy_destigio_aprobada_20261105.webp", 1280, 720)
    with Dissolve(.3)
    $ demo_ocultar_hud = False
    window show
    "El Forastero hace acudir a los monstruos y se protege detrás de ellos mientras la Luz invade la plaza."
    "Cuando la luz se disipa, el Forastero sigue en pie. Una quemadura le marca el rostro bajo la capucha; el miasma se arremolina en su brazo herido."
    destigio "Debo reconocer que resultó útil tener monstruos de resguardo."
    destigio "Esa Luz… Un cuerpo humano la ha soportado. Eres un ejemplar sin precedentes."
    destigio "Valdrá la pena conservarte."
    "El Forastero llama al dragón y señala al grupo."
    destigio "Atácalos. A ella, tráemela con vida."
    "El ataque del dragón arrasa la plaza y golpea al grupo antes de que pueda alcanzar a Ysolda."
    "La criatura atrapa a Ysolda y alza el vuelo. Después recoge al Forastero y se aleja con ambos."
    $ flags["demo_destigio_resuelto"] = True
    $ flags["destigio_interes_ysolda"] = True
    $ flags["ysolda_secuestrada"] = True
    $ asalto["fase"] = "despertar"
    $ agregar_diario("Ysolda lanzó Holy durante el ataque a Ciudadela. El dragón se llevó a Ysolda y a Destigio.")
    $ dialogo_ilustrado = _demo_dialogo_ilustrado_anterior
    jump demo_despertar_refugiados

label demo_despertar_refugiados:
    $ bloque = "mañana"
    $ current_node = "templo_refugio"
    $ asalto_despertar_recursos()
    # El guardado de Ren'Py restaura el último checkpoint: registrar el cierre antes del diálogo.
    $ asalto["fase"] = "terminado"
    $ flags["asalto_resultados"] = dict(asalto.get("resultado",{}))
    scene bg_templo_refugio
    "[player_name!q] despierta en una camilla del templo, con el cuerpo vendado. Le duele hasta respirar."
    if asalto.get("companeros",{}).get("mira")=="recuperado" and asalto_capaz("mira"):
        show mira neutral at sprite_dialogo
        mira "Ya despertaste. No te muevas todavía."
        p "¿Ysolda?"
        mira "El dragón se la llevó. A ella y al hombre que dirigía a los monstruos."
        "[player_name!q] intenta levantarse. El dolor lo obliga a detenerse; Mira le sostiene el hombro."
        mira "Quieto. Vas a abrirte las heridas."
        p "Tenemos que ir por ella."
        mira "Sí. Pero no puedes ayudarla si te desplomas antes de llegar a la puerta."
        p "...Está bien. Me quedaré, por ahora."
        mira "Vamos a encontrarla. Pero primero déjame cuidarte."
        "[player_name!q] se recuesta a regañadientes. No piensa abandonar a Ysolda."
        hide mira
    else:
        show aprendiz_sacerdote1 at sprite_dialogo
        aprendiz_sacerdote "Soy Nerea, la asistente del sacerdote. Estás en el templo."
        p "¿Ysolda?"
        aprendiz_sacerdote "El dragón se la llevó. También se llevó al hombre que dirigía a los monstruos."
        "[player_name!q] intenta levantarse. El dolor lo obliga a detenerse; Nerea le sostiene el hombro."
        aprendiz_sacerdote "No. Te abrirás las heridas."
        p "Tenemos que ir por ella."
        aprendiz_sacerdote "Y no podrás hacerlo si empeoras. Necesitas descansar antes de salir."
        p "...Está bien. Me quedaré, por ahora."
        aprendiz_sacerdote "Cuídate primero. Ella necesita que estés en condiciones de buscarla."
        "[player_name!q] se recuesta a regañadientes. No piensa abandonar a Ysolda."
        hide aprendiz_sacerdote1
    $ renpy.save("demo-end")
    "Partida guardada."
    if not demo_limite_ciudadela:
        $ campana_preparar_recuperacion()
        jump campana_loop
    scene black
    call screen demo_cartel_final
    if renpy.os.environ.get("BTM_QA") == "asalto":
        jump qa_asalto_final
    $ renpy.full_restart()

label mision_dragon_ceniza:
    # Legacy label/flag retained as a seen-conversation marker, not a contract.
    if flags.get("dragon_subsuelo_derrotado") or not flags.get("dorian_recuperado"):
        return
    irene "Desde que sacaste a Dorian, otros aventureros han vuelto a entrar a las galerías. Algunos regresaron con marcas de peleas bastante duras."
    p "¿El gremio piensa abrir otro encargo?"
    irene "Todavía no. Solo tenemos sus relatos, y no voy a poner una recompensa sobre algo que aún no hemos identificado."
    irene "Si decides explorar, ve preparado. Hablan de criaturas fuertes y de materiales que podrían valer la pena. Eso sí puedo contártelo; qué hay al fondo, no lo sé."
    p "Me quedo con lo de ir preparado."
    $ agregar_diario("Otros aventureros reportan criaturas fuertes en las galerías tras el rescate de Dorian. No hay contrato del gremio; explorar queda a nuestra elección.")
    $ flags["dragon_ceniza_encargo"] = True
    $ flags["irene_rumores_galerias_oidos"] = True
    return

label encuentro_dragon_ceniza:
    # Compatibilidad con elecciones antiguas: no invocar otra batalla exterior.
    if current_node != "subsuelo_tramo_5" or not flags.get("dorian_recuperado"):
        "El dragón está en la cámara profunda, al final de las galerías de la Cueva del Eco."
        return
    call subsuelo_dragon_falla
    return

transform asalto_dragon_llegada:
    xalign .5 yalign .3
    zoom .65
