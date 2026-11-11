"""Colossus presentation: no new species, no invented skill names.
Optional sphere = ranged Miasma projectile, optional arm = physical extension.
They are disabled unless explicitly selected in policy configuration.
"""
Obsidiana_Claro='#2a2a3a'
Obsidiana_Oscuro='#0a0a1a'
NUMERO_DE_MANOS=2
ANIMATIONS=('idle','dano','manos_preparar','manos_impacto','manos_recuperar','unholy_dos_manos')
OPTIONAL_ACTIONS={'esfera_miasma':{'damage':'magical','movement':'projectile'},
                  'brazo_extensible':{'damage':'physical','movement':'segmented_arm'}}

def derrumbe_suelo(actor,estado_fase):
    """Presentation event, never damage/reward/route writes."""
    estado_fase['derrumbo']=True
    return {'tipo':'derrumbo','fondo_separado':True,'enemigo_separado':True}
