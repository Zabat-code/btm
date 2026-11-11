# El interlocutor siempre está visible; participantes anteriores quedan detrás.
default reparto_conversacion = []
default imagenes_conversacion = {}
default posiciones_conversacion = {}
default puesta_dialogo = {}
default kael_presente_dialogo = True
default prioridades_dialogo = {}
default dialogo_ilustrado = False
default interlocutor_nodo_actual = None

transform sprite_conversacion(x=320, inicio=302, escala=.82, giro=1.0, alto=10, ancla=0., recorte=None, duracion=.16):
    crop recorte
    zoom escala xzoom giro xanchor .5 yanchor ancla ypos alto
    xpos inicio
    ease duracion xpos x

# Instalar después de las declaraciones image (prioridad predeterminada 500).
init 600 python:
    import functools as _dialogo_functools
    import math as _dialogo_math
    from collections import Counter as _DialogoCounter
    _perfiles_dialogo = {}
    _pesos_sentencias_dialogo = {}
    _interlocutores_conocidos = []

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
                store.prioridades_dialogo.clear()
                store.interlocutor_nodo_actual = None
                if "resetear_boca_npc" in globals():
                    resetear_boca_npc()
                if "resetear_mira_piloto" in globals():
                    resetear_mira_piloto()
    config.scene_callbacks.append(limpiar_reparto)

    def imagen_interlocutor(pid):
        if pid == "fugitivo_ren" and not getattr(store, "flags", {}).get("ren_sin_peluca", False):
            return "viajera_coliseo1"
        if pid == "p":
            attrs = renpy.get_attributes("prota") or ("neutral",)
            nombre = "prota " + " ".join(attrs)
            return nombre if renpy.has_image(nombre) else "prota neutral"
        if pid in ("destigio", "forastero") and renpy.showing("destigio_asalto"):
            return "destigio_asalto"
        if pid == "karmilla":
            return "karmilla_alterada" if renpy.showing("karmilla_alterada") else "karmilla_civil"
        # `has_image` sin exact=True acepta prefijos: un sprite simple puede
        # fingir que soporta el atributo neutral y fallar al mostrarse.
        if renpy.has_image(pid + " neutral", exact=True):
            attrs = renpy.get_attributes(pid) or ("neutral",)
            nombre = pid + " " + " ".join(attrs)
            return nombre if renpy.has_image(nombre, exact=True) else pid + " neutral"
        if renpy.has_image(pid + "1", exact=True):
            return pid + "1"
        return None

    def perfil_interlocutor(pid):
        imagen = store.imagenes_conversacion.get(pid) or imagen_interlocutor(pid)
        tag = imagen.split()[0]
        enanos = ("thrain", "artesano_enano", "aprendiz_distrito", "cliente_nessa_frascos", "ayudante_thrain", "cuidador_coliseo", "barquero_muelle")
        escala = .46 if pid == "milo_orfanato" else .574 if pid == "nico_orfanato" else .6396 if pid in enanos else .82
        clave = (tag, bool(getattr(store, "dev_placeholders_activos", False)), escala)
        if clave in _perfiles_dialogo:
            return _perfiles_dialogo[clave]
        # Medir todas las expresiones de la misma figura una sola vez. Así
        # ojos/boca no modifican su tamaño ni su casilla durante la conversación.
        nombres = [n for n in renpy.list_images() if n.split()[0] == tag]
        superficies = []
        for nombre in nombres:
            figura = renpy.get_registered_image(nombre)
            superficie = renpy.load_surface(figura) if isinstance(figura, renpy.display.im.ImageBase) else renpy.render_to_surface(figura, resize=True)
            superficies.append(superficie)
        margen = 12
        disponible = config.screen_width / 2.0 - 2 * margen
        for _intento in range(3):
            limites = []
            for superficie in superficies:
                w, h = superficie.get_size()
                alto = min(h, int(_dialogo_math.ceil((config.screen_height - 150.0) / escala)))
                rect = superficie.subsurface((0, 0, w, alto)).get_bounding_rect(min_alpha=16)
                if rect.width:
                    limites.append((rect.left, rect.right, alto))
            if not limites:
                limites = [(0, superficies[0].get_width(), superficies[0].get_height())]
            izquierda = min(r[0] for r in limites)
            derecha = max(r[1] for r in limites)
            alto = max(r[2] for r in limites)
            ancho = derecha - izquierda
            nueva = min(escala, disponible / ancho)
            if abs(nueva - escala) < .0001:
                break
            escala = nueva
        # La zona superior solo sirve para medir la silueta y respetar su mitad.
        # Conservar toda la altura: durante entradas y menús sin caja de texto,
        # el cuerpo continúa detrás de la UI y del borde inferior de pantalla.
        alto_completo = max(superficie.get_height() for superficie in superficies)
        perfil = ((izquierda, 0, ancho, alto_completo), escala, ancho * escala)
        _perfiles_dialogo[clave] = perfil
        return perfil

    def transformar_interlocutor(pid, x):
        recorte, escala, ancho = perfil_interlocutor(pid)
        nuevo = pid not in store.posiciones_conversacion
        # Kael entra desde la derecha; los interlocutores desde la izquierda.
        # Una reubicación conserva la última posición y no reinicia la entrada.
        inicio = store.posiciones_conversacion.get(pid,
            config.screen_width + ancho if pid == "p" else -ancho)
        store.posiciones_conversacion[pid] = x
        hacia = "izquierda" if x >= config.screen_width / 2.0 else "derecha"
        giro = giro_sprite("prota" if pid == "p" else pid, hacia)
        # Los centros pueden ser fraccionarios; ATL interpreta float como
        # proporción de pantalla. absolute conserva estas coordenadas en píxeles.
        return sprite_conversacion(absolute(x), absolute(inicio), escala, giro,
            alto=absolute(140 if pid == "milo_orfanato" else 10),
            recorte=recorte, duracion=.5 if nuevo else .16)

    def preparar_prioridad_dialogos(lineas=None):
        if store.prioridades_dialogo:
            return
        if lineas is not None:
            pesos = dict(_DialogoCounter(voz for voz, texto in lineas if voz != "_"))
        else:
            pesos = _pesos_sentencias_dialogo.get(renpy.get_filename_line(), {})
        # Se fija al comenzar el diálogo, sin contar de nuevo cada intervención.
        store.prioridades_dialogo.update(pesos)

    def presentar_reparto_dialogo(hablante):
        orden = [p for p in store.imagenes_conversacion if p in store.reparto_conversacion]
        posiciones = posiciones_reparto_dialogo(orden)
        for participante in orden:
            for tag in (participante, participante + "1", participante + "_escena"):
                renpy.hide(tag)
        for tag in ("npc_sprite", "npc_ciudad", "prota_ciudad", "prota1", "prota_sprite"):
            renpy.hide(tag)
        for indice, participante in enumerate(orden):
            imagen = store.imagenes_conversacion[participante]
            if "imagen_boca_npc" in globals():
                imagen = imagen_boca_npc(participante, imagen)
            elif "imagen_mira_piloto" in globals():
                imagen = imagen_mira_piloto(participante, imagen)
            renpy.show(imagen,
                tag=etiqueta_interlocutor(participante),
                at_list=[transformar_interlocutor(participante, posiciones[participante])],
                zorder=20 if participante == hablante else 8 + indice)

    def iniciar_conversacion_nodo(npc):
        # La pantalla del nodo ya retornó: quedan fuera NPCs, flechas y botones.
        renpy.scene()
        renpy.show(NODOS[store.current_node]["bg"])
        store.interlocutor_nodo_actual = npc
        pid = "fugitivo_ren" if npc == "viajera_coliseo" else npc
        for participante in ("p", pid):
            imagen = imagen_interlocutor(participante)
            if imagen and (participante != "p" or store.kael_presente_dialogo):
                store.reparto_conversacion.append(participante)
                store.imagenes_conversacion[participante] = imagen
        presentar_reparto_dialogo(pid)
        # Presentar un frame antes de que el callback del primer diálogo
        # vuelva a mostrar los sprites; sin interacción la entrada se cancela.
        # La pausa es interrumpible para respetar avance y saltado del jugador.
        if store.reparto_conversacion:
            renpy.pause(.5, hard=False)

    def mostrar_interlocutor(pid, event, interact=True, **kwargs):
        if event == "end" and "resetear_boca_npc" in globals():
            resetear_boca_npc()
        if event in ("slow_done", "interact", "end") and pid == "mira":
            # Al terminar la revelación ya no se simula voz. Se permite el
            # idle/parpadeo únicamente si una capa alineada fue instalada.
            if getattr(store, "mira_piloto_hablante", None) == "mira":
                store.mira_piloto_estado = "idle" if event == "slow_done" else "neutral"
                if event == "end":
                    resetear_mira_piloto()
                presentar_reparto_dialogo("mira")
            return
        if event != "begin" or not interact or store.combate_actual is not None or store.dialogo_ilustrado:
            return
        if pid == "viajera_coliseo":
            pid = "fugitivo_ren"
        # Voces compartidas no son otro guardia entrando en la conversación.
        actual = store.interlocutor_nodo_actual
        if pid == "guardia_puerta" and actual in ("soldado", "guardia_muralla", "guardia_puerta_sur"):
            pid = actual
        elif pid == "soldada_coliseo" and actual in ("guardia_coliseo_izq", "guardia_coliseo_der"):
            pid = actual
        if "resetear_mira_piloto" in globals():
            resetear_mira_piloto()
        if "activar_boca_npc" in globals():
            activar_boca_npc(pid)
        imagen = imagen_interlocutor(pid)
        if not imagen:
            return
        if "resetear_mira_piloto" in globals() and pid == "mira":
            resetear_mira_piloto()
            # Sin ninguna capa no activar callbacks de animación ni redibujar
            # el reparto: el fallback debe conservar el comportamiento previo.
            if (mira_piloto_neutral(pid, imagen) and
                    (MIRA_PILOTO_BOCA_DISPONIBLE or MIRA_PILOTO_OJOS_DISPONIBLES)):
                store.mira_piloto_hablante = "mira"
                store.mira_piloto_estado = "hablando"
        preparar_prioridad_dialogos()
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
        for amigo in tuple(dict.fromkeys(companeros + tuple(store.puesta_dialogo) + tuple(_interlocutores_conocidos))):
            imagen_amigo = imagen_interlocutor(amigo)
            if not imagen_amigo or amigo == "p" and not store.kael_presente_dialogo:
                continue
            # A shared presentation tag is not evidence that every alias/person is present.
            if amigo not in store.reparto_conversacion and imagen_amigo.split()[0] in {im.split()[0] for im in store.imagenes_conversacion.values()}:
                continue
            if amigo not in store.reparto_conversacion and any(renpy.showing(tag) for tag in (amigo, amigo + "1", amigo + "_escena", imagen_amigo.split()[0])):
                store.reparto_conversacion.append(amigo)
                store.imagenes_conversacion[amigo] = imagen_amigo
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
        presentar_reparto_dialogo(pid)

    def posiciones_reparto_dialogo(reparto):
        companeros = ("mira", "dorian", "wren", "theron", "elyra", "sable")
        externos = [pid for pid in reparto if pid != "p" and pid not in companeros]
        aliados = [pid for pid in reparto if pid in companeros]
        mitad = config.screen_width / 2.0
        izquierda = externos if externos else aliados
        derecha = (aliados if externos else []) + (["p"] if "p" in reparto else [])
        posiciones = {}
        # Un personaje: punto central. Dos: principal hacia el centro de la
        # pantalla, segundo hacia el borde. Tres: tercero en el punto central.
        # El orden se fija por el peso de sus líneas; hablar solo cambia la capa.
        for inicio, grupo in ((0.0, izquierda), (mitad, derecha)):
            if not grupo:
                continue
            grupo = sorted(grupo, key=lambda p: -store.prioridades_dialogo.get(p, 0))
            semiancho = max(perfil_interlocutor(p)[2] for p in grupo) / 2.0
            minimo, maximo = 12 + semiancho, mitad - 12 - semiancho
            puntos = [mitad / 2.0] if len(grupo) == 1 else [maximo, minimo, mitad / 2.0]
            for indice, participante in enumerate(grupo):
                local = puntos[min(indice, 2)]
                posiciones[participante] = local if inicio == 0 else config.screen_width - local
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

init 999 python:
    _interlocutores_conocidos[:] = list(dict.fromkeys(
        "fugitivo_ren" if pid == "viajera_coliseo" else pid
        for pid, personaje in list(vars(store).items())
        if not pid.startswith("_") and isinstance(personaje, renpy.character.ADVCharacter)))
    # El AST del guion ya cargado incluye ramas/menús, sin volver a leer RPY ni
    # ejecutar opciones futuras. Estos pesos son datos de presentación.
    for _sentencia_dialogo in renpy.game.script.namemap.values():
        if isinstance(_sentencia_dialogo, renpy.ast.Label):
            _lineas_dialogo = []
            _sentencia_dialogo.get_children(_lineas_dialogo.append)
            _peso_dialogo = dict(_DialogoCounter(n.who for n in _lineas_dialogo
                if isinstance(n, renpy.ast.Say) and n.who and n.who_fast))
            for _linea_dialogo in _lineas_dialogo:
                _pesos_sentencias_dialogo[(_linea_dialogo.filename, _linea_dialogo.linenumber)] = _peso_dialogo
