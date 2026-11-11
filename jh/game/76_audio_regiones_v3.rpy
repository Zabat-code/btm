# Música original V3, integrada por autorización de Gerardo, 12 octubre 2026.
# Conserva todos los archivos anteriores y las prioridades narrativas del puente.

init 998 python:
    AUDIO_V3_TEMAS = (
        "ballenar_port", "rovena_tide", "wyndmere_bay", "lumensia_wind",
        "slevferia_veil", "extenia_frontier", "quazelia_circuits", "sea_voyage",
        "flight_horizon", "cavern_depths", "secta_whispers", "forgotten_city",
        "battle_dragon", "battle_miasma",
    )
    for _audio_v3_key in AUDIO_V3_TEMAS:
        _audio_v3_path = "audio/ampliacion_20261011/music/v3/%s-v3.ogg" % _audio_v3_key
        if not renpy.loadable(_audio_v3_path):
            raise Exception("Falta el tema V3: " + _audio_v3_path)
        AUDIO_MUSIC[_audio_v3_key] = _audio_v3_path

    AUDIO_MUSIC['battle_ship_theme']='audio/music/battle_ship_theme.ogg'
    if not renpy.loadable(AUDIO_MUSIC['battle_ship_theme']):
        raise Exception('Falta Battle Ship Theme para los combates navales')

    AUDIO_V3_REGIONES = {
        "BAL": "ballenar_port", "ROV": "rovena_tide", "WYN": "wyndmere_bay",
        "LUM": "lumensia_wind", "SLV": "slevferia_veil", "EXT": "extenia_frontier",
        "PALACIO": "extenia_frontier", "QAZ": "quazelia_circuits",
        "BASE": "secta_whispers", "BARCO": "sea_voyage", "FINAL": "forgotten_city",
    }
    AUDIO_V3_CUEVAS = set("subsuelo_tramo_%d" % i for i in range(1, 8)) | {
        "mina_tunel_1", "mina_tunel_2", "mina_refugio", "cueva_rocas_norte",
        "cueva_dorian_ciudadela", "cueva_refugio", "ext_cloacas", "ext_salida_cloacas",
    }

    _audio_v3_world_anterior = _world_audio_for_node
    def _world_audio_for_node(node_id):
        # La prioridad de duelo/silencio/lluvia se resuelve antes, en sync/restore.
        if node_id in AUDIO_V3_CUEVAS:
            return (AUDIO_MUSIC["cavern_depths"], .32, None, 0.)
        region = NODOS.get(node_id, {}).get("region_campana")
        key = AUDIO_V3_REGIONES.get(region)
        if key:
            return (AUDIO_MUSIC[key], .34 if region == "BARCO" else .36, None, 0.)
        return _audio_v3_world_anterior(node_id)

    _audio_v3_battle_anterior = audio_battle_theme
    def audio_battle_theme(battle):
        # Naval context takes precedence over nonlethal pirate-duel flags.
        fondo=str(getattr(battle,'bg_combate','') or '')
        nodo=getattr(store,'current_node',None)
        if fondo.startswith(('bg_barco_','bg_combate_barco')) or NODOS.get(nodo,{}).get('region_campana')=='BARCO':
            return 'battle_ship_theme'
        # Mantener duelos del Coliseo; no confundir el Forastero de la demo con el final.
        if getattr(battle, "nonlethal", False) or getattr(store, "current_node", None) == "coliseo":
            return _audio_v3_battle_anterior(battle)
        enemies = getattr(battle, "enemies", []) or []
        if any(getattr(e, "ai_profile", None) in ("destigio_final", "lucifer_campana") for e in enemies):
            return "battle_miasma"
        if any(getattr(e, "db_id", None) == "dragon_falla" or getattr(e, "ai_profile", None) == "dragon_falla" for e in enemies):
            return "battle_dragon"
        return _audio_v3_battle_anterior(battle)

    _audio_v3_sync_anterior = audio_sync_world
    def audio_sync_world():
        # after_load llama a sync después de los callbacks: no sustituir el
        # combate guardado por la música de exploración al terminar esa carga.
        battle = getattr(store, "combate_actual", None)
        if battle is not None:
            if not audio_puente_restaurar():
                _audio_play("music", AUDIO_MUSIC[audio_battle_theme(battle)], True, .35, .25, .76)
            return
        # Avanzar el reloj durante un viaje no debe interrumpir su música.
        if getattr(store, "audio_scene_music", None) in ("sea_voyage", "flight_horizon"):
            if not audio_puente_restaurar():
                _audio_play("music", AUDIO_MUSIC[store.audio_scene_music], True, .5, .5, .32)
            return
        _audio_v3_sync_anterior()

    def audio_v3_despues_cargar():
        # Una guardada durante un fundido puede contener la petición nueva
        # y todavía la reproducción anterior. Reafirmar el contexto cargado.
        store.audio_requested.pop("music", None)
        store.audio_requested.pop("ambience", None)
        if audio_puente_restaurar():
            return
        battle = getattr(store, "combate_actual", None)
        if battle is not None:
            _audio_play("music", AUDIO_MUSIC[audio_battle_theme(battle)], True, .35, .25, .76)
            renpy.music.set_volume(.18, delay=.25, channel="ambience")
        elif getattr(store, "teatro_escuchando", False) and getattr(store, "audio_scene_music", None):
            teatro_reproducir(store.audio_scene_music)
        else:
            audio_restore_world()

    config.after_load_callbacks.append(audio_v3_despues_cargar)

define audio.ballenar_port = "audio/ampliacion_20261011/music/v3/ballenar_port-v3.ogg"
define audio.rovena_tide = "audio/ampliacion_20261011/music/v3/rovena_tide-v3.ogg"
define audio.wyndmere_bay = "audio/ampliacion_20261011/music/v3/wyndmere_bay-v3.ogg"
define audio.lumensia_wind = "audio/ampliacion_20261011/music/v3/lumensia_wind-v3.ogg"
define audio.slevferia_veil = "audio/ampliacion_20261011/music/v3/slevferia_veil-v3.ogg"
define audio.extenia_frontier = "audio/ampliacion_20261011/music/v3/extenia_frontier-v3.ogg"
define audio.quazelia_circuits = "audio/ampliacion_20261011/music/v3/quazelia_circuits-v3.ogg"
define audio.sea_voyage = "audio/ampliacion_20261011/music/v3/sea_voyage-v3.ogg"
define audio.flight_horizon = "audio/ampliacion_20261011/music/v3/flight_horizon-v3.ogg"
define audio.cavern_depths = "audio/ampliacion_20261011/music/v3/cavern_depths-v3.ogg"
define audio.secta_whispers = "audio/ampliacion_20261011/music/v3/secta_whispers-v3.ogg"
define audio.forgotten_city = "audio/ampliacion_20261011/music/v3/forgotten_city-v3.ogg"
define audio.battle_dragon = "audio/ampliacion_20261011/music/v3/battle_dragon-v3.ogg"
define audio.battle_miasma = "audio/ampliacion_20261011/music/v3/battle_miasma-v3.ogg"
