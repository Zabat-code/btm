# Temas persistentes: solo la despedida termina una visita al NPC.
# Las decisiones de historia/comercio conservan sus ramas y retornos.
default sesion_conversacion = None

init 990 python:
    _menu_antes_conversaciones = menu
    _despedidas_conversacion = {
        "despedirse", "nos vemos", "hasta mañana", "adiós", "adios",
        "nada", "nada, gracias", "no, gracias", "gracias", "me voy",
        "luego hablamos", "luego vuelvo", "volver después", "seguir viaje", "suerte", "volver",
    }

    def es_despedida_conversacion(texto):
        return texto.strip().rstrip(".!…").casefold() in _despedidas_conversacion

    def menu_conversacion(items, **kwargs):
        sesion = store.sesion_conversacion
        if sesion is None or store.combate_actual is not None:
            return _menu_antes_conversaciones(items, **kwargs)
        lugar = renpy.get_filename_line()
        # Solo el menú de temas, no los submenús (por ejemplo «Volver»
        # desde un trueque o «Ahora no» desde un encargo), cierra la visita.
        salidas = [(titulo, valor) for titulo, valor in items
                   if valor is not None and es_despedida_conversacion(titulo)]
        if sesion["menu"] is None and salidas:
            sesion["menu"] = lugar
        raiz = sesion["menu"] == lugar
        if raiz:
            sesion["entrando"] = False
        presentados = [("Despedirse" if raiz and es_despedida_conversacion(titulo) else titulo, valor)
                       for titulo, valor in items]
        resultado = _menu_antes_conversaciones(presentados, **kwargs)
        if raiz and any(resultado == getattr(valor, "value", valor) for titulo, valor in salidas):
            sesion["cerrada"] = True
        return resultado

    menu = menu_conversacion

    _argumentos_dialogo_anteriores = config.say_arguments_callback
    def argumentos_dialogo_conversacion(who, *args, **kwargs):
        if _argumentos_dialogo_anteriores:
            args, kwargs = _argumentos_dialogo_anteriores(who, *args, **kwargs)
        sesion = store.sesion_conversacion
        if sesion and sesion["entrando"] and kwargs.get("interact", True):
            lugar = renpy.get_filename_line()
            if lugar in sesion["saludos"]:
                # Volver directamente a los temas, sin pedir clics para repetir
                # la misma apertura. Las respuestas del tema siguen completas.
                kwargs["interact"] = False
            else:
                sesion["saludos"].append(lugar)
        return args, kwargs
    config.say_arguments_callback = argumentos_dialogo_conversacion

    def registrar_menu_conversacion():
        if store.sesion_conversacion is not None:
            store.sesion_conversacion["menu"] = renpy.get_filename_line()
            store.sesion_conversacion["entrando"] = False

    def despedir_conversacion():
        if store.sesion_conversacion is not None:
            store.sesion_conversacion["cerrada"] = True
        # Function no debe devolver bool: cerraría otras pantallas.

label ejecutar_conversacion_estandar(npc, etiqueta):
    if sesion_conversacion is not None:
        call expression etiqueta pass (npc)
        return
    $ sesion_conversacion = {"npc":npc, "menu":None, "cerrada":False, "nodo":current_node, "saludos":[], "entrando":True}
    while not sesion_conversacion["cerrada"]:
        $ sesion_conversacion["menu"] = None
        $ sesion_conversacion["entrando"] = True
        call expression etiqueta pass (npc)
        if current_node != sesion_conversacion["nodo"]:
            # Un viaje o una escena que mueve al grupo acaba esta visita.
            $ sesion_conversacion["cerrada"] = True
        elif sesion_conversacion["menu"] is None and not sesion_conversacion["cerrada"]:
            # NPC sin más temas: salida visible, sin repetir su escena/encargo.
            menu:
                "Despedirse":
                    $ despedir_conversacion()
    $ sesion_conversacion = None
    return
