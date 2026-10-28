from pathlib import Path
import json,collections,statistics,hashlib
r=Path('/home/gerardo/Desktop/btm/jh');d=r/'docs/recorrido_feroz_20261013'
def read(name):return [json.loads(l) for l in (d/name).read_text().splitlines()]
state=json.loads((d/'estado.json').read_text());assert state['completo']
routes=read('recorridos.jsonl');lab=read('laboratorio.jsonl');assaults=read('asaltos.jsonl')
assert len(routes)==90 and len(lab)==11745 and len(assaults)==state['rutas_completas']*45
assert len({(x['ruta'],x['don'],x['semilla'],tuple(x['pareja']),x['objetos'],x['batalla']) for x in lab})==11745
names={'mira':'Mira','dorian':'Dorian','theron':'Theron','wren':'Wren','elyra':'Elyra','sable':'Sable'}
def stats(a):
 return {'total':len(a),'victorias':sum(x['victoria'] for x in a),'porcentaje':round(sum(x['victoria'] for x in a)*100/len(a),1) if a else None,'cortes_2000':sum(x['acciones']>=2000 for x in a),'caidos_final':sum(bool(x['caidos']) for x in a),'acciones_mediana':statistics.median(x['acciones'] for x in a) if a else None}
bosses={}
for boss in ('Dragón de la Falla','Rey de los ladrones','Destigio'):
 a=[x for x in lab if x['batalla']==boss]
 assert len(a)==3915
 bosses[boss]={'mochilas':{p:stats([x for x in a if x['objetos']==p]) for p in (0,10,30)},'parejas':{},'recorridos_previos':{m:{p:stats([x for x in a if x['ruta']==m and x['objetos']==p]) for p in (0,10,30)} for m in sorted({x['ruta'] for x in a})}}
 for pair in sorted({tuple(x['pareja']) for x in a}):
  bosses[boss]['parejas'][' + '.join(names[p] for p in pair)]={p:stats([x for x in a if tuple(x['pareja'])==pair and x['objetos']==p]) for p in (0,10,30)}
failures=collections.Counter();fallen=collections.Counter();attempts=collections.defaultdict(list);ordinary=[];random_fights=[];random_failures=collections.Counter()
for route in routes:
 for x in route['log']:
  if 'batalla' not in x:continue
  attempts[x['batalla']].append(x)
  if x['batalla'].startswith(('Viaje ','contrato Wren ','desplazamiento ','Entrenamiento ','entrenamiento ','Exploración opcional ','Misión veinte ents ','Regreso al refugio ')):
   random_fights.append(x)
   if not x['victoria']:random_failures[' + '.join(x['enemigos'])]+=1
  if x['batalla'] not in ('Troll rescate Dorian','Duelo recluta Sable','Gorrak 1','Gorrak 2','Guardián del códice','Dragón de la Falla','Rey de los ladrones','Silvan alfa'):
   ordinary.append(x)
   key=' + '.join(x['enemigos'])
   if not x['victoria']:failures[key]+=1
   if x['caidos']:fallen[key]+=1
summary={'estado':state,'bloqueos_ruta':dict(collections.Counter(x['error'] for x in routes)),'niveles_ruta':dict(collections.Counter(x['nivel'] for x in routes)),'jefes_laboratorio':bosses,'combates_recorrido':{n:stats(a) for n,a in attempts.items()},'derrotas_por_enemigos':dict(failures),'bajas_por_enemigos':dict(fallen),'ordinarios':stats(ordinary),'aleatorios':stats(random_fights),'derrotas_aleatorias_por_enemigos':dict(random_failures)}
(d/'RESUMEN.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
lines=['RECORRIDO CON BALANCE FEROZ · RESULTADOS','Fácil desactivado; Chispa sin Calor; escoltas originales, encuentros animales modificados.','Ver METODO.txt y CAMBIOS.txt.','',f'Rutas: {len(routes)}. Preparación completa: {state["rutas_completas"]}. Asaltos completos simulados: {len(assaults)}.',f'Bloqueos de la estrategia del bot: {summary["bloqueos_ruta"]}.','No se fuerza el reclutamiento ni se declara imposible para humanos.','', 'LABORATORIO: perfiles anteriores de niveles13–25; no son niveles certificados con las reglas nuevas.','11745batallas independientes del recorrido actual, grupo descansado, mochilas asumidas.']
for boss,v in bosses.items():
 lines+=['',boss,'Objetos0 | 10 | 30: '+' | '.join(f'{v["mochilas"][p]["victorias"]}/{v["mochilas"][p]["total"]} ({v["mochilas"][p]["porcentaje"]}%)' for p in (0,10,30)),'Pareja (siempre Kael) | 0objetos | 10objetos | 30objetos']
 for pair,packs in v['parejas'].items():lines.append(pair+' | '+' | '.join(f'{packs[p]["porcentaje"]}%' for p in (0,10,30)))
 lines.append('Cortes por2000acciones: '+str(sum(x['cortes_2000'] for x in v['mochilas'].values())))
lines+=['','Encuentros del recorrido con derrota completa (enemigos exactos):']
for n,c in failures.most_common():lines.append(f'{c}: {n}')
lines+=['','Derrotas estrictamente aleatorias: '+str(dict(random_failures)),'Estos conteos incluyen rutas correlacionadas/reintentos y algunos combates de encargos.','El dragón se vence en combate, pero se retira vivo en la historia. Rey incluye2imitadores.','Los porcentajes describen esta política del bot y niveles dados; no prueban balance universal.']
(d/'RESULTADOS.txt').write_text('\n'.join(lines)+'\n')
source=json.loads((d/'fuentes.json').read_text());drift=[n for n,h in source.items() if hashlib.sha256((r/'game'/n).read_bytes()).hexdigest()!=h]
(d/'VERIFICACION.json').write_text(json.dumps({'validacion_nativa':json.loads((d/'validacion.json').read_text())['pass'],'conteos_y_claves':True,'fuentes_cambiadas_durante_prueba':drift,'cortes_acciones':sum(x['acciones']>=2000 for x in lab)},ensure_ascii=False,indent=2))
print('Rutas:',summary['bloqueos_ruta'])
for boss,v in bosses.items():print(boss,v['mochilas'])
print('Encuentros derrotas:',dict(failures))
