# renpy
# BRAVIESTALE — identidad visual dinámica por Don

init -25 python:
    DON_COLORS = {
        None: "#d8c39a",
        "fuego": "#d9644a", "agua": "#4f88c7", "tierra": "#8a7a46",
        "aire": "#7db8c9", "luz": "#d7b85a", "sombra": "#7664a8",
    }
    def color_primario_don(don=None):
        if don is None: don = getattr(store, "player_don", None)
        return DON_COLORS.get(don, "#d8c39a")
