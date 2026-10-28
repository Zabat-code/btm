import unittest,sys,os,copy
from pathlib import Path
from types import SimpleNamespace
ROOT=Path(os.environ.get("JH_TEST_ROOT",Path(__file__).resolve().parents[2]))
sys.path.insert(0,str(ROOT/"game/python-packages"))
import alquimia_og as a
class EscoltaUnica(unittest.TestCase):
 def test_repulsivo_agrega_dos_y_no_acumula(self):
  self.assertTrue(hasattr(a,"repulsivo"),"Falta el ensayo del repelente de escolta única")
  e=SimpleNamespace(hp=120,hp_max=120,atk=20,df=11,mdef=8,estados={},vivo=True)
  originales=[e]; resultado=a.repulsivo(originales)
  self.assertEqual(len(resultado),3)
  self.assertIs(resultado[0],e)
  for x in resultado:
   self.assertEqual(x.df,22);self.assertEqual(x.mdef,16);self.assertEqual(x.atk,28)
   self.assertTrue(x.danques_berserk)
  a.repulsivo(resultado)
  self.assertEqual(len(resultado),3);self.assertEqual(e.df,22)
 def test_voces_seis_personajes_cuatro_eventos(self):
  self.assertTrue(hasattr(a,'VOCES_UNICA'),'Faltan voces para el acompañante de escolta única')
  self.assertEqual(set(a.VOCES_UNICA),{'mira','dorian','wren','theron','elyra','sable'})
  for bank in a.VOCES_UNICA.values():self.assertEqual(set(bank),{'senuelo','granada','pocion','efecto'})
if __name__=="__main__":unittest.main(verbosity=2)
