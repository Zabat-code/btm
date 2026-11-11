# Personas recurrentes, trueques y misiones civiles de Ciudadela.
# Todos los fondos y retratos son reutilizados; los dos retratos religiosos son provisionales.
define mercader_escolta = Character("Silvan", color="#d6bd8c")
define viuda_marina = Character("Rebeca", color="#a7c9df")
define aprendiz_sacerdote = Character("Nerea", color="#bcd6ac")
define guardia_puerta = Character("Guardia de la puerta", color="#b0bec5")
define vecina_elfa = Character("Ari", color="#c4ddb0")
define cargador_orco = Character("Ruk", color="#bfd0ac")
define artesano_enano = Character("Borin", color="#d9bd9d")
define refugiada_costurera = Character("Celia", color="#d8b8cb")

image mercader_escolta1 = "images/sprites/silvan-v1.png"
image viuda_marina1 = "images/sprites/rebeca-v1.png"
image aprendiz_sacerdote1 = "images/sprites/nerea-v1.png"
image sacerdote_ciudadela1 = "images/sprites/sacerdote_ciudadela-v1.png"
image guardia_puerta1 = "images/sprites/soldado1.png"
image guardia_muralla1 = "images/sprites/soldado1.png"
image guardia_puerta_sur1 = Transform("images/sprites/soldado1.png", xzoom=-1)
image vecina_elfa1 = "images/sprites/civil_elfa-v2.png"
image cargador_orco1 = "images/sprites/ruk-civil-v1.png"
image artesano_enano1 = "images/sprites/borin-v1.png"
image refugiada_costurera1 = "images/sprites/celia-v1.png"
image combate_prota = "images/sprites/combate/kael-v1.png"
image combate_mira = "images/sprites/combate/mira-v1.png"
image combate_dorian = "images/sprites/combate/dorian-v1.png"

init 70 python:
    HORARIOS.update({pid:["mañana","tarde","noche"] for pid in ("guardia_puerta", "guardia_puerta_sur", "guardia_muralla", "viuda_marina", "refugiada_costurera", "artesano_enano", "vecina_elfa", "cargador_orco")})
    HORARIOS.update({"mercader_escolta":["mañana","tarde"], "aprendiz_sacerdote":["mañana","tarde"]})
    NODOS_POR_NPC.update({"guardia_puerta":"puertas_ciudadela", "guardia_puerta_sur":"puertas_ciudadela", "guardia_muralla":"muralla", "mercader_escolta":"distrito_artesanal", "viuda_marina":"avenida_principal", "aprendiz_sacerdote":"templo_refugio", "vecina_elfa":"avenida_principal", "cargador_orco":"muelle_ciudadela", "artesano_enano":"distrito_artesanal", "refugiada_costurera":"barrio_refugiados"})
    # Plaza central con cuatro salidas claras. La ruta vieja de la avenida sigue siendo válida.
    NODOS["ciudadela_plaza"]["conexiones"] = {"norte":"muralla", "sur":"avenida_principal", "este":"coliseo", "oeste":"templo_refugio"}
    NODOS["avenida_principal"]["conexiones"] = {"norte":"ciudadela_plaza", "sur":"puertas_ciudadela", "este":"gremio", "oeste":"taberna_marta"}
    NODOS["taberna_marta"]["conexiones"] = {"este":"avenida_principal", "oeste":"distrito_artesanal", "norte":"barrio_refugiados", "sur":"muelle_ciudadela"}
    NODOS["distrito_artesanal"]["conexiones"] = {"este":"taberna_marta", "oeste":"herreria_thrain"}
    NODOS["botica_old_nessa"]["conexiones"] = {"este":"templo_refugio"}
    NODOS["avenida_principal"]["conexiones"]["sur"] = "puertas_ciudadela"
    NODOS["sendero_karmilla"]["conexiones"]["oeste"] = "cueva_refugio"
    NODOS["sendero_karmilla"].setdefault("bloqueados", {})["cueva_refugio"] = "ysolda_libros_aceptados"
    NODOS["camino_exterior_ciudadela"]["conexiones"]["este"] = "sendero_montana"
    NODOS["camino_exterior_ciudadela"].setdefault("bloqueados", {})["sendero_montana"] = "viuda_flores_aceptadas"
    NODOS["templo_refugio"]["conexiones"]["sur"] = "orfanato_ciudadela"
    NODOS["templo_refugio"].setdefault("bloqueados", {})["orfanato_ciudadela"] = "orfanato_abierto"
    NODOS.update({
        "cueva_refugio":{"bg":"bg_combate_cueva", "npcs":[], "conexiones":{"este":"sendero_karmilla"}, "accion_historia":("Revisar las mantas y los libros", "buscar_libros_ysolda")},
        "sendero_montana":{"bg":"bg_bosque_gris", "npcs":[], "conexiones":{"oeste":"camino_exterior_ciudadela", "norte":"mirador_montana"}, "salvaje":True},
        "mirador_montana":{"bg":"bg_muralla_ciudadela", "npcs":[], "conexiones":{"sur":"sendero_montana"}, "accion_historia":("Buscar las flores del mirador", "recoger_flores_viuda")},
        "orfanato_ciudadela":{"bg":"bg_templo_refugio", "npcs":["aprendiz_sacerdote"], "conexiones":{"norte":"templo_refugio"}, "accion_historia":("Visitar a los niños y revisar las cartas", "visita_orfanato")},
    })
    MAPA_NOMBRE.update({"cueva_refugio":"Cueva del refugio", "sendero_montana":"Subida de montaña", "mirador_montana":"Mirador de las flores", "orfanato_ciudadela":"Orfanato"})
    ZONAS_ENEMIGOS["ciudadela"] = ["goblin_ratero", "lobo_ceniza", "jabalí_acorazado", "ent_joven"]
    MAPA_CIUDAD_GRID = {
        "monasterio_eruditos":(1,0), "biblioteca":(1,1), "muralla":(3,1),
        "botica_old_nessa":(0,2), "templo_refugio":(1,2), "ciudadela_plaza":(3,2), "coliseo":(4,2),
        "orfanato_ciudadela":(1,3), "barrio_refugiados":(2,3),
        "herreria_thrain":(0,4), "distrito_artesanal":(1,4), "taberna_marta":(2,4), "avenida_principal":(3,4), "gremio":(4,4),
        "muelle_ciudadela":(2,5), "puertas_ciudadela":(3,5), "camino_exterior_ciudadela":(3,6), "sendero_montana":(4,6), "mirador_montana":(4,5),
    }
    NOMBRES_ITEMS.update({"anillo_silvan":"Anillo de bodas de Silvan", "flores_marinas":"Flores del mirador", "hacha_gorrak":"Hacha de Gorrak"})
    _nodo_npc_previdas = nodo_de_npc
    def nodo_de_npc(npc):
        if npc == "viuda_marina":
            return "muelle_ciudadela" if store.flags.get("viuda_despedida") or store.bloque == "noche" else "avenida_principal"
        if npc == "aprendiz_sacerdote":
            return "orfanato_ciudadela" if store.current_node == "orfanato_ciudadela" and store.flags.get("orfanato_abierto") else "templo_refugio"
        return _nodo_npc_previdas(npc)

    TRUEQUES_PERRIN = {
        "pociones":{"texto":"3 hierbas → 2 pociones", "materiales":{"hierba":3}, "objetos":{"pocion":2}},
        "pociones_savia":{"texto":"3 savias vivas → 2 pociones", "materiales":{"savia_viva":3}, "objetos":{"pocion":2}},
        "monedas":{"texto":"3 chatarras → 12 monedas", "materiales":{"chatarra":3}, "oro":12},
        "runa_fuego":{"texto":"1 cristal de fuego + 1 chatarra → runa de fuego", "materiales":{"cristal_fuego":1,"chatarra":1}, "objetos":{"runa_fuego":1}},
        "runa_agua":{"texto":"1 cristal marino + 1 escama azul → runa de agua", "materiales":{"cristal_marino":1,"escama_azul":1}, "objetos":{"runa_agua":1}},
        "runa_tierra":{"texto":"1 mineral bruto + 1 placa ósea → runa de tierra", "materiales":{"mineral_bruto":1,"placa_osea":1}, "objetos":{"runa_tierra":1}},
        "runa_aire":{"texto":"1 cristal de viento + 1 pluma salina → runa de aire", "materiales":{"cristal_viento":1,"pluma_salina":1}, "objetos":{"runa_aire":1}},
        "runa_luz":{"texto":"1 cristal espiritual + 1 hierba lunar → runa de luz", "materiales":{"cristal_espiritual":1,"hierba_lunar":1}, "objetos":{"runa_luz":1}},
        "runa_sombra":{"texto":"2 polvos de sombra + 1 runa rota → runa de sombra", "materiales":{"polvo_sombra":2,"runa_rota":1}, "objetos":{"runa_sombra":1}},
    }
    TRUEQUES_LIA = {
        "corte":{"texto":"2 dagas oxidadas + 2 maderas duras → espada", "materiales":{"daga_oxidada":2,"madera_dura":2}, "arma":"corte"},
        "punzante":{"texto":"1 tridente tritón + 2 maderas duras → lanza", "materiales":{"tridente_triton":1,"madera_dura":2}, "arma":"punzante"},
        "impacto":{"texto":"3 chatarras + 2 minerales brutos → hacha", "materiales":{"chatarra":3,"mineral_bruto":2}, "arma":"impacto"},
        "mazas":{"texto":"2 placas óseas + 2 maderas duras → maza", "materiales":{"placa_osea":2,"madera_dura":2}, "arma":"mazas"},
        "proyectil":{"texto":"1 arco curvo + 2 maderas duras → arco reparado", "materiales":{"arco_curvo":1,"madera_dura":2}, "arma":"proyectil"},
    }

    def opciones_trueque(tabla):
        return [(d["texto"], k) for k, d in tabla.items() if all(store.inventario.get(i, 0) >= n for i, n in d["materiales"].items()) and d.get("arma") not in store.armas_poseidas and all(store.inventario.get(i, 0) + n - d["materiales"].get(i, 0) <= 10 for i, n in d.get("objetos", {}).items())] + [("Volver", "volver")]

    def realizar_trueque(tabla, clave):
        d = tabla.get(clave)
        if not d:
            return False, "Ese intercambio no existe."
        if d.get("arma") in store.armas_poseidas:
            return False, "Ya tienes ese tipo de arma; guarda los materiales."
        if any(store.inventario.get(item,0) < cant for item,cant in d["materiales"].items()):
            return False, "Todavía faltan materiales. No se consumió nada."
        if any(store.inventario.get(item,0) + cant > 10 for item,cant in d.get("objetos",{}).items()):
            return False, "No hay espacio para toda la recompensa. No se consumió nada."
        for item,cant in d["materiales"].items():
            store.inventario[item] -= cant
        if d.get("arma"):
            store.armas_poseidas.append(d["arma"])
        registrar_recompensa("Intercambio", oro=d.get("oro",0), objetos=d.get("objetos",{}))
        store.flags["trueques_realizados"] = store.flags.get("trueques_realizados",0) + 1
        return True, "Intercambio completado: " + d["texto"]

    def enemigo_gorrak_revancha(version=None):
        e = crear_enemigo_db("gorrak")
        e.ai_profile = "gorrak"
        if (version == 2) or (version is None and victorias_gorrak() > 0):
            e.nombre = ayuda_idioma("gorrak rebancha","Gorrak rematch")
            e.mdef = 7
            e.hp_max = int(e.hp_max * 1.30); e.hp = e.hp_max
            e.atk = int(e.atk * 1.20); e.df = int(e.df * 1.15); e.agi = int(e.agi * 1.10)
            e.exp_recompensa = 420
        return e

    def registrar_cliente_anillo(pid):
        vistos = list(store.flags.get("anillo_clientes",[]))
        if pid not in vistos:
            vistos.append(pid)
        store.flags["anillo_clientes"] = vistos
        actualizar_mision("anillo_silvan", objetivo="Revisa la mesa de Marta en la taberna." if len(vistos)>=3 else "Pregunta a Nessa, Thrain y Marta por las entregas de Silvan.", progreso="%d/3 clientes consultados" % len(vistos))

    def resolver_anillo_silvan():
        if not store.flags.get("anillo_encontrado") or store.flags.get("anillo_devuelto"):
            return False
        store.flags["anillo_devuelto"] = True
        store.inventario["anillo_silvan"] = max(0, store.inventario.get("anillo_silvan",0)-1)
        completar_mision("anillo_silvan", "Silvan recuperó su anillo. Sus clientes nos ayudaron a reconstruir el recorrido.")
        registrar_recompensa("El anillo de Silvan", oro=35, experiencia=100)
        return True

    def cerrar_mision_viuda():
        if not store.flags.get("viuda_flores_recogidas") or store.flags.get("viuda_despedida"):
            return False
        store.flags["viuda_despedida"] = True
        store.inventario["flores_marinas"] = max(0,store.inventario.get("flores_marinas",0)-1)
        completar_mision("flores_rebeca", "Acompañamos a Rebeca al muelle. Dejó las flores en el mar y nos contó su historia.")
        registrar_recompensa("Flores para el mar", objetos={"eter":1}, experiencia=120)
        return True

    _acciones_previdas = acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones = _acciones_previdas(nodo)
        if nodo == "taberna_marta" and len(store.flags.get("anillo_clientes",[])) >= 3 and not store.flags.get("anillo_encontrado"):
            acciones.append(("Revisar la mesa de entregas", "buscar_anillo_silvan"))
        if nodo == "muelle_ciudadela" and store.flags.get("viuda_flores_recogidas") and not store.flags.get("viuda_despedida"):
            acciones.append(("Acompañar a Rebeca al mar", "despedida_rebeca"))
        return acciones

label trueques_perrin:
    perrin "Las notas no pagan vendas. Intercambio materiales para sostener las expediciones. Te digo la cantidad exacta antes de tocar tu mochila."
    while True:
        $ _trueque = renpy.display_menu(opciones_trueque(TRUEQUES_PERRIN))
        if _trueque == "volver":
            return
        $ _ok_trueque, _msg_trueque = realizar_trueque(TRUEQUES_PERRIN, _trueque)
        "[_msg_trueque]"
        if _ok_trueque and not flags.get("perrin_historia_trueque",False):
            $ flags["perrin_historia_trueque"] = True
            perrin "Mi primera libreta la pagó Lía. Quiero devolverle algo más que dibujos de bichos. Por eso aprendí a negociar."
    return

label trueques_lia:
    lia "Perrin consigue materiales; yo conozco a quien puede aprovecharlos. No son armas legendarias. Son armas que funcionan."
    while True:
        $ _trueque = renpy.display_menu(opciones_trueque(TRUEQUES_LIA))
        if _trueque == "volver":
            return
        $ _ok_trueque, _msg_trueque = realizar_trueque(TRUEQUES_LIA, _trueque)
        "[_msg_trueque]"
        if _ok_trueque and not flags.get("lia_historia_trueque",False):
            $ flags["lia_historia_trueque"] = True
            lia "De chica quería que los demás me dejaran acompañarlos. Ahora prefiero aprender a reparar algo y hacerme un lugar sin pedir permiso."
    return

label dialogo_estudiantes_ciudadela(npc):
    if viajeros_gestiona(npc):
        call estudiantes_viajeros_visita(npc)
        return
    if npc == "perrin":
        perrin "Reconozco tu cara entre tanta gente. No sabes cuánto ayuda eso. Trajimos las libretas; lo demás estamos tratando de reconstruirlo."
        menu:
            "Intercambiar materiales":
                call trueques_perrin
            "¿Cómo llegasteis?":
                perrin "Por el camino del huerto, con los refugiados. Conté las personas como contaba especies y me odié un poco por hacerlo."
                lia "Pero cuando faltó una, lo notaste. Eso sirvió."
            "¿Sigues con el bestiario?":
                perrin "Sí. Ahora anoto también dónde es seguro detenerse y dónde se consigue agua. Una guía tiene que ayudar a volver."
            "Nos vemos":
                pass
    else:
        lia "Perrin está dibujando la misma fuente por tercera vez. Dice que necesita una referencia. Yo digo que le gusta sentarse aquí."
        menu:
            "Cambiar materiales por armas":
                call trueques_lia
            "¿Te acostumbraste a la ciudad?":
                lia "Hay ruido hasta cuando todos callan. En la aldea sabía quién venía por sus pasos. Aquí estoy aprendiendo a reconocer a quien siempre se sienta en el mismo banco."
            "Nos vemos":
                pass
    return

label dialogo_mercader_silvan:
    if estado_encargo_gremio("escolta") == "aceptado":
        mercader_escolta "Irene ya me avisó. Necesito llegar a una cueva para sacar unas rocas. Tú me cubres y yo cargo; después regresamos juntos."
        menu:
            "Acompañar a Silvan a la cueva":
                call escolta_silvan_cueva
            "Ahora no":
                pass
        return
    if estado_encargo_gremio("escolta") not in ("resuelto","cobrado"):
        mercader_escolta "Necesito una escolta hasta una cueva para extraer rocas. Pedí el trabajo a Irene; si lo aceptas, nos encontraremos en las puertas."
        return
    if flags.get("anillo_devuelto",False):
        mercader_escolta "Todavía lo toco cuando levanto una caja. La costumbre volvió antes que la tranquilidad."
        menu:
            "¿Qué te dijo tu esposa?":
                mercader_escolta "Que el anillo no era una cuerda y que no pensaba perderme por quedarme sin él. Después lo pulió durante media hora."
                p "¿Y por qué estabas tan preocupado?"
                mercader_escolta "Porque cuando paso semanas fuera, lo giro para recordar cómo me apretó la mano al despedirnos. Una cosa pequeña puede guardar un lugar entero."
            "¿Qué llevas en el próximo viaje?":
                mercader_escolta "Tela, sal y cartas. Las cartas ocupan poco y pesan más que el resto, si preguntas a quien espera."
            "Buen viaje":
                pass
        return
    if flags.get("anillo_encontrado",False):
        $ resolver_anillo_silvan()
        mercader_escolta "La marca interior... sí, es el nuestro. Gracias. Voy a escribirle esta noche; esta parte del viaje prefiero contarla sentado."
        return
    mercader_escolta "Eres quien vino conmigo desde el camino. Me da vergüenza pedirte otra cosa, pero perdí mi anillo de bodas."
    menu:
        "Ayudarte a reconstruir el recorrido" if not flags.get("anillo_aceptado",False):
            mercader_escolta "Entregué frascos a Nessa, carbón a Thrain y especias a Marta. No sé en qué momento me lo quité."
            $ flags["anillo_aceptado"] = True
            $ iniciar_mision("anillo_silvan", "Un círculo pequeño", "Silvan, el comerciante que escoltamos, perdió su anillo de bodas durante las entregas.", "Habla con Nessa, Thrain y Marta; compara lo que recuerdan.", "0/3 clientes consultados")
        "Repasar lo que sabemos" if flags.get("anillo_aceptado",False):
            mercader_escolta "Tres entregas, tres personas. Prefiero preguntar antes de acusar a nadie."
        "Ahora no":
            pass
    return

label pista_anillo_cliente(npc):
    if not flags.get("anillo_aceptado") or flags.get("anillo_encontrado"):
        return
    menu:
        "Preguntar por el anillo del comerciante":
            if npc == "old_nessa":
                old_nessa "Lo llevaba cuando dejó los frascos. Me pidió aceite para una cortadura de la mano. Si se lo quitó, fue después."
            elif npc == "thrain":
                thrain "No lo vi quitarse nada. Recuerdo que llevaba la mano vendada y dijo que le picaba con el polvo del carbón. Después iba a lo de Marta."
            else:
                marta "Se lavó las manos en la mesa de entregas. Le presté un paño. Después guardé los cuencos sin revisar lo que había debajo."
            $ registrar_cliente_anillo(npc)
        "Seguir con la conversación":
            pass
    return

label buscar_anillo_silvan:
    if len(flags.get("anillo_clientes",[])) < 3 or flags.get("anillo_encontrado"):
        return
    "Levantas el paño seco. El anillo rodó bajo un cuenco; nadie lo había robado."
    $ flags["anillo_encontrado"] = True
    $ agregar_item_limitado("anillo_silvan",1)
    $ actualizar_mision("anillo_silvan", objetivo="Devuelve el anillo a Silvan en el distrito artesanal.", progreso="Anillo encontrado")
    return

label dialogo_viuda_rebeca:
    if flags.get("viuda_despedida"):
        viuda_marina "Hoy el mar está tranquilo. Puedes sentarte, si quieres."
        menu:
            "¿Cómo os conocisteis?":
                viuda_marina "Se le cayó una cesta de pescado y me pidió que vigilara una bota mientras buscaba la otra. Pensé que era una forma muy extraña de presentarse."
                viuda_marina "Después venía sin cesta. Yo seguía guardándole un sitio."
            "¿Por qué sigues viniendo?":
                viuda_marina "Porque aquí puedo recordarlo sin que todo sea la última despedida. Hubo mañanas felices también. No quiero perderlas."
            "Compartir un rato en silencio":
                "Te sientas a su lado. Rebeca acomoda el pañuelo mientras un barco pequeño cruza frente al muelle."
            "Hasta mañana":
                pass
        return
    if flags.get("viuda_flores_recogidas"):
        viuda_marina "Son esas. Gracias por subir. ¿Me acompañas hasta el muelle? Hay algo que quisiera hacer con ellas."
        $ actualizar_mision("flores_rebeca", objetivo="Acompaña a Rebeca al muelle y entrega las flores.")
        return
    viuda_marina "Mi marido era marinero. Antes de partir subía a un mirador y me traía flores que crecían entre las piedras."
    menu:
        "¿Quieres que busque esas flores?" if not flags.get("viuda_flores_aceptadas"):
            viuda_marina "Quiero llevarle unas al mar. Mis rodillas ya no conocen bien ese camino. Si puedes subir, te lo agradecería."
            $ aceptar_flores_rebeca()
            "Rebeca dibuja con el dedo la bifurcación en el polvo. La subida de la montaña queda señalada en el mapa."
        "¿Cómo era él?":
            viuda_marina "Prometía volver antes del invierno aunque el invierno ya estuviera encima. Aprendí a discutir con los barcos sin saber de barcos."
            viuda_marina "Traía cosas pequeñas: una piedra lisa, una canción mal aprendida, una historia que cambiaba cada vez que la contaba."
        "Nos vemos":
            pass
    return

label recoger_flores_viuda:
    if not flags.get("viuda_flores_aceptadas") or flags.get("viuda_flores_recogidas"):
        "Entre las piedras quedan flores. Tomaste las necesarias; las demás seguirán creciendo."
        return
    "El sendero termina en un mirador sobre el valle, con la costa a lo lejos. Entre piedras protegidas del viento crecen las flores que Rebeca describió."
    "Cortas unas pocas sin arrancar las raíces. Al mirar el mar entiendes por qué alguien volvía hasta aquí antes de partir."
    $ flags["viuda_flores_recogidas"] = True
    $ agregar_item_limitado("flores_marinas",1)
    $ actualizar_mision("flores_rebeca", objetivo="Vuelve con Rebeca o acompáñala directamente al muelle.", progreso="Flores recogidas")
    return

label despedida_rebeca:
    if not flags.get("viuda_flores_recogidas") or flags.get("viuda_despedida"):
        return
    show viuda_marina1 at sprite_dialogo
    viuda_marina "No había flores en la carta que me trajeron. Solo una fecha y una lista de nombres."
    "Rebeca separa los tallos con cuidado y los deja caer sobre el agua."
    viuda_marina "Esperé mucho tiempo. Al principio al barco. Después a que alguien me dijera que no había entendido bien."
    p "¿Quieres quedarte sola?"
    viuda_marina "Un momento más, no. Después sí. Gracias por preguntarlo."
    "Permaneces a su lado hasta que la corriente lleva las flores fuera de la sombra del muelle."
    viuda_marina "Mañana volveré. También puedo venir para recordar, no solo para esperar."
    $ cerrar_mision_viuda()
    hide viuda_marina1
    return

label buscar_libros_ysolda:
    if flags.get("ysolda_libros_en_mochila") or flags.get("ysolda_libros_recuperados"):
        "Ya recuperaste los libros. Solo quedan las cenizas de aquel refugio."
        return
    if not flags.get("ysolda_libros_aceptados"):
        return
    "Bajo una manta reseca encuentras dos libros envueltos en tela. Reconoces una marca que Ysolda dejó en el lomo."
    $ flags["ysolda_libros_en_mochila"] = True
    $ actualizar_mision("ysolda_libros", objetivo="Devuelve los dos libros a Ysolda en el barrio de refugiados.", progreso="Libros recuperados")
    return

label dialogo_aprendiz_nerea:
    if not flags.get("nerea_presentada"):
        aprendiz_sacerdote "Soy Nerea. Ayudo al sacerdote con los registros y estoy aprendiendo a acompañar a los enfermos. A veces la segunda parte me cuesta menos que su letra."
        $ flags["nerea_presentada"] = True
    elif pan_orfanato == "completada":
        aprendiz_sacerdote "Marta ajustó las raciones. Nico ahora anuncia cuándo llega; antes solo encontraba el pan junto a las camas."
    else:
        aprendiz_sacerdote "¿Vienes a visitar a los chicos o necesitas algo del registro?"
    menu:
        "¿Puedo visitar el orfanato?" if not flags.get("orfanato_abierto"):
            aprendiz_sacerdote "Está al sur del templo. Milo suele quedarse junto a la ventana; Nico puede enseñarte la sala."
            $ flags["orfanato_abierto"] = True
        "El cuidado de Milo" if milo_tratamiento in ("consulta", "llevando"):
            call nerea_cuidado_milo
        "¿Necesitáis ayuda?" if not flags.get("cartas_refugio_aceptadas"):
            aprendiz_sacerdote "Hay tres cartas sin dirección. Celia reconoce algunos nombres; Lyanwe conserva el registro de llegadas. No quiero enviarlas a una casa que ya no existe."
            $ flags["cartas_refugio_aceptadas"] = True
            $ flags["orfanato_abierto"] = True
            $ iniciar_mision("cartas_refugio", "Donde todavía nos esperan", "Nerea intenta recuperar las direcciones de unas cartas del refugio.", "Consulta a Celia en el barrio de refugiados y a Lyanwe en la biblioteca. Luego visita el orfanato.", "0/2 personas consultadas")
            aprendiz_sacerdote "Abrí la sala de visitas del orfanato. Queda al sur del templo. Ahí revisaremos las cartas cuando vuelvas."
        "¿Por qué aprendes con él?":
            aprendiz_sacerdote "Conoce los ritos, los archivos y las plantas del patio. Estoy aprendiendo eso. También cuándo una regla ayuda y cuándo solo evita que miremos a alguien a los ojos."
        "¿Ysolda trabaja aquí desde hace mucho?":
            aprendiz_sacerdote "Desde los catorce sirve a la Luz; recibió su Don en Lumensia. Es elfa. El sacerdote respeta lo que ha hecho por los refugiados, aunque le cueste decirlo."
        "¿Llegaron las respuestas?" if flags.get("cartas_refugio_completadas"):
            aprendiz_sacerdote "Una. Dos líneas: estamos bien, hay sitio. Celia la leyó cuatro veces antes de terminar el desayuno."
        "Nos vemos":
            pass
    return

label pista_cartas_refugio(npc):
    if not flags.get("cartas_refugio_aceptadas") or flags.get("cartas_refugio_completadas"):
        return
    menu:
        "Preguntar por las cartas sin dirección":
            if npc == "refugiada_costurera":
                refugiada_costurera "Ese apellido es de una familia que salió hacia Puerto Ballenar. La hija me pidió que, si aparecía su madre, le dijera que buscaran una casa con una puerta azul."
            else:
                lyanwe "La puerta azul figura en una declaración de llegada. Voy a copiar el distrito y el nombre completo; no quiero que una buena intención mande esa carta a otro puerto."
            $ _consultas_cartas = list(flags.get("cartas_consultas", []))
            if npc not in _consultas_cartas:
                $ _consultas_cartas.append(npc)
            $ flags["cartas_consultas"] = _consultas_cartas
            $ actualizar_mision("cartas_refugio", progreso=str(len(_consultas_cartas))+"/2 personas consultadas", objetivo="Visita el orfanato y revisa las cartas con Nerea." if len(_consultas_cartas)>=2 else "Consulta a Celia y Lyanwe.")
        "Hablar de otra cosa":
            pass
    return

label visita_orfanato:
    if not flags.get("orfanato_abierto"):
        return
    if flags.get("cartas_refugio_completadas"):
        "Una niña te pide que leas su carta. No necesita corregir palabras: quiere saber si se entiende que extraña a su hermano."
        aprendiz_sacerdote "Hoy guardamos una copia de cada dirección. La próxima vez será más fácil encontrar a alguien."
    elif len(flags.get("cartas_consultas", [])) >= 2:
        "Nerea compara tus notas y completa las direcciones. Un niño dibuja al margen una casa para que nadie la confunda con otra."
        aprendiz_sacerdote "Listo. Tres cartas pueden salir mañana. No puedo prometer respuestas, pero al menos ya saben dónde preguntar."
        $ flags["cartas_refugio_completadas"] = True
        $ completar_mision("cartas_refugio", "Reconstruimos las direcciones con Celia y Lyanwe. Nerea pudo enviar las cartas del refugio.")
        $ registrar_recompensa("Las cartas del refugio", objetos={"pocion":2}, experiencia=80)
    else:
        aprendiz_sacerdote "Todavía nos faltan datos. Celia conoce a las familias; Lyanwe puede cotejar los nombres."
    return

label dialogo_habitante_ciudadela(npc):
    if npc == "refugiada_costurera":
        call pista_cartas_refugio(npc)
        refugiada_costurera "Remiendo lo que puedo. Ayer una mujer me dio una camisa y hoy vino por una manta. No tenía a quién preguntarle si eran del mismo hombre."
        if flags.get("cartas_refugio_completadas"):
            refugiada_costurera "Nerea me dijo que la carta ya salió. Ahora puedo esperar algo que tiene una dirección. Eso cambia mucho."
    elif npc == "vecina_elfa":
        vecina_elfa "Me siento aquí desde que esta fuente era nueva. Vi cambiar sus piedras y a quienes creen que llevan toda la vida en la ciudad."
        vecina_elfa "Si buscas la plaza, sigue al norte. Es más sencillo aprender cuatro salidas que veinte calles."
    elif npc == "cargador_orco":
        cargador_orco "Mi turno empieza cuando llega un barco, no cuando lo dice un reloj. Hoy llegaron dos. Si me ves sentado, déjame cinco minutos."
        if estado_encargo_gremio("goblins") in ("resuelto", "cobrado"):
            cargador_orco "Los que traen mercancía por tierra ya no tienen que dar aquel rodeo. Me contaron que ustedes despejaron el sendero. Menos bolsas perdidas, menos gente preguntando cómo va a pagar lo que falta. Gracias."
        cargador_orco "Rebeca suele venir por aquí. No hace falta contarle una historia triste cada vez; también sabe reírse."
    elif npc == "artesano_enano":
        artesano_enano "Reparo cerraduras. Thrain hace hojas que cortan; yo consigo que las puertas vuelvan a abrir. Menos aplausos, más clientes."
        artesano_enano "El comerciante de allí vive mirando su mano. Algo le falta."
    else:
        guardia_puerta "La plaza está al norte. Desde allí, al oeste está el gremio y más al oeste el templo. Al este está el Coliseo; la botica queda al este del distrito artesanal, al norte de su entrada. La taberna está al este de la avenida. No cierro el paso de los vecinos cuando cae la noche; cierro las tiendas que ya terminaron su jornada."
        if npc in ("guardia_puerta", "guardia_puerta_sur") and estado_encargo_gremio("goblins") in ("resuelto", "cobrado"):
            guardia_puerta "Desde que sacaron a esa pareja del sendero, la gente llega con sus pertenencias. Irene nos pasó el informe. Ese trabajo se nota aquí en la puerta."
    return

label elyra_carta_lumensia:
    if not flags.get("elyra_carta_hernes",False):
        elyra "Ahora que llegamos, sí hay algo que quería mostrarte: una carta de Hernes. Preferí hablarlo aquí, donde podemos buscar respuestas."
        $ flags["mision_hernes"] = True
        $ agregar_item_limitado("carta_hernes",1)
        $ flags["elyra_carta_hernes"] = True
    else:
        elyra "Busquemos respuestas aquí antes de empezar otro viaje."
    return

label greta_rumor_diario:
    $ _rumor_dia = (dia-1) % 4
    if flags.get("greta_rumor_dia") == dia:
        greta "Ya te conté lo de hoy. Dale tiempo al pueblo para producir algo más."
        return
    $ flags["greta_rumor_dia"] = dia
    $ flags["talk_greta_chisme"] = True
    if _rumor_dia == 0:
        greta "Mira ordena frascos y Dorian discute con Héctor. Nada nuevo, salvo que hoy él ayudó a recoger antes de protestar. No se lo digas: lo negaría."
    elif _rumor_dia == 1:
        greta "Aldric se llevó apuntes a la mesa y Miranda los cambió de sitio para poner platos. Si te invitan a cenar, llega con hambre y sin tarea."
    elif _rumor_dia == 2:
        greta "Perrin anda contando huellas. Lía anda contando las veces que tuvo que recordarle el almuerzo. Las dos investigaciones avanzan."
    else:
        greta "El granjero dijo que las plantas crecen mejor si les hablas. Dorian probó discutir con ellas. Todavía no hay resultados."
    $ agregar_diario("Greta compartió el rumor del día " + str(dia) + ".")
    return

screen moneda_ysolda():
    modal True
    default giro = 0
    timer .09 repeat True action SetScreenVariable("giro", giro+1)
    timer 1.2 action Return()
    frame:
        xalign .5 yalign .38 background marco_combate_don(520, 200) padding (30,20)
        vbox:
            spacing 10
            text "La moneda gira..." color "#d8c39a" size 22
            text ("CARA" if giro % 2 == 0 else "CRUZ") xalign .5 color "#f2dca9" size 36

label apuesta_moneda_ysolda:
    if oro < 5:
        return
    if not flags.get("ysolda_apuestas_recuerdo"):
        call arcos_ysolda_apuestas
    menu:
        "Cara":
            $ _moneda_elegida = 0
        "Cruz":
            $ _moneda_elegida = 1
        "Mejor otro día":
            return
    $ oro -= 5
    $ _moneda_resultado = renpy.random.randint(0,1)
    call screen moneda_ysolda
    if _moneda_resultado == _moneda_elegida:
        $ oro += 10
        ysolda "Acertaste. Ganaste cinco monedas. La revancha no es obligatoria, aunque mi orgullo opine distinto."
    else:
        ysolda "Perdiste cinco monedas. La moneda no distingue entre sacerdotisas y vecinos."
    return


transform sprite_ysolda_autoridad:
    zoom .40
    xanchor .5 yanchor 1.0
    xpos 640 ypos 720

transform sprite_prota_autoridad:
    zoom .40
    xanchor .5 yanchor 1.0
    xpos 1090 ypos 720

# Personas de paso: no son reclutables ni presentan secretos de la trama.
init 100 python:
    POBLACION_CIUDADELA = {
        "pregonero_puerta": ("Informador de la puerta", "puertas_ciudadela", "images/sprites/civil_archivero-v2.png", "El gremio deja sus avisos junto a la plaza. Si buscas una familia, pregunta en el refugio antes de perderte por los barrios."),
        "vendedora_plaza": ("Vendedora de la plaza", "ciudadela_plaza", "images/sprites/civil_vecina-v2.png", "Hay quienes compran una fruta y quienes vuelven para hablar. Ya sé quién es quién, aunque todos digan que solo venían por fruta."),
        "musico_avenida": ("Cronista de la avenida", "avenida_principal", "images/sprites/civil_archivero-v2.png", "Recojo las noticias que traen los carros. Primero las comparo; después las anoto. Un rumor repetido no siempre es una noticia cierta."),
        "aprendiz_distrito": ("Aprendiz de carpintería", "distrito_artesanal", "images/sprites/civil_artesano-v2.png", "Hoy aprendí a medir dos veces. Mañana espero aprenderlo antes de cortar."),
        "cliente_nessa_frascos": ("Cliente de la botica", "botica_old_nessa", "images/sprites/civil_artesano-v2.png", "Vengo por un frasco para mi padre. Dice que la medicina sabe mejor si me quedo un rato a charlar mientras la toma."),
        "cliente_nessa_vendas": ("Vecina de la botica", "botica_old_nessa", "images/sprites/civil_vecina-v2.png", "Nessa me enseñó a vendar sin cortar la circulación. Ahora mi hijo cree que todas las madres estudiaron eso."),
        "ayudante_thrain": ("Ayudante de la herrería", "herreria_thrain", "images/sprites/civil_artesano-v2.png", "Thrain me deja afilar las herramientas de trabajo. Las espadas, todavía no. Prefiero devolver una pala segura que presumir de una espada torcida."),
        "lectora_biblioteca": ("Lectora de la biblioteca", "biblioteca", "images/sprites/civil_elfa-v2.png", "Hay un registro de llegadas junto a los mapas. A veces una línea escrita a tiempo evita que alguien siga buscando en la ciudad equivocada."),
        "archivero_biblioteca": ("Archivero", "biblioteca", "images/sprites/civil_archivero-v2.png", "No guardamos estos nombres porque sean importantes para un rey. Los guardamos porque alguien puede venir a preguntar por ellos."),
        "copista_monasterio": ("Copista del monasterio", "monasterio_eruditos", "images/sprites/civil_archivero-v2.png", "Copiar es fácil hasta que encuentras dos versiones distintas de la misma fecha. Ahí empieza el verdadero trabajo."),
        "novicia_monasterio": ("Ayudante del archivo", "monasterio_eruditos", "images/sprites/civil_vecina-v2.png", "Mi turno termina cuando devuelven el último libro. Hoy alguien olvidó un marcapáginas con una lista de compras; lo guardé por si vuelve."),
        "aficionada_coliseo": ("Aficionada del Coliseo", "coliseo", "images/sprites/civil_vecina-v2.png", "Vengo por las exhibiciones. Gorrak exagera todo, pero siempre se fija en que el que perdió pueda levantarse."),
        "cuidador_coliseo": ("Cuidador de la arena", "coliseo", "images/sprites/civil_artesano-v2.png", "Mi trabajo empieza donde terminan los aplausos. Rastrillo, arena y revisar que nadie haya dejado una hoja suelta."),
        "barquero_muelle": ("Barquero", "muelle_ciudadela", "images/sprites/civil_artesano-v2.png", "La corriente cambia cerca del segundo poste. Si vas a dejar flores, hazlo desde aquí; el agua las lleva lejos del casco."),
        "moza_muelle": ("Trabajadora del muelle", "muelle_ciudadela", "images/sprites/civil_elfa-v2.png", "A los que llegan les enseño la plaza. A los que salen les pregunto si llevan agua. Parece poco, pero lo hago todos los días."),
        "devoto_templo": ("Vecino del templo", "templo_refugio", "images/sprites/civil_archivero-v2.png", "Prendo una vela por mi hermano. Después llevo agua al patio. Me gusta que este lugar sirva también cuando se apagan las velas."),
        "vigia_muralla": ("Vigía de la muralla", "muralla", "images/sprites/soldado1.png", "Desde aquí veo primero las columnas de polvo y después las caras. Con el tiempo aprendes a alegrarte cuando reconoces un carro."),
        "cartografo_gremio": ("Cartógrafo del gremio", "gremio", "images/sprites/civil_archivero-v2.png", "Cada viajero dibuja el camino de una manera. Yo comparo sus notas y marco también dónde pudieron descansar. Un mapa no debería mandarte solo a un sitio: debería ayudarte a regresar."),
    }
    PERSONAJES_TRANSEUNTES = {}
    for pid,(nombre,nodo,ruta,frase) in POBLACION_CIUDADELA.items():
        NODOS_POR_NPC[pid] = nodo
        HORARIOS[pid] = ["mañana","tarde"] if nodo in ("botica_old_nessa", "biblioteca", "monasterio_eruditos", "herreria_thrain", "gremio", "distrito_artesanal") else ["mañana","tarde","noche"]
        renpy.image(pid+"1",ruta)
        PERSONAJES_TRANSEUNTES[pid] = Character(nombre,color="#d2c7b0")

label dialogo_transeunte_ciudadela(npc):
    $ PERSONAJES_TRANSEUNTES[npc](POBLACION_CIUDADELA[npc][3])
    return
