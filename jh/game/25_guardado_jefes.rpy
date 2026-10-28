# renpy
# BRAVIESTALE — puntos seguros previos a jefes

init python:
    def qsave_prejefe(nombre="jefe"):
        persistent._ultimo_prejefe = nombre
        # Guardado visible en la página automática; los slots con prefijo
        # privado no aparecen en la pantalla normal de Cargar.
        renpy.save("auto-2")
        renpy.notify("Punto seguro creado.")

label guardar_prejefe(nombre="jefe"):
    $ qsave_prejefe(nombre)
    return
