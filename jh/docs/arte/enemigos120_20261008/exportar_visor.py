"""Exporta metadatos y enlaces de arte al visor local; nunca modifica imágenes."""
from pathlib import Path
import hashlib,json,shutil,unicodedata

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
OUT=Path('/home/gerardo/Desktop/Mapa-Ciudadela-borrador/enemigos')
OUT.mkdir(parents=True,exist_ok=True)
(OUT/'assets').mkdir(exist_ok=True)
REGIONES={'aldenbrock':'Aldenbrock','bosque_gris':'Bosque gris','norte_ciudadela':'Montañas del norte','subsuelo':'Subsuelo','puerto_ballenar':'Costa de Ballenar','bahia_wyndmere':'Bahía de Wyndmere','ciudadela':'Ciudadela','extenia':'Extenia','continente_olvidado':'Continente Olvidado','quazelia':'Quazelia','veltes':'Veltes','templos':'Templos'}
REGIONES.update({'bosque_costero':'Bosque costero','caleta_rovena':'Caleta Rovena','coliseo':'Coliseo','gremio':'Gremio','lumenia':'Lumensia','mar_abierto':'Mar abierto','slevferia':'Slevferia'})
recursos=json.loads((HERE/'FICHAS_Y_PROMPTS.json').read_text())['recursos']
salida=[]
for r in recursos:
    d={'id':r['id'],'nombre':r['nombre'],'region':REGIONES.get(r['region'],r['region']),'nota':r['nota_kael'],'sprite':None,'boceto':None}
    for tipo in ('sprite','boceto'):
        if r[tipo+'_estado'] not in ('integrado','reutilizado'):continue
        src=ROOT/r[tipo]
        assert src.exists(),src
        nombre=''.join(c for c in unicodedata.normalize('NFD',r['id']) if unicodedata.category(c)!='Mn')+'-'+tipo+'.png'
        enlace=OUT/'assets'/nombre
        if enlace.is_symlink() and enlace.resolve()!=src.resolve():enlace.unlink()
        if not enlace.exists():enlace.symlink_to(src)
        meta=r[tipo+'_validacion']
        d[tipo]='assets/'+nombre+'?v='+meta['sha256'][:10]
    salida.append(d)
catalogo={'recursos':salida,'sprites':sum(bool(r['sprite']) for r in salida),'bocetos':sum(bool(r['boceto']) for r in salida)}
(OUT/'catalogo.js').write_text('const CATALOGO='+json.dumps(catalogo,ensure_ascii=False)+';\n')
pagina=(HERE/'visor.html').read_text()
for nombre in ('visor.css','visor.js'):
    shutil.copy2(HERE/nombre,OUT/nombre)
for nombre in ('visor.css','visor.js','catalogo.js'):
    hash_=hashlib.sha256((OUT/nombre).read_bytes()).hexdigest()[:10]
    pagina=pagina.replace('"'+nombre+'"','"'+nombre+'?v='+hash_+'"')
(OUT/'index.html').write_text(pagina)
print(f'Visor: {catalogo["sprites"]}/120 sprites; {catalogo["bocetos"]}/120 bocetos. http://127.0.0.1:8765/mapa-borrador/enemigos/')
