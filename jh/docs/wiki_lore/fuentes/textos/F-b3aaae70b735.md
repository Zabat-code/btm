# Fuente F-b3aaae70b735

[Registro de fuentes](../README.md)

**Clasificación:** JH: documentado, no ratificado automáticamente.

**Ruta principal:** `/home/gerardo/Desktop/btm/jh/game/20_tutorial.rpy`

**SHA-256 del contenido original:** `b3aaae70b735fccd5d3f69c7579ec79beffb0010dce7873d2b0a7b9a5d59d035`

**Copias idénticas localizadas:**

- `/home/gerardo/Desktop/btm/jh/game/20_tutorial.rpy`

## Texto conservado

```text
# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 20_tutorial.rpy
#  Tutorial: 3 bloques (Mañana/Tarde/Noche), dones, decisiones
#  Termina al NIVEL 3 + DON
# ════════════════════════════════════════════════════════════════

init python:
    def decision_tutorial(tipo):
        if tipo == "agresiva":
            store.tinte_sombra += 1
            store.contador_agresivo += 1
        elif tipo == "suave":
            store.tinte_luz += 1
            store.contador_tranquilo += 1
        else:
            store.contador_noble += 1
        store.tutorial_decisiones_hechas += 1

    def puede_ofrecer_don():
        if store.player_don is not None:
            return False
        if store.tutorial_decisiones_hechas < 6:
            return False
        return True

    def don_ofrecido_por_tinte():
        if not puede_ofrecer_don():
            return None
        if store.tinte_sombra >= 4:
            return "sombra"
        if store.tinte_luz >= 4:
            return "luz"
        return None

    def tutorial_check_nivel():
        if store.nivel >= 3 and store.player_don is not None and not store.tutorial_completo:
            store.tutorial_completo = True
            store.flags["tutorial_completo"] = True
            store.flags["nivel_5"] = True
            fijar_objetivo_principal(
                "Defender Aldenbrock",
                "Alcancé el nivel 3 y recibí un Don. El ataque contra la aldea está a punto de comenzar.",
                "Prepárate para defender Aldenbrock.",
                False,
            )
            agregar_diario("El tutorial terminó: alcancé el nivel 3 y recibí un Don.")
            return True
        return False

    def tutorial_enemigo_matado():
        store.tutorial_enemigos_matados += 1

    def otorgar_don_nivel5(elemento):
        store.player_don = elemento
        store.flags["tutorial_don_obtenido"] = True
        store.flags["nivel_5"] = True
        fijar_objetivo_principal(
            "Prepararme para partir",
            "Alcancé el nivel 3 y recibí mi Don. Aldenbrock sigue siendo mi hogar, pero ahora debo decidir qué asuntos terminar antes de partir.",
            "Completa tus asuntos pendientes en Aldenbrock.",
            True,
        )
        agregar_diario("Alcancé el nivel 3 y recibí el Don de " + elemento.capitalize() + ".")

label ofrecer_don_nivel5:
    if player_don is not None or flags.get("don_nivel5_ofrecido", False):
        return
    $ flags["don_nivel5_ofrecido"] = True
    scene bg_plaza_aldenbrock
    "Alcanzaste el nivel 3. Tu cuerpo y tu voluntad ya pueden sostener un Don."
    "Recuerdas las enseñanzas de los aldeanos. Una de esas fuerzas empieza a responder a tu voluntad."
    menu:
        "Recibir el Don de Fuego":
            $ otorgar_don_nivel5("fuego")
        "Recibir el Don de Agua":
            $ otorgar_don_nivel5("agua")
        "Recibir el Don de Tierra":
            $ otorgar_don_nivel5("tierra")
        "Recibir el Don de Aire":
            $ otorgar_don_nivel5("aire")
        "Recibir el Don de Luz":
            $ otorgar_don_nivel5("luz")
        "Recibir el Don de Sombra":
            $ otorgar_don_nivel5("sombra")
    call presentar_don_recibido
    return

label don_fuego:
    if player_don is not None:
        bram "Ya tienes un Don. No puedes tener dos."
        return
    $ player_don = "fuego"
    $ flags["tutorial_don_obtenido"] = True
    bram "Bien. El Fuego no es solo destrucción. También es calor, oficio y creación."
    $ completar_mision("don_fuego", "Superé la prueba de Bram y recibí el Don de Fuego.")
    $ cancelar_otras_pruebas_don("don_fuego")
    $ fijar_objetivo_principal("Prepararme para partir", "Ya elegí mi Don. Aldenbrock sigue siendo mi hogar, pero ahora tengo que terminar mis asuntos aquí y prepararme para el camino.", "Completa tus asuntos pendientes en Aldenbrock.", True)
    $ agregar_diario("Recibí el Don de Fuego de Bram.")
    call presentar_don_recibido
    return

label don_aire:
    if player_don is not None:
        soldado "Ya tienes un Don. No puedo transmitirte otro."
        return
    if oro < 100:
        soldado "Todavía no reuniste las cien monedas."
        $ actualizar_mision("don_aire", progreso=str(oro) + "/100")
        return
    $ oro -= 100
    $ player_don = "aire"
    $ flags["tutorial_don_obtenido"] = True
    soldado "El Aire no es huir. Es saber que siempre existe otra dirección."
    $ completar_mision("don_aire", "Pagué las 100 monedas que exigía el Soldado y recibí el Don de Aire.")
    $ cancelar_otras_pruebas_don("don_aire")
    $ fijar_objetivo_principal("Prepararme para partir", "Ya elegí mi Don. Aldenbrock sigue siendo mi hogar, pero ahora tengo que terminar mis asuntos aquí y prepararme para el camino.", "Completa tus asuntos pendientes en Aldenbrock.", True)
    $ agregar_diario("Recibí el Don de Aire del Soldado.")
    call presentar_don_recibido
    return

label don_agua:
    if player_don is not None:
        aldric "Ya tienes un Don. No puedes tener dos."
        return
    if inventario.get("pocion", 0) < 3:
        aldric "Tres pociones. Bien conservadas. No dos y una excusa."
        $ actualizar_mision("don_agua", progreso=str(inventario.get("pocion", 0)) + "/3")
        return
    $ inventario["pocion"] -= 3
    $ player_don = "agua"
    $ flags["tutorial_don_obtenido"] = True
    aldric "El Agua cede sin rendirse. Adaptarse no es lo mismo que obedecer."
    $ completar_mision("don_agua", "Entregué las tres pociones a Aldric y recibí el Don de Agua.")
    $ cancelar_otras_pruebas_don("don_agua")
    $ fijar_objetivo_principal("Prepararme para partir", "Ya elegí mi Don. Aldenbrock sigue siendo mi hogar, pero ahora tengo que terminar mis asuntos aquí y prepararme para el camino.", "Completa tus asuntos pendientes en Aldenbrock.", True)
    $ registrar_recompensa("Recompensa de Aldric", objetos={"eter": 1}, diario="Aldric me entregó un tónico por demostrar que sé administrar recursos.")
    $ agregar_diario("Recibí el Don de Agua de Aldric.")
    call presentar_don_recibido
    return

label don_tierra:
    if player_don is not None:
        nadia "Ya elegiste un Don. Tierra no va a pelear con otro dentro de ti."
        return
    if not flags.get("prueba_tierra_superada", False):
        nadia "Primero termina lo del huerto."
        return
    $ player_don = "tierra"
    $ flags["tutorial_don_obtenido"] = True
    nadia "Tierra no significa quedarse quieto. Significa saber qué vale la pena sostener."
    $ completar_mision("don_tierra", "Protegí el huerto y regresé con Nadia. Ella me transmitió el Don de Tierra.")
    $ cancelar_otras_pruebas_don("don_tierra")
    $ fijar_objetivo_principal("Prepararme para partir", "Ya elegí mi Don. Aldenbrock sigue siendo mi hogar, pero ahora tengo que terminar mis asuntos aquí y prepararme para el camino.", "Completa tus asuntos pendientes en Aldenbrock.", True)
    $ registrar_recompensa("Recompensa de Nadia", objetos={"pocion": 2}, diario="Nadia me dio dos pociones por proteger el huerto.")
    $ agregar_diario("Recibí el Don de Tierra de Nadia.")
    call presentar_don_recibido
    return

label don_luz:
    if player_don is not None:
        ysolda "Ya tienes un Don. La Luz no se fuerza."
        return
    if tinte_luz < 4:
        ysolda "Todavía no. Tus actos tienen que hablar antes que tú."
        $ actualizar_mision("don_luz", progreso=str(tinte_luz) + "/4")
        return
    $ player_don = "luz"
    $ flags["tutorial_don_obtenido"] = True
    ysolda "La Luz no apareció hoy. Hoy aprendiste a sostenerla."
    $ completar_mision("don_luz", "Ysolda consideró suficientes mis actos y me transmitió el Don de Luz.")
    $ cancelar_otras_pruebas_don("don_luz")
    $ fijar_objetivo_principal("Prepararme para partir", "Ya elegí mi Don. Aldenbrock sigue siendo mi hogar, pero ahora tengo que terminar mis asuntos aquí y prepararme para el camino.", "Completa tus asuntos pendientes en Aldenbrock.", True)
    $ agregar_diario("Recibí el Don de Luz de Ysolda.")
    call presentar_don_recibido
    return

label don_sombra:
    if player_don is not None:
        forastero "Ya elegiste. La Sombra no comparte."
        return
    if not flags.get("sombra_prueba_superada", False):
        forastero "Todavía no miraste suficiente."
        $ actualizar_mision("don_sombra", progreso=str(tinte_sombra) + "/4")
        return
    $ player_don = "sombra"
    $ flags["tutorial_don_obtenido"] = True
    forastero "La Sombra no es maldad. Es la parte de la verdad que nadie quiere iluminar."
    $ completar_mision("don_sombra", "El forastero me transmitió el Don de Sombra.")
    $ cancelar_otras_pruebas_don("don_sombra")
    $ fijar_objetivo_principal("Prepararme para partir", "Ya elegí mi Don. Aldenbrock sigue siendo mi hogar, pero ahora tengo que terminar mis asuntos aquí y prepararme para el camino.", "Completa tus asuntos pendientes en Aldenbrock.", True)
    $ agregar_diario("Recibí el Don de Sombra del forastero.")
    call presentar_don_recibido
    return

label cierre_tutorial:
    $ bloque = "tarde"
    scene bg_claro_entrenamiento
    "Mira y Dorian te esperan para entrenar. Por una tarde, parece que no hay nada más urgente que aprender a coordinaros."
    jump ataque_aldea

```
