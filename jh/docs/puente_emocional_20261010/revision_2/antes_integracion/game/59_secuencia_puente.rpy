# Una ilustración por momento, con las voces y la caja de diálogo habituales.
# Los personajes ya están pintados en estas escenas: no añadir retratos encima.
image puente previa = Transform("images/escenas/puente/puente-previa-v1.png", xysize=(1280,720))
image puente hacha = Transform("images/escenas/puente/puente-0_hacha-v1.png", xysize=(1280,720))
image puente arbol = Transform("images/escenas/puente/puente-1_arbol-v2.png", xysize=(1280,720))
image puente recupera = Transform("images/escenas/puente/puente-1_5_recupera-v1.png", xysize=(1280,720))
image puente persecucion = Transform("images/escenas/puente/puente-2_persecucion-v1.png", xysize=(1280,720))
image puente golpe = Transform("images/escenas/puente/puente-3_golpe-v1.png", xysize=(1280,720))
image puente caida = Transform("images/escenas/puente/puente-4_caida-v1.png", xysize=(1280,720))
image puente manos = Transform("images/escenas/puente/puente-4_5_manos-v1.png", xysize=(1280,720))
image puente duelo = Transform("images/escenas/puente/puente-5_duelo-v1.png", xysize=(1280,720))

label secuencia_puente_ilustrada:
    $ dialogo_ilustrado = True
    $ limpiar_reparto()
    $ audio_puente_cambiar("distraccion")
    scene puente previa
    with Dissolve(.35)
    "El troll se desploma, pero sus dedos ya vuelven a aferrarse a la tierra. Se oyen gruñidos entre los árboles."
    mira "¡Esa bestia no se muere!"
    "Dorian mira el puente. Después, a los dos. Aprieta el mango del hacha."
    dorian "Tengo un plan. [player_name!q], agarra a Mira y crucen el puente. No se detengan."

    scene puente hacha
    with Dissolve(.20)
    "Dorian lanza el hacha. La hoja se clava en la frente del troll; la criatura vuelve la cabeza hacia él."
    dorian "¡Ahora!"

    scene puente arbol
    with Dissolve(.20)
    "El troll embiste. Dorian se aparta en el último instante y la criatura choca contra el tronco."
    "El árbol cruje. Durante un segundo, el troll deja de moverse."

    scene puente recupera
    with Dissolve(.25)
    "Dorian sujeta el mango con ambas manos y arranca el hacha. Mira hacia el puente. Sus amigos ya están corriendo."

    scene puente persecucion
    with Dissolve(.20)
    "Corre tras ellos. A su espalda, la criatura se incorpora; el golpe no la ha detenido."
    "[player_name!q] va delante. Mira lo sigue, volviendo la cabeza a cada paso. Dorian se acerca. El troll también."

    scene puente golpe
    with Dissolve(.25)
    "[player_name!q] llega al extremo del puente. Mira está a unos pasos; Dorian aún no ha llegado a la mitad."
    "El troll planta los pies y alza su maza por encima de la cabeza."
    mira "¡Dorian, corre!"

    $ audio_puente_cambiar("caida")
    scene puente caida
    with Dissolve(.12)
    "El golpe sacude la piedra. El arco cede bajo Dorian y el troll: los dos caen entre los fragmentos del puente."

    $ audio_puente_cambiar("duelo")
    scene puente manos
    with Dissolve(.20)
    mira "¡DORIAN! ¡AGÁRRATE!"
    "Mira se lanza hacia su mano. [player_name!q] la sujeta antes de que el borde se desmorone bajo ella."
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
