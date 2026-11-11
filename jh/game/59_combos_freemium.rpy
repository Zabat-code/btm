# Sinergias iniciales: aprendizaje permanente a 15 de afinidad.
init 190 python:
    COMBOS_FREEMIUM = [
        {"id":"kael_sable_escuela", "miembros":["prota","sable"], "nombre":"Lección de Acero", "tipo":"freemium", "tier":1, "costos":{"prota":8,"sable":4}},
        {"id":"kael_theron_comparacion", "miembros":["prota","theron"], "nombre":"Acero y Magia", "tipo":"freemium", "tier":1, "costos":{"prota":6,"theron":8}},
        {"id":"kael_elyra_objetos", "miembros":["prota","elyra"], "nombre":"Doble Encantamiento", "tipo":"freemium", "tier":1, "costos":{"prota":0,"elyra":6}},
        {"id":"kael_wren_prisa", "miembros":["prota","wren"], "nombre":"Preparados para Todo", "tipo":"freemium", "tier":1, "costos":{"prota":4,"wren":10}},
    ]
    COMBOS_FREEMIUM_IDS = {c["id"] for c in COMBOS_FREEMIUM}
    COMBOS_INICIALES.extend(COMBOS_FREEMIUM)
    RUNAS_COMBO_ELYRA = {"runa_" + e for e in ("fuego","agua","tierra","aire","luz","sombra")}
    ESTADOS_RUNA_COMBO = {"fuego":"quemadura","agua":"mojado","tierra":"pesado","aire":"desorientado","sombra":"maldicion"}
    REMEDIOS_COMBO_ELYRA = ("veneno","quemadura","sangrado","ceguera","fangoso")

    def objetivos_combo_elyra(item):
        if item in RUNAS_COMBO_ELYRA:
            return asalto_objetivos_directos()
        if item == "pocion":
            return [h for h in heroes_vivos() if h.hp > 0 and h.hp < h.hp_max]
        if item == "antidoto":
            return [h for h in heroes_vivos() if h.hp > 0 and any(e in h.estados for e in REMEDIOS_COMBO_ELYRA)]
        return []

    def objetos_combo_elyra(elyra):
        # Lista positiva: nunca admite tónicos, baterías u otros objetos futuros.
        return [it for it in sorted(RUNAS_COMBO_ELYRA) + ["pocion","antidoto"]
                if store.inventario.get(it, 0) > 0
                and elyra.mp >= (8 if it in RUNAS_COMBO_ELYRA else 6)
                and objetivos_combo_elyra(it)]

    def cancelar_combo_freemium(mensaje="Combo cancelado; no se gastan PM ni turnos."):
        store.combate_actual.combo_ejecutado = False
        return mensaje

    def pagar_combo_freemium(combo, participantes, actor, costos=None):
        costos = costos or combo["costos"]
        if any(participantes[pid].mp < costo for pid,costo in costos.items()):
            return False
        for pid,costo in costos.items():
            h = participantes[pid]
            h.usar_mp(costo)
            if h is not actor:
                h.turnos_combo_pendientes = 1
        store.combate_actual.combo_ejecutado = True
        return True

    def mostrar_paso_combo(actor, mensaje):
        actor.pose_arte = "ataque"
        store.combate_actual.mensaje = mensaje
        renpy.pause(.18)
        actor.pose_arte = "base"

    def golpe_fisico_combo(actor, objetivo, critico):
        antes = objetivo.hp
        dano = calcular_dano(actor, objetivo)
        if dano > 0:
            objetivo.impacto_critico = critico
            objetivo.recibir_dano(int(dano * 1.5) if critico else dano, actor)
        mostrar_paso_combo(actor, "%s: %s — %d de daño%s." % (actor.nombre, objetivo.nombre, antes-objetivo.hp, " crítico" if critico and dano > 0 else ""))
        return antes-objetivo.hp

    def aplicar_uso_combo_elyra(item, objetivo, elyra):
        if item == "pocion":
            real = objetivo.curar(recuperacion_objeto("pocion", objetivo.hp_max))
            return "%s recupera %d PV." % (objetivo.nombre, real)
        if item == "antidoto":
            curar_estados_obj(objetivo, "remedio")
            return "%s recibe el antídoto." % objetivo.nombre
        elemento = item[len("runa_"):]
        dano, absorbido = dano_magico(elyra, objetivo, 16, elemento)
        if dano > 0:
            objetivo.impacto_critico = False
            objetivo.recibir_dano(dano, elyra)
            estado = ESTADOS_RUNA_COMBO.get(elemento)
            aplicado = bool(estado and objetivo.vivo and aplicar_estado_obj(objetivo, estado))
            return "%s recibe %d de daño%s." % (objetivo.nombre, dano, " + " + estado if aplicado else "")
        return "%s %s la runa." % (objetivo.nombre, "absorbe" if absorbido else "anula")

    def ejecutar_combo_objetos_elyra(combo, participantes, actor):
        elyra = participantes["elyra"]
        objetos = objetos_combo_elyra(elyra)
        b = store.combate_actual
        if b.auto:
            previo = getattr(actor, "ultimo_comando", {}).get("detalle") or {}
            item = previo.get("item") if previo.get("item") in objetos else objetos[0]
        else:
            item = renpy.call_screen("battle_combo_elyra_objetos", actor=actor, elyra=elyra)
        if item not in objetos_combo_elyra(elyra):
            return cancelar_combo_freemium()
        pantalla = "battle_target" if item in RUNAS_COMBO_ELYRA else "battle_ally_target"
        objetivo = elegir_objetivo_combate(actor, objetivos_combo_elyra(item), pantalla)
        if objetivo is None:
            return cancelar_combo_freemium()
        costos = {"prota":0, "elyra":8 if item in RUNAS_COMBO_ELYRA else 6}
        if item not in objetos_combo_elyra(elyra) or objetivo not in objetivos_combo_elyra(item) or not pagar_combo_freemium(combo, participantes, actor, costos):
            return cancelar_combo_freemium("El objeto o los participantes ya no están disponibles.")
        combo_animar(combo, participantes, [objetivo])
        store.inventario[item] -= 1
        # La repetición automática recuerda el objeto, además de la técnica.
        actor.ultimo_comando = dict(getattr(actor, "ultimo_comando", {}) or {}, detalle=dict(combo, item=item))
        resultado = [aplicar_uso_combo_elyra(item, objetivo, elyra)]
        mostrar_paso_combo(elyra, "Primer uso: " + resultado[0])
        objetivos = objetivos_combo_elyra(item)
        if objetivos:
            b.mensaje = "Segundo uso: elige objetivo. Cancelar termina el combo ya pagado."
            segundo = elegir_objetivo_combate(actor, objetivos, pantalla)
            if segundo in objetivos_combo_elyra(item):
                resultado.append(aplicar_uso_combo_elyra(item, segundo, elyra))
                mostrar_paso_combo(elyra, "Segundo uso: " + resultado[-1])
            else:
                resultado.append("Segundo uso omitido.")
        else:
            resultado.append("No queda un objetivo válido para el segundo uso.")
        return "Doble Encantamiento: " + " / ".join(resultado)

    def ejecutar_combo_freemium(elegido, actor):
        combo = next(c for c in COMBOS_FREEMIUM if c["id"] == elegido["id"])
        participantes = participantes_combo_inicial(combo, actor)
        if participantes is None:
            return cancelar_combo_freemium("Faltan participantes disponibles o PM suficientes.")
        cid = combo["id"]
        if cid == "kael_elyra_objetos":
            return ejecutar_combo_objetos_elyra(combo, participantes, actor)
        if cid == "kael_wren_prisa":
            pagar_combo_freemium(combo, participantes, actor)
            combo_animar(combo, participantes, heroes_vivos())
            for h in heroes_vivos():
                aplicar_estado_obj(h, "prisa", 3)
            return "Preparados para Todo: Prisa durante tres acciones de cada aliado. Sin objetos; un turno de [player_name!q] y Wren."
        objetivos = asalto_objetivos_directos()
        objetivo = elegir_objetivo_combate(actor, objetivos, "battle_target") if objetivos else None
        if objetivo not in asalto_objetivos_directos():
            return cancelar_combo_freemium()
        pagar_combo_freemium(combo, participantes, actor)
        combo_animar(combo, participantes, [objetivo])
        kael = participantes["prota"]
        if cid == "kael_sable_escuela":
            total = 0
            for pid,critico in (("sable",True),("sable",True),("prota",False),("prota",False)):
                if not objetivo.vivo or objetivo.hp <= 0:
                    break
                total += golpe_fisico_combo(participantes[pid], objetivo, critico)
            return "Lección de Acero: %d de daño. Sable golpea dos veces con críticos y [player_name!q] lo imita con dos golpes normales." % total
        fisico = golpe_fisico_combo(kael, objetivo, True)
        magia_kael = MAGIA_PROTA[store.player_don][0]
        estado = magia_kael.get("estado")
        if fisico > 0 and objetivo.vivo and estado and afinidad_elemental_obj(objetivo, magia_kael["elemento"]) not in ("nulo","absorbe") and renpy.random.random() < .65:
            aplicar_estado_obj(objetivo, estado)
        theron = participantes["theron"]
        magico, hechizos = 0, 0
        for i in range(2):
            if not objetivo.vivo or objetivo.hp <= 0:
                break
            antes = objetivo.hp
            mensaje = ejecutar_magia(theron, dict(MAGIAS["theron"][0], mp=0), objetivo)
            magico += antes-objetivo.hp
            hechizos += 1
            mostrar_paso_combo(theron, "Theron, hechizo %d: %s" % (i+1, mensaje))
        # Solo compara muestras completas: evita atribuir victorias por rematar.
        if hechizos == 2 and objetivo.vivo and store.flags.get("theron_combo_muestras", 0) < 20:
            store.flags["theron_combo_muestras"] = store.flags.get("theron_combo_muestras", 0) + 1
            store.flags["theron_combo_fisico"] = store.flags.get("theron_combo_fisico", 0) + fisico
            store.flags["theron_combo_magico"] = store.flags.get("theron_combo_magico", 0) + magico
        return "Acero y Magia: [player_name!q] causa %d y Theron %d de daño neto. Un turno de ambos." % (fisico, magico)

    def puede_aprender_combo_freemium(pid):
        combo = next((c for c in COMBOS_FREEMIUM if pid in c["miembros"]), None)
        disponible = pid in store.party_activa or pid in store.party_reserva
        return bool(combo and disponible and companero_disponible_historia(pid)
                    and combo["id"] not in store.tecnicas_desbloqueadas
                    and store.afinidad.get(pid, 0) >= 15
                    and not store.caidos.get(pid, 0) and not store.flags.get(pid + "_muerto", False)
                    and (not store.flags.get("ataque_aldea", False) or store.flags.get("llegada_ciudadela", False))
                    and (pid != "theron" or store.player_don))

    def charla_combo_freemium_pendiente(pid):
        return puede_aprender_combo_freemium(pid) or (pid == "theron"
                and "kael_theron_comparacion" in store.tecnicas_desbloqueadas
                and store.flags.get("theron_combo_muestras", 0) >= 20
                and not store.flags.get("theron_combo_conclusion", False))

screen battle_combo_elyra_objetos(actor, elyra):
    style_prefix "combate_don"
    modal True
    zorder 25
    default _action_info = None
    frame:
        xpos 24 ypos 175 xsize 566 ysize 365
        background marco_combate_don(566,365)
        padding (20,18)
        vbox:
            spacing 6
            text localize_presentation("Doble Encantamiento") color acento_interfaz_combate() size 24
            viewport:
                xsize 526 ysize 246 mousewheel True draggable True
                vbox:
                    spacing 3
                    for item in objetos_combo_elyra(elyra):
                        fixed:
                            xsize 526 ysize 38
                            textbutton localize_presentation(nombre_item_visible(item)):
                                id ('elyra-item-'+item)
                                action Return(item)
                                hovered SetScreenVariable('_action_info',ayuda_objeto_elyra(actor,elyra,item))
                                text_size 18
                                xfill True
                                ysize 38
            textbutton ayuda_idioma("Cancelar sin gastar","Cancel without spending") action Return(False) text_size 18 xfill True ysize 34
    use battle_action_help(_action_info,ayuda_idioma("Una unidad, dos usos: señala el objeto para ver su coste y efecto.","One unit, two uses: point to an item to see its cost and effect."))
    key "game_menu" action Return(False)

label aprender_combo_freemium(npc):
    if puede_aprender_combo_freemium(npc):
        $ _combo_aprendido = next(c for c in COMBOS_FREEMIUM if npc in c["miembros"])
        $ tecnicas_desbloqueadas.append(_combo_aprendido["id"])
        $ iniciar_conversacion_nodo(npc)
        if npc == "sable":
            sable "Usas las armas de una forma un poco desconectada. Intentas que todas peleen como tú, como los caballeros cuando entrenan."
            p "Bram me enseñó cómo funcionan. Pero supongo que entenderlas no es lo mismo que dominarlas."
            sable "Adáptate tú al arma. La elegancia de un arco y el balanceo de un hacha piden movimientos distintos."
            sable "La mejor práctica está en el campo de batalla. Cuando veamos una oportunidad, daré dos golpes; tú copiarás lo que haga."
            p "Con un enemigo delante, será difícil olvidarlo."
            sable "Y más difícil para él ignorarnos. Pero tendremos que dedicarle nuestro turno los dos."
            "Combo aprendido: Lección de Acero. [player_name!q]: 8 PM; Sable: 4 PM. Dos críticos de Sable y dos golpes normales de [player_name!q]."
        elif npc == "theron":
            theron "Usas poco tu Don. La magia puede hacer mucho daño sin acercarte al enemigo."
            p "Un golpe no gasta magia y sale rápido. Y si el enemigo anula mi Don, me quedo con una mano vacía."
            theron "Entonces comprobémoslo. Tú darás un golpe imbuido y yo lanzaré dos hechizos."
            theron "Con cien muestras podríamos llegar a un veredicto."
            p "¿Cien? Empieza con veinte comparaciones completas y luego hablamos."
            theron "Hecho. Tú golpeas primero; yo pruebo mi magia después."
            "Combo aprendido: Acero y Magia. [player_name!q]: 6 PM; Theron: 8 PM. Un crítico imbuido y dos hechizos básicos de Theron; un turno de ambos."
        elif npc == "elyra":
            p "Siempre busco lo mismo en la mochila cuando las cosas se complican. Ojalá pudiera hacer que rindiera más."
            elyra "Puedo imbuir un objeto y repartir su efecto en dos usos. Sobre todo una runa: su magia se presta muy bien."
            p "¿Una sola runa y dos invocaciones?"
            elyra "Sí. Elige el objetivo de cada una. Su estado prenderá siempre que el enemigo admita ese elemento y ese efecto."
            elyra "También sirve para una poción o un antídoto. Los tónicos, las baterías y los estimulantes no: no puedo duplicar esa energía ni una reanimación."
            p "Entonces guardamos una unidad y actuamos juntos."
            elyra "Una unidad, mi magia y un turno de cada uno. Si ya usamos la primera mitad, cancelar la segunda no devuelve lo gastado."
            "Combo aprendido: Doble Encantamiento. [player_name!q]: 0 PM; Elyra: 6 PM con poción o antídoto, 8 PM con runa."
        elif npc == "wren":
            p "¿Qué llevas en esa mochila? Parece que estás preparada para cualquier cosa."
            wren "Eso intento. Lo que me falta hoy puede hacerle falta a alguien mañana."
            p "Sé poco de medicina, pero Bram me enseñó qué mezclas sirven como energizante. Podríamos combinarlo con tu magia."
            wren "Con las proporciones correctas. Hagámoslo con energía mágica: así conservamos las provisiones."
            p "Yo preparo el impulso y tú lo repartes."
            wren "A todos los que sigan en pie. Nos dará prisa durante tres acciones, pero tú y yo tendremos que dedicarle un turno."
            "Combo aprendido: Preparados para Todo. [player_name!q]: 4 PM; Wren: 10 PM. Prisa al grupo, sin consumir objetos."
        $ agregar_diario("Aprendimos " + _combo_aprendido["nombre"] + ": " + descripcion_combo(_combo_aprendido) + ". Consume un turno de cada participante.")
    if npc == "theron" and charla_combo_freemium_pendiente("theron"):
        call conclusion_comparacion_theron
    return

label conclusion_comparacion_theron:
    $ flags["theron_combo_conclusion"] = True
    $ iniciar_conversacion_nodo("theron")
    theron "Ya tengo veinte comparaciones completas."
    if flags.get("theron_combo_magico", 0) > flags.get("theron_combo_fisico", 0):
        theron "En nuestras muestras, mis dos hechizos sumaron más daño que tu golpe."
    elif flags.get("theron_combo_magico", 0) < flags.get("theron_combo_fisico", 0):
        theron "En nuestras muestras, tu golpe sumó más daño que mis dos hechizos. Las resistencias también cuentan."
    else:
        theron "En nuestras muestras, los dos sumamos el mismo daño."
    p "No conté cada pelea. Te creo. Pero sigo sin gastar magia cuando golpeo normalmente."
    theron "Y eres más rápido. Mientras termino de lanzar un hechizo, alguien podría alcanzarme. Por eso los magos necesitamos compañeros que nos defiendan."
    p "Entonces seguiré delante y tú tendrás tiempo para lanzar."
    theron "Sí. Importa más que funcionemos como equipo que quién ganó la discusión."
    $ agregar_diario("Theron terminó sus veinte comparaciones de Acero y Magia. Concluimos que ambos estilos se complementan.")
    return

label aprender_combos_freemium_batalla(b):
    $ _charlas_freemium = [h.pid for h in b.heroes if h.vivo and h.hp > 0 and h.pid in ("sable","theron","elyra","wren") and charla_combo_freemium_pendiente(h.pid)]
    if _charlas_freemium:
        scene expression NODOS[current_node]["bg"]
        $ limpiar_reparto()
        while _charlas_freemium:
            $ _pid_freemium = _charlas_freemium.pop(0)
            $ audio_dialogue_mode(True, _pid_freemium)
            call aprender_combo_freemium(_pid_freemium)
            $ limpiar_reparto()
            $ audio_dialogue_mode(False)
    return
