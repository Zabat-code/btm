# Prerequisites use existing saved flags; no persistent/global knowledge leaks.
init -10 python:
    from conversation_context import conoce_pociones, tema_dupocion_disponible, prueba_aire_disponible, conoce_don_portador, prueba_don_dialogo_disponible

label miranda_explicar_pociones:
    p "¿Qué me recomiendas llevar al bosque?"
    miranda "Una poción para recuperar salud si te hieren y un antídoto para los estados que pueda tratar. No son el mismo preparado."
    menu:
        "¿La poción me pondrá en pie si caigo?":
            p "¿La poción me pondrá en pie si caigo?"
            miranda "No. Cura a quien sigue consciente; no reanima a un caído. Para eso necesitas un estimulante o ayuda preparada para reanimar."
        "Con lo que me conoces, podrías venderme la estantería entera.":
            p "Con lo que me conoces, podrías venderme la estantería entera."
            miranda "Y después tendría que ir a buscarte porque no podrías cargarla. Empecemos por que sepas qué estás comprando."
        "¿Cómo sé cuál usar cuando alguien esté herido?":
            p "¿Cómo sé cuál usar cuando alguien esté herido?"
            miranda "Mira qué le pasa antes de abrir el frasco. La poción recupera salud. El antídoto trata ciertos estados, pero no devuelve esa salud ni elimina cualquier maldición."
    miranda "Si la herida es leve, no desperdicies un preparado mayor. Y si alguien cae, no pierdas tiempo dándole una poción que no puede reanimarlo."
    $ flags["dialogo_pociones_explicadas"] = True
    return
