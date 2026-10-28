# Fuente F-c9d70a8ccc1d

[Registro de fuentes](../README.md)

**Clasificación:** JH: documentado, no ratificado automáticamente.

**Ruta principal:** `/home/gerardo/Desktop/btm/jh/game/41_regreso_aldenbrock.rpy`

**SHA-256 del contenido original:** `c9d70a8ccc1d6a6eb56438b1896eb44b120d6986b6e4ec58de26259c1bec58fe`

**Copias idénticas localizadas:**

- `/home/gerardo/Desktop/btm/jh/game/41_regreso_aldenbrock.rpy`
- `/home/gerardo/Desktop/btm/backups/correcciones-20261001-021754/41_regreso_aldenbrock.rpy`
- `/home/gerardo/Desktop/btm/backups/arreglos-20261003-035142/41_regreso_aldenbrock.rpy`
- `/home/gerardo/Desktop/btm/backups/playtest-20261006-1745/41_regreso_aldenbrock.rpy`
- `/home/gerardo/Desktop/btm/backups/ajustes-sin-imagenes-20261003/game/41_regreso_aldenbrock.rpy`
- `/home/gerardo/Desktop/btm/backups/pendientes-completos-20261003/game/41_regreso_aldenbrock.rpy`
- `/home/gerardo/Desktop/btm/backups/vieja.___/game/41_regreso_aldenbrock.rpy`
- `/media/gerardo/LINUX MINT2/btm/vieja.___/game/41_regreso_aldenbrock.rpy`
- `/media/gerardo/LINUX MINT2/btm/jh/game/41_regreso_aldenbrock.rpy`
- `/media/gerardo/LINUX MINT2/btm/backups/correcciones-20261001-021754/41_regreso_aldenbrock.rpy`

## Texto conservado

```text
# renpy
# BRAVIESTALE — Regreso a Aldenbrock

default dia_aldenbrock = 1

init python:
    NODOS.update({
        "entrada_aldenbrock": {"bg":"bg_bosque_gris","npcs":[],"npc_pos":{},"conexiones":{"sur":"plaza_aldenbrock"}},
        "plaza_aldenbrock": {"bg":"bg_plaza_aldenbrock","npcs":[],"npc_pos":{},"conexiones":{"norte":"entrada_aldenbrock","este":"forja_aldenbrock","oeste":"calle_oeste_aldenbrock","sur":"casa_dorian_regreso"}},
        "calle_oeste_aldenbrock": {"bg":"bg_plaza_aldenbrock","npcs":[],"npc_pos":{},"conexiones":{"este":"plaza_aldenbrock","oeste":"casa_mira_regreso","norte":"boticaria_aldenbrock","sur":"escuela_aldenbrock"}},
        "forja_aldenbrock": {"bg":"bg_forja_interior","npcs":[],"npc_pos":{},"conexiones":{"oeste":"plaza_aldenbrock","sur":"sotano_bram"}},
        "casa_mira_regreso": {"bg":"bg_casa_mira","npcs":[],"npc_pos":{},"conexiones":{"este":"calle_oeste_aldenbrock"}},
        "casa_dorian_regreso": {"bg":"bg_casa_dorian","npcs":[],"npc_pos":{},"conexiones":{"norte":"plaza_aldenbrock"}},
        "escuela_aldenbrock": {"bg":"bg_escuela_interior","npcs":[],"npc_pos":{},"conexiones":{"norte":"calle_oeste_aldenbrock"}},
        "boticaria_aldenbrock": {"bg":"bg_boticaria_interior","npcs":[],"npc_pos":{},"conexiones":{"sur":"calle_oeste_aldenbrock"}},
        "sotano_bram": {"bg":"bg_sotano_bram","npcs":["bram"],"npc_pos":{"bram":(640,480)},"conexiones":{"norte":"forja_aldenbrock"}},
    })

label dialogo_bram_sotano:
    call bram_etapa2
    return

label evento_mira_casa:
    scene bg_casa_mira
    mira "Papá..."
    "Aldric está muerto. Miranda, transformada, permanece dentro de la casa."
    call mira_etapa3
    return

label evento_echidna:
    scene bg_casa_mira
    mira "Mamá. No voy a matarte."
    $ _e = crear_enemigo("Echidna", 1450, 100, 38, 34, 38, "agua", "corte", True, "miranda1")
    call iniciar_batalla([_e], "bg_casa_mira")
    if _return:
        "Mira utiliza Agua para congelar a Miranda en lugar de rematarla."
        $ flags["mira_madre_congelada"] = True
        $ modificar_afinidad("mira", 10)
    return

label evento_dorian_casa:
    scene bg_casa_dorian
    "Nadia, transformada en loba, reconoce a Dorian. Tomas sobrevive transformado. La casa está destrozada y Héctor no volvió del ataque."
    dorian "Papá tampoco volvió."
    call dorian_etapa2
    return

label evento_hector_troll:
    $ qsave_prejefe("Troll del Bosque")
    scene bg_bosque_gris
    "Un troll lleva el hacha de Héctor."
    dorian "Papá..."
    $ _t = crear_enemigo("Troll del Bosque", 1200, 20, 42, 58, 16, "tierra", "impacto", True, "troll1")
    call iniciar_batalla([_t], "bg_bosque_gris")
    if _return:
        "Dorian regresa con el hacha. Nadia la huele y reconoce inmediatamente a su dueño."
        "Para Dorian, eso confirma la peor conclusión: cree que acaba de matar a su padre transformado."
        $ flags["dorian_cree_mato_hector"] = True
        $ arc_stage["dorian"] = 2
    return

label evento_bram_sotano:
    call bram_etapa2
    return

label capitulo_regreso_aldenbrock:
    scene bg_bosque_gris
    "El grupo vuelve a Aldenbrock. La aldea está rota y la mayoría de sus habitantes fueron alterados."
    $ current_node = "entrada_aldenbrock"
    $ flags["regreso_aldenbrock"] = True
    if not flags.get("karmilla_muerta", False):
        call karmilla_forma_final
    jump aldenbrock_regreso_loop

label aldenbrock_regreso_loop:
    while dia_aldenbrock <= 10:
        scene expression NODOS[current_node]["bg"]
        call screen nodo_screen(current_node)
        $ choice = _return
        if choice is None:
            return
        if choice[0] == "npc":
            $ npc = choice[1]
            if npc == "bram":
                call dialogo_bram_sotano
        elif choice[0] == "move":
            $ current_node = choice[1]
            call revisar_eventos_aldenbrock
        elif choice[0] == "dormir":
            call dormir_aldenbrock
    jump fin_capitulo_aldenbrock

label revisar_eventos_aldenbrock:
    call integrar_aldenbrock_regreso
    return

label dormir_aldenbrock:
    $ avanzar_hasta_manana()
    $ dia_aldenbrock += 1
    return

label fin_capitulo_aldenbrock:
    "El grupo deja Aldenbrock con más respuestas y más heridas abiertas."
    jump capitulo_caleta_rovena

```
