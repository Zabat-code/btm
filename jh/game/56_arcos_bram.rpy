# renpy
# BRAVIESTALE — Arco de Bram

label bram_etapa1:
    $ audio_bram_memory_start()
    # Este arco se inicia desde la conversación de Bram en la forja.
    # No usamos scene aquí porque limpiaría su sprite de diálogo.
    "Entre piezas de metal y herramientas, una flor seca guardada junto al banco de Bram desprende un aroma que [player_name!q] reconoce vagamente."
    bram "A tu madre le gustaban. Decía que olían mejor cuando llovía."
    "Bram deja la flor sobre la mesa y vuelve al trabajo."
    $ flags["bram_flor_diara"] = True
    $ audio_sync_world()
    return

label bram_etapa2:
    scene bg_sotano_bram
    show bram neutral at sprite_dialogo
    "La destrucción de Aldenbrock dejó expuesta una puerta que [player_name!q] nunca había visto."
    "En el sótano hay herramientas de Extenia, insignias, documentos y recuerdos de Diara."
    bram "Me amenazaron por cartas. No cedí."
    bram "Volví de la forja y encontré a tu madre envenenada. Busqué médicos, culpables, cualquier salida."
    bram "Al día siguiente llegó otra carta: renunciar o despedirme del antídoto."
    bram "Renuncié. El antídoto apareció escondido en un banco. Funcionó... pero dejó secuelas."
    bram "Nos mudamos aquí, su tierra natal. Tu madre tuvo algunos años más."
    $ flags["bram_sotano_completado"] = True
    $ arc_stage["bram"] = max(arc_stage.get("bram", 0), 2)
    return

label bram_etapa3:
    scene bg_bosque_gris
    show bram neutral at sprite_dialogo
    "Bram se une a la misión para recuperar los cuerpos de caballeros desaparecidos. Solo [player_name!q] y Mira o Dorian lo acompañan."
    "Los caballeros aparecen caminando: zombis sin sus almas originales. Karmilla los mató y se alimentó de ellos."
    $ _z1 = crear_enemigo("Caballero Zombi", 700, 0, 32, 28, 20, "sombra", "corte", False, None)
    $ _z2 = crear_enemigo("Caballero Zombi", 700, 0, 32, 28, 20, "sombra", "corte", False, None)
    call iniciar_batalla([_z1, _z2], "bg_bosque_gris")
    if not _return:
        return
    scene bg_sotano_bram
    show bram neutral at sprite_dialogo
    "Bram recupera un arma de su época en la corte y se la entrega a [player_name!q]."
    bram "Ahora la necesitas más tú."
    scene bg_plaza_aldenbrock
    show bram neutral at sprite_dialogo
    "Padre e hijo visitan la tumba de Diara. [player_name!q] deja la flor."
    p "¿Todavía la extrañas?"
    bram "Todos los días."
    p "¿Cómo seguiste?"
    "Bram mira sus manos. Hay cicatrices que [player_name!q] recuerda desde siempre y otras que nunca preguntó de dónde salieron."
    bram "Tú estabas ahí al día siguiente."
    $ arc_stage["bram"] = 3
    return

label bram_final_extenia:
    scene bg_gremio_aventureros
    show bram neutral at sprite_dialogo
    "Un noble reconoce a Bram y menciona que pronto habrá audiciones para un nuevo herrero real."
    bram "Lo pensaré."
    scene bg_herreria_thrain
    show bram neutral at sprite_dialogo
    "Más tarde, [player_name!q] encuentra a Bram y Thrain en la forja."
    thrain "Si él no va, voy yo. La Ciudadela necesita un herrero; uno de los dos se queda."
    menu:
        "Insistir en que Bram se presente":
            p "Deberías intentarlo. No tienes que volver por la corte. Puedes volver porque tú quieres."
            bram "...Bien. Lo intentaré."
            "Bram parte para Extenia."
            thrain "Es mejor que yo en detalles finos. Si él va, no pienso hacer el ridículo compitiendo en filigrana."
            $ flags["bram_herrero_real"] = True
            $ flags["thrain_compite_herrero_real"] = False
        "Decirle que no tiene nada que demostrar":
            bram "No. Ya no. Me quedo."
            thrain "Perfecto. Entonces voy yo."
            "Thrain comienza a empacar antes de que termine la conversación."
            $ flags["bram_herrero_real"] = False
            $ flags["thrain_compite_herrero_real"] = True
    $ flags["arco_bram_completado"] = True
    $ arc_stage["bram"] = 4
    return
