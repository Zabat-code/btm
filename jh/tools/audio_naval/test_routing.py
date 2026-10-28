import ast,textwrap,unittest,os
from pathlib import Path
from types import SimpleNamespace as NS
ROOT=Path(os.environ.get('JH_TEST_ROOT',Path(__file__).resolve().parents[2]))
def functions(path,marker):
 text=(ROOT/path).read_text().split(marker,1)[1]
 lines=[]
 for line in text.splitlines():
  if line.lstrip().startswith('#'):continue
  if line and not line.startswith((' ','#')):break
  lines.append(line)
 return [node for node in ast.parse(textwrap.dedent('\n'.join(lines))).body if isinstance(node,ast.FunctionDef)]
def setup():
 store=NS(current_node='ext_muelle')
 env={'store':store,'NODOS':{'barco_proa':{'region_campana':'BARCO'},'ext_muelle':{'region_campana':'EXT'},'coliseo':{}},'mostrar_recursos_enemigo':lambda e:True}
 base=next(n for n in functions('game/00_audio.rpy','init -30 python:\n') if n.name=='audio_battle_theme')
 exec(compile(ast.Module(body=[base],type_ignores=[]),'base','exec'),env)
 env['_audio_v3_battle_anterior']=env['audio_battle_theme']
 nodes=[n for n in functions('game/76_audio_regiones_v3.rpy','init 998 python:\n') if n.name=='audio_battle_theme']
 exec(compile(ast.Module(body=nodes,type_ignores=[]),'v3','exec'),env)
 return env
class Naval(unittest.TestCase):
 def test_barco_usa_su_cancion(self):
  env=setup();self.assertEqual(env['audio_battle_theme'](NS(bg_combate='bg_barco_combate',enemies=[],nonlethal=False)),'battle_ship_theme')
 def test_piratas_no_usan_coliseo(self):
  env=setup();self.assertEqual(env['audio_battle_theme'](NS(bg_combate='bg_barco_combate',enemies=[],nonlethal=True)),'battle_ship_theme')
 def test_jefe_naval_conserva_tema_barco(self):
  env=setup();self.assertEqual(env['audio_battle_theme'](NS(bg_combate='bg_barco_combate',enemies=[NS(es_jefe=True)],nonlethal=False)),'battle_ship_theme')
 def test_region_barco_es_respaldo(self):
  env=setup();env['store'].current_node='barco_proa';self.assertEqual(env['audio_battle_theme'](NS(enemies=[],nonlethal=False)),'battle_ship_theme')
 def test_duelo_terrestre_no_cambia(self):
  env=setup();env['store'].current_node='coliseo';self.assertEqual(env['audio_battle_theme'](NS(bg_combate='bg_coliseo',enemies=[],nonlethal=True)),'coliseum_duel')
 def test_jefe_terrestre_no_cambia(self):
  env=setup();self.assertEqual(env['audio_battle_theme'](NS(bg_combate='bg_combate_bosque',enemies=[NS(es_jefe=True)],nonlethal=False)),'battle_boss')
 def test_dragon_especial_no_cambia(self):
  env=setup();self.assertEqual(env['audio_battle_theme'](NS(bg_combate='bg_combate_bosque',enemies=[NS(db_id='dragon_falla',es_jefe=True)],nonlethal=False)),'battle_dragon')
 def test_final_no_cambia(self):
  env=setup();self.assertEqual(env['audio_battle_theme'](NS(bg_combate='bg_combate_bosque',enemies=[NS(ai_profile='destigio_final',es_jefe=True)],nonlethal=False)),'battle_miasma')
 def test_muello_no_es_combate_naval(self):
  env=setup();self.assertEqual(env['audio_battle_theme'](NS(bg_combate='bg_combate_bosque',enemies=[],nonlethal=False)),'battle_folk')
if __name__=='__main__':unittest.main(verbosity=2)
