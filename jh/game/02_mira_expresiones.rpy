# Misma pose y cinco expresiones, usando el sprite original como referencia.
image mira neutral = expresion_compuesta("mira", "neutral")
image mira feliz = expresion_compuesta("mira", "feliz")
image mira triste = expresion_compuesta("mira", "triste")
image mira enojada = expresion_compuesta("mira", "enojada")
image mira sorprendida = expresion_compuesta("mira", "sorprendida")

label prueba_expresiones_mira:
    show mira neutral at sprite_dialogo
    mira "Bueno, te escucho."
    show mira feliz at sprite_dialogo
    mira feliz "¡Me alegra que hayas vuelto!"
    show mira triste at sprite_dialogo
    mira triste "Pensé que iba a ser más fácil."
    show mira enojada at sprite_dialogo
    mira enojada "La próxima vez, avisá antes de hacer algo así."
    show mira sorprendida at sprite_dialogo
    mira sorprendida "¿En serio? No me lo esperaba."
    show mira neutral at sprite_dialogo
    mira neutral "Ahora sí. ¿Qué necesitabas?"
    return
