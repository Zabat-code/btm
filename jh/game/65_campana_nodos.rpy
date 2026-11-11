# Red común de exploración, servicios y acciones de la continuación.
init 810 python:
    for _nid,_datos in CAMPANA_MUNDO["nodos"].items():
        NODOS[_nid] = dict(_datos)
        MAPA_NOMBRE[_nid] = _datos["nombre"]

    CAMPANA_NPC_LUGARES = {"aldous":"mercado_ballenar", "coral":"taberna_ballenar", "miro":"taberna_ballenar", "predicadora":"mercado_ballenar", "maese_ferro":"muelle_ballenar", "marek":"wyn_casa_orin", "orin":"wyn_casa_orin", "alindras":"slv_alindras", "ree":"qaz_hangar", "hector":"ext_taberna", "ralf":"rov_casa_wren", "occam":"monasterio_eruditos"}
    for _npc,_nodo in CAMPANA_NPC_LUGARES.items():
        if _nodo in CAMPANA_MUNDO["nodos"]:
            NODOS[_nodo]["npcs"].append(_npc)
    NODOS["casa_karmilla_interior"]["nombre"] = "Casa de Karmilla · Oficina"
    MAPA_NOMBRE["casa_karmilla_interior"] = "Oficina de Karmilla"
    NODOS["qaz_muelle"]["npcs"].append("maese_ferro")

    CAMPANA_ACCIONES_HISTORIA = {
        "recuperacion": {"templo_refugio": ("Nerea · Recuperarse y organizar ayuda","campana_recuperarse")},
        "regreso_aldea": {"llegada_puente_ciudadela": ("Cruzar el puente reparado","campana_regreso_aldea"), "entrada_aldenbrock": ("Regresar a Ciudadela","campana_volver_ciudadela"), "plaza_aldenbrock": ("Investigar la aldea","campana_karmilla_final")},
        "ballenar": {"muelle_ciudadela": ("Gorrak y Ferro · Preparar la salida","campana_obtener_barco"), "bal_consejo": ("Hablar con el jefe del consejo","campana_consejo_ballenar")},
        "rovena": {"rov_registro": ("Preguntar por los sanadores desaparecidos","campana_investigar_rovena"), "rov_pasarela": ("Seguir las huellas de la pasarela","campana_emboscada_secta")},
        "infiltracion": {"rov_tejidos": ("Observar cómo actúan los fieles","campana_pistas_secta"), "rov_reunion": ("Entrar con el disfraz","campana_infiltracion")},
        "base_secta": {"rov_reunion": ("Revisar el salón abandonado","campana_mapa_base"), "wyn_base_entrada": ("Abrir paso en la base","campana_base_entrada"), "wyn_base_depositos": ("Atravesar los depósitos","campana_base_depositos"), "wyn_base_celdas": ("Abrir las celdas","campana_rescatar_cautivos"), "wyn_base_laboratorio": ("Enfrentarse a Morwena","campana_morwena")},
        "extenia": {"ext_palacio_patio": ("Buscar una entrada al palacio","campana_acceso_palacio")},
        "palacio": {"ext_guardia": ("Resolver el control de guardia","campana_guardia_palacio"), "ext_calabozo": ("Escuchar a Cedric","campana_cedric_libera"), "ext_corredor": ("Hablar con Cedric","campana_cedric_armas"), "ext_laboratorio": ("Seguir al Forastero y revisar sus registros","campana_laboratorio")},
        "rey_escape": {"ext_salon_rey": ("Observar el salón del rey","campana_rey")},
        "persecucion": {"ext_salida_cloacas": ("Salir al muelle","campana_salida_cloacas"), "ext_muelle": ("Seguir el rumbo del dirigible","campana_temporal")},
        "quazelia_reunion": {"qaz_costa": ("Buscar entre los restos","campana_reunir_companeros"), "qaz_puesto": ("Preguntar por los retenidos","campana_reunir_companeros"), "qaz_boticaria": ("Reconocer a los pacientes","campana_reunir_companeros"), "qaz_oficina": ("Explicar lo ocurrido","campana_contacto_quazelia")},
        "quazelia_prueba": {"qaz_oficina": ("Presentar diarios y rumbo","campana_pruebas_quazelia"), "qaz_hangar": ("Participar en la prueba de coordinación","campana_prueba_hangar")},
        "quazelia_curso": {"qaz_hangar": ("Curso de vuelo · Lección de la tarde","campana_leccion_vuelo")},
        "continente_final": {"fin_llegada": ("Marcar la ruta de regreso","campana_marcar_salida"), "fin_laboratorio": ("Prepararse antes de entrar","campana_preparacion_final"), "fin_contenedor": ("Buscar a Ysolda","campana_combate_final")},
    }

    def campana_acciones_nodo(nodo):
        acciones = []
        accion = CAMPANA_ACCIONES_HISTORIA.get(store.campana_etapa,{}).get(nodo)
        if accion:
            acciones.append(accion)
        servicio = NODOS.get(nodo,{}).get("servicio")
        if servicio == "botica": acciones.append(("Comprar o vender suministros","campana_boticaria"))
        if servicio == "herreria": acciones.append(("Revisar armas y equipo","campana_herreria"))
        if servicio == "posada": acciones.append(("Descansar hasta mañana · 1 moneda","campana_descansar"))
        if servicio == "templo": acciones.append(("Atender a los compañeros caídos","campana_templo_curacion"))
        if servicio == "registro": acciones.append(("Leer los encargos de la ciudad","campana_tablon"))
        if servicio == "muelle" and store.barco_estado.get("estado") == "operativo":
            acciones.append(("Subir al barco","campana_embarcar"))
        if nodo == "barco_proa":
            acciones += [("Preparar el próximo viaje","campana_viaje_barco"),("Conversar durante la travesía","campana_charla_barco"),("Bajar al puerto","campana_desembarcar")]
        if nodo == "barco_camarotes": acciones.append(("Descansar en los camarotes","campana_descansar"))
        if nodo == "entrada_aldenbrock" and store.campana_etapa != "regreso_aldea":
            acciones.append(("Regresar a Ciudadela","campana_volver_ciudadela"))
        if nodo == "llegada_puente_ciudadela" and store.flags.get("puente_reparado") and store.campana_etapa != "regreso_aldea":
            acciones.append(("Cruzar hacia Aldenbrock","campana_regreso_aldea"))
        if nodo == "fin_llegada": acciones.append(("Volver al avión","campana_viaje_avion"))
        ciudad = campana_ciudad_actual()
        if store.avion_estado.get("habilitado") and ciudad in CAMPANA_CIUDADES and nodo == CAMPANA_CIUDADES[ciudad]["plaza"]:
            acciones.append(("Avión · Elegir destino","campana_viaje_avion"))
        if store.avion_estado.get("habilitado") and nodo == "ciudadela_plaza":
            acciones.append(("Avión · Elegir destino","campana_viaje_avion"))
        if store.avion_estado.get("habilitado") and nodo == "plaza_aldenbrock":
            acciones.append(("Avión · Elegir destino","campana_viaje_avion"))
        return acciones

    _campana_acciones_anteriores = acciones_arcos_nodo
    def acciones_arcos_nodo(nodo):
        if not campana_activa():
            return _campana_acciones_anteriores(nodo)
        # No ejecutar las antiguas cadenas de capítulos desde acciones heredadas.
        anteriores = [] if nodo in CAMPANA_MUNDO["nodos"] else list(_campana_acciones_anteriores(nodo))
        return anteriores + campana_acciones_nodo(nodo)

    _campana_acceso_anterior = nodo_destino_disponible
    def nodo_destino_disponible(origen,destino):
        if campana_activa():
            # La búsqueda posterior al asalto no puede exigir aceptar antes
            # el encargo opcional de libros de Ysolda, ahora secuestrada.
            if (origen == "camino_exterior_ciudadela" and destino == "cueva_refugio"
                    and store.flags.get("puente_reparado")):
                return True
            requisito = NODOS.get(destino,{}).get("requiere")
            if requisito and not store.flags.get(requisito):
                return False
            if destino == "casa_mira_regreso" and not campana_disponible("mira",False):
                return False
            if destino == "casa_karmilla_interior" and store.flags.get("karmilla_muerta"):
                return True
            if origen == "llegada_puente_ciudadela" and destino == "puente_troll":
                # El retorno jugable usa la versión posterior de la aldea.
                return False
            if destino in ("wyn_base_depositos","wyn_base_celdas","wyn_base_laboratorio"):
                permiso = {"wyn_base_depositos":"base_entrada_despejada","wyn_base_celdas":"base_depositos_despejados","wyn_base_laboratorio":"base_celdas_abiertas"}[destino]
                if not store.flags.get(permiso): return False
        return _campana_acceso_anterior(origen,destino)

    _campana_aviso_anterior = aviso_exploracion_nodo
    def aviso_exploracion_nodo(nodo):
        if campana_activa():
            if nodo == "llegada_puente_ciudadela" and store.flags.get("puente_reparado"):
                return "El puente está reparado. Usa «Cruzar hacia Aldenbrock» para visitar la aldea."
            if nodo == "rov_reunion" and "mapa_base" not in store.campana_escenas and store.campana_etapa == "base_secta":
                return "Los fieles abandonaron el salón. Queda algo entre los papeles."
            if nodo == "qaz_hangar" and store.campana_etapa == "quazelia_curso":
                return "Curso: %d/7 tardes. Cada lección ocupa una tarde distinta." % len(store.quazelia_curso["dias"])
            if nodo == "casa_mira_regreso" and not campana_disponible("mira"):
                return "Miranda no abre la puerta."
            if nodo in CAMPANA_MUNDO["nodos"]:
                bloqueadas = [MAPA_NOMBRE.get(d,d) for d in NODOS[nodo]["conexiones"].values() if not nodo_destino_disponible(nodo,d)]
                if bloqueadas: return "Paso pendiente: " + ", ".join(bloqueadas) + ". Revisa el objetivo del diario."
                if NODOS[nodo].get("salvaje"): return "Zona de criaturas · Nivel orientativo %d. El camino de regreso es fijo." % NODOS[nodo].get("nivel_zona",1)
                return ""
        return _campana_aviso_anterior(nodo)

    _campana_zona_anterior = zona_encuentro_actual
    def zona_encuentro_actual():
        if campana_activa() and campana_region():
            return NODOS[store.current_node].get("zona","aldenbrock")
        return _campana_zona_anterior()

    _campana_fondo_anterior = fondo_encuentro_actual
    def fondo_encuentro_actual():
        if campana_activa() and campana_region():
            return NODOS[store.current_node]["bg"]
        return _campana_fondo_anterior()

    _campana_prob_anterior = probabilidad_encuentro_nodo
    def probabilidad_encuentro_nodo(nodo):
        if campana_activa() and nodo in CAMPANA_MUNDO["nodos"]:
            return .22 if NODOS[nodo].get("salvaje") else 0.0
        return _campana_prob_anterior(nodo)

    _campana_encuentros_anteriores = generar_encuentro_zona
    def generar_encuentro_zona(zona):
        if zona == "quazelia_fauna":
            ids = renpy.random.choice((("cangrejo_colosal","sirena_errante"),("basilisco_ceniza",)))
            return [crear_enemigo_db(eid,30) for eid in ids]
        if zona == "base_secta":
            return [crear_enemigo_db("sectario_sombra",22)]
        return _campana_encuentros_anteriores(zona)

screen campana_orientacion():
    if campana_activa() and combate_actual is None:
        frame:
            xpos 20 ypos 76 padding (12,8) xmaximum 380
            background marco_combate_don(380, 100)
            vbox:
                text MAPA_NOMBRE.get(current_node,current_node) size 21 color "#f0dec0"
                text diario_objetivo_principal.get("titulo","") size 17 color "#d5b776"

label campana_loop:
    $ campana_migrar()
    while True:
        $ tiempo_actualizar()
        call ladrones_eventos
        $ campana_normalizar_equipo()
        $ normalizar_ubicacion_actual()
        $ audio_sync_world()
        scene expression NODOS[current_node]["bg"]
        show screen campana_orientacion
        call retaguardia_explicar_si_procede
        call screen nodo_screen(current_node)
        $ _campana_choice = _return
        hide screen campana_orientacion
        if not _campana_choice:
            return
        if _campana_choice[0] == "move":
            $ _campana_destino = _campana_choice[1]
            if nodo_destino_disponible(current_node,_campana_destino):
                $ campana_ir(_campana_destino)
                call control_salida_ren
                if probabilidad_encuentro_nodo(current_node) > 0:
                    call encuentro_salvaje
                call ysolda_canto_nocturno_si_procede
            else:
                "El paso está cerrado. El diario indica qué falta para continuar."
        elif _campana_choice[0] == "historia":
            call expression _campana_choice[1]
        elif _campana_choice[0] == "npc":
            call campana_conversacion(_campana_choice[1])
        elif _campana_choice[0] == "mochila":
            call pantalla_mochila_abrir
        elif _campana_choice[0] == "esperar":
            $ avanzar_bloque()
            $ renpy.notify(nombre_tanda())
        elif _campana_choice[0] == "dormir":
            call campana_descansar
        elif _campana_choice[0] == "encargo_gremio":
            call ejecutar_encargo_gremio(_campana_choice[1])
    return

label campana_descansar:
    if current_node != "barco_camarotes" and oro < 1:
        "No tienes una moneda. La plaza y los caminos seguros siguen abiertos; en el templo puedes pedir atención de urgencia."
        return
    menu:
        "Descansar hasta la mañana siguiente":
            if current_node != "barco_camarotes":
                $ oro -= 1
            $ bloque = "noche"
            call convivencia_momento(convivencia_contexto_noche(current_node), nocturno=True)
            $ restaurar_grupo()
            $ avanzar_hasta_manana()
            $ renpy.save("auto-1")
            "Descansaste hasta la mañana. Partida guardada."
        "Volver":
            pass
    return

label campana_templo_curacion:
    if comercio_region() == "QAZ":
        "El personal utiliza instrumental médico para estabilizar al grupo. La atención es tecnológica, no sacerdotal."
    elif comercio_region() == "EXT":
        "El servicio combina instrumental técnico y atención mágica para estabilizar al grupo."
    else:
        "El encargado del templo examina a los compañeros. La atención de urgencia permite continuar el viaje."
    python:
        for _pid in ["prota"] + campana_presentes():
            campana_recuperar(_pid)
    "El grupo recuperó salud y PM. Esta atención no revierte muertes definitivas."
    return

label campana_boticaria:
    if not comercio_abierto("botica"):
        "El establecimiento está cerrado."
        return
    while True:
        call screen comercio_boticaria
        $ _com_compra = _return
        if not _com_compra:
            return
        if _com_compra[0] == "vender":
            call campana_vender_materiales("botica")
        elif _com_compra[0] == "comprar":
            $ _com_item = _com_compra[1]
            $ _com_precio = comercio_precio(_com_item)
            $ _com_maximo = comercio_limite(_com_item)
            if _com_maximo > 0:
                if _com_item == "desfibrilador":
                    $ _com_cantidad = 1
                else:
                    call screen compra_cantidad(_com_item,_com_precio,_com_maximo)
                    $ _com_cantidad = _return
                if _com_cantidad:
                    $ _com_reales = comercio_comprar(_com_item,_com_cantidad)
                    if _com_reales:
                        $ renpy.notify("Compra registrada en la mochila.")
    return

label campana_herreria:
    if not arsenal_lugar_valido():
        "El establecimiento está cerrado."
        return
    while True:
        $ _com_titulo = comercio_titulo("herreria")
        menu:
            "[_com_titulo]"
            "Comprar armas":
                call arsenal_comercio
            "Comprar runas" if arsenal_runas_stock():
                call arsenal_runas
            "Vender materiales":
                call campana_vender_materiales("forja")
            "Volver":
                return
    return

label campana_vender_materiales(tipo):
    $ _campana_tabla_venta = comercio_venta_stock(tipo)
    call screen campana_lista_opciones("Vender una unidad", [(i,"%s · %d monedas" % (nombre_item_visible(i),v)) for i,v in _campana_tabla_venta.items()])
    if _return:
        if comercio_vender(tipo,_return):
            "Venta registrada."
    return


screen campana_lista_opciones(titulo, opciones, despedida=False):
    modal True
    add Solid("#080808a8")
    frame:
        align (.5,.5) xsize 680 padding (28,22) background marco_combate_don(680, 500)
        vbox:
            spacing 12
            text titulo size 28 color "#eed8b2"
            viewport:
                ymaximum 390 mousewheel True scrollbars "vertical"
                vbox:
                    spacing 9
                    for valor, texto in opciones:
                        textbutton texto text_size 22 action Return(valor)
            if despedida:
                textbutton "Despedirse" text_size 22 action [Function(despedir_conversacion), Return(False)]
            else:
                textbutton "Volver" text_size 22 action Return(False)
