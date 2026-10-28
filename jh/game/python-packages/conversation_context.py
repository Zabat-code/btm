"""Read-only dialogue prerequisites. Knowledge lives in the existing saved flags."""

_DON_TEMAS={'fuego':'talk_bram_don','agua':'dialogo_aldric_don_agua','tierra':'dialogo_nadia_don_tierra','luz':'dialogo_ysolda_don_luz','aire':'talk_soldado_don'}

def conoce_don_portador(elemento,flags,misiones):
    if elemento not in _DON_TEMAS:
        return False
    return bool(flags.get(_DON_TEMAS[elemento]) or misiones.get('don_'+elemento,{}).get('estado') in ('activa','completada'))

def prueba_don_dialogo_disponible(elemento,flags,misiones):
    return conoce_don_portador(elemento,flags,misiones) and misiones.get('don_'+elemento,{}).get('estado') not in ('activa','completada')


def conoce_pociones(flags):
    return bool(flags.get('dialogo_pociones_explicadas') or flags.get('dialogo_dupocion_explicada'))


def tema_dupocion_disponible(flags):
    return conoce_pociones(flags) and not flags.get('dialogo_dupocion_explicada', False)


def prueba_aire_disponible(flags, misiones):
    return bool(flags.get('talk_soldado_don')) and misiones.get('don_aire', {}).get('estado') not in ('activa', 'completada')
