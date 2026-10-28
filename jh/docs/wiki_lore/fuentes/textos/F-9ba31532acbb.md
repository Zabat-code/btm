# Fuente F-9ba31532acbb

[Registro de fuentes](../README.md)

**Clasificación:** JH: documentado, no ratificado automáticamente.

**Ruta principal:** `/home/gerardo/Desktop/btm/jh/game/57_eventos_secundarios_v2.rpy`

**SHA-256 del contenido original:** `9ba31532acbb57c4fc195a163fd5affbf9f3fb6ca5e4c987a9bf1c44f054c960`

**Copias idénticas localizadas:**

- `/home/gerardo/Desktop/btm/jh/game/57_eventos_secundarios_v2.rpy`

## Texto conservado

```text
# renpy
# BRAVIESTALE — secundarios y eventos narrativos v2

default perrin_lia_encuentros = 0
default perrin_lia_separados = False
default kael_liderazgo = 0

label ysolde_mision_pociones:
    if flags.get("ysolda_pociones_refugiados"):
        ysolda "Las cinco pociones llegaron a quienes las necesitaban. Gracias."
        return
    $ aceptar_pociones_ysolda()
    ysolda "Necesito pociones para varios heridos. No para mí."
    if inventario.get("pocion", 0) >= 5:
        $ inventario["pocion"] -= 5
        ysolda "Gracias. Esto nos compra un poco de tiempo."
        $ flags["ysolda_pociones_refugiados"] = True
        $ completar_mision("ysolda_suministros", "Entregamos a Ysolda las cinco pociones para los refugiados heridos.")
    else:
        ysolda "Cinco deberían bastar. Vuelve cuando las tengas."
    return

label ysolda_mision_libros_cueva:
    if flags.get("ysolda_libros_recuperados", False):
        ysolda "Gracias por recuperar mis libros. Hay nombres ahí que no quiero que se pierdan."
        return
    if flags.get("ysolda_libros_en_mochila", False):
        ysolda "Sí, son estos. El barro se puede limpiar; los nombres, una vez olvidados, cuestan mucho más."
        ysolda "Todavía me falta otro, uno muy atesorado. Lo perdí antes del ataque, cuando aún estábamos en la aldea."
        ysolda "Elric lo estuvo buscando para mí. Nunca apareció... Lo echo de menos."
        $ flags["ysolda_libros_recuperados"] = True
        $ completar_mision("ysolda_libros", "Recuperamos los libros de la cueva y se los devolvimos a Ysolda.")
        $ registrar_recompensa("Los libros de Ysolda", objetos={"pocion":2}, experiencia=60)
        return
    ysolda "Durante la huida dejé dos libros en la cueva donde ustedes pasaron la noche. Uno guarda ritos de tránsito del alma; el otro, nombres de gente a la que acompañé."
    menu:
        "Iré a buscarlos" if not flags.get("ysolda_libros_aceptados", False):
            $ aceptar_libros_ysolda()
            ysolda "La entrada está al oeste del sendero de Karmilla. No hace falta correr riesgos si el camino se pone mal."
        "Recuérdame dónde buscar" if flags.get("ysolda_libros_aceptados", False):
            ysolda "En la cueva al oeste del sendero de Karmilla. Mira recordará el sitio."
        "Ahora no":
            pass
    return

label karmilla_noche_casa:
    if flags.get("karmilla_primer_encuentro", False):
        return True
    $ bloque = "noche"
    $ current_node = "casa_karmilla_exterior"
    scene bg_casa_karmilla_exterior
    "La anciana abre la puerta antes del segundo golpe. Mira tiembla bajo la lluvia."
    show karmilla_civil at sprite_dialogo
    show mira triste at sprite_nodo(850)
    show prota1 at sprite_prota_dialogo
    karmilla "Entren. El agua se queda fuera; ustedes ya han traído suficiente barro."
    p neutral "Somos [player_name!q] y Mira. Nos atacaron en el camino."
    karmilla "Karmilla. Sentad a tu amiga junto al fuego. Voy por vendas y algo caliente."
    hide karmilla_civil
    hide prota1
    $ karmilla_tanda = "cena"
    $ bloque = "noche"
    $ _estancia_terminada = False
    while not _estancia_terminada:
        $ current_node = "casa_karmilla_interior"
        scene bg_casa_karmilla_interior
        call screen nodo_casa_karmilla
        if _return == "mochila":
            call pantalla_mochila_abrir
        elif _return == "karmilla":
            call karmilla_conversacion_casa
        elif _return == "mira":
            call mira_conversacion_casa
        elif karmilla_tanda == "cena":
            "Karmilla guarda la sopa que sobra y os prepara dos camas cerca del fuego."
            $ restaurar_grupo()
            $ karmilla_tanda = "manana"
            $ avanzar_hasta_manana()
            $ flags["karmilla_confianza_inicial"] = True
        elif karmilla_tanda == "manana":
            "Entre una gotera, el desayuno y unas vendas limpias, la mañana pasa sin exigir que nadie vuelva a correr."
            $ karmilla_tanda = "tarde"
            $ bloque = "tarde"
        else:
            $ _estancia_terminada = True
    show karmilla_civil at sprite_dialogo
    show mira neutral at sprite_nodo(850)
    "Los cuervos golpean la ventana. Primero uno; después tantos que sus alas oscurecen el cristal."
    karmilla "No. Ahora no."
    "La taza se rompe entre sus dedos."
    hide karmilla_civil
    show karmilla_alterada at sprite_dialogo
    karmilla "No tengo hambre. No tengo..."
    "Sus ojos amarillos se fijan en Mira. La sombra de su espalda se despliega contra la pared."
    mira "¡[player_name!q], atrás!"
    "[player_name!q] abre la puerta y tira de Mira hacia el patio. Karmilla los sigue antes de que puedan alejarse."
    hide karmilla_alterada
    $ current_node = "casa_karmilla_exterior"
    scene bg_casa_karmilla_exterior
    $ _k = crear_enemigo("Karmilla", 340, 20, 10, 5, 14, "sombra", "corte", True, "karmilla_alterada")
    $ _k.evasion_bonus = .60
    $ _k.victoria_hp_ratio = .60
    $ _k.sin_recompensa = True
    hide karmilla_alterada
    call iniciar_batalla([_k], "bg_casa_karmilla_exterior")
    if not _return and not ultima_batalla_huida:
        return
    "Karmilla golpea un poste del porche. [player_name!q] aprovecha ese instante para llevarse a Mira hacia los árboles."
    $ current_node = "cruce_cueva_huida"
    scene bg_bosque_gris
    $ huida_sin_regreso = True
    call paso_huida
    call emboscada_tres_cuervos
    if not _return:
        return
    "Mira descubre una abertura en la roca. Se refugian dentro, intentando no hacer ruido."
    scene bg_combate_cueva
    show mira triste at sprite_dialogo
    show prota1 at sprite_prota_dialogo
    mira "Aquí hubo alguien. Mira las cenizas... y esa tela es del pueblo."
    p sorprendido "Este remache lo hizo Bram. Tal vez pasaron por aquí."
    $ flags["cueva_rastros_aldenbrock"] = True
    $ agregar_diario("Encontramos rastros de aldeanos en la cueva. Quizá consiguieron escapar por otra ruta.")
    hide mira
    hide prota1
    call pausa_cueva_mira
    if not _return:
        return
    "Una silueta tapa la entrada. Karmilla se apoya en la piedra como si intentara detener sus propios pasos."
    show karmilla_alterada at sprite_dialogo
    show mira triste at sprite_nodo(850)
    karmilla "No os acerquéis."
    mira "Nos quedaremos aquí. Déjanos salir."
    karmilla "¡Os he dicho que no os acerquéis!"
    hide karmilla_alterada
    $ _k = crear_enemigo("Karmilla", 440, 30, 12, 8, 20, "sombra", "corte", True, "karmilla_alterada")
    $ _k.ai_profile = "karmilla"
    $ _k.evasion_bonus = .60
    $ _k.victoria_hp_ratio = .35
    $ _k.sin_recompensa = True
    "Dos cuervos se posan junto a Karmilla. Sus alas se abren al mismo tiempo que ella da un paso hacia ustedes."
    call iniciar_batalla([_k] + enemigos_cuervos_karmilla(), "bg_combate_cueva")
    if not _return and not ultima_batalla_huida:
        return
    if _return and not flags.get("karmilla_recompensa_cueva"):
        $ flags["karmilla_recompensa_cueva"] = True
        $ registrar_recompensa("Sobrevivir a Karmilla", objetos={"eter":1}, experiencia=40)
        "Entre las piedras queda un pequeño frasco de tónico que cayó de su bolsa."
    show karmilla_civil at sprite_dialogo
    "Karmilla retrocede. Por un instante vuelve a mirar como la mujer que les sirvió sopa."
    karmilla "Váyanse. Mientras todavía puedo dejaros."
    hide karmilla_civil
    "Esta vez obedecen. Siguen las piedras blancas sin mirar atrás."
    $ current_node = "camino_exterior_ciudadela"
    $ flags["karmilla_primer_encuentro"] = True
    $ agregar_diario("Karmilla nos dio refugio, pero perdió el control por la tarde y volvió a atacarnos en la cueva. Conseguimos escapar.")
    return

label perrin_lia_encuentro:
    $ perrin_lia_encuentros += 1
    if perrin_lia_encuentros == 1:
        scene bg_taberna
        perrin "Conseguí fondos. Vamos a viajar y completar el bestiario."
        lia "Él dice investigación. Yo digo vacaciones."
    elif perrin_lia_encuentros == 2:
        scene bg_playa_ballenar
        perrin "Encontré tres especies nuevas."
        lia "Y yo encontré una playa. Gané."
    elif perrin_lia_encuentros == 3:
        $ perrin_lia_separados = True
        "Perrin y Lía tomaron barcos equivocados. Perrin terminó en Lumensia; Lía, en Extenia."
    else:
        scene bg_escuela_interior
        perrin "Nos encontramos de milagro."
        lia "No volvemos a separarnos. Nunca."
    return

label perrin_intercambio:
    call trueques_perrin
    return

label kael_momento_liderazgo:
    $ kael_liderazgo += 1
    if kael_liderazgo == 1:
        "Todos miran a [player_name!q]."
        p "¿Por qué me están mirando?"
        dorian "Porque alguien tiene que decidir."
    elif kael_liderazgo == 2:
        "[player_name!q] mira las caras antes de mirar el camino. Dorian está impaciente; Mira cansada; Theron ya está calculando distancias."
        p "Antes de decidir, quiero escuchar al grupo."
        "Por primera vez [player_name!q] no confunde liderazgo con cargar solo."
    return

```
