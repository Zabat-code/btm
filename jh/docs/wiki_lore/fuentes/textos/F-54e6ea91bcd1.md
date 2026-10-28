# Fuente F-54e6ea91bcd1

[Registro de fuentes](../README.md)

**Clasificación:** JH: documentado, no ratificado automáticamente.

**Ruta principal:** `/home/gerardo/Desktop/btm/jh/game/38_bardo_memoria.rpy`

**SHA-256 del contenido original:** `54e6ea91bcd1bfddaaeb18445e93fa128e6aff9cf84601d9426a270b94a614f7`

**Copias idénticas localizadas:**

- `/home/gerardo/Desktop/btm/jh/game/38_bardo_memoria.rpy`

## Texto conservado

```text
# Un acompañante civil: no ocupa puestos de combate ni reemplaza compañeros.
default bardo_estado = "sin_ayuda"
default bardo_pistas = []
default bardo_lugares_comentados = []
default bardo_fecha_concierto = None
default bardo_concierto_realizado = False
default bardo_pieza = None

define bardo_desmemoriado = Character("[nombre_bardo_memoria()]", color="#d9bf8d")
define marido_bardo = Character("Berto", color="#b8c5ce")
image bardo_desmemoriado1 = "images/sprites/miro1.png"
image marido_bardo1 = "images/sprites/marek1.png"

init 120 python:
    PISTAS_BARDO = ("templo", "taberna", "biblioteca", "monasterio")
    LUGARES_BARDO = ("avenida_principal", "ciudadela_plaza", "taberna_marta", "templo_refugio", "biblioteca", "monasterio_eruditos", "muelle_ciudadela", "distrito_artesanal", "botica_old_nessa", "gremio", "muralla", "entrada_coliseo", "coliseo", "barrio_refugiados")
    HORARIOS.update({"bardo_desmemoriado":["mañana", "tarde", "noche"], "marido_bardo":["mañana", "tarde", "noche"]})
    NODOS_POR_NPC.update({"bardo_desmemoriado":"avenida_principal", "marido_bardo":"muelle_ciudadela"})

    def nombre_bardo_memoria():
        return "Leandro" if "biblioteca" in store.bardo_pistas else "Bardo sin nombre"

    def bardo_listo_muelle():
        return store.bardo_estado == "investigando" and all(p in store.bardo_pistas for p in PISTAS_BARDO)

    _visible_antes_bardo = npc_visible
    def npc_visible(pid):
        if pid == "marido_bardo":
            return bardo_listo_muelle()
        return _visible_antes_bardo(pid)

    _ubicacion_antes_bardo = nodo_de_npc
    def nodo_de_npc(pid):
        if pid == "bardo_desmemoriado":
            if store.bardo_estado == "establecido":
                return "monasterio_eruditos"
            if store.bardo_estado == "investigando" and store.current_node in LUGARES_BARDO:
                return store.current_node
            return "avenida_principal"
        return _ubicacion_antes_bardo(pid)

    _npcs_antes_bardo = npcs_visibles_nodo
    def npcs_visibles_nodo(nodo):
        presentes = _npcs_antes_bardo(nodo)
        prioritarios = [p for p in ("marido_bardo", "bardo_desmemoriado") if npc_visible(p) and nodo_de_npc(p) == nodo]
        # La entrada ya tiene cuatro actores necesarios durante la otra
        # escolta. Leandro acompaña fuera de los botones y no oculta a Ren.
        if nodo == "entrada_coliseo" and npc_visible("viajera_coliseo"):
            prioritarios = [p for p in prioritarios if p != "bardo_desmemoriado"]
            presentes = [p for p in presentes if p != "bardo_desmemoriado"]
        return (prioritarios + [p for p in presentes if p not in prioritarios])[:4]

    _acceso_antes_bardo = nodo_destino_disponible
    def nodo_destino_disponible(origen, destino):
        # Pase de visitante por su contrato musical; no completa el arco Theron.
        if origen == "biblioteca" and destino == "monasterio_eruditos" and "biblioteca" in store.bardo_pistas:
            return True
        return _acceso_antes_bardo(origen, destino)

    def aceptar_ayuda_bardo():
        if store.bardo_estado != "sin_ayuda":
            return False
        store.bardo_estado = "investigando"
        store.bardo_fecha_concierto = store.dia + 2
        iniciar_mision("memoria_bardo", "Una canción sin nombre", "Un bardo recibió un golpe en una pelea de taberna. No recuerda quién es y pide recorrer Ciudadela acompañado.", "Visita el templo y consulta a Marta y Lyanwe. Busca lugares y personas que lo reconozcan.", "0/4 pistas")
        return True

    def registrar_pista_bardo(pista):
        if store.bardo_estado != "investigando" or pista not in PISTAS_BARDO or pista in store.bardo_pistas:
            return False
        store.bardo_pistas.append(pista)
        objetivo = "Habla con Berto en el muelle: Marta lo señaló como el marido que estuvo en la pelea." if bardo_listo_muelle() else "Recorre templo, taberna, biblioteca y monasterio. Marta, Lyanwe y Occam pueden reconocer al bardo."
        actualizar_mision("memoria_bardo", objetivo=objetivo, progreso="%d/4 pistas" % len(store.bardo_pistas))
        return True

    def terminar_mision_bardo():
        if not bardo_listo_muelle() or not store.flags.get("bardo_marido_derrotado"):
            return False
        store.bardo_estado = "establecido"
        if store.dia > store.bardo_fecha_concierto:
            store.bardo_fecha_concierto = store.dia + 1
        completar_mision("memoria_bardo", "Leandro conoce su nombre, su origen y la causa del golpe. Volvió al monasterio para ensayar con la partitura de su contrato.")
        registrar_recompensa("Una canción sin nombre", experiencia=120, diario="Leandro, bardo de Lumensia, se instaló en el monasterio. Puedo visitarlo, pedirle música y asistir a su presentación.")
        return True

    def elegir_pieza_bardo():
        if store.bardo_pieza:
            return store.bardo_pieza
        candidatas = ["elyra_old_home", "loss_farewell", "bram_memory"]
        candidatas += [k for k in AUDIO_MUSIC if k not in candidatas and k not in ("main", "forest", "battle", "battle_hunt", "victory", "defeat", "rest") and not k.startswith("gift_")]
        store.bardo_pieza = next((k for k in candidatas if AUDIO_MUSIC[k] not in store.audio_pistas_escuchadas), "elyra_old_home")
        return store.bardo_pieza

    def recital_bardo_tick():
        if renpy.music.get_playing(channel="music") is None:
            renpy.end_interaction(True)

label dialogo_bardo_leandro:
    if bardo_estado == "sin_ayuda":
        bardo_desmemoriado "¿Nos conocemos? No es una frase para acercarme. Aunque, si funciona, me gustaría conservarla."
        bardo_desmemoriado "Desperté tras una pelea de taberna. Me dieron en la cabeza. Tengo este estuche, sé afinar, pero no puedo decirte ni cómo me llamo."
        bardo_desmemoriado "¿Me acompañas por la ciudad? Quizá una calle, una voz o una canción me diga algo. Solo no sé por dónde empezar."
        menu:
            "Ayudarlo a recorrer Ciudadela":
                $ aceptar_ayuda_bardo()
                bardo_desmemoriado "Templo, taberna, biblioteca... y alguien que sepa quién me pegó. Prometo no cantar mientras caminamos. Salvo que lo pidan con mucho entusiasmo."
            "Ahora no puedo":
                bardo_desmemoriado "Me quedaré en esta avenida. Tiene una fuente desafinada, pero al menos puedo reconocerla."
        return
    if bardo_estado == "investigando":
        call comentario_bardo_lugar
        if bardo_listo_muelle():
            bardo_desmemoriado "Lumensia, Leandro, un concierto... Me falta el hombre del muelle. Prefiero preguntar que seguir inventando versiones de mí mismo."
        else:
            bardo_desmemoriado "Marta atiende la taberna. Lyanwe conserva registros de visitantes. Y la música del templo me resulta conocida. ¿Probamos por ahí?"
        return
    bardo_desmemoriado "Leandro. Ahora puedo presentarme sin adivinar. Estoy ensayando aquí; las partituras recuerdan más que yo."
    menu:
        "¿Podrías tocar algo para nosotros?":
            call recital_leandro
        "Asistir a la presentación" if dia >= bardo_fecha_concierto and not bardo_concierto_realizado:
            call concierto_leandro
        "¿Cuándo es la presentación?" if not bardo_concierto_realizado:
            bardo_desmemoriado "El día [bardo_fecha_concierto]. Cuando llegasteis me faltaban dos días. Occam conservó la partitura que había prometido tocar."
        "¿Recuperaste todos tus recuerdos?":
            bardo_desmemoriado "No. Sé lo que pasó porque me lo contaron. A veces una melodía me devuelve un puerto, pero no puedo forzarla. Prefiero construir días nuevos."
        "¿Vas a seguir haciendo cumplidos a todas?":
            bardo_desmemoriado "Estoy aprendiendo a distinguir un aplauso de un permiso. Y a retirarme cuando alguien dice que no. Me habría ahorrado bastantes disgustos."
        "Nos vemos":
            pass
    return

label comentario_bardo_lugar:
    if bardo_estado != "investigando" or current_node not in LUGARES_BARDO or current_node in bardo_lugares_comentados:
        return
    $ bardo_lugares_comentados.append(current_node)
    if current_node == "templo_refugio":
        bardo_desmemoriado "Esa cadencia... En Lumensia también se alarga la última nota. Recuerdo un coro junto al agua y las campanas respondiendo. Yo... yo vengo de allí."
        $ registrar_pista_bardo("templo")
        if "elyra" in party_activa:
            elyra "Sí. La reconocerías aunque alguien cambiara las palabras. Por fin dijiste algo que no era un cumplido."
        elif "mira" in party_activa:
            mira "Anotemos eso. Un recuerdo pequeño sigue siendo un recuerdo."
    elif current_node == "taberna_marta":
        bardo_desmemoriado "Qué acústica terrible. Las jarras tienen mejor resonancia que las paredes."
        if "dorian" in party_activa:
            dorian "Tu cabeza quizá tenga alguna opinión sobre las jarras. Mejor preguntarle a Marta."
    elif current_node == "biblioteca":
        bardo_desmemoriado "Señora bibliotecaria, si todos los libros tuvieran su mirada, nadie los devolvería tarde."
        lyanwe "Entonces empieza por devolver el silencio. Y no apoyes el estuche sobre las fichas."
        if "wren" in party_activa:
            wren "Perdió el nombre. La costumbre de molestar vino intacta."
    elif current_node == "monasterio_eruditos":
        bardo_desmemoriado "Ese corredor devuelve el sonido medio latido tarde. Habría que mover los bancos. Y las estatuas. Sobre todo las estatuas."
        if "theron" in party_activa:
            theron "Consultemos el contrato antes de que intentes reorganizar la arquitectura."
    elif current_node == "ciudadela_plaza":
        bardo_desmemoriado "Una plaza magnífica, aunque esa fuente insiste en tocar fuera de tiempo."
        if "dorian" in party_activa:
            dorian "La fuente lleva aquí más tiempo que nosotros. Dale una oportunidad."
    elif current_node == "botica_old_nessa":
        bardo_desmemoriado "Qué ojos tan luminosos tiene, señora. Hasta estos frascos parecen más alegres."
        old_nessa "Mis ojos saben leer etiquetas. Los tuyos deberían aprender antes de beber algo."
        if "mira" in party_activa:
            mira "Puedes no acordarte de quién eres y aun así elegir cuándo callarte."
    elif current_node == "muralla":
        bardo_desmemoriado "Una vista preciosa. La señorita de la muralla y yo compartiríamos una balada espléndida."
        if "sable" in party_activa:
            sable "Compartí primero el camino y deja de detenernos por cada persona que respira."
    elif current_node == "muelle_ciudadela":
        bardo_desmemoriado "Vine en barco para aprender canciones nuevas. Recuerdo buscar una melodía que no conociera nadie en casa. Los barcos, sí. El motivo de la pelea, todavía no."
    return

label pista_bardo_npc(npc):
    if bardo_estado != "investigando":
        return
    $ _pista_del_bardo = {"marta":"taberna", "lyanwe":"biblioteca", "occam":"monasterio"}.get(npc)
    if _pista_del_bardo in bardo_pistas:
        return
    menu:
        "Preguntar si reconoce al bardo que nos acompaña":
            if npc == "marta":
                marta "Estuvo aquí. Decía que venía en barco desde lejos a aprender canciones. Luego dedicó seis versos seguidos a una mujer casada."
                marta "Ella le dijo que no. Él insistió. Su marido, Berto, estaba en la mesa de atrás. Después del ruido encontramos al bardo en el suelo."
                marta "Berto trabaja en el muelle. Que cuente su parte; yo estaba detrás de la barra cuando empezó todo."
                bardo_desmemoriado "Me gustaría haber sido menos insistente. Incluso antes de saber el final."
                $ registrar_pista_bardo("taberna")
            elif npc == "lyanwe":
                lyanwe "Tengo una copia del programa del monasterio. Leandro de Lumensia, visitante llegado por barco. La firma coincide con las letras del estuche."
                bardo_desmemoriado "Leandro. Me suena a alguien que entra esperando aplausos."
                lyanwe "También a alguien que firmó un compromiso. Lleva este pase de visitante y consulta a Occam; conserva el original."
                $ registrar_pista_bardo("biblioteca")
            elif npc == "occam":
                if dia > bardo_fecha_concierto:
                    occam "¡Leandro! Te estábamos buscando. Firmaste para tocar una sinfonía el día [bardo_fecha_concierto]. Dejaste dos días para prepararla y después desapareciste."
                    occam "La sala sigue disponible. Si necesitas más tiempo, podemos cambiar la fecha."
                else:
                    occam "¡Leandro! Te estábamos buscando. Firmaste para tocar una sinfonía aquí el día [bardo_fecha_concierto]. Dijiste que necesitabas dos días de preparación."
                bardo_desmemoriado "No recuerdo ni qué iba a tocar. ¿Firmé algo razonablemente fácil?"
                occam "Firmaste una pieza de Lumensia. Conservamos tu partitura en el archivo. Primero aclararemos qué te ocurrió; después decidiremos si hace falta aplazar la presentación."
                $ registrar_pista_bardo("monasterio")
            if bardo_listo_muelle():
                "Ya conocen su origen, su nombre, el contrato y el lugar de la pelea. Falta hablar con Berto en el muelle."
        "Hablar de otro asunto":
            pass
    return

label enfrentamiento_marido_bardo:
    if not bardo_listo_muelle():
        return
    marido_bardo "¿Otra vez tú? ¿También vas a cantar bajo la ventana de mi mujer?"
    bardo_desmemoriado "No recuerdo esa noche. Quiero saber qué pasó, no volver a molestarla."
    marido_bardo "Vienes con gente armada y pretendes que me crea una excusa."
    "Berto se acerca con los puños cerrados. El grupo se interpone antes de que alcance a Leandro."
    menu:
        "Detener a Berto sin matarlo":
            $ _berto = crear_enemigo("Berto", 420, 0, 45, 24, 22, "tierra", "manolimpia", False, "images/sprites/marek1.png")
            $ _berto.sin_recompensa = True
            call iniciar_batalla([_berto], "bg_muelle_ballenar", True)
            if not _return:
                "El grupo se retira. Leandro sigue necesitando una respuesta; pueden volver al muelle cuando estén preparados."
                return
        "Volver más tarde":
            return
    marido_bardo "Basta. No voy a seguir. Sí, fui yo. Le di con una botella."
    marido_bardo "Mi mujer había dicho que no quería sus canciones ni sus manos en la mesa. Él siguió intentando enamorarla. Me enfurecí y lo golpeé."
    marido_bardo "Cuando lo vi sin responder, me asusté. Eso no arregla lo que hice. Nunca debí llegar a ese punto."
    bardo_desmemoriado "No puedo recordar esa vergüenza, pero sí hacerme cargo. No volveré a buscarla. Si acepta una disculpa, será sin versos y sin pedirle nada."
    if "mira" in party_activa:
        mira "Bien. Y la botella tampoco fue una respuesta. Que esto termine hablando."
    elif "dorian" in party_activa:
        dorian "Uno aprende a aceptar un no. El otro, a soltar la botella. Ninguno necesita otra pelea para entenderlo."
    $ flags["bardo_marido_derrotado"] = True
    $ terminar_mision_bardo()
    bardo_desmemoriado "Voy al monasterio. Hay una partitura esperándome. Gracias por ayudarme a encontrar mi nombre, aunque no todas las noticias hayan sido agradables."
    return

screen recital_bardo(titulo="Una melodía de Lumensia"):
    modal True
    zorder 100
    frame:
        xalign .5 yalign .88 xsize 520 padding (20,16)
        background Solid("#241e27ee")
        vbox:
            spacing 10
            text titulo size 24 color "#e4cea3" xalign .5
            text "Leandro toca. Puedes quedarte a escuchar." size 17 xalign .5
            textbutton "Terminar de escuchar" xalign .5 action Return(True)
    timer .5 repeat True action Function(recital_bardo_tick)

label recital_leandro:
    if bardo_estado != "establecido":
        return
    $ _tema_leandro = elegir_pieza_bardo()
    bardo_desmemoriado "Las manos recuerdan este comienzo. Dejemos que terminen antes de exigirles una historia."
    $ audio_scene_start(_tema_leandro)
    $ _audio_play("music", AUDIO_MUSIC[_tema_leandro], False, 0., .25, .50)
    call screen recital_bardo
    $ audio_scene_end()
    return

label concierto_leandro:
    if bardo_estado != "establecido" or dia < bardo_fecha_concierto or bardo_concierto_realizado:
        return
    "Los músicos del monasterio distribuyen la partitura de Leandro. Él levanta la mano para dar la entrada; esta vez espera a que todos estén listos."
    call recital_leandro
    $ bardo_concierto_realizado = True
    bardo_desmemoriado "Me faltan recuerdos, pero hoy no me faltó una canción. Ni alguien que se quedara a escuchar."
    $ agregar_diario("Asistí a la presentación de Leandro en el monasterio. Está construyendo una vida nueva entre las canciones que aprende y las que todavía recuerda.")
    return

```
