import copy
import sys
from pathlib import Path
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'game/python-packages'))
from maque_estado import normalizar, transicion

class MaqueEstadoTest(unittest.TestCase):
    def paso(self,s,e,d=4,b='mañana',p=True):
        before=copy.deepcopy(s)
        r=transicion(s,e,d,b,preparado=p)
        self.assertEqual(s,before,'La transición mutó el estado de entrada')
        return r
    def listo(self):
        s={}
        for e in ('hallar_lio','acompanar_lio','recuerdo_lio','integrar_lio','activar'):
            s=self.paso(s,e)
        return s
    def primera(self):
        return self.paso(self.listo(),'noche',4,'noche')
    def segunda(self):
        s=self.paso(self.primera(),'informar_1',5)
        s=self.paso(s,'investigar',5)
        return self.paso(s,'noche',5,'noche')
    def rastro(self):
        s=self.paso(self.segunda(),'informar_2',6)
        s=self.paso(s,'preparar_guardia',6)
        return self.paso(s,'vigilar',6,'noche')
    def cueva(self):
        return self.paso(self.rastro(),'entrar',6,'noche')
    def final(self):
        s=self.cueva()
        for e in ('zombis','aranas','foco','vencer_maque','cerrar_rescate'):
            s=self.paso(s,e,6,'noche')
        return s
    def test_guardada_anterior_no_rapta(self):
        s=normalizar({});self.assertEqual(s['perdidos'],());self.assertEqual(s['fase'],'dormida')
    def test_normalizar_conserva_datos(self):
        self.assertEqual(normalizar({'dato_futuro':2})['dato_futuro'],2)
    def test_intro_no_puede_saltarse(self):
        self.assertEqual(self.paso({},'integrar_lio')['lio'],'no_visto')
    def test_intro_completa(self):
        self.assertEqual(self.listo()['lio'],'integrado')
    def test_no_iniciar_sin_historias_previas(self):
        s=self.listo();s['fase']='dormida'
        self.assertEqual(self.paso(s,'activar',p=False)['fase'],'dormida')
    def test_no_activar_sin_lio(self):
        self.assertEqual(self.paso({},'activar')['fase'],'dormida')
    def test_iniciar_de_noche_espera_otra_noche(self):
        s=self.listo();s['fase']='dormida'
        s=self.paso(s,'activar',4,'noche')
        self.assertEqual(s['proxima_noche'],5)
    def test_no_raptos_de_dia(self):
        self.assertEqual(self.paso(self.listo(),'noche')['fase'],'espera_1')
    def test_primer_rapto_milo(self):
        self.assertEqual(self.primera()['perdidos'],('milo_orfanato',))
    def test_una_misma_noche_no_duplica(self):
        s=self.primera();self.assertEqual(self.paso(s,'noche',4,'noche'),s)
    def test_segundo_rapto_no_sin_investigar(self):
        s=self.primera();self.assertEqual(self.paso(s,'noche',20,'noche'),s)
    def test_dos_raptos_nunca_misma_noche(self):
        s=self.paso(self.primera(),'informar_1',4,'noche')
        s=self.paso(s,'investigar',4,'noche')
        self.assertEqual(self.paso(s,'noche',4,'noche')['perdidos'],('milo_orfanato',))
    def test_segundo_rapto_nico(self):
        self.assertEqual(self.segunda()['perdidos'],('milo_orfanato','nico_orfanato'))
    def test_tercero_solo_en_guardia(self):
        s=self.paso(self.segunda(),'informar_2',6)
        s=self.paso(s,'preparar_guardia',6)
        self.assertEqual(self.paso(s,'noche',20,'noche'),s)
    def test_guardia_sin_adelantarse(self):
        s=self.paso(self.segunda(),'informar_2',5,'noche');s=self.paso(s,'preparar_guardia',5,'noche')
        self.assertEqual(self.paso(s,'vigilar',5,'noche')['fase'],'guardia')
    def test_tercer_rapto_con_marca(self):
        s=self.rastro();self.assertTrue(s['marca']);self.assertEqual(len(s['perdidos']),3)
    def test_cueva_no_accesible_antes_del_rastro(self):
        self.assertEqual(self.paso(self.listo(),'entrar',4,'noche')['fase'],'espera_1')
    def test_cueva_no_accesible_de_dia(self):
        self.assertEqual(self.paso(self.rastro(),'entrar',7)['fase'],'rastro')
    def test_reentrada_conserva_salas(self):
        s=self.paso(self.cueva(),'zombis',6,'noche')
        self.assertEqual(self.paso(s,'entrar',7,'noche')['salas'],('zombis',))
    def test_aranas_no_antes_de_zombis(self):
        self.assertEqual(self.paso(self.cueva(),'aranas')['salas'],())
    def test_foco_no_antes_de_aranas(self):
        self.assertFalse(self.paso(self.cueva(),'foco')['foco'])
    def test_jefe_no_antes_de_romper_foco(self):
        s=self.paso(self.cueva(),'zombis');s=self.paso(s,'aranas')
        self.assertEqual(self.paso(s,'vencer_maque')['fase'],'cueva')
    def test_escena_final_libera_los_tres(self):
        s=self.final();self.assertEqual(s['fase'],'cerrada');self.assertEqual(s['perdidos'],())
    def test_premio_no_antes_de_rescate(self):
        self.assertFalse(self.paso(self.cueva(),'cobrar')['recompensa'])
    def test_premio_idempotente(self):
        s=self.paso(self.final(),'cobrar');self.assertTrue(s['recompensa']);self.assertEqual(self.paso(s,'cobrar'),s)
    def test_completada_no_reabre(self):
        self.assertEqual(self.paso(self.final(),'activar'),self.final())
    def test_refugiados_requieren_asalto(self):
        self.assertEqual(self.paso({},'ofrecer_refugiados',p=False)['refugiados'],'pendiente')
    def test_refugiados_se_entregan_una_vez(self):
        s=self.paso({},'ofrecer_refugiados');s=self.paso(s,'entregar_refugiados')
        self.assertEqual(s['refugiados'],'entregados');self.assertEqual(self.paso(s,'ofrecer_refugiados'),s)
    def test_evento_inexistente_falla_explicito(self):
        with self.assertRaises(ValueError):self.paso({},'inventado')
if __name__=='__main__':unittest.main(verbosity=2)
