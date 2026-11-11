# renpy
# BRAVIESTALE — Karmilla, Morwena y la secta

label morwena_diario_1:
    scene bg_templo_ballenar
    "Un diario antiguo habla del orfanato y de los experimentos del Forastero."
    "«Karmilla volvió a funcionar. Él dice que su cuerpo acepta la arpía mejor que el mío acepta cualquier cosa.»"
    "«No voy a seguir siendo el resultado mediocre. Voy a entender lo que él entiende.»"
    "«Cuando habla del cuerpo y del alma, parece que el resto del mundo solo estuviera jugando a adivinar.»"
    $ inventario["diario_morwena_1"] = 1
    $ flags["morwena_diario_1"] = True
    return

label morwena_diario_2:
    scene bg_templo_ballenar
    "En el cuerpo de Morwena hay un segundo diario."
    "«La esencia de grifo respondió. Esta vez los números son buenos.»"
    "«El Forastero se fue sin avisar. Debió considerar terminada la prueba.»"
    "«Yo no la considero terminada. Continuaremos la investigación.»"
    "«Necesitamos sujetos, sanadores, registros y una ruta hacia el conocimiento élfico.»"
    $ inventario["diario_morwena_2"] = 1
    $ flags["morwena_diario_2"] = True
    return

label secta_reunion:
    scene bg_templo_ballenar
    "Los fanáticos hablan de Morwena como maestra y continúan sus experimentos bajo su interpretación de las enseñanzas del Forastero."
    morwena "Esperen."
    "Morwena olfatea el aire."
    morwena "Karmilla. Ese olor estuvo con mi hermana. Síganlos."
    $ flags["secta_sigue_grupo"] = True
    $ flags["secta_conocida"] = True
    return

label karmilla_pelea:
    $ qsave_prejefe("Karmilla — primer encuentro")
    scene bg_bosque_gris
    "Karmilla conserva forma de anciana, pero de su espalda brotan alas oscuras."
    $ _k = crear_enemigo("Karmilla", 1100, 120, 30, 24, 66, "sombra", "corte", True, "karmilla1")
    $ _k.ai_profile = "karmilla"
    call iniciar_batalla([_k], "bg_bosque_gris")
    if _return:
        karmilla "No... todavía no."
        "Karmilla escapa."
        $ flags["karmilla_primer_encuentro"] = True
    return

label karmilla_muerte:
    scene bg_plaza_aldenbrock
    "La arpía pierde plumas. Su cuerpo rejuvenecido vuelve a envejecer en segundos."
    "Los ojos amarillos recuperan su color humano."
    karmilla "Perdón... yo intenté que fueran solo animales."
    karmilla "Mi cuerpo rechaza lo que él puso dentro. Comer lo estabilizaba... después de tanto tiempo sin su extracto... perdí el juicio."
    karmilla "Los caballeros... fui yo."
    karmilla "El mismo que maldijo su aldea hizo esto conmigo hace mucho tiempo."
    karmilla "Morwena..."
    "Karmilla muere como una anciana."
    $ flags["karmilla_muerta"] = True
    return

label karmilla_forma_final:
    $ qsave_prejefe("Karmilla — Arpía")
    scene bg_plaza_aldenbrock
    "La mujer que aparece lleva la ropa de Karmilla, pero parece décadas más joven. Tiene sangre en la boca."
    mira "...Karmilla."
    "Ya casi no usa magia. Se mueve como un depredador: ataques veloces, golpes débiles intercalados con críticos brutales."
    $ _kf = crear_enemigo("Karmilla Arpía", 1900, 30, 52, 30, 85, "sombra", "corte", True, "karmilla1")
    $ _kf.ai_profile = "karmilla"
    call iniciar_batalla([_kf], "bg_plaza_aldenbrock")
    if _return:
        call karmilla_muerte
    return

label morwena_captura_party:
    "Los fanáticos cierran el paso. El protagonista consigue escapar, pero los dos compañeros activos son capturados."
    $ flags["morwena_companeros_capturados"] = True
    $ flags["companeros_capturados"] = list(party_activa[:2])
    "[player_name!q] debe regresar con otros dos compañeros para organizar el rescate."
    return

label morwena_pelea:
    $ qsave_prejefe("Morwena")
    scene bg_templo_ballenar
    morwena "Karmilla llamó monstruo a lo que no quiso terminar de comprender."
    "Morwena acomoda un instrumento sobre la mesa antes de mirarlos."
    morwena "El Forastero terminó su prueba y se marchó. El conocimiento no recibió la orden de marcharse con él."
    $ _m = crear_enemigo("Morwena — Grifo", 2500, 220, 50, 42, 72, "aire", "corte", True, "morwena1")
    $ _m.mag = 78
    $ _m.mdef = 64
    $ _m.ai_profile = "morwena"
    call iniciar_batalla([_m], "bg_templo_ballenar")
    if _return:
        $ flags["morwena_derrotada"] = True
        $ flags["morwena_muerta"] = True
        call morwena_diario_2
        "El grupo libera a los sanadores secuestrados y a sus compañeros capturados."
        $ flags["sanadores_liberados"] = True
        $ flags["morwena_companeros_capturados"] = False
    return
