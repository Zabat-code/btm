# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 01_config.rpy
#  Constantes del juego
# ════════════════════════════════════════════════════════════════

init -2 python:
    import random

    CONFIG_WIDTH = 1280
    CONFIG_HEIGHT = 720
    MAX_PARTY_SIZE = 2
    STAT_MAX = 100
    LEVEL_MAX = 100
    NIVEL_FINAL_OBJETIVO = 62

    ELEMENTOS = ["agua", "fuego", "tierra", "aire", "sombra", "luz"]

    # 4 armas base + 2 comodines (biblia final)
    ARMAS_BASE = ["corte", "punzante", "mazas", "impacto"]
    COMODINES = ["proyectil", "manolimpia"]

    # Mapeo de armas narrativas a tipos base
    ARMAS_MAPEADAS = {
        "hacha": "impacto",
        "maza": "mazas",
        "mazo": "mazas",
        "espada": "corte",
        "lanza": "punzante",
        "daga": "punzante",
        "ropera": "punzante",
        "kunai": "punzante",
        "arco": "proyectil",
        "flecha": "proyectil",
        "ballesta": "proyectil",
        "puño": "manolimpia",
        "garra": "manolimpia",
    }

    # Rueda elemental
    VENTAJAS = {
        "agua": ["fuego", "tierra"],
        "fuego": ["tierra", "aire"],
        "tierra": ["aire", "sombra"],
        "aire": ["sombra", "luz"],
        "sombra": ["luz", "agua"],
        "luz": ["agua", "fuego"],
    }

    # Ciclo de armas base
    CICLO_ARMAS = {
        "corte": {"fuerte": "punzante", "debil": "impacto"},
        "punzante": {"fuerte": "mazas", "debil": "corte"},
        "mazas": {"fuerte": "impacto", "debil": "punzante"},
        "impacto": {"fuerte": "corte", "debil": "mazas"},
        "proyectil": {"fuerte": None, "debil": None},
        "manolimpia": {"fuerte": None, "debil": None},
    }

    # Asignación final de armas por personaje (biblia)
    ARMAS_PERSONAJE = {
        "dorian": ("tierra", "impacto"),
        "mira": ("agua", "proyectil"),
        "theron": ("fuego", "mazas"),
        "wren": ("luz", "punzante"),
        "elyra": ("aire", "proyectil"),
        # Sable perdió su Don. "corte" es solo su arma inicial/preferida; narrativamente domina todas.
        "sable": (None, "corte"),
    }
