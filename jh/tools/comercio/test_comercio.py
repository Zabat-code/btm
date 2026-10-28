import os,sys,importlib,json,textwrap,types,unittest
from pathlib import Path
ROOT=Path(os.environ.get('JH_TEST_ROOT',str(Path(__file__).resolve().parents[2])))
sys.path.insert(0,str(ROOT/'game/python-packages'))
c=importlib.import_module('comercio_regional')

def scope():
 world=importlib.import_module('campana_mundo').construir_mundo()
 s=types.SimpleNamespace(nivel=40,oro=10000,inventario={},current_node='bal_herreria')
 env={'renpy':types.SimpleNamespace(file=lambda f:open(ROOT/'game'/f,'rb')),'store':s,'NODOS':world['nodos'],'acciones_arcos_nodo':lambda n:[],'MANUAL_SECCIONES':[],
 'campana_region':lambda n=None:world['nodos'].get(n or s.current_node,{}).get('region_campana'),'nodo_abierto_por_horario':lambda n:True,'precio_con_carisma':lambda p:p,'catalogo_regional_armas':c.catalogo_armas}
 lines=(ROOT/'game/79_armas_accesibles.rpy').read_text().splitlines();end=next(i for i,l in enumerate(lines) if l.startswith('label arsenal_comercio'))
 exec(textwrap.dedent('\n'.join(lines[8:end])),env)
 env['limite_compra']=lambda item,precio:max(0,min(10-s.inventario.get(item,0),s.oro//precio))
 def comprar(item,precio,cantidad):
  n=min(cantidad,env['limite_compra'](item,precio));s.inventario[item]=s.inventario.get(item,0)+n;s.oro-=n*precio;return n
 env['comprar_cantidad']=comprar
 env['equipo_roster']=lambda:[];env['equipo_objeto']=lambda pid:None
 return env,s,world
class Tests(unittest.TestCase):
 def test_every_regional_smith_has_all_six_families_and_no_drop_variants(self):
  e,s,w=scope()
  for region,city in w['ciudades'].items():
   rows=e['armas_visibles_en'](city['servicios']['herreria'])
   self.assertEqual({a['familia'] for a in rows},set(e['ARMAS_SISTEMA']),region)
   self.assertTrue(all(a['variante']==0 for a in rows),region)
   self.assertEqual(len(rows),len({a['nombre_interno'] for a in rows}),region)
 def test_stock_does_not_depend_on_where_player_currently_stands(self):
  e,s,w=scope();s.current_node='qaz_taller'
  self.assertEqual(e['armas_visibles_en']('bal_herreria'),c.catalogo_armas(e['TODAS_ARMAS'],'BAL',40))
 def test_regional_tier_limits_are_different(self):
  e,s,w=scope();caps={r:max(x['nivel'] for x in e['armas_visibles_en'](v['servicios']['herreria'])) for r,v in w['ciudades'].items()}
  self.assertLess(caps['BAL'],caps['EXT']);self.assertLess(caps['ROV'],caps['QAZ'])
 def test_weapon_purchase_refuses_invalid_place_and_inventory_overflow(self):
  e,s,w=scope();item=e['armas_visibles_en']('bal_herreria')[0]['nombre_interno'];s.current_node='bal_herreria';s.inventario[item]=10;gold=s.oro
  self.assertFalse(e['arsenal_comprar'](item));self.assertEqual(s.oro,gold)
  s.inventario[item]=0;s.current_node='bal_plaza';self.assertFalse(e['arsenal_comprar'](item))
 def test_quazelia_no_runes_and_uses_medical_technology(self):
  self.assertFalse(c.permite_runas('QAZ'));self.assertTrue(c.permite_runas('EXT'))
  self.assertIn('desfibrilador',c.botica('QAZ'));self.assertIn('bateria',c.botica('QAZ'));self.assertNotIn('estimulante',c.botica('QAZ'))
 def test_supplies_cover_playable_needs_without_reanimador_legacy(self):
  for region in ('BAL','ROV','WYN','LUM','SLV','EXT','QAZ'):
   self.assertTrue({'pocion','dupocion','eter','antidoto'}<=set(c.botica(region)))
   self.assertNotIn('reanimador',c.botica(region))
 def test_basic_cities_keep_non_machine_resuscitation(self):
  for region in ('BAL','ROV','WYN','LUM','SLV'):
   self.assertIn('estimulante',c.botica(region));self.assertNotIn('desfibrilador',c.botica(region))
 def test_legendary_progression_not_exposed_at_level_one(self):
  e,s,w=scope();self.assertTrue(all(a['nivel']<=3 for a in c.catalogo_armas(e['TODAS_ARMAS'],'EXT',1)))
 def test_thrain_level_13_unlocks_four_and_five(self):
  e,s,w=scope();stock=c.catalogo_armas(e['TODAS_ARMAS'],'CID',13)
  self.assertTrue({4,5}<={a['nivel'] for a in stock});self.assertFalse(any(a['nivel']>5 for a in stock))
if __name__=='__main__':unittest.main(verbosity=2)
