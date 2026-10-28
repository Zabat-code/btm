"""Audio original para revisión; no registra ni activa recursos en Ren'Py."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOC = ROOT / 'docs/audio_ampliacion_20261011'
ASSETS = ROOT / 'game/audio/ampliacion_20261011'
SF = Path('/usr/share/sounds/sf2/FluidR3_GM.sf2')
RATE = 44100
PPQ = 480

# Los números GM son cero-based. Cada tema tiene motivo, ritmo y arreglo propios.
# motif usa grados diatónicos; rhythm expresa duraciones en negras.
MUSIC = [
 dict(id='ballenar_port', title='Ballenar · Mercado de las mareas', bpm=92, meter=(6,8), root=7, scale=[0,2,4,5,7,9,11], chords=[0,3,0,4,5,3,1,4], motif=[0,2,4,2,1,0,3,2,1,4,3,2,0], rhythm=[.5,.5,1,.5,.5,1,1,.5,.5,.5,1,.5,1], programs=[24,40,21,32], style='port', purpose='Plaza/mercado de Ballenar. Cuerda pulsada, fiddle y acordeón discreto; trabajo y comercio, no fiesta permanente.'),
 dict(id='rovena_tide', title='Rovena · Caleta resguardada', bpm=70, meter=(3,4), root=2, scale=[0,2,3,5,7,9,10], chords=[0,3,0,6,2,3,4,0], motif=[4,2,1,0,2,3,1,0,-1,0,4,2], rhythm=[1,1,.5,1.5,1,2,.5,1.5,1,1,2,1], programs=[74,24,42,32], style='cove', purpose='Rovena: bahía fría, calma práctica. Flauta de pico, guitarra y cello; pausas largas.'),
 dict(id='wyndmere_bay', title='Wyndmere · Rumbos abiertos', bpm=112, meter=(6,8), root=9, scale=[0,2,3,5,7,9,10], chords=[0,6,3,0,2,6,3,4], motif=[0,4,3,2,1,2,4,5,4,2,1,0,3,2], rhythm=[.5,.5,.5,.5,1,.5,1,.5,.5,.5,.5,1,.5,1], programs=[40,25,73,32], style='bay', purpose='Wyndmere: puerto aventurero con impulso folk. Fiddle y cuerda de acero; sin batería de jefe.'),
 dict(id='lumensia_wind', title='Lumensia · Jardines del viento', bpm=76, meter=(3,4), root=0, scale=[0,2,4,5,7,9,11], chords=[0,3,5,4,1,3,4,0], motif=[2,4,5,4,2,1,0,3,2,4,1,0], rhythm=[1,.5,1.5,1,1,2,1,.5,1.5,1,1,2], programs=[73,46,48,42], style='garden', purpose='Lumensia: jardines, aprendizaje y Templo de Viento. Arpa, flauta y cuerdas suaves; no confundir identidad luminosa con Don de Luz.'),
 dict(id='slevferia_veil', title='Slevferia · Entre dos mundos', bpm=66, meter=(6,8), root=4, scale=[0,2,4,6,7,9,11], chords=[0,1,4,0,5,1,4,0], motif=[0,4,3,2,6,5,4,3,2,0,1,3], rhythm=[1.5,.5,1,2,1,1.5,.5,1,2,1,1.5,1.5], programs=[46,8,89,42], style='veil', purpose='Reino élfico místico: modo lidio, arpa, celesta escasa y pad respirado; sin marcha de ciudad humana.'),
 dict(id='extenia_frontier', title='Extenia · Avenida de hierro', bpm=96, meter=(4,4), root=5, scale=[0,2,4,5,7,9,11], chords=[0,3,0,4,5,3,1,4], motif=[0,4,5,4,2,1,0,2,3,2,1,4,3,0], rhythm=[1,.5,.5,1,1,1,2,.5,.5,1,1,1,1,2], programs=[25,60,70,32], style='frontier', purpose='Extenia: inspiración estadounidense del autor, cuerda acústica amplia, trompa y pulso marcial contenido. No himno patriótico ni música de western literal.'),
 dict(id='quazelia_circuits', title='Quazelia · Circuitos vivos', bpm=90, meter=(4,4), root=2, scale=[0,2,4,6,7,9,11], chords=[0,1,4,0,5,2,1,4], motif=[0,2,4,6,5,4,2,1,0,3,4,2], rhythm=[.5,.5,1,.5,1,.5,1,2,.5,1,.5,2], programs=[11,10,89,33], style='circuits', purpose='Quazelia: mallets cristalinos y pulso tecnológico suave de circuitos espirituales; sin techno agresivo.'),
 dict(id='sea_voyage', title='Viaje · Horizonte de sal', bpm=80, meter=(6,8), root=7, scale=[0,2,4,5,7,9,11], chords=[0,4,5,3,0,1,4,0], motif=[0,1,2,4,3,2,0,2,3,4,2,1,0], rhythm=[1,.5,1.5,1,1,1,2,.5,1.5,1,1,1,2], programs=[24,73,48,42], style='sea', purpose='Travesías en barco y convivencia: balanceo de 6/8, guitarra y cuerdas abiertas, sin tormenta constante.'),
 dict(id='flight_horizon', title='Vuelo · Por encima de las nubes', bpm=88, meter=(4,4), root=2, scale=[0,2,4,6,7,9,11], chords=[0,4,1,0,5,2,4,0], motif=[0,4,6,5,4,2,1,3,4,6,4,2,0], rhythm=[1,1,.5,1.5,1,2,1,1,1,.5,1.5,1,2], programs=[10,46,89,42], style='flight', purpose='Avión de Quazelia: libertad y asombro, celesta/arpas con pad suave; compatible con conversaciones y descanso.'),
 dict(id='cavern_depths', title='Subsuelo · La roca escucha', bpm=64, meter=(5,4), root=2, scale=[0,2,3,5,7,8,10], chords=[0,5,0,4,2,5,4,0], motif=[0,1,4,3,1,0,-1,2,1,0], rhythm=[2,1,2,1,2,2,1,2,1,2], programs=[42,15,8,43], style='cave', purpose='Galerías naturales/mineras: ostinato irregular, cello y dulcimer espaciado; tensión sin fanfarria de jefe.'),
 dict(id='secta_whispers', title='Secta · Bajo la puerta', bpm=72, meter=(4,4), root=9, scale=[0,1,3,5,7,8,10], chords=[0,1,0,5,3,1,4,0], motif=[0,1,0,3,2,1,-1,0,4,3,1,0], rhythm=[2,.5,1.5,1,1,2,.5,1.5,2,1,1,2], programs=[42,24,92,43], style='sect', purpose='Infiltración, depósitos/celdas/laboratorio de la secta: nota vecina frigia y silencios; no spoilear con coros de villano en conversaciones normales.'),
 dict(id='forgotten_city', title='Continente Olvidado · Lo que quedó', bpm=58, meter=(3,4), root=4, scale=[0,2,3,5,7,8,10], chords=[0,5,2,6,0,3,4,0], motif=[0,3,5,4,3,1,0,2,1,3,2,0], rhythm=[2,1,1,2,1,2,1,1,2,1,2,3], programs=[0,42,46,48], style='ruins', purpose='Exploración de ruinas y llegada final: motivo de hogar fragmentado, piano y cello; vacío y memoria, no triunfo.'),
 dict(id='battle_dragon', title='Jefe · El despertar de la falla', bpm=138, meter=(4,4), root=2, scale=[0,2,3,5,7,8,11], chords=[0,5,6,4,2,6,3,4], motif=[0,0,4,3,1,2,4,5,4,3,2,1,0,4,3,1], rhythm=[.5,.5,.5,.5,1,.5,.5,.5,.5,1,.5,.5,1,.5,.5,1], programs=[48,60,40,33], style='dragon', purpose='Dragón de la Falla: peso grave, cuerdas rítmicas y trompas. Solo cuando empieza el combate; el dragón dormido no recibe marcha de jefe.', bars=48),
 dict(id='battle_miasma', title='Jefe · Cuerpo del Miasma', bpm=146, meter=(4,4), root=9, scale=[0,1,3,5,6,8,10], chords=[0,1,5,4,3,0,1,4], motif=[0,1,4,3,0,5,4,1,2,1,0,4,3,1,0,-1], rhythm=[.5,.5,.5,1,.5,.5,.5,.5,.5,1,.5,.5,.5,.5,1,1], programs=[40,30,92,33], style='miasma', purpose='Confrontación final de Destigio/Miasma: disonancia controlada y guitarra distorsionada moderada, reservadas a esta amenaza.', bars=48),
]

SFX = [
 ('bow_release','Arco · soltar la cuerda','Armas de Sable/Elyra; evita usar swing de espada.'),
 ('arrow_hit','Flecha · impacto','Golpe seco y pequeño; separado del disparo.'),
 ('fist_hit','Puños · impacto','Kael a mano limpia/guanteletes; sin choque de hoja.'),
 ('ice_cast','Hielo · cristalización','Ataques de hielo; firma separada del agua.'),
 ('lightning_cast','Rayo · descarga','Luz ofensiva/relámpago; distinto de curación.'),
 ('healing_water','Agua · curación','Curación de Mira y magia acuática.'),
 ('resurrection_magic','Magia · reanimación','Resurrección mágica; no el aparato de Wren.'),
 ('status_poison','Estado · veneno','Solo al aplicar veneno, no en cada tick.'),
 ('status_confusion','Estado · confusión','Oscilación breve al entrar en confusión.'),
 ('status_haste','Estado · prisa','Pulso ascendente breve al aplicar Prisa.'),
 ('status_shield','Estado · protección','Coraza/escudo: resonancia firme y suave.'),
 ('drain_vital','Magia · drenaje','Robo de PV/PM; descenso y pequeña respuesta.'),
 ('combo_link','Combo · preparación','Una señal compartida al iniciar, sin repetir por participante.'),
 ('combo_impact','Combo · resolución','Impacto combinado; no fanfarria de victoria.'),
 ('defib_charge','Reanimador · carga','Aparato comprado o de Wren; prototipo de tecnología fantástica.'),
 ('defib_discharge','Reanimador · descarga','Uso válido de batería; jamás cuando falla o se cancela.'),
 ('injector_use','Estimulante · inyección','Jeringa alquímica; clic y presión breve sin pitido médico.'),
 ('dragon_breath','Dragón · aliento','Exhalación grave y flujo, no llama genérica aguda.'),
 ('dragon_roar','Dragón · rugido','Aviso puntual al despertar; bajar mezcla bajo diálogo.'),
 ('goblin_call','Goblin · aviso','Vocalización sintética corta de criatura; no voz humana grabada.'),
 ('bat_flutter','Murciélago · aleteo','Ataque de murciélagos de la cueva.'),
 ('spider_scuttle','Araña · movimiento','Patas breves y secas; acompaña amenaza de veneno.'),
 ('stone_impact','Roca · impacto','Criaturas pétreas y ataque de Tierra.'),
 ('bridge_crack','Puente · quiebre','Momento del golpe del troll; madera tensada.'),
 ('bridge_collapse','Puente · derrumbe','Caída puntual; respetar el silencio musical posterior.'),
 ('aircraft_start','Avión · arranque','Motor de circuitos espirituales, no reactor moderno estridente.'),
 ('hatch_open','Avión · escotilla','Cierre/guía mecánica suave de Quazelia.'),
 ('ship_rope','Barco · amarre','Fricción de cuerda y pequeño crujido; ambiente de trabajo.'),
]

AMBIENCE = [
 ('harbor_waves','Puerto · oleaje suave','Mar costero sin gaviotas sintéticas repetidas cada segundo.'),
 ('cavern_air','Cueva · aire profundo','Graves muy discretos; no añadir gotera continua a Karmilla.'),
 ('mountain_wind','Montaña · viento protegido','Viento en altura, sin tormenta ni huracán.'),
 ('ship_hull','Barco · casco y mar','Oleaje grave y crujido de casco esporádico.'),
 ('aircraft_cabin','Avión · cabina en vuelo','Zumbido estable y ventilación suave; útil también sin música.'),
 ('quazelia_hum','Quazelia · circuitos','Resonancia tecnológica tranquila; sin alarma ni pitidos de interfaz.'),
]
