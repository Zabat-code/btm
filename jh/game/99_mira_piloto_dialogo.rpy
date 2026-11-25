# Piloto reversible de boca/parpadeo para Mira.
#
# Los PNG son opt-in: mientras no existan capas aprobadas y alineadas, todas
# las funciones devuelven el sprite original. No se sustituye ninguna
# expresión ni se habilita lip-sync.
default mira_piloto_hablante = None
default mira_piloto_estado = "neutral"

init -4 python:
    MIRA_PILOTO_BOCA = "images/sprites/personajes/mira/extras/mouth_open_aprobada.webp"
    MIRA_PILOTO_OJOS_CERRADOS = "images/sprites/personajes/mira/extras/eyes_closed.webp"
    # La capa aprobada se activa solo si el motor puede cargar el recurso.
    MIRA_PILOTO_BOCA_DISPONIBLE = renpy.loadable(MIRA_PILOTO_BOCA)
    MIRA_PILOTO_OJOS_DISPONIBLES = renpy.loadable(MIRA_PILOTO_OJOS_CERRADOS)

    # Las capas futuras deben ser PNG RGBA de 1024x1536, transparentes salvo
    # la región facial y alineadas con personajes/mira/base.webp. Sin ambas
    # comprobaciones, el fallback es el recurso ya registrado por el juego.
    if MIRA_PILOTO_BOCA_DISPONIBLE:
        renpy.image("mira piloto boca_abierta", im.Composite(
            (1024, 1536), (0, 0), expresion_compuesta("mira", "neutral"),
            (0, 0), MIRA_PILOTO_BOCA))
    if MIRA_PILOTO_OJOS_DISPONIBLES:
        renpy.image("mira piloto parpadeo", im.Composite(
            (1024, 1536), (0, 0), expresion_compuesta("mira", "neutral"),
            (0, 0), MIRA_PILOTO_OJOS_CERRADOS))

    def mira_piloto_neutral(pid, imagen):
        return pid == "mira" and imagen.split()[0] == "mira" and \
            tuple(imagen.split()[1:]) in (("neutral",), ("1",))

    def imagen_mira_piloto(pid, imagen):
        if not mira_piloto_neutral(pid, imagen):
            return imagen
        estado = getattr(store, "mira_piloto_estado", "neutral")
        if estado == "hablando" and getattr(store, "mira_piloto_hablante", None) == pid and MIRA_PILOTO_BOCA_DISPONIBLE:
            return "mira piloto hablando"
        if estado == "idle" and MIRA_PILOTO_OJOS_DISPONIBLES:
            return "mira piloto idle"
        return imagen

    def resetear_mira_piloto():
        store.mira_piloto_hablante = None
        store.mira_piloto_estado = "neutral"

# Solo se selecciona desde Python cuando eyes_closed.webp existe. La pausa
# irregular evita un ciclo rápido y no pretende sincronizarse con una voz.
image mira piloto idle:
    "mira neutral"
    choice:
        pause 2.4
    choice:
        pause 2.8
        pause 3.6
        pause 4.2
    ("mira piloto parpadeo" if MIRA_PILOTO_OJOS_DISPONIBLES else "mira neutral")
    pause .10
    "mira neutral"
    repeat

# Alternancia visual durante la revelación; no representa fonemas.
image mira piloto hablando:
    # Ritmo de habla natural: boca abierta más prolongada que cerrada,
    # pausas irregulares. Evita el efecto de masticado del 0.20/0.20.
    "mira neutral"
    pause .10
    ("mira piloto boca_abierta" if MIRA_PILOTO_BOCA_DISPONIBLE else "mira neutral")
    pause .32
    ("mira piloto boca_abierta" if MIRA_PILOTO_BOCA_DISPONIBLE else "mira neutral")
    pause .10
    "mira neutral"
    pause .25
    repeat
