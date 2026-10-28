# Noche garantizada de la demo (P0-4 · 18/10/2026).
#
# Contexto: el sistema de convivencia (69_convivencia_companeros.rpy) exige
# `campana_activa()`, y la copia de demo la anula a propósito
# (00_demo_edicion.rpy la fuerza a False). Por eso la demo no mostraba NINGUNA
# escena nocturna: no era improbable, era inalcanzable (el 0,35 nunca llegaba a
# sortearse). Esta escena ofrece UNA noche determinista en la Ciudadela sin
# activar la campaña ni depender del sorteo.
#
# Alcance: solo se ejecuta cuando `demo_limite_ciudadela` es True (copia de demo,
# o JH con el flag forzado en QA). En JH maestro el flag es False, así que la
# campaña y sus escenas nocturnas no se ven afectadas.
#
# Se llama desde `dormir_ciudadela` (31_ciudadela_dialogos.rpy) y desde la
# transición de noche de la opción «esperar», una sola vez por partida.

label demo_noche_ciudadela:
    $ flags["demo_noche_ciudadela"] = True
    "La Ciudadela baja la voz. En la penumbra, el grupo se detiene a descansar."
    if campana_vivo("mira"):
        show mira neutral at sprite_dialogo
        mira "Pensé que dormirías. Mañana hay mucho por hacer."
        p "Pensé lo mismo."
        mira "Repasé los suministros antes de subir. Con lo que llevamos aguantamos unos días; no más."
        p "¿Y tú? ¿También te quedaste despierta?"
        mira "Solo comprobaba que no te faltara nada. Es una costumbre."
        if "dorian" in party_activa and campana_vivo("dorian"):
            show dorian neutral at sprite_dialogo_orientado("dorian")
            dorian "Si van a quedarse despiertos, al menos pongan a alguien en la puerta."
            mira "Duerme tú. Yo ya estoy aquí."
            dorian "Eso quería oír."
            hide dorian
        mira "Intenta descansar. Necesitarás la cabeza despejada."
        hide mira
    else:
        "El grupo se acomoda en silencio. Mañana habrá que seguir."
    return
