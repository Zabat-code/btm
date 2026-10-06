# Prueba de cinco sprites con la misma pose: atributos como en Randel Tales.
# El neutral conserva el arte original. No incluye parpadeo ni boca animada.
image dorian neutral = expresion_compuesta("dorian", "neutral")
image dorian feliz = expresion_compuesta("dorian", "feliz")
image dorian triste = expresion_compuesta("dorian", "triste")
image dorian enojado = expresion_compuesta("dorian", "enojado")
image dorian sorprendido = expresion_compuesta("dorian", "sorprendido")

# La prueba no cambia afinidad, misiones, tiempo ni flags de historia.
label prueba_expresiones_dorian:
    show dorian neutral at sprite_dialogo_orientado("dorian")
    dorian "¿Qué pasa? Te escucho."
    show dorian feliz at sprite_dialogo_orientado("dorian")
    dorian feliz "¡Eso sí que es una buena noticia!"
    show dorian triste at sprite_dialogo_orientado("dorian")
    dorian triste "A veces siento que todo esto me queda grande."
    show dorian enojado at sprite_dialogo_orientado("dorian")
    dorian enojado "No pienso quedarme de brazos cruzados."
    show dorian sorprendido at sprite_dialogo_orientado("dorian")
    dorian sorprendido "¿Cómo? ¿De verdad pasó eso?"
    show dorian neutral at sprite_dialogo_orientado("dorian")
    dorian neutral "Bueno. Sigamos."
    return
