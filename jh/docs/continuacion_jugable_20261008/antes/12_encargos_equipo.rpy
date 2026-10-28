# Encargos civiles, equipo manual y recuperación de progreso de guardados.
default armas_poseidas = []
default entregas_mira = []

init python:
    ARMAS_NOMBRES = {"manolimpia": "Puño limpio", "corte": "Espada", "punzante": "Lanza", "mazas": "Maza", "impacto": "Hacha", "proyectil": "Arco"}
    ENTREGAS_MIRA = {"bram": "Ungüento para Bram — herrería", "soldado": "Vendas para el soldado — campo de entrenamiento", "nadia": "Remedio para Nadia — casa de Dorian"}

    def abrir_mochila_contexto():
        renpy.call_in_new_context("pantalla_mochila_abrir")

    def equipar_arma(arma):
        if arma == "manolimpia" or arma in store.armas_poseidas:
            store.arma_elegida = arma
            renpy.notify("Equipado: " + ARMAS_NOMBRES.get(arma, arma))
        renpy.restart_interaction()

    def puede_entregar_mira(pid):
        return store.flags.get("encargos_mira_aceptados", False) and pid in ENTREGAS_MIRA and pid not in store.entregas_mira

    def sincronizar_misiones_aldea():
        # Reconstrucción idempotente: no inicia encargos que no se aceptaron.
        misiones = store.diario_misiones_secundarias
        def asegurar(mid, titulo, prosa, objetivo, progreso=None, terminado=False):
            m = misiones.setdefault(mid, {"titulo": titulo, "prosa": prosa, "estado": "activa"})
            if m.get("estado") in ("cerrada", "completada") and not terminado:
                return
            m["objetivo"] = "Completada" if terminado else objetivo
            m["progreso"] = None if terminado else progreso
            if terminado:
                m["estado"] = "completada"
                if mid not in store.misiones_completadas:
                    store.misiones_completadas.append(mid)
        if store.flags.get("espada_para_soldado") or store.flags.get("espada_soldado_entregada"):
            asegurar("espada_bram", "La espada del soldado", "Bram me pidió entregar la espada que terminamos juntos.", "Entrega la espada al soldado del campo de entrenamiento.", terminado=store.flags.get("espada_soldado_entregada", False))
        if store.flags.get("prueba_tierra_aceptada"):
            asegurar("don_tierra", "La prueba de Nadia", "El líder de la manada amenaza el huerto.", "Vuelve con Nadia." if store.flags.get("prueba_tierra_superada") else "Ve al huerto y derrota al lobo líder. Puedes pedir ayuda a Mira o Dorian.", terminado=store.player_don == "tierra")
        if store.mision_lobos:
            asegurar("lobos_huerto", "Lobos en el huerto", "Una manada amenaza los cultivos de Aldenbrock.", "Vuelve con el granjero." if store.lobos_matados >= 3 else "Elimina los tres lobos que amenazan el huerto.", "%d/3" % store.lobos_matados, "lobos_huerto" in store.misiones_completadas)
        if store.dorian_reto_estado != "no_iniciado":
            terminado = store.dorian_reto_estado in ("jugador_gana", "dorian_gana")
            asegurar("dorian_goblins", "La apuesta de los goblins", "Dorian y yo competimos por acabar con los goblins que roban al pueblo.", "Habla con Dorian para continuar la cacería.", "%d/5" % store.dorian_goblins_matados, terminado)
            if terminado:
                store.flags["dorian_reclutamiento_disponible"] = True
        if store.flags.get("encargos_mira_aceptados"):
            pendientes = [texto for pid, texto in ENTREGAS_MIRA.items() if pid not in store.entregas_mira]
            terminado = store.flags.get("encargos_mira_completados", False)
            asegurar("entregas_mira", "Los encargos de Mira", "Mira preparó suministros para tres vecinos de Aldenbrock.", "Entrega: " + "; ".join(pendientes) if pendientes else "Vuelve con Mira para terminar el encargo.", "%d/3 entregas" % len(store.entregas_mira), terminado)
        if store.flags.get("goblins_roban_objetos") and "objetos_robados_aldenbrock" not in misiones:
            asegurar("objetos_robados_aldenbrock", "Lo que se llevaron los goblins", "Los goblins roban pertenencias de los vecinos.", "Derrota goblins y devuelve cada objeto a su dueño.", "Recuperados %d/6 · Devueltos %d/6" % (len(store.tutorial_objetos_recuperados), len(store.tutorial_objetos_devueltos)), len(store.tutorial_objetos_devueltos) >= 6)

    def entregar_encargo_mira(pid):
        if puede_entregar_mira(pid):
            store.entregas_mira.append(pid)
            sincronizar_misiones_aldea()
            renpy.notify("Entrega realizada: %d/3" % len(store.entregas_mira))
        renpy.restart_interaction()

    def reparar_equipo_guardado():
        if store.flags.get("arma_inicial", False):
            arma = store.arma_elegida
            if arma and arma != "manolimpia" and arma not in store.armas_poseidas:
                store.armas_poseidas.append(arma)
        elif store.arma_elegida != "manolimpia" and store.arma_elegida not in store.armas_poseidas:
            store.arma_elegida = "manolimpia"
        # Reparar encargos completados en partidas anteriores, sin repetir premios.
        if store.flags.get("encargos_mira_completados"):
            store.flags["mira_reclutada"] = True
            store.flags["mira_reclutado"] = True
            if "mira" not in store.party_reserva:
                store.party_reserva.append("mira")
            if "mira" not in store.party_activa and len(store.party_activa) < MAX_PARTY_SIZE:
                store.party_activa.append("mira")
        # La ayuda en el huerto no cuenta como reclutamiento permanente.
        for pid in ("dorian", "mira"):
            if not (store.flags.get(pid + "_reclutado") or store.flags.get(pid + "_reclutada")):
                if pid in store.party_reserva:
                    store.party_reserva.remove(pid)
                if pid in store.party_activa:
                    store.party_activa.remove(pid)
        sincronizar_misiones_aldea()

label aceptar_encargos_mira:
    mira "Tengo tres encargos listos: ungüento para Bram, vendas para el soldado y un remedio para Nadia."
    menu:
        "Yo hago las entregas":
            $ flags["encargos_mira_aceptados"] = True
            $ iniciar_mision("entregas_mira", "Los encargos de Mira", "Mira me confió tres entregas de suministros para los vecinos.", "Visita a Bram, al soldado y a Nadia; después vuelve con Mira.", "0/3 entregas")
            mira "Los paquetes están separados. Vuelve cuando hayas entregado los tres."
        "Ahora no":
            mira "Los dejaré preparados por si cambias de idea."
    return

label terminar_encargos_mira:
    if len(entregas_mira) == 3 and not flags.get("encargos_mira_completados", False):
        mira feliz "¡Los tres! Gracias. Me ahorraste una tarde entera."
        $ flags["encargos_mira_completados"] = True
        $ completar_mision("entregas_mira", "Entregué los suministros a Bram, al soldado y a Nadia, y volví con Mira.")
        $ registrar_recompensa("Encargos de Mira", oro=10, objetos={"pocion": 1})
        $ modificar_afinidad("mira", 5)
        mira feliz "Ya terminé por aquí. Quiero ver el camino con mis propios ojos, no enterarme cuando alguien vuelve herido."
        $ agregar_companero("mira")
        mira "Voy contigo. Si el grupo está completo, me encontrarás en Disponibles, dentro de Equipo."
    return
