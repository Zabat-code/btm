# El tablón y quien pide ayuda comparten los mismos flags, diario y premios.
define vecina_cueva = Character("Adela", color="#d4c4a9")
image vecina_cueva1 = "images/sprites/miranda1.webp"

init 130 python:
    def es_nodo_ciudadela(nodo):
        return nodo in MAPA_CIUDAD_GRID or nodo in (
            "sendero_karmilla", "casa_karmilla_exterior", "casa_karmilla_interior",
            "llegada_puente_ciudadela", "cueva_refugio", "orfanato_ciudadela",
            "camino_norte_escolta", "campamento_escolta",
        )

    NODOS["camino_exterior_ciudadela"]["conexiones"]["oeste"] = "sendero_rocas_ciudadela"
    NODOS.update({
        "sendero_rocas_ciudadela":{"bg":"bg_bosque_gris", "npcs":["vecina_cueva"], "conexiones":{"este":"camino_exterior_ciudadela", "oeste":"cueva_dorian_ciudadela"}, "salvaje":True, "bloqueados":{"cueva_dorian_ciudadela":"cueva_dorian_abierta"}, "aviso_bloqueo":"La patrulla cerró la cueva por los avistamientos de un troll. Acepta investigar los ruidos con Adela, Irene o Ysolda antes de entrar."},
        "cueva_dorian_ciudadela":{"bg":"bg_combate_cueva", "npcs":[], "conexiones":{"este":"sendero_rocas_ciudadela"}},
    })
    NODOS["sendero_karmilla"]["aviso_bloqueo"] = "Esta cueva sigue cerrada por seguridad. Acepta recuperar los libros de Ysolda, con ella o en el gremio."
    NODOS["camino_exterior_ciudadela"]["aviso_bloqueo"] = "La subida está cerrada por el peligro del sendero. Acepta el encargo de flores de Rebeca para obtener la ruta."
    MAPA_NOMBRE.update({"sendero_rocas_ciudadela":"Sendero de las rocas", "cueva_dorian_ciudadela":"Cueva de las rocas"})
    MAPA_CIUDAD_GRID.update({"sendero_rocas_ciudadela":(2,6), "cueva_dorian_ciudadela":(1,6)})
    HORARIOS["vecina_cueva"] = ["mañana", "tarde", "noche"]
    NODOS_POR_NPC["vecina_cueva"] = "sendero_rocas_ciudadela"

    _ubicacion_antes_personales = nodo_de_npc
    def nodo_de_npc(pid):
        if pid == "viuda_marina" and store.flags.get("viuda_flores_aceptadas"):
            return "muelle_ciudadela"
        return _ubicacion_antes_personales(pid)

    _acceso_antes_personales = nodo_destino_disponible
    def nodo_destino_disponible(origen, destino):
        if destino == "cueva_dorian_ciudadela" and store.flags.get("buscar_dorian"):
            return True
        return _acceso_antes_personales(origen, destino)

    _acciones_antes_personales = acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones = _acciones_antes_personales(nodo)
        if nodo == "cueva_dorian_ciudadela":
            if store.flags.get("buscar_dorian") and not store.flags.get("dorian_recuperado"):
                acciones.append(("Investigar el origen de los ruidos", "recuperar_dorian"))
            elif store.flags.get("cueva_dorian_abierta"):
                acciones.append(("Examinar el refugio bajo la roca", "revisitar_cueva_rocas"))
        return acciones

    def aceptar_libros_ysolda():
        if store.flags.get("ysolda_libros_recuperados") or store.flags.get("ysolda_libros_aceptados"):
            return False
        store.flags["ysolda_libros_aceptados"] = True
        iniciar_mision("ysolda_libros", "Los nombres que quedaron atrás", "Ysolda dejó dos libros en la cueva de la huida. Su petición también está registrada en el gremio.", "Desde el camino exterior entra al sur en la cueva del refugio. Busca los libros y entrégalos a Ysolda.")
        return True

    def aceptar_pociones_ysolda():
        if store.flags.get("ysolda_pociones_refugiados") or store.flags.get("ysolda_suministros_aceptados"):
            return False
        store.flags["ysolda_suministros_aceptados"] = True
        iniciar_mision("ysolda_suministros", "Cinco oportunidades más", "Ysolda necesita cinco pociones para atender a los refugiados heridos.", "Reúne cinco pociones y entrégalas personalmente a Ysolda en el barrio de refugiados.")
        return True

    def aceptar_flores_rebeca():
        if store.flags.get("viuda_flores_aceptadas") or store.flags.get("viuda_despedida"):
            return False
        store.flags["viuda_flores_aceptadas"] = True
        iniciar_mision("flores_rebeca", "Flores para el mar", "Rebeca quiere despedir a su marido marinero con las flores del mirador. Dejó su petición en el gremio.", "Desde la plaza sube por la muralla y la puerta de las montañas. En la ladera gira al este al mirador. Rebeca espera las flores en el muelle.")
        return True

    def aceptar_busqueda_dorian_cueva():
        if not store.flags.get("dorian_perdido") or store.flags.get("dorian_recuperado"):
            return False
        if store.flags.get("buscar_dorian"):
            return False
        store.flags["buscar_dorian"] = True
        store.flags["cueva_dorian_abierta"] = True
        iniciar_mision("buscar_dorian", "Ruidos bajo las rocas", "Adela escucha gruñidos cerca de la cueva junto a su casa. La patrulla encontró tela de Aldenbrock y teme que haya un troll.", "Desde la puerta principal baja al camino exterior. Avanza al oeste por el sendero hasta Adela y continúa al oeste a la cueva.", "Permiso de investigación obtenido")
        return True

    ENCARGOS_PERSONALES = {
        "libros":("Ysolda: recuperar sus libros", "ysolda_libros_aceptados", "ysolda_libros_recuperados"),
        "pociones":("Ysolda: cinco pociones para los refugiados", "ysolda_suministros_aceptados", "ysolda_pociones_refugiados"),
        "cueva":("Adela: ruidos junto a su casa", "buscar_dorian", "dorian_recuperado"),
        "flores":("Rebeca: flores para el mar", "viuda_flores_aceptadas", "viuda_despedida"),
    }
    def opciones_encargos_personales():
        opciones = []
        for mid,(titulo,aceptado,terminado) in ENCARGOS_PERSONALES.items():
            if store.flags.get(terminado) or (mid == "cueva" and not store.flags.get("dorian_perdido")):
                continue
            estado = "En curso: " if store.flags.get(aceptado) else "Petición: "
            opciones.append((estado + titulo, ("personal", mid)))
        return opciones

label migrar_busqueda_dorian_cueva:
    if flags.get("dorian_recuperado") and not flags.get("cueva_dorian_abierta"):
        $ flags["cueva_dorian_abierta"] = True
    if flags.get("buscar_dorian") and not flags.get("dorian_recuperado") and not flags.get("cueva_dorian_abierta"):
        $ flags["cueva_dorian_abierta"] = True
        $ actualizar_mision("buscar_dorian", objetivo="Desde el camino exterior avanza al oeste por el sendero y las rocas de Adela hasta la cueva.", progreso="Permiso de investigación obtenido")
    return

label encargo_personal_gremio(mid):
    if mid not in ENCARGOS_PERSONALES:
        return
    $ _personal_titulo, _personal_aceptado, _personal_completado = ENCARGOS_PERSONALES[mid]
    if flags.get(_personal_completado):
        irene "Ese trabajo ya está completado. Quien pidió ayuda dejó constancia; no hay un segundo pago."
        return
    if flags.get(_personal_aceptado):
        if mid == "libros":
            irene "Los libros están en la cueva: desde el camino exterior entra al sur en la cueva del refugio. La entrega es con Ysolda, en el barrio de refugiados."
        elif mid == "pociones":
            irene "Cinco pociones. Entrégalas a Ysolda; ella conoce a los heridos que las necesitan."
        elif mid == "cueva":
            irene "Salgan por la puerta principal y, en el camino exterior, sigan al oeste por el sendero hasta las rocas de Adela. La cueva está un tramo más al oeste. Ya tienen permiso para investigar."
        else:
            irene "El mirador está al este del cruce de la ladera, al norte de la muralla. Rebeca espera las flores en el muelle."
        return
    if mid == "libros":
        irene "Ysolda dejó dos libros en la cueva de la huida. La patrulla mantiene esa entrada cerrada: si aceptas el encargo, te autoriza a investigar. Ella entregará el agradecimiento al recibirlos."
        irene "Para quien huye, perder un libro puede parecer poca cosa frente a perder una casa. Pero Ysolda eligió cargar esos dos. Prefiero que les explique ella por qué quiere recuperarlos. Revisen la cueva y vuelvan con los libros, no con una promesa de buscarlos."
    elif mid == "pociones":
        irene "Ysolda pide cinco pociones para los refugiados heridos. Este es un favor de suministros, sin paga en monedas. La entrega se hace con ella."
        irene "El refugio atiende a quienes llegan con lo puesto. Ella puede decidir qué herida tratar primero, pero no puede repartir un frasco que no tiene. Cinco pociones son cinco tratamientos disponibles; por eso la cantidad importa."
    elif mid == "cueva":
        irene "Adela escucha un troll merodear junto a una cueva cercana a su casa. Nadie confirmó qué hay dentro. Además encontraron tela de Aldenbrock por allí."
        irene "La cueva está cerrada por su peligro. Aceptar este aviso da permiso para investigar; no demuestra que haya un monstruo ni permite entrar sin cuidado."
    else:
        irene "Una viuda del puerto, Rebeca, quiere flores del mirador donde iba su marido marinero. La subida es salvaje; su encargo incluye las indicaciones para abrir el paso."
        irene "Podría comprar flores de otro lugar, pero no está pidiendo un adorno. Quiere despedirse con algo del sitio que compartieron. Vayan al mirador y entréguenselas en el muelle; ese momento le pertenece a ella."
    menu:
        "Aceptar esta petición":
            if mid == "libros":
                $ aceptar_libros_ysolda()
            elif mid == "pociones":
                $ aceptar_pociones_ysolda()
            elif mid == "cueva":
                $ aceptar_busqueda_dorian_cueva()
            else:
                $ aceptar_flores_rebeca()
            irene "Queda en tu diario. Puedes consultar el avance aquí, pero termina el trabajo con la persona que pidió ayuda."
        "Ahora no":
            pass
    return

label dialogo_adela_cueva:
    if flags.get("dorian_recuperado"):
        vecina_cueva "La patrulla revisó el sendero después de que trajeran a ese muchacho. Ahora duermo mejor. Gracias por no tomar mis ruidos a broma."
        return
    if not flags.get("dorian_perdido"):
        vecina_cueva "Mi casa queda junto a estas rocas. En días tranquilos se oyen los barcos; en días malos, prefiero cerrar los postigos."
        return
    vecina_cueva "Cada noche oigo gruñidos cerca de la cueva. Una sombra enorme pasó entre los árboles. Dicen que puede ser un troll; yo no pienso acercarme sola."
    if flags.get("buscar_dorian"):
        vecina_cueva "La entrada está al oeste. La patrulla encontró un trozo de tela que no parecía de aquí. Si hay alguien vivo, no lo dejéis dentro."
    else:
        menu:
            "Aceptar investigar los ruidos de la cueva":
                $ aceptar_busqueda_dorian_cueva()
                vecina_cueva "Dejé el aviso con Irene. Esta es la autorización de la patrulla; pueden entrar. Si no ven claro el camino, vuelvan."
            "Volveré después":
                pass
    return

label revisitar_cueva_rocas:
    "Bajo la cornisa quedan ramas secas y una marca de bota. La piedra protege del viento, pero el sendero de afuera sigue siendo salvaje."
    return
