import unittest,sys,os
from pathlib import Path
ROOT=Path(os.environ.get('JH_TEST_ROOT',Path(__file__).resolve().parents[2]))
sys.path.insert(0,str(ROOT/'game/python-packages'))
import alquimia_og as a
import comercio_regional as c
class Reglas(unittest.TestCase):
 def test_nueve_runas_solo_elfos(self):
  self.assertEqual(len(a.RUNAS_OG),9)
  self.assertEqual(set(a.RUNAS_OG),set(a.APOYO_OG)|set(a.ELEMENTOS_OG))
 def test_apoyo_estados_compartidos(self):
  self.assertEqual(set(a.APOYO_OG.values()),{'runa_ataque_doble','runa_defensa_doble','runa_velocidad_doble'})
 def test_medicina_t(self):self.assertEqual(a.restauracion('solucion_medica_t',1,3,100,50),(100,3))
 def test_dutonico(self):self.assertEqual(a.restauracion('dutonico',1,1,100,100),(1,51))
 def test_tritonico(self):self.assertEqual(a.restauracion('tritonico',1,1,100,50),(1,50))
 def test_berrodio(self):
  for i in ('berrodio','berrodio_triple'):self.assertEqual(a.restauracion(i,1,1,100,50),(100,50))
 def test_no_reanima(self):
  for i in a.MEDICINAS:self.assertEqual(a.restauracion(i,0,0,100,50),(0,0))
 def test_explosion_cuarenta_no_letal(self):
  self.assertEqual(a.dano_granada(100,100),40);self.assertEqual(a.dano_granada(1,100),0);self.assertEqual(a.dano_granada(20,100),19)
 def test_tritonico_distribucion(self):
  for r in ('EXT','SLV','QAZ'):
   self.assertNotIn('tritonico',c.botica(r,{}));self.assertIn('tritonico',c.botica(r,{'danques_tritonico':True}))
  for r in ('ALD','BAL','CID','ROV','WYN','LUM'):self.assertNotIn('tritonico',c.botica(r,{'danques_tritonico':True}))
 def test_t_exclusiva_quazelia(self):
  for r in ('EXT','SLV','ALD','BAL','CID'):self.assertNotIn('solucion_medica_t',c.botica(r,{}))
  self.assertIn('solucion_medica_t',c.botica('QAZ',{}))
 def test_mercados_iniciales_no_se_actualizan(self):
  self.assertEqual(c.botica('BAL',{}),c.botica('BAL',{'danques_tritonico':True,'llegada_quazelia':True}))
if __name__=='__main__':unittest.main(verbosity=2)
