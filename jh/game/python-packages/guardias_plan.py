"""Pure presentation policy. Does not change NPC identities or quest flags."""
GUARDIAS = frozenset(('soldado', 'guardia_puerta', 'guardia_puerta_sur', 'guardia_muralla', 'guardia_coliseo_izq', 'guardia_coliseo_der', 'guardia_control_ren'))
NORTE = frozenset(('muralla','puerta_montanas','sendero_montana','paso_montanoso','cantera_norte','campamento_escolta','camino_norte_escolta','collado_caravana','desfiladero_norte','cresta_norte'))
SUR = frozenset(('puertas_ciudadela','avenida_principal','camino_exterior_ciudadela','cruce_cueva_huida','sendero_karmilla','llegada_puente_ciudadela'))
PRIORIDAD = ('guardia_control_ren','guardia_coliseo_izq','guardia_muralla','guardia_puerta','guardia_puerta_sur','guardia_coliseo_der','soldado')

def variante(nodo, dia, bloque):
    turno = (max(1,int(dia))-1)*3 + {'mañana':0,'tarde':1,'noche':2}.get(bloque,0)
    if nodo == 'entrada_coliseo':
        return 'rubio_alto'
    if nodo in NORTE:
        return ('mujer_bronceada','corpulento')[turno % 2]
    if nodo in SUR:
        return ('original_sin_arma','mujer')[turno % 2]
    return 'original_sin_arma'

def filtrar(personas, ocupado=False):
    """Keep one on-duty guard while retaining civilians and stable ordering."""
    elegido = None if ocupado else next((p for p in PRIORIDAD if p in personas),None)
    return [p for p in personas if p not in GUARDIAS or p == elegido]
