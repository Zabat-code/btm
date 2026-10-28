# Huida activa: entrenamiento, bosque, puente y refugio.
label ataque_aldea:
    $ audio_puente_finalizar(restaurar=False)
    $ bloque = "tarde"
    scene bg_claro_entrenamiento
    show mira neutral at sprite_dialogo
    show prota1 at sprite_prota_dialogo
    mira "Si Dorian vuelve a llamar calentamiento a correr hasta el huerto, entrenará solo."
    show dorian neutral at sprite_nodo(640)
    dorian "¡Estabas ganando!"
    "Tres goblins irrumpen entre los árboles. Dorian baja el hacha de entrenamiento; Mira ya está buscando su arma."
    hide mira
    hide dorian
    hide prota1
    $ _party_ataque = list(party_activa)
    $ party_activa[:] = []
    $ agregar_companero("mira")
    $ agregar_companero("dorian")
    call iniciar_batalla([crear_enemigo_db("goblin_ratero") for _ in range(3)], "bg_claro_entrenamiento")
    if not _return:
        $ party_activa[:] = _party_ataque
        return
    "Las campanas empiezan a sonar. No es la hora de ningún oficio."
    show bram neutral at sprite_dialogo
    show prota1 at sprite_prota_dialogo
    bram "¡La aldea está siendo atacada! Salid por el bosque. La Ciudadela queda al este."
    p "Podemos ayudar. Acabamos de—"
    bram "Eso eran goblins. Están entrando criaturas que no podríais detener juntos. No voy a perderos por una pelea inútil."
    dorian "¿Y los demás?"
    bram "Voy por ellos. Nos veremos en la Ciudadela. Ahora, ¡largo!"
    hide bram
    hide prota1
    $ flags["ataque_aldea"] = True
    $ huida_paso = 0
    $ huida_regresos = 0
    $ huida_sin_regreso = False
    while huida_paso < 3:
        scene bg_bosque_gris
        call screen nodo_huida
        if _return == "mochila":
            call pantalla_mochila_abrir
        elif _return == "volver":
            $ huida_regresos += 1
            if huida_regresos < 3:
                "Los gritos se oyen cada vez más cerca. Otra criatura corta el camino de regreso."
                call iniciar_batalla([crear_enemigo_db("lobo_ceniza"), crear_enemigo_db("goblin_ratero")], "bg_combate_bosque")
                if not _return:
                    return
            else:
                show troll1 at sprite_dialogo
                "Dos trolls bloquean la salida hacia la aldea. Detrás de ellos, el humo oculta el camino."
                mira "¡No podemos pasar! Bram nos pidió que llegáramos vivos."
                dorian "A la Ciudadela. ¡Ahora!"
                hide troll1
                $ huida_sin_regreso = True
        else:
            $ huida_paso += 1
    show mira triste at sprite_dialogo
    show prota1 at sprite_prota_dialogo
    mira "No había corrido tanto en mi vida. Espero que mi madre haya podido salir."
    dorian "Bram fue a buscarlos. Conozco este sendero: después del puente podremos parar un momento."
    p "Sigamos. Si nos quedamos aquí no podremos saber nada de ellos."
    hide mira
    hide prota1
    scene bg_puente_troll
    $ audio_puente_cambiar("combate")
    $ puesta_dialogo = {"mira": 850, "dorian": 650, "p": 1060}
    show mira sorprendida at sprite_dialogo
    mira "Creo que nos detectó. Viene hacia aquí. ¡Preparaos!"
    hide mira
    $ _troll = crear_troll_puente()
    call iniciar_batalla([_troll], "bg_puente_troll")
    if not _return:
        $ audio_puente_finalizar()
        return
    $ audio_puente_cambiar("distraccion")
    $ puesta_dialogo = {"mira": 850, "dorian": 650, "p": 1060}
    "El troll se desploma, pero sus dedos ya vuelven a aferrarse a la tierra. Se oyen gruñidos a sus espaldas."
    mira "¡Esa bestia no se muere!"
    show dorian enojado at sprite_dialogo_orientado("dorian")
    show prota1 at sprite_prota_dialogo
    dorian "Tengo un plan. [player_name!q], agarra a Mira y crucen el puente. No se detengan."
    "Dorian lanza su hacha contra la cabeza del troll. La criatura ruge y lo sigue hacia un árbol."
    dorian "¡Ahora!"
    "[player_name!q] y Mira corren. A sus espaldas cruje un tronco: el troll acaba de chocar contra él. Dorian recoge el hacha y corre tras ellos."
    hide dorian
    hide prota1
    "[player_name!q] y Mira alcanzan la otra orilla. Dorian está a mitad del puente cuando el troll golpea sus cimientos."
    $ audio_puente_cambiar("caida")
    "Las tablas se abren bajo sus botas."
    show mira sorprendida at sprite_dialogo
    mira "¡DORIAN! ¡AGÁRRATE!"
    "Su mano desaparece entre la madera y la niebla del barranco."
    $ audio_puente_cambiar("duelo")
    show mira triste at sprite_dialogo
    show prota1 at sprite_prota_dialogo
    mira "Podemos bajar. Tiene que haber un camino."
    p triste "Mira..."
    "[player_name!q] la sostiene mientras el borde continúa desmoronándose. En la orilla opuesta, nuevas siluetas salen del bosque."
    p enojado "Vienen más. Tenemos que irnos."
    "Mira no responde, pero acaba por apretar su mano."
    hide mira
    hide prota1
    $ audio_puente_cambiar("huida")
    $ flags["dorian_perdido"] = True
    $ flags["dorian_recuperado"] = False
    $ sincronizar_ausentes()
    $ agregar_diario("Dorian cayó cuando el troll destruyó el puente. No pudimos bajar al barranco: otras criaturas nos obligaron a huir.")
    $ huida_paso = 3
    $ current_node = "sendero_karmilla"
    $ huida_sin_regreso = True
    scene bg_bosque_gris
    call paso_huida
    $ bloque = "noche"
    show mira triste at sprite_dialogo
    show prota1 at sprite_prota_dialogo
    p "Este bosque de noche... Necesitamos un refugio, aunque sea para encender una fogata."
    mira "Espera. Creo que veo una luz más adelante."
    hide mira
    hide prota1
    call cuervos_preambulo_karmilla
    if not _return:
        $ audio_puente_finalizar()
        return
    $ audio_puente_cambiar("lluvia")
    "Empieza a llover. Entre los árboles aparece una casa con una ventana encendida."
    mira "¡Corre, [player_name!q]!"
    call karmilla_noche_casa
    $ audio_puente_finalizar()
    if not flags.get("karmilla_primer_encuentro"):
        return
    $ party_activa[:] = []
    $ agregar_companero("mira")
    if renpy.os.environ.get("BTM_QA") == "revision":
        call qa_revision_comprobar_huida
        return
    jump capitulo_ciudadela

label capitulo_ciudadela:
    scene bg_puerta_norte
    show soldado1 at sprite_dialogo
    show prota1 at sprite_prota_dialogo
    soldado "Alto. Nombres y procedencia."
    p "[player_name!q]. Ella es Mira. Venimos de Aldenbrock."
    soldado "Ya han llegado otros refugiados. Lo que cuentan es terrible. Esperad mientras os reviso."
    elyra "Míralos: barro del bosque, ropa hecha jirones y cara de no haber dormido. No parecen una amenaza."
    soldado "Parecer no basta."
    elyra "Si causan problemas, me encargaré yo. Deja que entren."
    soldado "Está bien. No bloqueéis la avenida. Podéis preguntar por el refugio en la plaza."
    hide soldado1
    hide prota1
    $ flags["llegada_ciudadela"] = True
    $ flags["mira_en_party"] = True
    $ flags["buscar_dorian"] = False
    $ current_node = "puertas_ciudadela"
    $ agregar_diario("Entramos en la Ciudadela. El guardia dijo que llegaron otros refugiados: debemos encontrar dónde se alojan.")
    jump ciudadela_loop

label encuentro_refugiados_aldenbrock:
    $ flags["reencuentro_refugiados"] = True
    show bram neutral at sprite_dialogo
    show prota1 at sprite_prota_dialogo
    bram "¡[player_name!q]! ¡Mira!"
    mira "¿Cómo salisteis? El puente..."
    ysolda "No fuimos por el puente. Usamos el sendero sur: era más lento y difícil, pero había menos criaturas."
    p "¿Cómo pudisteis apartarlas de la aldea?"
    ysolda "Con una descarga de Luz. Las deslumbré el tiempo suficiente para que Bram sacara a los heridos."
    "Ysolda se frota las manos. Aún le tiemblan."
    ysolda "No fue una victoria. Solo conseguimos que miraran hacia otro lado."
    $ flags["ysolda_holy_aldenbrock"] = True
    bram "¿Dónde está Dorian?"
    "Mira baja la mirada. [player_name!q] tarda en encontrar las palabras."
    p "El troll destruyó el puente cuando estaba cruzando. Cayó al barranco. No pudimos bajar."
    bram "...Entiendo."
    bram "Hablaré con las patrullas. Vosotros descansad. No vamos a darlo por perdido sin buscar."
    hide bram
    hide prota1
    $ agregar_diario("Bram y Ysolda escaparon por el bosque sur con los demás. Les contamos lo ocurrido en el puente; Bram buscará noticias de Dorian.")
    return
