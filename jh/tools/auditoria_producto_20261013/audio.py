from pathlib import Path
import json,sys,subprocess
import numpy as np
R=Path(__file__).resolve().parents[2]; D=R/'docs/auditoria_producto_20261013'
sys.path.insert(0,str(R/'tools/audio_ampliacion_20261011/v3'))
import verify
scores=[]
for row in json.loads((R/'docs/audio_ampliacion_20261011/v3/CATALOGO_PARTITURAS_V3.json').read_text()):
 score=json.loads((R/'docs/audio_ampliacion_20261011/v3/scores'/(row['id']+'-v3.json')).read_text())
 try:scores.append(verify.verify_score(score))
 except Exception as e:scores.append({'id':row['id'],'error':repr(e)})
(D/'audio_partituras.json').write_text(json.dumps(scores,indent=2))
active=json.loads((D/'audio_activo.json').read_text());results=[]
for f in sorted(set(active.values())):
 p=R/'game'/f
 result={'file':f,'keys':[k for k,v in active.items() if v==f]}
 try:
  # Complete decode, one file at a time. No audio edits.
  a=verify.ffmpeg_decode(p); rate=verify.RATE
  result.update(seconds=len(a)/rate,peak=float(np.abs(a).max()),rms=float(np.sqrt(np.mean(a*a))),nonfinite=int((~np.isfinite(a)).sum()))
  result['windows_10s']=[{'start':i/rate,'rms':float(np.sqrt(np.mean(a[i:i+10*rate]**2))),'peak':float(np.abs(a[i:i+10*rate]).max())} for i in range(0,len(a),10*rate)]
  result['end_start_delta']=float(np.max(np.abs(a[0]-a[-1])))
  try:result['loop_signal']=verify.check_loop(a)
  except Exception as e:result['loop_review']=repr(e)
  result['status']='decoded_complete'
 except Exception as e:result['error']=repr(e)
 results.append(result);print(f,result.get('seconds',result.get('error')),flush=True)
 (D/'audio_senales.json').write_text(json.dumps({'tracks':results,'limitation':'Decodificación completa, nivel y unión de señal; no equivale a escucha subjetiva. Partituras V3 analizadas por separado; otras partituras pendientes.'},indent=2))
