# renpy
# BRAVIESTALE — Transiciones narrativas principales

init python:
    NODOS.update({
        "caleta_rovena": {"bg":"bg_caleta_rovena","npcs":["wren","ralf"],"npc_pos":{"wren":(400,480),"ralf":(800,480)},"conexiones":{},"accion_historia":("Atender a Ralf","caleta_rovena_loop")},
        "bahia_wyndmere": {"bg":"bg_bahia_wyndmere","npcs":["sable","marek","orin"],"npc_pos":{"sable":(300,480),"marek":(600,480),"orin":(900,480)},"conexiones":{},"accion_historia":("Volver a casa de Roselia","bahia_wyndmere_loop")},
        "lumenia": {"bg":"bg_lumenia","npcs":["elyra"],"npc_pos":{"elyra":(640,480)},"conexiones":{},"accion_historia":("Visitar la casa de Elyra","lumenia_loop")},
        "slevferia": {"bg":"bg_slevferia","npcs":["alindras"],"npc_pos":{"alindras":(640,480)},"conexiones":{},"accion_historia":("Hablar con Alindras","slevferia_loop")},
        "extenia": {"bg":"bg_extenia","npcs":["theron","occam","bram"],"npc_pos":{"theron":(300,480),"occam":(700,480),"bram":(1000,480)},"conexiones":{},"accion_historia":("Entrar a la corte","extenia_loop")},
    })

label capitulo_caleta_rovena:
    scene bg_caleta_rovena
    $ flags["caleta_rovena_visitada"] = True
    call wren_etapa2
    call wren_etapa3
    jump caleta_rovena_loop

label caleta_rovena_loop:
    call wren_etapa4
    "Con Ralf ya fuera de peligro, Wren se permite quedarse un día sin trabajar. Le cuesta más de lo esperado."
    jump capitulo_bahia_wyndmere

label capitulo_bahia_wyndmere:
    scene bg_bahia_wyndmere
    $ flags["bahia_wyndmere_visitada"] = True
    call sable_etapa3
    jump bahia_wyndmere_loop

label bahia_wyndmere_loop:
    call sable_etapa4
    jump capitulo_lumenia

label capitulo_lumenia:
    scene bg_lumenia
    $ flags["lumenia_visitada"] = True
    call elyra_etapa2
    jump capitulo_slevferia

label lumenia_loop:
    call elyra_etapa2
    return

label capitulo_slevferia:
    scene bg_slevferia
    $ flags["slevferia_visitada"] = True
    jump slevferia_loop

label slevferia_loop:
    call elyra_etapa3
    "Alindras escucha el caso de las personas alteradas por Destigio."
    alindras "Algunas alteraciones son capas mágicas adheridas al cuerpo y al alma. Puedo enseñarles a retirar efectos activos, no a borrar todo daño permanente."
    "Alindras enseña True Dispel a Wren y Mira."
    $ flags["true_dispel_wren"] = True
    $ flags["true_dispel_mira"] = True
    if flags.get("lumenia_visitada", False):
        call elyra_etapa4
    jump capitulo_morwena

label capitulo_morwena:
    scene bg_templo_ballenar
    call secta_reunion
    call morwena_diario_1
    call morwena_captura_party
    "[player_name!q] reúne dos compañeros distintos y vuelve por los capturados."
    call morwena_pelea
    if not flags.get("morwena_derrotada", False):
        return
    jump capitulo_extenia

label capitulo_extenia:
    scene bg_extenia
    $ flags["extenia_visitada"] = True
    jump extenia_loop

label extenia_loop:
    call reencuentro_fugitivo_extenia
    call dorian_etapa4
    if flags.get("theron_reclutado", False):
        "Tras conseguir acceso a Quazelia, Theron pasa cinco días con una rutina obsesiva: biblioteca por la mañana, Capitana Ree por la tarde y laboratorio por la noche."
        $ _i = 1
        while _i <= 5:
            call theron_quazelia_dia(_i)
            $ _i += 1
        call theron_etapa4
        call theron_regreso_occam
    if not flags.get("bram_muerto", False):
        call bram_final_extenia
    scene bg_extenia
    "En la corte, Lothar termina convertido en quimera. Cedric lo remata y toma el trono."
    $ _l = crear_enemigo("Lothar Quimera", 2800, 140, 70, 62, 45, "sombra", "impacto", True, None)
    call iniciar_batalla([_l], "bg_extenia")
    if not _return:
        return
    $ flags["lothar_muerto"] = True
    $ flags["cedric_rey"] = True
    "Llega un mensajero: la Ciudadela está siendo atacada."
    jump destigio_ciudadela
