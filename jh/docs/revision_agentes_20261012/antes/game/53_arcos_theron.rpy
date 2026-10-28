# renpy
# BRAVIESTALE — Arco de Theron (21 años)

label theron_etapa1:
    scene bg_biblioteca
    show theron neutral at sprite_dialogo
    "Theron está enterrado entre libros. Wren está unas mesas más allá; ambos se reconocen, pero ninguno interrumpe al otro."
    theron "Llevo tres años trabajando en una teoría de acoplamiento rúnico. Occam puso su nombre encima."
    theron "Necesito gente que sepa abrir una cerradura sin escribir un tratado sobre ella."
    "Theron ajusta el martillo que lleva junto a sus herramientas."
    theron "Para ajustar mecanismos. Si algo intenta matarnos, también sirve para eso."
    $ arc_stage["theron"] = max(arc_stage.get("theron", 0), 1)
    return

label theron_etapa2:
    scene bg_bosque_gris
    show theron neutral at sprite_dialogo
    theron "El diario está codificado. Según mis fuentes, el códice está en una casa abandonada de estas ruinas."
    "Tras enfrentarse a monstruos, Theron encuentra el códice y descifra el diario casi de inmediato."
    theron "Bien. Ahora puedo demostrarlo."
    $ arc_stage["theron"] = max(arc_stage.get("theron", 0), 2)
    return

label theron_etapa3:
    scene bg_biblioteca
    show theron neutral at sprite_dialogo
    "Theron deja su bolso en el suelo con demasiado cuidado."
    theron triste "Me expulsaron."
    p "¿Qué?"
    theron "Occam dijo que robar documentos basta para una expulsión. Yo señalé que él me robó tres años de trabajo. No ayudó."
    theron "Mis padres viven muy al norte de Extenia. No pienso volver a casa derrotado."
    theron "Déjenme viajar con ustedes hasta reunir dinero... o encontrar una teoría que valga más que mi regreso."
    $ flags["theron_desbloqueado"] = True
    $ arc_stage["theron"] = max(arc_stage.get("theron", 0), 3)
    $ agregar_diario("Theron fue expulsado. Después de nuestra misión, está dispuesto a unirse al grupo si se lo propongo.")
    return

label theron_etapa4:
    scene bg_quazelia
    show theron neutral at sprite_dialogo
    theron "Mi teoría estaba equivocada."
    p "No pareces triste."
    "Theron sonríe. Es probablemente la primera vez que lo ves olvidar que intenta parecer serio."
    theron feliz "Estoy extremadamente feliz."
    theron "Las runas no son recipientes. Son interfaces: se acoplan al campo mágico. La resonancia aumenta la capacidad de forma no lineal."
    theron "Aquí lo usan como si fuera dos más dos."
    $ flags["theron_quazelia"] = True
    $ arc_stage["theron"] = max(arc_stage.get("theron",0),3)
    $ modificar_afinidad("theron", 15)
    return

label theron_quazelia_dia(d):
    scene bg_quazelia
    show theron neutral at sprite_dialogo
    if d == 1:
        theron "Esta mañana la biblioteca me demostró que tres capítulos de mis notas son inútiles."
        ree "Y esta tarde casi nos estrellas por mirar esos mismos números."
    elif d == 2:
        theron "Ree insiste en que mire afuera. Es una instrucción científicamente imprecisa."
        ree "Y sigue siendo correcta."
    elif d == 3:
        theron "El motor no almacena la energía. La atrae y la regula. Yo confundí recipiente con válvula."
    elif d == 4:
        theron "Corregí el giro antes de poder calcularlo. No sé cómo sentirme al respecto."
        ree "Orgulloso. Se llama aprender."
    else:
        theron "Ya puedo pilotar. Y ahora sé exactamente cuánto no sé. Es una sensación maravillosa."
    return

label theron_regreso_occam:
    if flags.get("theron_final_occam") or not campana_disponible("theron"):
        return
    scene bg_monasterio
    show theron neutral at sprite_dialogo
    "Los altos mandos académicos observan el avión y luego a Theron."
    "—¿Cuánto quiere por compartir este conocimiento?"
    theron "Muy importante. Pero las cosas en orden."
    theron "Occam: según su teoría, ¿qué ocurre cuando dos matrices alcanzan resonancia de fase?"
    occam "La energía... aumenta linealmente."
    theron "Incorrecto. Ese fue mi primer modelo."
    theron "¿Y la condición de colapso cuando la realimentación supera el ancla material?"
    "Occam no responde."
    theron "No estaba en el documento que robó."
    occam "Usted mismo admite que la teoría era incorrecta."
    theron "Sí. Me equivoqué durante tres años. Usted me robó hasta mis errores."
    menu:
        "Exigir el puesto de Occam":
            $ flags["theron_final_occam"] = "puesto"
            theron "Quiero su puesto. Al menos hasta que la institución encuentre a alguien que investigue de verdad."
        "Rechazar el puesto y exigir su salida":
            $ flags["theron_final_occam"] = "campo"
            theron "No quiero su silla. Estoy demasiado ocupado. Pero él no debería conservarla."
        "Perdonarlo, registrar la verdad y compartir el conocimiento":
            $ flags["theron_final_occam"] = "perdon"
            theron "Corrijan la autoría. Dejen constancia de lo ocurrido. Y después compartamos el conocimiento."
    $ flags["arco_theron_completado"] = True
    $ arc_stage["theron"] = 4
    return
