# Criaturas con magia natural: efectos visibles, sin halo de un Don humano.
init 991 python:
    MAGIA_NATURAL_ESPECIES = {
        "lobo_ceniza":("fuego","Aliento de ceniza"),
        "lobo_salvaje":("aire","Ráfaga del bosque"),
        "jabali_acorazado":("tierra","Sacudida de tierra"),
        "jabalí_acorazado":("tierra","Sacudida de tierra"),
        "arana_bosque":("sombra","Niebla tóxica"),
        "murcielago":("aire","Eco cortante"),
        "karmilla":("aire","Ráfaga de plumas"),
    }
    _natural_crear_previo=crear_enemigo_db
    def crear_enemigo_db(eid,nivel_objetivo=None):
        actor=_natural_crear_previo(eid,nivel_objetivo)
        if eid in MAGIA_NATURAL_ESPECIES and actor.nivel>=7 and not getattr(actor,"es_jefe",False):
            actor.magia_natural=MAGIA_NATURAL_ESPECIES[eid]
            actor.mp_max=max(actor.mp_max,6);actor.mp=max(actor.mp,6)
        return actor

    _natural_ia_previa=ejecutar_ia_enemigo
    def ejecutar_ia_enemigo(actor):
        natural=getattr(actor,"magia_natural",None)
        if natural and not getattr(actor,"ai_profile",None):
            actor.turno_magia_natural=getattr(actor,"turno_magia_natural",0)+1
            if actor.turno_magia_natural%3==0 and actor.mp>=2 and not actor.estados.get("silencio"):
                objetivos=heroes_vivos()
                if objetivos:
                    elemento,nombre=natural
                    magia={"id":"natural_"+actor.pid,"nombre":nombre,"mp":2,"tipo":"ofensiva","elemento":elemento,"poder":6}
                    objetivo=renpy.random.choice(objetivos)
                    return actor.nombre+" usa "+nombre+": "+ejecutar_magia(actor,magia,objetivo)
        return _natural_ia_previa(actor)

    # Las IA especializadas ya poseen magia: mostrar sus efectos sin duplicar
    # el ritual cuando el daño procede de ejecutar_magia.
    _natural_dano_previo=dano_magico
    def dano_magico(actor,objetivo,poder,elemento=None,no_elemental=False):
        if actor.es_enemigo and store.ritual_actor_activo is None and renpy.get_screen("battle_hud") and persistent.ritmo_rituales!="instantanea":
            duracion=.8 if persistent.ritmo_rituales=="completa" else .35
            renpy.show_screen('ritual_secuencia',visual=RitualVisual(actor,[objetivo],{"tipo":"ofensiva","elemento":elemento},duracion))
            renpy.pause(duracion,hard=True)
            renpy.hide_screen('ritual_secuencia')
        return _natural_dano_previo(actor,objetivo,poder,elemento,no_elemental)
