"""Fichas de fondos faltantes: mapa del autor + nodos vivos; no modifica rutas."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
DOC=ROOT/'docs/arte/ciudades_20261011'
DOC.mkdir(parents=True,exist_ok=True)
autor=json.loads(Path('/home/gerardo/Desktop/braviestale-nodos-2026-10-10T05-24-03-796Z.json').read_text())
runtime=json.loads((ROOT/'docs/combate_repertorio_20261011/qa/nodos_runtime.json').read_text())
master=str(ROOT/'docs/arte/BG_CANONICO_CIUDADELA_PLAZA_DIA.png')
identidad='docs/arte/BRAVIESTALE_IDENTIDAD_VISUAL_REGIONAL_v1.md'
regiones={
 'BAL':dict(nombre='Puerto Ballenar',logo='puerto_ballenar_opciones_ABC.png',seleccion='B',lore='ballenar',direccion='A large working medieval trade port. Stone quays, timber beams, practical cream-plastered buildings, deep-water sailing ships. Navy blue, subdued sea-teal, warm cream and aged brass. Commerce and seafaring, not a castle capital.'),
 'ROV':dict(nombre='Caleta Rovena',logo='caleta_rovena_opciones_ABC.png',seleccion='C',lore='rovena',direccion='A small cold sheltered northern coastal town. Low sturdy gray-stone walls, dark slate roofs, weathered pine timber, protected rocky coves. Petroleum green, sage, cream, rock gray. Practical, quiet, wind-protected; smaller and colder than Ballenar.'),
 'WYN':dict(nombre='Bahía Wyndmere',logo='bahia_wyndmere_opciones_ABC.png',seleccion='B',lore='wyndmere',direccion='A warmer southern coastal adventurer town, lively and wind-swept. Cream masonry and dark timber, irregular harbor lanes and sailing repair craft. Charcoal, very dark petroleum teal, aged gold and warm cream, a few cool marine accents. Mobile and adventurous, not a giant city.'),
 'LUM':dict(nombre='Lumensia',logo='lumensia_opciones_ABC.png',seleccion='C',lore='lumensia',direccion='A southern sacred city of learning, gardens and spiritual knowledge. Ivory stone, graceful tall pointed arches, calm courtyards, light blue-gray textiles and subtle old-gold trim. Humane, luminous and contemplative. Keep its local Temple of Wind: regional light identity does not change its elemental doctrine.'),
 'SLV':dict(nombre='Slevferia',logo=None,seleccion=None,lore='slevferia',direccion='An ancient elven home at the boundary of the physical and spiritual worlds. Architecture gently follows living trees and pale curved stone, sacred geometric inlays and subtle spiritual light. Natural leaf greens, ivory, wood browns, restrained misty turquoise. Elf-made, dignified, quiet, not human military heraldry or a generic fairy forest.'),
 'EXT':dict(nombre='Extenia',logo=None,seleccion=None,lore='extenia',direccion='A disciplined northern militarist city, relatively more modern than the medieval starting towns. Ordered squared stone buildings, iron-framed glazing, sober metal fittings, broad planned streets and proto-industrial magical engineering. Gray stone, dark iron, restrained cream and warm bronze. Not a futuristic electronic metropolis; royal court and weapons workshops remain recognizable.'),
 'QAZ':dict(nombre='Quazelia',logo=None,seleccion=None,lore='quazelia',direccion='An isolated small technological continent using spiritual circuits. Futuristic modular white and warm-gray architecture, clean copper-bronze joints, a few restrained luminous turquoise lines, glass and gardens. Hand-painted fantasy technology, humane and inhabited; not photoreal cyberpunk, not medieval heraldry.'),
}
servicios={
 'registro':('interior','A local reception and registration hall, a wooden clerk counter to one side, shelves of bound ledgers, small folded maps and a waiting bench. Clear walking space; no readable writing.'),
 'oficina':('interior','A civic reception office, a low consultation desk, modular archive drawers and two seats; records and a clean public waiting area. No readable screen text.'),
 'archivo':('interior','A regional archive and request room, book shelves framing a quiet consultation counter, scroll cases and modest study tables. It is not a temple or a royal throne hall.'),
 'boticaria':('interior','A small apothecary with orderly bottles, linen bandages, herb bundles and a consultation counter set to one side. Include a discreet treatment cot, no modern medical logos.'),
 'taberna':('interior','A lived-in local tavern, worn tables at the edges, a curved serving counter, mugs, hanging lanterns, a warm hearth and clean central floor. Empty of people, no readable signs.'),
 'comedor':('interior','A communal dining room, practical shared tables at the sides, a serving counter and trays, bright gentle artificial light. Empty of people, clear central walking floor.'),
 'mesa_comun':('interior','An elven communal meal hall around living timber supports, low tables at the sides, pottery and simple fruit bowls, a quiet shared hearth. No throne or ostentatious banquet.'),
 'muelle':('exterior','A working waterfront dock: quay and mooring posts, coils of rope and a few crates at the edges, the sea and ships beyond. Open foreground promenade for character sprites, no people.'),
 'embarcadero':('exterior','A sheltered rocky-cove landing pier, sturdy narrow wooden pontoons, low mooring walls, a few fishing boats and cold water. Open paved foreground with room to stand.'),
 'varadero':('exterior','A ship repair slipway beside a southern bay, a wooden sailboat hull on supports in the background, tools and ropes at the sides, clear walking ground in front.'),
 'posada':('interior','A modest guest-house common room, beds glimpsed through an inner doorway, a small reception table, tidy blankets and simple furniture at the edges. Clear floor, no residents painted in.'),
 'herreria':('interior','A functional local forge, anvil to the side, banked glowing furnace, neatly arranged blades, tools and metal stock on racks. No smith painted in, clear central workspace.'),
 'taller':('interior','A local craft and repair workshop, workbenches at the sides, neatly sorted tools and components, a clear central floor. The tools and architecture match the region, no workers painted in.'),
 'templo':('interior','A quiet local place of worship, regional arches and a modest altar at the rear, seating to the sides and clear central floor. No real-world religion logos, no national flags.'),
 'templo_tierra':('interior','A shrine to Earth, stone altar, geometric mineral forms and moss-green accent textiles; sturdy cold-coast masonry. Quiet, inhabited, not ruined; no people.'),
 'recinto_aire':('interior','An elven sacred Air sanctuary inside living-wood arches, light suspended ribbons, pale curved stone, a subtle spiral floor inlay and quiet spiritual glow. No national flags.'),
 'memorial':('interior','A technological memorial hall with modest abstract stone-and-metal remembrance forms, restrained luminous lines, seating at the sides and a quiet reflection niche. No readable names or invented royal insignia.'),
 'camino':('exterior','A walkable path leaving the city edge, regional houses visible behind and the local landscape ahead, two clear route openings, low fences and a few plants at the edges. Clear foreground.'),
 'exterior':('exterior','A wild outer boundary outside the town, a visible return path and local coast or woodland landscape beyond. Clear foreground terrain for battles, no enemies or people painted in.'),
}
custom={
 'bal_consejo':('interior','A practical maritime council chamber, round meeting table and maps of coastal trade on a wall, ledgers, shuttered windows and brass lanterns. Not a royal throne.'),
 'bal_senales':('exterior','A maritime signal lookout on a stone headland above Ballenar harbor, a simple beacon brazier and coiled signal rope, a view over deep water. No signal flags or invented logos.'),
 'rov_tejidos':('interior','A small fabric shop, bolts of sage and petroleum-green cloth, a sewing table, folded disguises and a plain full-length mirror at the side; clear floor, no mannequins resembling people.'),
 'rov_reunion':('interior','A modest back-room meeting hall concealed among a cold coastal town, benches, a small lectern, folded cloth and a discreet rear exit. Sober and plausible, no obvious cult branding.'),
 'rov_salida_trasera':('exterior','A narrow but walkable rear alley between cold-coast stone houses, a modest back door, rain gutter, sage shutters and a glimpse of the rocky harbor. No sinister blood or enemies.'),
 'rov_casa_wren':('interior','A modest family home for Wren and Ralf: a simple shared living room with a small treatment corner, clean linen, books and a bowl of herbs, worn but cared-for furniture. No family members in the painting.'),
 'rov_pasarela':('exterior','A wooden walkway along coastal storehouses above a protected rocky inlet, weathered beams and rope railings, crates at the edges, clear route across the foreground.'),
 'wyn_casa_orin':('interior','The practical family home of Orin and Marek: dark wooden furniture, a few sailing keepsakes, a repaired travel pack and simple table near a warm hearth. No characters, no flags.'),
 'wyn_rompeolas':('exterior','A robust stone breakwater extending toward a southern bay, wind-driven waves and dark rock, a small discreet path leading toward old coastal structures. Broad flat foreground.'),
 'wyn_base_entrada':('interior','An entrance vestibule to a hidden sect base inside old coastal masonry; heavy timber door, muted wall lamps and a guarded-looking empty checkpoint. No national flags or invented cult emblems.'),
 'wyn_base_depositos':('interior','An underground storage room of the hidden sect base, crates and barrels against damp masonry, folded cloth, a small inventory desk and a clear aisle. Warm low lamps, no people.'),
 'wyn_base_celdas':('interior','A hidden sect detention corridor in coastal stone, barred cell doors on both sides, blankets visible inside, subdued lamps and a clear center aisle. No prisoners painted in, no gore.'),
 'wyn_base_laboratorio':('interior','Morwena’s hidden chamber beneath the coastal sect base, an eerie but restrained ritual-and-research space with a stone workbench, sealed vessels and subtle magical conduits. No Morwena, no blood, no invented heraldry.'),
 'lum_casa_elyra':('interior','Elyra’s inherited house in Lumensia, a calm ivory-stone living room, graceful wood furniture, modest books and a personal travel chest, muted blue-gray curtains. Unoccupied, no flags.'),
 'lum_cementerio':('exterior','A peaceful sacred-city cemetery, modest pale stone grave markers among cypress and flowering shrubs, a broad garden path and ivory city roofs beyond. No readable names, no zombies.'),
 'lum_jardin':('exterior','A quiet garden of ivory courtyards, light-blue flowering plants, shade trees, a small shallow water basin and connected paths. Open paving in the foreground, no national flags.'),
 'slv_alindras':('interior','Alindras’s modest elven priestess consultation room, a pale wood table, medicinal plants and delicate sacred geometry, living tree supports and soft spiritual light. No Alindras painted in, no hospital machinery.'),
 'slv_canal':('exterior','A narrow clean artisan canal through elven living-tree architecture, pale stone footbridges, wood workshops and a clear paved promenade. Gentle spiritual reflections, no human military banners.'),
 'ext_palacio_patio':('exterior','An ordered royal palace approach courtyard, squared stone facade and iron-framed gate, disciplined paving and clipped trees. More modern and institutional than Ciudadela; no national emblem.'),
 'ext_guardia':('interior','A palace guard checkpoint room with organized weapon racks, a control desk, a heavy inner door and a broad clear passage. Empty, no guards painted in.'),
 'ext_corredor':('interior','A long disciplined palace corridor, regular squared piers, sober cream walls and bronze lamps, doors at intervals and a clear central path. Restrained royal detail, not ornate fairy castle.'),
 'ext_laboratorio':('interior','Destigio’s palace research laboratory, magical apparatus and sealed glass vessels on side benches, brass and iron fittings, orderly records and a clear central floor. Menacing research without gore; no living people.'),
 'ext_salon_rey':('interior','A sober militarist royal audience hall, geometric stone piers, a simple raised throne at the rear, narrow rugs and formal bronze lighting. No king or guards, no invented coats of arms.'),
 'ext_calabozo':('interior','An old palace dungeon with secure iron bars, a plain cot inside a cell, stone vaults and restrained lamps. Clear empty corridor, no prisoners or gore.'),
 'ext_pasaje':('interior','A narrow service passage in the royal palace, plain doors and a small maintenance shelf, sober walls and low bronze lamps. A believable route apart from the formal corridor.'),
 'ext_cloacas':('interior','A royal-city drainage tunnel, a narrow shallow water channel, wide walkable side ledges, old masonry and dim wall lamps. No modern subway pipes or sewer monsters.'),
 'ext_salida_cloacas':('exterior','A drainage outlet emerging beside a discreet small royal-city embarkation quay, iron grate at one side, old stone steps and water beyond. The passage and landing must be plausible connected spaces.'),
 'qaz_hangar':('interior','A flight-school hangar of spiritual-circuit technology, one small original fantasy aircraft parked far at the side, maintenance tables and a broad clear floor. No real-world military jet, no readable interface text.'),
 'qaz_costa':('exterior','An isolated technological coast where a shipwreck washed ashore: pale sand, a few scattered timber fragments, restrained modular structures in the distance and clear foreground. No dead bodies or people.'),
 'qaz_puesto':('interior','A humane technological reception and assistance post, a neat desk, modular seats, a first-aid niche and soft cyan spiritual-circuit accents. No surveillance propaganda or readable signage.'),
 'nuevo_bal_1':('interior','A modest harbor betting house, wooden game tables, a small payout counter and coins in trays. Medieval games, no modern casino machines or neon text.'),
 'nuevo_rov_1':('exterior','A quiet northern coastal cemetery, gray-stone markers, sage plants and low protective stone walls, rocky bay beyond. No readable names, no ghosts.'),
 'bal_boticaria_copia_1':('interior','A modest premodern harbor hospital corridor, cream linen curtains over treatment niches, wooden benches, clean bandage baskets, warm lanterns and a clear aisle. No modern medical machines or red-cross logo.'),
 'bal_boticaria_copia_1_copia_1':('interior','The lower storeroom of the same premodern hospital, dry stone vault, neat medicine and linen shelves, a descending stair and quiet warm lanterns. No prison or laboratory equipment.'),
 'bal_boticaria_copia_1_copia_1_copia_1':('interior','A concealed sect-used room attached to the harbor hospital basement, ordinary medicine stores giving way to sealed research vessels and a discrete locked inner door. Subtle secret, no invented cult symbols or bodies.'),
 'nuevo_cont_principal_2':('exterior','The outer gate of the royal castle, disciplined iron-and-stone checkpoint within the militarist northern city, broad walkway and side guard niches. No painted guards or flags.'),
 'nuevo_cont_principal_3':('exterior','An orderly military training courtyard inside the northern city, squared stone barracks, empty drill area, practice racks to the side. No army painted in, no national flags.'),
 'nuevo_cont_principal_3_copia_1':('interior','A military base common room, a simple equipment counter, benches, tidy gear lockers and squared windows with opaque shutters. Empty, no soldiers or national flags.'),
 'nuevo_cont_principal_4':('interior','A small premodern city theater, empty wooden stage behind a simple proscenium, restrained curtains, bench seating to the sides and a clear foreground. No cinema screen or modern lights.'),
 'nuevo_cont_principal_5':('interior','A practical city clothing boutique, neatly hung coats and folded cloth, a side fitting mirror and sewing desk, no mannequin figures or readable labels. No modern shopping mall.'),
 'ext_guardia_copia_1':('interior','A modest palace service bedroom, plain bed, worn wooden storage chest, folded clean linen and a small stool, functional stone-and-plaster room. No luxurious royal bed or people.'),
 'ext_guardia_copia_1_copia_1':('interior','A carefully ordered palace armory, racks of swords, axes, bows and spears placed along the walls, one repair bench, empty central floor. No soldiers, no legendary oversized weapons.'),
 'ext_guardia_copia_1_copia_1_copia_1':('interior','The prince’s modestly luxurious palace bedroom, disciplined architecture, a well-made bed, desk with closed books, coat stand and restrained fabric accents. No characters, no national emblems.'),
 'ext_guardia_copia_1_copia_1_copia_1_copia_1':('interior','The king’s private palace bedroom, sober elevated bed, dark wooden furnishings, a small adjoining wash niche and restrained bronze lamps. More formal than the prince room but not a throne hall; no people.'),
}
for mid,nombre,elemento in [('slv_muelle_copia_1','Agua','water and still reflective pools'),('slv_muelle_copia_2','Sombra','shadow and quiet veils'),('slv_muelle_copia_3','Tierra','earth and living stone'),('slv_muelle_copia_3_copia_1','Viento','air and gently suspended ribbons'),('slv_muelle_copia_3_copia_2','Luz','light and a restrained sacred glow')]:
    custom[mid]=('interior',f'A distinct elven temple of {nombre}, sacred living-wood architecture and pale curved stone; doctrine represented by {elemento}. Simple altar at rear, clear center aisle. Not a human church, no national emblem, no characters.')

mapas={m['id']:m for m in autor['datos']['mapas']}
lista=[];audit=[];ids_vistos=set()
for reg in regiones:
    ids=set(mapas[reg]['posiciones'])
    if reg=='EXT': ids.update(mapas['PALACIO']['posiciones']);ids.update(i for i in mapas['CONT_PRINCIPAL']['posiciones'] if i.startswith(('ext_','nuevo_cont_principal_')) and i!='nuevo_cont_principal_1')
    if reg=='BAL': ids.update(i for i in mapas['CONT_ISLAS']['posiciones'] if i.startswith('bal_boticaria_copia'))
    if reg=='WYN': ids.update(mapas['BASE']['posiciones'])
    if reg=='SLV': ids.update(i for i in mapas['CONT_LUMENSIA']['posiciones'] if i.startswith('slv_muelle_copia'))
    for nid in sorted(ids):
        if nid in ids_vistos: continue
        ids_vistos.add(nid)
        n=runtime.get(nid,autor['datos']['nodos'].get(nid,{}))
        bg=runtime.get(nid,{}).get('bg')
        base={'BAL':'bg_puerto_ballenar','ROV':'bg_caleta_rovena','WYN':'bg_bahia_wyndmere','LUM':'bg_lumenia','SLV':'bg_slevferia','EXT':'bg_extenia','QAZ':'bg_quazelia'}[reg]
        # Un fondo específico existente se conserva; el fondo de plaza compartido no sirve para los interiores.
        plaza=reg in mapas and nid in ('puerto_ballenar','caleta_rovena','bahia_wyndmere','lumenia','slevferia','extenia','qaz_plaza')
        if plaza or (bg and bg!=base and nid not in custom):
            audit.append(dict(id=nid,region=reg,estado='fondo específico existente conservado',bg=bg));continue
        if nid.startswith('ext_pasaje_copia'):
            audit.append(dict(id=nid,region=reg,estado='mismo pasaje de servicio',reutiliza='ext_pasaje'));continue
        if nid in custom: tipo,escena=custom[nid]
        else:
            suf=nid.split('_',1)[1] if '_' in nid else ''
            if suf not in servicios: raise ValueError((nid,suf,'Falta ficha específica'))
            tipo,escena=servicios[suf]
        r=regiones[reg]
        refs=[master]
        if r['logo']: refs.append(str(ROOT/'docs/arte/identidad_regional_20261011/referencias'/r['logo']))
        prompt=(f'Use case: illustration-story. Asset: an original 16:9 RenPy visual novel exploration background, 1536x864 or similar wide landscape. Region: {r["nombre"]}. '+
                f'Scene: {escena} Regional direction: {r["direccion"]} '+
                'Style: match ONLY the broad watercolor/anime painting technique of image 1, soft visible broad brushwork, medium-low detail, simplified clean shapes, warm readable narrative illustration. No photographic textures, micrograin, stippling, gritty noise, digital 3D or sharp vector flatness. Do not copy Ciudadela buildings, blue-gold flags or fleur symbols from the style master. '+
                ('The emblem sheet is a palette reference only, option '+r['seleccion']+'. No emblem or flag is needed in this scene. ' if r['logo'] else 'There is no approved national emblem for this region: paint no invented flags, logos or coats of arms. ')+
                ('Lighting: a consistently lit enclosed interior, warm lamps or soft spiritual illumination, no visible outdoor sky; shutters/opaque curtains if any windows. ' if tipo=='interior' else 'Lighting: clear natural daytime appropriate to this regional climate. ')+
                'Composition: eye-level wide shot, plausible architecture and perspective; keep the central/lower 40 percent mostly clear walking ground for full-body sprites and dialogue UI. Place props at sides and architectural focal details in the upper background. No people, creatures, UI, text, watermark, lettering, grids, contact sheets or borders. Single complete scene, not a collage.')
        ficha=dict(id=nid,nombre=n.get('nombre',nid),region=reg,categoria='fondo',tipo=tipo,constante=tipo=='interior',fuentes=[identidad,'docs/wiki_lore/regiones/'+r['lore']+'.md',str(Path('/home/gerardo/Desktop/braviestale-nodos-2026-10-10T05-24-03-796Z.json'))],bg_anterior=bg,existente_en_juego=nid in runtime,conexiones=n.get('conexiones',{}),logo=r['logo'],seleccion=r['seleccion'],banderas=0,emblema_ausente='No corresponde en este recinto; identidad regional revisada.' if r['logo'] else 'Sin emblema final aprobado: no se inventa.',referencias=refs,prompt=prompt,archivo='game/images/bg/ciudades_20261011/'+nid+'-dia-v1.png',archivo_noche=None if tipo=='interior' else 'game/images/bg/ciudades_20261011/'+nid+'-noche-v1.png',estado='ficha completa; generación pendiente')
        lista.append(ficha)
        audit.append(dict(id=nid,region=reg,estado='pendiente de fondo propio',bg=bg))
(DOC/'FICHAS_Y_PROMPTS.json').write_text(json.dumps(lista,ensure_ascii=False,indent=2)+'\n')
(DOC/'AUDITORIA.json').write_text(json.dumps(dict(fuente_mapa=autor['guardado'],advertencia='La transcripción 05:46 fue una revisión parcial; se conserva exportación íntegra 05:24 y cambios posteriores del autor. Solo fondos, sin modificar rutas ni introducir misiones de nodos propuestos. No se localizaron países reales/épocas concretas adicionales: usar canon regional escrito, sin inventar equivalencias.',nodos=audit),ensure_ascii=False,indent=2)+'\n')
print('Fondos propios:',len(lista),'exteriores con noche:',sum(not f['constante'] for f in lista),'conservados o pasajes compartidos:',len(audit)-len(lista))
