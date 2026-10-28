"""Versioned, data-only progress interchange. No pickle, eval or engine objects."""
import hashlib
import hmac
import json
import math

FORMAT = 'braviestale.progreso'
SCHEMA_VERSION = 1
MAX_BYTES = 8 * 1024 * 1024
MAX_DEPTH = 40


def encode(value, depth=0):
    if depth > MAX_DEPTH:
        raise ValueError('Progreso demasiado profundo.')
    if value is None or isinstance(value, (str, bool, int)):
        return value
    if isinstance(value, float):
        if not math.isfinite(value):
            raise ValueError('Numero no finito.')
        return value
    if isinstance(value, tuple):
        return {'$btm': 'tuple', 'items': [encode(v, depth+1) for v in value]}
    if isinstance(value, list):
        return [encode(v, depth+1) for v in value]
    if isinstance(value, dict):
        if '$btm' in value or any(not isinstance(k, str) for k in value):
            return {'$btm': 'map', 'items': [[encode(k, depth+1), encode(v, depth+1)] for k,v in value.items()]}
        return {k: encode(v, depth+1) for k,v in value.items()}
    raise ValueError('Tipo de progreso no portable: '+type(value).__name__)


def decode(value, depth=0):
    if depth > MAX_DEPTH:
        raise ValueError('Progreso demasiado profundo.')
    if isinstance(value, list):
        return [decode(v, depth+1) for v in value]
    if isinstance(value, dict):
        if '$btm' not in value:
            return {k: decode(v, depth+1) for k,v in value.items()}
        if set(value) != {'$btm', 'items'} or not isinstance(value['items'], list):
            raise ValueError('Contenedor invalido.')
        if value['$btm'] == 'tuple':
            return tuple(decode(v, depth+1) for v in value['items'])
        if value['$btm'] == 'map':
            result = {}
            for pair in value['items']:
                if not isinstance(pair, list) or len(pair) != 2:
                    raise ValueError('Par de mapa invalido.')
                key = decode(pair[0], depth+1)
                if key is not None and not isinstance(key, (str, bool, int, float, tuple)):
                    raise ValueError('Clave de mapa invalida.')
                try:
                    if key in result:
                        raise ValueError('Clave repetida.')
                    result[key] = decode(pair[1], depth+1)
                except TypeError:
                    raise ValueError('Clave de mapa no portable.')
            return result
        raise ValueError('Tipo de contenedor desconocido.')
    if value is None or isinstance(value, (str, bool, int)):
        return value
    if isinstance(value, float) and math.isfinite(value):
        return value
    raise ValueError('Valor JSON no portable.')


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode('utf-8')


def make_document(state, game_version):
    if not isinstance(state, dict) or any(not isinstance(k,str) for k in state):
        raise ValueError('Estado raiz invalido.')
    body = {'format':FORMAT, 'schema_version':SCHEMA_VERSION, 'game_version':str(game_version), 'state':encode(state)}
    if len(canonical(body)) > MAX_BYTES:
        raise ValueError('Progreso demasiado grande.')
    body['sha256'] = hashlib.sha256(canonical(body)).hexdigest()
    if len(canonical(body)) > MAX_BYTES:
        raise ValueError('Progreso demasiado grande.')
    return body


def _unique_keys(pairs):
    result = {}
    for key,value in pairs:
        if key in result:
            raise ValueError('Clave JSON repetida: '+key)
        result[key] = value
    return result


def read_document(text, allowed_fields):
    if not isinstance(text, str) or len(text.encode('utf-8')) > MAX_BYTES:
        raise ValueError('Archivo de progreso demasiado grande.')
    try:
        body = json.loads(text, object_pairs_hook=_unique_keys,
                          parse_constant=lambda v: (_ for _ in ()).throw(ValueError('Numero JSON no finito.')))
    except RecursionError:
        raise ValueError('Progreso demasiado profundo.')
    if not isinstance(body, dict) or set(body) != {'format','schema_version','game_version','state','sha256'}:
        raise ValueError('Documento de progreso incompleto.')
    if body['format'] != FORMAT or type(body['schema_version']) is not int or body['schema_version'] != SCHEMA_VERSION:
        raise ValueError('Version de progreso no compatible; requiere migracion explicita.')
    if not isinstance(body['game_version'], str) or not isinstance(body['sha256'],str):
        raise ValueError('Cabecera invalida.')
    checksum = body.pop('sha256')
    if len(checksum) != 64 or any(c not in '0123456789abcdef' for c in checksum):
        raise ValueError('Checksum de progreso invalido.')
    if not hmac.compare_digest(hashlib.sha256(canonical(body)).hexdigest(),checksum):
        raise ValueError('El archivo de progreso esta incompleto o fue modificado.')
    state = decode(body['state'])
    if not isinstance(state, dict) or any(k not in allowed_fields for k in state):
        raise ValueError('Campos de progreso no admitidos.')
    return state
