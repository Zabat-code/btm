# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 40_puerto_ballenar.rpy
#  Capítulo 3: Puerto Ballenar
# ════════════════════════════════════════════════════════════════

default dia_ballenar = 1

init python:
    NODOS.update({
        "puerto_ballenar": {
            "bg": "bg_puerto_ballenar",
            "npcs": ["aldous", "coral", "miro", "predicadora", "maese_ferro"],
            "npc_pos": {
                "aldous": (250, 480),
                "coral": (450, 480),
                "miro": (650, 480),
                "predicadora": (850, 480),
                "maese_ferro": (1050, 480),
            },
            "conexiones": {
                "norte": "muelle_ballenar",
                "este": "calle_este_ballenar",
                "oeste": "calle_oeste_ballenar",
                "sur": "playa_ballenar",
            },
        },
        "calle_este_ballenar": {
            "bg":"bg_puerto_ballenar","npcs":[],"npc_pos":{},
            "conexiones":{"oeste":"puerto_ballenar","norte":"cuartel_ballenar","este":"taberna_ballenar"},
        },
        "calle_oeste_ballenar": {
            "bg":"bg_puerto_ballenar","npcs":[],"npc_pos":{},
            "conexiones":{"este":"puerto_ballenar","norte":"templo_ballenar","oeste":"mercado_ballenar"},
        },
        "muelle_ballenar": {
            "bg": "bg_muelle_ballenar",
            "npcs": ["maese_ferro"],
            "npc_pos": {"maese_ferro": (640, 480)},
            "conexiones": {"sur": "puerto_ballenar"},
        },
        "taberna_ballenar": {
            "bg": "bg_taberna_ballenar",
            "npcs": ["coral", "miro"],
            "npc_pos": {"coral": (400, 480), "miro": (800, 480)},
            "conexiones": {"oeste": "calle_este_ballenar"},
        },
        "mercado_ballenar": {
            "bg": "bg_mercado_ballenar",
            "npcs": ["aldous", "predicadora"],
            "npc_pos": {"aldous": (400, 480), "predicadora": (800, 480)},
            "conexiones": {"este": "calle_oeste_ballenar"},
        },
        "playa_ballenar": {
            "bg": "bg_playa_ballenar",
            "npcs": [],
            "npc_pos": {},
            "conexiones": {"norte": "puerto_ballenar"},
        },
        "cuartel_ballenar": {
            "bg": "bg_cuartel_ballenar",
            "npcs": [],
            "npc_pos": {},
            "conexiones": {"sur": "calle_este_ballenar"},
        },
        "templo_ballenar": {
            "bg": "bg_templo_ballenar",
            "npcs": [],
            "npc_pos": {},
            "conexiones": {"sur": "calle_oeste_ballenar"},
        },
    })

    HORARIOS.update({
        "aldous": ["mañana", "tarde"],
        "coral": ["mañana", "tarde", "noche"],
        "miro": ["tarde", "noche"],
        "predicadora": ["mañana", "tarde"],
        "maese_ferro": ["mañana", "tarde"],
    })

    NODOS_POR_NPC.update({
        "aldous": "mercado_ballenar",
        "coral": "taberna_ballenar",
        "miro": "taberna_ballenar",
        "predicadora": "mercado_ballenar",
        "maese_ferro": "muelle_ballenar",
    })

label dialogo_aldous:
    aldous "La gente dice que el mar cambia de humor. Es al revés: cambia el viento y nosotros llegamos tarde a entenderlo."
    aldous "Si los pescadores vuelven antes del mediodía, no preguntes primero qué vieron. Mira el horizonte."
    menu:
        "¿Qué sabes del mar?":
            aldous "He visto cosas que no deberían existir."
            aldous "Criaturas de la Gran Guerra. Todavía vivas."
            $ agregar_diario("Aldous dice que hay criaturas de la Gran Guerra en el mar.")
        "¿Conoces a la secta?":
            aldous "Predican en el mercado."
            aldous "Cuidado con ellos."
            $ flags["secta_conocida"] = True
        "Adiós":
            aldous "Que el mar te sea favorable."
            return
    return

label dialogo_coral:
    coral "¿Buscas bebida, conversación o una conversación que vas a fingir que era solo por la bebida?"
    menu:
        "¿Qué se dice por aquí?":
            coral "Hay rumores de naufragios."
            coral "Y de un monstruo marino que ataca de noche."
            $ agregar_diario("Hay rumores de un monstruo marino en la playa.")
        "¿Conoces a Sable?":
            coral "La viajera? Se fue al sur, a Bahía Wyndmere."
            coral "Dicen que su padre es pescador."
            $ agregar_diario("Sable volvió a Bahía Wyndmere, con su padre Marek.")
        "Nada, gracias":
            coral "Cuando quieras."
            return
    return

label dialogo_miro:
    miro "Antes de que te rías: sí, había bebido. No, no lo suficiente para inventarme aquello."
    menu:
        "¿Qué viste?":
            miro "Un tiburón de arena. Enorme. Con ojos rojos."
            miro "Aparece en la playa al anochecer."
            $ agregar_diario("Miro vio un tiburón de arena gigante en la playa.")
        "¿Estás bien?":
            miro "No. Pero eso no importa."
        "Adiós":
            miro "..."
            return
    return

label dialogo_predicadora:
    predicadora "Un Don no es una herramienta cualquiera. Que la gente lo use como si lo fuera no cambia de dónde viene."
    menu:
        "¿Qué predicas?":
            predicadora "La verdad de los dones."
            predicadora "Morwena nos guía hacia la evolución."
            predicadora "El cuerpo humano es una cárcel."
            $ flags["secta_conocida"] = True
            $ agregar_diario("La Predicadora habla de Morwena y de romper los límites humanos.")
        "¿Quién es Morwena?":
            predicadora "Nuestra líder. La que vio la verdad."
            predicadora "Ella romperá el ciclo."
        "Adiós":
            predicadora "Que los dones te iluminen."
            return
    return

label dialogo_maese_ferro:
    maese_ferro "Dime primero adónde quieres ir. Después te digo si necesitas un barco o mejores instintos."
    menu:
        "¿A dónde puedes llevarme?":
            maese_ferro "A Bahía Wyndmere, al sur. O a Caleta Rovena, al norte."
            maese_ferro "Pero primero tengo que arreglar mi barco."
            $ agregar_diario("Maese Ferro puede llevar al grupo a Bahía Wyndmere o Caleta Rovena.")
        "¿Qué necesitas para arreglarlo?":
            maese_ferro "Madera. Y que alguien espante al monstruo de la playa."
            $ flags["barco_ballenar"] = True
        "Adiós":
            maese_ferro "Vuelve cuando quieras."
            return
    return

label evento_monstruo_marino:
    if "sable" not in party_activa:
        return

    scene bg_playa_ballenar
    "Un rugido rompe la noche."
    "Un tiburón de arena emerge del mar."
    "Sable y Marek corren hacia la orilla."

    sable "¡Marek! ¡No te acerques!"
    marek "¡Tú tampoco! ¡Ese bicho es enorme!"

    "Sable y Marek pelean sin armas. Solo puños."
    "El tiburón ataca a Sable."

    $ enemigos = [crear_enemigo("Tiburón de Arena", 120, 0, 18, 10, 8, "agua", "corte", True, "loba1")]
    call iniciar_batalla(enemigos)

    if _return:
        "El tiburón cae. Pero Marek está herido."
        $ dado = renpy.random.randint(1, 100)
        if dado <= 40:
            "Marek no resiste. Muere en los brazos de Sable."
            $ flags["marek_vivo"] = False
            $ flags["sable_berserker"] = True
            $ modificar_afinidad("sable", 15)
            sable "Papá... no. No te vayas."
            sable "..."
            sable "Voy a matarlos a todos."
            "Sable entra en un estado de furia. Sus ojos brillan con sombra."
            $ agregar_diario("Marek murió protegiendo a Sable. Sable entró en berserker.")
        else:
            "Marek sobrevive. Pide silencio."
            $ flags["marek_vivo"] = True
            $ modificar_afinidad("sable", 10)
            marek "No le cuentes a nadie lo que viste."
            marek "Ni que tengo el don oxidado."
            sable "Gracias por ayudarnos."
            $ agregar_diario("Marek sobrevivió. Pidió silencio sobre su don.")

        $ flags["tiburon_arena_derrotado"] = True
    else:
        "El tiburón los supera. El grupo huye."
    return

label evento_secta_ballenar:
    scene bg_templo_ballenar
    "Encuentras símbolos extraños grabados en las paredes."
    "Un círculo con un ojo en el centro."
    "La secta tiene presencia aquí."
    $ flags["secta_ballenar"] = True
    $ agregar_diario("La secta tiene presencia en el templo de Puerto Ballenar.")
    return

label capitulo_puerto_ballenar:
    scene bg_puerto_ballenar
    "El grupo llega a Puerto Ballenar."
    "La ciudad costera principal del centro del continente."
    "Aquí la secta tiene una fuerte presencia."
    $ current_node = "puerto_ballenar"
    $ flags["expedicion_puerto_ballenar"] = True
    jump ballenar_loop
    return

label ballenar_loop:
    while dia_ballenar <= 15:
        scene expression NODOS[current_node]["bg"]
        call screen nodo_screen(current_node)
        $ choice = _return

        if choice is None:
            return

        if choice[0] == "npc":
            $ npc = choice[1]
            call conversacion_npc_ballenar(npc)

        elif choice[0] == "move":
            $ destino = choice[1]
            $ current_node = destino
            if current_node not in nodos_visitados:
                $ nodos_visitados.append(current_node)
            call revisar_eventos_ballenar

        elif choice[0] == "dormir":
            call dormir_ballenar

    jump fin_capitulo_ballenar
    return

label conversacion_npc_ballenar(npc):
    call ejecutar_conversacion_estandar(npc, "temas_npc_ballenar")
    return

label temas_npc_ballenar(npc):
    if npc == "aldous":
        call dialogo_aldous
    elif npc == "coral":
        call dialogo_coral
    elif npc == "miro":
        call dialogo_miro
    elif npc == "predicadora":
        call dialogo_predicadora
    elif npc == "maese_ferro":
        call dialogo_maese_ferro
    return

label revisar_eventos_ballenar:
    if current_node == "playa_ballenar" and not flags.get("tiburon_arena_derrotado", False):
        call evento_monstruo_marino
    elif current_node == "templo_ballenar" and not flags.get("secta_ballenar", False):
        call evento_secta_ballenar
    return

label dormir_ballenar:
    if oro < 1:
        "Dormir cuesta 1 moneda."
        return
    $ _ok = dormir_pagando(False)
    if bloque == "mañana":
        $ dia_ballenar += 1
    $ renpy.save("auto-1")
    return

label fin_capitulo_ballenar:
    scene bg_muelle_ballenar
    "Las pistas de la costa apuntan a experimentos antiguos y a Morwena, pero el grupo decide volver primero a Aldenbrock."
    "Maese Ferro deja el transporte listo para el regreso."
    jump capitulo_regreso_aldenbrock
    return
