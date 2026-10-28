# Audience gestures are presentation only: no stats, CTB cost or new fan economy.
init 1110 python:
    renpy.music.register_channel('coliseo_publico',mixer='sfx',loop=False)
    COLISEO_PUBLICO_AUDIO={'victoria':'audio/sfx/coliseo_ovacion.ogg','derrota':'audio/sfx/coliseo_abucheo.ogg'}

    def reaccion_publico_coliseo(resultado):
        path=COLISEO_PUBLICO_AUDIO.get(resultado)
        if path:
            renpy.music.set_volume(.65,channel='coliseo_publico')
            renpy.music.play(path,channel='coliseo_publico',loop=False)

    def gorrak_publico_disponible(actor):
        battle=store.combate_actual
        return bool(battle is not None and getattr(actor,'pid',None)=='prota'
                    and not getattr(battle,'auto',False)
                    and getattr(battle,'bg_combate',None)=='bg_combate_coliseo'
                    and not getattr(battle,'gorrak_gesto_publico',None)
                    and any(getattr(e,'ai_profile',None)=='gorrak' and e.vivo for e in battle.enemies))

    def gesto_publico_gorrak(battle,gesto):
        if battle is not store.combate_actual or gesto not in ('saludo','rival'):
            return
        if not gorrak_publico_disponible(getattr(battle,'turno',None)):
            return
        battle.gorrak_gesto_publico=gesto
        store.flags['gorrak_show_kael']=True
        battle.aviso=('Saludas a las gradas. El público responde con una ovación.' if gesto=='saludo'
                      else 'Reconoces el desafío de Gorrak. Las gradas celebran el gesto.')
        battle.aviso_version=getattr(battle,'aviso_version',0)+1
        renpy.music.set_volume(.45,channel='coliseo_publico')
        renpy.music.play(COLISEO_PUBLICO_AUDIO['victoria'],channel='coliseo_publico',loop=False)
        renpy.restart_interaction()

screen gorrak_publico_gestos(battle):
    modal True
    zorder 35
    key 'game_menu' action Hide('gorrak_publico_gestos')
    frame:
        xpos 24 ypos 235 xsize 566 ysize 300 padding (18,16)
        background marco_combate_don(566,300)
        vbox:
            spacing 12
            text 'Las gradas también están mirando' size 20 color acento_interfaz_combate()
            text 'Un gesto por exhibición. No consume acción ni cambia estadísticas.' size 15 xmaximum 530
            for _gesto,_texto in [('saludo','Saludar a las gradas'),('rival','Reconocer el desafío de Gorrak'),('cancel','Volver a la pelea')]:
                button:
                    id ('gorrak-publico-'+_gesto)
                    xsize 530 ysize 40 padding (8,4)
                    background marco_combate_don(530,40,'boton')
                    hover_background marco_combate_don(530,40,'activo')
                    action ([Hide('gorrak_publico_gestos')] if _gesto=='cancel' else [Function(gesto_publico_gorrak,battle,_gesto),Hide('gorrak_publico_gestos')])
                    text _texto size 17 xalign .5 yalign .5

# Conversations depend on the current save's victories, not global progress.
label dialogo_gorrak_coliseo:
    if flags.get('gorrak_muerto') or (campana_activa() and barco_estado.get('estado')=='operativo'):
        return
    if victorias_gorrak()>=2:
        gorrak "Dos veces. Ya no puedo decir que me distrajeron los aplausos. Acércate, colega."
    elif victorias_gorrak()==1:
        gorrak "Ah, mi derrota más reciente. No te acostumbres al título; pienso recuperarlo."
    else:
        gorrak "Bastián organiza las exhibiciones. Si quieres entrar a la arena, habla con él. Aquí estoy calentando."
    menu:
        "Sobre nuestra primera pelea" if victorias_gorrak()>=1 and not flags.get('gorrak_charla_primera'):
            p "¿Qué viste tú desde el otro lado?"
            if flags.get('gorrak_show_kael'):
                gorrak "Que supiste responderme y luego sostener lo que prometiste. La boca abre la función; las piernas tienen que terminarla."
            else:
                gorrak "Que preferías pelear a hablar. Está bien. Pero si nunca miras las gradas, no sabes si están contigo o buscando la salida."
            gorrak "Ganaste. No voy a quitarte eso para salvar mi orgullo. Lo que hagas con la próxima pelea ya es asunto de los dos."
            $ flags['gorrak_charla_primera']=True
        "Sobre nuestra revancha" if victorias_gorrak()>=2 and not flags.get('gorrak_charla_revancha'):
            p "Esta vez sabías cómo peleaba."
            gorrak "Y por eso cuenta. Yo había preparado una respuesta; tú no te limitaste a repetir la pregunta."
            gorrak "Tampoco conviertas dos victorias en una armadura. El día que entres pensando que ya ganaste, te estaré esperando abajo."
            $ flags['gorrak_charla_revancha']=True
        "¿Cómo se gana uno a las gradas?" if victorias_gorrak()>=1 and not flags.get('gorrak_consejo_publico'):
            gorrak "Dales algo que puedan responder. Un saludo, una pausa, una mirada al rival. No hace falta gritar cada vez que respiras. Eso ya lo hago yo."
            menu:
                "No quiero fingir ser otro.":
                    p "No quiero fingir ser otro."
                    gorrak "Entonces no lo hagas. Si eres de pocas palabras, que tu gesto diga algo. El público nota cuándo te estás poniendo una cara prestada."
                "¿Cobras aparte por las clases de rugidos?":
                    p "¿Cobras aparte por las clases de rugidos?"
                    gorrak "La primera es gratis. Las otras las cobro cuando hayas aprendido a llenar el Coliseo sin mi nombre en el cartel."
                "¿Cómo hago que sigan lo que está pasando?":
                    p "¿Cómo hago que sigan lo que está pasando?"
                    gorrak "Deja que vean cuándo aceptas un reto y cuándo reconoces un buen golpe. No les des la espalda para posar. Tu rival sigue ahí."
            gorrak "Y si alguien está herido de verdad, se acabó el espectáculo. La gente vuelve porque confía en salir de aquí andando, no porque le prometamos sangre."
            $ flags['gorrak_consejo_publico']=True
        "Quiero otra exhibición":
            gorrak "Díselo a Bastián. Él lleva el cartel y los turnos; yo me encargo de darte trabajo."
        "Despedirse":
            return
    return
