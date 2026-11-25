#!/usr/bin/env python3
"""Utilidades para leer partidas guardadas de JH (Braviestale) fuera del juego.

Los archivos .save de Ren'Py 8 (sufijo LT1) son ZIP con:
  screenshot.png, extra_info, json, renpy_version, log, signatures

El estado del store vive en el pickle "log" como una tupla cuyo primer
elemento es un dict con claves "store.<variable>". Aquí se des-serializa
con stubs seguros (nunca se ejecuta código del pickle: toda clase que no
sea un contenedor básico se recibe como objeto opaco) y se reproduce la
validación del progreso portable del juego
(game/python-packages/portable_progress.py).

Uso desde otros scripts:
    from partidas_lib import leer_save, contexto
"""
from __future__ import annotations

import io
import json
import os
import pickle
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]          # jh/
GAME = RAIZ / "game"
SAVES = GAME / "saves"
PROGRESO_JSON = SAVES / "progreso-json"
CATALOGO = GAME / "tools" / "placeholders" / "catalogo.json"
CAMPOS_JSON = GAME / "data" / "progreso_campos_v1.json"
TIPOS_JSON = GAME / "data" / "progreso_tipos_v1.json"
OPCIONES = GAME / "options.rpy"
DONES = ("fuego", "agua", "tierra", "aire", "luz", "sombra")
BLOQUES = ("mañana", "tarde", "noche")
MAX_PARTY = 2
ESNCIALES = (
    "flags", "inventario", "oro", "nivel", "exp_actual", "player_don",
    "player_name", "current_node", "party_activa", "party_reserva",
    "recursos_party", "misiones_activas", "misiones_completadas",
)


# ── Des-serialización segura del pickle de Ren'Py ──────────────────────────

class _StubList(list):
    def __init__(self, *a, **k):
        try:
            if a and not isinstance(a[0], (str, bytes)):
                list.__init__(self, a[0])
        except Exception:
            pass

    def __setstate__(self, _s):
        pass


class _StubDict(dict):
    def __init__(self, *a, **k):
        try:
            if a and isinstance(a[0], dict):
                dict.__init__(self, a[0])
        except Exception:
            pass

    def __setstate__(self, _s):
        pass


class _StubSet(set):
    def __init__(self, *a, **k):
        try:
            if a and not isinstance(a[0], (str, bytes)):
                set.__init__(self, [x for x in a[0]])
        except Exception:
            pass

    def __setstate__(self, _s):
        pass


class _Stub:
    """Objeto opaco: acepta cualquier construcción del pickle."""

    def __init__(self, *a, **k):
        pass

    def __setstate__(self, state):
        if isinstance(state, dict):
            self.__dict__.update(state)


class _StubUnpickler(pickle.Unpickler):
    """Nunca resuelve clases reales: lista/dict/set conocidos, resto opaco."""

    def find_class(self, module, name):
        if module == "copyreg" and name == "_reconstructor":
            return lambda cls, base, state: base.__new__(cls)
        # renpy.error.StackSummary y *List son subclases de list;
        # los Revertable* dictan los contenedores del store.
        if name == "StackSummary" or "List" in name:
            return _StubList
        if "Dict" in name or "Map" in name:
            return _StubDict
        if "Set" in name:
            return _StubSet
        return _Stub


def _limpiar(valor):
    """Convierte contenedores-stub a tipos planos de Python.

    Las tuplas se conservan como tuplas: el esquema del juego distingue
    list de tuple al validar el progreso portable.
    """
    if isinstance(valor, dict):
        return {k: _limpiar(v) for k, v in valor.items()}
    if isinstance(valor, tuple):
        return tuple(_limpiar(v) for v in valor)
    if isinstance(valor, list):
        return [_limpiar(v) for v in valor]
    if isinstance(valor, set):
        return sorted(_limpiar(v) for v in valor)
    if isinstance(valor, _Stub):
        return None
    if isinstance(valor, (str, bool, int, float)) or valor is None:
        return valor
    return None


def leer_save(ruta):
    """Lee un .save LT1. Devuelve (meta, estado) o lanza ValueError.

    estado: dict {variable: valor} del store (sin el prefijo "store.").
    meta: ranura, fechas, versión y datos que el juego estampa en json.
    """
    ruta = Path(ruta)
    import zipfile

    try:
        z = zipfile.ZipFile(ruta)
    except zipfile.BadZipFile as e:
        raise ValueError(f"zip ilegible: {e}") from e
    nombres = set(z.namelist())
    for entrada in ("json", "log", "renpy_version"):
        if entrada not in nombres:
            raise ValueError(f"entrada ausente: {entrada}")

    try:
        j = json.loads(z.read("json"))
    except Exception as e:
        raise ValueError(f"json corrupto: {e}") from e
    try:
        raiz = _StubUnpickler(io.BytesIO(z.read("log"))).load()
        bruto = raiz[0]
        if not isinstance(bruto, dict):
            raise ValueError("raíz del log inesperada")
    except ValueError:
        raise
    except Exception as e:
        raise ValueError(f"pickle ilegible: {type(e).__name__}: {e}") from e

    estado = {}
    for k, v in bruto.items():
        if isinstance(k, str) and k.startswith("store."):
            estado[k[len("store."):]] = _limpiar(v)

    import datetime

    mtime = os.path.getmtime(ruta)
    meta = {
        "ranura": ruta.name[: -len("-LT1.save")] if ruta.name.endswith("-LT1.save") else ruta.stem,
        "archivo": str(ruta),
        "bytes": ruta.stat().st_size,
        "mtime": mtime,
        "fecha": datetime.datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M"),
        "ctime": j.get("_ctime"),
        "runtime_min": round(j.get("_game_runtime", 0) / 60, 1),
        "don": j.get("btm_don"),
        "nodo": j.get("btm_nodo"),
        "contexto_version": j.get("btm_context_version"),
        "renpy": z.read("renpy_version").decode("utf-8", "replace").strip(),
        "extra_info": (z.read("extra_info").decode("utf-8", "replace").strip()
                       if "extra_info" in nombres else ""),
        "tiene_screenshot": "screenshot.png" in nombres,
        "tiene_firmas": "signatures" in nombres,
    }
    return meta, estado


# ── Contexto del juego (nodos, campos, validación) ─────────────────────────

def _literal_dict_desde(texto, nombre):
    """Extrae del fuente .rpy el literal dict asignado a `nombre`.

    Escanea llaves respetando cadenas y comentarios, y luego usa
    ast.literal_eval para quedarse solo con las claves del primer nivel
    (ARQUETIPOS anida "base"/"crece" con claves de estadísticas que no
    son ids de personaje).
    """
    import ast

    m = re.search(r"\b" + nombre + r"\s*=\s*", texto)
    if not m:
        return {}
    i = texto.find("{", m.end())
    if i < 0:
        return {}
    profundidad, j, cita = 0, i, None
    while j < len(texto):
        c = texto[j]
        if cita:
            if c == "\\":
                j += 2
                continue
            if c == cita:
                cita = None
        elif c in "'\"":
            cita = c
        elif c == "#":
            salto = texto.find("\n", j)
            j = salto if salto >= 0 else len(texto)
            continue
        elif c == "{":
            profundidad += 1
        elif c == "}":
            profundidad -= 1
            if profundidad == 0:
                break
        j += 1
    if profundidad != 0:
        return {}
    try:
        literal = ast.literal_eval(texto[i:j + 1])
    except (ValueError, SyntaxError):
        return {}
    return literal if isinstance(literal, dict) else {}


def _extensiones_progreso(game):
    """Campos y tipos que los sistemas nuevos añaden a BTM_PROGRESO_*.

    Varios .rpy (forja de vínculos, epílogos, NPC cotidianos...) amplían
    las tuplas/dicts del progreso portable en un init. El espejo debe
    hacer lo mismo o rechazaría exportaciones legítimas del propio juego.
    """
    campos, tipos = [], {}
    patron_campo = re.compile(
        r"BTM_PROGRESO_CAMPOS\s*=\s*tuple\(\s*BTM_PROGRESO_CAMPOS\s*\)"
        r"\s*\+\s*\(\s*['\"]([a-z0-9_]+)['\"]\s*,?\s*\)")
    patron_tipo = re.compile(
        r"BTM_PROGRESO_TIPOS\s*\[\s*['\"]([a-z0-9_]+)['\"]\s*\]"
        r"\s*=\s*['\"]([a-z]+)['\"]")
    for rpy in sorted(game.glob("*.rpy")):
        try:
            texto = rpy.read_text(encoding="utf-8")
        except OSError:
            continue
        for m in patron_campo.finditer(texto):
            if m.group(1) not in campos:
                campos.append(m.group(1))
        for m in patron_tipo.finditer(texto):
            tipos[m.group(1)] = m.group(2)
    return campos, tipos


class Contexto:
    """Nodos conocidos, campos de progreso y módulo portable del juego."""

    def __init__(self, game_dir=GAME):
        self.game = Path(game_dir)
        cat = json.loads((self.game / "tools/placeholders/catalogo.json").read_text(encoding="utf-8"))
        nodos = set(cat.get("nodos", {}) or {})
        campos = list(json.loads(
            (self.game / "data/progreso_campos_v1.json").read_text(encoding="utf-8")))
        tipos = json.loads(
            (self.game / "data/progreso_tipos_v1.json").read_text(encoding="utf-8"))
        extra_campos, extra_tipos = _extensiones_progreso(self.game)
        for campo in extra_campos:
            if campo not in campos:
                campos.append(campo)
        tipos.update(extra_tipos)
        self.campos = tuple(campos)
        self.tipos = tipos
        # ARQUETIPOS: ids de compañeros jugables (prota queda fuera).
        self.arquetipos = set(_literal_dict_desde(
            (self.game / "08_armas.rpy").read_text(encoding="utf-8"), "ARQUETIPOS"))
        self.version = "0.1.7"
        m = re.search(r'define\s+config\.version\s*=\s*"([^"]+)"', (self.game / "options.rpy").read_text(encoding="utf-8"))
        if m:
            self.version = m.group(1)
        # módulo portable del propio juego (sin dependencias de renpy)
        sys.path.insert(0, str(self.game / "python-packages"))
        import portable_progress
        self.portable = portable_progress
        # los ids de nodo se amplían con los ya recorridos en partidas reales
        self.nodos = nodos

    def ampliar_nodos(self, iterables):
        for it in iterables:
            for n in it or ():
                if isinstance(n, str):
                    self.nodos.add(n)

    def estado_portable(self, estado):
        """Réplica de btm_progreso_capturar: solo campos declarados."""
        return {k: estado[k] for k in self.campos if k in estado}

    def validar(self, estado):
        """Réplica de btm_progreso_validar. Lanza ValueError con detalle."""
        if not isinstance(estado, dict) or any(k not in self.campos for k in estado):
            raise ValueError("El estado contiene campos no admitidos.")
        faltan = [k for k in ESNCIALES if k not in estado]
        if faltan:
            raise ValueError("Faltan datos esenciales: " + ", ".join(faltan))
        tipos = {
            "dict": dict, "list": list, "tuple": tuple, "str": str,
            "int": int, "float": (int, float), "bool": bool,
        }
        for clave, valor in estado.items():
            esperado = self.tipos.get(clave)
            if esperado is None:
                continue
            if esperado in tipos and (not isinstance(valor, tipos[esperado])
                                      or (esperado in ("int", "float") and isinstance(valor, bool))):
                raise ValueError(f"Tipo incorrecto: {clave} (se esperaba {esperado})")
            if esperado == "NoneType" and valor is not None and not isinstance(
                    valor, (str, int, float, list, tuple, dict)):
                raise ValueError(f"Valor incorrecto: {clave}")
        don = estado.get("player_don")
        if don not in DONES:
            raise ValueError(f"El Don no es reconocible: {don!r}")
        if estado["current_node"] not in self.nodos:
            raise ValueError(f"Nodo desconocido: {estado['current_node']!r}")
        if not (1 <= estado["nivel"] <= 100) or estado["oro"] < 0 or estado["exp_actual"] < 0:
            raise ValueError("Progreso numérico fuera de rango.")
        if len(estado["player_name"]) > 100:
            raise ValueError("Nombre demasiado largo.")
        for item, cantidad in estado.get("inventario", {}).items():
            if not isinstance(item, str) or type(cantidad) is not int or cantidad < 0:
                raise ValueError("Inventario inválido.")
        activa = list(estado.get("party_activa", ()))
        reserva = list(estado.get("party_reserva", ()))
        conocidos = self.arquetipos - {"prota"}
        if (len(activa) > MAX_PARTY or len(activa) != len(set(activa))
                or len(reserva) != len(set(reserva))
                or any(p not in conocidos for p in activa + reserva)):
            raise ValueError("Grupo de personajes inválido.")
        # ida y vuelta por el codificador del juego
        self.portable.encode(estado)
        return True

    def documento(self, estado):
        """Construye el documento portable con el formato y firma del juego."""
        return self.portable.make_document(estado, self.version)
