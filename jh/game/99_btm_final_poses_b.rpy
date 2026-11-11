# Optional real keypose/Animation playback. Missing poses are recorded, NOT approved.
default btm_b_missing_poses = []

init 1298 python:
    from btm_final_bridge_b import pose_key as btm_b_pose_key
    BTM_B_REGISTERED_ASSETS = {}

    def btm_b_register_animation(key, frames):
        # Call from A's init1299 block. Image registrations must survive cold starts.
        if not renpy.is_init_phase():
            raise RuntimeError('Animation registration is init-only: ' + key)
        if len(frames) < 2:
            raise ValueError("Animation requires actual keyframes, not a shifted still: " + key)
        args = []
        for path, seconds in frames:
            if seconds <= 0 or not renpy.loadable(path):
                raise Exception("B animation frame missing/invalid: " + path)
            args.extend((path, seconds))
        alias = "btm_b_" + key.replace(".", "_")
        renpy.image(alias, Animation(*args))
        BTM_B_REGISTERED_ASSETS[key] = alias
        return alias

    def btm_b_set_pose(actor, key):
        if not hasattr(actor, "btm_base_img"):
            actor.btm_base_img = actor.img
        alias = store.btm_b_assets.get(key)
        if alias and renpy.has_image(alias):
            actor.img = alias
            return True
        if key not in store.btm_b_missing_poses:
            store.btm_b_missing_poses.append(key)
        return False

    def btm_b_idle_pose(actor):
        if not getattr(actor, "btm_final_phase", None):
            return
        actor.img = getattr(actor, "btm_base_img", actor.img)
        data = getattr(actor, "btm_final_data", None) or {}
        if data.get("charge"):
            btm_b_set_pose(actor, "coloso.unholy_dos_manos" if actor.btm_final_phase == 3 else "lucyfer.unholy_carga")
        elif actor.btm_final_phase == 1:
            fraction = float(actor.hp) / max(1, actor.hp_max)
            if fraction <= .30:
                btm_b_set_pose(actor, "humano.grietas")
            elif fraction <= .65 or data.get("proceso_energia", 0) >= 3:
                btm_b_set_pose(actor, "humano.venas")
        elif actor.btm_final_phase == 2:
            btm_b_set_pose(actor, "lucyfer.idle")

    _btm_b_previous_clean_poses = limpiar_poses_combate
    def limpiar_poses_combate(batalla):
        result = _btm_b_previous_clean_poses(batalla)
        for actor in batalla.enemies:
            btm_b_idle_pose(actor)
        return result

    _btm_b_previous_receive = Combatiente.recibir_dano
    def btm_b_receive(self, dano, atacante=None):
        before = self.hp
        result = _btm_b_previous_receive(self, dano, atacante)
        if getattr(self, "btm_final_phase", None) and self.hp < before:
            key = {1:"humano.dano", 2:"lucyfer.dano", 3:"coloso.dano"}[self.btm_final_phase]
            btm_b_set_pose(self, key)
        return result
    Combatiente.recibir_dano = btm_b_receive
