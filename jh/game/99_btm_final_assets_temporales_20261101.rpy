# A20 P1 temporary presentation: no generated BG/CG, no final art approval.
# Urza/Lucyfer and all originals retained.
init 1299 python:
    BTM_B_TEMPORARY_PRESENTATION = True
    _btm_temp_coloso_path = "images/enemigos/cierre_temporal_20261101/coloso-recorte-temporal.webp"
    if not renpy.loadable(_btm_temp_coloso_path):
        raise Exception("A20 temporary colossus sprite missing")
    renpy.image("btm_b_coloso_temporal", _btm_temp_coloso_path)
    BTM_B_REGISTERED_ASSETS.update({
        "bg.2": "bg_combate_cueva", "bg.3": "bg_combate_cueva",
        "coloso.idle": "btm_b_coloso_temporal",
        "lucyfer.idle": "campana_lucifer", "humano.idle": "campana_destigio",
    })
    _btm_temp_tamano_anterior = tamano_enemigo_combate
    def tamano_enemigo_combate(actor, battle):
        if getattr(actor, "btm_final_phase", None) == 3:
            return 600, 425
        return _btm_temp_tamano_anterior(actor, battle)
