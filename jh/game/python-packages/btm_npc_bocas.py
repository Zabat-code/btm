"""Selección segura de variantes de boca para diálogo.

El registro solo acepta recursos revisados por identidad y expresión. La
ausencia de una entrada devuelve siempre la imagen original: no se dibujan
bocas genéricas, no se reutiliza la de otro personaje y no se altera la
expresión activa.
"""

EXPRESIONES = ("neutral", "feliz", "triste", "enojado", "sorprendido")


def seleccionar_variante(pid, imagen, hablando, variantes):
    """Return an approved open-mouth image or the exact original image."""
    if not hablando:
        return imagen
    tokens = imagen.split()
    gesto = tokens[1] if len(tokens) > 1 else "1"
    gesto = {"enojada": "enojado", "sorprendida": "sorprendido"}.get(gesto, gesto)
    return variantes.get((pid, gesto), imagen)


def cobertura(identidades, variantes):
    """Summarize identity/expression coverage without inferring missing data."""
    return {
        pid: {gesto: ((pid, gesto) in variantes) for gesto in EXPRESIONES}
        for pid in identidades
    }
