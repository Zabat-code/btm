"""Regression coverage for regional secondaries and the authored trio.
Run with python3 tools/secundarias_20261025/test_integracion.py.
Synthetic fixtures; does not certify combat balance or visual presentation.
"""
from pathlib import Path
import copy,importlib,json,sys,unittest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'game/python-packages'))
h=importlib.import_module('historias_ciudades')
names=importlib.import_module('nombres_regionales')
migrar_nombres_diario=names.migrar_nombres_diario
aplicar_nombres_regionales=names.aplicar_nombres_regionales
DATA=json.loads((ROOT/'game/data/historias_postdemo.json').read_text())

class SecundariasTests(unittest.TestCase):
    def test_all_regional_stories_complete_and_reward_once(self):
        state=h.estado_inicial()
        for mid,arc in DATA['arcos'].items():
            for i,scene in enumerate(arc['escenas']):
                pick=scene.get('opciones',[{}])[0].get('id')
                state=h.avanzar_escena(state,mid,i,arc,pick,'encuentro' in scene)
            state,awarded=h.marcar_recompensa(state,mid,arc)
            self.assertTrue(awarded,mid)
            again,awarded=h.marcar_recompensa(state,mid,arc)
            self.assertFalse(awarded,mid);self.assertEqual(again,state)
        self.assertEqual(len(state['arcos']),len(DATA['arcos']))
    def test_every_authored_choice_is_valid_without_mutating_input(self):
        for mid,arc in DATA['arcos'].items():
            state=h.estado_inicial()
            for i,scene in enumerate(arc['escenas']):
                before=copy.deepcopy(state)
                out=state
                for option in scene.get('opciones',[{'id':None}]):
                    out=h.avanzar_escena(state,mid,i,arc,option['id'])
                    self.assertEqual(h.progreso_arco(out,mid)['paso'],i+1)
                    self.assertEqual(state,before)
                state=out
    def test_generator_preserves_approved_clivia(self):
        profiles=json.loads((ROOT/'tools/historias_ciudades/nombres_regionales.json').read_text())
        self.assertEqual(profiles['personajes']['ilis_rovena']['nombre'],'Clivia')
        self.assertEqual(aplicar_nombres_regionales(DATA,profiles)['personajes']['ilis_rovena']['nombre'],'Clivia')
    def test_old_azucena_save_updates_name_but_not_progress(self):
        missions={'trio_ilis':{'titulo':'El agua que no cura','objetivo':'Habla con Azucena','progreso':'2/4','estado':'activa'},'other':{'prosa':'Azucena es otra persona'}}
        events=[{'texto':'Azucena formó equipo con Arven y Fael.'}]
        m,e=migrar_nombres_diario(missions,events,DATA)
        self.assertEqual(m['trio_ilis']['objetivo'],'Habla con Clivia')
        self.assertEqual(m['trio_ilis']['progreso'],'2/4')
        self.assertEqual(m['other'],missions['other'])
        self.assertEqual(e[0]['texto'],'Clivia formó equipo con Índigo y Bautista.')
        self.assertEqual(events[0]['texto'],'Azucena formó equipo con Arven y Fael.')
    def test_fael_only_offered_at_next_actual_contact(self):
        for step,node in [(0,'wyn_taberna'),(1,'wyn_templo'),(2,'wyn_taberna'),(3,'wyn_taberna'),(4,None)]:
            self.assertEqual(h.nodo_trio_fael({'fael_paso':step}),node)
    def test_clivia_guide_advances_and_disappears_when_complete(self):
        first=h.objetivos_trio({'ilis_paso':1})['trio_ilis']
        next_=h.objetivos_trio({'ilis_paso':2})['trio_ilis']
        self.assertNotEqual(first['objetivo'],next_['objetivo'])
        self.assertEqual(first['progreso'],'1/4')
        self.assertNotIn('trio_ilis',h.objetivos_trio({'ilis_paso':4}))
    def test_reunion_becomes_visible_after_three_personal_arcs(self):
        state: dict[str, object]={'arven_sesiones':3,'ilis_paso':4,'fael_paso':4}
        self.assertIn('trio_reencuentro',h.objetivos_trio(state))
        state['fase']='formados'
        self.assertNotIn('trio_reencuentro',h.objetivos_trio(state))
    def test_fael_guide_targets_master_then_returns_to_tavern(self):
        a=h.objetivos_trio({'fael_paso':1})['trio_fael']
        b=h.objetivos_trio({'fael_paso':2})['trio_fael']
        self.assertIn('Anselmo',a['objetivo']);self.assertIn('taberna',b['objetivo'])
    def test_journal_sync_is_idempotent_and_preserves_completed_missions(self):
        import re,textwrap
        from types import SimpleNamespace
        lines=(ROOT/'game/68_trio_y_subsuelo.rpy').read_text().splitlines()
        start=next(i for i,l in enumerate(lines) if l.startswith('    def trio_sincronizar_diario():'))
        end=next(i for i in range(start+1,len(lines)) if lines[i].strip() and len(lines[i])-len(lines[i].lstrip())<=4)
        store=SimpleNamespace(diario_misiones_secundarias={'other':{'estado':'activa','objetivo':'Original'}})
        trio={'ilis_paso':2,'fael_paso':1}
        scope={'store':store,'_trio_copiar':copy.deepcopy,'campana_activa':lambda:True,
            'asegurar_estado_progreso':lambda:None,'objetivos_trio':h.objetivos_trio,'trio_estado':lambda:trio}
        exec(textwrap.dedent('\n'.join(lines[start:end])),scope)
        sync=scope['trio_sincronizar_diario'];sync()
        first=copy.deepcopy(store.diario_misiones_secundarias);sync()
        self.assertEqual(first,store.diario_misiones_secundarias)
        self.assertEqual(first['other']['objetivo'],'Original')
        store.diario_misiones_secundarias['trio_ilis']['estado']='completada'
        store.diario_misiones_secundarias['trio_ilis']['objetivo']='Completada'
        sync();self.assertEqual(store.diario_misiones_secundarias['trio_ilis']['objetivo'],'Completada')
        scope['campana_activa']=lambda:False
        trio['fael_paso']=2
        first=copy.deepcopy(store.diario_misiones_secundarias);sync()
        self.assertEqual(first,store.diario_misiones_secundarias)

    def test_minimal_legacy_data_remains_supported(self):
        missions={'unrelated':{'estado':'completada'}}
        self.assertEqual(migrar_nombres_diario(missions,[],{'arcos':{}}),(missions,[]))

    def test_expedition_branch_is_fixed_before_later_victory(self):
        original={'fase':'duelo'}
        out=h.decidir_expedicion(original,False)
        self.assertEqual(out['rama'],'desaparecidos');self.assertEqual(original,{'fase':'duelo'})
        self.assertEqual(h.decidir_expedicion(original,True)['rama'],'regreso')
    def test_completed_scene_cannot_be_advanced_twice(self):
        mid,arc=next(iter(DATA['arcos'].items()));s=h.estado_inicial()
        option=arc['escenas'][0].get('opciones',[{}])[0].get('id')
        s=h.avanzar_escena(s,mid,0,arc,option)
        with self.assertRaises(ValueError):h.avanzar_escena(s,mid,0,arc,option)

if __name__=='__main__':unittest.main(verbosity=2)
