# Presentación común a las seis pruebas y a la elección de nivel cinco.
default dones_presentados = []

init python:
    DON_DESPERTAR = {
        "fuego": "Un calor nuevo recorre tus manos. La primera llama responde a tu voluntad.",
        "agua": "El aire se llena de gotas suspendidas. Por primera vez, puedes guiar su corriente.",
        "tierra": "Sientes el peso del suelo bajo tus pies. Una pequeña roca se eleva al extender la mano.",
        "aire": "Una corriente gira a tu alrededor. El viento se detiene un instante, esperando tu señal.",
        "luz": "Una claridad tibia nace entre tus dedos. Incluso con los ojos cerrados, sabes que está ahí.",
        "sombra": "Las sombras se alargan hacia tu mano. Su silencio ya no te resulta ajeno.",
    }

    def magia_inicial_don(elemento):
        return next(m for m in MAGIA_PROTA[elemento] if m.get("nivel", 1) == 1)

transform don_tarjeta_entrada:
    alpha 0.0
    yoffset 24
    ease 0.6 alpha 1.0 yoffset 0

screen don_recibido(elemento, magia):
    modal True
    zorder 160
    add Solid("#070b13dc")
    frame at don_tarjeta_entrada:
        xalign 0.5
        yalign 0.5
        xsize 850
        padding (42, 34)
        background marco_interfaz_don()
        vbox:
            xalign 0.5
            spacing 22
            text "UN DON HA DESPERTADO" size 22 color "#d8c39a" xalign 0.5
            text ("DON DE " + elemento.upper()) size 54 color DON_COLORS[elemento] xalign 0.5
            text DON_DESPERTAR[elemento] size 22 color "#ece5d9" text_align 0.5 xsize 740
            null height 8
            text "MAGIA BÁSICA APRENDIDA" size 18 color "#b9b3a8" xalign 0.5
            text magia["nombre"] size 34 color DON_COLORS[elemento] xalign 0.5
            text ("Disponible desde ahora · " + str(magia["mp"]) + " MP") size 18 color "#ece5d9" xalign 0.5
            textbutton "Continuar":
                xalign 0.5
                action Return()

label presentar_don_recibido:
    if player_don in DON_DESPERTAR and player_don not in dones_presentados:
        $ _magia_don_inicial = magia_inicial_don(player_don)
        $ audio_gift_start(player_don)
        $ audio_magic(_magia_don_inicial)
        call screen don_recibido(player_don, _magia_don_inicial)
        $ audio_restore_world()
        $ dones_presentados.append(player_don)
        $ _nombre_magia_don = _magia_don_inicial["nombre"]
        $ agregar_diario("Mi Don de " + player_don.capitalize() + " despertó. Aprendí " + _nombre_magia_don + ", su primera magia, y puedo usarla desde ahora.")
    return
