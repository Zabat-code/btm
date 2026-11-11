# Arte provisional adicional del lote A/B y prueba de Aldara.
# Solo registra sprites para IDs ya presentes en la fuente de datos; no cambia historia.
init 1309 python:
    VECINOS_ARTE_20261102 = {
        'vec_rov_naro': 'vec_rov_naro.png', 'vec_rov_orbel': 'vec_rov_orbel.png',
        'vec_rov_resta': 'vec_rov_resta.png', 'vec_rov_taris': 'vec_rov_taris.png',
        'vec_rov_vena': 'vec_rov_vena.png', 'vec_slv_arel': 'vec_slv_arel.png',
        'vec_slv_calenia': 'vec_slv_calenia.png', 'vec_slv_eleni': 'vec_slv_eleni.png',
        'vec_slv_hara': 'vec_slv_hara.png', 'vec_slv_isera': 'vec_slv_isera.png',
        'vec_slv_narea': 'vec_slv_narea.png', 'vec_slv_nurelien': 'vec_slv_nurelien.png',
        'vec_slv_parel': 'vec_slv_parel.png', 'vec_slv_virel': 'vec_slv_virel.png',
        'nela_wyndmere': 'nela_wyndmere.png', 'vec_wyn_amel': 'vec_wyn_amel.png',
        'vec_wyn_cira': 'vec_wyn_cira.png', 'vec_wyn_feroa': 'vec_wyn_feroa.png',
        'vec_wyn_lenae': 'vec_wyn_lenae.png', 'vec_wyn_mera': 'vec_wyn_mera.png',
        'vec_wyn_nurel': 'vec_wyn_nurel.png', 'vec_wyn_orenna': 'vec_wyn_orenna.png',
        'vec_wyn_saira': 'vec_wyn_saira.png', 'vec_wyn_tala': 'vec_wyn_tala.png',
        'vec_wyn_vesan': 'vec_wyn_vesan.png',
        'vec_rov_nolen': 'vec_rov_nolen.png', 'vec_rov_orla': 'vec_rov_orla.png',
        'vec_rov_sira': 'vec_rov_sira.png', 'vec_rov_telio': 'vec_rov_telio.png',
        'vec_rov_yara': 'vec_rov_yara.png', 'vec_slv_aerel': 'vec_slv_aerel.png',
        'vec_slv_caeren': 'vec_slv_caeren.png', 'vec_slv_doren': 'vec_slv_doren.png',
        'vec_slv_fenel': 'vec_slv_fenel.png', 'vec_slv_irel': 'vec_slv_irel.png',
        'vec_slv_laeris': 'vec_slv_laeris.png', 'vec_slv_nesel': 'vec_slv_nesel.png',
        'vec_slv_olea': 'vec_slv_olea.png', 'vec_slv_tinia': 'vec_slv_tinia.png',
        'soren_wyndmere': 'soren_wyndmere.png', 'vec_wyn_avel': 'vec_wyn_avel.png',
        'vec_wyn_eda': 'vec_wyn_eda.png', 'vec_wyn_halen': 'vec_wyn_halen.png',
        'vec_wyn_lera': 'vec_wyn_lera.png', 'vec_wyn_nor': 'vec_wyn_nor.png',
        'vec_wyn_ona': 'vec_wyn_ona.png', 'vec_wyn_ravel': 'vec_wyn_ravel.png',
        'vec_wyn_sorel': 'vec_wyn_sorel.png', 'vec_wyn_velaine': 'vec_wyn_velaine.png',
        'vec_rov_meva': 'vec_rov_meva.png',
        'vec_rov_haden': 'vec_rov_haden.png',  # Teobaldo, contador de suministros en la posada.
        'vec_rov_len': 'vec_rov_len.png'  # Sancho, distribuidor en la botica; arte aprobado.
    }
    for _vpid_new, _vfile_new in VECINOS_ARTE_20261102.items():
        renpy.image(_vpid_new + "1", ConditionSwitch(
            "dev_placeholders_activados()", "dev_placeholder_" + _vpid_new,
            "True", "images/sprites/vecinos_20261031/" + _vfile_new, predict_all=False))
