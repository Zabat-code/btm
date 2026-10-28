"""Partituras v3 originales. Duraciones en negras/ticks, una armonía por compás."""
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
DOC=ROOT/'docs/audio_ampliacion_20261011/v3'
ASSETS=ROOT/'game/audio/ampliacion_20261011/music/v3'
RATE=44100
PPQ=480
SF=Path('/usr/share/sounds/sf2/FluidR3_GM.sf2')

MAJOR=[0,2,4,5,7,9,11]
MIX=[0,2,4,5,7,9,10]
DORIAN=[0,2,3,5,7,9,10]
MINOR=[0,2,3,5,7,8,10]
LYDIAN=[0,2,4,6,7,9,11]
PHRYGIAN=[0,1,3,5,7,8,10]
HARMONIC=[0,2,3,5,7,8,11]

# Cada progresión es de ocho compases. Su armonía alternativa está escrita
# por separado: los bloques de 16 tienen dos mitades armónicamente diferentes.
PIECES=[
 dict(id='ballenar_port',title='Ballenar · Mercado de las mareas',bpm=92,meter=(6,8),root=7,scale=MIX,style='port',programs=[24,25,73,32,48],motif=[0,2,5,4,1,3,2,0],
      harmonies=dict(A=[0,6,3,4,1,3,4,0],A2=[0,2,3,6,1,4,6,0],B=[3,1,5,4,2,6,3,4],B2=[1,3,5,6,2,4,3,0],C=[5,2,1,3,0,6,1,4],D=[6,3,0,1,5,2,3,4]),
      form=[('A',16),('B',16),('Avar',16),('C',16),('Bvar',16),('D',16),('Return',16),('Link',8)],culture='Fuente: tools/historias_ciudades/nombres_regionales.json BAL: Europa costera, tradición ibérica. Guitarras y movimiento costero; no se inventa un país específico.'),
 dict(id='rovena_tide',title='Rovena · Caleta resguardada',bpm=70,meter=(3,4),root=2,scale=MINOR,style='cove',programs=[24,24,73,32,42],motif=[0,3,4,1,2,0,5,4],
      harmonies=dict(A=[0,3,1,0,6,2,4,0],A2=[0,2,6,3,1,5,4,0],B=['Dm','C','Bb','A','Gm','F','E7','A'],B2=['Gm','C','F','Bb','Dm','Gm','A','Dm'],C=[5,1,3,0,2,6,3,4],D=[1,5,2,6,3,0,4,0]),
      form=[('A',16),('B',16),('Avar',16),('C',16),('Bvar',16),('Link',16)],culture='Fuente: perfil de nombres ROV=España. Toque de guitarra española y cadencia descendente en B, conservando costa fría y sobriedad. La fuente musical usa el indicio de nombres, sin inventar una provincia.'),
 dict(id='wyndmere_bay',title='Wyndmere · Rumbos abiertos',bpm=112,meter=(3,4),root=9,scale=DORIAN,style='musette',programs=[21,24,73,32,48],motif=[0,4,2,6,5,3,1,0],
      harmonies=dict(A=[0,3,6,1,4,2,6,0],A2=[0,6,2,3,1,4,3,0],B=[2,5,3,6,1,4,2,0],B2=[3,1,6,2,5,4,3,0],C=[5,2,6,3,0,1,3,4],D=[1,4,2,6,3,5,4,0]),
      form=[('A',16),('B',16),('Avar',16),('C',16),('Bvar',16),('D',16),('Solo',16),('Return',16),('Link',16)],culture='Fuente: perfil de nombres WYN=Francia. Toque de musette/acordeón y vals 3/4 ágil, sin citar melodías ajenas ni atribuir una ciudad francesa concreta.'),
 dict(id='lumensia_wind',title='Lumensia · Jardines del viento',bpm=76,meter=(3,4),root=0,scale=LYDIAN,style='garden',programs=[73,46,8,42,48],motif=[2,4,6,3,1,0,4,2],
      harmonies=dict(A=[0,1,2,4,5,1,4,0],A2=[0,2,5,1,4,2,1,0],B=[5,2,1,4,0,2,5,4],B2=[2,5,1,0,4,2,1,0],C=[1,4,2,5,0,1,2,4],D=[4,1,5,2,0,4,1,0]),
      form=[('A',16),('B',16),('C',16),('Avar',16),('D',16),('Return',16),('Link',8)],culture='Ciudad sagrada del aprendizaje; Templo de Viento.'),
 dict(id='slevferia_veil',title='Slevferia · Entre dos mundos',bpm=66,meter=(6,8),root=4,scale=LYDIAN,style='veil',programs=[46,46,10,42,89],motif=[0,3,6,4,2,1,5,3],
      harmonies=dict(A=[0,1,4,2,5,1,2,0],A2=[0,2,5,4,1,2,4,0],B=[1,4,2,5,0,2,1,4],B2=[5,2,1,0,4,5,2,0],C=[2,5,1,4,0,2,5,4],D=[4,1,2,5,0,4,1,0]),
      form=[('A',16),('B',16),('C',16),('Avar',16),('Return',16),('Link',8)],culture='Hogar élfico canónico. «Ocelfo» se interpreta como transcripción pendiente de confirmación. Referencia solicitada: textura arpegiada del Prelude de FF I; melodías y armonía originales, sin grabación ajena.'),
 dict(id='extenia_frontier',title='Extenia · Orden de bronce',bpm=96,meter=(4,4),root=10,scale=MAJOR,style='jazz',programs=[0,0,71,32,59],motif=[0,2,5,3,6,4,1,2],
      harmonies=dict(A=['Bb6','Ebmaj7','Cm7','F7','Bbmaj7','G7','Cm7','F7'],A2=['Bb6','Dm7','Gm7','C7','Cm7','F7','Bb6','F7'],B=['Dm7','G7','Cm7','F7','Ebmaj7','Ebm6','Cm7','F7'],B2=['Gm7','C7','Fmaj7','D7','Gm7','Cm7','F7','Bb6'],C=['Ebmaj7','Edim7','Bb6','G7','Cm7','F7','Dm7','G7'],D=['Gm7','D7','Gm7','C7','Cm7','F7','Bb6','F7']),
      form=[('A',16),('B',16),('C',16),('Avar',16),('Solo',16),('Link',16)],culture='Extenia confirmada por el autor; jazz clásico contenido, piano/clarinete/contrabajo y pulso rígido. No se atribuye una época concreta no confirmada.'),
 dict(id='quazelia_circuits',title='Quazelia · Circuitos vivos',bpm=90,meter=(4,4),root=2,scale=LYDIAN,style='circuits',programs=[11,10,73,33,89],motif=[0,6,2,4,3,1,5,2],
      harmonies=dict(A=[0,1,5,2,4,1,2,0],A2=[0,2,4,5,1,2,4,0],B=[1,4,2,5,0,2,1,4],B2=[2,5,1,4,0,1,5,0],C=[5,2,1,0,4,5,2,1],D=[4,1,2,5,0,4,1,0]),
      form=[('A',16),('B',16),('C',16),('Avar',16),('Return',16),('Link',8)],culture='Tecnología espiritual del canon, mallets definidos; pads solo sostenidos.'),
 dict(id='sea_voyage',title='Viaje · Horizonte de sal',bpm=80,meter=(6,8),root=7,scale=MAJOR,style='sea',programs=[24,46,73,42,48],motif=[0,2,3,4,2,1,5,4],
      harmonies=dict(A=[0,1,3,2,5,4,1,0],A2=[0,2,5,3,1,4,2,0],B=[5,2,3,1,0,2,4,0],B2=[1,3,5,2,4,1,3,0],C=[2,5,1,4,0,3,2,4],D=[3,1,2,5,0,3,4,0]),
      form=[('A',16),('B',16),('Avar',16),('C',16),('Bvar',16),('Return',16),('Link',8)],culture='Travesía marítima; balanceo 3+3, diálogos y convivencia.'),
 dict(id='flight_horizon',title='Vuelo · Por encima de las nubes',bpm=88,meter=(4,4),root=2,scale=LYDIAN,style='flight',programs=[10,46,73,42,89],motif=[4,6,5,2,1,3,0,2],
      harmonies=dict(A=[0,2,1,4,5,2,4,0],A2=[0,1,5,2,4,1,2,0],B=[2,5,1,4,0,2,5,4],B2=[5,2,4,1,0,5,2,0],C=[1,4,2,5,0,1,4,2],D=[4,1,5,2,0,4,1,0]),
      form=[('A',16),('B',16),('C',16),('Avar',16),('Return',16),('Link',8)],culture='Avión de Quazelia; melodía articulada y textura tecnológica suave.'),
 dict(id='cavern_depths',title='Subsuelo · La roca escucha',bpm=64,meter=(5,4),root=2,scale=MINOR,style='cave',programs=[15,24,8,43,42],motif=[0,1,3,4,2,-1,1,0],
      harmonies=dict(A=[0,3,1,0,5,2,4,0],A2=[0,1,5,3,2,6,4,0],B=[5,1,3,6,2,0,3,4],B2=[3,6,2,5,1,3,4,0],C=[1,5,0,3,2,6,4,0],D=[6,2,3,1,5,0,4,0]),
      form=[('A',8),('B',8),('C',8),('Avar',8),('Return',8),('Link',8)],culture='Galerías naturales y mineras: 5/4 agrupado 3+2, percusión escasa y bajo firme.'),
 dict(id='secta_whispers',title='Secta · Bajo la puerta',bpm=72,meter=(4,4),root=9,scale=PHRYGIAN,style='sect',programs=[24,15,8,43,92],motif=[0,1,-1,3,2,0,4,1],
      harmonies=dict(A=[0,1,3,0,5,2,1,0],A2=[0,3,5,1,2,6,1,0],B=[1,5,2,3,0,6,1,0],B2=[3,2,5,1,0,3,1,0],C=[5,1,3,2,0,5,1,0],D=[2,5,3,1,0,6,1,0]),
      form=[('A',16),('B',16),('C',16),('Return',16),('Link',8)],culture='Infiltración: amenaza contenida, espacio sin perder el pulso.'),
 dict(id='forgotten_city',title='Continente Olvidado · Lo que quedó',bpm=58,meter=(3,4),root=4,scale=MINOR,style='ruins',programs=[0,46,73,43,42],motif=[0,3,2,5,1,0,4,2],
      harmonies=dict(A=[0,3,1,5,2,6,4,0],A2=[0,5,2,3,1,6,4,0],B=[3,1,5,2,0,6,3,4],B2=[5,2,6,1,3,0,4,0],C=[1,5,3,0,2,6,4,0],D=[6,3,1,5,2,0,4,0]),
      form=[('A',16),('B',16),('C',16),('Return',16),('Link',8)],culture='Ruinas y memoria. Una cita breve transformada del motivo Hogar, sin reutilizar su progresión constante.'),
 dict(id='battle_dragon',title='Jefe · El despertar de la falla',bpm=138,meter=(4,4),root=2,scale=HARMONIC,style='dragon',programs=[25,29,73,33,48],motif=[0,3,1,4,5,2,6,0],
      harmonies=dict(A=[0,3,1,4,5,2,3,4],A2=[0,5,3,1,2,6,4,0],B=[5,2,3,1,0,6,3,4],B2=[3,1,5,2,6,3,4,0],C=[1,5,2,6,3,0,4,0],D=[6,3,1,5,2,0,3,4]),
      form=[('A',16),('B',16),('Avar',16),('C',16),('Bvar',16),('D',16),('Solo',16),('Return',16),('Link',8)],culture='Folk rock pesado de jefe, cuerdas pulsadas claras y cuerdas sostenidas; no tema de dragón dormido.'),
 dict(id='battle_miasma',title='Jefe · Cuerpo del Miasma',bpm=146,meter=(4,4),root=9,scale=PHRYGIAN,style='miasma',programs=[30,29,11,34,92],motif=[0,1,4,3,0,5,2,1],
      harmonies=dict(A=[0,1,5,3,2,0,1,0],A2=[0,3,1,5,2,6,1,0],B=[5,2,3,1,0,6,1,0],B2=[3,5,2,1,0,3,1,0],C=[1,5,3,2,0,6,1,0],D=[2,6,3,5,1,0,3,0]),
      form=[('A',16),('B',16),('Avar',16),('C',16),('Bvar',16),('D',16),('Solo',16),('Return',16),('Link',16)],culture='Amenaza final: distorsión moderada, células 3+3+2 dentro de 4/4, sin derivar a tempo libre.'),
]

# Células de una barra: (inicio en negras, duración). No se reescalan.
# Las pausas son el espacio que queda libre. El 6/8 tiene dos pulsos 3+3.
CELLS={
 (4,4):[
   [(0,1),(1,.5),(1.5,.5),(2,1),(3,.5)],
   [(0,1.5),(1.5,.5),(2,1)],
   [(0,.5),(.5,.5),(1,1),(2,1),(3,.5)],
   [(0,2),(2.5,1.5)],
 ],
 (3,4):[
   [(0,1),(1,.5),(1.5,.5),(2,.5)],
   [(0,1.5),(1.5,.5),(2,.5)],
   [(0,.5),(.5,.5),(1,1),(2,.5)],
   [(0,2),(2,.5)],
 ],
 (6,8):[
   [(0,.5),(.5,.5),(1,.5),(1.5,1),(2.5,.5)],
   [(0,1.5),(1.5,.5),(2,.5)],
   [(0,1), (1,.5),(1.5,.5),(2,.5),(2.5,.5)],
   [(0,1.5),(1.5,1)],
 ],
 (5,4):[
   [(0,1),(1,1),(2,.5),(3,1),(4,.5)],
   [(0,2),(2,.5),(3,1.5)],
   [(0,1),(1.5,.5),(2,.5),(3,1),(4,.5)],
   [(0,3),(3,1.5)],
 ],
}
