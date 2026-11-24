# Arte retomado el 4 de octubre. Los originales se conservan.
image combate_prota_ataque = "images/sprites/combate/kael-ataque-v1.webp"
image combate_prota_defensa = "images/sprites/combate/kael-defensa-v1.webp"
image combate_prota_dano = "images/sprites/combate/kael-dano-v1.webp"
image combate_mira_ataque = "images/sprites/combate/mira-ataque-v1.webp"
image combate_mira_defensa = "images/sprites/combate/mira-defensa-v1.webp"
image combate_mira_dano = "images/sprites/combate/mira-dano-v1.webp"
image combate_dorian_ataque = "images/sprites/combate/dorian-ataque-v2.webp"
image combate_dorian_defensa = "images/sprites/combate/dorian-defensa-v2.webp"
image combate_dorian_dano = "images/sprites/combate/dorian-dano-v3.webp"
image combate_dorian = "images/sprites/combate/dorian-base-izquierda-v1.webp"
image combate_sable = "images/sprites/combate/sable-base-v1.webp"
image combate_sable_ataque = "images/sprites/combate/sable-ataque-v1.webp"
image combate_sable_defensa = "images/sprites/combate/sable-defensa-v1.webp"
image combate_sable_dano = "images/sprites/combate/sable-dano-v1.webp"
image combate_wren = "images/sprites/combate/wren-base-v1.webp"
image combate_wren_ataque = "images/sprites/combate/wren-ataque-v1.webp"
image combate_wren_defensa = "images/sprites/combate/wren-defensa-v1.webp"
image combate_wren_dano = "images/sprites/combate/wren-dano-v1.webp"
image combate_elyra = "images/sprites/combate/elyra-base-v1.webp"
image combate_elyra_ataque = "images/sprites/combate/elyra-ataque-v1.webp"
image combate_elyra_defensa = "images/sprites/combate/elyra-defensa-v1.webp"
image combate_elyra_dano = "images/sprites/combate/elyra-dano-v1.webp"
image combate_theron = "images/sprites/combate/theron-base-martillo-v2.webp"
image combate_theron_ataque = "images/sprites/combate/theron-ataque-martillo-v2.webp"
image combate_theron_defensa = "images/sprites/combate/theron-defensa-martillo-v2.webp"
image combate_theron_dano = "images/sprites/combate/theron-dano-martillo-v2.webp"

image bg_casa_karmilla_exterior = ConditionSwitch(
    "bloque == 'noche'", Transform("images/bg/bg_casa_karmilla_exterior-acuarela-noche-v1.webp", xysize=(1280,720)),
    "True", Transform("images/bg/bg_casa_karmilla_exterior-acuarela-v1.webp", xysize=(1280,720)))
image bg_casa_karmilla_interior = ConditionSwitch(
    "karmilla_tanda == 'cena'", Transform("images/bg/bg_casa_karmilla_interior-acuarela-noche-v1.webp", xysize=(1280,720)),
    "True", Transform("images/bg/bg_casa_karmilla_interior-acuarela-dia-v1.webp", xysize=(1280,720)))

image bg_ciudadela_plaza = ConditionSwitch(
    "bloque == 'noche'", Transform("images/bg/bg_ciudadela_plaza-sin-banderas-noche-v1.webp", xysize=(1280,720)),
    "True", Transform("images/bg/bg_ciudadela_plaza-sin-banderas-dia-v1.webp", xysize=(1280,720)))
image bg_botica = ConditionSwitch(
    "bloque == 'noche'", Transform("images/bg/bg_botica-sin-banderas-noche-v1.webp", xysize=(1280,720)),
    "True", Transform("images/bg/bg_botica-sin-banderas-dia-v1.webp", xysize=(1280,720)))

init python:
    def orientar_rival_combate(combatiente):
        return Transform(xzoom=-1 if getattr(combatiente, "ai_profile", None) == "sable_coliseo" else 1)

    def sprite_pose_combate(combatiente):
        pose = getattr(combatiente, "pose_arte", None)
        if not pose and combatiente.defendiendo:
            pose = "defensa"
        if pose and not combatiente.es_enemigo:
            candidato = "combate_" + combatiente.pid + "_" + pose
            if renpy.has_image(candidato):
                return candidato
        return combatiente.img

    def limpiar_poses_combate(batalla):
        for combatiente in batalla.heroes:
            combatiente.pose_arte = None
