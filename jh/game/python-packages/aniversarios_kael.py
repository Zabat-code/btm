"""Aniversarios del viaje, independientes de la fiesta de completitud.

Fuente: cierre_completitud_y_memoria.md y 00_core.rpy (dia inicial=1).
365 días transcurridos -> día 366 -> primer aniversario -> 19 años.
Sólo cálculo y reconocimiento incremental. No concede finales, CG, arcos,
recompensas, resurrecciones ni saltos de tiempo. No inventa celebraciones
anteriores al incorporar una guardada antigua.
"""
from collections.abc import Mapping

VERSION = 1
DIA_INICIAL = 1
DIAS_POR_ANO = 365
EDAD_INICIAL = 18


def _entero(valor, nombre):
    if isinstance(valor, bool) or not isinstance(valor, int) or valor < 0:
        raise ValueError(nombre + ': se requiere entero no negativo')
    return valor


def calendario(dia):
    """Edad actual y próximo aniversario; nunca cambia el reloj del juego."""
    dia = _entero(dia, 'dia')
    if dia < DIA_INICIAL:
        raise ValueError('El día precede al inicio del juego')
    transcurridos = dia - DIA_INICIAL
    anos, resto = divmod(transcurridos, DIAS_POR_ANO)
    return {
        'dia': dia,
        'dias_transcurridos': transcurridos,
        'aniversarios_cumplidos': anos,
        'edad_actual': EDAD_INICIAL + anos,
        'es_aniversario': anos > 0 and resto == 0,
        'proximo_aniversario_dia': DIA_INICIAL + (anos + 1) * DIAS_POR_ANO,
        'proxima_edad': EDAD_INICIAL + anos + 1,
        'altera_reloj': False,
        'habilita_fiesta_completitud': False,
    }


def reconocer(estado, dia):
    """Devuelve un registro nuevo y, a lo sumo, un aviso del último aniversario.

    La primera sincronización no inventa un historial: sólo toma el día actual.
    Si una acción salta varios años, reconoce el último alcanzado sin emitir una
    cola de fiestas ni afirmar que se celebraron los años intermedios. Un estado
    futuro/corrupto se conserva y falla cerrado; cargar no lo borra en silencio.
    Estado/reloj nunca se mutan aquí. El consumidor decide guardar o mostrar.
    """
    datos = calendario(dia)
    if estado is not None and not isinstance(estado, Mapping):
        return {'ok': False, 'motivo': 'registro_no_mapping', 'estado': estado, 'aviso': None, 'calendario': datos}
    registro = dict(estado or {})
    version = registro.get('version', VERSION)
    ultimo = registro.get('ultimo_dia')
    vistos = registro.get('reconocidos', [])
    invalido = isinstance(version, bool) or not isinstance(version, int) or version != VERSION
    invalido = invalido or not isinstance(vistos, (list, tuple))
    if not invalido:
        invalido = any(isinstance(v, bool) or not isinstance(v, int) or v < 1 for v in vistos)
    if not invalido and ultimo is not None:
        invalido = isinstance(ultimo, bool) or not isinstance(ultimo, int) or not DIA_INICIAL <= ultimo <= dia
        if not invalido:
            invalido = any(v > calendario(ultimo)['aniversarios_cumplidos'] for v in vistos)
    if not invalido and ultimo is None and vistos:
        invalido = True
    if invalido:
        return {'ok': False, 'motivo': 'registro_corrupto_o_futuro', 'estado': registro, 'aviso': None, 'calendario': datos}
    registro.update(version=VERSION, ultimo_dia=dia, reconocidos=sorted(set(vistos)))
    aviso = None
    if ultimo is not None:
        anterior = calendario(ultimo)['aniversarios_cumplidos']
        actual = datos['aniversarios_cumplidos']
        if actual > anterior and actual not in vistos:
            registro['reconocidos'] = sorted(set(vistos) | {actual})
            lapso = 'Ha pasado un año' if actual == 1 else 'Han pasado %d años' % actual
            aviso = {
                'id': 'aniversario_%d' % actual,
                'aniversario': actual,
                'edad': datos['edad_actual'],
                'dia_aniversario': DIA_INICIAL + actual * DIAS_POR_ANO,
                'dia_reconocimiento': dia,
                'texto': 'He cumplido %d años. %s desde que comenzó el viaje.' % (datos['edad_actual'], lapso),
                'es_fiesta_completitud': False,
                'concede_recompensa': False,
                'desbloquea_cg': False,
            }
    return {'ok': True, 'estado': registro, 'aviso': aviso, 'calendario': datos}
