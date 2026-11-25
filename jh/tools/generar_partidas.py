#!/usr/bin/env python3
"""Genera documentos de progreso portable para probar JH sin jugar desde cero.

Un documento `progreso-*.json` es el mismo formato que exporta el juego
(Cargar → Progreso JSON). Al importarlo desde esa pantalla, el juego
reinicia y salta a `campana_loop` / `ciudadela_loop` / `nodo_loop` según
`campana_etapa` y el flag `llegada_ciudadela`.

Cada preset parte de una partida real de `game/saves` como plantilla y
aplica overrides coherentes (día, nodo, nivel, oro, grupo, etapa...).
El resultado se valida con el propio módulo del juego
(game/python-packages/portable_progress.py) y con las reglas de
`btm_progreso_validar` antes de escribirse.

Uso:
    python3 tools/generar_partidas.py --listar
    python3 tools/generar_partidas.py --preset arranque
    python3 tools/generar_partidas.py --preset ciudadela --set dia=12 --set oro=999
    python3 tools/generar_partidas.py --desde 6-1 --set nivel=30 --flag +morwena_derrotada
    python3 tools/generar_partidas.py --preset campana-plena --dry-run

Los archivos se escriben en game/saves/progreso-json/ y aparecen en la
pantalla "Progreso JSON" del juego. No se sobrescribe ningún archivo.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import re
import secrets
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from partidas_lib import (  # noqa: E402
    Contexto, PROGRESO_JSON, SAVES, leer_save,
)

# ── Presets ────────────────────────────────────────────────────────────────
# base: ranura de game/saves usada como plantilla.
# set:  overrides de primer nivel del estado (clave = valor).
# flags: claves de estado["flags"] que se fijan (True/False).
PRESETS = {
    "arranque": {
        "descripcion": "Inicio: día 1, forja, nivel 1, Don fuego, sin grupo.",
        "base": "2-2",
        "set": {
            "dia": 1, "bloque": "mañana", "nivel": 1, "exp_actual": 0, "oro": 200,
            "player_don": "fuego", "player_name": "Kael", "current_node": "forja",
            "party_activa": [], "party_reserva": [], "campana_etapa": "previa",
        },
        "flags": {"llegada_ciudadela": False},
    },
    "aldea": {
        "descripcion": "Aldea temprana: día 5, plaza, nivel 3, Don tierra, Mira y Dorian.",
        "base": "1-1",
        "set": {
            "dia": 5, "bloque": "tarde", "nivel": 3, "oro": 400,
            "player_don": "tierra", "player_name": "Kael", "current_node": "plaza",
            "party_activa": ["mira", "dorian"],
            "party_reserva": ["mira", "dorian"], "campana_etapa": "previa",
        },
        "flags": {"llegada_ciudadela": False},
    },
    "ciudadela": {
        "descripcion": "Ciudadela: día 10, nivel 8, Don luz, Mira y Wren (ciudadela_loop).",
        "base": "3-4",
        "set": {
            "dia": 10, "bloque": "mañana", "nivel": 8, "oro": 800,
            "player_don": "luz", "player_name": "Kael",
            "current_node": "barrio_refugiados",
            "party_activa": ["mira", "wren"], "party_reserva": ["mira", "wren"],
            "campana_etapa": "previa",
        },
        "flags": {"llegada_ciudadela": True},
    },
    "campana-media": {
        "descripcion": "Campaña, Ballenar: día 20, nivel 13, barco operativo.",
        "base": "6-1",
        "set": {
            "dia": 20, "bloque": "mañana", "nivel": 13, "oro": 3000,
            "player_don": "sombra", "player_name": "Kael",
            "current_node": "bal_consejo", "party_activa": ["elyra", "wren"],
            "campana_etapa": "ballenar", "campana_version": 1,
            "barco_estado": {"estado": "operativo", "capitan": "gorrak", "viajes": 2},
        },
        "flags": {
            "llegada_ciudadela": True, "barco_operativo": True,
            "puente_reparado": True, "morwena_derrotada": False,
        },
    },
    "campana-avanzada": {
        "descripcion": "Campaña, curso de Quazelia: día 35, nivel 20, avión habilitado.",
        "base": "6-1",
        "set": {
            "dia": 35, "bloque": "tarde", "nivel": 20, "oro": 20000,
            "player_don": "luz", "player_name": "Kael",
            "current_node": "qaz_hangar", "party_activa": ["mira", "wren"],
            "campana_etapa": "quazelia_curso", "campana_version": 1,
            "barco_estado": {"estado": "operativo", "capitan": "gorrak", "viajes": 5},
            "avion_estado": {"habilitado": True, "kael_piloto": True,
                             "theron_piloto": True},
        },
        "flags": {
            "llegada_ciudadela": True, "barco_operativo": True,
            "morwena_derrotada": True,
        },
    },
    "campana-plena": {
        "descripcion": "Final: día 40, nivel 25, oro 50k, grupo completo, laboratorio final.",
        "base": "6-1",
        "set": {
            "dia": 40, "bloque": "noche", "nivel": 25, "oro": 50000,
            "player_don": "luz", "player_name": "Kael",
            "current_node": "fin_laboratorio", "party_activa": ["mira", "wren"],
            "party_reserva": ["mira", "wren", "dorian", "theron", "elyra", "sable"],
            "campana_etapa": "continente_final", "campana_version": 1,
            "barco_estado": {"estado": "operativo", "capitan": "gorrak", "viajes": 5},
            "avion_estado": {"habilitado": True, "kael_piloto": True,
                             "theron_piloto": True},
            "final_estado": {"fase": 0, "terminado": False},
        },
        "flags": {
            "llegada_ciudadela": True, "barco_operativo": True,
            "morwena_derrotada": True, "ysolda_secuestrada": True,
        },
    },
}


# ── Construcción del estado ────────────────────────────────────────────────

def cargar_base(ctx, ranura):
    """Carga la plantilla: una ranura de game/saves o una ruta .save."""
    candidato = Path(ranura)
    ruta = candidato if candidato.suffix == ".save" else SAVES / f"{ranura}-LT1.save"
    if not ruta.is_file():
        raise SystemExit(f"No existe la partida base: {ruta}")
    meta, estado = leer_save(ruta)
    return meta, estado


def interpretar_valor(texto):
    """JSON si es válido; si no, cadena tal cual (p. ej. player_don=luz)."""
    try:
        return json.loads(texto)
    except (ValueError, TypeError):
        return texto


def aplicar_set(estado, asignaciones):
    aplicadas = []
    for asignacion in asignaciones:
        if "=" not in asignacion:
            raise SystemExit(f"--set espera clave=valor, recibido: {asignacion!r}")
        clave, valor = asignacion.split("=", 1)
        clave = clave.strip()
        if not clave:
            raise SystemExit(f"--set sin clave: {asignacion!r}")
        estado[clave] = interpretar_valor(valor)
        aplicadas.append(clave)
    return aplicadas


def aplicar_flag(estado, ordenes):
    flags = estado.get("flags")
    if not isinstance(flags, dict):
        flags = {}
        estado["flags"] = flags
    aplicadas = []
    for orden in ordenes:
        orden = orden.strip()
        if not orden:
            continue
        minus = orden.lower()
        if minus.startswith("off:"):
            nombre, valor = orden[4:], False
        elif minus.startswith("on:"):
            nombre, valor = orden[3:], True
        elif orden[0] in "+-":
            nombre, valor = orden[1:], orden[0] == "+"
        else:
            nombre, valor = orden, True
        if not re.fullmatch(r"[A-Za-z0-9_]+", nombre):
            raise SystemExit(f"Flag inválido: {orden!r}")
        flags[nombre] = valor
        aplicadas.append((nombre, valor))
    return aplicadas


def resumen(estado):
    return (
        f"día {estado.get('dia')} · {estado.get('bloque')} · "
        f"{estado.get('current_node')} · nivel {estado.get('nivel')} · "
        f"oro {estado.get('oro')} · Don {estado.get('player_don')} · "
        f"grupo {','.join(estado.get('party_activa') or []) or '-'} · "
        f"etapa {estado.get('campana_etapa')} · "
        f"flags {len(estado.get('flags') or {})}"
    )


def nombre_archivo(etiqueta):
    slug = re.sub(r"[^a-z0-9]+", "-", etiqueta.lower()).strip("-") or "partida"
    sello = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    return f"progreso-generado-{slug}-{sello}-{secrets.token_hex(3)}.json"


def escribir(directorio, etiqueta, documento):
    directorio.mkdir(parents=True, exist_ok=True)
    for _ in range(5):
        ruta = directorio / nombre_archivo(etiqueta)
        try:
            with ruta.open("x", encoding="utf-8") as fp:
                fp.write(json.dumps(documento, ensure_ascii=False, indent=2,
                                    allow_nan=False))
                fp.flush()
            return ruta
        except FileExistsError:
            continue
    raise SystemExit("No se pudo crear un nombre de archivo libre.")


# ── CLI ────────────────────────────────────────────────────────────────────

def listar():
    print("Presets disponibles (plantilla + overrides):\n")
    for nombre, p in PRESETS.items():
        print(f"  {nombre:<18} base {p['base']:<4} {p['descripcion']}")
    print("\nEjemplos:")
    print("  python3 tools/generar_partidas.py --preset ciudadela")
    print("  python3 tools/generar_partidas.py --desde 6-1 --set nivel=30")
    print("  python3 tools/generar_partidas.py --preset campana-plena --dry-run")


def main():
    ap = argparse.ArgumentParser(
        description="Genera documentos de progreso portable para probar JH.")
    grupo = ap.add_mutually_exclusive_group()
    grupo.add_argument("--preset", choices=sorted(PRESETS),
                       help="preset con plantilla y overrides")
    grupo.add_argument("--desde", metavar="RANURA|RUTA",
                       help="partida base arbitraria (p. ej. 6-1 o ruta .save)")
    ap.add_argument("--set", action="append", default=[], metavar="CLAVE=VALOR",
                    help="override de primer nivel (repetible; JSON o texto)")
    ap.add_argument("--flag", action="append", default=[], metavar="[+-]NOMBRE|on:N|off:N",
                    help="fija una flag en True (+) o False (off:) (repetible)")
    ap.add_argument("--nombre", help="etiqueta del archivo generado")
    ap.add_argument("--salida", type=Path, default=PROGRESO_JSON,
                    help=f"carpeta destino (por defecto {PROGRESO_JSON})")
    ap.add_argument("--dry-run", action="store_true",
                    help="valida y muestra el resumen sin escribir")
    ap.add_argument("--listar", action="store_true", help="muestra los presets")
    args = ap.parse_args()

    if args.listar:
        listar()
        return
    if not args.preset and not args.desde:
        ap.error("indica --preset, --desde o --listar")

    ctx = Contexto()
    preset = PRESETS.get(args.preset) if args.preset else None
    base = preset["base"] if preset else args.desde
    etiqueta = args.nombre or args.preset or f"desde-{Path(base).stem}"

    meta, estado = cargar_base(ctx, base)
    print(f"Plantilla: {meta['ranura']} ({meta['fecha']}) · {resumen(estado)}")

    if preset:
        for clave, valor in preset["set"].items():
            estado[clave] = valor
        aplicar_flag(estado, [("+" if v else "-") + k
                              for k, v in preset["flags"].items()])
    aplicadas = aplicar_set(estado, args.set)
    flags = aplicar_flag(estado, args.flag)
    if aplicadas:
        print("Overrides --set:", ", ".join(aplicadas))
    if flags:
        print("Flags --flag:", ", ".join(f"{k}={v}" for k, v in flags))

    # Solo campos declarados: el resto son variables internas del store.
    portable = ctx.estado_portable(estado)
    try:
        ctx.validar(portable)
    except ValueError as e:
        raise SystemExit(f"Estado inválido: {e}")
    documento = ctx.documento(portable)
    texto = json.dumps(documento, ensure_ascii=False, indent=2, allow_nan=False)
    huella = hashlib.sha256(texto.encode("utf-8")).hexdigest()[:12]

    print(f"Resultado: {resumen(portable)}")
    print(f"Campos portables: {len(portable)} · validación OK · sha256 {huella}")
    if args.dry_run:
        print(f"[dry-run] {len(texto.encode('utf-8'))} bytes, no se escribió nada.")
        return

    ruta = escribir(args.salida, etiqueta, documento)
    print(f"Archivo: {ruta}")
    print(f"Tamaño: {ruta.stat().st_size} bytes")
    print("Importa desde el juego: Cargar → Progreso JSON → elige el archivo.")


if __name__ == "__main__":
    main()
