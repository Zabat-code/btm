# renpy
# BRAVIESTALE — Arco de Wren (20 años, descendiente de enanos)

label wren_etapa1:
    scene bg_gremio_aventureros
    show wren neutral at sprite_dialogo
    wren "¿Cuánto paga? ¿A qué hora salimos?"
    p "Hola también."
    "Wren parpadea, como si acabara de recordar que las conversaciones suelen empezar por ahí."
    wren "Hola. ¿Cuánto paga?"
    "Wren guarda sus herramientas sin explicar qué hará después del trabajo."
    $ arc_stage["wren"] = max(arc_stage.get("wren", 0), 1)
    return

label wren_etapa2:
    $ audio_scene_start("wren_treatment")
    scene bg_caleta_rovena
    show wren neutral at sprite_dialogo
    "En casa se entiende el dinero: medicinas, comida, libros, ingredientes y cuentas."
    ralf "Ella trabaja en el gremio, hace pociones, estudia y luego viene a vigilar que yo siga respirando."
    wren "Qué exagerado."
    ralf "Dormiste sentada ayer."
    wren "Solo estaba descansando los ojos."
    ralf "Con una cuchara en la mano. Te guardé la cena."
    "Ralf acerca un cuaderno. Entre las cuentas ha dibujado un pez con una boca desproporcionada."
    ralf "Ese es el que voy a pescar. Todavía no lo sabe."
    wren "Ese pez pesa más que tú."
    ralf "Por eso quería pedirte ayuda, no permiso para imaginarlo."
    "Wren mira el dibujo antes de buscar otra vez los frascos. Esta vez se sienta para terminar la cena."
    wren "Bueno. Enséñame dónde piensas encontrarlo."
    $ flags["ralf_proyecto_pesca"] = True
    $ arc_stage["wren"] = max(arc_stage.get("wren", 0), 2)
    $ audio_scene_end()
    return

label wren_etapa3:
    $ audio_scene_start("wren_treatment")
    scene bg_caleta_rovena
    show wren neutral at sprite_dialogo
    ralf "Quiero ir a la feria. Y pescar. Y cazar. Quiero hacer cosas normales."
    wren "Puedes hacer cosas normales dentro de la casa."
    ralf "No puedo pasar la vida vivo solo para que tú no tengas miedo."
    "Wren abre la boca para discutir. No encuentra una respuesta que no haya usado ya cien veces y vuelve a cerrarla."
    wren "Si te cansas, volvemos."
    ralf "Si me canso, te lo digo. Pero no me preguntes en cada esquina."
    wren "Dos esquinas."
    ralf "Wren."
    "Ella deja la bolsa de medicinas junto a la puerta y le acerca su abrigo. No intenta ponérselo por él."
    wren "Está bien. ¿Feria o muelle?"
    ralf "Muelle. Quiero elegir yo el sitio."
    "Pasan un rato junto al agua. Ralf dirige dónde sentarse; Wren aguanta dos veces las ganas de preguntarle si está cansado."
    ralf "Puedes mirar el agua también. No me voy a evaporar."
    wren "¿Y si quiero mirar a mi hermano?"
    ralf "Entonces míralo. Pero trae pan la próxima vez."
    wren "¿Para los peces?"
    ralf "Para mí."
    $ flags["ralf_salida_elegida"] = True
    $ arc_stage["wren"] = max(arc_stage.get("wren", 0), 3)
    $ audio_scene_end()
    return

label wren_etapa4:
    if flags.get("arco_wren_completado") or not campana_disponible("wren") or not campana_vivo("ralf"):
        return
    $ audio_scene_start("loss_farewell")
    scene bg_caleta_rovena
    show wren neutral at sprite_dialogo
    "Ralf ha dejado el cuaderno junto a la cama. Le cuesta mantener los ojos abiertos."
    ralf "Hoy no quiero salir. Quiero descansar."
    "Wren toma el frasco y se detiene cuando él apoya una mano sobre la suya."
    ralf "No estoy enfadado contigo. Me gustó ir al muelle."
    wren "A mí también."
    ralf "Quédate aquí. Sin hacer nada un rato."
    "Wren deja el frasco y se sienta a su lado. Cuando la respiración de Ralf se apaga, todavía le sostiene la mano."
    if flags.get("ralf_collar_bendecido") and not flags.get("ralf_bendicion_consumida"):
        "El collar de Ralf emite la misma luz que recibió bajo el altar de Extenia. El de Wren responde."
        "Ella reconoce una presencia familiar. La bendición sostiene por un instante el vínculo de los colgantes."
        wren "Si todavía quieres volver, estoy aquí."
        "Wren pronuncia Fénix. El vínculo no arrastra el alma de Ralf: sostiene una puerta mientras él decide cruzarla."
        "La luz atraviesa las cuentas del collar; el pecho de Ralf vuelve a moverse."
        "Los colgantes se quiebran. La luz se retira con las presencias que los acompañaban."
        ralf "Vi a mamá. Y a papá."
        wren "¿Los dos?"
        ralf "Se alegraron de verme. Papá dijo que todavía me quedaban muchas cosas por hacer."
        ralf "Yo quería quedarme descansando. Mamá me preguntó si eso era todo lo que quería."
        "Ralf busca el cuaderno con la mirada. Wren lo coloca donde pueda alcanzarlo."
        ralf "También quiero vivir. Pescar ese pez ridículo. Volver a la feria."
        ralf "Y estar contigo. Pero no solo para que tú estés bien."
        wren "No tienes que cuidarme tú solo."
        "Wren le acaricia el pelo. Ralf cierra los ojos un momento; cuando vuelve a abrirlos, la luz ya no está."
        ralf "Entonces hoy me dejas dormir. Mañana discutimos lo del pez."
        wren "Mañana."
        $ flags["ralf_bendicion_consumida"] = True
        $ flags["ralf_vivo"] = True
        $ flags["ralf_destino_arco"] = "vida"
        $ agregar_diario("La bendición recibida antes de la despedida permitió que Wren devolviera a Ralf con Fénix. Él vio a sus padres y quiso vivir por sus propios deseos. Los colgantes se rompieron; el don no puede repetirse.")
    else:
        "Wren espera una respuesta del collar. No llega. Acerca la frente a la mano de Ralf y permanece allí."
        wren "Puedes descansar."
        "La casa queda en silencio. Wren no recoge todavía los frascos ni el cuaderno."
        $ flags["ralf_vivo"] = False
        $ flags["ralf_destino_arco"] = "descanso"
        $ campana_estado_personaje("ralf", "muerto", "Despedida en Rovena", "rov_casa_wren")
        $ agregar_diario("Ralf pidió descansar. Wren estuvo con él hasta su despedida; no hubo una bendición preparada en su collar. Su muerte no borra la vida que eligió compartir.")
    $ flags["arco_wren_completado"] = True
    $ arc_stage["wren"] = 4
    $ modificar_afinidad("wren", 20)
    $ audio_scene_end()
    return

label wren_romance:
    if afinidad.get("wren", 0) < 80 or romance_state.get("wren") == "pareja":
        return
    $ audio_scene_start("romance_quiet")
    scene bg_caleta_rovena
    show wren neutral at sprite_dialogo
    wren "No sé hacer esto a medias. Si entro, entro de verdad."
    menu:
        "Quiero lo mismo":
            $ iniciar_romance("wren")
            wren "Bien. Entonces... quédate un rato."
        "No puedo prometerte eso":
            wren "Entonces mejor no empezamos."
    $ audio_scene_end()
    return

label wren_infidelidad:
    if romance_state.get("wren") != "pareja":
        return
    wren "Te dije que no sé hacer esto a medias."
    $ heartbroken["wren"] = True
    $ romance_state["wren"] = "roto"
    return
