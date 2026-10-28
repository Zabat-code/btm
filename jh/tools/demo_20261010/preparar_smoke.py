from pathlib import Path
import json, pickle, zlib, sys, shutil, re

QA=Path('/tmp/braviestale-demo014-archivo')
manifest=json.loads(Path('/home/gerardo/Desktop/Braviestale-demo-20261010/manifiesto-recursos.json').read_text())
if '--source' in sys.argv:
    QA=Path('/tmp/braviestale-demo014-inicio')
    (QA/'game').mkdir(parents=True,exist_ok=True)
    src=Path('/home/gerardo/Desktop/Braviestale-demo-20261010/proyecto/game')
    for p in src.glob('*.rpy'):shutil.copy2(p,QA/'game'/p.name)
    for n in ('images','audio','gui','data','python-packages','tl'):
        p=QA/'game'/n
        if not p.exists():p.symlink_to(src/n,target_is_directory=True)
else:
    rpa=QA/'game/jh.rpa'
    with rpa.open('rb') as f:
        header=f.readline().split()
        offset=int(header[1],16); key=int(header[2],16)
        f.seek(offset)
        index=pickle.loads(zlib.decompress(f.read()))
    assert all(a['archivo'] in index for a in manifest['assets'])
    for name in index:
        assert not any(t in name for t in ('99_qa','99_gameshark','dev_placeholders','design_refs','keystore','game/saves'))
    assert '00_demo_edicion.rpyc' in index
    assert '59_secuencia_puente.rpyc' in index
    assert '59_combos_freemium.rpyc' in index
    assert '61_continuacion.rpyc' not in index
    Path('/home/gerardo/Desktop/btm/jh/docs/demo_20261010/qa/archivo.json').write_text(json.dumps({'estado':'PASS','archivos_rpa':len(index),'recursos_verificados':len(manifest['assets']),'herramientas_autor_excluidas':True},indent=2))
for name in ('resultado.json','fallo.txt'):
    (QA/name).unlink(missing_ok=True)
original_aliases=sorted(set(re.findall(r'^image (\w+1)\s*=', '\n'.join(p.read_text() for p in Path(manifest['source'],'game').glob('*.rpy')),re.M)))
(QA/'game/99_smoke.rpy').write_text('''
init 1001 python:
    from pathlib import Path as SmokePath
    import json as SmokeJson
    import os as SmokeOs
    config.label_overrides["_main_menu"] = "smoke_menu"
    def smoke_error(*args):
        SmokePath(config.basedir,"fallo.txt").write_text("".join(args[0].format()))
        SmokeOs._exit(1)
    config.exception_handler=smoke_error
    def smoke_auto():
        if renpy.get_screen("elegir_nombre"):
            renpy.end_interaction("Kael")
        elif renpy.get_screen("say"):
            renpy.end_interaction(True)
        elif renpy.get_screen("nodo_screen"):
            renpy.screenshot(config.basedir+"/nodo.png")
            SmokePath(config.basedir,"resultado.json").write_text(SmokeJson.dumps({"estado":"PASS","inicio_real":True,"nodo_forja":current_node,"npcs_comprobados":smoke_npcs,"solo_archivo_rpa":SmokePath(config.basedir,"game/jh.rpa").is_file()},indent=2))
            renpy.quit()

screen smoke_auto_screen():
    timer 1.0 repeat True action Function(smoke_auto)

label smoke_menu:
    python:
        smoke_npcs=sorted(set(NODOS_POR_NPC)|{p for n in NODOS.values() for p in n.get("npcs",[])})
        smoke_faltantes=[npc for npc in smoke_npcs if npc+"1" in smoke_aliases_originales and not renpy.has_image(npc+"1")]
        assert not smoke_faltantes, "Aliases perdidos: "+", ".join(smoke_faltantes)
    show screen main_menu
    $ renpy.pause(1.0,hard=True)
    $ renpy.screenshot(config.basedir+"/menu.png")
    hide screen main_menu
    show screen smoke_auto_screen
    jump start
''')
with (QA/'game/99_smoke.rpy').open('a') as f:
    f.write('\ninit 1000 python:\n    smoke_aliases_originales = '+repr(original_aliases)+'\n')
print(QA)
