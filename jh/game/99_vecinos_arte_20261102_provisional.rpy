# Arte provisional adicional del lote A/B y prueba de Aldara.
# Solo registra sprites para IDs ya presentes en la fuente de datos; no cambia historia.
init 1309 python:
    VECINOS_ARTE_20261102 = {
        'vec_rov_naro': 'vec_rov_naro.webp', 'vec_rov_orbel': 'vec_rov_orbel.webp',
        'vec_rov_resta': 'vec_rov_resta.webp', 'vec_rov_taris': 'vec_rov_taris.webp',
        'vec_rov_vena': 'vec_rov_vena.webp', 'vec_slv_arel': 'vec_slv_arel.webp',
        'vec_slv_calenia': 'vec_slv_calenia.webp', 'vec_slv_eleni': 'vec_slv_eleni.webp',
        'vec_slv_hara': 'vec_slv_hara.webp', 'vec_slv_isera': 'vec_slv_isera.webp',
        'vec_slv_narea': 'vec_slv_narea.webp', 'vec_slv_nurelien': 'vec_slv_nurelien.webp',
        'vec_slv_parel': 'vec_slv_parel.webp', 'vec_slv_virel': 'vec_slv_virel.webp',
        'nela_wyndmere': 'nela_wyndmere.webp', 'vec_wyn_amel': 'vec_wyn_amel.webp',
        'vec_wyn_cira': 'vec_wyn_cira.webp', 'vec_wyn_feroa': 'vec_wyn_feroa.webp',
        'vec_wyn_lenae': 'vec_wyn_lenae.webp', 'vec_wyn_mera': 'vec_wyn_mera.webp',
        'vec_wyn_nurel': 'vec_wyn_nurel.webp', 'vec_wyn_orenna': 'vec_wyn_orenna.webp',
        'vec_wyn_saira': 'vec_wyn_saira.webp', 'vec_wyn_tala': 'vec_wyn_tala.webp',
        'vec_wyn_vesan': 'vec_wyn_vesan.webp',
        'vec_rov_nolen': 'vec_rov_nolen.webp', 'vec_rov_orla': 'vec_rov_orla.webp',
        'vec_rov_sira': 'vec_rov_sira.webp', 'vec_rov_telio': 'vec_rov_telio.webp',
        'vec_rov_yara': 'vec_rov_yara.webp', 'vec_slv_aerel': 'vec_slv_aerel.webp',
        'vec_slv_caeren': 'vec_slv_caeren.webp', 'vec_slv_doren': 'vec_slv_doren.webp',
        'vec_slv_fenel': 'vec_slv_fenel.webp', 'vec_slv_irel': 'vec_slv_irel.webp',
        'vec_slv_laeris': 'vec_slv_laeris.webp', 'vec_slv_nesel': 'vec_slv_nesel.webp',
        'vec_slv_olea': 'vec_slv_olea.webp', 'vec_slv_tinia': 'vec_slv_tinia.webp',
        'soren_wyndmere': 'soren_wyndmere.webp', 'vec_wyn_avel': 'vec_wyn_avel.webp',
        'vec_wyn_eda': 'vec_wyn_eda.webp', 'vec_wyn_halen': 'vec_wyn_halen.webp',
        'vec_wyn_lera': 'vec_wyn_lera.webp', 'vec_wyn_nor': 'vec_wyn_nor.webp',
        'vec_wyn_ona': 'vec_wyn_ona.webp', 'vec_wyn_ravel': 'vec_wyn_ravel.webp',
        'vec_wyn_sorel': 'vec_wyn_sorel.webp', 'vec_wyn_velaine': 'vec_wyn_velaine.webp',
        'vec_rov_meva': 'vec_rov_meva.webp',
        'vec_rov_haden': 'vec_rov_haden.webp',  # Teobaldo, contador de suministros en la posada.
        # Sancho (distribuidor de la botica) no entra aquí: el retrato que tenía
        # asignado se reasignó a Grogf, el enano de la mina. Conserva el marcador
        # provisional que registra 68_historias_ciudades (init 850).
    }
    for _vpid_new, _vfile_new in VECINOS_ARTE_20261102.items():
        renpy.image(_vpid_new + "1", ConditionSwitch(
            "dev_placeholders_activados()", "dev_placeholder_" + _vpid_new,
            "True", "images/sprites/vecinos_20261031/" + _vfile_new, predict_all=False))
