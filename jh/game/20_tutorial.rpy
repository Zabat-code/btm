# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 20_tutorial.rpy
#  Tutorial: 3 bloques (Mañana/Tarde/Noche), dones, decisiones
#  Termina al NIVEL 3 + DON
# ════════════════════════════════════════════════════════════════

init python:
    def decision_tutorial(tipo):
        if tipo == "agresiva":
            store.tinte_sombra += 1
            store.contador_agresivo += 1
        elif tipo == "suave":
            store.tinte_luz += 1
            store.contador_tranquilo += 1
        else:
            store.contador_noble += 1
        store.tutorial_decisiones_hechas += 1

    def puede_ofrecer_don():
        if store.player_don is not None:
            return False
        if store.tutorial_decisiones_hechas < 6:
            return False
        return True

    def don_ofrecido_por_tinte():
        if not puede_ofrecer_don():
            return None
        if store.tinte_sombra >= 4:
            return "sombra"
        if store.tinte_luz >= 4:
            return "luz"
        return None

    def tutorial_check_nivel():
        if store.nivel >= 3 and store.player_don is not None and not store.tutorial_completo:
            store.tutorial_completo = True
            store.flags["tutorial_completo"] = True
            store.flags["nivel_5"] = True
            fijar_objetivo_principal(
                "Defender Aldenbrock",
                "Alcancé el nivel 3 y recibí un Don. El ataque contra la aldea está a punto de comenzar.",
                "Prepárate para defender Aldenbrock.",
                False,
            )
            agregar_diario("El tutorial terminó: alcancé el nivel 3 y recibí un Don.")
            return True
        return False

    def tutorial_enemigo_matado():
        store.tutorial_enemigos_matados += 1

    def otorgar_don_nivel5(elemento):
        store.player_don = elemento
        store.flags["tutorial_don_obtenido"] = True
        store.flags["nivel_5"] = True
        fijar_objetivo_principal(
            "Prepararme para partir",
            "Alcancé el nivel 3 y recibí mi Don. Aldenbrock sigue siendo mi hogar, pero ahora debo decidir qué asuntos terminar antes de partir.",
            "Completa tus asuntos pendientes en Aldenbrock.",
            True,
        )
        agregar_diario("Alcancé el nivel 3 y recibí el Don de " + elemento.capitalize() + ".")

label ofrecer_don_nivel5:
    if player_don is not None or flags.get("don_nivel5_ofrecido", False):
        return
    $ flags["don_nivel5_ofrecido"] = True
    "Puedes completar las seis pruebas de los portadores. Cada una concede un punto de atributo."
    "Recibir un Don es una decisión aparte: solo puedes elegir uno y el portador te pedirá confirmación."
    return

label don_fuego:
    call concluir_prueba_y_ofrecer_don("fuego", bram)
    return _return

label don_aire:
    call concluir_prueba_y_ofrecer_don("aire", soldado)
    return _return

label don_agua:
    call concluir_prueba_y_ofrecer_don("agua", aldric)
    return _return

label don_tierra:
    call concluir_prueba_y_ofrecer_don("tierra", nadia)
    return _return

label don_luz:
    call concluir_prueba_y_ofrecer_don("luz", ysolda)
    return _return

label don_sombra:
    call concluir_prueba_y_ofrecer_don("sombra", forastero)
    return _return

label cierre_tutorial:
    $ bloque = "tarde"
    scene bg_claro_entrenamiento
    "Mira y Dorian te esperan para entrenar. Por una tarde, parece que no hay nada más urgente que aprender a coordinaros."
    jump ataque_aldea
