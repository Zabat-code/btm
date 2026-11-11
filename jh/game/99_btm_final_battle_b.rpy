# Proposed only. Copy into game/ together with python-packages after A review.
# Ren'Py adds game/python-packages to imports; no __file__/sys.path mutation.
default btm_b_assets = {**{"bg.2": None, "bg.3": None, "coloso.idle": None}, **BTM_B_REGISTERED_ASSETS}
default btm_b_balance = {}
default btm_b_last_result = None

init 1300 python:
    from renpy.revertable import RevertableDict, RevertableList
    import builtins as _btm_builtin_types
    def btm_b_revertable(value):
        # Store dict/list may denote Ren'Py types, not external module builtins.
        if isinstance(value, (_btm_builtin_types.dict, RevertableDict)):
            return RevertableDict((k, btm_b_revertable(v)) for k, v in value.items())
        if isinstance(value, (_btm_builtin_types.list, RevertableList)):
            return RevertableList(btm_b_revertable(v) for v in value)
        return value

    from btm_final_policy import BattlePorts
    from btm_final_bridge_b import attach as _btm_b_attach_policy, dispatch as btm_b_dispatch
    from btm_final_bridge_b import after_load as btm_b_restore, cancel_actor as btm_b_cancel
    from btm_final_bridge_b import make_enemy as _btm_b_make_enemy_policy, result_text as btm_b_text
    from btm_final_bridge_b import carry_action_state as _btm_b_carry_policy
    from fase10_ysolda_rutas import route_status as btm_b_route, migrate_final as btm_b_migrate
    from fase10_ysolda_rutas import complete_phase as btm_b_commit, new_attempt as btm_b_next

    # Integration boundaries must return rollback-aware data even before first AI action.
    def btm_b_attach(actor, phase, config=None):
        result = _btm_b_attach_policy(actor, phase, config)
        actor.btm_final_data = btm_b_revertable(actor.btm_final_data)
        return result
    def btm_b_make_enemy(factory, phase, late, assets, config=None):
        actor = _btm_b_make_enemy_policy(factory, phase, late, assets, config)
        actor.btm_final_data = btm_b_revertable(actor.btm_final_data)
        return actor
    def btm_b_carry(actor, previous):
        result = _btm_b_carry_policy(actor, previous)
        actor.btm_final_data = btm_b_revertable(actor.btm_final_data)
        return result

    def btm_b_ports():
        # Resolve current effective wrappers, not their 830/920 versions.
        return BattlePorts(pagar_magia_enemiga, calcular_dano, dano_magico,
                           aplicar_estado_obj, ESTADOS, magia_probabilidad_proteger)

    _btm_b_previous_ia = ejecutar_ia_enemigo
    def ejecutar_ia_enemigo(actor):
        if getattr(actor, "btm_final_phase", None) not in (1, 2, 3):
            return _btm_b_previous_ia(actor)
        result = btm_b_dispatch(actor, heroes_vivos(), btm_b_ports(), renpy.random, _btm_b_previous_ia)
        actor.btm_final_data = btm_b_revertable(actor.btm_final_data)
        actor.btm_final_result = btm_b_revertable(result)
        store.btm_b_last_result = actor.btm_final_result
        btm_b_present(actor, result)
        return btm_b_text(result, getattr(store._preferences, "language", None) == "english")

    def btm_b_after_load():
        store.btm_b_assets.update(BTM_B_REGISTERED_ASSETS)
        btm_b_clear_fx()
        battle = getattr(store, "combate_actual", None)
        if battle:
            for actor in battle.enemies:
                if getattr(actor, "ai_profile", None) in ("lucifer_campana", "destigio_final"):
                    store.final_estado = btm_b_revertable(btm_b_migrate(store.final_estado, actor))
            btm_b_restore(battle.enemies)
            for actor in battle.enemies:
                if getattr(actor, "btm_final_data", None):
                    actor.btm_final_data = btm_b_revertable(actor.btm_final_data)
            if getattr(battle, "fase", None) == "fight":
                renpy.show_screen("btm_b_charge_hint", battle=battle)
    config.after_load_callbacks.append(btm_b_after_load)

    def btm_b_phase_bg(phase):
        bg = fondo_encuentro_actual() if phase == 1 else store.btm_b_assets.get("bg.%d" % phase)
        if not bg or not renpy.has_image(bg):
            raise Exception("B asset missing: bg.%d. A must register an approved image." % phase)
        return bg

    def btm_b_end_actor(actor):
        btm_b_cancel(actor)
        # Cancellation serializes builtin containers again; re-adopt rollback data.
        if getattr(actor, "btm_final_data", None) is not None:
            actor.btm_final_data = btm_b_revertable(actor.btm_final_data)
        btm_b_clear_fx()

    def btm_b_farewell_needs_battle():
        # P0: old native return sites can resume beyond the newly inserted loop.
        # Reconcile at the shared farewell boundary, never skip pending phases.
        if store.final_estado.get("terminado") or store.flags.get("destigio_muerto"):
            return False
        before = store.final_estado
        had_btm = "btm_b" in before
        late = btm_b_route(store.dia, store.avion_estado)["late"]
        store.final_estado = btm_b_revertable(btm_b_migrate(before, late=late))
        data = store.final_estado["btm_b"]
        if btm_b_next(store.final_estado) is None:
            return False
        if not had_btm or data.get("legacy_active"):
            legacy = data.get("legacy_fase", 0)
            name = {0:"_camp_destigio1", 1:"_camp_destigio2", 2:"_camp_lucifer"}.get(legacy)
            old_actor = getattr(store, name, None) if name else None
            won_phase = 2 if legacy == 2 else 1
            # Only a proven dead old actor counts as a win; absence/alive must
            # replay the pending fight rather than fabricate a victory/reward.
            if old_actor is not None and old_actor.hp <= 0 and not old_actor.vivo:
                if btm_b_next(store.final_estado) == won_phase:
                    btm_b_commit(store.final_estado, won_phase, True)
                if getattr(old_actor, "btm_final_data", None):
                    btm_b_end_actor(old_actor)
                    data["policy_tail"] = old_actor.btm_final_data
            data["legacy_active"] = False
        return btm_b_next(store.final_estado) is not None

    _btm_b_previous_fin = fin_batalla_check
    def fin_batalla_check():
        result = _btm_b_previous_fin()
        battle = getattr(store, "combate_actual", None)
        if result and battle:
            for actor in battle.enemies:
                if getattr(actor, "btm_final_phase", None) in (1, 2, 3):
                    btm_b_end_actor(actor)
        return result

# Calls the real CTB loop and returns its Boolean contract; no mock _return.
# A replaces only the battle region of 69 after its existing entry gates.
label btm_b_run_final:
    $ _btm_route = btm_b_route(dia, avion_estado)
    $ final_estado = btm_b_revertable(btm_b_migrate(final_estado, late=_btm_route["late"]))
    if _btm_route["late"]:
        $ avion_estado["ruta_directa_ysolda"] = False
    while btm_b_next(final_estado) is not None:
        $ _btm_phase = btm_b_next(final_estado)
        if _btm_phase in (2, 3) and not final_estado["btm_b"]["late"]:
            call btm_b_transition(_btm_phase)
        $ _btm_bg = btm_b_phase_bg(_btm_phase)
        $ _btm_enemy = btm_b_make_enemy(campana_enemigo, _btm_phase, final_estado["btm_b"]["late"], btm_b_assets, btm_b_balance)
        $ btm_b_carry(_btm_enemy, final_estado["btm_b"].get("policy_tail"))
        if _btm_phase >= 2:
            $ flags["ysolda_poseida"] = True
        if _btm_phase == 2:
            "Lucyfer es inmune a la magia elemental y a los estados. Los golpes físicos y los ataques sin elemento pueden dañarlo; curar y defender siguen funcionando."
        call iniciar_batalla([_btm_enemy], _btm_bg)
        $ _btm_won = _return is True
        $ btm_b_end_actor(_btm_enemy)
        if not _btm_won:
            return False
        $ final_estado["btm_b"]["policy_tail"] = _btm_enemy.btm_final_data
        $ btm_b_commit(final_estado, _btm_phase, True)
    return True
