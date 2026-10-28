from pathlib import Path
import json,collections,statistics
P=Path('/home/gerardo/Desktop/btm/jh/docs/benchmark_ciudadela_20261012')
def read(name):return [json.loads(line) for line in (P/name).read_text().splitlines() if line.strip()]
def pct(a,key='victoria'):return sum(bool(x.get(key)) for x in a)/len(a) if a else None
def grade(r):
 if any(v is None for v in r.values()):return 'SIN DATOS'
 if r[30]<.5:return 'BLOQUEO'
 if r[30]<.8 or r[10]<.4:return 'E5 Muy difícil'
 if r[10]<.8:return 'E4 Difícil'
 if r[0]>=.9 and r[10]>=.9 and r[30]>=.95:return 'E1 Muy fácil'
 if r[0]>=.7 and r[10]>=.9 and r[30]>=.95:return 'E2 Fácil'
 if r[10]>=.8 and r[30]>=.95:return 'E3 Normal'
 return 'E4 Difícil / revisar consistencia'
def fmt(v):return 'sin datos' if v is None else f'{v:.1%}'
def stats(rows):
 wins=[r for r in rows if r['victoria']]
 return {'muestras':len(rows),'victorias':sum(r['victoria'] for r in rows),'tasa':pct(rows),'acciones_mediana':statistics.median(r['acciones'] for r in rows) if rows else None,'peleas_con_caidos':sum(bool(r['caidos']) for r in rows),'vida_final_mediana':statistics.median(sum(h[1] for h in r['salida'])/max(1,sum(h[3] for h in r['salida'])) for r in wins) if wins else None,'consumidos_mediana':statistics.median(sum(r['consumidos'].values()) for r in rows) if rows else None}
state=json.loads((P/'estado.json').read_text());assert state['completo']
routes=read('recorridos.jsonl');cases=read('combates.jsonl');isolated=read('aislados.jsonl')
report={'estado':state,'rutas':{},'perfiles':{},'parejas':{},'jefes_en_recorrido':{},'por_don':{},'advertencias':[]}
lines=['BENCHMARK CIUDADELA · RESULTADOS Y ORDEN DE DIFICULTAD','Escenario: llegada nivel4, armas de Ciudadela ya adquiridas, reclutar seis compañeros y preparar tónicos antes del día30.','Simulación de reglas nativas; cinco semillas exploratorias por Don y ruta. No sustituye prueba humana del reloj.','']
for mode in dict.fromkeys(x['ruta'] for x in routes):
 a=[r for r in routes if r['ruta']==mode];ok=[r for r in a if not r['error']]
 d={'muestras':len(a),'completan_requisitos':len(ok),'bloqueos':dict(collections.Counter(r['error'] for r in a if r['error'])),'bloqueos_detalle':[{'don':r['don'],'semilla':r['semilla'],'dia':r['dia'],'nivel':r['nivel'],'razon':r['error']} for r in a if r['error']],'niveles':dict(collections.Counter(r['nivel'] for r in ok)),'encuentros_mediana':statistics.median(sum('victoria' in e for e in r['log']) for r in ok) if ok else None,'oro_mediana':statistics.median(r['oro'] for r in ok) if ok else None};report['rutas'][mode]=d
 lines+=[f"Ruta {mode}: {len(ok)}/{len(a)} completan todos los requisitos con la política del bot; niveles {d['niveles']}; bloqueos {d['bloqueos']}."]
lines+=['','ASALTO COMPLETO: RECURSOS CONSERVADOS']
for n in (0,10,30):
 a=[x for x in cases if x['objetos']==n];iso=[x for x in isolated if x['objetos']==n]
 d={'casos':len(a),'completan_asalto':sum(x['victoria'] for x in a),'tasa_asalto':pct(a),'tasa_destigio_aislado':pct(iso),'no_financiables':sum(not x['asequible'] for x in a),'fallo_previo_destigio':dict(collections.Counter(x['bloqueo'] for x in a if not x['victoria'])),'pareja_incompleta':sum(x.get('pareja_incompleta',False) for x in a)};report['perfiles'][str(n)]=d
 lines.append(f"{n} objetos: asalto {fmt(d['tasa_asalto'])} ({d['completan_asalto']}/{d['casos']}); Destigio aislado {fmt(d['tasa_destigio_aislado'])}; mochilas no financiables {d['no_financiables']}/{d['casos']}.")
lines+=['','VARIANTES POR DON']
for don in ('fuego','agua','tierra','aire','luz','sombra'):
 report['por_don'][don]={}
 for n in (0,10,30):
  a=[x for x in cases if x['don']==don and x['objetos']==n]
  final=[x['batallas'][-1] for x in a if x['batallas'][-1]['batalla']=='Destigio']
  report['por_don'][don][str(n)]={'casos':len(a),'tasa_asalto':pct(a),'destigio':stats(final)}
 d=report['por_don'][don]
 lines.append(don+': '+', '.join(str(n)+'objetos '+fmt(d[str(n)]['tasa_asalto']) for n in (0,10,30)))
lines+=['','PAREJAS: DESTIGIO AISLADO CON MISMO NIVEL/EQUIPO POR CHECKPOINT','Orden: tasa de victoria con0/10/30; desempate por caídos y acciones. No atribuir fracasos de rescate a una pareja que todavía no estaba disponible.']
pair_rows=[]
for pair in dict.fromkeys(tuple(x['pareja']) for x in cases):
 groups={n:[x for x in isolated if tuple(x['pareja'])==pair and x['objetos']==n] for n in (0,10,30)}
 rates={n:pct(groups[n]) for n in groups};allrows=sum(groups.values(),[])
 d={'grado':grade(rates),'por_preparacion':{str(n):stats(groups[n]) for n in groups},'victorias_asalto':{str(n):pct([x for x in cases if tuple(x['pareja'])==pair and x['objetos']==n]) for n in groups}};report['parejas']['+'.join(pair)]=d
 pair_rows.append((pair,d,rates,statistics.mean(x['acciones'] for x in allrows) if allrows else 9999))
for pair,d,rates,actions in sorted(pair_rows,key=lambda x:(-(x[2][0] or 0),-(x[2][10] or 0),-(x[2][30] or 0),x[3])):
 lines.append(f"{' + '.join(pair)}: {d['grado']} | 0={fmt(rates[0])},10={fmt(rates[10])},30={fmt(rates[30])} | {actions:.1f} acciones promedio.")
lines+=['','PRERREQUISITOS Y JEFES EN LA PREPARACIÓN','Cada intento conserva su nivel, día y mochila real. Tasas descriptivas: los reintentos de una misma ruta no son muestras independientes.']
for name in ('Guardián del códice','Troll rescate Dorian','Gorrak 1','Gorrak 2','Duelo recluta Sable'):
 a=[e for r in routes for e in r['log'] if e.get('batalla')==name]
 if not a:continue
 d=stats(a);d['nivel_mediana']=statistics.median(e['nivel'] for e in a);d['nivel_rango']=[min(e['nivel'] for e in a),max(e['nivel'] for e in a)];report['jefes_en_recorrido'][name]=d
 lines.append(f"{name}: {fmt(d['tasa'])} ({d['victorias']}/{d['muestras']}) | nivel mediano {d['nivel_mediana']} ({d['nivel_rango'][0]}–{d['nivel_rango'][1]}) | {d['peleas_con_caidos']} intentos con caídos.")
lines+=['','LECTURA PARA AJUSTAR','Conservar comunes si permiten progreso con pocos costes. Revisar primero los jefes/prerrequisitos que bloquean reclutas, obligan a entrenar o consumen el plazo. Comparar con la facilidad posterior de Destigio antes de subir su daño.','Los niveles surgieron de EXP real de la ruta; completar veinte ents antes de jefes y entrenar tras fallos son políticas del bot, no requisitos narrativos.','Las compras de armas iniciales se suponen realizadas (376monedas nominales);150oro iniciales reservados para Wren. El dinero informado excluye esas armas iniciales; no certifica economía total. Los paquetes de asalto son escenarios condicionados: marcar no financiables sin presentarlos como compras realizadas.','El bot se retira después de ocho intentos de jefe o al alcanzar día30. Un error de ruta no demuestra imposibilidad absoluta de reclutar; revisar también día de retirada.','No se ha modificado balance. Escalas y variables en ESCALAS_Y_VARIABLES.txt; auditoría y límites en AUDITORIA_DEL_ARNES.txt.']
(P/'RESUMEN.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));(P/'RESULTADOS.txt').write_text('\n'.join(lines)+'\n')
print('\n'.join(lines[:16]))
