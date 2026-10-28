# Fuente F-df5725bb2a2c

[Registro de fuentes](../README.md)

**Clasificación:** JH: documentado, no ratificado automáticamente.

**Ruta principal:** `/home/gerardo/Desktop/btm/jh/game/52_arcos_wren.rpy`

**SHA-256 del contenido original:** `df5725bb2a2c2e205640166c3eee5baf2c3b5826390f02464fa2b1219b28423f`

**Copias idénticas localizadas:**

- `/home/gerardo/Desktop/btm/jh/game/52_arcos_wren.rpy`

## Texto conservado

```text
# renpy
# BRAVIESTALE — Arco de Wren (20 años, descendiente de enanos)

label wren_etapa1:
    scene bg_gremio_aventureros
    show wren neutral at sprite_dialogo
    wren "¿Cuánto paga? ¿A qué hora salimos?"
    p "Hola también."
    "Wren parpadea, como si acabara de recordar que las conversaciones suelen empezar por ahí."
    wren "Hola. ¿Cuánto paga?"
    "Wren guarda sus herramientas sin explicar qué hará después del trabajo."
    $ arc_stage["wren"] = max(arc_stage.get("wren", 0), 1)
    return

label wren_etapa2:
    $ audio_scene_start("wren_treatment")
    scene bg_caleta_rovena
    show wren neutral at sprite_dialogo
    "En casa se entiende el dinero: medicinas, comida, libros, ingredientes y cuentas."
    ralf "Ella trabaja en el gremio, hace pociones, estudia y luego viene a vigilar que yo siga respirando."
    wren "Qué exagerado."
    ralf "Dormiste sentada ayer."
    $ arc_stage["wren"] = max(arc_stage.get("wren", 0), 2)
    $ audio_scene_end()
    return

label wren_etapa3:
    $ audio_scene_start("wren_treatment")
    scene bg_caleta_rovena
    show wren neutral at sprite_dialogo
    ralf "Quiero ir a la feria. Y pescar. Y cazar. Quiero hacer cosas normales."
    wren "Puedes hacer cosas normales dentro de la casa."
    ralf "No puedo pasar la vida vivo solo para que tú no tengas miedo."
    "Wren abre la boca para discutir. No encuentra una respuesta que no haya usado ya cien veces y vuelve a cerrarla."
    $ arc_stage["wren"] = max(arc_stage.get("wren", 0), 3)
    $ audio_scene_end()
    return

label wren_etapa4:
    $ audio_scene_start("loss_farewell")
    scene bg_caleta_rovena
    show wren neutral at sprite_dialogo
    "Ralf deja de respirar. Los colgantes de ambos empiezan a brillar."
    wren "No. No te vas."
    "Wren siente a su madre; Ralf, a su padre."
    wren "Fénix."
    "La luz devuelve a Ralf. Los colgantes se rompen: las almas de sus padres ya no necesitan permanecer ancladas."
    ralf "Creo que... estoy bien."
    "Wren ríe y llora al mismo tiempo. Sus ojos tienen un brillo que no estaba allí cuando la conocieron."
    $ flags["ralf_vivo"] = True
    $ flags["arco_wren_completado"] = True
    $ arc_stage["wren"] = 4
    $ modificar_afinidad("wren", 20)
    $ agregar_diario("Wren usó Fénix. Ralf se curó y las almas de sus padres finalmente descansaron.")
    $ audio_scene_end()
    return

label wren_romance:
    if afinidad.get("wren", 0) < 80 or romance_state.get("wren") == "pareja":
        return
    $ audio_scene_start("romance_quiet")
    scene bg_caleta_rovena
    show wren neutral at sprite_dialogo
    wren "No sé hacer esto a medias. Si entro, entro de verdad."
    menu:
        "Quiero lo mismo":
            $ iniciar_romance("wren")
            wren "Bien. Entonces... quédate un rato."
        "No puedo prometerte eso":
            wren "Entonces mejor no empezamos."
    $ audio_scene_end()
    return

label wren_infidelidad:
    if romance_state.get("wren") != "pareja":
        return
    wren "Te dije que no sé hacer esto a medias."
    $ heartbroken["wren"] = True
    $ romance_state["wren"] = "roto"
    return

```
