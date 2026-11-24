# Una ilustración por momento, con las voces y la caja de diálogo habituales.
# Los personajes ya están pintados en estas escenas: no añadir retratos encima.
image puente previa = Transform("images/escenas/puente/puente-previa-v2.webp", xysize=(1280,720))
image puente hacha = Transform("images/escenas/puente/puente-0_hacha-v2.webp", xysize=(1280,720))
image puente arbol = Transform("images/escenas/puente/puente-1_arbol-v3.webp", xysize=(1280,720))
# Conservado para guardadas anteriores; el nuevo recorrido omite esta escena.
image puente recupera = Transform("images/escenas/puente/puente-1_5_recupera-v1.webp", xysize=(1280,720))
image puente persecucion = Transform("images/escenas/puente/puente-2_persecucion-v2.webp", xysize=(1280,720))
image puente golpe = Transform("images/escenas/puente/puente-3_golpe-v2.webp", xysize=(1280,720))
image puente caida = Transform("images/escenas/puente/puente-4_caida-v2.webp", xysize=(1280,720))
image puente manos = Transform("images/escenas/puente/puente-4_5_manos-v2.webp", xysize=(1280,720))
image puente duelo = Transform("images/escenas/puente/puente-5_duelo-v2.webp", xysize=(1280,720))

label secuencia_puente_ilustrada:
    $ dialogo_ilustrado = True
    $ limpiar_reparto()
    $ audio_puente_cambiar("distraccion")
    scene puente previa
    with Dissolve(.35)
    "El troll vuelve a incorporarse frente a la entrada del puente. Entre los árboles se oyen más gruñidos."
    mira "¡Esa bestia no se muere!"
    "Dorian mira el puente. Después, a los dos. Aprieta el mango del hacha."
    dorian "Tengo una idea. Voy a apartarlo del camino. En cuanto se mueva, crucen el puente."
    p "¿Y tú?"
    dorian "Voy detrás. No se paren a esperarme."

    scene puente hacha
    with Dissolve(.20)
    "Dorian lanza el hacha. La hoja golpea la frente del troll y rebota: su piel es demasiado dura."
    dorian "¿Eso es todo? ¡Aquí estoy!"
    "La criatura fija los ojos en él. Dorian abre los brazos y sonríe, pero no aparta la mirada de sus colmillos."

    scene puente arbol
    with Dissolve(.20)
    "El troll abandona la entrada y embiste. Dorian se aparta en el último instante; la criatura choca de cabeza contra un árbol."
    "El árbol cruje. Durante un segundo, el troll deja de moverse."
    dorian "¡Ahora, crucen!"
    "Dorian se acerca un paso para comprobar si sigue vivo. Los dedos del troll se mueven; su cuerpo empieza a enderezarse."

    scene puente persecucion
    with Dissolve(.20)
    "Dorian abandona el hacha y corre tras ellos. El troll se lanza detrás, sacudiéndose las astillas de la cabeza."
    "Los tres cruzan sobre la piedra del puente. [player_name!q] va delante; Mira lo sigue. Dorian llega al tablero con la criatura pisándole los talones."

    scene puente golpe
    with Dissolve(.25)
    "[player_name!q] llega al extremo del puente. Mira está a unos pasos; Dorian aún no ha llegado a la mitad."
    "El troll planta los pies y alza su maza por encima de la cabeza."
    mira "¡Dorian, corre!"

    $ audio_puente_cambiar("caida")
    scene puente caida
    with Dissolve(.12)
    "La maza golpea la piedra. El tablero se abre bajo Dorian y el troll: los dos caen entre los fragmentos del puente."

    $ audio_puente_cambiar("duelo")
    scene puente manos
    with Dissolve(.20)
    mira "¡DORIAN! ¡AGÁRRATE!"
    "Mira se inclina sobre el borde roto y estira el brazo. [player_name!q] la sujeta con las dos manos: otra piedra se desprende bajo ella."
    p "¡Mira, cuidado!"
    "No alcanza sus dedos. Dorian desaparece entre el polvo y la niebla del barranco."

    scene puente duelo
    with Dissolve(.50)
    mira "Podemos bajar. Tiene que haber un camino."
    p "Mira..."
    "Mira no aparta la mirada del barranco. [player_name!q] intenta hablar, pero tampoco encuentra las palabras."
    "Unas ramas se mueven. Entre los árboles del Bosque Gris aparecen siluetas; unos ojos los siguen desde la niebla."
    p "Vienen más. Tenemos que irnos."
    "Mira no responde. Le tiembla la mano cuando por fin aprieta la suya."
    $ audio_puente_cambiar("huida")
    $ dialogo_ilustrado = False
    return
