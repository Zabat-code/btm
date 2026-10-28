from pathlib import Path
import json,collections,hashlib
r=Path('/home/gerardo/Desktop/btm/jh');d=r/'docs/recorrido_ronda_final_20261013'
def load(n):return [json.loads(l) for l in (d/n).read_text().splitlines()]
state=json.loads((d/'estado.json').read_text());assert state['completo'] and not state['piloto']
routes=load('recorridos.jsonl');assaults=load('asaltos.jsonl');assert len(routes)==90 and len(assaults)==state['preparadas']*45
assert len({(x['don'],x['semilla'],x['objetos_aldea']) for x in routes})==90
assert len({(x['don'],x['semilla'],x['objetos_aldea'],tuple(x['pareja']),x['objetos']) for x in assaults})==len(assaults)
names={'prota':'Kael','mira':'Mira','dorian':'Dorian','theron':'Theron','wren':'Wren','elyra':'Elyra','sable':'Sable','gorrak_temporal':'Gorrak temporal'}
fields=('participaciones','acciones','muertes','dano','curacion','estados','estados_nuevos')
def collect(bs):
 out=collections.defaultdict(lambda:collections.Counter())
 for b in bs:
  assert 'telemetria' in b
  for pid,v in b['telemetria'].items():
   for k in fields:out[pid][k]+=v[k]
 for pid,v in out.items():
  n=v['participaciones'];v['bajas_por100_combates']=round(100*v['muertes']/n,2) if n else None
  for metric in ('dano','curacion','estados'):v[metric+'_por_combate']=round(v[metric]/n,2) if n else None
 return dict(out)
campaign=[];assault_battles=[]
for route in routes:
 campaign+=route['aldea']+[b for b in route['ciudadela'] if 'batalla' in b]
for a in assaults:assault_battles+=a['batallas']
totals=collect(campaign+assault_battles);camp=collect(campaign);attack=collect(assault_battles)
final=collect([b for b in assault_battles if b['batalla']=='Destigio'])
bosses=collections.defaultdict(list)
for b in campaign+assault_battles:bosses[b['batalla']].append(b)
by_boss={n:{'batallas':len(a),'victorias':sum(b['victoria'] for b in a),'huidas':sum(b.get('huida',False) for b in a),'cortes':sum(b['acciones']>=2000 for b in a),'bajas':sum(sum(v['muertes'] for v in b['telemetria'].values()) for b in a)} for n,a in bosses.items()}
def collect_enemies(bs):
 out=collections.defaultdict(lambda:collections.Counter())
 names={}
 for b in bs:
  for eid,v in b.get('telemetria_enemigos',{}).items():
   names[eid]=v.get('nombre',eid)
   for k in ('apariciones','acciones','dano_a_grupo','bajas_causadas','dano_recibido'):out[eid][k]+=v.get(k,0)
 for eid,v in out.items():
  n=v['apariciones'];v['nombre']=names[eid]
  v['dano_por_aparicion']=round(v['dano_a_grupo']/n,2) if n else None
  v['bajas_por_aparicion']=round(v['bajas_causadas']/n,3) if n else None
  v['dano_recibido_por_aparicion']=round(v['dano_recibido']/n,2) if n else None
 return dict(out)
enemy_totals=collect_enemies(campaign+assault_battles)
enemy_final=collect_enemies([b for b in assault_battles if b['batalla']=='Destigio'])
main={pid:v for pid,v in totals.items() if pid in names and pid!='gorrak_temporal'}
def ranking(metric,normal):
 return [{'personaje':names[pid],**dict(v)} for pid,v in sorted(main.items(),key=lambda pair:pair[1].get(normal) if pair[1].get(normal) is not None else -1,reverse=True)]
ranks={'bajas':ranking('muertes','bajas_por100_combates'),'dano':ranking('dano','dano_por_combate'),'curacion':ranking('curacion','curacion_por_combate'),'estados':ranking('estados','estados_por_combate')}
summary={'estado':state,'bloqueos':dict(collections.Counter(x['error'] or 'preparada' for x in routes)),'niveles_llegada':dict(collections.Counter(x['nivel_llegada'] for x in routes)),'niveles_finales_preparados':dict(collections.Counter(x['nivel_final'] for x in routes if x['error'] is None)),'asalto':{pack:{'total':sum(x['objetos']==pack for x in assaults),'victorias':sum(x['objetos']==pack and x['victoria'] for x in assaults),'asequibles':sum(x['objetos']==pack and x['asequible'] for x in assaults)} for pack in (0,10,30)},'rankings':ranks,'totales':totals,'recorrido':camp,'asaltos':attack,'destigio':final,'combates':by_boss,'enemigos':enemy_totals,'enemigos_destigio':enemy_final}
(d/'RESUMEN.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
lines=['RECORRIDO INTEGRAL · RESULTADOS','Inicio aldea nivel3 conKael/Mira/Dorian. SeisDones,0/5/10pociones,5semillas.','VerMETODO.txt:armas locales deCiudadela se asumen compradas,no economía íntegra de adquisición.','',f'90rutas:preparadas{state["preparadas"]};asaltos{state["asaltos"]}.',f'Bloqueos:{summary["bloqueos"]}.',f'Niveles llegada:{summary["niveles_llegada"]}.',f'Niveles al día30 de perfiles preparados:{summary["niveles_finales_preparados"]}.','']
for p,s in summary['asalto'].items():lines.append(f'{p} objetos:{s["victorias"]}/{s["total"]} asaltos ganados;mochilas financiadas{s["asequibles"]}/{s["total"]}.')
lines+=['','TABLA GENERAL:conteos y normalización por estar en formación durante combate.','Personaje | Combates | Bajas | Bajas/100combates | Daño total | Daño/combate | Cura total | Cura/combate | Estados/combate']
for pid in names:
 if pid not in totals:continue
 v=totals[pid];lines.append(' | '.join(str(z) for z in (names[pid],v['participaciones'],v['muertes'],v['bajas_por100_combates'],v['dano'],v['dano_por_combate'],v['curacion'],v['curacion_por_combate'],v['estados_por_combate'])))
for title,key in (('MÁS BAJAS por100participaciones','bajas_por100_combates'),('MÁS DAÑO porparticipación','dano_por_combate'),('MÁS CURACIÓN EFECTIVA porparticipación','curacion_por_combate'),('MÁS ESTADOS APLICADOS porparticipación','estados_por_combate')):
 arr=sorted(main.items(),key=lambda z:z[1].get(key) if z[1].get(key) is not None else -1,reverse=True);lines+=['',title]+[f'{i+1}. {names[pid]}: {v[key]}' for i,(pid,v) in enumerate(arr)]
lines+=['','COMPARACIÓN EN LA MISMA BATALLA FINAL (Destigio):','Personaje | Participaciones | Bajas/100 | Daño/combate | Cura/combate | Estados/combate']
for pid in names:
 if pid in final:
  v=final[pid];lines.append(' | '.join(str(z) for z in (names[pid],v['participaciones'],v['bajas_por100_combates'],v['dano_por_combate'],v['curacion_por_combate'],v['estados_por_combate'])))
lines+=['','ATRIBUCIÓN COMPARTIDA/INCIERTA (no asignar entero a Kael):']
for pid,v in totals.items():
 if pid not in names:lines.append(pid+': '+str(dict(v)))
lines+=['','Por principales jefes:']
for n in ('Troll del puente','Karmilla del patio','Karmilla y cuervos de la cueva','Guardián del códice','Troll rescate Dorian','Gorrak 1','Gorrak 2','Duelo recluta Sable','Dragón de la Falla','Rey de los ladrones','Destigio'):
 if n in by_boss:lines.append(n+': '+str(by_boss[n]))
lines+=['','PELIGROS ATRIBUIDOS DIRECTAMENTE A ENEMIGOS (historia + Ciudadela + asaltos):','Enemigo | Apariciones | Acciones | Daño al grupo | Bajas causadas | Daño recibido | Daño/aparición']
for eid,v in sorted(enemy_totals.items(),key=lambda z:(z[1]['bajas_causadas'],z[1]['dano_a_grupo']),reverse=True)[:20]:
 lines.append(' | '.join(str(x) for x in (v['nombre'],v['apariciones'],v['acciones'],v['dano_a_grupo'],v['bajas_causadas'],v['dano_recibido'],v['dano_por_aparicion'])))
lines+=['','DESTIGIO Y ESCOLTAS: daño directo durante los asaltos finales.']
for eid,v in sorted(enemy_final.items(),key=lambda z:(z[1]['bajas_causadas'],z[1]['dano_a_grupo']),reverse=True):
 lines.append(' | '.join(str(x) for x in (v['nombre'],v['apariciones'],v['acciones'],v['dano_a_grupo'],v['bajas_causadas'],v['dano_por_aparicion'])))
lines+=['','Bajas=HP llega0 aunque se reanime;no muertes narrativas permanentes. Daño real sin exceso,curas efectivas en combate sinrevivir/sobrecuras. Bajas causadas por enemigo cuentan solo si el golpe directo del actor enemigo llevó a HP0; efectos periódicos quedan sin atribución enemiga directa.','Los porcentajes describen estos bots con puntosFUE/VIT/DEF/SAB, no jugadores óptimos. Noche dobleev0 permanece0. Estados incluye renovación;estados_nuevos separados enJSON.','Elyra entra última y enfrenta sobre todo tramos difíciles;ranking conjunto mezcla niveles/tramos. Para comparar aporte en mismo combate ver tablaDestigio. Estados incluye apoyo y perjuicios, no sólo efectos enemigos.','Kael participa más veces:usar normalización para compararlo concompañeros. Datos de exploración/reclutamientos separados deasaltos enRESUMEN.json.']
(d/'RESULTADOS.txt').write_text('\n'.join(lines)+'\n')
source=json.loads((d/'fuentes.json').read_text());changed=[n for n,h in source.items() if hashlib.sha256((r/'game'/n).read_bytes()).hexdigest()!=h]
(d/'VERIFICACION.json').write_text(json.dumps({'conteos_y_claves':True,'validacion_apoyos':json.loads((d/'VALIDACION.json').read_text()),'cortes_acciones':sum(b['acciones']>=2000 for b in campaign+assault_battles),'fuentes_modificadas_durante_prueba':changed},ensure_ascii=False,indent=2))
print('RESUMEN',state);print('ASALTO',summary['asalto']);print('BLOQUEOS',summary['bloqueos'])
for n,key in (('BAJAS','bajas_por100_combates'),('DAÑO','dano_por_combate'),('CURAS','curacion_por_combate'),('ESTADOS','estados_por_combate')):print(n,[(names[pid],v[key]) for pid,v in sorted(main.items(),key=lambda z:z[1].get(key) or 0,reverse=True)])
