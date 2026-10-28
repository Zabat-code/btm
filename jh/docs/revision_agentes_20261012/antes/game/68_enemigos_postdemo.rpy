# Recursos y encuentros adicionales: disponibles en JH después de la demo.
init 830 python:
    import json as _post_enemigos_json
    with renpy.file("data/enemigos_postdemo.json") as _post_enemigos_archivo:
        ENEMIGOS_POSTDEMO = _post_enemigos_json.load(_post_enemigos_archivo)
    ARTE_ENEMIGOS_POSTDEMO = ENEMIGOS_POSTDEMO["arte"]
    for _eid, _ficha in ARTE_ENEMIGOS_POSTDEMO.items():
        renpy.image(_ficha["alias"],_ficha["sprite"])
        NOTAS_KAEL[_eid] = _ficha["nota_kael"]
        BESTIARIO_FLAVOR[_eid] = _ficha["nota_kael"]
    ENEMIGOS_DB.update(ENEMIGOS_POSTDEMO["enemigos"])
    construir_bestiario()
    FORMACIONES_POSTDEMO = {
        "puerto_ballenar":(("bandido_costero",),("cangrejo_colosal",)),
        "caleta_rovena":(("tortuga_arrecife",),("triton_costero","harpia_salina")),
        "bahia_wyndmere":(("leon_marino_escarcha",),("manticora_costera","orco_pescador")),
        "lumenia":(("ciervo_espino",),("hongo_peregrino","mantis_orquidea")),
        "slevferia":(("zorro_linternas",),("tejon_ferromante",),("buho_musgoso","polilla_oraculo")),
        "extenia":(("camaleon_vitreo",),("gargola_carillon",),("soldado_extenia","caballero_extenia")),
        "quazelia_fauna":(("camaleon_vitreo",),("garza_lancera",)),
        "mar_abierto":(("mantarraya_veladora",),("pez_espada_abismal",),("pulpo_corsario",)),
        "continente_olvidado":(("acechador_pangolin",),("escorpion_espejo","quimera_cuervo")),
    }
    _postdemo_encuentro_anterior = generar_encuentro_zona
    def generar_encuentro_zona(zona):
        if campana_activa() and zona in FORMACIONES_POSTDEMO:
            return [crear_enemigo_db(eid) for eid in renpy.random.choice(FORMACIONES_POSTDEMO[zona])]
        return _postdemo_encuentro_anterior(zona)

    _postdemo_boceto_anterior = boceto_bestiario
    def boceto_bestiario(eid):
        if entrada_bestiario_visible(eid):
            ficha = ARTE_ENEMIGOS_POSTDEMO.get(eid,{})
            archivo = (ficha.get("boceto") or "").replace("game/", "",1)
            if archivo and renpy.loadable(archivo): return Image(archivo)
        return _postdemo_boceto_anterior(eid)
