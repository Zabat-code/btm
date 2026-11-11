# Illustrated sequence method based on 59_secuencia_puente.rpy, NOT its geography.
# Registry values are registered image aliases supplied/reviewed by A.
init 1295 python:
    BTM_B_SHOTS = {
        2: [
            ("cg.12.01", "Destigio alcanza la cápsula junto al lago.", "Destigio reaches the capsule beside the lake."),
            ("cg.12.02", "Se arroja al Miasma con Ysolda dentro de la cápsula.", "He plunges into the Miasma with Ysolda inside the capsule."),
            ("cg.12.03", "Lucyfer emerge sobre el lago. El grupo sigue en tierra.", "Lucyfer rises above the lake. The group remains on solid ground.")],
        3: [
            ("cg.23.01", "Lucyfer vuelve a sumergirse en el Miasma.", "Lucyfer dives back into the Miasma."),
            ("cg.23.02", "La tierra cede bajo la presión de algo que asciende.", "The ground gives way as something rises beneath it."),
            ("cg.23.03", "Una forma colosal de Miasma y obsidiana emerge del lago.", "A colossal form of Miasma and obsidian emerges from the lake.")]
    }

    def btm_b_check_shots(phase):
        for key, es, en in BTM_B_SHOTS[phase]:
            alias = store.btm_b_assets.get(key)
            if alias and not renpy.has_image(alias):
                raise Exception("B storyboard alias invalid: " + key)
            if not alias and not BTM_B_TEMPORARY_PRESENTATION:
                raise Exception("B storyboard asset missing: " + key)
            # P1 narration/existingBG fallback is NOT a finished illustrated CG.

label btm_b_transition(phase):
    if phase in final_estado["btm_b"]["transitions"]:
        return
    $ btm_b_check_shots(phase)
    $ _btm_old_illustrated = dialogo_ilustrado
    $ dialogo_ilustrado = True
    $ limpiar_reparto()
    $ _btm_shot_index = 0
    while _btm_shot_index < len(BTM_B_SHOTS[phase]):
        $ _btm_shot = BTM_B_SHOTS[phase][_btm_shot_index]
        $ renpy.scene()
        $ renpy.show(btm_b_assets.get(_btm_shot[0]) or btm_b_phase_bg(phase))
        with Dissolve(.25)
        $ renpy.say(None, _btm_shot[2] if _preferences.language == "english" else _btm_shot[1])
        $ _btm_shot_index += 1
    $ dialogo_ilustrado = _btm_old_illustrated
    $ final_estado["btm_b"]["transitions"].append(phase)
    return
