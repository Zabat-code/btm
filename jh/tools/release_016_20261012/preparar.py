from pathlib import Path
import shutil,re,json,hashlib
R=Path('/home/gerardo/Desktop/btm/jh');B=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012');O=B/'demo-v016';D=R/'docs/release_016_20261012';P=O/'proyecto';old=B/'demo'
assert not P.exists()
shutil.copytree(old/'proyecto',P,symlinks=True,ignore=shutil.ignore_patterns('cache','saves','*.rpyc','*.rpyb','*.pyc','log.txt','traceback.txt','errors.txt'))
shutil.copy2(old/'manifiesto-recursos.json',O/'manifiesto-recursos.json')
files=['04_nodos_base.rpy','09_combate.rpy','11_mochila.rpy','13_diario_campo.rpy','17_magia.rpy','23_recursos_manual.rpy','59_combos_freemium.rpy','59_revision_playtest.rpy','65_campana_nodos.rpy','70_repertorio_combate.rpy','72_equipo_armas.rpy','79_armas_accesibles.rpy','80_interfaz_combate_dones.rpy','82_mapa_continental.rpy','83_mochila_materiales.rpy','screens.rpy']
manifest={}
for n in files:
 s=(R/'game'/n).read_text().replace('.png','.webp');s=re.sub(r'gui/([^\"\'\s]+)\.webp',r'gui/\1.png',s)
 if n=='screens.rpy':
  s=re.sub(r'    if renpy.os.environ.get\("BTM_QA"\).*?:\n        timer .*\n','',s)
  a=s.index('    if config.developer and renpy.has_screen("dev_herramientas"):',s.index('screen main_menu():'));b=s.index('    on "show"',a);s=s[:a]+s[b:]
 (P/'game'/n).write_text(s)
 manifest[n]={'fuente':hashlib.sha256((R/'game'/n).read_bytes()).hexdigest(),'demo':hashlib.sha256((P/'game'/n).read_bytes()).hexdigest()}
p=P/'game/options.rpy';p.write_text(p.read_text().replace('0.1.5','0.1.6').replace('v015','v016'))
# Mismo espacio de guardado015: actualización menor compatible, sin migración destructiva.
a=json.loads((P/'android.json').read_text());a.update(version='0.1.6',numeric_version=16);(P/'android.json').write_text(json.dumps(a,indent=2))
(D/'SINCRONIZACION.json').write_text(json.dumps(manifest,indent=2))
# Compilar con la misma cadena y límites, en destino nuevo.
s=(R/'tools/demo_20261012/compilar.py').read_text().replace("BLAH","")
s=s.replace("/Braviestale-entregas-20261012/demo'","/Braviestale-entregas-20261012/demo-v016'").replace("/'docs/demo_20261012'","/'docs/release_016_20261012'")
(R/'tools/release_016_20261012/compilar.py').write_text(s)
s=(R/'tools/demo_20261012/verificar_paquetes.py').read_text().replace("/Braviestale-entregas-20261012/demo'","/Braviestale-entregas-20261012/demo-v016'").replace("/'docs/demo_20261012/qa'","/'docs/release_016_20261012/qa'").replace("'/tmp/braviestale-demo015-linux'","'/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo-v016/qa-linux'").replace("versionName='0.1.5'","versionName='0.1.6'")
s=s.replace("assert '80_interfaz_combate_dones.rpyc' in hashes and '81_reanimacion_alquimia.rpyc' in hashes","assert all(n in hashes for n in ('80_interfaz_combate_dones.rpyc','81_reanimacion_alquimia.rpyc','82_mapa_continental.rpyc','83_mochila_materiales.rpyc'))")
(R/'tools/release_016_20261012/verificar_paquetes.py').write_text(s)
print('Demo0.1.6 independiente preparada:',len(files),'scripts; originales0.1.5 conservados.',flush=True)
