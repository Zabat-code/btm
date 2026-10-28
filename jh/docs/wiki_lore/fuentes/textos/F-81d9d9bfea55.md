# Fuente F-81d9d9bfea55

[Registro de fuentes](../README.md)

**Clasificación:** JH: documentado, no ratificado automáticamente.

**Ruta principal:** `/home/gerardo/Desktop/btm/jh/game/59_tonicos_nessa.rpy`

**SHA-256 del contenido original:** `81d9d9bfea558b2d995ee25cef6821988ac5f2f6fb7d9ce315954d14a67d0793`

**Copias idénticas localizadas:**

- `/home/gerardo/Desktop/btm/jh/game/59_tonicos_nessa.rpy`

## Texto conservado

```text
# La clave interna eter se conserva para inventarios y guardados existentes.
default tonico_nessa_estado = "sin_aceptar"
default tonico_nessa_ents = 0

init 250 python:
    def aceptar_tonicos_nessa():
        if store.tonico_nessa_estado != "sin_aceptar":
            return False
        store.tonico_nessa_estado = "en_curso"
        store.tonico_nessa_ents = 0
        iniciar_mision("tonicos_nessa", "La esencia del bosque",
            "Nessa quiere refinar tónicos que recuperen PM. Necesita estudiar la esencia de veinte ents derrotados después de aceptar el encargo.",
            "Derrota 20 ents. Puedes buscarlos en el sendero de Karmilla o el sendero de las rocas; después lleva las esencias a Nessa.", "0/20 ents")
        return True

    def registrar_ents_tonico_nessa(b):
        if store.tonico_nessa_estado != "en_curso" or not b.ganada or getattr(b, "nonlethal", False):
            return 0
        nuevos = 0
        for e in b.enemies:
            eid = getattr(e, "db_id", None) or bestiario_id(e.nombre)
            if not eid or not eid.startswith("ent_") or e.vivo or getattr(e,"sin_recompensa",False) or getattr(e,"esencia_nessa_contada",False):
                continue
            e.esencia_nessa_contada = True
            nuevos += 1
        antes = store.tonico_nessa_ents
        store.tonico_nessa_ents = min(20, antes + nuevos)
        if store.tonico_nessa_ents != antes:
            actualizar_mision("tonicos_nessa", progreso="%d/20 ents" % store.tonico_nessa_ents)
            renpy.notify("Esencias para Nessa: %d/20 ents" % store.tonico_nessa_ents)
        if store.tonico_nessa_ents >= 20:
            store.tonico_nessa_estado = "listas"
            actualizar_mision("tonicos_nessa", objetivo="Lleva las veinte esencias a Nessa en su botica de Ciudadela.", progreso="20/20 · Esencias listas")
        return store.tonico_nessa_ents - antes

    def completar_tonicos_nessa():
        if store.tonico_nessa_estado != "listas":
            return False
        store.tonico_nessa_estado = "completada"
        completar_mision("tonicos_nessa", "Con la esencia de veinte ents, Nessa refinó un tónico que recupera PM. Ahora lo vende por 45 monedas en su botica.")
        return True


label encargo_tonicos_nessa:
    if tonico_nessa_estado == "sin_aceptar":
        old_nessa "Estoy tratando de refinar un tónico para recuperar puntos de magia. La esencia de los ents podría ser lo que falta, pero todavía no logro estabilizarla."
        old_nessa "Son esas criaturas del bosque que parecen árboles vivos. Necesito la esencia de veinte. Si los derrotas, recoge una muestra de cada uno; la guardaremos aparte de tus materiales."
        old_nessa "Búscalos por el sendero de Karmilla o el sendero de las rocas. Suelen moverse de a tres y usan magia de Tierra. Lleva compañía."
        menu:
            "Aceptar: derrotar 20 ents y recoger sus esencias":
                $ aceptar_tonicos_nessa()
                old_nessa "Con esas muestras voy a probar cómo refinar el tónico. Si funciona, podrás comprarlo aquí por cuarenta y cinco monedas."
            "Ahora no":
                pass
    elif tonico_nessa_estado == "en_curso":
        old_nessa "Llevas [tonico_nessa_ents] de veinte esencias. Necesito el resto para comparar las muestras y estabilizar la mezcla."
    elif tonico_nessa_estado == "listas":
        "Nessa examina las veinte muestras, separa los residuos y calienta la esencia en un frasco pequeño. La mezcla deja de enturbiarse."
        old_nessa "Ahí está. Un tónico estable. Lo que descubriste sobre la esencia de los ents me permitió terminar la fórmula."
        $ completar_tonicos_nessa()
        old_nessa "Recupera PM igual que los frascos que ya conoces. A partir de ahora lo vendo por cuarenta y cinco monedas."
    return

# Compatibilidad con guardados que aún vuelvan al antiguo botón; no inicia combate.
label buscar_ent_tonicos:
    return

```
