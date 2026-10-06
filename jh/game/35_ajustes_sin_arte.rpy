# Ajustes de reglas y diálogos. No genera ni altera archivos de imagen.
default ultima_batalla_huida = False
default equipo_antes_wren = []
default reserva_antes_wren = []
default armas_equipo = {}

init 60 python:
    def reprogramar_reanimado(obj):
        b = store.combate_actual
        if not b:
            return
        # El reloj de un caído no acumula acciones. Vuelve después de la acción actual.
        ahora = getattr(getattr(b, "turno", None), "ctb", 0)
        obj.ctb = max(obj.ctb, ahora + ctb_delay(obj, "atacar"))
        obj.estados = {}

    def condiciones_trago():
        clave = (store.dia, store.bloque)
        n = store.flags.get("tragos_cantidad", 0) if store.flags.get("tragos_tanda") == clave else 0
        return max(1, precio_con_carisma(20) // 2), (0 if n == 0 else 2 ** min(n, 12))

    def consumir_trago():
        precio, costo = condiciones_trago()
        datos, hm, mm = asegurar_recursos("prota")
        if datos["hp"] <= 0:
            return "error", "Un personaje caído no puede beber."
        if store.oro < precio:
            return "error", "No tenés suficientes monedas."
        clave = (store.dia, store.bloque)
        if store.flags.get("tragos_tanda") != clave:
            store.flags["tragos_cantidad"] = 0
        store.flags["tragos_tanda"] = clave
        store.flags["tragos_cantidad"] = store.flags.get("tragos_cantidad", 0) + 1
        store.oro -= precio
        antes = datos["hp"]
        datos["hp"] = min(hm, antes + recuperacion_objeto("pocion", hm))
        datos["mp"] = max(0, datos["mp"] - costo)
        if costo and datos["mp"] == 0:
            return "desmayo", "La habitación gira. Marta aparta tu vaso y llama a alguien para ayudarte."
        return "bebida", "Recuperaste %d HP y gastaste %d PM. Salud %d/%d · PM %d/%d." % (datos["hp"]-antes, costo, datos["hp"], hm, datos["mp"], mm)

    def probabilidad_encuentro_nodo(nodo):
        return .85 if nodo == "bosque_gris" else prob_encuentro(.38)

    def contratar_wren():
        if store.oro < 50 or store.flags.get("wren_combates_restantes", 0) or store.flags.get("wren_reclutada") or store.caidos.get("wren",0):
            return False
        store.oro -= 50
        store.equipo_antes_wren = list(store.party_activa)
        store.reserva_antes_wren = list(store.party_reserva)
        desplazados = store.party_activa[1:]
        store.party_activa[:] = store.party_activa[:1] + ["wren"]
        for pid in desplazados:
            if pid not in store.party_reserva:
                store.party_reserva.append(pid)
        store.flags["wren_combates_restantes"] = 4
        return True

    def mision_wren_disponible():
        return store.flags.get("wren_reclutada", False) and store.dia > store.flags.get("wren_union_dia", store.dia)

    def cerrar_combate_wren(b):
        # Sólo una victoria/derrota resuelta cuenta; huir no agota el servicio.
        if not (b.ganada or b.perdida):
            return None
        if b.ganada and store.flags.get("mision_alraune") and store.current_node == "sendero_karmilla" and not store.flags.get("wren_dos_alraunes"):
            especies = list(store.flags.get("wren_especies", []))
            if len(especies) < 3:
                nuevos = [getattr(e, "db_id", e.nombre).split("_")[0] for e in b.enemies if not getattr(e,"jefe",False) and getattr(e,"db_id", "") not in ("alraune_medicinal",) and e.img not in ("soldado1","sable1","gorrak1","destigio1","occam1","hector1")]
                # Una especie nueva por combate: pide tres peleas, no una formación triple.
                for especie in nuevos:
                    if especie not in especies:
                        especies.append(especie)
                        break
                store.flags["wren_especies"] = especies
                actualizar_mision("wren_alraune", progreso="%d/3 clases de monstruos" % len(especies), objetivo="Busca el brote con Wren en el sendero." if len(especies)>=3 else "Gana combates contra tres clases diferentes de monstruos en el sendero.")
        restantes = store.flags.get("wren_combates_restantes", 0)
        if not restantes or not any(h.pid == "wren" for h in b.heroes):
            return None
        restantes -= 1
        store.flags["wren_combates_restantes"] = restantes
        if restantes:
            return None
        store.flags["wren_contrataciones"] = store.flags.get("wren_contrataciones", 0) + 1
        store.party_activa[:] = store.equipo_antes_wren
        # Conservar personas reclutadas mientras duraba el contrato.
        store.party_reserva[:] = list(dict.fromkeys(store.reserva_antes_wren + [p for p in store.party_reserva if p != "wren"]))
        return "reclutar" if store.flags["wren_contrataciones"] >= 3 else "retirada"

    def companeros_reclutados():
        return set(store.party_activa + store.party_reserva) - {"prota"} - ({"wren"} if store.flags.get("wren_combates_restantes", 0) else set())

    def victorias_gorrak():
        return store.flags.get("gorrak_victorias", 1 if store.flags.get("gorrak_derrotado") else 0)

    def arma_personaje(pid):
        return (store.arma_elegida or "manolimpia") if pid == "prota" else store.armas_equipo.get(pid, ARMAS_PERSONAJE.get(pid, (None, "manolimpia"))[1])

    def equipar_companero(pid, arma):
        if pid not in companeros_reclutados() or arma not in (["manolimpia"] + store.armas_poseidas):
            return
        store.armas_equipo[pid] = arma
        renpy.restart_interaction()

    # Evita recortar y cargar las mismas superficies de combate en cada interacción.
    _imagenes_combate_cache = {}
    _imagen_combate_original = imagen_combate
    def imagen_combate(img, ancho, alto):
        clave = (img, ancho, alto) if isinstance(img, str) else None
        if clave is None:
            return _imagen_combate_original(img, ancho, alto)
        if clave not in _imagenes_combate_cache:
            _imagenes_combate_cache[clave] = _imagen_combate_original(img, ancho, alto)
        return _imagenes_combate_cache[clave]

    config.overlay_screens.append("tinte_mundo")
    MANUAL_SECCIONES[:] = [(titulo, texto) for titulo,texto in MANUAL_SECCIONES if titulo not in ("Tandas y descanso", "Armas", "Combate CTB")]
    MANUAL_SECCIONES += [
        ("Tandas y descanso", "El día tiene mañana, tarde y noche. Esperar avanza una tanda; dormir lleva a la mañana siguiente. Tu habitación y el refugio son gratis. Una habitación de Marta cuesta 10 monedas; otros alojamientos, 1. Descansar recupera HP y PM de los vivos; no resucita."),
        ("Turnos y reanimación", "Cada acción permite usar un objeto. Reanimar no devuelve los turnos perdidos: el aliado vuelve a la cola del combate. La agilidad y el coste de la acción determinan el orden."),
        ("Bebidas de Marta", "Cada bebida cuesta la mitad de una poción y cura lo mismo. La primera de una tanda no gasta PM; después los costes son 2, 4, 8 y siguen duplicándose. Al agotarte, te llevan al refugio y despertás al día siguiente. Cambiar de tanda reinicia el contador."),
        ("Wren", "Su contrato cuesta 50 monedas y cubre cuatro combates resueltos con ella en el equipo. Huir no consume un combate. Tras tres contratos decide quedarse. Su misión personal puede empezar al día siguiente."),
        ("Armas y grupo", "Pulsá el nombre de un personaje en Grupo para desplegar sus armas. Los compañeros reclutados que estén en reserva cuentan para formar una expedición; contratar temporalmente a Wren no cuenta para el requisito de Elyra."),
        ("Ciudad y encargos", "Hablar con personas conocidas puede abrir nuevas visitas, senderos y conversaciones. Perrin intercambia botín por suministros y runas; Lía acepta materiales por armas. Los premios únicos de misión se entregan una sola vez.")]

screen tinte_mundo():
    zorder -20
    if not main_menu and combate_actual is None:
        if bloque == "noche":
            add Solid("#08112f66")
        elif bloque == "tarde":
            add Solid("#b7671815")

label despertar_por_alcohol:
    $ current_node = "barrio_refugiados"
    $ restaurar_grupo()
    $ avanzar_hasta_manana()
    $ dia_ciudadela += 1
    $ flags["tragos_cantidad"] = 0
    scene bg_barrio_refugiados
    show mira neutral at sprite_dialogo
    mira "La gente del bar te trajo anoche. Marta dijo que antes de otra ronda necesitabas una cama."
    p "¿Ya es mañana?"
    mira "Sí. Agua, comida y nada de competir con una botella."
    hide mira
    call evento_dia_ciudadela
    return

label wren_union_permanente:
    wren "Terminó el tercer contrato. Estuve haciendo cuentas. Me conviene seguir con ustedes."
    p "¿Eso significa que te unís?"
    wren "Significa que no vas a pagarme cada cuatro peleas. Los ingredientes raros del botín me los quedo. Los guardo en mi bolsa y podés revisar qué llevo. Tus documentos y las recompensas de encargos no entran en ese trato."
    p "De acuerdo."
    wren "Bien. Y no sonrías tanto. Todavía podés arruinar una venda."
    $ flags["wren_reclutada"] = True
    $ flags["wren_union_dia"] = dia
    $ agregar_companero("wren")
    $ agregar_diario("Después de tres contrataciones, Wren decidió quedarse. Acordamos reservar los ingredientes raros que necesite y hablar antes de utilizarlos.")
    return

label dialogo_familia_mira:
    if dia < 2:
        aldric "Mañana podemos sentarnos con más calma. Hoy Miranda y yo tenemos que ordenar unas cosas."
        return
    if not flags.get("cena_familia_mira", False):
        miranda "¿Vas a quedarte en la puerta? Hay un plato de más. Siempre lo hay."
        menu:
            "Quedarme a cenar":
                show mira neutral at sprite_dialogo
                "Aldric retira unos apuntes de la mesa y Miranda sirve un guiso. Mira intenta esconder una hoja corregida bajo el mantel."
                aldric "Cuando eras pequeño, venías a estudiar con Mira y los dos terminaban construyendo fortalezas con mis libros."
                mira "Eran ejercicios de arquitectura."
                miranda "Con hambre. La arquitectura siempre terminaba en la cocina."
                p "Me acuerdo del ruido de esa olla. Podíamos reconocerlo desde la calle."
                "Miranda baja un momento la mirada hacia las marcas del mango."
                miranda "Hay cosas que se quedan en una casa. Aunque sus chicos crezcan."
                aldric "Eso intento enseñar: saber cosas también sirve para cuidar lo que tenés cerca."
                $ flags["cena_familia_mira"] = True
                $ restaurar_grupo()
                $ modificar_afinidad("mira", 3)
                $ agregar_diario("Cenamos con Mira, Miranda y Aldric. Recordamos las tardes de estudio y las pequeñas costumbres de su casa.")
            "Otro día":
                miranda "Otro día, entonces. La puerta sigue siendo la misma."
        return
    menu:
        "¿Cómo se conocieron?":
            aldric "Miranda vino a corregir una receta que yo había copiado mal."
            miranda "Tres veces. El papel no estaba enfermo, pero él insistía en recetarle tinta."
            aldric "A la cuarta traje flores."
            miranda "Y una receta legible. Por fin."
        "¿Mira siempre quiso curar?":
            miranda "Primero quiso curar una taza rota. Le puso una venda."
            aldric "Todavía tenemos la taza."
        "Buenas noches":
            pass
    return

init 80 python:
    def migrar_ajustes_sin_arte():
        if store.flags.get("wren_reclutada"):
            store.flags.setdefault("wren_contrataciones",3)
            store.flags.setdefault("wren_union_dia", store.dia-1)
        if not store.flags.get("wren_habla_ralf") and not store.flags.get("wren_medicina_preparada"):
            anterior = store.diario_misiones_secundarias.get("wren_alraune")
            if anterior and not mision_wren_disponible():
                store.diario_misiones_secundarias.pop("wren_alraune", None)
                store.flags["mision_alraune"] = False
        # Los guardados anteriores guardaban el spoiler aunque Tobbin no lo dijera.
        for i,ev in enumerate(store.DIARIO_EVENTOS):
            texto = texto_diario(ev)
            if texto == "La secta recluta en las costas. Morwena es la líder.":
                store.DIARIO_EVENTOS[i] = {"texto":"Se rumorea que una secta secuestra viajeros. Nadie ha identificado a su líder; se habla de cuervos.", "tipo":"rumor"}
        if not store.flags.get("elyra_carta_hernes"):
            store.flags["mision_hernes"] = False

    def equipar_prota_mochila(arma):
        equipar_arma(arma)
        renpy.restart_interaction()

    _item_batalla_pre_runas = usar_item_batalla
    def usar_item_batalla(item, objetivo):
        if not item.startswith("runa_"):
            return _item_batalla_pre_runas(item, objetivo)
        elemento = item.removeprefix("runa_")
        if elemento not in ("fuego","agua","tierra","aire","luz","sombra") or store.inventario.get(item,0) <= 0:
            return False, "No queda esa runa."
        if not objetivo or not objetivo.vivo or not objetivo.es_enemigo:
            return False, "La runa necesita un enemigo como objetivo."
        b = store.combate_actual
        actor = b.turno
        dano, absorbido = dano_magico(actor, objetivo, 16, elemento)
        if dano > 0:
            objetivo.recibir_dano(dano, actor)
            aplicar_estado_elemental(objetivo, elemento, {"fuego":"quemadura","agua":"mojado","tierra":"pesado","aire":"desorientado","sombra":"maldicion"}.get(elemento))
        store.inventario[item] -= 1
        audio_sfx("potion", .55)
        return True, "Invocación de %s: %s %s." % (elemento, objetivo.nombre, "absorbe la energía" if absorbido else "recibe %d de daño" % max(0,dano))

    MANUAL_SECCIONES.append(("Runas elementales", "Perrin intercambia materiales por runas de los seis elementos. En combate, Objeto permite invocar su elemento contra un enemigo. No gasta PM; consume una runa y una acción. Respeta las anulaciones y absorciones del enemigo."))


init 85 python:
    def restaurar_grupo_temporal(anterior):
        store.party_activa[:] = [p for p in anterior if p != "wren" or store.flags.get("wren_reclutada") or store.flags.get("wren_combates_restantes",0)]

    def restaurar_equipo_arco(anterior):
        restaurar_grupo_temporal(anterior[0])
        store.party_reserva[:] = list(dict.fromkeys(anterior[1] + [p for p in store.party_reserva if p != "wren" or store.flags.get("wren_reclutada")]))

    def enemigo_humano(e):
        return e.img in ("soldado1", "sable1", "gorrak1", "destigio1", "occam1", "hector1") or getattr(e,"db_id","").startswith(("arena_","bandido_","ladron_","sectario_"))

init 90 python:
    ORIENTACION_SPRITES = {"prota":"izquierda", "dorian":"izquierda", "mira":"derecha"}
    def giro_sprite(pid, hacia):
        base = ORIENTACION_SPRITES.get(pid, "frente")
        return -1.0 if base != "frente" and base != hacia else 1.0

    def escala_sprite_civil(pid):
        return .312 if pid in ("thrain", "artesano_enano") else .40

transform sprite_dialogo_orientado(pid, hacia="derecha"):
    zoom escala_sprite_civil(pid)
    xzoom giro_sprite(pid, hacia)
    xanchor .5 yanchor 1.0
    xpos 280 ypos 720

transform pulso_impacto:
    alpha .8
    linear .18 alpha 0.0

screen impacto_combate(es_enemigo=True):
    zorder 12
    add Solid("#fff1c388") xpos (30 if es_enemigo else 620) ypos 210 xsize 520 ysize 230 at pulso_impacto
    timer .2 action Hide("impacto_combate")

# Wren conserva los ingredientes raros acordados; nunca toma llaves ni documentos de misión.
default bolsa_ingredientes_wren = {}
init 95 python:
    OBJETOS_RAROS_WREN = {"material_raro", "fragmento_alma", "hierba_lunar", "savia_eterea", "planta_alraune", "cristal_espiritual"}
    def recibir_botin_combate(item, cantidad):
        if store.flags.get("wren_reclutada") and item in OBJETOS_RAROS_WREN:
            anterior = store.bolsa_ingredientes_wren.get(item,0)
            store.bolsa_ingredientes_wren[item] = anterior + cantidad
            return cantidad
        return agregar_item_limitado(item,cantidad)

    def esencia_disponible_wren():
        return store.inventario.get("planta_alraune",0) + store.bolsa_ingredientes_wren.get("planta_alraune",0)

    def consumir_esencia_wren():
        if store.bolsa_ingredientes_wren.get("planta_alraune",0):
            store.bolsa_ingredientes_wren["planta_alraune"] -= 1
        else:
            store.inventario["planta_alraune"] -= 1
