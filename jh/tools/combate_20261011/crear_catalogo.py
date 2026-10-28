"""Catálogo declarativo, reproducible; IDs antiguos conservados para combos/guardadas."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
catalogo = {"companeros": {}, "dones": {}}

def skill(i, n, lv, mp, tipo, desc, **kw):
    return dict(id=i, nombre=n, nivel=lv, mp=mp, tipo=tipo, descripcion=desc, repertorio=True, **kw)

def buff(i,n,lv,mp,estado,desc,**kw):
    return skill(i,n,lv,mp,"apoyo",desc,efecto=estado,**kw)

def tecnica(i,n,lv,mp,desc,**kw):
    return skill(i,n,lv,mp,"tecnica",desc,fisica=True,**kw)

def ladder(ids, names, elemento, estados, niveles=(1,16,32,50), poderes=(12,23,34,48)):
    result=[]
    for j,(i,n,lv,p,est) in enumerate(zip(ids,names,niveles,poderes,estados)):
        grado = (1,2,2,3)[j]
        area = j == 2
        mp = (4,10,20,18)[j]
        mul = (1.,1.65,1.65,2.3)[j]
        result.append(skill(i,n,lv,mp,"ofensiva",f"Daño {elemento}, grado {grado}. " + ("Todos los rivales." if area else "Un rival."), elemento=elemento,poder=p,estado=est,area=area,multiplicador=mul))
    for base,j,lv in [(result[0],0,8),(result[3],3,58)]:
        result.append(dict(base,id=base['id']+'_area',nombre=base['nombre']+' · área',nivel=lv,mp=12 if j==0 else 34,area=True,descripcion=f"Grado {1 if j==0 else 3}: mismo daño por objetivo, todos los rivales; mayor gasto de PM."))
    return result

catalogo['companeros']['dorian']=ladder(['guijarro','piedra_filosa','temblor','avalancha'],['Guijarro','Piedra Filosa','Temblor','Avalancha'],'tierra',['pesado','pesado','aturdido','paralisis'],(1,18,34,52),(10,18,28,42)) + [
 buff('bendicion_roca','Bendición de Roca',12,5,'coraza','Un aliado: defensa física y mágica +25%, tres acciones.'),
 buff('d_cubrir','Cubrir',5,2,'cubrir','Dorian intercepta la mitad del daño directo de aliados; tres acciones propias.',solo_self=True,fisica=True),
 tecnica('d_romper','Romper guardia',9,3,'Un golpe; retira la guardia y reduce la defensa.',rompe=True,estado='vulnerable',prob=.8),
 buff('d_bastion','Bastión',24,8,'coraza','Protege a todos con Coraza.',area=True),
 tecnica('d_barrido','Barrido pesado',36,9,'Golpe físico a todos, 75% de potencia.',area=True,multiplicador=.75),
 buff('d_provocar','Desafío',15,3,'provocar','Tres acciones: los rivales comunes prefieren atacar a Dorian.',solo_self=True,fisica=True),
 buff('d_temple','Temple de acero',44,8,'claridad','Limpia confusión y protege de ella durante tres acciones.',solo_self=True,limpia=['confusion','ceguera']),
 tecnica('d_muro','Golpe de contención',56,12,'Golpe fuerte y 65% de frenar al enemigo.',multiplicador=1.7,estado='pesado',prob=.65),
]
catalogo['companeros']['mira']=ladder(['chorro','lanza_hielo','marea','cero_absoluto'],['Chorro','Lanza de Hielo','Marea','Cero Absoluto'],'agua',['mojado','frio','frio','congelado'],(1,18,34,54)) + [
 skill('cura','Curación',5,5,'cura','Un aliado: curación moderada.',poder=18),
 skill('m_cura_area','Lluvia reparadora',12,10,'cura_grupo','Curación menor para todos los aliados vivos.',poder=18),
 skill('cura_mayor','Curación Mayor',28,10,'cura','Un aliado: curación potente.',poder=40),
 buff('escudo_agua','Escudo de Agua',22,8,'escudo','Un aliado: defensa física +35% durante tres acciones.'),
 skill('purificar_agua','Agua Serena',20,9,'limpia','Limpia estados negativos de un aliado.'),
 skill('m_descongelar','Deshielo',9,3,'limpia','Quita frío/congelación/quemadura; no cura veneno.',limpia=['frio','congelado','quemadura','incendio']),
 skill('m_espejo','Niebla del lago',38,10,'debuff','Ciega a todos: tres acciones.',estado='ceguera',area=True,prob=.65),
 skill('m_marea_vital','Marea vital',44,20,'cura_grupo','Tras el arco de Miranda: curación fuerte del grupo.',poder=40,requiere='mira_madre_curada'),
 skill('m_hielo_preciso','Hielo certero',42,14,'ofensiva','Tras Miranda: daño de hielo fuerte y 60% de frío.',elemento='agua',poder=40,multiplicador=1.9,estado='frio',chance_bonus=.4,requiere='mira_madre_curada'),
]
catalogo['companeros']['theron']=ladder(['chispa','bola_fuego','lanzallamas','infierno'],['Chispa','Bola de Fuego','Lanzallamas','Infierno'],'fuego',['calor','quemadura','quemadura','incendio'],(1,16,30,52),(14,25,36,52)) + [
 skill('cañon_eter','Cañón de Éter',38,12,'ofensiva','Daño sin elemento; no se absorbe por afinidad.',poder=34,no_elemental=True,multiplicador=1.5),
 skill('analizar','Analizar',5,2,'analizar','Revela resistencias, estados inmunes y táctica; la ficha de primer encuentro permanece oculta.'),
 buff('sobrecarga','Sobrecarga',22,6,'foco','Próximo hechizo ofensivo +40%; tres acciones para usarlo.',solo_self=True),
 skill('t_disipar','Disipador',12,4,'disipa','Retira hasta tres beneficios del rival y cancela una carga mágica.'),
 buff('t_acelerar','Ajuste del reloj',28,10,'prisa','Un aliado: vuelve antes a la cola, tres acciones.'),
 skill('t_meteoro','Núcleo astral',60,40,'ofensiva','Gran daño sin elemento a todos; alto gasto, no es su definitiva.',poder=58,no_elemental=True,area=True,multiplicador=2.5),
]
catalogo['companeros']['elyra']=ladder(['rafaga','cuchilla_viento','torbellino_elyra','huracan'],['Ráfaga','Cuchilla de Viento','Torbellino','Huracán'],'aire',['mareo','desorientado','desorientado','confusion'],(1,24,34,50)) + [
 skill('marca_cazadora','Marca de Cazadora',10,5,'debuff','Reduce defensa y aumenta daño físico recibido durante tres acciones.',estado='vulnerable',prob=.8),
 skill('viento_torpe','Viento Torpe',16,7,'debuff','Reduce fuerza física, tres acciones.',estado='debilidad',prob=.8),
 skill('niebla','Niebla',8,5,'debuff','Ceguera durante tres acciones; más fallos físicos.',estado='ceguera',prob=.8),
 skill('cura_silvestre','Brisa reparadora',32,9,'cura','Curación pequeña; inferior al agua y a la luz.',poder=12),
 tecnica('e_veneno','Flecha venenosa',12,4,'Un golpe y 75% de veneno por tres acciones.',estado='veneno',prob=.75,armas=['proyectil']),
 tecnica('e_silencio','Flecha selladora',20,5,'Un golpe y 75% de silencio, tres acciones.',estado='silencio',prob=.75,armas=['proyectil']),
 tecnica('e_piernas','Disparo a las piernas',28,6,'Golpe y 80% de ralentizar, tres acciones.',estado='pesado',prob=.8,armas=['proyectil']),
 skill('e_dormir','Canción del viento',38,9,'debuff','65% de sueño durante dos acciones; un golpe físico despierta.',estado='sueno',prob=.65,turnos=2),
 buff('e_prisa','Corriente favorable',46,20,'prisa','Prisa para todos los aliados, tres acciones.',area=True),
 skill('e_barrido','Viento claro',54,18,'limpia','Limpia estados negativos de todos los aliados vivos.',area=True),
]
catalogo['companeros']['wren']=[
 skill('cura_luz','Luz Restauradora',1,5,'cura','Curación individual especializada.',poder=25),
 skill('w_cura_area','Luz compartida',8,10,'cura_grupo','Curación menor de todos los vivos.',poder=25),
 skill('w_cura_mayor','Luz Mayor',26,14,'cura','Curación fuerte de un aliado.',poder=50),
 skill('cura_total','Gran Curación',42,26,'cura_grupo','Curación fuerte del grupo.',poder=50),
 skill('w_plenitud','Plenitud',56,38,'cura','Cura toda la vida de un aliado vivo.',poder=100,cura_total=True),
 skill('w_plenitud_area','Plenitud compartida',60,62,'cura_grupo','Cura toda la vida del grupo vivo; no revive.',poder=100,cura_total=True),
 skill('fenix','Resurrección',18,14,'revivir','Reanima un aliado con 25% PV; Fénix sigue siendo exclusiva del arco.',poder=25),
 skill('w_resurgir','Resurgir',52,36,'revivir','Reanima un aliado con todos sus PV; objetivo único.',poder=100),
 buff('regenerar','Regeneración',16,7,'regeneracion','Un aliado regenera 5% PV por acción, tres acciones.'),
 skill('purificacion','Purificación',12,8,'limpia','Limpia estados negativos de un aliado.'),
 buff('bendicion','Bendición',34,10,'bendicion','Un aliado: magia y curación +20%, tres acciones.'),
 buff('santuario','Santuario',50,16,'santuario','Todos: daño mágico recibido -25% durante tres acciones.',area=True),
 buff('w_escudo','Protección',5,5,'escudo','Un aliado: defensa física +35%, tres acciones.'),
 buff('w_prisa','Prisa',24,10,'prisa','Un aliado: adelanta acciones durante tres acciones.'),
 skill('w_disipa','Disipar',38,8,'disipa','Elimina beneficios del rival y corta su carga mágica.'),
 buff('w_claridad','Claridad',46,12,'claridad','Limpia confusión/ceguera y bloquea nuevas confusiones, tres acciones.',area=True,limpia=['confusion','ceguera']),
]
catalogo['companeros']['sable']=[
 skill('polvo_ojos','Polvo a los Ojos',1,0,'debuff_fisico','65% de ceguera por tres acciones; acción física, sin magia.',estado='ceguera',fisica=True,prob=.65),
 skill('golpe_nervio','Golpe al Nervio',30,0,'debuff_fisico','65% de parálisis, tres acciones.',estado='paralisis',fisica=True,prob=.65),
 skill('marca_mortal','Marca Mortal',46,0,'debuff_fisico','65% de vulnerabilidad, tres acciones.',estado='vulnerable',fisica=True,prob=.65),
 tecnica('s_precision','Golpe preciso',5,2,'Un golpe físico que no falla por ceguera o evasión.',certero=True),
 tecnica('s_doble','Doble filo',12,4,'Dos golpes al 65% de potencia cada uno.',golpes=2,multiplicador=.65),
 tecnica('s_critico','Punto vital',22,6,'Un golpe crítico al 150%, si acierta.',critico=True),
 tecnica('s_barrido','Barrido de hacha',34,9,'Daño a todos al 80%: exige hacha o maza.',area=True,multiplicador=.8,armas=['impacto','mazas']),
 tecnica('s_cuatro','Cuatro cortes',50,14,'Cuatro golpes de 55% cada uno; exige espada.',golpes=4,multiplicador=.55,armas=['corte']),
 buff('s_pasos','Pasos ligeros',16,4,'vuelo','Evasión física +20% durante tres acciones.',solo_self=True,fisica=True),
 tecnica('s_desarmar','Desarmar',40,8,'Golpe débil, rompe guardia y quita Fuerza.',multiplicador=.8,rompe=True,disipa=['fuerza'],armas=['corte','punzante','manolimpia']),
 tecnica('s_punteria','Disparo doble',56,12,'Dos tiros certeros al 95%, exige arco.',golpes=2,multiplicador=.95,certero=True,armas=['proyectil']),
]

for el, ids, names, states in [
 ('fuego',['p_llama','p_bola','p_lanzallamas','p_infierno'],['Llama','Bola de Fuego','Lanzallamas','Infierno'],['calor','quemadura','quemadura','incendio']),
 ('agua',['p_agua','p_hielo','p_marea','p_cero'],['Chorro','Lanza de Hielo','Marea','Cero Absoluto'],['mojado','frio','frio','congelado']),
 ('tierra',['p_roca','p_piedra','p_temblor','p_avalancha'],['Roca','Piedra Filosa','Temblor','Avalancha'],['pesado','pesado','aturdido','paralisis']),
 ('aire',['p_rafaga','p_cuchilla','p_tornado','p_huracan'],['Ráfaga','Cuchilla de Viento','Tornado','Huracán'],['mareo','desorientado','desorientado','confusion']),
 ('luz',['p_destello','p_rayo','p_juzgar','p_holy'],['Descarga','Rayo','Tormenta eléctrica','Relámpago mayor'],[None,None,None,None]),
 ('sombra',['p_sombra','p_garra','p_drenar','p_vacio'],['Sombra','Garra Umbría','Drenar Vida','Vacío'],['vulnerable','vulnerable','maldicion','eclipse']),
]:
    lista=ladder(ids,names,el,states,(1,18,34,54))
    if el=='luz':
        for m in lista: m['naturaleza']='rayo'
    if el=='sombra':
        for m in lista:
            if m['id']=='p_drenar': m['drenaje']=.35
    catalogo['dones'][el]=lista

extra={
 'fuego':[buff('p_fuerza','Avivar fuerza',10,5,'fuerza','Un aliado: ataque físico +30%, tres acciones.'),tecnica('p_espada_ardiente','Filo ardiente',24,7,'Golpe físico con 65% de quemadura; no cambia el Don.',estado='quemadura',prob=.65),buff('p_foco','Concentrar llama',40,8,'foco','Próxima magia +40%; usar dentro de tres acciones.',solo_self=True)],
 'agua':[skill('p_empozar','Empapar',10,5,'debuff','80% de Mojado: peor evasión durante tres acciones.',estado='mojado',prob=.8),buff('p_escudo_agua','Velo de agua',24,7,'escudo','Un aliado: defensa física +35%, tres acciones.'),skill('p_deshielo','Deshielo',40,6,'limpia','Limpia frío y congelación de un aliado.',limpia=['frio','congelado'])],
 'tierra':[buff('p_coraza','Piel de piedra',10,5,'coraza','Un aliado: defensa física/mágica +25%, tres acciones.'),skill('p_arena','Arena cegadora',24,7,'debuff','75% de ceguera durante tres acciones.',estado='ceguera',prob=.75),tecnica('p_quebrar','Quebrar defensa',40,10,'Golpe que rompe guardia y aplica vulnerabilidad.',rompe=True,estado='vulnerable',prob=.8)],
 'aire':[buff('p_prisa','Paso del viento',10,6,'prisa','Kael acelera sus tres próximas acciones.',solo_self=True),skill('p_torpeza','Viento contrario',24,7,'debuff','80% de ralentizar al rival, tres acciones.',estado='pesado',prob=.8),buff('p_vuelo','Esquiva del viento',40,9,'vuelo','Un aliado: evasión física +20%, tres acciones.')],
 'luz':[skill('p_cura','Curación Sagrada',12,6,'cura','Curación menor que la de Wren.',poder=20),skill('p_purificar','Purificación',30,8,'limpia','Quita estados negativos de un aliado.'),buff('p_proteccion','Protección',10,5,'escudo','Un aliado: defensa física +35% durante tres acciones.'),buff('p_claridad','Lucidez',24,8,'claridad','Limpia confusión/ceguera; bloquea confusión por tres acciones.',limpia=['confusion','ceguera']),skill('p_resucitar','Reanimar',44,22,'revivir','Un aliado con 25% PV; nunca Fénix.',poder=25),buff('p_tiempo','Pulso del tiempo',50,14,'prisa','Un aliado acelera sus tres próximas acciones.')],
 'sombra':[skill('p_ilusion','Ilusión',10,5,'debuff','70% de confusión durante tres acciones.',estado='confusion',prob=.7),skill('p_toxina','Toxina umbría',24,7,'debuff','75% de veneno, tres acciones.',estado='veneno',prob=.75),skill('p_gravedad','Gravedad',42,14,'gravedad','Quita 25% PV actuales; jefes 5%, respeta anulación/absorción.',elemento='sombra'),skill('p_osmosis','Ósmosis',50,12,'drena_mp','Roba hasta 18 PM de un rival; no crea PM.',poder=18,elemento='sombra'),skill('p_sentencia','Sentencia',56,24,'debuff','65% de condena: cae tras tres acciones propias; los jefes son inmunes.',estado='condena',elemento='sombra',prob=.65)],
}
for el,lista in extra.items(): catalogo['dones'][el]+=lista
catalogo['kael_fisicas']=[
 tecnica('p_ataque_preciso','Ataque preciso',5,2,'Golpe certero; no falla por ceguera o evasión.',certero=True),
 tecnica('p_abrir','Abrir guardia',12,3,'Golpe al 80%, rompe defensa y 70% de vulnerabilidad.',multiplicador=.8,rompe=True,estado='vulnerable',prob=.7),
 tecnica('p_doble','Ataque doble',30,7,'Dos golpes físicos al 70%.',golpes=2,multiplicador=.7),
]
(ROOT/'game/data/repertorio_20261011.json').write_text(json.dumps(catalogo,ensure_ascii=False,indent=2)+'\n')
print({k:len(v) for k,v in catalogo['companeros'].items()}, {k:len(v) for k,v in catalogo['dones'].items()})
