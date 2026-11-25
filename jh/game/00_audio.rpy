# renpy
# ================================================================
# BRAVIESTALE — 00_audio.rpy
# Música PDF 2026-10-01: 32 OGG, rutas y selección centralizadas
# ================================================================

default audio_scene_stack = []
default audio_scene_music = None
default audio_pistas_escuchadas = []
default audio_dialogue_active = False
default audio_dialogue_npc = None
default audio_requested = {}

init -30 python:
    # Ambience shares the music mixer so one slider controls the whole soundscape.
    # SFX stay on Ren'Py's normal "sound" channel/mixer.
    try:
        renpy.music.register_channel("ambience", mixer="music", loop=True, stop_on_mute=True, tight=True)
    except Exception:
        pass

    AUDIO_MUSIC = {
        "aldenbrock_day": "audio/music/aldenbrock_day.ogg",
        "aldenbrock_night": "audio/music/aldenbrock_night.ogg",
        "battle_boss": "audio/music/battle_boss.ogg",
        "battle_folk": "audio/music/battle_folk.ogg",
        "battle_unknown": "audio/music/battle_unknown.ogg",
        "bram_memory": "audio/music/bram_memory.ogg",
        "bridge_boundary": "audio/music/bridge_boundary.ogg",
        "citadel_day": "audio/music/citadel_day.ogg",
        "coliseum_duel": "audio/music/coliseum_duel.ogg",
        "defeat_sting": "audio/music/defeat_sting.ogg",
        "dorian_learning": "audio/music/dorian_learning.ogg",
        "elyra_old_home": "audio/music/elyra_old_home.ogg",
        "gift_air": "audio/music/gift_air.ogg",
        "gift_earth": "audio/music/gift_earth.ogg",
        "gift_fire": "audio/music/gift_fire.ogg",
        "gift_light": "audio/music/gift_light.ogg",
        "gift_shadow": "audio/music/gift_shadow.ogg",
        "gift_water": "audio/music/gift_water.ogg",
        "gray_forest": "audio/music/gray_forest.ogg",
        "guild_irene": "audio/music/guild_irene.ogg",
        "inn_home": "audio/music/inn_home.ogg",
        "library_theron": "audio/music/library_theron.ogg",
        "loss_farewell": "audio/music/loss_farewell.ogg",
        "main_theme": "audio/music/main_theme.ogg",
        "mira_water": "audio/music/mira_water.ogg",
        "monastery_records": "audio/music/monastery_records.ogg",
        "rest_sting": "audio/music/rest_sting.ogg",
        "romance_quiet": "audio/music/romance_quiet.ogg",
        "sable_stillness": "audio/music/sable_stillness.ogg",
        "temple_shelter": "audio/music/temple_shelter.ogg",
        "victory_sting": "audio/music/victory_sting.ogg",
        "wren_treatment": "audio/music/wren_treatment.ogg",
    }
    # Alias compatibles con las escenas anteriores.
    AUDIO_MUSIC.update({"main": AUDIO_MUSIC["main_theme"], "forest": AUDIO_MUSIC["gray_forest"],
        "battle": AUDIO_MUSIC["battle_folk"], "battle_hunt": AUDIO_MUSIC["battle_folk"],
        "victory": AUDIO_MUSIC["victory_sting"], "defeat": AUDIO_MUSIC["defeat_sting"],
        "rest": AUDIO_MUSIC["rest_sting"]})

    AUDIO_AMBIENCE = {
        "aldenbrock_day": "audio/ambience/amb_aldenbrock_day.ogg",
        "aldenbrock_night": "audio/ambience/amb_aldenbrock_night.ogg",
        "forest": "audio/ambience/amb_gray_forest.ogg",
        "forge": "audio/ambience/amb_forge.ogg",
        "apothecary": "audio/ambience/amb_apothecary.ogg",
        "temple": "audio/ambience/amb_temple.ogg",
        "rain_soft": "audio/ambience/amb_lluvia_suave-v1.ogg",
    }

    AUDIO_SFX = {
        "ui_move": "audio/sfx/ui/ui_move.ogg",
        "ui_confirm": "audio/sfx/ui/ui_confirm.ogg",
        "ui_cancel": "audio/sfx/ui/ui_cancel.ogg",
        "ui_open_menu": "audio/sfx/ui/ui_open_menu.ogg",
        "ui_close_menu": "audio/sfx/ui/ui_close_menu.ogg",
        "quest_update": "audio/sfx/ui/ui_quest_update.ogg",
        "quest_complete": "audio/sfx/ui/ui_quest_complete.ogg",
        "shop_buy": "audio/sfx/ui/ui_shop_buy.ogg",
        "shop_sell": "audio/sfx/ui/ui_shop_sell.ogg",
        "ui_error": "audio/sfx/ui/ui_error.ogg",
        "door_open": "audio/sfx/world/door_open.ogg",
        "door_close": "audio/sfx/world/door_close.ogg",
        "coins": "audio/sfx/world/coins.ogg",
        "page": "audio/sfx/world/page_turn.ogg",
        "potion": "audio/sfx/world/potion_drink.ogg",
        "sleep": "audio/sfx/world/rest_sleep.ogg",
        "sword_swing": "audio/sfx/combat/sword_swing.ogg",
        "spear_thrust": "audio/sfx/combat/spear_thrust.ogg",
        "axe_swing": "audio/sfx/combat/axe_swing.ogg",
        "mace_swing": "audio/sfx/combat/mace_swing.ogg",
        "sword_hit": "audio/sfx/combat/sword_hit.ogg",
        "spear_hit": "audio/sfx/combat/spear_hit.ogg",
        "axe_hit": "audio/sfx/combat/axe_hit.ogg",
        "mace_hit": "audio/sfx/combat/mace_hit.ogg",
        "guard": "audio/sfx/combat/guard.ogg",
        "dodge": "audio/sfx/combat/dodge.ogg",
        "critical": "audio/sfx/combat/critical.ogg",
        "wolf_growl": "audio/sfx/combat/wolf_growl.ogg",
        "wolf_attack": "audio/sfx/combat/wolf_attack.ogg",
        "wolf_hit": "audio/sfx/combat/wolf_hit.ogg",
        "fire": "audio/sfx/magic/fire_cast.ogg",
        "water": "audio/sfx/magic/water_cast.ogg",
        "earth": "audio/sfx/magic/earth_cast.ogg",
        "air": "audio/sfx/magic/air_cast.ogg",
        "light": "audio/sfx/magic/light_heal.ogg",
        "shadow": "audio/sfx/magic/shadow_cast.ogg",
        "level_up": "audio/sfx/system/level_up.ogg",
        "weapon": "audio/sfx/system/weapon_acquired.ogg",
    }

    ALDENBROCK_AUDIO_NODES = set([
        "casa_mira", "claro_entrenamiento", "casa_dorian", "huerto",
        "boticaria", "templo", "plaza", "forja", "habitacion_kael"
    ])

    def _audio_play(channel, filename, loop=True, fadeout=.8, fadein=.8, volume=1.0):
        requested = store.audio_requested.get(channel)
        if not filename or not renpy.loadable(filename):
            renpy.music.stop(channel=channel, fadeout=fadeout)
            store.audio_requested[channel] = None
            return
        escuchadas = getattr(store, "audio_pistas_escuchadas", None)
        if channel == "music" and escuchadas is not None and filename not in escuchadas:
            escuchadas.append(filename)
        # La solicitud puede ser distinta de get_playing mientras hay un fade pendiente.
        # Registrar el destino evita confundir la canción anterior con el contexto nuevo.
        if not loop or requested != filename:
            renpy.music.play(filename, channel=channel, loop=loop,
                             fadeout=fadeout, fadein=fadein,
                             if_changed=False, relative_volume=1.0)
            store.audio_requested[channel] = filename
        renpy.music.set_volume(volume, delay=.25, channel=channel)

    def audio_sfx(key, volume=1.0):
        filename = AUDIO_SFX.get(key)
        if filename and renpy.loadable(filename):
            renpy.sound.play(filename, relative_volume=volume)

    def audio_main_menu():
        _audio_play("music", AUDIO_MUSIC["main"], True, .8, 1.0, .55)
        _audio_play("ambience", None, True, .5, .5, 0.0)

    def _world_audio_for_node(node_id):
        block = getattr(store, "bloque", "mañana")

        node_themes = {
            "gremio": "guild_irene", "biblioteca": "library_theron",
            "monasterio_eruditos": "monastery_records", "templo_refugio": "temple_shelter",
            "templo": "temple_shelter", "taberna_marta": "inn_home", "posada_marta": "inn_home",
            "coliseo": "coliseum_duel", "llegada_puente_ciudadela": "bridge_boundary",
            "puente_troll": "bridge_boundary", "casa_mira": "mira_water",
            "casa_dorian": "dorian_learning", "claro_entrenamiento": "dorian_learning",
        }
        if node_id in node_themes:
            amb = AUDIO_AMBIENCE["temple"] if node_id in ("templo", "templo_refugio") else None
            return (AUDIO_MUSIC[node_themes[node_id]], .42, amb, .30 if amb else 0.)
        if node_id in ("bosque_gris", "sendero_karmilla", "camino_exterior_ciudadela", "casa_karmilla_exterior"):
            return (AUDIO_MUSIC["forest"], .42, AUDIO_AMBIENCE["forest"], .62)

        if node_id in ALDENBROCK_AUDIO_NODES:
            night = (block == "noche")
            music = AUDIO_MUSIC["aldenbrock_night"] if night else AUDIO_MUSIC["aldenbrock_day"]
            mvol = .26 if night else .34

            if node_id == "forja":
                amb = None
                avol = 0.0
            elif node_id == "boticaria":
                amb = AUDIO_AMBIENCE["apothecary"]
                avol = .44
            elif node_id == "templo":
                amb = AUDIO_AMBIENCE["temple"]
                avol = .38
            else:
                amb = AUDIO_AMBIENCE["aldenbrock_night"] if night else AUDIO_AMBIENCE["aldenbrock_day"]
                avol = .55
            return (music, mvol, amb, avol)

        if node_id in ("puertas_ciudadela", "avenida_principal", "ciudadela_plaza", "muralla",
                       "barrio_refugiados", "distrito_artesanal", "herreria_thrain", "botica_old_nessa",
                       "muelle_ciudadela", "ciudadela_este", "ciudadela_oeste"):
            return (AUDIO_MUSIC["citadel_day"], .40, None, 0.)
        return (AUDIO_MUSIC["forest"], .32, None, 0.) if NODOS.get(node_id, {}).get("salvaje") else (None, 0., None, 0.)

    def audio_sync_world():
        if audio_puente_restaurar():
            return
        node_id = getattr(store, "current_node", None)
        music, mvol, amb, avol = _world_audio_for_node(node_id)
        _audio_play("music", music, True, .8, .8, mvol)
        _audio_play("ambience", amb, True, .8, .8, avol)

    AUDIO_NPC_THEMES = {
        "mira": "mira_water", "dorian": "dorian_learning", "wren": "wren_treatment",
        "sable": "sable_stillness", "theron": "library_theron", "irene": "guild_irene",
    }

    def audio_dialogue_mode(enabled=True, npc=None):
        store.audio_dialogue_active = bool(enabled)
        store.audio_dialogue_npc = npc if enabled else None
        if audio_puente_restaurar():
            return
        if enabled:
            key = AUDIO_NPC_THEMES.get(npc)
            if key:
                _audio_play("music", AUDIO_MUSIC[key], True, .45, .45, .26)
            else:
                renpy.music.set_volume(.22, delay=.35, channel="music")
            renpy.music.set_volume(.28, delay=.35, channel="ambience")
        else:
            audio_restore_world()

    def audio_scene_start(key):
        if key not in AUDIO_MUSIC:
            raise Exception("Tema de escena desconocido: " + str(key))
        store.audio_scene_stack.append(store.audio_scene_music)
        store.audio_scene_music = key
        if audio_puente_restaurar():
            return
        _audio_play("music", AUDIO_MUSIC[key], True, .7, .7, .32)

    def audio_scene_end():
        store.audio_scene_music = store.audio_scene_stack.pop() if store.audio_scene_stack else None
        audio_restore_world()

    def audio_gift_start(element):
        suffix = {"fuego":"fire", "agua":"water", "tierra":"earth", "aire":"air", "luz":"light", "sombra":"shadow"}[element]
        _audio_play("music", AUDIO_MUSIC["gift_" + suffix], False, .3, .1, .62)

    def audio_bram_memory_start():
        _audio_play("music", AUDIO_MUSIC["bram_memory"], True, .8, .8, .34)
        renpy.music.set_volume(.35, delay=.4, channel="ambience")

    def audio_battle_theme(battle):
        enemies = getattr(battle, "enemies", []) or []
        # Un duelo del Coliseo tiene prioridad, incluso si Sable/Gorrak son jefes.
        if getattr(battle, "nonlethal", False) or getattr(store, "current_node", None) == "coliseo":
            return "coliseum_duel"
        if any(getattr(e, "es_jefe", False) for e in enemies):
            return "battle_boss"
        if any(not mostrar_recursos_enemigo(e) for e in enemies):
            return "battle_unknown"
        return "battle_folk"

    def audio_battle_start(battle):
        if audio_puente_restaurar():
            return
        enemies = getattr(battle, "enemies", []) or []
        names = " ".join([getattr(e, "nombre", "") for e in enemies]).lower()
        key = audio_battle_theme(battle)
        _audio_play("music", AUDIO_MUSIC[key], True, .35, .25, .76)
        renpy.music.set_volume(.18, delay=.25, channel="ambience")
        if "lobo" in names:
            audio_sfx("wolf_growl", .55)

    def audio_battle_end(won=False, lost=False):
        if lost:
            audio_puente_finalizar(restaurar=False)
        elif audio_puente_restaurar():
            # El troll se levanta de nuevo: no es un momento para la fanfarria de victoria.
            # Durante la huida, los cuervos tampoco interrumpen el silencio musical.
            return
        if won:
            _audio_play("music", AUDIO_MUSIC["victory"], False, .15, .05, .72)
        elif lost:
            _audio_play("music", AUDIO_MUSIC["defeat"], False, .15, .05, .60)

    def audio_restore_world(delay=0.0):
        if audio_puente_restaurar():
            return
        key = store.audio_scene_music
        if key:
            _audio_play("music", AUDIO_MUSIC[key], True, .5, .5, .32)
        elif store.audio_dialogue_active and store.audio_dialogue_npc in AUDIO_NPC_THEMES:
            _audio_play("music", AUDIO_MUSIC[AUDIO_NPC_THEMES[store.audio_dialogue_npc]], True, .5, .5, .26)
        else:
            audio_sync_world()

    def audio_weapon_attack(weapon):
        w = (weapon or "").lower()
        if w in ("corte", "espada"):
            audio_sfx("sword_swing", .70)
        elif w in ("punzante", "lanza"):
            audio_sfx("spear_thrust", .70)
        elif w in ("impacto", "maza"):
            audio_sfx("mace_swing", .74)
        elif w in ("hacha",):
            audio_sfx("axe_swing", .76)
        else:
            audio_sfx("sword_swing", .62)

    def audio_weapon_hit(weapon):
        w = (weapon or "").lower()
        if w in ("corte", "espada"):
            audio_sfx("sword_hit", .72)
        elif w in ("punzante", "lanza"):
            audio_sfx("spear_hit", .72)
        elif w in ("impacto", "maza"):
            audio_sfx("mace_hit", .78)
        elif w in ("hacha",):
            audio_sfx("axe_hit", .78)
        else:
            audio_sfx("sword_hit", .66)

    def audio_magic(magic):
        if not magic:
            return
        if magic.get("tipo") == "cura":
            audio_sfx("light", .60)
            return
        element = (magic.get("elemento") or "").lower()
        # Los elementos del juego son españoles; el catálogo de SFX usa
        # claves inglesas. No pasar "fuego" a un catálogo que solo tiene "fire".
        key = {"fuego": "fire", "agua": "water", "tierra": "earth",
               "aire": "air", "luz": "light", "sombra": "shadow"}.get(element)
        if key:
            audio_sfx(key, .62)

# Global confirmation feedback. More specific SFX are layered where useful.
style button:
    activate_sound "audio/sfx/ui/ui_confirm.ogg"

init python:
    # Detiene el arranque con un mensaje concreto si una copia del juego perdió un tema.
    _missing_music = [path for path in set(AUDIO_MUSIC.values()) if not renpy.loadable(path)]
    if _missing_music:
        raise Exception("Faltan archivos de música: " + ", ".join(sorted(_missing_music)))

# Nombres explícitos para play music audio.NOMBRE desde cualquier label.
define audio.aldenbrock_day = "audio/music/aldenbrock_day.ogg"
define audio.aldenbrock_night = "audio/music/aldenbrock_night.ogg"
define audio.battle_boss = "audio/music/battle_boss.ogg"
define audio.battle_folk = "audio/music/battle_folk.ogg"
define audio.battle_unknown = "audio/music/battle_unknown.ogg"
define audio.bram_memory = "audio/music/bram_memory.ogg"
define audio.bridge_boundary = "audio/music/bridge_boundary.ogg"
define audio.citadel_day = "audio/music/citadel_day.ogg"
define audio.coliseum_duel = "audio/music/coliseum_duel.ogg"
define audio.defeat_sting = "audio/music/defeat_sting.ogg"
define audio.dorian_learning = "audio/music/dorian_learning.ogg"
define audio.elyra_old_home = "audio/music/elyra_old_home.ogg"
define audio.gift_air = "audio/music/gift_air.ogg"
define audio.gift_earth = "audio/music/gift_earth.ogg"
define audio.gift_fire = "audio/music/gift_fire.ogg"
define audio.gift_light = "audio/music/gift_light.ogg"
define audio.gift_shadow = "audio/music/gift_shadow.ogg"
define audio.gift_water = "audio/music/gift_water.ogg"
define audio.gray_forest = "audio/music/gray_forest.ogg"
define audio.guild_irene = "audio/music/guild_irene.ogg"
define audio.inn_home = "audio/music/inn_home.ogg"
define audio.library_theron = "audio/music/library_theron.ogg"
define audio.loss_farewell = "audio/music/loss_farewell.ogg"
define audio.main_theme = "audio/music/main_theme.ogg"
define audio.mira_water = "audio/music/mira_water.ogg"
define audio.monastery_records = "audio/music/monastery_records.ogg"
define audio.rest_sting = "audio/music/rest_sting.ogg"
define audio.romance_quiet = "audio/music/romance_quiet.ogg"
define audio.sable_stillness = "audio/music/sable_stillness.ogg"
define audio.temple_shelter = "audio/music/temple_shelter.ogg"
define audio.victory_sting = "audio/music/victory_sting.ogg"
define audio.wren_treatment = "audio/music/wren_treatment.ogg"
