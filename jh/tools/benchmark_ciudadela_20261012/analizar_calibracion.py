from pathlib import Path
import json,collections,statistics,runpy
P=Path('/home/gerardo/Desktop/btm/jh/docs/benchmark_ciudadela_20261012')
assert json.loads((P/'estado_calibracion.json').read_text())['completo']
read=lambda f:[json.loads(x) for x in (P/f).read_text().splitlines()]
boss=read('calibracion_jefes.jsonl');pairs=read('calibracion_parejas.jsonl')
def rate(rows):return sum(r['victoria'] for r in rows)/len(rows) if rows else None
def degree(d):
 if d[30]<.5:return 'BLOQUEO'
 if d[30]<.8 or d[10]<.4:return 'E5 Muy difícil'
 if d[10]<.8:return 'E4 Difícil'
 if d[0]>=.9 and d[10]>=.9 and d[30]>=.95:return 'E1 Muy fácil'
 if d[0]>=.7 and d[10]>=.9 and d[30]>=.95:return 'E2 Fácil'
 if d[10]>=.8 and d[30]>=.95:return 'E3 Normal'
 return 'E4 / revisar consistencia'
names=list(dict.fromkeys(r['batalla'] for r in boss))+['Destigio']
result={};lines=['CALIBRACIÓN DE DIFICULTAD A IGUAL NIVEL','Niveles8/12/16, seis Dones, cinco semillas,0/10/30 consumibles.','Grupo de referencia: Kael+Mira+Wren. Coliseo: Kael+Mira+Gorrak temporal14.','Escenario de laboratorio: reclutas y requisitos asumidos; no afirma que se puedan conseguir todos al nivel8.','Equipo, puntos y afinidades declarados en el arnés. Táctica heurística, no estrategia óptima.','Colores/grados expresan éxito; revisar desgaste y variantes de Don aparte.','']
for level in (8,12,16):
 result[str(level)]={};lines.append('NIVEL '+str(level))
 for name in names:
  source=[r for r in pairs if r['pareja']==['mira','wren']] if name=='Destigio' else [r for r in boss if r['batalla']==name]
  a=[r for r in source if r['nivel_controlado']==level];rates={n:rate([r for r in a if r['objetos']==n]) for n in (0,10,30)}
  d={'grado':degree(rates),'tasas':{str(n):rates[n] for n in rates},'n_por_preparacion':{str(n):sum(r['objetos']==n for r in a) for n in rates},'caidos_por_preparacion':{str(n):sum(bool(r['caidos']) for r in a if r['objetos']==n) for n in rates},'por_don':{don:{str(n):rate([r for r in a if r['don']==don and r['objetos']==n]) for n in rates} for don in ('fuego','agua','tierra','aire','luz','sombra')}};result[str(level)][name]=d
 for name,d in sorted(result[str(level)].items(),key=lambda x:(x[1]['tasas']['10'],x[1]['tasas']['30'],x[1]['tasas']['0'])):
  lines.append(f"{name}: {d['grado']} |0={d['tasas']['0']:.0%},10={d['tasas']['10']:.0%},30={d['tasas']['30']:.0%} |n={d['n_por_preparacion']['10']} por mochila")
 lines.append('')
lines+=['PAREJAS CONTRA DESTIGIO, NIVEL12','Orden por éxito con0objetos; desempate acciones. No mezclar con rescates previos.']
pair_result={}
for pair in dict.fromkeys(tuple(r['pareja']) for r in pairs):
 a=[r for r in pairs if tuple(r['pareja'])==pair and r['nivel_controlado']==12];rates={n:rate([r for r in a if r['objetos']==n]) for n in (0,10,30)}
 pair_result['+'.join(pair)]={'tasas':{str(n):rates[n] for n in rates},'grado':degree(rates),'acciones_promedio':statistics.mean(r['acciones'] for r in a),'caidos':sum(bool(r['caidos']) for r in a),'muestras':len(a)}
for name,d in sorted(pair_result.items(),key=lambda x:(-x[1]['tasas']['0'],x[1]['acciones_promedio'])):
 lines.append(f"{name}: {d['grado']} |0={d['tasas']['0']:.0%},10={d['tasas']['10']:.0%},30={d['tasas']['30']:.0%} |{d['acciones_promedio']:.1f}acciones promedio |{d['caidos']} peleas con caídos/{d['muestras']}")
(P/'CALIBRACION.txt').write_text('\n'.join(lines)+'\n');(P/'CALIBRACION.json').write_text(json.dumps({'jefes':result,'parejas_nivel12':pair_result},ensure_ascii=False,indent=2))
try:
 import matplotlib
 matplotlib.use('Agg')
 import matplotlib.pyplot as plt
 import numpy as np
 ordered=sorted(names,key=lambda n:(result['12'][n]['tasas']['10'],result['12'][n]['tasas']['30'],result['12'][n]['tasas']['0']))
 fig,axes=plt.subplots(1,3,figsize=(14,7.5),sharey=True)
 labels={'Troll rescate Dorian':'Troll del rescate','Duelo recluta Sable':'Sable · reclutamiento','Rescate taberna_marta':'Sabueso · taberna','Rescate barrio_refugiados':'Coloso · refugiados','Rescate muralla':'Grifo · muralla','Rescate muelle_ciudadela':'Serpiente · muelle','Rescate coliseo':'Grifo · Coliseo (Gorrak)'}
 for ax,level in zip(axes,(8,12,16)):
  mat=np.array([[result[str(level)][n]['tasas'][str(p)] for p in (0,10,30)] for n in ordered])
  img=ax.imshow(mat,cmap='RdYlGn',vmin=0,vmax=1,aspect='auto')
  ax.set_title('Nivel '+str(level),fontsize=13);ax.set_xticks(range(3),['0 objetos','10 objetos','30 objetos'])
  ax.set_yticks(range(len(ordered)),[labels.get(n,n) for n in ordered]);ax.tick_params(length=0,labelsize=10)
  for i in range(len(ordered)):
   for j in range(3):ax.text(j,i,f'{mat[i,j]:.0%}',ha='center',va='center',fontsize=11,fontweight='bold',color='white' if mat[i,j]>.9 or mat[i,j]<.1 else '#171717')
 fig.suptitle('Dificultad de los jefes: tasa de victoria a igual nivel',fontsize=17,y=.98)
 fig.text(.5,.025,'30 pruebas por celda (5 semillas × 6 Dones) · Kael + Mira + Wren · rojo: menor éxito / verde: mayor éxito\nOrden por dificultad observada a nivel12. El Coliseo incorpora a Gorrak temporal. Escenarios de laboratorio.',ha='center',fontsize=10)
 fig.subplots_adjust(left=.23,right=.98,top=.90,bottom=.12,wspace=.12)
 fig.savefig(P/'ESCALA_JEFES.png',dpi=150);plt.close(fig)
except ImportError:
 pass
print('\n'.join(lines[:18]))
