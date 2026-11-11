# Executable technical FX, not approved character animation or final art.
init 1290 python:
    from btm_final_fx_b import frame as btm_b_frame, DURATIONS as BTM_B_FX_DURATIONS

    class BtmBProceduralFX(renpy.Displayable):
        def __init__(self, action, stage, origin, targets, hands=1, loop=False, **kwargs):
            super(BtmBProceduralFX, self).__init__(**kwargs)
            self.action, self.stage, self.loop = action, stage, loop
            self.origin, self.targets, self.hands = origin, targets, hands
        def render(self, width, height, st, at):
            rv = renpy.Render(config.screen_width, config.screen_height)
            canvas = rv.canvas()
            draw_time = st % .65 if self.loop else st
            for shape in btm_b_frame(self.action, self.stage, self.origin, self.targets, draw_time, self.hands):
                if shape["kind"] == "line":
                    canvas.line(shape["color"], shape["start"], shape["end"], shape["width"])
                elif shape["kind"] == "circle":
                    canvas.circle(shape["color"], shape["center"], shape["radius"])
            if self.loop or st < BTM_B_FX_DURATIONS.get(self.stage, 0):
                renpy.redraw(self, 1.0 / 30.0)
            return rv

    def btm_b_actor_origin(actor):
        battle = store.combate_actual
        i = battle.enemies.index(actor)
        _image, w, h = perfil_enemigo_combate(i, battle)
        # Normalized hand pivot inside the live rendered/cropped actor rectangle.
        # Pivot is technical/revisable; A aligns actual hand art during native QA.
        x = posicion_enemigo_combate(i, battle)
        foot = 510 if asalto_protegido(actor) else 540
        return (int(x + .12 * w), int(foot - .55 * h))

    def btm_b_target_point(pid):
        battle = store.combate_actual
        for i, hero in enumerate(battle.heroes):
            if hero.pid == pid:
                # Same live hero slot as battle_hud; fixed baseline is from 09, not desktop.
                return (int(posicion_heroe_combate(i, battle)), 540 - 170)
        return None

    def btm_b_clear_fx():
        renpy.hide_screen("btm_b_transient_fx")
        renpy.hide_screen("btm_b_charge_hint")

    def btm_b_present(actor, result):
        renpy.hide_screen("btm_b_transient_fx")
        btm_b_set_pose(actor, btm_b_pose_key(result))
        targets = [btm_b_target_point(pid) for pid in result.get("targets", [])]
        targets = [p for p in targets if p is not None]
        duration = BTM_B_FX_DURATIONS.get(result["stage"], 0)
        if duration:
            renpy.show_screen("btm_b_transient_fx", effect=BtmBProceduralFX(result["action"], result["stage"], btm_b_actor_origin(actor), targets, result["hands"]), duration=duration)
        renpy.show_screen("btm_b_charge_hint", battle=store.combate_actual)

    def btm_b_charge_markers(battle):
        if battle is not store.combate_actual or battle.fase != "fight":
            return []
        return [(btm_b_actor_origin(e), e.btm_final_data["charge"].get("hands", 1))
                for e in battle.enemies if e.vivo and getattr(e, "btm_final_data", None)
                and e.btm_final_data.get("charge")]

screen btm_b_transient_fx(effect, duration):
    zorder 75
    add effect
    timer duration action Hide("btm_b_transient_fx")

screen btm_b_charge_hint(battle):
    zorder 74
    for point, hands in btm_b_charge_markers(battle):
        add BtmBProceduralFX("unholy", "charge", point, [], hands, loop=True)
