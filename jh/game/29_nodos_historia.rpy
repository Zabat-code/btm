default huida_paso = 0
default huida_regresos = 0
default huida_sin_regreso = False
default karmilla_tanda = "cena"
default karmilla_temas = []

screen nodo_huida():
    modal True
    if bloque == "noche":
        add Solid("#08112f66")
    frame:
        xpos 18 ypos 18 background marco_combate_don(430,112) xsize 430 ysize 112 padding (28,14)
        vbox:
            text "Bosque Gris · huida" font "gui/battle_serif.ttf" color "#f1e5c8" size 24
            text nombre_tanda() font "gui/battle_serif.ttf" color "#c9b582" size 17
            text "Busca el camino hacia la Ciudadela." font "gui/battle_serif.ttf" color "#f1e5c8" size 16
    use flecha_nodo("este", "camino_exterior_ciudadela", "huida", accion=Return("seguir"))
    if not huida_sin_regreso:
        use flecha_nodo("oeste", "bosque_gris", "huida", accion=Return("volver"))
    use boton_mochila(accion=Return("mochila"))

screen nodo_casa_karmilla():
    modal True
    frame:
        xpos 18 ypos 18 background marco_combate_don(430,96) xsize 430 ysize 96 padding (28,14)
        vbox:
            text "Casa del bosque" font "gui/battle_serif.ttf" size 24 color "#f1e5c8"
            text {"cena":"Noche · cena", "manana":"Mañana · descanso", "tarde":"Tarde · la tormenta"}[karmilla_tanda] font "gui/battle_serif.ttf" size 17 color "#c9b582"
    imagebutton:
        id "casa-karmilla"
        idle Transform("karmilla_civil", zoom=0.38, xysize=(350,570), fit="contain")
        hover Transform("karmilla_civil", zoom=0.38, xysize=(350,570), fit="contain")
        xpos 890 ypos 720 xanchor .5 yanchor 1.0 action Return("karmilla")
    if not companero_caido_exploracion("mira"):
        imagebutton:
            id "casa-mira"
            idle Transform("mira1", zoom=0.38, xysize=(350,570), fit="contain")
            hover Transform("mira1", zoom=0.38, xysize=(350,570), fit="contain")
            xpos 380 ypos 720 xanchor .5 yanchor 1.0 action Return("mira")
    use boton_mochila(accion=Return("mochila"))
    textbutton {"cena":"Terminar de cenar y descansar", "manana":"Dejar pasar la mañana", "tarde":"Preparar la salida"}[karmilla_tanda]:
        xalign .5 ypos 590 xsize 490 ysize 48
        style "combate_don_button"
        text_style "combate_don_button_text"
        background marco_combate_don(490,48,"boton")
        action Return("avanzar")

label karmilla_conversacion_casa:
    call ejecutar_conversacion_estandar("karmilla", "temas_karmilla_casa")
    return

label temas_karmilla_casa(npc):
    show karmilla_civil at sprite_dialogo
    show prota1 at sprite_prota_dialogo
    if karmilla_tanda == "cena":
        menu:
            "¿Vive sola?":
                karmilla "Con los cuervos. No pagan alquiler y opinan de todo. Una familia bastante corriente, si lo piensas."
                p feliz "Gracias por dejarnos entrar."
                karmilla "Dímelo después de probar la sopa. Tal vez quieras retirar el agradecimiento."
            "¿Cómo llegamos a la Ciudadela?":
                karmilla "Seguid el camino de las piedras blancas. Pero no esta noche: la lluvia borra las huellas y llena los barrancos."
                p "Bram dijo que nos encontraría allí."
                karmilla "Entonces llega vivo para poder discutir con él por haberte hecho correr."
            "Ofrecer ayuda con los platos":
                p "Déjeme recoger la mesa."
                karmilla "Bien. Si rompes una taza, lavarás dos veces. Si rompes dos, quizá te adopte: ya te comportarías como un nieto."
            "Despedirse":
                return
    elif karmilla_tanda == "manana":
        menu:
            "Preguntar por las plantas":
                karmilla "Esa es para la fiebre. La otra, para el dolor. La de la esquina no se toca."
                p "¿Es venenosa?"
                karmilla "Es mi desayuno. También merece respeto."
            "¿Ha perdido a alguien?":
                karmilla "Sí. A personas que pensé conservar para siempre."
                p triste "Lo siento."
                karmilla "Cuida de tu amiga. Hoy no necesita explicaciones; necesita que alguien se quede."
            "¿Cuánto seguirá lloviendo?":
                karmilla "Si yo mandara sobre el cielo, mi tejado no tendría goteras. Descansad hasta que afloje."
            "Despedirse":
                return
    else:
        karmilla "¿Puedes cerrar esa ventana? Los pájaros están insoportables hoy."
        "Una taza tiembla contra el plato. Karmilla aparta la mano y hace un esfuerzo por sonreír."
        p sorprendido "¿Se encuentra bien?"
        karmilla "Solo necesito un momento."
    hide karmilla_civil
    hide prota1
    return

label mira_conversacion_casa:
    call ejecutar_conversacion_estandar("mira", "temas_mira_casa")
    return

label temas_mira_casa(npc):
    show mira triste at sprite_dialogo
    show prota1 at sprite_prota_dialogo
    if karmilla_tanda == "cena":
        mira "Éramos tres."
        menu:
            "No vimos qué pasó al llegar al fondo.":
                p triste "No sabemos qué hay abajo. Cuando encontremos ayuda, buscaremos."
                mira "No prometas que estará bien."
                p neutral "No. Prometo buscar."
            "Sentarte a su lado":
                "[player_name!q] se sienta junto a ella. Tras un rato, Mira apoya la frente en su hombro."
                mira "Quédate un poco."
            "Despedirse":
                return
        $ modificar_afinidad("mira", 1)
    elif karmilla_tanda == "manana":
        mira "Intenté ayudar con el desayuno. Me prohibió acercarme a los huevos."
        p "¿Los quemaste?"
        mira "Todavía no. Eso fue lo ofensivo: lo supo antes."
        show mira neutral at sprite_dialogo
        mira "Por un momento olvidé el puente. Después me sentí culpable."
        p "Necesitabas respirar."
    else:
        mira "Ha dejado de llover tanto. Podemos seguir el camino que nos indicó."
        p "Le daré las gracias antes de irnos."
    hide mira
    hide prota1
    return

label prueba_concreta_luz:
    $ _paso = flags.get("prueba_luz_paso", 0)
    if _paso == 0:
        ysolda "Un vecino necesita una cura. Si puedes ceder una poción, la entregaré ahora."
        menu:
            "Entregar una poción" if inventario.get("pocion", 0) > 0:
                $ inventario["pocion"] -= 1
                $ flags["prueba_luz_paso"] = 1
                $ tinte_luz += 1
                ysolda "Gracias. No le cobraré por ella."
            "Volver cuando tenga una":
                return
    elif _paso == 1:
        ysolda "Hay que limpiar y vendar a un anciano. Lleva tiempo y no tiene dinero para pagarte."
        menu:
            "Ayudar y pasar esta tanda con el herido":
                "Ayudas a Ysolda a cambiar las vendas. El anciano consigue dormir sin dolor."
                $ avanzar_bloque()
                $ flags["prueba_luz_paso"] = 2
                $ tinte_luz += 1
            "Hacerlo después":
                return
    elif _paso == 2:
        ysolda "Encontré una bolsa de monedas olvidada en un banco. Su dueño aún no ha venido. ¿Qué harías?"
        menu:
            "Guardarla en el templo y buscar a su dueño":
                p "Anotemos cuánto había y dónde apareció. Así podremos reconocer a quien la reclame."
                ysolda "Y evitar que otra persona la pierda por segunda vez."
                $ flags["prueba_luz_paso"] = 3
                $ tinte_luz += 1
            "Prefiero pensarlo":
                return
    else:
        ysolda "Nos faltan mantas. Cinco monedas bastarían para que Miranda nos preste unas."
        menu:
            "Aportar cinco monedas" if oro >= 5:
                $ oro -= 5
                $ flags["prueba_luz_paso"] = 4
                $ tinte_luz += 1
                ysolda "Has ayudado con tus recursos, tu tiempo y tus decisiones. Ya podemos hablar del Don."
            "Volver más tarde":
                return
    $ sincronizar_rutas_don()
    $ actualizar_mision("don_luz", progreso=str(tinte_luz) + "/4", objetivo="Vuelve a hablar con Ysolda para continuar la prueba o recibir el Don.")
    return

label prueba_concreta_sombra:
    $ _paso = flags.get("prueba_sombra_paso", 0)
    if _paso == 0:
        forastero "Observa esa caja bajo el banco. ¿Qué harías antes de abrirla?"
        menu:
            "Buscar quién la dejó y comprobar las marcas":
                "Encuentras el sello de Miranda. Dentro hay frascos frágiles; la caja esperaba al repartidor."
                $ flags["prueba_sombra_paso"] = 1
                $ tinte_sombra += 1
            "Dejarlo para otro momento":
                return
    elif _paso == 1:
        forastero "Dicen que un viajero robó comida. Lo único seguro es que nadie lo vio."
        menu:
            "Pedir pruebas antes de acusarlo":
                p "No voy a convertir una sospecha en una condena."
                forastero "Aceptar que no sabes también es una decisión."
                $ flags["prueba_sombra_paso"] = 2
                $ tinte_sombra += 1
            "Pensarlo después":
                return
    elif _paso == 2:
        forastero "Un muchacho te confiesa que tiene miedo de combatir. Te pide que no lo cuentes."
        menu:
            "Guardar su confianza y ayudarlo a prepararse":
                p "No usaría su miedo para humillarlo. Entrenaría con él."
                $ flags["prueba_sombra_paso"] = 3
                $ tinte_sombra += 1
            "No responder todavía":
                return
    else:
        forastero "Cierra los ojos. Escucha los pasos, el agua y las ramas. La oscuridad no borra el mundo."
        menu:
            "Dedicar una tanda a escuchar y orientarte":
                "Practicas hasta distinguir el pozo, el viento del bosque y los pasos que cruzan la plaza."
                $ avanzar_bloque()
                $ flags["prueba_sombra_paso"] = 4
                $ tinte_sombra += 1
                forastero "La Sombra no exige crueldad. Exige mirar más allá de tu primera certeza."
            "Practicar luego":
                return
    $ sincronizar_rutas_don()
    $ actualizar_mision("don_sombra", progreso=str(tinte_sombra) + "/4", objetivo="Habla con el Forastero para continuar los ejercicios o recibir el Don.")
    return

label paso_huida:
    $ _seguir_huida = False
    while not _seguir_huida:
        call screen nodo_huida
        if _return == "mochila":
            call pantalla_mochila_abrir
        else:
            $ _seguir_huida = True
    return
