# Habitantes del orfanato y dos encargos con consecuencias persistentes.
define milo_orfanato = Character("Milo", color="#a7c9df")
define nico_orfanato = Character("Nico", color="#c3d19c")
image milo_orfanato1 = "images/sprites/milo-orfanato-v1.webp"
image nico_orfanato1 = "images/sprites/nico-orfanato-v1.webp"
image bg_orfanato = Transform("images/bg/bg_orfanato-ciudadela-v1.webp", xysize=(1280,720))
default milo_tratamiento = "sin_aceptar"
default pan_orfanato = "sin_aceptar"

init 280 python:
    NODOS["orfanato_ciudadela"]["bg"] = "bg_orfanato"
    NODOS["orfanato_ciudadela"]["npcs"] = ["aprendiz_sacerdote", "milo_orfanato", "nico_orfanato"]
    NODOS_POR_NPC.update({"milo_orfanato":"orfanato_ciudadela", "nico_orfanato":"orfanato_ciudadela"})
    HORARIOS.update({"milo_orfanato":["mañana","tarde"], "nico_orfanato":["mañana","tarde","noche"]})
    NOMBRES_ITEMS["jarabe_milo"] = "Preparado para Milo"
    NOMBRES_ITEMS["dibujo_milo"] = "Dibujo de Milo"
    DESCRIPCIONES_ITEMS_NARRATIVOS["jarabe_milo"] = "Preparado de Nessa para Milo. Debe entregarse a Nerea; no es un consumible de combate."
    DESCRIPCIONES_ITEMS_NARRATIVOS["dibujo_milo"] = "Milo dibujó una ventana abierta y tres personas sentadas junto a ella."

    def migrar_milo_sombreros():
        mision = store.diario_misiones_secundarias.get("milo_ventana")
        if mision and mision.get("titulo") == "Los carros rojos":
            mision["titulo"] = "Sombreros de paja"
        for indice, entrada in enumerate(store.DIARIO_EVENTOS):
            if isinstance(entrada, str):
                store.DIARIO_EVENTOS[indice] = entrada.replace("Los carros rojos", "Sombreros de paja").replace("cuenta carros rojos", "cuenta sombreros de paja")
            elif isinstance(entrada, dict) and isinstance(entrada.get("texto"), str):
                entrada["texto"] = entrada["texto"].replace("Los carros rojos", "Sombreros de paja").replace("cuenta carros rojos", "cuenta sombreros de paja")
    config.after_load_callbacks.append(migrar_milo_sombreros)

    def migrar_milo_tratamiento_g27():
        # Las partidas anteriores a G27 ya pueden tener el tratamiento
        # completado, pero no guardan el día de entrega. Fijar el día cargado
        # conserva la visita posterior exigida por la escena y evita dejarla
        # bloqueada para siempre por el valor por defecto del condicional.
        if (getattr(store, "milo_tratamiento", None) == "completada"
                and isinstance(getattr(store, "flags", None), dict)
                and "milo_tratamiento_dia" not in store.flags):
            store.flags["milo_tratamiento_dia"] = store.dia
    config.after_load_callbacks.append(migrar_milo_tratamiento_g27)

    _acciones_antes_orfanato = acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones = _acciones_antes_orfanato(nodo)
        if nodo == "avenida_principal" and store.pan_orfanato == "investigar":
            acciones.append(("Revisar la calle junto a la taberna", "rastro_pan_orfanato"))
        return acciones

label dialogo_milo_orfanato:
    if milo_tratamiento == "completada":
        if dia > flags.get("milo_tratamiento_dia", dia):
            milo_orfanato "Anoche dormí sin tener que sentarme para respirar. Nerea dice que todavía no salga a correr."
        else:
            milo_orfanato "Nerea ya tiene el preparado. Dice que me lo dará después de comer."
        milo_orfanato "¿Te quedas un rato? Hoy puedo contarte algo que no termina mal."
    elif not flags.get("milo_presentado"):
        "Milo está sentado junto a la ventana, con una manta sobre las rodillas. Cuenta los sombreros de paja que ve pasar por la calle."
        milo_orfanato "Mi papá llevaba un sombrero de paja. A veces cuento los que pasan y pienso que el siguiente puede ser el suyo. Soy Milo."
        $ flags["milo_presentado"] = True
    else:
        milo_orfanato "Hoy conté cuatro sombreros de paja desde la ventana. Ninguno era el de papá."
    menu:
        "Escuchar su historia" if not flags.get("milo_historia_escuchada"):
            milo_orfanato "Mi papá llevaba telas. Yo dormía entre los rollos porque olían a casa aunque estuviéramos lejos."
            milo_orfanato "Cuando nos atacaron, mamá me escondió debajo del carro. Dijo que no saliera hasta que escuchara mi nombre."
            "Milo dobla una esquina de la manta y vuelve a alisarla."
            milo_orfanato "Nerea fue la primera que lo dijo. Mucho después."
            p triste "¿Quieres que siga escuchando?"
            milo_orfanato "Sí. Los mayores siempre me dicen que descanse cuando llego a esa parte."
            "[player_name!q] se queda. Milo habla de las telas, de un caballo que mordía mangas y de la voz que todavía espera entre los carros."
            $ flags["milo_historia_escuchada"] = True
            $ agregar_diario("Milo perdió a sus padres durante el ataque a una caravana. En el orfanato cuenta sombreros de paja y agradece que alguien escuche su historia completa.")
        "Preguntar cómo ayudarlo" if flags.get("milo_historia_escuchada") and milo_tratamiento == "sin_aceptar":
            milo_orfanato "Por las noches me cuesta respirar. Nerea me trae agua y se queda hasta que se me pasa."
            p neutral "Voy a hablar con ella. No quiero traerte cualquier cosa sin preguntar."
            $ milo_tratamiento = "consulta"
            $ iniciar_mision("milo_ventana", "Sombreros de paja", "Milo, un niño del orfanato, no consigue dormir por la tos. Nerea lleva su cuidado; quizá Nessa pueda preparar algo que lo ayude.", "Habla con Nerea sobre el cuidado de Milo.", "Consulta pendiente")
        "Quedarme un rato":
            "[player_name!q] arrima una silla. Por un rato solo miran la calle."
            milo_orfanato "Ese es de paja. Ahora tú cuentas el siguiente."
        "Contar el siguiente sombrero con Milo" if milo_tratamiento == "completada" and dia > flags.get("milo_tratamiento_dia", dia) and not flags.get("milo_broma_sombreros", False):
            "Milo señala un sombrero que cruza la calle y te cede el turno con una solemnidad exagerada."
            p "Ese cuenta. Pero el siguiente lo cuentas tú."
            milo_orfanato "Trato hecho. Si pasa uno con cinta roja, no vale: ese lo estoy esperando yo."
            $ flags["milo_broma_sombreros"] = 1
        "Recordar el acuerdo de los sombreros" if flags.get("milo_broma_sombreros") == 1:
            p "He venido a comprobar si respetaste nuestro acuerdo."
            milo_orfanato "Lo respeté. El siguiente sombrero sigue siendo tuyo, pero no te acostumbres a ganar."
            $ flags["milo_broma_sombreros"] = 2
        "Volver después":
            pass
    return

label nerea_cuidado_milo:
    if milo_tratamiento == "consulta":
        aprendiz_sacerdote "La tos empezó durante el viaje. Lo estamos cuidando, pero lleva varias noches durmiendo a ratos."
        aprendiz_sacerdote "Nessa conoce su caso. Pedile el preparado; yo me encargo de administrarlo y seguir viendo cómo está."
        $ milo_tratamiento = "nessa"
        $ actualizar_mision("milo_ventana", objetivo="Consulta a Nessa por el preparado de Milo.", progreso="Nerea consultada")
    elif milo_tratamiento == "llevando" and inventario.get("jarabe_milo",0):
        if current_node != "orfanato_ciudadela":
            "Nerea te acompaña hasta el orfanato para revisar el preparado junto a Milo."
            $ current_node = "orfanato_ciudadela"
            $ flags["orfanato_abierto"] = True
            scene bg_orfanato
        $ puesta_dialogo = {"aprendiz_sacerdote":230, "milo_orfanato":780, "p":1060}
        show milo_orfanato1 at sprite_conversacion(780,780,.46, alto=140)
        $ inventario["jarabe_milo"] -= 1
        "Nerea revisa el frasco y apunta la dosis en su cuaderno. Milo mira desde la ventana."
        aprendiz_sacerdote "Gracias. Esto puede aliviarlo; no voy a prometerle que mañana estará curado."
        milo_orfanato "¿Eso quiere decir que van a volver?"
        p feliz "Sí. Todavía me toca contar un sombrero de paja."
        $ milo_tratamiento = "completada"
        $ flags["milo_tratamiento_dia"] = dia
        $ inventario["dibujo_milo"] = 1
        $ completar_mision("milo_ventana", "Nessa preparó el remedio y Nerea continúa cuidando a Milo. El niño nos dejó un dibujo y espera nuestras visitas.")
        "Milo te entrega un dibujo de la ventana. Hay una silla más que antes."
        hide milo_orfanato1
        $ puesta_dialogo = {}
    else:
        aprendiz_sacerdote "Si traes el preparado, dámelo a mí. Quiero revisar la dosis antes de que Milo lo tome."
    return

label nessa_preparado_milo:
    if milo_tratamiento == "nessa":
        old_nessa "Nerea me contó cómo pasó la noche. Con tres muestras de savia viva puedo completar su preparado."
        old_nessa "La dejan los ents. No hacen falta más de tres; y no confundas este remedio con los tónicos de magia."
        $ milo_tratamiento = "savia"
        $ actualizar_mision("milo_ventana", objetivo="Lleva 3 savias vivas a Nessa para el preparado de Milo.", progreso="Consulta tus savias en la mochila")
    elif milo_tratamiento == "savia":
        if inventario.get("savia_viva",0) >= 3:
            $ inventario["savia_viva"] -= 3
            "Nessa mide la savia, completa el preparado y anota las instrucciones para Nerea."
            $ inventario["jarabe_milo"] = 1
            $ milo_tratamiento = "llevando"
            $ actualizar_mision("milo_ventana", objetivo="Entrega el preparado a Nerea en el templo o el orfanato.", progreso="Preparado listo")
            old_nessa "Para Milo no te voy a cobrar. Llévaselo a Nerea, con estas instrucciones."
        else:
            old_nessa "Necesito tres savias vivas. Con menos no puedo terminar el preparado."
    return

label encargo_pan_marta:
    if pan_orfanato == "sin_aceptar":
        marta "Me falta pan otra vez. No tocaron las monedas ni las botellas: solo comida envuelta."
        marta "Puedo soportar una pérdida. Lo que no quiero es que cada noche desaparezca algo y mis ayudantes se acusen entre ellos."
        menu:
            "Investigar quién roba la comida":
                $ pan_orfanato = "investigar"
                $ iniciar_mision("pan_orfanato", "El pan que falta", "Marta necesita saber por qué desaparecen raciones de la taberna antes de culpar a sus ayudantes.", "Revisa la calle junto a la taberna, en la avenida principal.", "Buscar indicios")
                marta "Mira la puerta de servicio. Y averigua qué pasó antes de llevarle un nombre a un guardia."
            "Ahora no":
                pass
    elif pan_orfanato == "acuerdo":
        $ puesta_dialogo = {"marta":230, "nico_orfanato":780, "p":1060}
        show nico_orfanato1 at sprite_conversacion(780, 780, .574)
        "Nico queda junto a la puerta. Mira el suelo mientras [player_name!q] explica dónde terminó el pan."
        nico_orfanato "No lo vendí. Se lo di a los chicos."
        marta "Eso explica para qué. Todavía falta arreglar que lo tomaste sin pedírmelo."
        menu:
            "Pagar las raciones tomadas · 12 monedas" if oro >= 12:
                $ oro -= 12
                $ flags["nico_reparacion"] = "pago"
                p neutral "Yo cubro esto. Lo que venga después lo hablamos antes de tomarlo."
            "Proponer que Nico ayude con las entregas":
                $ flags["nico_reparacion"] = "entregas"
                nico_orfanato "Puedo llevar canastos. Sin esconderlos."
                marta "Con Nerea enterada, de día y después de tus clases. No quiero cambiar pan por dejarte sin escuela."
            "Volver cuando podamos acordarlo":
                hide nico_orfanato1
                $ puesta_dialogo = {}
                return
        marta "Voy a apartar lo que sobre del desayuno. Nerea me dirá cuántos niños llegaron esta semana; ahí empezó el problema con las raciones."
        nico_orfanato "¿Puedo pasar mañana por la puerta de adelante?"
        marta "Esa es la idea."
        $ pan_orfanato = "completada"
        $ completar_mision("pan_orfanato", "El ladrón era Nico: llevaba el pan a sus amigos. Acordamos cómo reparar lo tomado y Marta coordinará con Nerea las raciones del orfanato.")
        $ agregar_diario("Nico ya no necesita esconder el pan. Marta y Nerea acordaron entregas para los niños recién llegados al orfanato.")
        hide nico_orfanato1
        $ puesta_dialogo = {}
    else:
        marta "No encontré monedas faltantes. Seguí buscando por dónde se llevaron la comida."
    return

label rastro_pan_orfanato:
    if pan_orfanato != "investigar":
        return
    "Junto a la puerta de servicio hay migas y la marca de una suela pequeña. Un hilo verde quedó enganchado en un clavo."
    "El rastro cruza la avenida hacia el anexo del templo. Desde allí sale un niño con un saco del mismo tejido."
    "[player_name!q] lo sigue a distancia hasta la sala de visitas del orfanato."
    $ pan_orfanato = "rastro"
    $ flags["orfanato_abierto"] = True
    $ actualizar_mision("pan_orfanato", objetivo="Busca al niño del saco en el orfanato y averigua por qué se lleva la comida.", progreso="Rastro encontrado")
    return

label dialogo_nico_orfanato:
    if pan_orfanato == "rastro":
        "Nico ve a [player_name!q] y busca una salida entre las camas. [player_name!q] lo alcanza junto a la ventana, sin agarrarlo."
        p neutral "Marta está buscando ese saco. Quiero saber qué hay dentro."
        nico_orfanato "Pan. No hay monedas. No le hice daño a nadie."
        "Abre el saco: hay raciones envueltas por separado. Una tiene dibujada una flor."
        nico_orfanato "Esa es para la chica que no habla todavía. Si le dibujo algo, por lo menos sé que es el suyo."
        nico_orfanato "Llegaron más chicos. La comida alcanza si nadie repite. Pero algunos vienen con hambre de varios días."
        p triste "¿Nerea lo sabe?"
        nico_orfanato "No quiero que piense que no nos cuida. Se queda despierta con Milo. Yo podía encargarme de esto."
        menu:
            "Acompañarlo a hablar con Marta":
                p neutral "Vamos a explicarlo. Puedes ayudar a tus amigos sin tener que esconderte cada noche."
                nico_orfanato "Si se enoja... ¿te quedas?"
                p neutral "Me quedo."
                $ pan_orfanato = "acuerdo"
                $ actualizar_mision("pan_orfanato", objetivo="Habla con Marta y acuerda una solución para Nico y las raciones del orfanato.", progreso="Nico explicó el robo")
            "Escucharlo primero y volver después":
                nico_orfanato "No me voy a ir. Ellos están aquí."
    elif pan_orfanato == "completada":
        nico_orfanato "Hoy entré por la puerta de adelante. Marta hasta me preguntó si quería llevar otro canasto."
        nico_orfanato "Lo mejor es que ya no tengo que mirar si alguien me sigue."
    elif pan_orfanato == "acuerdo":
        nico_orfanato "¿Ya podemos ir con Marta? Llevé el saco vacío. No quiero que piense que lo escondí."
    else:
        nico_orfanato "Soy Nico. Si buscas a Nerea, casi siempre está contando mantas o corrigiendo nombres."
        menu:
            "¿Qué llevas en el saco?":
                nico_orfanato "Cosas para los chicos. No todo tiene que pasar por la mesa de los mayores."
            "¿Quiénes son tus amigos?":
                nico_orfanato "Los de aquí. Cuando llega alguien nuevo le enseño qué cama no cruje. A veces no puede dormir aunque no haya ruido."
            "Nos vemos":
                pass
    return
