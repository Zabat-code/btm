"""Fichas de arte: conserva datos existentes y propone diseños originales.
No genera ni edita bitmaps, ni activa encuentros de la campaña.
"""
from pathlib import Path
import ast, hashlib, json, re, textwrap, unicodedata

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
FICHA = OUT / 'FICHAS_Y_PROMPTS.json'
assert not FICHA.exists(), 'El catálogo ya existe; conservar su progreso.'
datos = json.loads((ROOT / 'game/data/enemigos.json').read_text())
texto = (ROOT / 'game/13_bestiario.rpy').read_text()
arbol = ast.parse(textwrap.dedent(texto.split('init python:\n', 1)[1].split('\ninit 1 python:', 1)[0]))
tablas = {n.targets[0].id: ast.literal_eval(n.value) for n in arbol.body
    if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)
    and n.targets[0].id in ('BESTIARIO_EXTRA', 'BESTIARIO_FLAVOR')}
imagenes = {}
for rp in sorted((ROOT / 'game').glob('*.rpy')):
    for alias, ruta in re.findall(r'^image (\w+) = (?:Transform\()?"(images/[^"\n]+\.png)"', rp.read_text(), re.M):
        imagenes[alias] = 'game/' + ruta
MAESTROS = ['game/images/sprites/mira_capas/base.png', 'game/images/sprites/prota1.png']

def fsid(eid):
    return ''.join(c for c in unicodedata.normalize('NFD', eid) if unicodedata.category(c) != 'Mn')

recursos = []
variantes = {'goblin_merodeador','alraune_medicinal','guardian_codice','arena_novato','arena_dupla','arena_veterano','manticora_alfa','ciclope_acorazado','sirena_matriarca'}
for eid, d in datos['enemigos'].items():
    ruta = imagenes.get(d['sprite'])
    if eid == 'sable':
        ruta = 'game/images/sprites/combate/sable-base-v1.png'
    recursos.append({'id':eid,'nombre':d['nombre'],'region':d['zona'],'job':d['job'],
        'elemento':d['elemento'],'nivel':d['nivel'],'jefe':d.get('jefe',False),
        'origen':'enemigo regional existente','fuente_canon':'game/data/enemigos.json · '+eid,
        'nota_kael':tablas['BESTIARIO_FLAVOR'].get(eid,''),'diseno_referencia':ruta,
        'sprite':ruta if eid not in variantes else None,
        'sprite_estado':'por_revisar' if eid not in variantes else 'pendiente',
        'descripcion_visual':None,'orientacion':'izquierda' if eid=='sable' else 'derecha'})

# Enemigos de historia con identidad propia. Alias viejos goblin/lobo/troll y
# niveles superiores de una misma deidad no se cuentan otra vez.
especiales = [
 ('karmilla','Karmilla','bosque_gris','oscuro','sombra',18,'karmilla1',True),
 ('karmilla_arpia','Karmilla Arpía','bosque_gris','oscuro','sombra',23,'karmilla1',False),
 ('morwena','Morwena — Grifo','puerto_ballenar','mago','aire',35,'morwena1',False),
 ('destigio','Destigio','ciudadela','oscuro','sombra',16,'destigio_asalto',True),
 ('destigio_ascendido','Destigio Ascendido','continente_olvidado','oscuro','sombra',60,'destigio_asalto',False),
 ('echidna','Echidna','aldenbrock','saboteador','agua',24,None,False),
 ('lothar','Lothar Quimera','extenia','berserker','sombra',44,'lothar1',False),
 ('quimera_laboratorio','Quimera del Laboratorio','quazelia','maquinista','sombra',66,None,False),
 ('dolor','Dolor','quazelia','oscuro','sombra',70,None,False),
 ('tristeza','Tristeza','quazelia','mago','agua',70,None,False),
 ('robot_guardia','Robot Guardia','quazelia','guerrero','tierra',58,None,False),
 ('robot_centinela','Robot Centinela','quazelia','arquero','tierra',59,None,False),
 ('robot_jefe','Robot Jefe','quazelia','maquinista','tierra',64,None,False),
 ('monstruo_marino','Monstruo Marino','bahia_wyndmere','bestia','agua',32,None,False),
 ('tiburon_arena','Tiburón de Arena','puerto_ballenar','berserker','agua',30,'tiburon_arena_menor1',False),
 ('ysolda_poseida','Ysolda Poseída','continente_olvidado','oscuro','luz',52,'ysolda1',False),
 ('lobo_lider_huerto','Lobo Líder del Huerto','aldenbrock','bestia','tierra',4,'lobo_salvaje1',False),
 ('cuervo_karmilla','Cuervo de Karmilla','bosque_gris','saboteador','sombra',5,'cuervo_bosque1',False),
 ('sabueso_brasas','Sabueso de brasas','ciudadela','berserker','fuego',13,'asalto_sabueso',True),
 ('serpiente_mareal','Serpiente mareal','ciudadela','saboteador','agua',13,'asalto_serpiente',True),
 ('coloso_raiz','Coloso de raíz','ciudadela','tanque','tierra',14,'asalto_coloso',True),
 ('grifo_tormenta','Grifo de tormenta','ciudadela','arquero','aire',14,'asalto_grifo',True),
 ('dragon_ceniza','Dragón de ceniza','ciudadela','bestia','fuego',12,'asalto_dragon',True),
 ('caballero_zombi','Caballero Zombi','extenia','tanque','sombra',32,None,False),
 ('berto','Berto','ciudadela','monje','tierra',12,'marek1',False),
 ('forastero','Forastero','aldenbrock','oscuro','sombra',50,'forastero_combate',True),
 ('sombra_prota','Sombra interior','continente_olvidado','oscuro','sombra',50,'combate_prota',False),
 ('troll_rocas','Troll de las Rocas','subsuelo','tanque','tierra',14,'troll1',False),
]
for el in ('fuego','agua','tierra','aire','luz'):
    especiales.extend([
      ('espiritu_'+el,'Espíritu de '+el.capitalize(),'templos','mago',el,45,None,False),
      ('deidad_'+el,'Deidad de '+el.capitalize(),'templos','mago',el,65,None,False)])
for eid, nombre, zona, job, elemento, lv, ref, conservar in especiales:
    assert eid not in {r['id'] for r in recursos}
    ruta = imagenes.get(ref) if ref else None
    if eid=='sombra_prota':ruta='game/images/sprites/prota1.png'
    recursos.append({'id':eid,'nombre':nombre,'region':zona,'job':job,'elemento':elemento,
        'nivel':lv,'jefe':eid not in ('berto','caballero_zombi','cuervo_karmilla'),
        'origen':'enemigo de historia existente','fuente_canon':'Escenas .rpy del juego y BESTIARIO_EXTRA',
        'nota_kael':tablas['BESTIARIO_FLAVOR'].get(eid,''),'diseno_referencia':ruta,
        'sprite':ruta if conservar and ruta else None,
        'sprite_estado':'por_revisar' if conservar and ruta else 'pendiente',
        'descripcion_visual':None,'orientacion':'derecha'})
assert len(recursos)==81

# 39 diseños originales: fauna de montaña/subsuelo, mar, bosques, criaturas
# arcanas y máquinas. No son simples cambios de color de una misma silueta.
nuevos = [
 ('cabra_pizarra','Cabra de Pizarra','norte_ciudadela','tanque','tierra',12,
  'Heavy mountain goat quadruped, charcoal wiry fur, overlapping slate plates on shoulders, wide backward curling striated horns, sturdy split hooves and amber eyes. Low braced stance, ochre dust on legs, no equipment.',
  'Las placas de sus hombros parecen parte del risco. Antes de embestir, apoya las cuatro patas y baja la cabeza.'),
 ('lince_cristal','Lince de Cristal','norte_ciudadela','ladron','aire',14,
  'Lean snow lynx, long dark ear tufts, pale gray mottled fur, small translucent quartz blades along spine and cheek fur, short bobbed tail, enormous padded paws and ice blue eyes. Alert spring-ready feline pose, no armor or jewelry.',
  'Sus orejas se mueven antes de que cambie el viento. Los cristales del lomo lo delatan cuando sale al sol.'),
 ('buitre_risco','Buitre del Risco','norte_ciudadela','arquero','aire',13,
  'Large vulture with rust brown layered wings, cream neck ruff, bare dusky mauve head and curved bone-white beak. Half-spread broad wings, powerful talons, small naturally embedded dark stone spurs on shoulders, watchful expression.',
  'No espera a que uno caiga para acercarse. Levanta polvo con las alas y aprovecha la tos para atacar.'),
 ('salamandra_basalto','Salamandra de Basalto','subsuelo','mago','fuego',18,
  'Stocky six-limbed cave salamander, broad blunt amphibian face, matte black basalt plates, restrained orange molten seams between plates, long flattened paddle tail and tiny ember eyes. Low crawling pose, no free flames or surrounding terrain.',
  'La piedra de su piel retiene calor mucho después de que se aleja. Los mineros confunden su respiración con una corriente del horno.'),
 ('armadillo_ocre','Armadillo Ocre','subsuelo','tanque','tierra',16,
  'Compact armadillo beast, domed segmented ochre stone shell with iron-gray joints, narrow long snout, four short digging claws and banded tail. Braced side-three-quarter posture; shell contrasts with soft dark sandy belly.',
  'Cuando se encoge, apenas se distingue de un montón de grava. Golpear el caparazón de frente solo sirve para avisarle.'),
 ('arana_pedernal','Araña de Pedernal','subsuelo','saboteador','tierra',19,
  'Huge cave spider with EXACTLY eight articulated legs, small paired pedipalps, heavy slate abdomen veined with ochre, pale chitin leg tips shaped like flint chisels, cluster of six small amber eyes. Wide poised silhouette, two silk threads attached to abdomen only, no web background.',
  'Sus hilos se pegan al polvo y parecen grietas de la pared. Las patas delanteras buscan el suelo antes de que el resto del cuerpo se mueva.'),
 ('geko_fosil','Geco Fósil','subsuelo','ladron','tierra',17,
  'Large four-legged gecko with bone-white porous skin, visible fossil spiral markings on back, wide adhesive toes, huge round amber eyes, ridged pale tail curling around body. Natural curious yet predatory lizard pose, not a skeleton.',
  'Puede quedarse inmóvil en una pared durante horas. Esos círculos del lomo no son ojos, aunque de lejos lo parecen.'),
 ('escarabajo_cuarzo','Escarabajo de Cuarzo','subsuelo','tanque','luz',20,
  'Massive beetle with six jointed legs, pearly rose-quartz elytra, smoky dark chitin underneath, one forked crystal horn and small forward antennae. Low shield-like body with faceted light catching shell, no emitted aura.',
  'Los faroles se reflejan en su caparazón y engañan sobre dónde está la cabeza. No conviene perseguir el brillo.'),
 ('dragon_falla','Dragón de la Falla','subsuelo','berserker','tierra',35,
  'Ancient subterranean dragon, wingless with four massive clawed legs, long coiled tail, broad crocodilian head, ochre mineral scales, basalt dorsal crown and blunt broken stone horns. Heavily scarred sleeping-rock anatomy, awake low guarding pose, dim amber throat glow. No tunnel or rubble.',
  'La roca alrededor vibra cuando respira. Si sus garras pueden abrir la pared, entiendo por qué los mineros prefieren no buscarlo.'),
 ('mantarraya_veladora','Mantarraya Veladora','mar_abierto','arquero','aire',26,
  'Elegant airborne ocean manta ray, charcoal-blue upper skin, pale silver underside, broad diamond fins with copper-edged tips, trailing thin tail, subtle bioluminescent pale freckles. Curving three-quarter gliding silhouette, fully visible fin span, no water or landscape.',
  'Se desliza sobre las olas como si el aire fuera agua. Cambia de dirección con un movimiento mínimo de las aletas.'),
 ('pez_espada_abismal','Pez Espada Abismal','mar_abierto','berserker','agua',29,
  'Armored swordfish with long flattened ivory bill, dark cobalt ridged scales, tall crescent dorsal fin, silver gill plates and sharp forked tail. Diagonal lunging full body, restrained small amber eyes, no splash or water background.',
  'Su pico deja un corte limpio en la madera. Lo peligroso es la velocidad con que vuelve a cruzar el mismo sitio.'),
 ('anguila_farol','Anguila Farol','mar_abierto','saboteador','luz',27,
  'Long ribbon eel curved in an open S shape, dark indigo smooth skin, coral-red dorsal ribbon, translucent silver fins, single hanging warm amber lure from forehead, small needle teeth. Graceful readable snake-like marine body, no external aura.',
  'La luz frente a su boca parece un farol perdido. Seguirla de noche es una manera rápida de separarse del barco.'),
 ('pulpo_corsario','Pulpo Corsario','mar_abierto','monje','agua',30,
  'Large violet-brown octopus with EXACTLY eight muscular distinct arms, pearl suckers, one intelligent golden eye visible, head protected by scavenged cracked bronze diving bell without symbols. One arm holds driftwood slab as shield, another a simple rusted hook, others curl for movement. Not a human pirate, no hat.',
  'Recoge metal del fondo y lo usa mejor de lo que esperaba. Tiene demasiadas manos para confiarse cuando parece desarmado.'),
 ('medusa_campana','Medusa Campana','mar_abierto','mago','agua',28,
  'Floating bell-shaped jellyfish, translucent milky turquoise dome, visible branching coral-pink internal filaments, six long ribbon oral arms and fine fringe tentacles. Delicate uneven hand-painted rim, small soft internal light, no face or surrounding glow cloud.',
  'Sus filamentos siguen moviéndose aunque el mar esté quieto. Prefiero observarla desde el lado del viento.'),
 ('tortuga_arrecife','Tortuga de Arrecife','caleta_rovena','tanque','agua',23,
  'Ancient sea turtle with four broad leathery flippers, massive cream and teal shell overgrown with small rust pink coral branches and pale barnacles, deep wrinkled olive head, calm amber eyes. Grounded heavy three-quarter stance, no seabed.',
  'Carga un pequeño arrecife en el lomo. Parece tranquila, pero una sola aleta puede apartar a todo el grupo.'),
 ('garza_lancera','Garza Lancera','bosque_costero','arquero','aire',18,
  'Tall ivory coastal heron with long black spear-like beak, slate wing edges, two russet head plumes, thin powerful scaled legs and sharp backward toe claws. One wing half-open and one leg raised in poised striking stance. All toes and feather tips visible, no weapon.',
  'Su pico no falla por casualidad. He visto que primero sigue la respiración de quien tiene enfrente.'),
 ('leon_marino_escarcha','León Marino de Escarcha','bahia_wyndmere','bestia','agua',31,
  'Bulky dark silver sea lion with thick cream neck mane, long ivory upper tusks, frost-edged whiskers, two broad front flippers and joined rear flippers, mottled slate fur. Braced forward roaring pose, small crystalline ice flecks attached to mane only.',
  'El aliento deja escarcha en las cuerdas. Su cuerpo es pesado, pero sobre la cubierta se mueve con una fuerza sorprendente.'),
 ('nautilo_baluarte','Nautilo Baluarte','mar_abierto','tanque','tierra',32,
  'Giant living nautilus with broad spiral ivory shell, aged copper bands naturally patterned around shell, many short dark plum tentacles, one large amber eye, broken shell lip showing pearl interior. Three-quarter low defensive pose, readable spiral silhouette, no mechanical parts.',
  'La espiral resiste golpes que romperían una coraza. Solo asoma los tentáculos cuando cree que ya hemos bajado la guardia.'),
 ('ciervo_espino','Ciervo de Espino','lumenia','guerrero','tierra',33,
  'Lean four-legged dark chestnut stag, long branching thorn antlers with a few dry burgundy leaves, pale chest blaze, vine-wrapped ankles as natural growth, gold eyes. Proud head-low challenging stance, sharp but natural hooves, no armor.',
  'Las ramas de su cornamenta crecen hacia donde menos espacio queda. Cerca de los árboles, es difícil apartarse de su carga.'),
 ('zorro_linternas','Zorro de las Linternas','slevferia','saboteador','luz',36,
  'Small russet fox with four slender paws, huge soot-black ear tips, ONE sweeping bushy tail ending in three pale lantern-shaped luminous seed pods, cream throat and bright amber eyes. Cunning turning pose, small attached natural pods only, no floating orbs.',
  'Las semillas de su cola alumbran como luciérnagas grandes. Cuando se detiene, cuesta saber cuál de esas luces es la que hay que vigilar.'),
 ('oso_colmenar','Oso Colmenar','lumenia','tanque','tierra',34,
  'Massive honey-brown bear with four powerful limbs, thick dark fur, irregular amber wax honeycomb plates across shoulders and back, small worn ears, black muzzle. Heavy upright-forward crouch with foreclaws visible; no swarming insects or honey drips off canvas.',
  'La cera endurecida le protege el lomo. No sé si las colmenas lo eligieron o si él aprendió a llevárselas.'),
 ('polilla_oraculo','Polilla Oráculo','slevferia','mago','aire',38,
  'Giant moth with four broad symmetrical patterned wings, muted ivory and plum eyespots, furry taupe thorax, six tiny articulated legs and feather antennae. Wings open with hand-painted concentric eye designs, no humanoid face or real extra eyes.',
  'Las manchas de las alas parecen mirar en direcciones distintas. Es mejor seguir el cuerpo y dejar de intentar devolverles la mirada.'),
 ('mantis_orquidea','Mantis Orquídea','lumenia','ladron','tierra',35,
  'Large orchid mantis insect, pale ivory chitin, magenta petal lobes on four walking legs, two long serrated folded forelimbs, triangular head with jade eyes and fine antennae. Compact poised predator, exactly six limbs total, no human body or clothing.',
  'La flor que se cierra antes de que la toque probablemente no es una flor. Sus patas delanteras llegan mucho más lejos de lo que aparentan.'),
 ('buho_musgoso','Búho Musgoso','slevferia','arquero','aire',37,
  'Broad ancient owl with moss-gray feather tufts, warm ochre facial disks, huge dark amber eyes, ragged sage feather edges, small barklike shoulder plates. Wings partly extended, two powerful talons visible, alert noble head, no branch perch.',
  'Entre las hojas apenas se ve su cara. El ruido de nuestras botas le basta para saber dónde estamos.'),
 ('tejon_ferromante','Tejón Ferromante','slevferia','monje','tierra',39,
  'Stocky upright anthropomorphic badger, clear black-white striped face, thick gray fur, leather work apron, stone hammer in one hand and open digging claws in other, simple iron bracers and broad feet. Adult sturdy proportions, worn ochre leather, no heraldry or written runes.',
  'Golpea la piedra como si escuchara algo dentro. Sus manos parecen torpes hasta que cambia el martillo de lado.'),
 ('hongo_peregrino','Hongo Peregrino','lumenia','curandero','tierra',34,
  'Walking fungus creature, broad asymmetrical ochre mushroom cap with small plum gills, knotted cream stalk torso, two root legs and two vine arms, deep-set tiny dark eye indentations. Burlap-like natural stalk fibers, leaning slow posture, no clothes or human face.',
  'Lo seguí un rato creyendo que alguien lo llevaba. Las huellas de sus raíces desaparecen casi tan rápido como las hace.'),
 ('centinela_sauce','Centinela de Sauce','slevferia','guerrero','tierra',40,
  'Tall hollow willow guardian with two long root legs, arched bark torso, hanging silver-green willow strands like a hood, thin branch arms, one curved living wood polearm fused to forearm. Face a deep slit with two pale seed eyes; elegant draping silhouette, no carved emblems.',
  'Sus hojas tapan el rostro incluso cuando se inclina. El brazo y el arma crecen de la misma rama.'),
 ('minotauro_alfarero','Minotauro Alfarero','extenia','tanque','tierra',42,
  'Powerful bull-headed minotaur, russet fur, heavy cream horns with one chipped tip, terracotta segmented chest and shoulder armor, linen waist wrap, cracked round ceramic shield in one hand and kiln brick maul in other. Two hoofed legs, adult muscular stance, no symbols.',
  'La armadura está cocida, no forjada. Aun rota, cada placa sigue protegiendo algo; no basta con abrir una grieta.'),
 ('esfinge_marfil','Esfinge de Marfil','extenia','mago','luz',45,
  'Majestic sphinx with adult calm feminine anime face, ochre-gold mane hair, strong ivory lion quadruped body, broad cream owl wings partly folded, copper tail tuft, simple plain chest ornament. Regal challenging pose, fully covered creature anatomy, no crown emblems or text.',
  'Antes de moverse parece estar esperando una respuesta. No pienso averiguar qué ocurre si uno responde sin haber entendido la pregunta.'),
 ('camaleon_vitreo','Camaleón Vítreo','extenia','saboteador','luz',43,
  'Large glass-scaled chameleon with four split-toed feet, high crystalline head casque, individually faceted smoky lavender and amber scales, coiled transparent-looking tail, independently directed large eyes. Angular slow stalking pose, no glow backdrop.',
  'No desaparece: rompe su contorno entre los reflejos. Lo encontré por la sombra que dejó bajo una pata.'),
 ('fenix_ceramica','Fénix de Cerámica','extenia','berserker','fuego',46,
  'Large phoenix bird formed of layered red terracotta and glazed cream feather shards, long copper-red tail feathers, gold eyes and strong dark claws. Wings half-raised with warm light glowing through narrow joints, no surrounding fire, no mechanical gears.',
  'Cuando bate las alas suena como vajilla que se rompe. Las piezas vuelven a encajar antes de tocar el suelo.'),
 ('gargola_carillon','Gárgola del Carillón','extenia','tanque','aire',44,
  'Hunched limestone gargoyle with goatlike horns, two folded bat wings, two thick clawed arms, two digitigrade stone legs and long tail ending in a small plain bronze bell. Cracked marble face with deep dark eyes, weathered moss spots and restrained bronze joints.',
  'La campana de su cola suena antes del golpe. Agradezco el aviso, aunque sospecho que esa no es su intención.'),
 ('duelista_mantis','Duelista Mantis','extenia','guerrero','aire',45,
  'Adult humanoid mantis warrior with dark jade insect head, long antennae, two naturally bladed forearms, four supporting limbs including two armored hands and two digitigrade legs. Ochre lamellar armor and cream waist sash, disciplined fencing posture, six limbs total, no separate swords.',
  'Sus hojas son parte del cuerpo. No necesita buscar el mango después de bloquear; ya está preparando el siguiente corte.'),
 ('hidra_salobre','Hidra Salobre','continente_olvidado','bestia','agua',53,
  'Massive amphibious hydra with EXACTLY three distinct long necks and crocodilian heads, one low charcoal olive four-legged torso, white salt-encrusted back ridges and one long broad tail. Separate readable heads, compact coiled posture, no extra neck stumps.',
  'Las tres cabezas no siempre miran al mismo sitio. La del centro espera mientras las otras obligan a moverse.'),
 ('acechador_pangolin','Acechador Pangolín','continente_olvidado','ladron','sombra',52,
  'Tall lean upright pangolin predator, overlapping dark bronze scales, narrow pointed muzzle, long heavy tapering tail, small pale eyes, long curved foreclaws held like climbing hooks. Two short hind legs, hunched agile silhouette, no armor or clothes.',
  'Las escamas apenas hacen ruido al rozarse. Vi las marcas de sus uñas mucho antes de encontrarlo.'),
 ('escorpion_espejo','Escorpión Espejo','continente_olvidado','saboteador','sombra',54,
  'Obsidian scorpion with EXACTLY eight walking legs, two large articulated pincers and ONE raised segmented tail, polished dark mirrorlike carapace edged in muted violet, amber eyes and pale venom barb. Wide low defensive silhouette, no crystals floating outside body.',
  'Su caparazón devuelve una imagen torcida del que se acerca. La cola se ve mejor mirando el suelo que mirándolo a él.'),
 ('quimera_cuervo','Quimera de Cuervo','continente_olvidado','arquero','aire',55,
  'Original raven-antelope chimera: ONE raven head with long black beak, four lean ungulate legs with dark hooves, charcoal feathered torso, two broad black feather wings, branching bone horns behind head and long narrow tufted tail. Agile side-three-quarter silhouette, no extra heads.',
  'Tiene patas para correr y alas para no respetar los caminos. El pico es lo único que nunca aparta de su objetivo.'),
 ('automata_libelula','Autómata Libélula','quazelia','arquero','aire',59,
  'Mechanical dragonfly automaton, aged brass segmented body, four thin translucent mica wings with fine copper ribs, six folded articulated legs, two small blue glass lens eyes and long steel abdomen. Precise hovering diagonal pose, old fantasy machinery, no modern markings.',
  'El zumbido se corta justo antes de que cambie de altura. Las lentes giran aunque las alas no se muevan.'),
 ('topo_ferreo','Topo Férreo','quazelia','maquinista','tierra',60,
  'Compact mechanical mole, rounded dark iron armored hull, two enormous brass digging forepaws with auger claws, two squat rear feet, blunt conical drill nose, small amber lens eyes and short riveted tail. Heavy low working posture, worn copper seams, no tracks or logos.',
  'Todavía lleva tierra entre las juntas. No sé quién le dio la última orden, pero sigue buscando algo debajo de nuestros pies.'),
]
assert len(nuevos)==39
for eid,nombre,zona,job,elemento,lv,descripcion,nota in nuevos:
    recursos.append({'id':eid,'nombre':nombre,'region':zona,'job':job,'elemento':elemento,
        'nivel':lv,'jefe':eid=='dragon_falla','origen':'diseño original nuevo',
        'fuente_canon':'Autorización de Gerardo: 120 enemigos totales, rasgos animales y fantasía. Distribución propuesta; no activa tramas ni encuentros.',
        'nota_kael':nota,'diseno_referencia':None,'sprite':None,'sprite_estado':'pendiente',
        'descripcion_visual':descripcion,'orientacion':'derecha'})
assert len(recursos)==120 and len({r['id'] for r in recursos})==120
for i,r in enumerate(recursos,1):
    r.update(numero=i,categoria='monstruo o rival / ilustración de bestiario',
        faccion='Según escena existente' if r['origen']!='diseño original nuevo' else 'Fauna, criatura arcana o máquina original; sin afiliación nueva',
        simbolos='Sin banderas, logos ni heráldica nuevos. No inventar emblemas de facciones.',
        maestros=MAESTROS,maestros_revisados=True,
        referencia_revisada=False if r['diseno_referencia'] else True,
        destino_sprite='game/images/enemigos/catalogo120/'+fsid(r['id'])+'-v1.png',
        boceto='game/images/bestiario/bocetos120/'+fsid(r['id'])+'-boceto-v1.png',
        boceto_estado='pendiente',
        entrega='PNG con alpha real, cuerpo completo sin cortes; orientación hacia el equipo rival. Boceto de tinta sepia sobre transparencia, sin página o etiquetas horneadas.')
    if r['sprite']:
        assert (ROOT/r['sprite']).exists(),r['id']
auditoria={'enemigos_regionales':datos['enemigos'],'extras_bestiario':tablas['BESTIARIO_EXTRA'],
    'existentes_distintos':81,'nuevos_distintos':39,'total':120,
    'alias_no_contados':['goblin','lobo','troll','Grifo de avanzada (mismo Grifo de tormenta)','Deidad Suprema (misma deidad, mayor nivel)'],
    'nota':'El inventario cubre también espíritus, deidades, asalto y rivales manuales que no estaban completos en el bestiario.'}
(OUT/'AUDITORIA_INICIAL.json').write_text(json.dumps(auditoria,ensure_ascii=False,indent=2)+'\n')
originales={}
for r in recursos:
    for p in (r['sprite'],r['diseno_referencia']):
        if p:originales[p]=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
(OUT/'CONSERVACION_ORIGINALES.json').write_text(json.dumps(originales,ensure_ascii=False,indent=2)+'\n')
ficha={'fecha':'2026-10-08','modo':'image_gen integrado; una generación por sprite o boceto',
    'alcance':'Completar 120 enemigos distintos con sprite y boceto; conservar diseños vigentes válidos; producir variantes propias para sprites prestados y enemigos sin arte. Solo JH.',
    'orden':'Fondos completados antes de iniciar este catálogo. Revisar contenido adicional del escritorio solo tras completar los 120 sprites y bocetos.',
    'maestros_revisados':MAESTROS,'regla':'docs/arte/REGLA_DORADA_IMAGENES.md',
    'recursos':recursos}
FICHA.write_text(json.dumps(ficha,ensure_ascii=False,indent=2)+'\n')
print('Fichas registradas: 81 enemigos existentes + 39 originales = 120. Arte y notas pendientes de integración.')
