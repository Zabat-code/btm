# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 72_reunion_final.rpy
#  Reunión final: solo si todos los arcos completos y todos vivos
# ════════════════════════════════════════════════════════════════

label reunion_final:
    if ladrones_historia.get("base"):
        call ladrones_reunion_epilogo
        return
    $ todos_arcos = all(arc_stage.get(p, 0) >= 4 for p in ["dorian", "mira", "theron", "wren", "elyra", "sable"])
    $ todos_vivos = not flags.get("bram_muerto", False) and not flags.get("ysolda_muerta", False)
    $ nadie_caido = len(caidos) == 0
    if not (todos_arcos and todos_vivos and nadie_caido):
        return
    scene bg_plaza_aldenbrock
    "Años después. El grupo se reúne en Aldenbrock."
    "Theron llega en avión."
    "Mira y Dorian vienen juntos."
    "Wren trae a Ralf."
    "Elyra llega desde Slevferia."
    "Sable viene desde Bahía Wyndmere."
    "Bram está en la forja."
    "Se sientan alrededor del fuego."
    "No hablan mucho. No hace falta. Están juntos."
    $ flags["reunion_final"] = True
    $ agregar_diario("Reunión final: todos los arcos completos, todos vivos.")
    return
