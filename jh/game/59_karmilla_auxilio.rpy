init python:
    def caido_llegada_karmilla():
        # Dorian sigue desaparecido en el barranco: no puede estar en esta casa.
        for pid in ("mira", "prota"):
            datos, hpmax, mpmax = asegurar_recursos(pid)
            if datos["hp"] <= 0 or store.caidos.get(pid, 0):
                return pid
        return None

    def bateria_regalada_karmilla(pid):
        if store.flags.get("karmilla_bateria_regalada", False):
            return None
        datos, hpmax, mpmax = asegurar_recursos(pid)
        if datos["hp"] > 0 and not store.caidos.get(pid, 0):
            return None
        # Entrega y uso inmediatos: la mochila mantiene su límite aun si está llena.
        store.inventario["estimulante"] = store.inventario.get("estimulante", 0) + 1
        mensaje = usar_item_fuera("estimulante", pid)
        store.flags["karmilla_bateria_regalada"] = True
        return mensaje

label karmilla_bateria_auxilio:
    $ _caido_karmilla = caido_llegada_karmilla()
    if _caido_karmilla is None or flags.get("karmilla_bateria_regalada", False):
        return
    "Al ver el cuerpo sin fuerzas, Karmilla pierde la sonrisa y se arrodilla a su lado."
    karmilla "¡Pero si apenas respira! No lo dejéis bajo la lluvia. ¡Entrad, deprisa!"
    karmilla "Encontré esta jeringa de estimulante en el camino. Tomadla. Todavía podemos ayudar."
    "Karmilla entrega el estimulante y ayuda a reanimar a nuestro compañero."
    $ _auxilio_karmilla = bateria_regalada_karmilla(_caido_karmilla)
    "[_auxilio_karmilla]"
    karmilla "Eso es... sigue respirando. Ahora necesita calor y descanso."
    $ agregar_diario("Karmilla se asustó al ver a nuestro compañero caído. Nos regaló un estimulante que había encontrado en el camino y nos ayudó a reanimarlo.")
    return
