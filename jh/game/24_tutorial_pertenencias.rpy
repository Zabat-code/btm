# renpy
# BRAVIESTALE — pertenencias robadas por goblins (tutorial opcional)

# Estado independiente para no romper saves previos.
default tutorial_objetos_recuperados = []
default tutorial_objetos_devueltos = []

init python:
    OBJETOS_TUTORIAL_GOBLIN = [
        ("flor_azul_montana", "Flor azul de la montaña"),
        ("manzana_corven", "Manzana golpeada"),
        ("pagina_apuntes_aldric", "Página corregida de Aldric"),
        ("cinta_azul_iglesia", "Cinta azul de la iglesia"),
        ("frasco_miranda", "Frasco de Miranda"),
        ("herramienta_granjero", "Herramienta del granjero"),
    ]

    def _actualizar_mision_objetos_tutorial():
        total = len(OBJETOS_TUTORIAL_GOBLIN)
        rec = len(store.tutorial_objetos_recuperados)
        dev = len(store.tutorial_objetos_devueltos)
        m = store.diario_misiones_secundarias.get("objetos_robados_aldenbrock")
        if not m:
            return
        if dev >= total:
            completar_mision(
                "objetos_robados_aldenbrock",
                "Recuperé y devolví las pertenencias que los goblins habían robado por Aldenbrock."
            )
        else:
            actualizar_mision(
                "objetos_robados_aldenbrock",
                objetivo="Sigue buscando goblins y devuelve cada objeto a quien lo reconozca.",
                progreso="Recuperados %d/%d · Devueltos %d/%d" % (rec,total,dev,total)
            )

    def loot_narrativo_por_goblins(enemigos):
        """Entrega como máximo una pertenencia nueva por batalla ganada con goblins.
        Durante el tutorial los primeros hallazgos son garantizados para evitar grind narrativo.
        """
        if not store.flags.get("goblins_roban_objetos", False):
            return None
        hay_goblin = False
        for e in enemigos or []:
            n = (getattr(e, "nombre", "") or "").lower()
            pid = (getattr(e, "pid", "") or "").lower()
            if "goblin" in n or "goblin" in pid:
                hay_goblin = True
                break
        if not hay_goblin:
            return None

        for item_id, nombre in OBJETOS_TUTORIAL_GOBLIN:
            if item_id not in store.tutorial_objetos_recuperados and item_id not in store.tutorial_objetos_devueltos:
                store.inventario[item_id] = store.inventario.get(item_id, 0) + 1
                store.tutorial_objetos_recuperados.append(item_id)
                _actualizar_mision_objetos_tutorial()
                return nombre
        return None

    def devolver_objeto_tutorial(item_id):
        if store.inventario.get(item_id, 0) > 0:
            store.inventario[item_id] = max(0, store.inventario.get(item_id,0) - 1)
        if item_id not in store.tutorial_objetos_recuperados:
            store.tutorial_objetos_recuperados.append(item_id)
        if item_id not in store.tutorial_objetos_devueltos:
            store.tutorial_objetos_devueltos.append(item_id)
        _actualizar_mision_objetos_tutorial()
        return True
