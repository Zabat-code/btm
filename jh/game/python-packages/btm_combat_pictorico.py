"""Small, reversible presentation helpers for BTM combat.

This module deliberately does not calculate damage, mutate states, or choose
turns.  It only maps already-real combat elements/states to restrained visual
feedback that can be disabled by the existing instant-animation preference.
"""

ELEMENT_COLORS = {
    "fuego": "#d97a56",
    "agua": "#6ea8c7",
    "tierra": "#b18a58",
    "aire": "#8db9aa",
    "luz": "#e8cc72",
    "sombra": "#8c73a8",
    "fisico": "#d2b58c",
    "impacto": "#d2b58c",
    "cura": "#9ccf9a",
    "apoyo": "#9ccf9a",
    "neutro": "#d2b58c",
}

POSITIVE_STATES = frozenset((
    "prisa", "fuerza", "coraza", "escudo", "regeneracion", "bendicion",
    "santuario", "foco", "guardia", "proteccion",
))
NEGATIVE_STATE_COLORS = {
    "quemadura": "#d46a55", "incendio": "#d46a55", "mojado": "#5f9fc8",
    "frio": "#78b9d0", "congelado": "#78b9d0", "pesado": "#aa8b63",
    "aturdido": "#d0b65e", "paralisis": "#d0b65e", "mareo": "#9b83b5",
    "desorientado": "#9b83b5", "confusion": "#b37bb0", "ceguera": "#756a75",
    "maldicion": "#7d5a8e", "vulnerable": "#c18478", "debilidad": "#c18478",
    "fangoso": "#9c805f", "silencio": "#777f91", "sueno": "#777fbd",
    "veneno": "#719d6e", "invisible": "#9aa6ad",
}


def _hex_rgb(color):
    color = color.lstrip("#")
    return tuple(int(color[i:i + 2], 16) for i in (0, 2, 4))


def rgba(color, alpha):
    """Return Ren'Py-compatible hex RGBA without accepting invalid alpha."""
    return "#%02x%02x%02x%02x" % (_hex_rgb(color) + (max(0, min(255, int(alpha))),))


def element_color(element):
    return ELEMENT_COLORS.get(element or "neutro", ELEMENT_COLORS["neutro"])


def state_color(states):
    """Pick a deterministic tint for states that are actually present."""
    present = set(states or ())
    for state in sorted(present):
        if state in NEGATIVE_STATE_COLORS:
            return NEGATIVE_STATE_COLORS[state]
    if present.intersection(POSITIVE_STATES):
        return ELEMENT_COLORS["apoyo"]
    return None


def event_alpha(age, duration=.32, reduced=False):
    if reduced or age < 0 or age >= duration:
        return 0
    # A short watercolor-like pulse: quick rise, softer tail.
    progress = age / duration
    envelope = 1.0 - progress if progress > .35 else progress / .35
    return int(150 * max(0.0, min(1.0, envelope)))


def clean_event(event):
    """Return an empty event; useful after battle end and after load."""
    return None
