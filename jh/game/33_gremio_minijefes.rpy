# renpy
# BRAVIESTALE — encargos de gremio con minijefes de regla propia.

label gremio_minijefes:
    menu:
        "Mantícora Alfa" if estado_encargo_gremio("manticora") == "aceptado":
            call miniboss_manticora
        "Cíclope Acorazado" if estado_encargo_gremio("ciclope") == "aceptado":
            call miniboss_ciclope
        "Sirena Matriarca" if estado_encargo_gremio("sirena") == "aceptado":
            call miniboss_sirena
        "Volver":
            return
    jump gremio_minijefes

label miniboss_manticora:
    $ qsave_prejefe("Mantícora Alfa")
    $ _e = crear_enemigo_db("manticora_alfa")
    $ setattr(_e, "habilidad_turno_1", "vulnerabilidad_grupal")
    $ _fondo_encargo = fondo_objetivo_encargo("manticora")
    call iniciar_batalla([_e], _fondo_encargo)
    if _return:
        $ flags["gremio_manticora"]=True
        $ resolver_encargo_gremio("manticora")
    return

label miniboss_ciclope:
    $ qsave_prejefe("Cíclope Acorazado")
    $ _e = crear_enemigo_db("ciclope_acorazado")
    $ _fondo_encargo = fondo_objetivo_encargo("ciclope")
    call iniciar_batalla([_e], _fondo_encargo)
    if _return:
        $ flags["gremio_ciclope"]=True
        $ resolver_encargo_gremio("ciclope")
    return

label miniboss_sirena:
    $ qsave_prejefe("Sirena Matriarca")
    $ _e = crear_enemigo_db("sirena_matriarca")
    $ _fondo_encargo = fondo_objetivo_encargo("sirena")
    call iniciar_batalla([_e], _fondo_encargo)
    if _return:
        $ flags["gremio_sirena"]=True
        $ resolver_encargo_gremio("sirena")
    return
