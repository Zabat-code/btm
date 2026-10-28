"""Regression tests for actual campaign state functions, without running Ren'Py.
Fixtures are synthetic; these tests do NOT certify graphics or combat balance.
Run: python3 tools/campana_20261024/test_state.py
"""
import re,textwrap,unittest
from pathlib import Path
from types import SimpleNamespace
PROJECT=Path(__file__).resolve().parents[2]

def load_function(file,name,scope):
    lines=(PROJECT/'game'/file).read_text(encoding='utf-8').splitlines()
    start=next(i for i,l in enumerate(lines) if re.match(r'    def '+re.escape(name)+r'\(',l))
    end=next((i for i in range(start+1,len(lines)) if lines[i].strip() and len(lines[i])-len(lines[i].lstrip())<=4),len(lines))
    exec(compile(textwrap.dedent('\n'.join(lines[start:end])),str(PROJECT/'game'/file),'exec'),scope)

class CampaignStateTests(unittest.TestCase):
    def setUp(self):
        self.store=SimpleNamespace(flags={'mira_reclutado':True,'theron_reclutado':True},
            continuidad_personajes={},party_activa=['mira','theron'],party_reserva=['mira','theron'],
            campana_escenas=[],caidos={'mira':2},estados_party={'mira':{'veneno':2}},
            inventario={'diarios_destigio':1,'diario_personal_ysolda':1,'tomo_1':1,
                'mapa_reunion_secta':1,'pocion':7,'eter':5,'espada_de_prueba':1},
            naufragio_estado={},armas_poseidas=['corte','proyectil'],armas_equipo={'prota':'espada_de_prueba'},
            arma_elegida='corte',nivel_arma={'corte':5,'proyectil':3},oro=101,
            barco_estado={'estado':'operativo'})
        self.rewards=[];self.resources={}
        def resources(pid):
            return self.resources.setdefault(pid,{}),100,50
        self.scope={'store':self.store,'ARQUETIPOS':{'mira':{},'theron':{}},
            'asalto_muerto':lambda pid:bool(self.store.flags.get(pid+'_muerto')),
            'registrar_recompensa':lambda *a,**kw:self.rewards.append(kw),
            'CAMPANA_EXPERIENCIA_HISTORIA':{'curso_vuelo':11000},
            'asegurar_recursos':resources,'ARMAS_POR_NOMBRE':{'espada_de_prueba':{}}}
        for name in ['campana_vivo','campana_roster','campana_estado_personaje','campana_cerrar_escena','campana_recuperar']:
            load_function('64_campana_estado.rpy',name,self.scope)
        load_function('67_campana_viajes.rpy','campana_aplicar_naufragio',self.scope)
    def call(self,name,*a,**kw):return self.scope[name](*a,**kw)
    def test_story_reward_is_once_only(self):
        self.assertTrue(self.call('campana_cerrar_escena','test',experiencia=30,oro=7))
        self.assertFalse(self.call('campana_cerrar_escena','test',experiencia=30,oro=7))
        self.assertEqual(len(self.rewards),1)
    def test_declared_milestone_experience_overrides_callsite(self):
        self.call('campana_cerrar_escena','curso_vuelo',experiencia=1)
        self.assertEqual(self.rewards[0]['experiencia'],11000)
    def test_permanent_death_cannot_be_undone_by_state_transition(self):
        self.call('campana_estado_personaje','theron','muerto','test')
        self.assertFalse(self.call('campana_estado_personaje','theron','disponible'))
        self.assertFalse(self.call('campana_vivo','theron'))
        self.assertNotIn('theron',self.store.party_activa+self.store.party_reserva)
    def test_capture_then_release_preserves_recruitment(self):
        self.call('campana_estado_personaje','mira','cautivo')
        self.assertNotIn('mira',self.store.party_activa+self.store.party_reserva)
        self.call('campana_estado_personaje','mira','disponible')
        self.assertIn('mira',self.store.party_reserva)
    def test_shipwreck_preserves_documents_and_mastery(self):
        self.call('campana_aplicar_naufragio')
        for key in ['diarios_destigio','diario_personal_ysolda','tomo_1','mapa_reunion_secta']:
            self.assertEqual(self.store.inventario[key],1,key)
        self.assertEqual(self.store.nivel_arma,{'corte':5,'proyectil':3})
        self.assertEqual(self.store.inventario['pocion'],4)
        self.assertEqual(self.store.inventario['eter'],3)
        self.assertEqual(self.store.inventario['espada_de_prueba'],0)
        self.assertEqual(self.store.oro,81)
    def test_shipwreck_is_idempotent_and_does_not_revive_crew(self):
        self.assertTrue(self.call('campana_aplicar_naufragio'))
        first=dict(self.store.inventario)
        self.assertFalse(self.call('campana_aplicar_naufragio'))
        self.assertEqual(self.store.inventario,first)
        self.assertFalse(self.call('campana_vivo','gorrak'))
        self.assertEqual(self.store.barco_estado['estado'],'destruido')
    def test_recovery_cannot_resurrect_story_dead_companion(self):
        self.call('campana_estado_personaje','mira','muerto')
        self.assertFalse(self.call('campana_recuperar','mira'))
        self.assertNotIn('mira',self.resources)
    def test_recovery_clears_combat_fall_and_statuses(self):
        self.assertTrue(self.call('campana_recuperar','mira',.45))
        self.assertEqual(self.resources['mira'],{'hp':45,'mp':22})
        self.assertNotIn('mira',self.store.caidos)
        self.assertEqual(self.store.estados_party['mira'],{})

if __name__=='__main__':unittest.main(verbosity=2)
