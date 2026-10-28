"""Conectar criaturas ilustradas a la continuación sin alterar la demo."""
from pathlib import Path
import hashlib
import json
import shutil
import sys

ROOT=Path(__file__).resolve().parents[2]
CARPETAS=ROOT/'docs/arte/enemigos120_20261008'
FICHAS=json.loads((CARPETAS/'FICHAS_Y_PROMPTS.json').read_text())['recursos']
TANDA=json.loads((CARPETAS/'TANDA_GENERADA_EN_PAUSA.json').read_text())['recursos']


def incorporar():
    destinos=ROOT/'game/images/enemigos/historias'
    destinos.mkdir(exist_ok=True)
    originales={}
    # El monstruo marino ya se produjo antes de la pausa: no repetir generación.
    marino=next(f for f in TANDA if f['id']=='monstruo_marino' and f['tipo']=='sprite')
    origen=Path(marino['archivo_generado'])
    destino=destinos/'monstruo_marino-v1.png'
    if not destino.exists(): shutil.copy2(origen,destino)
    originales['monstruo_marino']=str(destino.relative_to(ROOT/'game'))
    zombi=destinos/'caballero_zombi-v1.png'
    if zombi.is_file(): originales['caballero_zombi']=str(zombi.relative_to(ROOT/'game'))
    bases={f['id']:f for f in FICHAS}
    # Niveles regionales fijos. Los valores de las propuestas de arte llegaban a
    # 60; el recorrido jugable actual de estas ciudades usa niveles 15–40.
    niveles={'norte_ciudadela':17,'subsuelo':20,'mar_abierto':22,
        'caleta_rovena':19,'bosque_costero':18,'bahia_wyndmere':23,
        'lumenia':30,'slevferia':32,'extenia':26,
        'continente_olvidado':40,'quazelia':31}
    debilidades={'tierra':'aire','agua':'fuego','fuego':'agua','aire':'tierra','sombra':'luz','luz':'sombra'}
    arte={}; enemigos={}
    botines = {
        'cabra_pizarra':'cuero_duro', 'lince_cristal':'piel_manchada', 'buitre_risco':'pluma_negra',
        'salamandra_basalto':'mineral_bruto', 'armadillo_ocre':'caparazon_duro',
        'arana_pedernal':'placa_osea', 'geko_fosil':'escama_ceniza', 'escarabajo_cuarzo':'mineral_bruto',
        'dragon_falla':'escama_dragon', 'mantarraya_veladora':'aleta_dura',
        'pez_espada_abismal':'aleta_dura', 'anguila_farol':'escama_azul', 'pulpo_corsario':'perla_turbia',
        'medusa_campana':'cristal_marino', 'tortuga_arrecife':'caparazon_duro', 'garza_lancera':'pluma_salina',
        'leon_marino_escarcha':'cuero_salado', 'nautilo_baluarte':'caparazon_duro',
        'ciervo_espino':'madera_dura', 'zorro_linternas':'piel_manchada', 'oso_colmenar':'cuero_duro',
        'polilla_oraculo':'polvo_sombra', 'mantis_orquidea':'petalo_alraune', 'buho_musgoso':'pluma_negra',
        'tejon_ferromante':'mineral_bruto', 'hongo_peregrino':'savia_eterea', 'centinela_sauce':'madera_elfica',
        'minotauro_alfarero':'cuero_duro', 'esfinge_marfil':'cristal_espiritual',
        'camaleon_vitreo':'cristal_marino', 'fenix_ceramica':'cristal_fuego',
        'gargola_carillon':'mineral_bruto', 'duelista_mantis':'placa_osea', 'hidra_salobre':'escama_azul',
        'acechador_pangolin':'placa_osea', 'escorpion_espejo':'aguijon_manticora',
        'quimera_cuervo':'pluma_negra', 'automata_libelula':'chatarra', 'topo_ferreo':'mineral_bruto',
        'monstruo_marino':'aleta_dura', 'caballero_zombi':'tela_gruesa',
    }
    ids=[f['id'] for f in FICHAS if f['origen']=='diseño original nuevo']+list(originales)
    for eid in ids:
        f=bases[eid]; ruta=originales.get(eid) or f['sprite'].removeprefix('game/')
        archivo=ROOT/'game'/ruta
        if not archivo.is_file(): raise FileNotFoundError(archivo)
        alias='hist_enemy_'+eid
        lv=niveles.get(f['region'],22)
        if eid=='dragon_falla': lv=29
        if eid=='caballero_zombi': lv=17
        if eid=='monstruo_marino': lv=22
        afin={'agua':'resiste'} if eid in ('anguila_farol','medusa_campana','monstruo_marino') else {}
        afin.setdefault(debilidades[f['elemento']],'debil')
        enemigos[eid]=dict(nombre=f['nombre'],zona=f['region'],job=f['job'],
            elemento=f['elemento'],arma='manolimpia',nivel=lv,jefe=f['jefe'],
            encuentro_aleatorio=False,sprite=alias,afin=afin,oro_min=2,oro_max=5,
            drops=[dict(item=botines[eid],
                probabilidad=.25,cantidad_min=1,cantidad_max=1,valor=3)])
        arte[eid]=dict(id=eid,nombre=f['nombre'],sprite=ruta,alias=alias,
            boceto=f.get('boceto'),nota_kael=f['nota_kael'],region=f['region'],
            sha256=hashlib.sha256(archivo.read_bytes()).hexdigest())
    base=json.loads((ROOT/'game/data/enemigos.json').read_text())
    sys.path.insert(0,str(ROOT/'game/python-packages'))
    from datos_enemigos import validar_catalogo
    validar_catalogo(dict(version=1,enemigos=base['enemigos']|enemigos,items=base['items']))
    salida=ROOT/'game/data/enemigos_postdemo.json'
    salida.write_text(json.dumps(dict(version=1,enemigos=enemigos,arte=arte),ensure_ascii=False,indent=2)+'\n')
    print(len(enemigos),'criaturas con sprite real para la continuación; datos anteriores conservados.')


if __name__=='__main__': incorporar()
