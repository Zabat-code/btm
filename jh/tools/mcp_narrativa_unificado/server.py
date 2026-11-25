#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MCP unificado de narrativa para Braviestale/JH.

Une en un solo servidor MCP por stdio dos servidores que ya existían:

  * mcp_narrativa_renpy/server.py  -> análisis estático del código Ren'Py
                                      (labels, saltos, sprites, banderas, combate)
  * hermes-story/scripts/story_mcp.py -> lore/canon en SQLite
                                      (fichas, wiki, contexto de escena, auditoría)

No reimplementa nada: carga ambos módulos y reenvía cada llamada a su dueño.
Si uno de los dos no se puede cargar, el servidor sigue sirviendo el otro y
lo informa en las instrucciones y en el error de las herramientas afectadas.

Uso: lo arranca OpenCode como servidor MCP local (ver registro en
~/.config/opencode/opencode.jsonc).

Prueba manual:

    echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | python3 server.py

Comprobar qué se cargó, sin hablar JSON-RPC:

    python3 server.py --check

Variables de entorno:
    RENPY_PROJECT      proyecto Ren'Py por defecto (por defecto: la raíz jh)
    RENPY_MCP_SERVER   ruta a server.py de renpy (por defecto: hermana ../mcp_narrativa_renpy)
    HERMES_MCP_SERVER  ruta a story_mcp.py (por defecto: la ruta conocida de hermes-story)
    STORY_DB           SQLite de lore (la calcula story_mcp.py si no se define)
"""
from __future__ import annotations

import importlib.util
import json
import os
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ_PROYECTO = AQUI.parents[1]  # .../jh  (este archivo vive en jh/tools/mcp_narrativa_unificado)

RENPY_SERVER = os.environ.get(
    "RENPY_MCP_SERVER",
    str(AQUI.parent / "mcp_narrativa_renpy" / "server.py"),
)
HERMES_SERVER = os.environ.get(
    "HERMES_MCP_SERVER",
    "/media/gerardo/1C02208A02206ACA2/Braviestale/05-herramientas/hermes-story/scripts/story_mcp.py",
)

SERVER_NAME = "narrativa-jh"
SERVER_VERSION = "1.0.0"
PROTOCOL_VERSION = "2025-06-18"

# Prefijo para resolver choques de nombre entre los dos backends.
PREFIJO_CHOQUE = "lore_"


# ─────────────────────────────────────────────────────────────────────────────
# Carga de los backends
# ─────────────────────────────────────────────────────────────────────────────


def _cargar_modulo(nombre: str, ruta: str):
    """Carga un archivo .py con un nombre único, sin tocar el de los demás."""
    if not Path(ruta).is_file():
        raise FileNotFoundError("no existe el servidor %s" % ruta)
    spec = importlib.util.spec_from_file_location(nombre, ruta)
    if spec is None or spec.loader is None:
        raise ImportError("no se pudo preparar %s" % ruta)
    modulo = importlib.util.module_from_spec(spec)
    sys.modules[nombre] = modulo
    spec.loader.exec_module(modulo)
    return modulo


def _columnas(modulo):
    """Normaliza la tabla HERRAMIENTAS de cada backend a (nombre, desc, schema, fn)."""
    for entrada in getattr(modulo, "HERRAMIENTAS", []):
        if len(entrada) == 4:
            nombre, desc, schema, fn = entrada
        elif len(entrada) == 5:  # por si algún backend añade una columna
            nombre, desc, schema, _extra, fn = entrada
        else:
            raise ValueError("HERRAMIENTAS con forma inesperada en %s" % modulo.__name__)
        yield nombre, desc, schema, fn


class Backend:
    def __init__(self, etiqueta: str, modulo, invoca):
        self.etiqueta = etiqueta
        self.modulo = modulo
        self.invoca = invoca
        self.herramientas = {}
        self.error = None

    def cargar_herramientas(self):
        for nombre, desc, schema, fn in _columnas(self.modulo):
            self.herramientas[nombre] = (desc, schema, fn)


def _invoca_renpy(modulo, fn, args):
    args = dict(args or {})
    raiz = args.pop("ruta", None) or getattr(modulo, "DEFAULT_PROJECT", str(RAIZ_PROYECTO))
    return fn(raiz, args)


def _invoca_hermes(_modulo, fn, args):
    return fn(dict(args or {}))


def _cargar_backends():
    """Devuelve (backends_cargados, errores). Nunca lanza."""
    os.environ.setdefault("RENPY_PROJECT", str(RAIZ_PROYECTO))

    backends = []
    errores = []

    try:
        renpy = _cargar_modulo("_unificado_renpy", RENPY_SERVER)
        b = Backend("renpy", renpy, _invoca_renpy)
        b.cargar_herramientas()
        backends.append(b)
    except Exception as exc:  # noqa: BLE001
        errores.append("renpy-narrativa: %s" % exc)

    try:
        hermes = _cargar_modulo("_unificado_hermes", HERMES_SERVER)
        b = Backend("hermes", hermes, _invoca_hermes)
        b.cargar_herramientas()
        backends.append(b)
    except Exception as exc:  # noqa: BLE001
        errores.append("hermes-story: %s" % exc)

    return backends, errores


def construir_catalogo(backends):
    """Fusiona las herramientas; resuelve choques de nombre con un prefijo."""
    catalogo = {}
    for backend in backends:
        for nombre, (desc, schema, fn) in backend.herramientas.items():
            final = nombre
            if final in catalogo:
                final = PREFIJO_CHOQUE + nombre
                if final in catalogo:
                    sys.stderr.write(
                        "aviso: se omite la herramienta duplicada %s de %s\n" % (nombre, backend.etiqueta)
                    )
                    continue
                sys.stderr.write(
                    "aviso: %s (%s) expuesta como %s por choque de nombre\n"
                    % (nombre, backend.etiqueta, final)
                )
            catalogo[final] = (backend, desc, schema, fn)
    return catalogo


def _instrucciones(backends, errores):
    partes = []
    if any(b.etiqueta == "renpy" for b in backends):
        partes.append(
            "Revisión narrativa e integridad de proyectos Ren'Py (JH/Braviestale), solo lectura. "
            "Usa `propuestas_mejora` para narrativa y `auditar_todo` para sprites, banderas y combate."
        )
    if any(b.etiqueta == "hermes" for b in backends):
        partes.append(
            "Lore y canon de Braviestale/JH. Consulta `canon` y `pendientes` antes de afirmar nada "
            "como establecido. Usa `contexto_escena` para escribir y `auditar_texto` para revisar "
            "borradores. Solo `recargar` escribe, y solo reindexa la wiki."
        )
    for error in errores:
        partes.append("Backend no disponible: %s" % error)
    return " ".join(partes)


# ─────────────────────────────────────────────────────────────────────────────
# Servidor JSON-RPC (MCP por stdio)
# ─────────────────────────────────────────────────────────────────────────────


def _resp(id_, result):
    return {"jsonrpc": "2.0", "id": id_, "result": result}


def _err(id_, code, message):
    return {"jsonrpc": "2.0", "id": id_, "error": {"code": code, "message": message}}


class Servidor:
    def __init__(self):
        self.backends, self.errores = _cargar_backends()
        self.catalogo = construir_catalogo(self.backends)

    def tools_list(self):
        return {"tools": [
            {
                "name": nombre,
                "description": desc,
                "inputSchema": {"type": "object", "properties": schema, "additionalProperties": False},
            }
            for nombre, (_b, desc, schema, _fn) in self.catalogo.items()
        ]}

    def recursos(self):
        lista = []
        if any(b.etiqueta == "renpy" for b in self.backends):
            lista.append({
                "uri": "renpy://resumen", "name": "Resumen del proyecto",
                "description": "Conteo general del proyecto Ren'Py.", "mimeType": "application/json",
            })
        if any(b.etiqueta == "hermes" for b in self.backends):
            lista.append({
                "uri": "story://resumen", "name": "Resumen de la base",
                "description": "Conteo de archivos, personajes, canon y pendientes.", "mimeType": "application/json",
            })
        return {"resources": lista}

    def leer_recurso(self, uri, id_):
        backend = next((b for b in self.backends if b.etiqueta == "renpy"), None)
        hermes = next((b for b in self.backends if b.etiqueta == "hermes"), None)
        if uri == "renpy://resumen" and backend is not None:
            datos = backend.modulo.t_resumen(backend.modulo.DEFAULT_PROJECT, {})
        elif uri == "story://resumen" and hermes is not None:
            datos = hermes.modulo.t_resumen_base({})
        else:
            return _err(id_, -32602, "Recurso desconocido: %s" % uri)
        return _resp(id_, {"contents": [{
            "uri": uri, "mimeType": "application/json",
            "text": json.dumps(datos, ensure_ascii=False, indent=2),
        }]})

    def llamar(self, nombre, args, id_):
        entrada = self.catalogo.get(nombre)
        if entrada is None:
            return _err(id_, -32602, "Herramienta desconocida: %s" % nombre)
        backend, _desc, _schema, fn = entrada
        try:
            resultado = backend.invoca(backend.modulo, fn, args)
        except Exception as exc:  # noqa: BLE001
            return _resp(id_, {"content": [{"type": "text", "text": "Error: %s" % exc}], "isError": True})
        return _resp(id_, {"content": [{
            "type": "text", "text": json.dumps(resultado, ensure_ascii=False, indent=2),
        }]})

    def manejar(self, msg):
        metodo = msg.get("method")
        id_ = msg.get("id")
        params = msg.get("params") or {}

        if metodo == "initialize":
            return _resp(id_, {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}, "resources": {"listChanged": False}},
                "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
                "instructions": _instrucciones(self.backends, self.errores),
            })
        if metodo in ("notifications/initialized", "initialized"):
            return None
        if metodo == "ping":
            return _resp(id_, {})
        if metodo == "tools/list":
            return _resp(id_, self.tools_list())
        if metodo == "resources/list":
            return _resp(id_, self.recursos())
        if metodo == "resources/read":
            return self.leer_recurso(params.get("uri", ""), id_)
        if metodo == "tools/call":
            return self.llamar(params.get("name"), params.get("arguments") or {}, id_)
        if id_ is None:
            return None
        return _err(id_, -32601, "Método no soportado: %s" % metodo)


def main():
    servidor = Servidor()
    for error in servidor.errores:
        sys.stderr.write("backend no disponible: %s\n" % error)
    for linea in sys.stdin:
        linea = linea.strip()
        if not linea:
            continue
        try:
            msg = json.loads(linea)
        except json.JSONDecodeError:
            continue
        respuesta = servidor.manejar(msg)
        if respuesta is not None:
            sys.stdout.write(json.dumps(respuesta, ensure_ascii=False) + "\n")
            sys.stdout.flush()


def check():
    """Informe legible de qué backends y herramientas se cargaron."""
    servidor = Servidor()
    print("servidor: %s %s" % (SERVER_NAME, SERVER_VERSION))
    print("proyecto Ren'Py: %s" % os.environ.get("RENPY_PROJECT"))
    print("renpy backend:  %s" % RENPY_SERVER)
    print("hermes backend: %s" % HERMES_SERVER)
    for error in servidor.errores:
        print("ERROR %s" % error)
    for nombre, (backend, desc, _schema, _fn) in servidor.catalogo.items():
        print("%-28s [%-6s] %s" % (nombre, backend.etiqueta, (desc or "").split("\n")[0][:80]))
    print("total: %d herramientas" % len(servidor.catalogo))
    return 0 if not servidor.errores else 1


if __name__ == "__main__":
    if "--check" in sys.argv[1:]:
        sys.exit(check())
    main()
