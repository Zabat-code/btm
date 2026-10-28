# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 22_aldenbrock_nodos.rpy
#  Nodos de Aldenbrock
# ════════════════════════════════════════════════════════════════

init python:
    NODOS.update({
        "camino_ciudadela": {
            "bg": "bg_camino_ciudadela",
            "npcs": [],
            "npc_pos": {},
            "conexiones": {"sur": "puente_troll"},
        },
        "puente_troll": {
            "bg": "bg_puente_troll",
            "npcs": [],
            "npc_pos": {},
            "conexiones": {
                "norte": "camino_ciudadela",
                "sur":   "bosque_gris",
            },
            "salvaje": True,
        },
        "bosque_gris": {
            "bg": "bg_bosque_gris",
            "npcs": [],
            "npc_pos": {},
            "conexiones": {"sur": "claro_entrenamiento"},
            "salvaje": True,
        },
        "casa_mira": {
            "bg": "bg_casa_mira",
            "npcs": ["mira"],
            "npc_pos": {"mira": (640, 480)},
            "conexiones": {"este": "escuela"},
        },
        "escuela": {
            "bg": "bg_escuela_interior",
            "npcs": ["aldric", "perrin", "lia"],
            "npc_pos": {"aldric": (640, 480), "perrin": (400, 480), "lia": (880, 480)},
            "conexiones": {
                "sur":   "templo",
                "este":  "claro_entrenamiento",
                "oeste": "casa_mira",
            },
        },
        "claro_entrenamiento": {
            "bg": "bg_claro_entrenamiento",
            "npcs": ["soldado"],
            "npc_pos": {"soldado": (900, 480)},
            "conexiones": {
                "norte": "bosque_gris",
                "sur":   "plaza",
                "este":  "casa_dorian",
                "oeste": "escuela",
            },
        },
        "casa_dorian": {
            "bg": "bg_casa_dorian",
            "npcs": ["dorian", "hector", "tomas", "nadia"],
            "npc_pos": {
                "dorian": (300, 480),
                "hector": (550, 480),
                "tomas": (800, 480),
                "nadia": (1050, 480),
            },
            "conexiones": {
                "este":  "huerto",
                "oeste": "claro_entrenamiento",
            },
        },
        "huerto": {
            "bg": "bg_huerto_plantacion",
            "npcs": ["granjero"],
            "npc_pos": {"granjero": (640, 480)},
            "conexiones": {"oeste": "casa_dorian"},
            "lobos": True,
        },
        "boticaria": {
            "bg": "bg_boticaria_interior",
            "npcs": ["miranda", "mira"],
            "npc_pos": {"miranda": (430, 480), "mira": (850, 480)},
            "conexiones": {"este": "templo"},
        },
        "templo": {
            "bg": "bg_templo",
            "npcs": ["ysolda"],
            "npc_pos": {"ysolda": (640, 480)},
            "conexiones": {
                "norte": "escuela",
                "este":  "plaza",
                "oeste": "boticaria",
            },
        },
        "plaza": {
            "bg": "bg_plaza_aldenbrock",
            "npcs": ["greta", "elric", "ysolda", "forastero"],
            "npc_pos": {
                "greta": (300, 480),
                "elric": (600, 480),
                "ysolda": (900, 480),
                "forastero": (950, 480),
            },
            "conexiones": {
                "norte": "claro_entrenamiento",
                "este":  "forja",
                "oeste": "templo",
            },
        },
        "forja": {
            "bg": "bg_forja_interior",
            "npcs": ["bram"],
            "npc_pos": {"bram": (640, 480)},
            "conexiones": {
                "este":  "habitacion_kael",
                "oeste": "plaza",
            },
        },
        "habitacion_kael": {
            "bg": "bg_habitacion_kael",
            "npcs": [],
            "npc_pos": {},
            "conexiones": {"oeste": "forja"},
        },
    })
