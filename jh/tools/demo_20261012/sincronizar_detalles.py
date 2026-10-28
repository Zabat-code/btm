from pathlib import Path
import re,json,hashlib,shutil
R=Path('/home/gerardo/Desktop/btm/jh');O=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo');G=O/'proyecto/game'
# Traslado incremental: conservar optimización y corte propios de la demo.
files=['59_combos_freemium.rpy','81_reanimacion_alquimia.rpy','09_combate.rpy','11_mochila.rpy','23_recursos_manual.rpy','29_examen_aldric.rpy','21_aldenbrock_dialogos.rpy','31_ciudadela_dialogos.rpy','59_karmilla_auxilio.rpy','65_campana_nodos.rpy','66_campana_historia.rpy','67_campana_viajes.rpy','69_campana_final.rpy','80_interfaz_combate_dones.rpy','screens.rpy','29_visual_entrenamiento.rpy']
manifest={}
for name in files:
 src=R/'game'/name;t=src.read_text().replace('.png','.webp');t=re.sub(r'gui/([^\"\'\s]+)\.webp',r'gui/\1.png',t);(G/name).write_text(t);manifest[name]={'fuente_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'demo_sha256':hashlib.sha256((G/name).read_bytes()).hexdigest()}
(R/'docs/demo_20261012/DETALLES_INTEGRADOS.json').write_text(json.dumps(manifest,indent=2))
print('Copia demo sincronizada con',len(files),'scripts autorizados.')
