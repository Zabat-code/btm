# Ocio autorizado por Gerardo: apuestas, música, comedia y audición teatral.
default casino_estado = {"partidas":0, "saldo_neto":0}
default casino_ronda = None
default casino_importe_texto = "5"
default teatro_escuchando = False
default teatro_repetir = True
default teatro_audicion_activa = False
default teatro_respaldo = None

define director_teatro = Character("Director", color="#d7bc91")
define payaso_teatro = Character("Payaso", color="#e9ac8d")
image bg_teatro_extenia = "images/bg/ciudades_20261011/nuevo_cont_principal_4-dia-v1.webp"
# Decorados provisionales a partir del arte existente; no se altera ningún original.
image teatro_dragon_utileria = Transform("images/enemigos/catalogo120/dragon_falla-v1.webp", matrixcolor=SaturationMatrix(.35)*TintMatrix("#d9b686"))
image teatro_fantasma_utileria = Transform("sombra_humana1", matrixcolor=BrightnessMatrix(.55)*SaturationMatrix(0.), alpha=.8)
image teatro_vampiro_utileria = Transform("bandido_costero1", matrixcolor=TintMatrix("#d4a6ca"))

init 997 python:
    from copy import deepcopy as _ocio_copia
    from ocio_juegos import importe_valido as _casino_validar, crear_ronda as _casino_crear, resolver_ronda as _casino_resolver, cobro_cartas as _casino_cobro_cartas

    TEATRO_NODO = "nuevo_cont_principal_4"
    if TEATRO_NODO not in NODOS:
        NODOS[TEATRO_NODO] = {"nombre":"Teatro de Extenia", "bg":"bg_teatro_extenia",
            "npcs":[], "npc_pos":{}, "conexiones":{"sur":"ext_herreria"},
            "region_campana":"EXT", "interior_constante":True, "salvaje":False,
            "zona":"extenia", "nivel_zona":25}
        if NODOS["ext_herreria"]["conexiones"].get("norte") is None:
            NODOS["ext_herreria"]["conexiones"]["norte"] = TEATRO_NODO
    MAPA_NOMBRE[TEATRO_NODO] = NODOS[TEATRO_NODO]["nombre"]
    CAMPANA_MUNDO["nodos"][TEATRO_NODO] = NODOS[TEATRO_NODO]
    CAMPANA_MAPAS["EXT"].setdefault(TEATRO_NODO,(4,1))

    CASINO_TITULOS = {"moneda":"Cara o cruz", "dados":"Dos dados", "cubiletes":"Los tres cubiletes", "cartas":"Mayor o menor"}
    CASINO_REGLAS = {
        "moneda":"Elige cara o cruz. Probabilidad: 50%. Si aciertas cobras el doble de tu apuesta, incluida la cantidad que pusiste.",
        "dados":"Dos dados de seis caras: Bajo (2–6) o Alto (8–12) tienen 15/36 posibilidades y pagan el doble. Siete tiene 6/36 y paga cinco veces. El siete hace perder Bajo y Alto.",
        "cubiletes":"Una bola y tres vasos. Percepción mejora la posibilidad de descubrir un vaso vacío; nunca revela el ganador. Acertar paga el doble: 1/3 sin pista, 1/2 cuando descartas uno.",
        "cartas":"Cartas del 1 al 9. La primera será del 2 al 8; la segunda será distinta. Elige mayor o menor. Se muestran probabilidades y cobro antes de elegir; el pago depende del riesgo y se redondea a monedas enteras.",
    }

    def casino_importe_valido():
        return _casino_validar(store.casino_importe_texto,store.oro)

    def casino_abrir_ronda(juego, importe):
        if store.casino_ronda and not store.casino_ronda.get("resuelta"):
            return False
        apuesta = _casino_validar(importe,store.oro)
        if apuesta is None: return False
        ronda = _casino_crear(juego,apuesta,renpy.random,stat_prota("per",incluir_arma=False))
        store.oro -= apuesta
        store.casino_ronda = ronda
        return True

    def casino_cobrar(eleccion):
        ronda = store.casino_ronda
        if not ronda: return None
        if ronda.get("resuelta"): return ronda["resultado"]
        resultado = _casino_resolver(ronda,eleccion)
        nuevo = dict(ronda); nuevo.update(resuelta=True,resultado=resultado)
        estado = dict(store.casino_estado)
        estado["partidas"] = estado.get("partidas",0)+1
        estado["saldo_neto"] = estado.get("saldo_neto",0)+resultado["neto"]
        store.oro += resultado["pago"]
        store.casino_ronda = nuevo
        store.casino_estado = estado
        return resultado

    _ocio_acciones_previas = acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones = list(_ocio_acciones_previas(nodo))
        if campana_activa():
            if nodo == "mercado_ballenar": acciones.append(("Casa de apuestas · Jugar", "casino_juegos"))
            if nodo == "ext_herreria": acciones.append(("Teatro · Entrar", "teatro_entrar"))
            if nodo == TEATRO_NODO: acciones.append(("Teatro · Ver la programación", "teatro_programacion"))
        return acciones

    TEATRO_MUSICA_TITULOS = {
        "aldenbrock_day":"Aldenbrock · Día", "aldenbrock_night":"Aldenbrock · Noche",
        "battle_boss":"Batalla · Jefe", "battle_folk":"Batalla · Camino", "battle_unknown":"Batalla · Lo desconocido",
        "bram_memory":"Bram · Recuerdo", "bridge_boundary":"Puente · Frontera", "citadel_day":"Ciudadela · Día",
        "coliseum_duel":"Coliseo · Duelo", "defeat_sting":"Derrota", "dorian_learning":"Dorian · Aprendizaje",
        "elyra_old_home":"Elyra · Su antiguo hogar", "gray_forest":"Bosque Gris", "guild_irene":"Gremio · Irene",
        "inn_home":"Posada · Refugio", "library_theron":"Biblioteca · Theron", "loss_farewell":"Pérdida y despedida",
        "main_theme":"Tema principal", "mira_water":"Mira · Agua", "monastery_records":"Monasterio · Registros",
        "rest_sting":"Descanso", "romance_quiet":"Una conversación tranquila", "sable_stillness":"Sable · Quietud",
        "temple_shelter":"Templo · Acogida", "victory_sting":"Victoria", "wren_treatment":"Wren · Cuidados",
        "ballenar_port":"Ballenar · Mercado de las mareas", "rovena_tide":"Rovena · Caleta resguardada",
        "wyndmere_bay":"Wyndmere · Rumbos abiertos", "lumensia_wind":"Lumensia · Jardines del viento",
        "slevferia_veil":"Slevferia · Entre dos mundos", "extenia_frontier":"Extenia · Orden de bronce",
        "quazelia_circuits":"Quazelia · Circuitos vivos", "sea_voyage":"Viaje · Horizonte de sal",
        "flight_horizon":"Vuelo · Por encima de las nubes", "cavern_depths":"Subsuelo · La roca escucha",
        "secta_whispers":"Secta · Bajo la puerta", "forgotten_city":"Continente Olvidado · Lo que quedó",
        "battle_dragon":"Jefe · El despertar de la falla", "battle_miasma":"Jefe · Cuerpo del Miasma",
    }
    for _el,_nom in (("air","Aire"),("earth","Tierra"),("fire","Fuego"),("light","Luz"),("shadow","Sombra"),("water","Agua")):
        TEATRO_MUSICA_TITULOS["gift_"+_el] = "Don · "+_nom

    def teatro_musicas_lista():
        alias = {"main","forest","battle","battle_hunt","victory","defeat","rest"}
        return sorted(((k,TEATRO_MUSICA_TITULOS.get(k,k.replace("_"," ").capitalize())) for k in AUDIO_MUSIC if k not in alias),key=lambda item:item[1])

    def teatro_reproducir(key):
        if key not in AUDIO_MUSIC: return
        store.audio_scene_music = key
        _audio_play("music",AUDIO_MUSIC[key],store.teatro_repetir,.35,.35,.45)

    def teatro_cambiar_repeticion():
        store.teatro_repetir = not store.teatro_repetir
        store.audio_requested.pop("music",None)
        teatro_reproducir(store.audio_scene_music)

    _ocio_sync_previo = audio_sync_world
    def audio_sync_world():
        if store.teatro_escuchando and store.audio_scene_music:
            if not audio_puente_restaurar(): teatro_reproducir(store.audio_scene_music)
            return
        _ocio_sync_previo()

    TEATRO_CHISTES = (
        "Un herrero me cobró por una espada sin filo. Dice que era un corte de presupuesto.",
        "El mago pidió trabajo en una panadería. Lo echaron: levantaba muertos antes que la masa.",
        "¿Por qué un fantasma no sabe guardar un secreto? Porque se le transparenta todo.",
        "Mi caballo no confía en los nobles. Dice que todos quieren subir.",
        "Fui al templo a pedir paciencia. Me dijeron que volviera mañana.",
        "Un dragón abrió una posada. Buen desayuno; el alojamiento era un poco abrasador.",
        "¿Qué hacen dos alquimistas que no se ponen de acuerdo? Preparan una discusión concentrada.",
        "Me ofrecieron un papel de árbol. Lo rechacé: no había ninguna rama de futuro.",
    )

    def teatro_mira_disponible():
        return "mira" in store.party_activa and campana_disponible("mira") and not store.caidos.get("mira",0)

    TEATRO_RESPALDAR = ("recursos_party","estados_party","caidos","bestiario_descubiertos","bestiario_analizados",
        "bestiario_derrotados","bestiario_encuentros","bestiario_theron","frases_bajas_pendientes")

    def teatro_preparar_audicion():
        if store.teatro_audicion_activa: return []
        store.teatro_respaldo = {k:_ocio_copia(getattr(store,k)) for k in TEATRO_RESPALDAR}
        actores = []
        for nombre,hp,agi,sprite,papel in (
            ("Dragón de cartón",40,6,"teatro_dragon_utileria","dragon"),
            ("Fantasma de sábana",22,14,"teatro_fantasma_utileria","fantasma"),
            ("Vampiro de utilería",28,12,"teatro_vampiro_utileria","vampiro")):
            e = crear_enemigo(nombre,hp,0,10,6,agi,"tierra","utileria",False,sprite)
            e.nivel = 1; e.ai_profile = "teatro_utileria"; e.papel_teatro = papel
            e.hp_max = e.hp = hp; e.agi = agi
            e.db_id = "teatro_"+papel; e.sin_recompensa = True; e.evasion_bonus = 0.
            actores.append(e)
        store.teatro_audicion_activa = True
        return actores

    _ocio_preparar_previo = preparar_batalla
    def preparar_batalla(enemigos,bg="bg_combate_bosque"):
        b = _ocio_preparar_previo(enemigos,bg)
        if store.teatro_audicion_activa:
            b.teatro_audicion = True; b.nonlethal = True; b.teatro_cancelada = None
            b.heroes[:] = [h for h in b.heroes if h.pid == "prota"]
            h = b.heroes[0]
            h.hp_max = h.hp = 100; h.mp_max = h.mp = 0; h.nivel = 1
            h.atk = 26; h.df = 8; h.agi = 16; h.arma = "utileria"
            h.estados = {}; h.vivo = True; h.defendiendo = False
            # Son actores identificados, no criaturas descubiertas en el campo.
            for e in b.enemies:
                e.datos_visibles = True
                e.encuentros_previos = 1
            for actor in b.heroes+b.enemies: actor.ctb = ctb_inicial(actor)
            b.mensaje = "Audición · PV de ensayo y armas de utilería. El director detiene el ensayo antes de una caída."
        return b

    def teatro_cancelar_audicion(motivo="retirada"):
        b = store.combate_actual
        if b and getattr(b,"teatro_audicion",False):
            b.teatro_cancelada = motivo; b.perdida = True; b.fase = "ended"

    _ocio_recibir_previo = Combatiente.recibir_dano
    def _ocio_recibir_dano(self,dano,atacante=None):
        b = store.combate_actual
        if b and getattr(b,"teatro_audicion",False) and not self.es_enemigo:
            if b.teatro_cancelada: return 0
            previsto = max(0,int(dano))
            if self.defendiendo or "escudo" in self.estados or getattr(self,"guardia_permanente",False): previsto = max(1,previsto//2)
            if self.hp-previsto <= max(1,int(self.hp_max*.20)):
                teatro_cancelar_audicion("riesgo")
                return 0
        return _ocio_recibir_previo(self,dano,atacante)
    Combatiente.recibir_dano = _ocio_recibir_dano

    _ocio_fin_previo = fin_batalla_check
    def fin_batalla_check():
        b = store.combate_actual
        if b and getattr(b,"teatro_audicion",False):
            if b.teatro_cancelada or any(h.hp <= int(h.hp_max*.20) for h in b.heroes):
                teatro_cancelar_audicion(b.teatro_cancelada or "riesgo")
                return True
        return _ocio_fin_previo()

    _ocio_ia_previa = ejecutar_ia_enemigo
    def ejecutar_ia_enemigo(actor):
        if getattr(actor,"ai_profile",None) != "teatro_utileria": return _ocio_ia_previa(actor)
        b = store.combate_actual
        if b.teatro_cancelada: return "El director levanta la mano: todos paran."
        h = b.heroes[0]; actor.ai_turn = getattr(actor,"ai_turn",0)+1
        papel = actor.papel_teatro
        if papel == "dragon" and actor.ai_turn%3 == 1:
            actor.cargando_ataque = True
            return "El dragón de cartón levanta la cola: el próximo golpe escénico será fuerte."
        if papel == "fantasma" and actor.ai_turn%3 == 1:
            return "El fantasma se enreda en su sábana y pierde el paso."
        dano = 20 if getattr(actor,"cargando_ataque",False) else 6 if papel == "fantasma" else 8
        actor.cargando_ataque = False
        real = h.recibir_dano(dano,actor)
        return "El director corta el ensayo antes de la caída." if b.teatro_cancelada else "%s representa un golpe: %d PV de ensayo." % (actor.nombre,real)

    _ocio_auto_previo = comando_auto
    def comando_auto(actor):
        if getattr(store.combate_actual,"teatro_audicion",False): return "atacar"
        return _ocio_auto_previo(actor)

    def teatro_cerrar_audicion(b):
        for key,value in (store.teatro_respaldo or {}).items(): setattr(store,key,_ocio_copia(value))
        store.combate_actual = None
        store.teatro_respaldo = None
        store.teatro_audicion_activa = False
        audio_restore_world()

label casino_juegos:
    if not campana_activa() or current_node != "mercado_ballenar":
        return
    scene bg_apuestas_autor
    if casino_ronda and not casino_ronda.get("resuelta"):
        call casino_mano_activa
    while True:
        call screen casino_elegir_juego
        $ _casino_juego = _return
        if _casino_juego not in CASINO_TITULOS:
            scene expression NODOS[current_node]["bg"]
            return
        $ casino_importe_texto = str(min(max(1,oro),5))
        call screen casino_elegir_apuesta(_casino_juego)
        if _return is None:
            pass
        elif casino_abrir_ronda(_casino_juego,_return):
            call casino_mano_activa

label casino_mano_activa:
    if not casino_ronda:
        return
    if not casino_ronda.get("resuelta"):
        call screen casino_elegir_mano(casino_ronda)
        $ casino_cobrar(_return)
    call screen casino_resultado(casino_ronda)
    return

screen casino_elegir_juego():
    modal True
    zorder 25
    frame:
        xalign .5 yalign .45 xsize 850 padding (28,24)
        background marco_combate_don(850, 500)
        vbox:
            spacing 14
            text "Casa de apuestas · Ballenar" size 30 color "#eed19b"
            text ("Oro: %d · Partidas: %d · Saldo neto: %+d" % (oro,casino_estado.get("partidas",0),casino_estado.get("saldo_neto",0))) size 18
            text "El cobro incluye tu apuesta. Puedes cancelar antes de apostar sin pagar; retirarte de una mano ya apostada la pierde." size 17 xmaximum 780
            for _juego in ("moneda","dados","cubiletes","cartas"):
                textbutton CASINO_TITULOS[_juego] action Return(_juego) sensitive (oro>0) text_size 23
            if oro <= 0:
                text "No tienes monedas para apostar." size 18 color "#e7bb93"
            textbutton "Volver" action Return(None)

screen casino_elegir_apuesta(juego):
    modal True
    zorder 26
    frame:
        xalign .5 yalign .45 xsize 850 padding (28,24)
        background marco_combate_don(850, 400)
        vbox:
            spacing 18
            text CASINO_TITULOS[juego] size 30 color "#eed19b"
            text CASINO_REGLAS[juego] size 19 xmaximum 785
            text "¿Cuánto quieres apostar? Tienes [oro] monedas." size 23
            input value VariableInputValue("casino_importe_texto") allow "0123456789" length 18 pixel_width 700 size 30 color "#ffffff"
            hbox:
                spacing 14
                for _cantidad in (1,5,20,100):
                    textbutton str(_cantidad) action SetVariable("casino_importe_texto",str(_cantidad)) sensitive (oro>=_cantidad)
                textbutton "Todo: [oro]" action SetVariable("casino_importe_texto",str(oro)) sensitive (oro>0)
            if casino_importe_valido() is None:
                text "Escribe una cantidad entera entre 1 y tu oro disponible." size 17 color "#e9ab96"
            hbox:
                spacing 28
                textbutton "Apostar" action Return(casino_importe_texto) sensitive (casino_importe_valido() is not None)
                textbutton "Cancelar sin apostar" action Return(None)

screen casino_elegir_mano(ronda):
    modal True
    zorder 26
    frame:
        xalign .5 yalign .45 xsize 850 padding (28,24)
        background marco_combate_don(850, 500)
        vbox:
            spacing 20
            text CASINO_TITULOS[ronda["juego"]] size 30 color "#eed19b"
            text ("Apuesta: %d monedas · Oro restante: %d" % (ronda["apuesta"],oro)) size 21
            if ronda["juego"] == "moneda":
                text "Elige un lado. Cada lado tiene un 50% de posibilidades." size 21
                hbox:
                    spacing 38
                    textbutton "Cara" action Return("cara") text_size 30
                    textbutton "Cruz" action Return("cruz") text_size 30
            elif ronda["juego"] == "dados":
                text "¿Qué total saldrá al tirar los dos dados?" size 21
                textbutton "Bajo · 2–6 · 15/36 · cobro x2" action Return("bajo") text_size 24
                textbutton "Alto · 8–12 · 15/36 · cobro x2" action Return("alto") text_size 24
                textbutton "Siete · 6/36 · cobro x5" action Return("siete") text_size 24
            elif ronda["juego"] == "cubiletes":
                if ronda.get("vaso_vacio"):
                    text ("Tu Percepción detectó que el vaso %d está vacío. Quedan dos posibilidades." % ronda["vaso_vacio"]) size 21 xmaximum 780
                else:
                    text "No has podido descartar ningún vaso. Cada uno tiene una posibilidad entre tres." size 21 xmaximum 780
                hbox:
                    spacing 40
                    for _vaso in (1,2,3):
                        textbutton ("Vaso %d" % _vaso) action Return(str(_vaso)) sensitive (_vaso != ronda.get("vaso_vacio")) text_size 28
            else:
                text ("Primera carta: %d · La siguiente será distinta." % ronda["primera"]) size 25 color "#eed19b"
                for _eleccion,_nombre,_aciertos in (("mayor","Mayor",9-ronda["primera"]),("menor","Menor",ronda["primera"]-1)):
                    textbutton ("%s · %d/8 posibilidades · cobro %d monedas" % (_nombre,_aciertos,_casino_cobro_cartas(ronda,_eleccion))) action Return(_eleccion) text_size 24
            textbutton "Retirarme · pierdo esta apuesta" action Return("retirarse") text_size 17

screen casino_resultado(ronda):
    modal True
    zorder 26
    frame:
        xalign .5 yalign .45 xsize 850 padding (28,24)
        background marco_combate_don(850, 400)
        vbox:
            spacing 22
            text ("Acierto" if ronda["resultado"]["gana"] else "Esta vez no") size 32 color "#eed19b"
            text ronda["resultado"]["detalle"] size 25 xmaximum 780
            text ("Apostaste %d · Cobras %d · Balance de la mano %+d" % (ronda["apuesta"],ronda["resultado"]["pago"],ronda["resultado"]["neto"])) size 23
            text "Oro disponible: [oro]" size 25
            textbutton "Volver a los juegos" action Return() text_size 23

label teatro_entrar:
    if not campana_activa() or current_node not in ("ext_herreria",TEATRO_NODO):
        return
    $ campana_ir(TEATRO_NODO)
    $ audio_sync_world()
    call teatro_programacion
    return

label teatro_programacion:
    if current_node != TEATRO_NODO:
        return
    scene bg_teatro_extenia
    while True:
        scene bg_teatro_extenia
        menu:
            "Escuchar las músicas del juego":
                call teatro_escuchar_musica
            "Ver al payaso · Ocho chistes supuestamente buenos":
                call teatro_funcion_payaso
            "Audición · Representar una escena de pelea":
                call teatro_audicion
            "Mira · Animarla a recitar una poesía" if teatro_mira_disponible():
                call teatro_poesia_mira
            "Para oír a Mira, debe estar viva y en el grupo activo" if not teatro_mira_disponible():
                "Puedes invitarla al grupo desde la mochila y regresar."
            "Salir del teatro":
                $ campana_ir("ext_herreria")
                $ audio_sync_world()
                return

label teatro_escuchar_musica:
    $ teatro_escuchando = True
    $ audio_scene_start("extenia_frontier")
    $ teatro_reproducir("extenia_frontier") if not teatro_repetir else None
    call screen teatro_sala_musica
    $ teatro_escuchando = False
    $ audio_scene_end()
    return

screen teatro_sala_musica():
    modal True
    zorder 25
    frame:
        xpos 90 ypos 35 xsize 1100 ysize 610 padding (26,20)
        background marco_combate_don(1100, 610)
        vbox:
            spacing 12
            text "Sala de música" size 30 color "#eed19b"
            text TEATRO_MUSICA_TITULOS.get(audio_scene_music,"Elige una pieza") size 22
            textbutton "Repetir canción" action Function(teatro_cambiar_repeticion) selected teatro_repetir text_size 19
            viewport:
                xsize 1030 ysize 405 mousewheel True draggable True scrollbars "vertical"
                vbox:
                    spacing 5
                    for _clave,_nombre in teatro_musicas_lista():
                        textbutton _nombre action Function(teatro_reproducir,_clave) selected (audio_scene_music==_clave) text_size 20
            textbutton "Terminar de escuchar · Volver al programa" action Return() text_size 22

label teatro_funcion_payaso:
    payaso_teatro "He prometido ocho chistes buenos. De momento, tengo ocho."
    $ _teatro_chiste = 0
    while _teatro_chiste < len(TEATRO_CHISTES):
        $ _teatro_texto_chiste = TEATRO_CHISTES[_teatro_chiste]
        payaso_teatro "[_teatro_texto_chiste]"
        $ _teatro_chiste += 1
    "Una parte del público se ríe. Otra aplaude con la esperanza de que eso signifique que ha terminado."
    payaso_teatro "¡Gracias! ¡Aplausos de pie! Bueno, estaban levantándose para salir, pero cuentan."
    $ flags["teatro_payaso_visto"] = True
    return

label teatro_poesia_mira:
    if not teatro_mira_disponible():
        return
    mira "He escrito algo que no lleva dosis ni instrucciones. ¿Crees que eso cuenta como poesía?"
    p "Podemos comprobarlo."
    "Mira sube al escenario con una hoja doblada. La alisa dos veces antes de mirar al público."
    mira "Guardo una tarde en un vaso,\nun rayo de sol en la piel;\nel mar no pregunta de dónde,\nme enseña a volver otra vez."
    mira "Si el camino se vuelve largo,\nsi la noche no deja mirar,\nque una luz pequeña en la ventana\nnos recuerde dónde regresar."
    "Durante un momento, Mira no sabe dónde poner las manos. Entonces alguien aplaude, y el resto lo sigue."
    p "Me ha gustado esa ventana del final."
    mira "A mí también. Aunque he estado a punto de olvidar la casa entera en el segundo verso."
    if not flags.get("teatro_mira_poesia"):
        $ agregar_diario("Mira se animó a recitar una poesía en el teatro de Extenia: una tarde junto al mar y una luz que ayuda a regresar.")
    $ flags["teatro_mira_poesia"] = True
    return

label teatro_audicion:
    if asegurar_recursos("prota")[0]["hp"] <= 0:
        director_teatro "Necesito un actor de pie. Descansa y vuelve cuando puedas sostener la escena."
        return
    director_teatro "La prueba es una pelea. El dragón es de cartón; el fantasma, una sábana; el vampiro se quita los dientes para almorzar."
    director_teatro "Aquí se usan armas de utilería. Quiero actuación, no magia ni heridas. Si parece que vas a caer, paro el ensayo."
    "La audición usa 100 PV de ensayo. No consume objetos ni cambia los PV, PM o estados reales del grupo."
    menu:
        "Probar la escena":
            pass
        "Volver al programa":
            return
    $ _teatro_actores = teatro_preparar_audicion()
    call iniciar_batalla(_teatro_actores,"bg_teatro_extenia",nonlethal=True,derrota_narrativa="teatro")
    scene bg_teatro_extenia
    if _return:
        director_teatro "Bien. La escena se entiende, el dragón sigue en una pieza y nadie necesita un sanador. Eso es una audición aprobada."
        if not flags.get("teatro_audicion_aprobada"):
            $ agregar_diario("Aprobé una audición de pelea en el teatro de Extenia contra un dragón de cartón, un fantasma de sábana y un vampiro de utilería.")
        $ flags["teatro_audicion_aprobada"] = True
    else:
        director_teatro "¡Corten! No me sirve una escena en la que el actor apenas se sostiene. Volvemos a ensayar cuando quieras."
    return

screen teatro_menu_batalla(actor):
    modal True
    zorder 25
    frame:
        xpos 24 ypos 548 xsize 566 ysize 142 padding (12,8)
        background marco_combate_don(566, 142)
        vbox:
            spacing 10
            text "Audición · PV de ensayo · Armas de utilería" size 18 color "#eed19b"
            hbox:
                spacing 16
                textbutton "Atacar" action Return("atacar") text_size 22
                textbutton "Defender" action Return("defender") text_size 22
                textbutton "Parar el ensayo" action [Function(teatro_cancelar_audicion,"retirada"),Return("defender")] text_size 22
