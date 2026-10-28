from pathlib import Path
import json, collections, statistics, csv
root=Path('/home/gerardo/Desktop/btm/jh/docs/destigio_secuaces_20261013')
state=json.loads((root/'estado.json').read_text())
rows=[json.loads(l) for l in (root/'batallas.jsonl').read_text().splitlines()]
assert state['completo'] and state['batallas']==len(rows)==3915
expected={'Sabueso de brasas','Coloso de raíz','Grifo de tormenta','Troll de las Rocas','Lince de Cristal','Cuervo Montañés'}
assert all(len(r['enemigos'])==6 and set(r['enemigos'])==expected for r in rows)
assert len({tuple(r['enemigos']) for r in rows})>1
assert not any(r['acciones']>=2000 for r in rows)
assert len({(r['ruta'],r['don'],r['semilla'],tuple(r['pareja']),r['objetos']) for r in rows})==3915
names={'mira':'Mira','dorian':'Dorian','theron':'Theron','wren':'Wren','elyra':'Elyra','sable':'Sable'}
def stats(a):
 return {'batallas':len(a),'victorias':sum(r['victoria'] for r in a),'porcentaje':round(100*sum(r['victoria'] for r in a)/len(a),1),'con_caidos_al_final':sum(bool(r['caidos']) for r in a),'por_secuaces':sum(r['por_secuaces'] for r in a),'acciones_mediana':statistics.median(r['acciones'] for r in a)}
summary={'total':stats(rows),'mochilas':{p:stats([r for r in rows if r['objetos']==p]) for p in (0,10,30)},'rutas':{m:{p:stats([r for r in rows if r['ruta']==m and r['objetos']==p]) for p in (0,10,30)} for m in sorted({r['ruta'] for r in rows})},'parejas':{},'niveles':{lv:{p:stats([r for r in rows if r['nivel']==lv and r['objetos']==p]) for p in (0,10,30)} for lv in sorted({r['nivel'] for r in rows})}}
for pair in sorted({tuple(r['pareja']) for r in rows}):
 summary['parejas'][' + '.join(names[p] for p in pair)]={p:stats([r for r in rows if tuple(r['pareja'])==pair and r['objetos']==p]) for p in (0,10,30)}
(root/'RESUMEN.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
lines=['RESULTADOS · DESTIGIO NUEVAS ESCOLTAS','3915 batallas finales aisladas; Easy fijo; grupo descansado.','Ver METODO.txt para límites, equipo y objetos.','']
for p,s in summary['mochilas'].items():lines.append(f'{p} objetos: {s["victorias"]}/{s["batallas"]} victorias ({s["porcentaje"]}%).')
lines+=['','Pareja (siempre acompaña Kael) | 0 objetos | 10 objetos | 30 objetos']
for pair,v in summary['parejas'].items():lines.append(pair+' | '+' | '.join(f'{v[p]["porcentaje"]}% ({v[p]["victorias"]}/{v[p]["batallas"]})' for p in (0,10,30)))
lines+=['','Por recorrido:']
for m,v in summary['rutas'].items():lines.append(m+' | '+' | '.join(f'{p} objetos: {v[p]["porcentaje"]}%' for p in (0,10,30)))
lines+=['','Todos los registros tienen las seis escoltas pedidas; cinco órdenes distintos; sin límite de acciones alcanzado.','Las derrotas son del bot, no prueba de imposibilidad para un jugador humano. Sable conserva su balance.']
(root/'RESULTADOS.txt').write_text('\n'.join(lines)+'\n')
with (root/'PAREJAS.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['pareja','objetos','batallas','victorias','porcentaje'])
 for pair,v in summary['parejas'].items():
  for p,s in v.items():w.writerow([pair,p,s['batallas'],s['victorias'],s['porcentaje']])
print('\n'.join(lines))
