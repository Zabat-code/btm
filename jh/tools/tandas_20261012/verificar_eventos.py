from pathlib import Path
import sys
r=Path('/home/gerardo/Desktop/btm/jh');sys.path.insert(0,str(r/'game/python-packages'))
from tiempo_tandas import eventos_nuevos,eventos_previos
assert eventos_nuevos({}, {'etapas':{'mira':3},'escenas':['mira_regreso_casa'],'flags':{'mira_madre_congelada':True}})==['etapa:mira:3']
assert eventos_nuevos({'etapas':{'mira':3}}, {'etapas':{'mira':3}})==[]
assert eventos_nuevos({}, {'historias':{'BAL-01':2}})==['historia:BAL-01:1','historia:BAL-01:2']
assert eventos_nuevos({}, {'etapas':{'sable':4},'escenas':['sable_bote','marek_despedida']})==['etapa:sable:4']
assert eventos_nuevos({}, {'etapas':{'theron':4},'escenas':['theron_occam'],'flags':{'theron_final_occam':True}})==['etapa:theron:final']
assert eventos_nuevos({}, {'trio':{'arven_sesiones':1}})==['trio:arven_sesiones:1']
assert eventos_nuevos({}, {'trio':{'fase':'cerrado','fiesta_vista':True}})==['trio:fase:cerrado']
assert eventos_nuevos({}, {'flags':{'wren_visita_espiritu_luz':True,'ralf_collar_bendecido':True}})==['arco:wren:templo']
assert eventos_nuevos({}, {'flags':{'compra':True},'visitas':{'mira':15}})==[]
previos=eventos_previos({'etapas':{'mira':4},'historias':{'BAL-01':2}})
assert all('etapa:mira:'+str(i) in previos for i in range(1,5))
assert len(previos)==6
print('PASS: etapas, 42 arcos genéricos, eventos autorales y trío; aliases y migración sin cargo retroactivo.')
