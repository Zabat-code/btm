from pathlib import Path
import shutil
ROOT=Path(__file__).resolve().parents[2]
SOURCE=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo-auditoria-v017/proyecto')
QA=Path('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/demo-auditoria-v017/qa-hospital')
GAME=QA/'game'
GAME.mkdir(parents=True,exist_ok=True)
(QA/'fallo.txt').unlink(missing_ok=True)
for p in (SOURCE/'game').glob('*.rpy'):shutil.copy2(p,GAME/p.name)
for n in ('images','audio','gui','data','python-packages','tl'):
    p=GAME/n
    if not p.exists():p.symlink_to(SOURCE/'game'/n,target_is_directory=True)
old=(ROOT/'game/99_qa_asalto.rpy').read_text()
begin=old.index('    def qa_asalto_auto():')
end=old.index('screen qa_asalto_espera():')
auto='init 999 python:\n'+old[begin:end]
auto=auto.replace('("asalto_equipo","asalto_nodo","battle_target","battle_menu","choice","say")','("asalto_equipo","asalto_nodo","battle_target","battle_menu","choice","say","centered")')
auto=auto.replace('if nombre == "say":','if nombre in ("say", "centered"):')
(GAME/'99_qa_demo.rpy').write_text(auto+'''
init 999 python:
    from pathlib import Path as QAPath
    import json as QAJson
    import os as QAOs
    config.developer = True
    config.overlay_screens.append("qa_asalto_auto_screen")
    config.label_overrides["start"] = "demo_qa_inicio"
    config.label_overrides["_main_menu"] = "demo_qa_menu"
    _demo_qa_cargado = False
    _demo_qa_labels = []
    def demo_qa_label(name, abnormal):
        _demo_qa_labels.append(name)
        if name in ("_after_load","after_load","demo_cierre_guardado"):
            print("QA LABEL",name,flush=True)
    config.label_callback = demo_qa_label
    def demo_qa_error(*args):
        detalle = "".join(args[0].format()) if args and hasattr(args[0],"format") else str(args)
        QAPath(config.basedir,"fallo.txt").write_text(detalle)
        QAOs._exit(1)
    config.exception_handler = demo_qa_error
    def demo_qa_final():
        global _demo_qa_cargado
        assert demo_limite_ciudadela and asalto["fase"] == "terminado"
        assert flags["demo_destigio_resuelto"] and flags["ysolda_secuestrada"]
        assert "campana_loop" not in _demo_qa_labels
        if QAOs.environ.get("BTM_DEMO_QA_LOADED") != qa_asalto_variante:
            assert "demo_despertar_refugiados" in _demo_qa_labels
            textos="\\n".join(str(getattr(h,"what","")) for h in _history_list)
            esperado="Quieto. Vas a abrirte" if qa_asalto_variante == "luz" else "Soy Nerea"
            assert esperado in textos, esperado
            qa_asalto_dir.joinpath("dialogos.txt").write_text(textos)
            datos=renpy.get_save_data("demo-end")
            print("QA SAVE",[(k,v.get("fase")) for k,v in datos.items() if k.endswith("asalto")],flush=True)
            QAOs.environ["BTM_DEMO_QA_LOADED"]=qa_asalto_variante
            renpy.load("demo-end")
        else:
            assert "demo_cierre_guardado" in _demo_qa_labels
            qa_asalto_dir.joinpath("resultado.json").write_text(QAJson.dumps({"estado":"PASS","variante":qa_asalto_variante,"dia30":True,"hospital":True,"cargar_final":True,"campana_excluida":True,"combates_abreviados":True},indent=2))
            renpy.quit()
    renpy.full_restart = demo_qa_final

label demo_qa_menu:
    return

label demo_qa_inicio:
    python:
        config.history_length=2000
        qa_asalto_variante=renpy.os.environ.get("ASALTO_QA_VARIANTE","luz")
        qa_asalto_dir=QAPath('/home/gerardo/Desktop/btm/jh/docs/auditoria_producto_20261013/qa')/qa_asalto_variante
        qa_asalto_dir.mkdir(parents=True,exist_ok=True)
        nivel=14
        player_name="Kael"
        player_don=qa_asalto_variante
        arma_elegida="corte"
        current_node="avenida_principal"
        party_activa[:]=["mira","dorian"]
        party_reserva[:]=list(ARQUETIPOS)
        caidos.clear();recursos_party.clear()
        for pid in ARQUETIPOS:flags[pid+"_reclutado"]=True
        flags["dorian_recuperado"]=True
        flags["demo_destigio_resuelto"]=False
        flags["asalto_ciudadela_iniciado"]=False
        dia_ciudadela=29
    call evento_dia_ciudadela
    $ assert not flags.get("asalto_ciudadela_pendiente")
    $ dia_ciudadela=30
    call evento_dia_ciudadela
    $ assert flags["asalto_ciudadela_pendiente"]
    $ gameshark_one_hit=True
    $ gameshark_god_mode=True
    show screen qa_asalto_auto_screen
    jump ciudadela_loop
''')
print(QA)
