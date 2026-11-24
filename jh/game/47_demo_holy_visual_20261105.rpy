# Puesta de Holy para la demo; el arte original de la lámina se conserva intacto.
default demo_ocultar_hud = False
image demo_ysolda_conjuro = "images/rituales_20261011/ysolda-conjuro-recorte-v2-20261105.webp"
image demo_holy_esfera = "images/rituales_20261011/holy-esfera-fx-20261105.webp"

transform demo_ysolda_entrada:
    xanchor 0.0 yanchor 0.0 xpos 1300 ypos 140 zoom 1.05
    ease 1.0 xpos 895

transform demo_holy_expansion:
    xanchor 0.5 yanchor 0.5 xpos 914 ypos 230 zoom 0.035
    linear 2.0 zoom 12.0

screen demo_cartel_final():
    modal True
    zorder 300
    add Solid("#080b12")
    textbutton "BRAVIESTALE\n\nFIN DE LA DEMOSTRACIÓN":
        xalign 0.5
        yalign 0.5
        text_xalign 0.5
        text_text_align 0.5
        text_size 48
        text_color "#ffffff"
        background None
        hover_background None
        action Return()
    key "dismiss" action Return()
