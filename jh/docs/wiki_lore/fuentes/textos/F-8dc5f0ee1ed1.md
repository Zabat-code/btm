# Fuente F-8dc5f0ee1ed1

[Registro de fuentes](../README.md)

**Clasificación:** JH: documentado, no ratificado automáticamente.

**Ruta principal:** `/home/gerardo/Desktop/btm/jh/game/19_progresion.rpy`

**SHA-256 del contenido original:** `8dc5f0ee1ed15b5568e4af0cc3f42e9825b2d8d37ab43d1401c64e8a7f216457`

**Copias idénticas localizadas:**

- `/home/gerardo/Desktop/btm/jh/game/19_progresion.rpy`
- `/home/gerardo/Desktop/btm/backups/correcciones-20261001-021754/19_progresion.rpy`
- `/home/gerardo/Desktop/btm/backups/arreglos-20261003-035142/19_progresion.rpy`
- `/home/gerardo/Desktop/btm/backups/playtest-20261006-1745/19_progresion.rpy`
- `/home/gerardo/Desktop/btm/backups/ajustes-sin-imagenes-20261003/game/19_progresion.rpy`
- `/home/gerardo/Desktop/btm/backups/pendientes-completos-20261003/game/19_progresion.rpy`
- `/home/gerardo/Desktop/btm/backups/vieja.___/game/19_progresion.rpy`
- `/media/gerardo/LINUX MINT2/btm/vieja.___/game/19_progresion.rpy`
- `/media/gerardo/LINUX MINT2/btm/jh/game/19_progresion.rpy`
- `/media/gerardo/LINUX MINT2/btm/backups/correcciones-20261001-021754/19_progresion.rpy`

## Texto conservado

```text
# renpy
# BRAVIESTALE — progresión de personajes, maestría y definitivas

init python:
    HITOS_FUERTES = [15, 25, 36, 44]
    HITOS_SECUNDARIOS = [10, 20, 30, 40, 50, 56, 60]

    PASIVAS_NIVEL = {
        "dorian": {
            10:"Guardia firme", 15:"Corte disciplinado", 20:"Temple",
            25:"Contraataque", 30:"Muro humano", 36:"Postura de acero",
            40:"Voluntad del caballero", 44:"Filo sereno", 50:"Protector nato",
            56:"Último bastión", 60:"Juramento mayor",
        },
        "mira": {
            10:"Afinidad acuática", 15:"Curación eficiente", 20:"Mente clara",
            25:"Frío preciso", 30:"Reserva de maná", 36:"Marea restauradora",
            40:"Canalización", 44:"Dominio de hielo", 50:"Sanadora de campo",
            56:"Maná sereno", 60:"Maestría del agua",
        },
        "wren": {
            10:"Primeros auxilios", 15:"Oración breve", 20:"MP eficiente",
            25:"Purificación mejorada", 30:"Regeneración experta", 36:"Luz protectora",
            40:"Curación profunda", 44:"Milagro menor", 50:"Santuario",
            56:"Fe inquebrantable", 60:"Devoción",
        },
        "elyra": {
            10:"Ojo de cazadora", 15:"+5% suerte", 20:"Marca precisa",
            25:"Debuff prolongado", 30:"Botín fino", 36:"Sabotaje experto",
            40:"Crítico técnico", 44:"Viento oportuno", 50:"Cazadora veterana",
            56:"Lectura de patrones", 60:"Maestría del sabotaje",
        },
        "sable": {
            10:"Instinto callejero", 15:"+5% oro", 20:"Paso ligero",
            25:"Crítico feroz", 30:"Evasión ninja", 36:"Golpe nervioso",
            40:"Adrenalina", 44:"Cadena de críticos", 50:"Puño letal",
            56:"Reflejo perfecto", 60:"Maestría marcial",
        },
        "theron": {
            10:"Analizar II", 15:"Condensador", 20:"MP técnico",
            25:"Cañón calibrado", 30:"Sobrecarga segura", 36:"Ignición controlada",
            40:"Matriz de cálculo", 44:"Éter estable", 50:"Ingeniero de combate",
            56:"Núcleo de Quazelia", 60:"Maestría arcano-técnica",
        },
        "prota": {
            10:"Adaptación", 15:"Técnica del Don", 20:"Disciplina",
            25:"Don refinado", 30:"Resistencia", 36:"Canalización",
            40:"Voluntad", 44:"Dominio", 50:"Resonancia", 56:"Trascendencia",
            60:"Maestría personal",
        },
    }

    def rango_maestria(nivel_actual=None):
        n = store.nivel if nivel_actual is None else nivel_actual
        return max(0, n // 2)

    def maestria_de(pid):
        return rango_maestria()

    def bonus_pasivo(pid, clave):
        """Bonos pequeños y acumulativos; mantienen diferencias sutiles."""
        r = maestria_de(pid)
        if pid == "elyra" and clave == "suerte_pct":
            return 0.05 if store.nivel >= 15 else 0.0
        if pid == "sable" and clave == "oro_pct":
            return 0.05 if store.nivel >= 15 else 0.0
        if pid == "sable" and clave == "evasion_pct":
            return min(.18, r * .003)
        if pid == "dorian" and clave == "def_pct":
            return min(.15, r * .0025)
        if pid == "mira" and clave == "cura_pct":
            return min(.12, r * .002)
        if pid == "wren" and clave == "cura_pct":
            return min(.22, r * .0035)
        if pid == "theron" and clave == "magia_pct":
            return min(.18, r * .003)
        if pid == "elyra" and clave == "debuff_pct":
            return min(.18, r * .003)
        return 0.0

    def habilidad_hito(pid, nivel_actual=None):
        n = store.nivel if nivel_actual is None else nivel_actual
        tabla = PASIVAS_NIVEL.get(pid, {})
        return tabla.get(n)

    def revisar_desbloqueos_nivel(nuevo_nivel):
        mensajes = []
        if nuevo_nivel % 2 == 0:
            mensajes.append("Maestría del grupo aumentó.")
        for pid in ["prota","dorian","mira","wren","elyra","sable","theron"]:
            nombre = habilidad_hito(pid, nuevo_nivel)
            if nombre:
                mensajes.append("%s: %s" % (pid.capitalize(), nombre))
        return mensajes

    def actualizar_definitivas():
        desbloqueadas = set(store.definitivas_desbloqueadas)

        if store.flags.get("arco_wren_completado", False) and store.flags.get("ralf_vivo", False):
            desbloqueadas.add("fenix")
        if store.flags.get("mira_madre_curada", False):
            desbloqueadas.add("manantial_helado")
        if store.flags.get("arco_elyra_completado", False):
            desbloqueadas.add("viento_purificador")
        if store.flags.get("theron_quazelia", False):
            desbloqueadas.add("canion_quazeliano")
        if store.flags.get("arco_sable_completado", False):
            desbloqueadas.add("warcry")
        if store.flags.get("arco_dorian_completado", False):
            desbloqueadas.add("juramento_aldenbrock")
        if store.flags.get("prueba_don_completada", False):
            desbloqueadas.add("definitiva_prota")

        store.definitivas_desbloqueadas = sorted(desbloqueadas)
        return store.definitivas_desbloqueadas

    def definitiva_disponible(pid):
        actualizar_definitivas()
        mapa = {
            "wren":"fenix", "mira":"manantial_helado", "elyra":"viento_purificador",
            "theron":"canion_quazeliano", "sable":"warcry",
            "dorian":"juramento_aldenbrock", "prota":"definitiva_prota",
        }
        return mapa.get(pid) in store.definitivas_desbloqueadas

```
