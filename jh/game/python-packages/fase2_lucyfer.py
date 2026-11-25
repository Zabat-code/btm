"""Presentation contract only. All actual actions use BTMFinalPolicy.act."""
Luz_Amarilla='#ffd23f'
Negro='#0a0a1a'
SPRITE_ALIAS='campana_lucifer'
SPRITE_PATH='images/enemigos/lucyfer-fase3.webp'
WING_PAIRS=('paloma','cuervo','murcielago')
ANIMATIONS=('idle','aleteo','lanza_preparar','lanza_impacto','lanza_recuperar',
            'dano','cubrir_alas','conjuro','unholy_carga','inmersion')

def configure(actor):
    actor.arma='punzante'  # 08: family used by spear; only phase2, not whole party
    actor.afinidades_elementales={e:'nulo' for e in ('fuego','agua','tierra','aire','luz','sombra')}
    actor.inmune_estados=True  # existing 69 explicit immunity retained, not expanded
    return actor
