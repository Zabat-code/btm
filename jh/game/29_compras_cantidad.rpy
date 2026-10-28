# Compra de varios objetos sin repetir la conversación de la tienda.
init python:
    def limite_compra(item, precio):
        if precio <= 0:
            return 0
        return max(0, min(10 - store.inventario.get(item, 0), store.oro // precio))

    def comprar_cantidad(item, precio, cantidad):
        cantidad = min(max(0, int(cantidad)), limite_compra(item, precio))
        if not cantidad:
            return 0
        real = agregar_item_limitado(item, cantidad)
        store.oro -= real * precio
        return real

screen compra_cantidad(item, precio, maximo):
    modal True
    zorder 70
    default cantidad = 1
    $ nombre = nombre_item_visible(item)
    $ poseidos = inventario.get(item, 0)
    $ total = cantidad * precio
    add Solid("#000000aa")
    frame:
        xalign .5
        yalign .5
        xsize 540
        padding (28, 24)
        background marco_combate_don(540, 300)
        vbox:
            spacing 16
            text "Comprar [nombre]" size 26 color "#d8c39a"
            text "Tienes [poseidos]/10 · Precio por unidad: [precio] monedas" size 18
            text "Monedas disponibles: [oro]" size 18 color "#f2d27b"
            hbox:
                spacing 22
                textbutton "−" action SetScreenVariable("cantidad", cantidad - 1) sensitive cantidad > 1
                text "[cantidad]" size 26 yalign .5
                textbutton "+" action SetScreenVariable("cantidad", cantidad + 1) sensitive cantidad < maximo
                textbutton "Máximo ([maximo])" action SetScreenVariable("cantidad", maximo)
            text "Total: [total] monedas · Te quedan [oro - total]" size 19
            hbox:
                spacing 24
                textbutton "Comprar" action Return(cantidad) sensitive 1 <= cantidad <= maximo
                textbutton "Cancelar" action Return(0)
    key "game_menu" action Return(0)

label compra_old_nessa(item, precio):
    $ _limite_nessa = limite_compra(item, precio)
    if _limite_nessa > 0:
        call screen compra_cantidad(item, precio, _limite_nessa)
        if _return:
            $ _comprados_nessa = comprar_cantidad(item, precio, _return)
    return
