import sys,random,json
from pathlib import Path
root=Path('/home/gerardo/Desktop/btm/jh')
sys.path.insert(0,str(root/'game/python-packages'))
from ocio_juegos import *
for v in (None,True,False,0,-1,101,1.,'','-5','1.5','١',' 5','5 '): assert importe_valido(v,100) is None, v
for v in (1,100,'0005','73'): assert importe_valido(v,100)==int(v)
assert importe_valido(1,True) is None
wins={c:0 for c in ('bajo','alto','siete')}
for a in range(1,7):
 for b in range(1,7):
  for c in wins:
   rr=resolver_ronda({'juego':'dados','apuesta':10,'dados':(a,b)},c)
   wins[c]+=rr['gana']
   assert rr['pago']==(50 if c=='siete' else 20) if rr['gana'] else rr['pago']==0
assert wins=={'bajo':15,'alto':15,'siete':6}
for first in range(2,9):
 for choice in ('mayor','menor'):
  outcomes=[resolver_ronda({'juego':'cartas','apuesta':100,'primera':first,'segunda':second},choice) for second in range(1,10) if second!=first]
  assert sum(x['gana'] for x in outcomes)==(9-first if choice=='mayor' else first-1)
  assert 0<=sum(x['pago'] for x in outcomes)/8<=90
rng=random.Random(123)
clues=0
for _ in range(10000):
 r=crear_ronda('cubiletes',15,rng,30)
 if r['vaso_vacio']:
  clues+=1
  assert r['vaso_vacio']!=r['bola']
 assert resolver_ronda(r,str(r['bola']))['pago']==30
 assert resolver_ronda(r,'retirarse')['pago']==0
assert 6500<clues<7700
for game in JUEGOS:
 r=crear_ronda(game,20,rng)
 for invalid in (None,True,'INVALID'):
  try: resolver_ronda(r,invalid)
  except ValueError: pass
  else: raise AssertionError('Invalid accepted')
 result=resolver_ronda(r,opciones(r)[0]); r.update(resuelta=True,resultado=result)
 assert resolver_ronda(r,'retirarse')==result
out={'resultado':'PASS','dados_36_casos':wins,'cartas':'112 casos; retorno 90% máximo','cubiletes_10000':clues,'importe':'enteros 1..saldo, sin bool ni fracciones','resolver':'entrada válida e idempotencia'}
(root/'docs/ocio_20261012/qa/reglas.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(out)
