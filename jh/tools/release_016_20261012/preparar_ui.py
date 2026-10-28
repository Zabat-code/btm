from pathlib import Path
import shutil
R=Path('/home/gerardo/Desktop/btm/jh');B=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo-v016');S=B/'proyecto/game';Q=B/'qa-ui';G=Q/'game';G.mkdir(parents=True,exist_ok=True)
for p in S.glob('*.rpy'):shutil.copy2(p,G/p.name)
for n in ('images','audio','gui','data','python-packages','tl'):
 if not (G/n).exists():(G/n).symlink_to(S/n)
qa=(R/'tools/mochila_ui_20261012/qa.rpy').read_text().replace("/home/gerardo/Desktop/Braviestale-Interfaz-revision-20261012",str(B/'qa-ui-capturas'))
(G/'99_qa_ui.rpy').write_text(qa)
p=G/'screens.rpy';s=p.read_text();s=s.replace('screen choice(items):\n','screen choice(items):\n    if getattr(store, "um_tienda", False):\n        timer 1 repeat True action Function(um_miranda, items)\n',1).replace('screen say(who, what, dialogue_color="#9da7b5"):\n','screen say(who, what, dialogue_color="#9da7b5"):\n    if getattr(store, "um_tienda", False):\n        timer 1 repeat True action Function(um_miranda)\n',1);p.write_text(s)
print(Q)
