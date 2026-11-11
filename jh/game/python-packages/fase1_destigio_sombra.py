"""
fase1_destigio_sombra.py — Fase 1: Destigio humano con magia Sombra (B04).

Reglas del contrato B03:
  * Escenario: destigio humano, zona habitual de enemigos.
  * Solo magia Sombra (ráfagas, rayos, ondas oscuras).
  * Venas y grietas negras aparecen al acumular energía.
  * Sin ataque físico de reserva en esta fase.
"""

from __future__ import annotations

# Rectas de trabajo de la fase.
RUTA_ESCENARIO = "bg_continente_olvidado"  # real ordinary FINAL encounter BG
MAS_A_BASE = "Destigio"

# Tablero de rayos: cada elemento es (turno, intensidad).
# Se usa como indicador de visualización; el daño real se aplica en
# el motor de combate (09_combate.rpy).
RACHAS_SOMBRA = ["rayo_normal", "onda_oscura", "rayo_pulsado", "onda_oscura", "rayo_pulsado"]

# Umbral de acumulación de energía para que aparezcan venas/grietas.
LIMITE_VENAS = 6


def es_magia_sombra(magia_id: str) -> bool:
    """Devuelve True si la magia es Sombra (deben usarse solo estas)."""
    # Old helper aliases remain for compatibility; selector uses only PHASE_ACTIONS.
    return magia_id in {"sombra_rachas", "rayos_sombra", "onda_oscura", "rafaga_sombra", "rayo_sombra", "onda_sombra"}


def calcular_intensidad_onda_oscura(turno: int) -> int:
    """Intensidad de la onda oscura. La energía oscura aumenta con el tiempo."""
    return (turno % 4) + 1


def aplicar_venas_gruas(actor, estado_energia: int) -> dict:
    """Registra la aparición de venas/grietas negras si hay suficiente energia.

    Devuelve un diccionario de indicación visual. No genera daño.
    """
    resultado = {
        "visible": estado_energia >= LIMITE_VENAS,
        "tipo": "venas_grietas_negras" if estado_energia >= LIMITE_VENAS else "sin_mostrar",
        "paleta": ["#0a0a1a", "#1a1a3a", "#3a2a5a"],  # grises oscuros
        "descripcion": "Venias y grietas negras al acumular energía.",
    }
    if resultado["visible"]:
        resultado["mensaje"] = "Las venias negras aparecen. El suelo tiembla."
    return resultado


def simular_racha(accion: str, turno: int) -> dict:
    """Simula un ataque de Sombra. Intención del diseño: no daño real,
    solo la recepción correcta."""
    return {
        "tipo": "racha_sombra",
        "accion": accion,
        "turno": turno,
        "intensidad": calcular_intensidad_onda_oscura(turno),
        "rayas": RACHAS_SOMBRA[: turno % len(RACHAS_SOMBRA)],
        "es_onda_oscura": accion == "onda_oscura",
        "mensaje": "Ráfaga/rayo/onda oscura de Sombra impacta.",
    }
