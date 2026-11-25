# renpy
# BRAVIESTALE — bestiario
#
# La base se construye a partir de ENEMIGOS_DB (18_enemigos_economia.rpy) para
# que ninguna criatura real quede sin ficha. El savor narrativo se escribe a mano
# y las capas de "técnica" y "revelado" se derivan de los datos reales de combate
# (job, afinidades elementales, botín) para que no puedan quedar vacías ni
# contradecir al juego.

init python:
    # ═══════════════════════════════════════════════════════════════
    #  FLAVOR NARRATIVO — una línea de presentación por criatura
    # ═══════════════════════════════════════════════════════════════
    BESTIARIO_FLAVOR = {
        "cuervo_del_bosque": "Cuervos que atacan en oleadas entre los árboles. Sus picados y graznidos impiden detenerse en el camino.",
        "goblin_ratero":        "Rapaz de las averías. Entra por donde nadie mira y se va con lo que le queda a mano.",
        "goblin_merodeador":    "Acecha entre los huertos. Más coraje que criterio: roba y huye antes que pelee.",
        "lobo_ceniza":          "Depredador de caminos. Caza en manada y ataca por flanqueo.",
        "jabalí_acorazado":     "Furioso por la cresta que le crece sobre el lomo. Embiste y no se detiene.",
        "ent_joven":            "Raíz que sí camina. Todavía no ha aprendido a mentir sobre su edad.",
        "troll_bosque":         "Gigante de los árboles viejos. Lento, macizo y terriblemente difícil de mover.",
        "triton_costero":       "Guardián de los arrecifes. Su lanza define hasta dónde se puede nadar.",
        "cangrejo_colosal":     "Caparazón como un escudo de madera. Avanza sin prisa y no retrocede.",
        "harpia_salina":        "Vigila la costa desde arriba y marca en picado a quien se aparte del camino.",
        "sirena_errante":       "Canta desde la orilla. Lo que promete la marea no siempre lo entrega.",
        "bandido_costero":      "Desafia en el camino con más de lo que trae. Se le puede negociar y se le puede vencer.",
        "ladron_muelle":        "Vive de los barcos. Conoce cada hueco del muelle y cada hora sin vigilancia.",
        "sectario_sombra":      "Carga un emblema que no le pertenece. Sonríe poco y obedece mucho.",
        "arpia_negra":          "El viento la sostiene y ella lo guía. Busca altura antes de atacar.",
        "orco_pescador":        "Paciencia de pescador, fuerza de bruto. Espera sentado y golpea de pie.",
        "manticora_costera":     "Cola envenenada que deja el mar infusionado. Prefiere observar antes de lanzarse.",
        "tiburon_arena_menor":  "Nada en la arena como si fuera agua. El impacto deja cráter.",
        "alraune_joven":        "Flor que se arrastra y muerde. Esconde néctar para quien lo necesite.",
        "centauro_bosque":      "Vive entre los árboles y conoce cada sendero. Rara vez baja al suelo.",
        "satiro_errante":       "Ridículo hasta que deja de serlo. Canta para distraer y pica para terminar.",
        "espiritu_raiz":        "Cuidador de lo que crece. Viene del bosque y guarda su memoria.",
        "soldado_extenia":      "Infantería de la corona. Disciplinado, fiable y sin acceso a las decisiones grandes.",
        "caballero_extenia":    "Caballería acorazada del reino. Su escudo es casi opaco y su carga se sufre.",
        "mago_corte":           "De la escuela palaciega. Estudia el fuego hasta que deja de distinguirlo de una herramienta.",
        "dragontino_militar":   "Cruce de investigación y guerra. No respalda, pero no se le ve el cansancio.",
        "quimera_miasma":       "Varias cosas en un cuerpo. Cambia de arriba para abajo según le convenga.",
        "basilisco_ceniza":     "Su mirada deja ceniza. Mantiene la distancia y castiga el acercamiento.",
        "ciclope_mutado":       "Gigante de un solo ojo, hinchado por el Miasma. Golpea donde no mira.",
        "sombra_humana":        "Toma la silueta de quien recuerda y la usa como abrigo.",
        "dron_quazelia":        "Sonda de exploración. No entiende por qué le llevan un arma contra él.",
        "automata_guardia":     "Centinela de área. Cumplimiento literal de la última orden que recibió.",
        "torreta_veltes":       "Defensa fija de área. Todo lo que entra en su radio, lo reduce a pieza.",
        "goblin":               "Criatura pequeña y oportunista. Trabaja en grupo y prefiere huir antes que repartir golpes.",
        "lobo":                 "Depredador rápido de caminos y bosques. Velocidad alta, defensa baja.",
        "troll":                "Gigante resistente, lento y brutal. Aguanta lo que le tiren.",
        "sable":                "Combatiente humana extremadamente rápida. Perdió su Don de Sombra y sigue peleando igual.",
        "karmilla":             "Alma oscura que se prende de los que llegan. Ayuda y luego persigue.",
        "karmilla_arpia":       "Forma mayor de Karmilla. Sus alas ya responden solas.",
        "morwena":              "Predicadora de los límites. Ataca desde arriba y rompe los límites del grupo.",
        "destigio":             "El hombre detrás de la secta. Cambia de brujería con cada ronda.",
        "destigio_ascendido":   "La segunda forma de Destigio. Ya no disimula.",
        "gorrak":               "Campeón del coliseo. Carga una fuerza que se prepara un turno antes de golpear.",
        "echidna":              "Capturadora. Lo que atrapa no vuelve a la aldea por su cuenta.",
        "lothar":               "La quimera del laboratorio. Tiene fragmentos de varias criaturas y ataca al grupo entero.",
        "quimera_laboratorio":  "Experimento inacabado. Mezcla instinto y tecnología sin criterio.",
        "dolor":                "Lo que queda cuando se arranca lauela de un recuerdo. Duele por condición, no por elección.",
        "tristeza":             "Carga común, forma propia. Pesa lo suficiente para que nadie la levante.",
        "robot_guardia":        "Unidad Veltes de patrulla. No negocia, no duda, no se detiene.",
        "robot_centinela":      "Unidad Veltes de vigilancia. Prioriza el objetivo más débil.",
        "robot_jefe":           "Unidad principal del búnker. Coordina a las demás y da la orden final.",
        "monstruo_marino":      "Lo que vive bajo la bahía. Sube cuando el barco se llena de confianza.",
        "tiburon_arena":        "El mismo Tiburón del mar, pero mayor y con menos paciencia.",
        "lobo_lider_huerto":    "El grande de la manada. Es el que entra al huerto.",
        "cuervo_karmilla":      "Ave de guarda de Karmilla. Vuelve siempre con el mismo mensaje.",
        "manticora_alfa":       "Matriarca de la especie. Conduce y deja actuar a las demás.",
        "ciclope_acorazado":    "Variante de élite del cíclope mutado. Placas coronal y muy poca paciencia.",
        "sirena_matriarca":     "La voz que organiza a las sirenas. Canta con más autoridad y más peligro.",
        "ysolda_poseida":       "La sacerdotisa con la Sombra encima. Habla, pero ya no del todo ella.",
    }

    # ═══════════════════════════════════════════════════════════════
    #  TRADUCCIONES DE LOS DATOS DE COMBATE A TEXTO
    # ═══════════════════════════════════════════════════════════════

    ZONA_BESTIARIO = {
        "aldenbrock":         "Aldenbrock y el Bosque Gris",
        "caleta_rovena":      "Caleta Rovena",
        "puerto_ballenar":    "Puerto Ballenar",
        "bahia_wyndmere":     "Bahía Wyndmere",
        "lumenia":            "Lumensia",
        "slevferia":          "Slevferia",
        "extenia":            "Extenia",
        "continente_olvidado":"Continente Olvidado",
        "quazelia":           "Quazelia y las ruinas de Veltes",
    }

    JOB_BESTIARIO = {
        "tanque":     "Tanque: mucha vida y defensa, poca movilidad. Aguanta el primer golpe.",
        "guerrero":   "Guerrero: daño y resistencia equilibrados. No tiene una debilidad clara.",
        "berserker":  "Berserker: daño muy alto, defensa baja. Si lo frenas, se desarma.",
        "ladron":     "Ladrón: rapidísimo y frágil. Ataca al más débil.",
        "arquero":    "Arquero: velocidad y alcance. Prefiere golpear antes de exponerse.",
        "mago":       "Mago: daño mágico alto, defensa baja. Busca aplicar estados elementales.",
        "curandero":  "Curandero: se cura a sí mismo cuando queda herido. Rara vez ataca.",
        "saboteador": "Saboteador: aplica debilidades antes de golpear. Busca debilitar al grupo.",
        "monje":      "Monje: agilidad equilibrada y buen control del ritmo de turno.",
        "bestia":     "Bestia: ataque directo y rápido, sin táctica pero con fuerza.",
        "maquinista": "Maquinista: combina golpes mecánicos con efectos de área.",
        "oscuro":     "Oscuro: poder de Sombra. Muy duro de matar y muy resistente a la Luz.",
    }

    AFIN_BESTIARIO = {
        "debil":  "Vulnerable",
        "resiste":"Resiste",
        "nulo":   "Inmune",
        "absorbe":"Absorbe",
        "normal": "Normal",
    }

    def _sin_acentos(txt):
        import unicodedata
        if not txt:
            return ""
        return "".join(c for c in unicodedata.normalize("NFD", txt)
                       if unicodedata.category(c) != "Mn")

    def _clave_nombre(nombre):
        return _sin_acentos(str(nombre or "")).lower().strip()

    def texto_afinidades(afin):
        """Describe las afinidades elementales reales del enemigo."""
        if not afin:
            return "Sin afinidad elemental marcada: responde igual a todo."
        partes = []
        # Orden estable para que el texto no cambie entre partidas.
        for elemento in ("fuego", "agua", "tierra", "aire", "luz", "sombra"):
            nivel = afin.get(elemento, "normal")
            if nivel == "normal":
                continue
            partes.append("%s %s" % (AFIN_BESTIARIO.get(nivel, nivel), elemento.capitalize()))
        if not partes:
            return "Sin debilidades ni resistencias elementales claras."
        return " · ".join(partes) + "."

    def texto_botines(drops):
        """Describe el botín real, con los nombres visibles del inventario."""
        if not drops:
            return "No se le ha visto soltar nada útil."
        partes = []
        for drop in drops:
            item, prob = drop["item"], drop["probabilidad"]
            try:
                visible = nombre_item_visible(item)
            except Exception:
                visible = str(item).replace("_", " ").capitalize()
            partes.append("%s (%d%%)" % (visible, int(round(prob * 100))))
        return "Botín: " + ", ".join(partes) + "."

    def ficha_bestiario(eid, datos):
        """Construye una ficha completa a partir de los datos reales del enemigo."""
        nombre = datos.get("nombre", eid)
        job = datos.get("job")
        afin = datos.get("afin", {})
        drops = datos.get("drops", [])
        zona = datos.get("zona")

        basica = BESTIARIO_FLAVOR.get(eid) or "Criatura sin registro detallado."

        tecnica = JOB_BESTIARIO.get(job, "Comportamiento sin clasificar.")
        afin_txt = texto_afinidades(afin)
        nivel = datos.get("nivel")
        cabecera = []
        if nivel:
            cabecera.append("Nivel base %d" % nivel)
        if job:
            cabecera.append(job.capitalize())
        if cabecera:
            tecnica = tecnica + " " + " · ".join(cabecera) + "."

        revelada = "%s %s" % (afin_txt, texto_botines(drops))
        if zona in ZONA_BESTIARIO:
            revelada += " Habitumbre en: %s." % ZONA_BESTIARIO[zona]

        return {
            "nombre":   nombre,
            "tipo":     zona or "desconocido",
            "basica":   basica,
            "tecnica":  tecnica,
            "revelada": revelada,
        }

    # El bestiario se arma DESPUÉS de ENEMIGOS_DB: este archivo se inicializa
    # antes que 18_enemigos_economia.rpy, así que usamos init 1 para esperar.
    BESTIARIO_DB = {}

    def construir_bestiario():
        """Genera una ficha por cada enemigo real del juego. Idempotente."""
        BESTIARIO_DB.clear()
        for eid, datos in ENEMIGOS_DB.items():
            BESTIARIO_DB[eid] = ficha_bestiario(eid, datos)
        # Los encounters de historia se crean con crear_enemigo() sin pasar por
        # ENEMIGOS_DB. Se registran con su flavor escrito a mano.
        for eid, nombre in BESTIARIO_EXTRA.items():
            if eid not in BESTIARIO_DB:
                BESTIARIO_DB[eid] = {
                    "nombre":   nombre,
                    "tipo":     "jefe" if eid in BESTIARIO_JEFES else "historia",
                    "basica":   BESTIARIO_FLAVOR.get(eid, "Criatura sin registro detallado."),
                    "tecnica":  "Enemigo de historia: no aparece en encuentros aleatorios. Sus números están fijados por la escena.",
                    "revelada": "Registrado a mano por el diario de campo. No se categorize como especie común.",
                }
        # Las cuatro entradas históricas del juego se conservan por compatibilidad
        # con guardadas viejas que ya tenían estos ids.
        for alias, destino in (("goblin", "goblin_ratero"), ("lobo", "lobo_ceniza"),
                               ("troll", "troll_bosque")):
            if alias not in BESTIARIO_DB and destino in BESTIARIO_DB:
                BESTIARIO_DB[alias] = dict(BESTIARIO_DB[destino])
        return BESTIARIO_DB

    BESTIARIO_JEFES = {
        "karmilla", "karmilla_arpia", "morwena", "destigio", "destigio_ascendido",
        "gorrak", "echidna", "lothar", "quimera_laboratorio", "dolor", "tristeza",
        "robot_jefe", "monstruo_marino", "tiburon_arena", "ysolda_poseida",
    }

    BESTIARIO_EXTRA = {
        "karmilla": "Karmilla",
        "karmilla_arpia": "Karmilla Arpía",
        "morwena": "Morwena — Grifo",
        "destigio": "Destigio",
        "destigio_ascendido": "Destigio Ascendido",
        "gorrak": "Gorrak",
        "echidna": "Echidna",
        "lothar": "Lothar Quimera",
        "quimera_laboratorio": "Quimera del Laboratorio",
        "dolor": "Dolor",
        "tristeza": "Tristeza",
        "robot_guardia": "Robot Guardia",
        "robot_centinela": "Robot Centinela",
        "robot_jefe": "Robot Jefe",
        "monstruo_marino": "Monstruo Marino",
        "tiburon_arena": "Tiburón de Arena",
        "ysolda_poseida": "Ysolda Poseída",
        "lobo_lider_huerto": "Lobo Líder del Huerto",
        "cuervo_karmilla": "Cuervo de Karmilla",
        "manticora_alfa": "Mantícora Alfa",
        "ciclope_acorazado": "Cíclope Acorazado",
        "sirena_matriarca": "Sirena Matriarca",
        "sable": "Sable",
        "goblin": "Goblin",
        "lobo": "Lobo",
        "troll": "Troll",
    }

    # Índice nombre -> id, para resolver encounters de historia que se crean a mano.
    _BESTIARIO_POR_NOMBRE = {}
    for _nombre, _clave in list(BESTIARIO_EXTRA.items()):
        _BESTIARIO_POR_NOMBRE[_clave_nombre(_nombre)] = _nombre

    # Nombres exactos que no salen de ENEMIGOS_DB y que sí tienen ficha propia.
    # Se resuelven ANTES que la coincidencia por palabra clave para que un jefe
    # no se mezcle con una especie similar (Karmilla Arpía ≠ Karmilla simple).
    _BESTIARIO_EXACTO = {
        "karmilla arpia":        "karmilla_arpia",
        "destigio ascendido":    "destigio_ascendido",
        "lobo lider del huerto": "lobo_lider_huerto",
        "cuervo de karmilla":    "cuervo_karmilla",
        "lothar quimera":        "lothar",
        "quimera del laboratorio": "quimera_laboratorio",
        "robot guardia":         "robot_guardia",
        "robot centinela":       "robot_centinela",
        "robot jefe":            "robot_jefe",
        "monstruo marino":       "monstruo_marino",
        "tiburon de arena":      "tiburon_arena",
        "ysolda poseida":        "ysolda_poseida",
        "manticora alfa":         "manticora_alfa",
        "ciclope acorazado":     "ciclope_acorazado",
        "sirena matriarca":      "sirena_matriarca",
        "morwena":               "morwena",
        "morwena grifo":         "morwena",
        "karmilla":              "karmilla",
        "destigio":              "destigio",
        "forastero":             "destigio",
        "echidna":               "echidna",
        "gorrak":                "gorrak",
        "dolor":                 "dolor",
        "tristeza":              "tristeza",
        "sable":                 "sable",
    }

    def bestiario_id(nombre):
        """Resuelve el id de bestiario de un enemigo.

        Primero busca coincidencia exacta (jefes y enemigos de historia), luego
        contra los nombres reales de ENEMIGOS_DB y, por último, por palabra
        clave. Si nada coincide devuelve una clave derivada del nombre, que la
        pantalla tolera aunque no encuentre ficha.
        """
        if not BESTIARIO_DB:
            construir_bestiario()

        clave = _clave_nombre(nombre)

        # 1) Jefes y enemigos de historia: coincidencia exacta.
        if clave in _BESTIARIO_EXACTO:
            return _BESTIARIO_EXACTO[clave]

        # 2) Nombres exactos registrados a mano.
        if clave in _BESTIARIO_POR_NOMBRE:
            return _BESTIARIO_POR_NOMBRE[clave]

        # 3) Coincidencia exacta contra ENEMIGOS_DB (nombre real, con tildes).
        for eid, datos in ENEMIGOS_DB.items():
            if _clave_nombre(datos.get("nombre")) == clave:
                return eid

        # 4) Coincidencia por palabra clave contra los enemigos reales.
        #    "Troll del Bosque" -> troll_bosque. "Lobo" -> lobo_ceniza.
        for eid, datos in ENEMIGOS_DB.items():
            nombre_enemigo = _clave_nombre(datos.get("nombre"))
            if nombre_enemigo and (nombre_enemigo in clave or clave in nombre_enemigo):
                return eid
        for eid, nombre_extra in BESTIARIO_EXTRA.items():
            clave_extra = _clave_nombre(nombre_extra)
            if clave_extra and (clave_extra in clave or clave in clave_extra):
                return eid

        return clave.replace(" ", "_")

    def descubrir_bestiario(nombre):
        if not BESTIARIO_DB:
            construir_bestiario()
        bid = bestiario_id(nombre)
        store.bestiario_descubiertos[bid] = True
        if bid not in BESTIARIO_DB:
            # Sólo queda sin ficha lo que no existe en ninguna tabla del juego.
            BESTIARIO_DB[bid] = {
                "nombre":   str(nombre),
                "tipo":     "desconocido",
                "basica":   "Criatura sin ficha. Nadie en Aldenbrock la había registrado antes.",
                "tecnica":  "Comportamiento sin datos: el combate se resolvió sin más información.",
                "revelada": "Necesita el registro de un naturalista. Todavía no lo tiene.",
            }
        renpy.restart_interaction()
        return bid

    def analizar_bestiario(nombre):
        bid = descubrir_bestiario(nombre)
        store.bestiario_analizados[bid] = True
        store.bestiario_theron[bid] = True
        renpy.restart_interaction()
        return bid

    def derrotar_bestiario(nombre):
        """Registra una derrota. Desbloquea la capa de comportamiento sin Analizar."""
        bid = descubrir_bestiario(nombre)
        conteo = store.bestiario_derrotados
        conteo[bid] = int(conteo.get(bid, 0)) + 1
        renpy.restart_interaction()
        return bid

    def capa_bestiario(bid):
        """0 desconocido · 1 avistado · 2 analizado o derrotado · 3 lore final."""
        if store.flags.get("bestiario_lore_final", False):
            return 3
        if store.bestiario_analizados.get(bid, False):
            return 2
        if store.bestiario_descubiertos.get(bid, False):
            return 1
        return 0

    def nombre_zona_bestiario(bid):
        return ZONA_BESTIARIO.get(BESTIARIO_DB.get(bid, {}).get("tipo"), "Sin zona")




    def entrada_bestiario_visible(bid):
        if bid in ("destigio", "destigio_ascendido"):
            return bool(store.flags.get("campana_derrotado", False) or store.flags.get("destigio_derrotado", False) or store.flags.get("bestiario_spoilers", False))
        return True

init 1 python:
    construir_bestiario()

init python:
    def imagen_bestiario(eid):
        imagen = ENEMIGOS_DB.get(eid, {}).get("sprite") or SPRITES_ENEMIGOS_DB.get(eid)
        aliases = {"goblin": "goblin1", "lobo": "lobo_salvaje1", "troll": "troll1", "lobo_lider_huerto": "lobo_salvaje1", "sable": "sable1", "morwena": "morwena1", "destigio_ascendido": "destigio1"}
        candidatos = [imagen, aliases.get(eid), eid + "1"]
        return next((img for img in candidatos if img and renpy.has_image(img)), None)
