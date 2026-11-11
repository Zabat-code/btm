# Approved clergy art. Existing identities, dialogue and quest state are untouched.
# Author accepted the present finish; stylistic polish remains deferred.
init 1307 python:
    CLERO_ARTE_31 = {
        'vec_bal_toria': 'agueda',
        'vec_bal_calen': 'benito',
        'vec_lum_aneth': 'fabiola',
    }
    for _clero_pid31, _clero_archivo31 in CLERO_ARTE_31.items():
        renpy.image(_clero_pid31+'1', ConditionSwitch(
            'dev_placeholders_activados()', 'dev_placeholder_'+_clero_pid31,
            'True', 'images/sprites/clero_20261031/'+_clero_archivo31+'.png',
            predict_all=False))
