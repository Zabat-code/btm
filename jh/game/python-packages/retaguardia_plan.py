"""Elegibilidad de la explicación de retaguardia: sin alterar la formación.

Propuesta12 autorizada, adaptada a reserva que incluye activos y rutinas urbanas.
La disponibilidad real (reclutamiento/vida/ausencia/KO) la aporta el runtime.
No completa cutscenes de grupo ni mueve a nadie para pronunciar el tutorial.
"""

def formacion(activos, reserva, disponibles, *, explicada=False, bloqueada=False):
    if bloqueada or (explicada is not False and explicada is not None):
        return None
    if not isinstance(activos, (list, tuple)) or not isinstance(reserva, (list, tuple)):
        return None
    if not isinstance(disponibles, (set, frozenset, list, tuple)):
        return None
    if len(activos) > 2 or any(not isinstance(p, str) for p in tuple(activos) + tuple(reserva) + tuple(disponibles)):
        return None
    permitidos = set(disponibles) - {'prota'}
    frente = tuple(dict.fromkeys(p for p in activos if p in permitidos))
    detras = tuple(dict.fromkeys(p for p in reserva if p in permitidos and p not in frente))
    if len(frente) != 2 or not detras:
        return None
    return {'activos': frente, 'reserva_disponible': detras,
            'total_con_protagonista': 1 + len(frente) + len(detras)}


LINEAS_ES = (
    ('nar', 'Antes de seguir, el grupo acuerda cómo organizar la marcha.'),
    ('p', 'Cuando viajemos juntos, solo dos irán conmigo de cerca. Los demás cubrirán la retaguardia y estarán listos para relevarnos.'),
    ('nar', 'La formación sirve para explorar y combatir; no aparta al resto del grupo de la historia. En las ciudades, cada uno puede continuar sus tareas y sus descansos.'),
)
