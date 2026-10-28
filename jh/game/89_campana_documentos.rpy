# Acceso a documentos sin convertir la lectura opcional en un bloqueo de historia.
init 997 python:
    _campana_acciones_documentos_anterior = acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        acciones = list(_campana_acciones_documentos_anterior(nodo))
        if campana_activa() and store.inventario.get("diarios_destigio", 0):
            if not any(destino == "campana_leer_diarios" for texto, destino in acciones):
                acciones.append(("Leer los diarios recuperados", "campana_leer_diarios"))
        return acciones

    _campana_nombre_documento_anterior = nombre_item_visible
    def nombre_item_visible(item):
        if item == "diario_personal_ysolda":
            return "Diario personal de Ysolda"
        return _campana_nombre_documento_anterior(item)

label campana_leer_diarios:
    if not inventario.get("diarios_destigio", 0):
        "Aún no has recuperado los diarios."
        return
    "Los primeros apuntes describen un cuerpo de minero: aprender sus costumbres, pasar inadvertido, alimentarse. Después aparecen mediciones de un envejecimiento demasiado rápido."
    "Entre los registros del científico del reino hay listas de prisioneros. Una misma anotación los distribuye entre alimentación y ensayos, sin detenerse en sus nombres."
    "Una página del Continente Olvidado tiene dos entradas tachadas: dos cuerpos perdidos al intentar controlar el Miasma. Debajo, la presión del lápiz ha rasgado el papel."
    "La siguiente nota repite: 'No regresar sin resolver la incompatibilidad. Recuperar la potencia anterior. Eliminar los límites del huésped.'"
    "Sobre la gran batalla solo figura hambre y destrucción. No hay un plan de conquista escrito detrás de aquel caos."
    if flags.get("sombra_libro_entregado", False):
        "El libro antiguo que entregaste al forastero está junto a esos registros, abierto por un capítulo sobre el alma."
        p "Era para esto."
    "En otro cajón encuentras un cuaderno con el nombre de Ysolda. Es su diario personal, separado de los registros de Destigio."
    "Una entrada habla de una casa de acogida: 'Quiero que quien llegue encuentre una mesa con sitio. Como la que hubo para mí. Tal vez algún día tenga una familia tan grande que necesite dos.'"
    "Entre esas páginas hay versos corregidos muchas veces: 'Hoy volví a practicar bajito. Una noche en el teatro. Solo una. Y que no me tiemble la voz.'"
    "En el margen de una cuenta de gastos dejó una nota: 'Esto no cuenta como apostar. Casi.'"
    if not flags.get("ysolda_muerta"):
        p "Tenemos que sacarla de aquí. Todavía quiere hacer todas estas cosas."
    $ flags["ysolda_diario_laboratorio_visto"] = True
    if not flags.get("diarios_destigio_leidos"):
        $ flags["diarios_destigio_leidos"] = True
        $ agregar_diario("Leímos los registros recuperados de Destigio: huéspedes que envejecen y dos cuerpos perdidos por el Miasma. El diario de Ysolda habla de una casa de acogida y de cantar en el teatro. Estos documentos son testimonios; sus autores no lo saben todo.")
    return
