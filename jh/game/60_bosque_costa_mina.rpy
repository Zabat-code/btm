# Rutas y fondos de JH. Ladrones, base y combates de mazmorra pendientes.
define minero_galeria = Character("Minero", color="#d2ba8f", what_outlines=[(2, "#66543b", 0, 0)])
image minero_galeria1 = "images/sprites/civil_artesano-v2.webp"
image bg_subsuelo_roca_mixta = Transform("images/bg/bg_subsuelo_roca_mixta-v1.webp", xysize=(1280,720))
image bg_subsuelo_roca_ocre = Transform("images/bg/bg_subsuelo_roca_ocre-v1.webp", xysize=(1280,720))
image bg_cueva_rocas_minera = Transform("images/bg/bg_cueva_rocas_minera-v1.webp", xysize=(1280,720))

image bg_costa_claro = Transform("images/bg/bg_costa_claro-v1.webp", xysize=(1280,720))
image bg_costa_barranco = Transform("images/bg/bg_costa_barranco-v1.webp", xysize=(1280,720))
image bg_costa_cabana = Transform("images/bg/bg_costa_cabana-v1.webp", xysize=(1280,720))
image bg_mina_entrada = Transform("images/bg/bg_mina_entrada-v1.webp", xysize=(1280,720))
image bg_mina_tunel_1 = Transform("images/bg/bg_mina_tunel_1-v1.webp", xysize=(1280,720))
image bg_mina_tunel_2 = Transform("images/bg/bg_mina_tunel_2-v1.webp", xysize=(1280,720))
image bg_mina_refugio = Transform("images/bg/bg_mina_refugio-v1.webp", xysize=(1280,720))

init 290 python:
    # La cueva de la misión conserva su ID; el acceso rocoso norte es otro lugar.
    NODOS["cueva_rocas_norte"] = {"bg":"bg_cueva_rocas_minera", "npcs":[], "conexiones":{"este":"sendero_rocas_ciudadela", "norte":"mina_entrada", "oeste":"subsuelo_tramo_7"}}
    NODOS["sendero_rocas_ciudadela"]["conexiones"]["oeste"] = "cueva_rocas_norte"
    NODOS["sendero_rocas_ciudadela"].get("bloqueados", {}).pop("cueva_dorian_ciudadela", None)
    NODOS["sendero_rocas_ciudadela"]["npcs"] = [p for p in NODOS["sendero_rocas_ciudadela"].get("npcs", []) if p != "vecina_cueva"]
    NODOS["sendero_rocas_ciudadela"]["aviso_bloqueo"] = "La cantera se abre al terminar la patrulla o aceptar el encargo del Cíclope."
    NODOS["cueva_dorian_ciudadela"]["conexiones"] = {"este":"bosque_adela", "norte":"subsuelo_tramo_1"}
    nuevos = {
        "bosque_sendero_oeste":("bg_bosque_gris", {"este":"camino_exterior_ciudadela", "oeste":"bosque_adela"}),
        "bosque_adela":("bg_bosque_gris", {"este":"bosque_sendero_oeste", "oeste":"cueva_dorian_ciudadela"}),
        "costa_claro":("bg_costa_claro", {"oeste":"camino_exterior_ciudadela", "este":"costa_barranco"}),
        "costa_barranco":("bg_costa_barranco", {"oeste":"costa_claro", "sur":"costa_cabana"}),
        "costa_cabana":("bg_costa_cabana", {"norte":"costa_barranco"}),
        "mina_entrada":("bg_mina_entrada", {"este":"fondo_cantera", "oeste":"mina_tunel_1", "sur":"cueva_rocas_norte"}),
        "mina_tunel_1":("bg_mina_tunel_1", {"este":"mina_entrada", "oeste":"mina_tunel_2"}),
        "mina_tunel_2":("bg_mina_tunel_2", {"este":"mina_tunel_1", "oeste":"mina_refugio"}),
        "mina_refugio":("bg_mina_refugio", {"este":"mina_tunel_2"}),
    }
    for nid,(bg,rutas) in nuevos.items():
        NODOS[nid] = {"bg":bg, "npcs":[], "conexiones":rutas}
    NODOS["bosque_adela"]["npcs"] = ["vecina_cueva"]
    NODOS_POR_NPC["vecina_cueva"] = "bosque_adela"
    NODOS["bosque_adela"]["bloqueados"] = {"cueva_dorian_ciudadela":"cueva_dorian_abierta"}
    NODOS["bosque_adela"]["aviso_bloqueo"] = "La cueva queda al oeste. Acepta investigar los ruidos con Adela, Irene o Ysolda."
    NODOS["fondo_cantera"]["conexiones"]["oeste"] = "mina_entrada"
    NODOS["camino_exterior_ciudadela"]["conexiones"] = {"norte":"puertas_ciudadela", "sur":"cueva_refugio", "oeste":"bosque_sendero_oeste", "este":"costa_claro"}
    NODOS["camino_exterior_ciudadela"].setdefault("bloqueados", {})["cueva_refugio"] = "ysolda_libros_aceptados"
    NODOS["cruce_cueva_huida"]["conexiones"].pop("este", None)
    NODOS["cueva_refugio"]["conexiones"] = {"sur":"cruce_cueva_huida", "norte":"camino_exterior_ciudadela"}
    # Roca natural en 1–5; la intervención minera aparece solo en 6–7.
    fondos_subsuelo = ("bg_subsuelo_roca_mixta", "bg_subsuelo_roca_mixta", "bg_subsuelo_roca_ocre", "bg_subsuelo_roca_ocre", "bg_subsuelo_roca_ocre", "bg_mina_tunel_2", "bg_mina_tunel_1")
    for i in range(1,8):
        nid = "subsuelo_tramo_%d" % i
        rutas = {"sur":"cueva_dorian_ciudadela" if i == 1 else "subsuelo_tramo_%d" % (i-1)}
        rutas["este" if i == 7 else "norte"] = "cueva_rocas_norte" if i == 7 else "subsuelo_tramo_%d" % (i+1)
        NODOS[nid] = {"bg":fondos_subsuelo[i-1], "npcs":[], "conexiones":rutas}
    MAPA_NOMBRE.update({"cueva_dorian_ciudadela":"Cueva del Eco", "cueva_rocas_norte":"Cueva de las Rocas", "bosque_sendero_oeste":"Sendero del oeste", "bosque_adela":"Rocas de Adela", "costa_claro":"Claro costero", "costa_barranco":"Mirador del barranco", "costa_cabana":"Cabaña del barranco", "mina_entrada":"Entrada de la mina", "mina_tunel_1":"Túnel de la mina I", "mina_tunel_2":"Túnel de la mina II", "mina_refugio":"Refugio de mineros"})
    for i in range(1,8):
        MAPA_NOMBRE["subsuelo_tramo_%d" % i] = "Galería subterránea %d" % i
    MAPA_NOMBRE.update({"subsuelo_tramo_5":"Cámara profunda", "subsuelo_tramo_6":"Galería minera interior", "subsuelo_tramo_7":"Galería minera exterior"})
    NODOS["subsuelo_tramo_6"]["npcs"] = ["minero_galeria"]
    HORARIOS["minero_galeria"] = ["mañana", "tarde", "noche"]
    NODOS_POR_NPC["minero_galeria"] = "subsuelo_tramo_6"
    NODOS["subsuelo_tramo_5"].setdefault("bloqueados", {})["subsuelo_tramo_6"] = "dragon_subsuelo_derrotado"
    NODOS["subsuelo_tramo_6"].setdefault("bloqueados", {})["subsuelo_tramo_5"] = "dragon_subsuelo_derrotado"
    for nid in ("subsuelo_tramo_5", "subsuelo_tramo_6"):
        NODOS[nid]["aviso_bloqueo"] = "Un derrumbe cierra el paso entre la cámara y la galería minera."
    # Coordenadas globales conservadas para exportar sin solapamientos.
    norte = MAPAS_CIUDADELA["norte"]
    norte["cueva_rocas_norte"] = norte.pop("cueva_dorian_ciudadela")
    norte.update({"mina_entrada":(0,2), "mina_tunel_1":(-1,2), "mina_tunel_2":(-2,2), "mina_refugio":(-3,2)})
    MAPAS_CIUDADELA["norte"] = {n:(x+3,y) for n,(x,y) in norte.items()}
    MAPAS_CIUDADELA["sur"] = {
        "puertas_ciudadela":(5,0), "camino_exterior_ciudadela":(5,1),
        "bosque_sendero_oeste":(4,1), "bosque_adela":(3,1), "cueva_dorian_ciudadela":(2,1),
        "costa_claro":(6,1), "costa_barranco":(7,1), "costa_cabana":(7,2),
        "cueva_refugio":(5,2), "casa_karmilla_interior":(4,2),
        "llegada_puente_ciudadela":(2,3), "sendero_karmilla":(3,3), "casa_karmilla_exterior":(4,3), "cruce_cueva_huida":(5,3),
    }
    MAPAS_CIUDADELA["subsuelo"] = {"cueva_rocas_norte":(1,0), "cueva_dorian_ciudadela":(0,7)}
    for i in range(1,8):
        MAPAS_CIUDADELA["subsuelo"]["subsuelo_tramo_%d" % i] = (0,7-i)
    MAPAS_CIUDADELA_TITULOS["subsuelo"] = "Subsuelo"
    MAPAS_CIUDADELA_OFFSETS = {"ciudad":(0,0), "norte":(-3,-5), "sur":(-3,5), "subsuelo":(-1,-1)}

    _region_antes_costa = region_mapa_ciudadela
    def region_mapa_ciudadela(nodo):
        if nodo.startswith("subsuelo_tramo_"):
            return "subsuelo"
        return _region_antes_costa(nodo)

    _acceso_antes_costa = nodo_destino_disponible
    def nodo_destino_disponible(origen, destino):
        if getattr(store, "gameshark_bypass_locks", False):
            return destino in NODOS
        # La salida de la huida nunca queda encerrada por el encargo de libros.
        if origen == "cruce_cueva_huida" and destino == "cueva_refugio":
            return True
        # El paso interior no elude la investigación de Dorian.
        if destino.startswith("subsuelo_tramo_") and origen in ("cueva_rocas_norte", "cueva_dorian_ciudadela") and not store.flags.get("dorian_recuperado"):
            return False
        if destino == "cueva_dorian_ciudadela" and origen == "bosque_adela" and not store.flags.get("cueva_dorian_abierta"):
            return False
        return _acceso_antes_costa(origen, destino)


label dialogo_minero_galeria:
    if flags.get("dragon_subsuelo_derrotado"):
        if not flags.get("minero_alivio_comentado"):
            minero_galeria "Así que los rugidos venían de un monstruo... Yo ya daba esta mina por embrujada."
            minero_galeria "Me alegro de que no fuera yo quien lo encontrara. Con este pico no habría llegado ni a asustarlo."
            minero_galeria "Ahora que el paso está abierto, al menos sé qué había detrás de esa pared. Gracias por despejararlo."
            $ flags["minero_alivio_comentado"] = True
        else:
            minero_galeria "Ya no se oyen aquellos rugidos. Por una vez, lo único que cruje aquí es la madera."
    else:
        minero_galeria "A veces oigo rugidos detrás de esa pared. No golpes, ni piedras cayendo: rugidos."
        minero_galeria "Los demás dicen que es el aire que corre por las grietas. El aire no gruñe así."
        minero_galeria "Yo creo que esta mina está embrujada. Mientras el derrumbe siga ahí, no pienso comprobarlo."
    return
