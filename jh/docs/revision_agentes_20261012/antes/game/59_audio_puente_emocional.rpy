# El puente mantiene su banda sonora aunque cambie el interlocutor o termine un combate.
# Las imágenes y el encuadre propuestos se revisan aparte; aquí solo cambia el audio.
default audio_puente_fase = None

init -29 python:
    AUDIO_PUENTE_FASES = {
        # (tema, volumen musical, ambiente, volumen ambiente, transición)
        "combate": ("battle_boss", .76, None, 0., .25),
        "distraccion": ("battle_boss", .48, None, 0., .25),
        "caida": (None, 0., None, 0., .18),
        "duelo": ("loss_farewell", .36, None, 0., .45),
        "huida": (None, 0., None, 0., 1.2),
        "lluvia": (None, 0., "rain_soft", .14, 1.2),
        "refugio": (None, 0., "rain_soft", .10, 1.1),
    }

    def audio_puente_restaurar():
        fase = getattr(store, "audio_puente_fase", None)
        if fase not in AUDIO_PUENTE_FASES:
            return False
        tema, volumen, ambiente, avolumen, fade = AUDIO_PUENTE_FASES[fase]
        _audio_play("music", AUDIO_MUSIC.get(tema), True, fade, fade, volumen)
        _audio_play("ambience", AUDIO_AMBIENCE.get(ambiente), True, fade, fade, avolumen)
        return True

    def audio_puente_cambiar(fase):
        if fase not in AUDIO_PUENTE_FASES:
            raise Exception("Fase de audio del puente desconocida: " + str(fase))
        store.audio_puente_fase = fase
        audio_puente_restaurar()

    def audio_puente_finalizar(restaurar=True):
        estaba_activo = getattr(store, "audio_puente_fase", None) is not None
        store.audio_puente_fase = None
        renpy.music.stop(channel="gotera", fadeout=.25)
        if restaurar and estaba_activo:
            audio_restore_world()

    # También conserva duelo/silencio/lluvia al cargar una partida en esta escena.
    config.after_load_callbacks.append(audio_puente_restaurar)

    GOTERA_KARMILLA_INTERVALO = 90.0
    GOTERA_KARMILLA_ARCHIVO = "audio/ambience/gotera_karmilla-v1.ogg"
    renpy.music.register_channel("gotera", mixer="sound", loop=False, stop_on_mute=True)

    def gotera_karmilla_activa():
        return (store.audio_puente_fase == "refugio"
                and store.current_node == "casa_karmilla_interior"
                and store.combate_actual is None)

    def gotera_karmilla_sonar():
        if gotera_karmilla_activa():
            renpy.music.play(GOTERA_KARMILLA_ARCHIVO, channel="gotera", loop=False, relative_volume=.18)

    config.overlay_screens.append("gotera_casa_karmilla")

screen gotera_casa_karmilla():
    if gotera_karmilla_activa() and not main_menu:
        timer GOTERA_KARMILLA_INTERVALO repeat True action Function(gotera_karmilla_sonar)
