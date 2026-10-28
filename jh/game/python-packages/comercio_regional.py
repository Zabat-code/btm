"""Regional commerce policy, independent from Ren'Py and saved game state.
Uses existing item/weapon IDs; does not create spells, guns or new plot facts.
"""
TOPES_ARMAS={'ALD':3,'ALD_REGRESO':5,'CID':9,'BAL':5,'ROV':6,'WYN':6,'LUM':7,'SLV':7,'EXT':9,'QAZ':10}
NIVEL_CLIENTE={1:0,2:0,3:0,4:13,5:13,6:20,7:25,8:30,9:35,10:40}
PRECIOS={'pocion':20,'dupocion':40,'eter':45,'antidoto':30,'estimulante':70,'bateria':95,'desfibrilador':1000}
BASE=('pocion','dupocion','eter','antidoto','estimulante')
PRECIOS.update(dutonico=90,tritonico=180,solucion_medica_t=120,berrodio=300,berrodio_triple=750)

def runas_og(region):
    from alquimia_og import RUNAS_OG
    return {it:datos['precio'] for it,datos in RUNAS_OG.items()} if region=='SLV' else {}

def catalogo_armas(armas,region,nivel):
    # One canonical entry per stable ID, matching the existing equipment index.
    canon={a['nombre_interno']:a for a in armas}
    tope=TOPES_ARMAS.get(region,3)
    return sorted((a for a in canon.values() if a['variante']==0 and a['nivel']<=tope
        and nivel>=NIVEL_CLIENTE.get(a['nivel'],999)),key=lambda a:(a['familia'],a['nivel'],a['nombre_interno']))

def botica(region,flags=None):
    flags=flags or {}
    items=list(BASE)
    if region in ('ROV','WYN','LUM','SLV','EXT','QAZ'):items+=['dutonico']
    if region in ('EXT','QAZ'):items+=['berrodio']
    if region in ('EXT','SLV','QAZ') and flags.get('danques_tritonico'):items+=['tritonico']
    if region=='QAZ':items+=['solucion_medica_t','berrodio_triple']
    if region in ('EXT','QAZ','CID'):items+=['bateria','desfibrilador']
    if region=='QAZ':items.remove('estimulante')
    return {i:PRECIOS[i] for i in items}

def permite_runas(region):return region!='QAZ'

def titulo(region,servicio):
    if region=='QAZ':
        return {'botica':'Suministros médicos','herreria':'Taller de precisión','templo':'Centro médico del Memorial'}[servicio]
    if region=='EXT':
        return {'botica':'Suministros médicos y militares','herreria':'Armería militar y equipo de alta gama','templo':'Atención tecnomágica'}[servicio]
    return {'botica':'Boticaria','herreria':'Armería','templo':'Atención del templo'}[servicio]

def nombre_local(region,item,habitual):
    if region=='QAZ':return {'pocion':'Solución médica','dupocion':'Solución médica doble','eter':'Tónico de recuperación','antidoto':'Antídoto clínico','bateria':'Batería médica','desfibrilador':'Desfibrilador'}.get(item,habitual)
    return habitual
