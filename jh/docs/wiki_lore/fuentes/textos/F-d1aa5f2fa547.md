# Fuente F-d1aa5f2fa547

[Registro de fuentes](../README.md)

**Clasificación:** JH: documentado, no ratificado automáticamente.

**Ruta principal:** `/home/gerardo/Desktop/btm/jh/game/29_compras_cantidad.rpy`

**SHA-256 del contenido original:** `d1aa5f2fa54774030a874f5ec298efd91f4d66834eda43f11f6c1da02d9aa511`

**Copias idénticas localizadas:**

- `/home/gerardo/Desktop/btm/jh/game/29_compras_cantidad.rpy`
- `/home/gerardo/Desktop/btm/backups/playtest-20261006-1745/29_compras_cantidad.rpy`
- `/home/gerardo/Desktop/btm/backups/ajustes-sin-imagenes-20261003/game/29_compras_cantidad.rpy`
- `/home/gerardo/Desktop/btm/backups/pendientes-completos-20261003/game/29_compras_cantidad.rpy`

## Texto conservado

```text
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
        background Solid("#211b14")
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

```
