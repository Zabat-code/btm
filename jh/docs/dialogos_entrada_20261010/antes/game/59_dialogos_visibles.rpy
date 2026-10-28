# El interlocutor siempre está visible; participantes anteriores quedan detrás.
default reparto_conversacion = []
default imagenes_conversacion = {}
default posiciones_conversacion = {}
default puesta_dialogo = {}
default kael_presente_dialogo = True

transform sprite_conversacion(x=320, inicio=302, escala=.82, giro=1.0, alto=10, ancla=0.):
    zoom escala xzoom giro xanchor .5 yanchor ancla ypos alto
    xpos inicio
    ease .16 xpos x

# Instalar después de las declaraciones image (prioridad predeterminada 500).
init 600 python:
    import functools as _dialogo_functools

    def etiqueta_interlocutor(pid):
        imagen = store.imagenes_conversacion.get(pid) or imagen_interlocutor(pid)
        return imagen.split()[0] if imagen else pid

    def limpiar_reparto(layer=None):
        if layer is None or layer == "master":
            if hasattr(store, "reparto_conversacion"):
                for pid in store.reparto_conversacion:
                    renpy.hide(etiqueta_interlocutor(pid))
                store.reparto_conversacion[:] = []
                store.imagenes_conversacion.clear()
                store.posiciones_conversacion.clear()
                store.puesta_dialogo.clear()
    config.scene_callbacks.append(limpiar_reparto)

    def imagen_interlocutor(pid):
        if pid == "fugitivo_ren" and not getattr(store, "flags", {}).get("ren_sin_peluca", False):
            return "viajera_coliseo1"
        if pid == "p":
            attrs = renpy.get_attributes("prota") or ("neutral",)
            nombre = "prota " + " ".join(attrs)
            return nombre if renpy.has_image(nombre) else "prota neutral"
        if pid == "destigio" and renpy.showing("destigio_asalto"):
            return "destigio_asalto"
        if pid == "karmilla":
            return "karmilla_alterada" if renpy.showing("karmilla_alterada") else "karmilla_civil"
        if renpy.has_image(pid + " neutral"):
            attrs = renpy.get_attributes(pid) or ("neutral",)
            nombre = pid + " " + " ".join(attrs)
            return nombre if renpy.has_image(nombre) else pid + " neutral"
        if renpy.has_image(pid + "1"):
            return pid + "1"
        return None

    def transformar_interlocutor(pid, x):
        inicio = store.posiciones_conversacion.get(pid, x - 18)
        store.posiciones_conversacion[pid] = x
        enanos = ("thrain", "artesano_enano", "aprendiz_distrito", "cliente_nessa_frascos", "ayudante_thrain", "cuidador_coliseo", "barquero_muelle")
        # Mismo aumento que Mira/Kael, conservando las proporciones de niños y enanos.
        escala = .574 if pid in ("milo_orfanato", "nico_orfanato") else .6396 if pid in enanos else .82
        hacia = "izquierda" if x >= config.screen_width / 2.0 else "derecha"
        giro = giro_sprite("prota" if pid == "p" else pid, hacia)
        # Los centros pueden ser fraccionarios; ATL interpreta float como
        # proporción de pantalla. absolute conserva estas coordenadas en píxeles.
        return sprite_conversacion(absolute(x), absolute(inicio), escala, giro)

    def mostrar_interlocutor(pid, event, interact=True, **kwargs):
        if event != "begin" or not interact or store.combate_actual is not None:
            return
        if pid == "viajera_coliseo":
            pid = "fugitivo_ren"
        imagen = imagen_interlocutor(pid)
        if not imagen:
            return
        renpy.hide_screen("notify")
        # No reintroducir personajes que el guion ya ocultó al salir de escena.
        for previo in list(store.reparto_conversacion):
            if previo != pid and not renpy.showing(etiqueta_interlocutor(previo)):
                store.reparto_conversacion.remove(previo)
                store.imagenes_conversacion.pop(previo, None)
                store.posiciones_conversacion.pop(previo, None)
        anterior = pid in store.reparto_conversacion
        if anterior:
            store.reparto_conversacion.remove(pid)
        store.reparto_conversacion.append(pid)
        store.imagenes_conversacion[pid] = imagen
        while len([p for p in store.reparto_conversacion if p != "p"]) > 3:
            saliente = next(p for p in store.reparto_conversacion if p != "p")
            renpy.hide(etiqueta_interlocutor(saliente))
            store.reparto_conversacion.remove(saliente)
            store.imagenes_conversacion.pop(saliente, None)
            store.posiciones_conversacion.pop(saliente, None)
        # Kael escucha aunque su siguiente línea aún no haya llegado.
        if store.kael_presente_dialogo and "p" not in store.reparto_conversacion:
            store.reparto_conversacion.insert(0, "p")
            store.imagenes_conversacion["p"] = imagen_interlocutor("p")
        companeros = ("mira", "dorian", "wren", "theron", "elyra", "sable")
        # Respetar compañeros mostrados explícitamente antes de que hablen.
        for amigo in tuple(dict.fromkeys(companeros + tuple(store.puesta_dialogo))):
            if amigo not in store.reparto_conversacion and any(renpy.showing(tag) for tag in (amigo, amigo + "1", amigo + "_escena")):
                store.reparto_conversacion.append(amigo)
                store.imagenes_conversacion[amigo] = imagen_interlocutor(amigo)
        while len([p for p in store.reparto_conversacion if p != "p"]) > 3:
            saliente = next((p for p in store.reparto_conversacion if p not in (pid, "p") and p not in store.puesta_dialogo), None)
            if saliente is None:
                break
            renpy.hide(etiqueta_interlocutor(saliente))
            store.reparto_conversacion.remove(saliente)
            store.imagenes_conversacion.pop(saliente, None)
            store.posiciones_conversacion.pop(saliente, None)
        # El reparto conserva la recencia para retirar participantes antiguos.
        # Las imágenes conservan el orden de entrada: hablar cambia la capa,
        # sin intercambiar los puntos de los personajes presentes.
        orden = [p for p in store.imagenes_conversacion if p in store.reparto_conversacion]
        posiciones = posiciones_reparto_dialogo(orden)
        for participante in orden:
            for tag in (participante, participante + "1", participante + "_escena"):
                renpy.hide(tag)
        for tag in ("npc_sprite", "npc_ciudad", "prota_ciudad", "prota1", "prota_sprite"):
            renpy.hide(tag)
        for indice, participante in enumerate(orden):
            renpy.show(store.imagenes_conversacion[participante],
                tag=etiqueta_interlocutor(participante),
                at_list=[transformar_interlocutor(participante, posiciones[participante])],
                zorder=20 if participante == pid else 8 + indice)

    def posiciones_reparto_dialogo(reparto):
        companeros = ("mira", "dorian", "wren", "theron", "elyra", "sable")
        externos = [pid for pid in reparto if pid != "p" and pid not in companeros]
        aliados = [pid for pid in reparto if pid in companeros]
        mitad = config.screen_width / 2.0
        izquierda = externos if externos else aliados
        derecha = (aliados if externos else []) + (["p"] if "p" in reparto else [])
        posiciones = {}
        # Centros equidistantes, incluyendo el margen hasta ambos límites.
        # Funciona con cualquier tamaño de grupo, sin casillas por personaje.
        for inicio, grupo in ((0.0, izquierda), (mitad, derecha)):
            paso = mitad / (len(grupo) + 1)
            for indice, participante in enumerate(grupo, 1):
                posiciones[participante] = inicio + paso * indice
        # Las escenas con una puesta explícita conservan sus lados narrativos.
        posiciones.update(store.puesta_dialogo)
        return posiciones

    for _pid, _personaje in list(vars(store).items()):
        if isinstance(_personaje, renpy.character.ADVCharacter) and imagen_interlocutor(_pid):
            _personaje.display_args = dict(_personaje.display_args)
            _personaje.display_args["callback"] = _dialogo_functools.partial(mostrar_interlocutor, _pid)
    for _pid, _personaje in PERSONAJES_TRANSEUNTES.items():
        _personaje.display_args = dict(_personaje.display_args)
        _personaje.display_args["callback"] = _dialogo_functools.partial(mostrar_interlocutor, _pid)

    def limpiar_reparto_nodo():
        if renpy.get_screen("nodo_screen") or renpy.get_screen("descanso_cueva_mira"):
            limpiar_reparto()
    config.interact_callbacks.append(limpiar_reparto_nodo)
