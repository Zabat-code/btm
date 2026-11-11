from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"game"/"python-packages"))
import unittest
from guardias_plan import variante,filtrar,GUARDIAS

class GuardiasTests(unittest.TestCase):
    def test_coliseo_fijo(self):
        for dia in range(1,32):
            for b in ('mañana','tarde','noche'):self.assertEqual(variante('entrada_coliseo',dia,b),'rubio_alto')
    def test_norte_solo_dos(self):
        self.assertEqual({variante('muralla',d,b) for d in range(1,5) for b in ('mañana','tarde','noche')},{'mujer_bronceada','corpulento'})
    def test_sur_solo_dos(self):
        self.assertEqual({variante('puertas_ciudadela',d,b) for d in range(1,5) for b in ('mañana','tarde','noche')},{'original_sin_arma','mujer'})
    def test_tanda_estable(self):self.assertEqual(variante('muralla',7,'tarde'),variante('muralla',7,'tarde'))
    def test_cambia_tanda(self):self.assertNotEqual(variante('muralla',7,'mañana'),variante('muralla',7,'tarde'))
    def test_cambia_dia(self):self.assertNotEqual(variante('muralla',7,'mañana'),variante('muralla',8,'mañana'))
    def test_repeticion_generico(self):self.assertEqual(variante('ciudadela_plaza',7,'tarde'),'original_sin_arma')
    def test_no_rubio_duplicado_arena(self):self.assertEqual(variante('coliseo',7,'tarde'),'original_sin_arma')
    def test_doble_coliseo(self):self.assertEqual(filtrar(['showman_coliseo','guardia_coliseo_izq','guardia_coliseo_der','viajera_coliseo']),['showman_coliseo','guardia_coliseo_izq','viajera_coliseo'])
    def test_prioridad_control_mision(self):self.assertEqual(filtrar(['guardia_puerta','elyra','guardia_control_ren']),['elyra','guardia_control_ren'])
    def test_civiles_inalterados(self):self.assertEqual(filtrar(['elyra','mira','dorian']),['elyra','mira','dorian'])
    def test_adicionales_no_duplican(self):self.assertEqual(filtrar(['guardia_coliseo_der','viajera_coliseo'],ocupado=True),['viajera_coliseo'])
    def test_no_muta(self):
        a=['guardia_puerta','soldado','elyra'];filtrar(a);self.assertEqual(a,['guardia_puerta','soldado','elyra'])
    def test_como_maximo_uno(self):
        for ocupado in (False,True):self.assertLessEqual(len(set(filtrar(list(GUARDIAS),ocupado)) & GUARDIAS),0 if ocupado else 1)

if __name__=='__main__':unittest.main(verbosity=2)
