"""Visor local de las escenas escritas; sin red ni ilustraciones nuevas."""
from pathlib import Path
import html
import json
import sys

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'game/python-packages'))
from campana_mundo import construir_mundo
M=construir_mundo()
D=json.loads((ROOT/'game/data/historias_postdemo.json').read_text())
OUT=Path('/home/gerardo/Desktop/Mapa-Ciudadela-borrador/historias')
OUT.mkdir(exist_ok=True)
e=html.escape
N={p:f['nombre'] for p,f in D['personajes'].items()}
N.update(p='Kael / nombre del jugador',mira='Mira',dorian='Dorian',sable='Sable',wren='Wren',theron='Theron',elyra='Elyra',coral='Coral',miro='Miro',predicadora='Predicadora',ralf='Ralf',marek='Marek',orin='Orin')

def dialogo(lineas):
    return ''.join('<p class="narrador">'+e(t)+'</p>' if v=='_' else '<p><b>'+e(N.get(v,v))+'</b> '+e(t)+'</p>' for v,t in lineas)

parts=['''<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Braviestale · guion de las ciudades</title><style>
*{box-sizing:border-box}body{margin:0;background:#eee7d7;color:#33291e;font:19px/1.65 Georgia,serif}
main{max-width:1050px;margin:auto;padding:30px 22px 80px}nav{display:flex;flex-wrap:wrap;gap:16px;margin:18px 0}
a{color:#6a3824}h1,h2,h3,summary{font-family:system-ui,sans-serif;line-height:1.3}h1{font-size:36px}h2{padding-top:28px}
summary{cursor:pointer;font-size:22px;font-weight:650}details{background:#fffaf0;border:1px solid #c4b697;padding:20px;margin:18px 0;border-radius:6px}
.narrador{font-style:italic;color:#675942}b{margin-right:.5em}.nota{font:16px/1.55 system-ui,sans-serif;color:#66563d}
.opcion{padding:10px 18px;border-left:3px solid #a77e50;background:#f3ebdc;margin:14px 0}.residentes{columns:2;column-gap:32px}
@media(max-width:650px){body{font-size:18px}.residentes{columns:1}details{padding:15px}h1{font-size:29px}}
</style><main><nav><a href="../">Mapas</a><a href="../npc/">Personajes</a><a href="../enemigos/">Enemigos</a><a href="../placeholders/">Marcadores</a></nav>
<h1>Las historias de las ciudades</h1><p>42 arcos escritos para jugar y revisar en JH. Abre una historia para leer sus cuatro encuentros, las dos respuestas posibles y lo que se conserva en el diario.</p>
<p class="nota">Borrador autoral del 9 de octubre. Adaptado de las propuestas V2 y enlazado con la campaña. Los personajes nuevos usan rectángulos con nombre; los fondos compartidos mantienen el arte existente. Las demos publicadas se conservan.</p><nav>''']
for code,c in M['ciudades'].items():parts.append('<a href="#'+code+'">'+e(c['nombre'])+'</a>')
parts.append('</nav>')
for code,c in M['ciudades'].items():
    parts.append('<section id="'+code+'"><h2>'+e(c['nombre'])+'</h2>')
    for mid,a in D['arcos'].items():
        if a['ciudad']!=code: continue
        parts.append('<details id="'+mid+'"><summary>'+mid+' · '+e(a['titulo'])+'</summary><p>'+e(a['prosa'])+'</p>')
        if a.get('requiere'): parts.append('<p class="nota">Después de: '+e(', '.join(a['requiere']))+'</p>')
        if a.get('condiciones'): parts.append('<p class="nota">Respeta la disponibilidad del personaje y el momento de la campaña.</p>')
        for i,s in enumerate(a['escenas'],1):
            parts.append('<h3>'+str(i)+' · '+e(M['nodos'][s['nodo']]['nombre'])+'</h3>'+dialogo(s['lineas']))
            for o in s.get('opciones',[]):parts.append('<div class="opcion"><strong>'+e(o['texto'])+'</strong>'+dialogo(o['lineas'])+'</div>')
            if s.get('encuentro'):parts.append('<p class="nota">Encuentro de criaturas: '+e(', '.join(s['encuentro']['ids']))+'. Puedes prepararte antes; el diario conserva la visita pendiente.</p>')
        parts.append('<h3>Después</h3>'+dialogo(a['revisitas'])+'<p class="nota">Diario: '+e(a['cierre'])+'</p></details>')
    parts.append('<details><summary>Habitantes y lugares</summary><div class="residentes">')
    for nid,pids in D['reparto'].items():
        if M['nodos'][nid]['region_campana']!=code:continue
        parts.append('<p><b>'+e(M['nodos'][nid]['nombre'])+'</b><br>'+e(' · '.join(N[p] for p in pids))+'</p>')
    parts.append('</div></details></section>')
parts.append('<section id="trio"><h2>Índigo, Azucena y Bautista</h2><p>Índigo practica cómo protegerse y deja el hurto. Azucena reconoce su don de Agua mediante hielo y habla con su familia. Bautista vuelve a sus tareas junto a Anselmo, sin que una charla borre lo vivido durante el cautiverio.</p><p>Se conocen ayudando a los heridos de Ciudadela, forman equipo y proponen un duelo amistoso. En el encargo del Dragón de la Falla, la victoria previa del jugador se registra al aceptar: permite que consulten la experiencia de Irene y regresen. Si parten sin ella, desaparecen y el jugador encuentra al dragón muerto junto a sus cuerpos poseídos. El desenlace conserva las muertes y termina con una despedida.</p><p class="nota">Propuestas revisables: nombres del trío, Bautista y Anselmo en Wyndmere y elección del Dragón de la Falla como criatura del encargo. El dragón del asalto de Ciudadela sigue siendo otra criatura. La rama queda fijada al aceptar; pasar más días después no la cambia.</p></section></main></html>')
(OUT/'index.html').write_text(''.join(parts))
print(OUT/'index.html')
