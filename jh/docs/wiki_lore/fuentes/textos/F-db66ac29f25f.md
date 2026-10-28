# Fuente F-db66ac29f25f

[Registro de fuentes](../README.md)

**Clasificación:** JH: documentado, no ratificado automáticamente.

**Ruta principal:** `/home/gerardo/Desktop/btm/jh/game/12_diario.rpy`

**SHA-256 del contenido original:** `db66ac29f25fb4ffc464c503cb8eb8a5238a473bbb4558c07d9a4480976b9a98`

**Copias idénticas localizadas:**

- `/home/gerardo/Desktop/btm/jh/game/12_diario.rpy`
- `/home/gerardo/Desktop/btm/backups/playtest-20261006-1745/12_diario.rpy`

## Texto conservado

```text
# renpy
# ════════════════════════════════════════════════════════════════
#  BRAVIESTALE — 12_diario.rpy
#  Diario del jugador: objetivo principal, misiones y registro
# ════════════════════════════════════════════════════════════════

init python:
    def asegurar_estado_progreso():
        """Compatibilidad de partidas y refresco central de los sistemas de progreso."""
        if not isinstance(store.DIARIO_EVENTOS, list):
            store.DIARIO_EVENTOS = list(store.DIARIO_EVENTOS or [])
        if not isinstance(store.diario_misiones_secundarias, dict):
            store.diario_misiones_secundarias = {}
        if not isinstance(store.inventario, dict):
            store.inventario = {}
        if not isinstance(store.party_activa, list):
            store.party_activa = list(store.party_activa or [])
        if not isinstance(store.party_reserva, list):
            store.party_reserva = list(store.party_reserva or [])
        # Los guardados antiguos no conocían este registro y pueden omitirlo.
        for pid in ("dorian", "mira", "theron", "wren", "elyra", "sable"):
            reclutado = bool(store.flags.get(pid + "_reclutado", False) or store.flags.get(pid + "_reclutada", False))
            if reclutado and pid not in store.party_activa and pid not in store.party_reserva:
                store.party_reserva.append(pid)

    def registrar_recompensa(titulo, oro=0, objetos=None, experiencia=0, diario=None):
        """Entrega recompensas de forma visible y consistente."""
        asegurar_estado_progreso()
        objetos = objetos or {}
        oro = int(oro or 0)
        experiencia = int(experiencia or 0)
        entregados = []
        if oro:
            store.oro = max(0, int(store.oro) + oro)
        for item, cantidad in objetos.items():
            if "agregar_item_limitado" in globals():
                real = agregar_item_limitado(item, cantidad)
            else:
                anterior = store.inventario.get(item, 0)
                store.inventario[item] = min(10, anterior + int(cantidad))
                real = store.inventario[item] - anterior
            if real:
                entregados.append("%s x%d" % (nombre_item_visible(item) if "nombre_item_visible" in globals() else item, real))
        _nivel_anterior = store.nivel
        if experiencia:
            ganar_exp(experiencia)
        partes = []
        if oro: partes.append("%d oro" % oro)
        if entregados: partes.append(", ".join(entregados))
        if experiencia: partes.append("%d EXP" % experiencia)
        if store.nivel > _nivel_anterior: partes.append("¡Subiste al nivel %d!" % store.nivel)
        if diario:
            agregar_diario(diario)
        if partes:
            renpy.notify("%s: %s" % (titulo, " · ".join(partes)))
        else:
            renpy.notify(titulo)
        renpy.restart_interaction()
        return partes

    def agregar_diario(evento):
        """Añade una entrada al registro del diario.

        Acepta texto plano o un dict {"texto": ..., "tipo": ...}. Las entradas
        repetidas se ignoran para no llenar el registro de la misma línea.
        """
        asegurar_estado_progreso()
        if not evento:
            return
        if isinstance(evento, dict):
            texto = str(evento.get("texto", "") or "").strip()
            tipo = str(evento.get("tipo", "") or "").strip()
        else:
            texto = str(evento).strip()
            tipo = ""
        if not texto:
            return
        for previo in DIARIO_EVENTOS:
            _txt = previo.get("texto", "") if isinstance(previo, dict) else str(previo)
            if _txt == texto:
                return
        DIARIO_EVENTOS.append({"texto": texto, "tipo": tipo})
        # El registro silencioso conserva el aviso de recompensa o misión.
        renpy.restart_interaction()

    def texto_diario(entrada):
        """Normaliza una entrada del registro (vieja en texto o nueva en dict)."""
        if isinstance(entrada, dict):
            return str(entrada.get("texto", "") or "")
        return str(entrada)

    def fijar_objetivo_principal(titulo, prosa, objetivo, completado=False, destinos=None):
        store.diario_objetivo_principal = {
            "titulo": titulo,
            "prosa": prosa,
            "objetivo": objetivo,
            "completado": completado,
            "destinos": list(destinos or []),
        }
        renpy.notify("Objetivo principal actualizado")
        renpy.restart_interaction()

    def completar_objetivo_principal(cierre=None):
        objetivo = dict(store.diario_objetivo_principal or {})
        objetivo["completado"] = True
        objetivo["objetivo"] = "Completado"
        if cierre:
            objetivo["prosa"] = cierre
        store.diario_objetivo_principal = objetivo
        renpy.notify("Objetivo principal completado")
        renpy.restart_interaction()

    def iniciar_mision(mid, titulo, prosa, objetivo, progreso=None):
        asegurar_estado_progreso()
        store.diario_misiones_secundarias[mid] = {
            "titulo": titulo,
            "prosa": prosa,
            "objetivo": objetivo,
            "progreso": progreso,
            "estado": "activa",
        }
        agregar_diario("Misión: " + titulo)
        renpy.notify("Nueva misión: " + titulo)
        renpy.restart_interaction()

    def actualizar_mision(mid, prosa=None, objetivo=None, progreso=None):
        m = store.diario_misiones_secundarias.get(mid)
        if not m:
            return
        if prosa is not None:
            m["prosa"] = prosa
        if objetivo is not None:
            m["objetivo"] = objetivo
        if progreso is not None:
            m["progreso"] = progreso
        renpy.notify("Misión actualizada: " + m["titulo"])
        renpy.restart_interaction()

    def completar_mision(mid, cierre=None):
        """Cierra la misión y la deja consultable en el historial del diario."""
        asegurar_estado_progreso()
        m = store.diario_misiones_secundarias.get(mid)
        if not m:
            return
        m["estado"] = "completada"
        if cierre:
            m["prosa"] = cierre
        m["objetivo"] = "Completada"
        m["progreso"] = None
        if mid not in store.misiones_completadas:
            store.misiones_completadas.append(mid)
        agregar_diario("Completada: " + m["titulo"])
        renpy.notify("Misión completada: " + m["titulo"])
        renpy.restart_interaction()

    def cancelar_otras_pruebas_don(excepto=None):
        # Solo cierra la RECOMPENSA de los otros Dones. No toca misiones civiles,
        # favores, encargos, cacerías, reclutamientos ni contenido de Aldenbrock.
        for mid, m in store.diario_misiones_secundarias.items():
            if mid.startswith("don_") and mid != excepto and m.get("estado") == "activa":
                m["estado"] = "cerrada"
                m["objetivo"] = "Ruta cerrada: ya elegiste otro Don."

```
