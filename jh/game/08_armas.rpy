# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 08_armas.rpy
#  Base de datos de armas, fórmulas, cálculo de daño
# ════════════════════════════════════════════════════════════════

init python:
    ARMAS_DB = {
        "corte": {
            "niveles": {1: 5, 2: 10, 3: 15, 4: 22, 5: 30, 6: 40, 7: 52, 8: 66, 9: 82, 10: 100},
            "nivel_10": ["Holy Blade", "Apocalipsis"],
        },
        "punzante": {
            "niveles": {1: 4, 2: 8, 3: 13, 4: 19, 5: 26, 6: 35, 7: 46, 8: 59, 9: 74, 10: 90},
            "nivel_10": ["Silencio Absoluto", "Lanza del Destino"],
        },
        "mazas": {
            "niveles": {1: 6, 2: 12, 3: 18, 4: 26, 5: 36, 6: 48, 7: 62, 8: 78, 9: 96, 10: 115},
            "nivel_10": ["Cataclismo", "Juicio Final"],
        },
        "impacto": {
            "niveles": {1: 7, 2: 14, 3: 22, 4: 32, 5: 44, 6: 58, 7: 74, 8: 92, 9: 112, 10: 135},
            "nivel_10": ["Rompe Mundos", "Hacha del Fin"],
        },
        "proyectil": {
            "niveles": {1: 5, 2: 10, 3: 16, 4: 24, 5: 34, 6: 46, 7: 60, 8: 76, 9: 94, 10: 115},
            "nivel_10": ["Arco del Destino", "Rifle del Fin"],
        },
        "manolimpia": {
            "niveles": {1: 4, 2: 8, 3: 13, 4: 19, 5: 26, 6: 35, 7: 46, 8: 59, 9: 74, 10: 90},
            "nivel_10": ["Puño del Destino", "Garra del Fin"],
        },
    }

    def multiplicador_elemento(atk_e, df_e):
        # Los elementos no forman una rueda de daño.
        # Su identidad está en estados/afinidades, no en multiplicadores.
        return 1.0
        if df_e in VENTAJAS.get(atk_e, []):
            return 1.5
        if atk_e in VENTAJAS.get(df_e, []):
            return 0.66
        return 1.0

    def multiplicador_arma(atk_a, df_a):
        if atk_a == df_a:
            return 1.0
        c = CICLO_ARMAS.get(atk_a, {})
        if c.get("fuerte") == df_a:
            return 1.5
        if c.get("debil") == df_a:
            return 0.66
        return 1.0

    def calcular_dano(atacante, defensor):
        # La evasión de ciertos jefes/estados puede convertir el golpe en 0.
        ev = getattr(defensor, "evasion_bonus", 0.0)
        if ev > 0 and renpy.random.random() < ev:
            return 0
        atk=atacante.atk; df=defensor.df
        if "fuerza" in getattr(atacante,"estados",{}): atk=int(atk*1.30)
        if "debilidad" in getattr(atacante,"estados",{}): atk=int(atk*.70)
        if "escudo" in getattr(defensor,"estados",{}): df=int(df*1.35)
        base=max(1,int((atk-df//2) * (1 + getattr(atacante, "nivel", 1) * .07)))
        var=max(1,int(base*.08))
        base+=random.randint(-var,var)
        me=multiplicador_elemento(atacante.elemento,defensor.elemento)
        ma=multiplicador_arma(atacante.arma,defensor.arma)
        return max(1,int(base*me*ma))

    def velocidad_atb(agi, arma):
        bono = 0
        if arma == "proyectil":
            bono = 2
        elif arma == "manolimpia":
            bono = 1
        return agi * 2 + bono


init python:
    ARMAS_STAT_BONOS = {
        "corte": {"fue": 4, "agi": 2},
        "punzante": {"fue": 2, "per": 4},
        "mazas": {"fue": 5, "def": 2},
        "impacto": {"fue": 6, "vit": 2},
        "proyectil": {"per": 5, "agi": 3, "sue": 2},
        "manolimpia": {"agi": 4, "per": 2, "def": 2},
    }

    ARQUETIPOS = {
        "dorian": {
            "nombre": "Caballero / Samurai",
            "base": {'fue': 2, 'def': 2, 'agi': 1, 'vit': 2, 'int': 1, 'sab': 1, 'per': 1, 'sue': 1, 'car': 1, 'vol': 2},
            "crece": {"fue": .58, "def": .66, "agi": .27, "vit": .64, "int": .06, "sab": .08, "per": .28, "sue": .14, "car": .14, "vol": .47},
        },
        "mira": {
            "nombre": "Maga Equilibrada / Sanadora",
            "base": {'fue': 1, 'def': 1, 'agi': 2, 'vit': 1, 'int': 2, 'sab': 2, 'per': 1, 'sue': 1, 'car': 1, 'vol': 2},
            "crece": {"fue": .12, "def": .25, "agi": .34, "vit": .34, "int": .50, "sab": .50, "per": .32, "sue": .22, "car": .25, "vol": .46},
        },
        "sable": {
            "nombre": "Artista Marcial / Ninja",
            "base": {'fue': 2, 'def': 1, 'agi': 3, 'vit': 1, 'int': 1, 'sab': 1, 'per': 2, 'sue': 1, 'car': 1, 'vol': 1},
            "crece": {"fue": .60, "def": .10, "agi": .68, "vit": .31, "int": .02, "sab": .02, "per": .57, "sue": .50, "car": .12, "vol": .18},
        },
        "theron": {
            "nombre": "Maquinista / Mago Negro",
            "base": {'fue': 1, 'def': 1, 'agi': 1, 'vit': 1, 'int': 3, 'sab': 2, 'per': 2, 'sue': 1, 'car': 1, 'vol': 1},
            "crece": {"fue": .08, "def": .14, "agi": .34, "vit": .24, "int": .68, "sab": .47, "per": .48, "sue": .20, "car": .08, "vol": .38},
        },
        "elyra": {
            "nombre": "Ranger / Saboteadora",
            "base": {'fue': 1, 'def': 1, 'agi': 2, 'vit': 1, 'int': 2, 'sab': 1, 'per': 3, 'sue': 1, 'car': 1, 'vol': 1},
            "crece": {"fue": .25, "def": .18, "agi": .55, "vit": .27, "int": .38, "sab": .34, "per": .60, "sue": .43, "car": .20, "vol": .32},
        },
        "wren": {
            "nombre": "Maga Blanca / Devota",
            "base": {'fue': 1, 'def': 1, 'agi': 1, 'vit': 2, 'int': 1, 'sab': 3, 'per': 1, 'sue': 1, 'car': 1, 'vol': 2},
            "crece": {"fue": .03, "def": .23, "agi": .25, "vit": .35, "int": .28, "sab": .70, "per": .24, "sue": .22, "car": .20, "vol": .62},
        },
    }

    def bonus_arma(arma):
        arma = arma or "manolimpia"
        if arma == "manolimpia":
            return {}
        nivel_a = max(1, min(10, store.nivel_arma.get(arma, 1)))
        escala = 1.0 + (nivel_a - 1) * 0.12
        return {k: int(round(v * escala)) for k, v in ARMAS_STAT_BONOS.get(arma, {}).items()}

    def bonus_arma_actual():
        return bonus_arma(store.arma_elegida)

    def stat_prota(codigo, incluir_arma=True):
        base = fila_progresion("prota").get(codigo, 1)
        # Los puntos ya repartidos en partidas anteriores siguen siendo bonificaciones.
        base += max(0, getattr(store, STAT_ATTRS.get(codigo, ""), 1) - 1)
        if incluir_arma:
            base += bonus_arma_actual().get(codigo, 0)
        return max(1, min(STAT_MAX, base))

    def stats_companero(pid, incluir_arma=True):
        if pid not in ARQUETIPOS:
            return {}
        fila = fila_progresion(pid)
        vals = {k: fila[k] for k in STAT_ATTRS}
        if incluir_arma:
            arma = arma_personaje(pid)
            for stat, bono in bonus_arma(arma).items():
                vals[stat] += bono
        return {stat: min(STAT_MAX, valor) for stat, valor in vals.items()}

    def precio_con_carisma(precio_base):
        descuento = min(0.30, max(0.0, (store.carisma - 1) * 0.003))
        return max(1, int(round(precio_base * (1.0 - descuento))))
