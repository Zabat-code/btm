# Fuente F-ad1df22e2fd2

[Registro de fuentes](../README.md)

**Clasificación:** JH: documentado, no ratificado automáticamente.

**Ruta principal:** `/home/gerardo/Desktop/btm/jh/game/30_ciudadela_nodos.rpy`

**SHA-256 del contenido original:** `ad1df22e2fd2834064092c40b0472f2956d2960c559c2c089e0b5e7f548da0cb`

**Copias idénticas localizadas:**

- `/home/gerardo/Desktop/btm/jh/game/30_ciudadela_nodos.rpy`
- `/home/gerardo/Desktop/btm/backups/playtest-20261006-1745/30_ciudadela_nodos.rpy`
- `/home/gerardo/Desktop/btm/backups/ajustes-sin-imagenes-20261003/game/30_ciudadela_nodos.rpy`
- `/home/gerardo/Desktop/btm/backups/pendientes-completos-20261003/game/30_ciudadela_nodos.rpy`

## Texto conservado

```text
# renpy
# BRAVIESTALE — Ciudadela del Valle Hondo · mapa optimizado

init python:
    NODOS.update({
        "puertas_ciudadela":{"bg":"bg_puerta_norte","npcs":[],"npc_pos":{},"conexiones":{"norte":"avenida_principal","sur":"camino_exterior_ciudadela"}},
        "camino_exterior_ciudadela":{"bg":"bg_camino_ciudadela","npcs":[],"npc_pos":{},"conexiones":{"norte":"puertas_ciudadela","sur":"sendero_karmilla"},"salvaje":True},
        "sendero_karmilla": {
            "bg": "bg_bosque_gris", "npcs": [], "npc_pos": {},
            "conexiones": {"norte": "camino_exterior_ciudadela", "este": "casa_karmilla_exterior", "sur": "llegada_puente_ciudadela"},
            "salvaje": True,
        },
        "casa_karmilla_exterior": {
            "bg": "bg_casa_karmilla_exterior", "npcs": [], "npc_pos": {},
            "conexiones": {"oeste": "sendero_karmilla", "norte": "casa_karmilla_interior"},
            "bloqueados": {"casa_karmilla_interior": False},
            "aviso_bloqueo": "La casa de Karmilla está cerrada. No puedes entrar.",
        },
        # Destino reservado: inaccesible hasta definir una apertura narrativa.
        "casa_karmilla_interior": {
            "bg": "bg_casa_karmilla_interior", "npcs": [], "npc_pos": {},
            "conexiones": {"sur": "casa_karmilla_exterior"},
        },
        "llegada_puente_ciudadela": {
            "bg": "bg_puente_troll", "npcs": [], "npc_pos": {},
            "conexiones": {"norte": "sendero_karmilla", "sur": "puente_troll"},
            "bloqueados": {"puente_troll": False},
            "aviso_bloqueo": "El puente se derrumbó. No hay paso hacia Aldenbrock.",
        },
        "avenida_principal":{"bg":"bg_ciudadela_plaza","npcs":[],"npc_pos":{},"conexiones":{"sur":"puertas_ciudadela","norte":"ciudadela_plaza","este":"gremio","oeste":"taberna_marta"}},
        "ciudadela_plaza":{"bg":"bg_ciudadela_plaza","npcs":[],"npc_pos":{},"conexiones":{"sur":"avenida_principal","norte":"muralla","este":"coliseo","oeste":"templo_refugio"}},
        "muralla":{"bg":"bg_muralla_ciudadela","npcs":["elyra","soldado"],"npc_pos":{"elyra":(720,480),"soldado":(360,480)},"conexiones":{"sur":"ciudadela_plaza"}},
        "gremio":{"bg":"bg_gremio_aventureros","npcs":["irene","wren"],"npc_pos":{"irene":(400,480),"wren":(880,480)},"conexiones":{"oeste":"avenida_principal"}},
        "taberna_marta":{"bg":"bg_taberna","npcs":["marta","tobbin","sable"],"npc_pos":{"marta":(380,480),"tobbin":(650,480),"sable":(930,480)},"conexiones":{"este":"avenida_principal","oeste":"distrito_artesanal","norte":"barrio_refugiados","sur":"muelle_ciudadela"}},
        "barrio_refugiados":{"bg":"bg_barrio_refugiados","npcs":["ysolda","mira","bram","dorian"],"npc_pos":{},"conexiones":{"sur":"taberna_marta"}},
        "distrito_artesanal":{"bg":"bg_ciudadela_plaza","npcs":[],"npc_pos":{},"conexiones":{"este":"taberna_marta","oeste":"herreria_thrain"}},
        "herreria_thrain":{"bg":"bg_herreria_thrain","npcs":["thrain","bram"],"npc_pos":{},"conexiones":{"este":"distrito_artesanal"}},
        "templo_refugio":{"bg":"bg_templo_refugio","npcs":["mira","sacerdote_ciudadela"],"npc_pos":{},"conexiones":{"este":"ciudadela_plaza","oeste":"botica_old_nessa","norte":"biblioteca"}},
        "botica_old_nessa":{"bg":"bg_botica","npcs":["old_nessa"],"npc_pos":{"old_nessa":(640,480)},"conexiones":{"este":"templo_refugio"}},
        "biblioteca":{"bg":"bg_biblioteca","npcs":["lyanwe","theron"],"npc_pos":{},"conexiones":{"sur":"templo_refugio","norte":"monasterio_eruditos"},"bloqueados":{"monasterio_eruditos":"acceso_monasterio"}},
        "monasterio_eruditos":{"bg":"bg_monasterio","npcs":["occam","theron"],"npc_pos":{},"conexiones":{"sur":"biblioteca"}},
        "coliseo":{"bg":"bg_coliseo","npcs":["gorrak","sable","soldado"],"npc_pos":{"gorrak":(640,480),"sable":(300,480),"soldado":(980,480)},"conexiones":{"oeste":"ciudadela_plaza"}},
        "muelle_ciudadela":{"bg":"bg_muelle_ballenar","npcs":[],"npc_pos":{},"conexiones":{"norte":"taberna_marta"}},
        # Compatibilidad con saves viejos.
        "ciudadela_este":{"bg":"bg_ciudadela_plaza","npcs":[],"npc_pos":{},"conexiones":{"oeste":"ciudadela_plaza"}},
        "ciudadela_oeste":{"bg":"bg_ciudadela_plaza","npcs":[],"npc_pos":{},"conexiones":{"este":"ciudadela_plaza"}},
    })

```
