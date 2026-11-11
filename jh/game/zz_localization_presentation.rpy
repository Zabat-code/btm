# Presentation-only localization; technical substitutions remain engine-native.
init 999 python:
    import json as _loc_json
    import contextvars as _loc_contextvars
    import localization_runtime as _loc_runtime
    import renpy.substitutions as _loc_substitutions
    import renpy.text.text as _loc_text_module

    with renpy.file('localization_en.json') as _loc_file:
        _loc_en = _loc_json.load(_loc_file)
    if renpy.loadable('data/comercio_regional_en.json'):
        with renpy.file('data/comercio_regional_en.json') as _loc_comercio_file:
            _loc_en.update(_loc_json.load(_loc_comercio_file))
    if renpy.loadable('data/danques_en.json'):
        with renpy.file('data/danques_en.json') as _loc_danques_file:
            _loc_en.update(_loc_json.load(_loc_danques_file))
    if renpy.loadable('data/dialogos_contexto_en.json'):
        with renpy.file('data/dialogos_contexto_en.json') as _loc_dialogos_file:
            _loc_en.update(_loc_json.load(_loc_dialogos_file))
    # Protagonist name: legacy catalog/runtime strings may still contain "Kael".
    # Keep original keys for saves/translations and generate parameterized keys.
    _player_name_catalog_prefixes = (
        'Acero y Magia: Kael',
        'Combo aprendido: Acero y Magia. Kael',
        'Combo aprendido: Doble Encantamiento. Kael',
        'Combo aprendido: Lección de Acero. Kael',
        'Combo aprendido: Preparados para Todo. Kael',
        'El vigilante desata al compañero retenido. Kael',
        'Encuentran al compañero retenido. Kael',
        'Kael reconoce al detenido',
        'Kael revisa el pestillo',
        'Kael también cocina bien',
        'Kael y Sable bajan',
        'Kael: 0 PM · Elyra',
        'Kael: seis dobles',
        'La cabaña escondía una banda. Nos capturaron',
        'Mientras Elyra alarga las preguntas',
        'Preparados para Todo: Prisa durante',
        'Proteger reduce a la mitad el daño recibido',
        'Una parte del muro gira. Mira espera',
        'Don de Sombra · Enfrentar el reflejo de Kael',
        'Lección de Acero:',
        'Kael acelera sus tres próximas acciones',
        'Kael no necesita un compañero concreto',
        'Bongani quiere compensar la pérdida de los visitantes',
        'Prueba supervisada de recuperación. Solo en la segunda escolta; Kael',
        'Primero dime los ingredientes y la dosis. No pienso beberla solo porque a Kael',
        'Yo me apartaría un poco más. No de ti, Kael',
        'Kael, cuando dices que vas a echarle una mano',
        'Kael se acerca, se agacha y levanta la granada',
        'Una nube de humo deja a Kael tiznado',
        'Necesitamos a Kael y dos compañeros en condiciones',
        'Kael abre el frasco. Los otros dos se mantienen cerca',
        'Kael bebe el prototipo: recupera PM completos',
        'No exactamente. Kael, Mira',
        '¡Kael, ABAJO!',
    )
    _player_name_say_keys = set()
    _player_name_legacy_texts = {}
    for _old, _translated in list(_loc_en.items()):
        if isinstance(_old, str) and 'Kael' in _old and _old.startswith(_player_name_catalog_prefixes):
            _new_key = _old.replace('Kael', '[player_name!q]')
            _loc_en.setdefault(_new_key, str(_translated).replace('Kael', '[player_name!q]'))
            _player_name_legacy_texts[_old] = _new_key
            _player_name_say_keys.add(_new_key)
    _player_name_say_keys.update((
        '¡[player_name!q], ABAJO!',
        'No exactamente. [player_name!q], Mira... Cada uno hizo su parte. Yo ayudé en la barricada.',
        '[player_name!q] también cocina bien. En su casa lo hacía muchas veces.',
    ))
    _loc_en['Acero y Magia: [player_name!q] causa %d y Theron %d de daño neto. Un turno de ambos.'] = 'Steel and Magic: [player_name!q] deals %d and Theron %d net damage. One turn from each.'
    _loc_en['Habitación de [player_name!q]'] = "[player_name!q]'s Room"
    with renpy.file('localization_es.json') as _loc_file:
        _loc_es = _loc_json.load(_loc_file)
    _loc_presenter = _loc_runtime.Presenter({'english': _loc_en, 'spanish': _loc_es})
    _loc_in_text = _loc_contextvars.ContextVar('braviestale_ui_translation', default=False)
    _loc_translated_values = {'english': set(_loc_en.values()), 'spanish': set(_loc_es.values())}

    def localize_presentation(text, protect_name=True):
        # Historical journals already saved these literal prefixes. Rewrite only
        # their presentation, never the saved diary or unrelated names.
        if isinstance(text, str) and getattr(store, 'player_name', ''):
            text = _player_name_legacy_texts.get(text, text)
            if text.startswith('La cabaña escondía una banda. Nos capturaron mientras descansábamos. Dejaron salir a Kael con compañía y retienen a '):
                text = text.replace('Kael', '[player_name!q]', 1)
            elif text.startswith('Aprendimos Doble Encantamiento: Kael: 0 PM · Elyra:'):
                text = text.replace('Kael', '[player_name!q]', 1)
            elif 'Kael' in text and text.startswith(_player_name_catalog_prefixes):
                text = text.replace('Kael', '[player_name!q]')
        if isinstance(text, str) and _preferences.language == 'english':
            if text == 'Aprendimos Doble Encantamiento: [player_name!q]: 0 PM · Elyra: 6 PM curas / 8 PM runas · un objeto, dos usos. Consume un turno de cada participante.':
                return 'We learned Double Enchantment: [player_name!q]: 0 MP · Elyra: 6 MP heals / 8 MP runes · one item, two uses. Uses one turn per participant.'
            diary_prefix = 'La cabaña escondía una banda. Nos capturaron mientras descansábamos. Dejaron salir a [player_name!q] con compañía y retienen a '
            diary_suffix = '. Tenemos tres días, nueve franjas, desde la liberación.'
            if text.startswith(diary_prefix) and text.endswith(diary_suffix):
                hostage = text[len(diary_prefix):-len(diary_suffix)]
                return ('The cabin concealed a gang. They captured us while we rested. '
                        'They let [player_name!q] leave with company and are holding ' + hostage +
                        '. We have three days, nine time blocks, from the time we were released.')
            if 'Kael' in text and (text.startswith(('Steel', 'Combo', 'Ready', 'Double', 'The lookout', 'They find', 'While Elyra', 'A part of the wall', 'Gift of Shadow', 'We learned', 'Not exactly')) or '[player_name' not in text):
                text = text.replace('Kael', str(getattr(store, 'player_name', 'Kael') or 'Kael'))
                return text
        return _loc_presenter.text(text, _preferences.language or 'spanish',
            str(getattr(store, 'player_name', '')) if protect_name else '')

    # Say statements interpolate before Text.set_text. Localize only the
    # audited lines here, while their name placeholder is still intact.
    def _player_name_say_filter(text):
        if not isinstance(text, str):
            return text
        if 'Kael' in text and text.startswith(_player_name_catalog_prefixes):
            text = text.replace('Kael', '[player_name!q]')
        if _preferences.language == 'english' and text in _player_name_say_keys:
            return _loc_en.get(text, text)
        return text
    config.say_menu_text_filters.append(_player_name_say_filter)

    # Ren'Py also uses substitute/interpolate for assets and other technical data.
    # Scope our extra localization to Text.set_text, and honor translate=False.
    _loc_original_substitute = _loc_substitutions.substitute
    _loc_original_interpolate = _loc_substitutions.interpolate
    _loc_original_set_text = _loc_text_module.Text.set_text

    def _loc_interpolate(text, scope):
        if not _loc_in_text.get():
            return _loc_original_interpolate(text, scope)
        result = ''
        for literal, expression, conversion, formatting in _loc_substitutions.parse(text):
            result += literal
            if expression is None:
                continue
            field = '[' + expression
            if conversion is not None:
                field += '!' + conversion
            if formatting is not None:
                field += ':' + formatting
            field += ']'
            rendered = _loc_original_interpolate(field, scope)
            name = str(getattr(store, 'player_name', ''))
            gift_field = expression.split('.')[0] in ('player_don', 'elemento', 'don') or expression.startswith('store.player_don')
            already_translated = conversion and 't' in conversion and rendered in _loc_translated_values.get(_preferences.language or 'spanish', ())
            if already_translated:
                pass
            elif gift_field:
                rendered = localize_presentation(rendered, protect_name=False)
            elif 'player_name' not in expression and rendered != name:
                rendered = localize_presentation(rendered)
            result += rendered
        return result

    def _loc_substitute(text, scope=None, force=False, translate=True):
        if not _loc_in_text.get() or not translate:
            # Suppress nested localization too when callers explicitly opt out.
            token = _loc_in_text.set(False)
            try:
                return _loc_original_substitute(text, scope, force, translate)
            finally:
                _loc_in_text.reset(token)
        if isinstance(text, str) and text is getattr(store, 'player_name', None):
            token = _loc_in_text.set(False)
            try:
                return _loc_original_substitute(text, scope, force, False)
            finally:
                _loc_in_text.reset(token)
        if isinstance(text, str):
            text = localize_presentation(text)
        # The full catalog already localized the source once. A second engine
        # string lookup would turn English "Temple" into the skill "Resolve".
        return _loc_original_substitute(text, scope, force, False)

    def _loc_set_text(self, text, scope=None, substitute=False, update=True):
        token = _loc_in_text.set(substitute is not False)
        try:
            return _loc_original_set_text(self, text, scope, substitute, update)
        finally:
            _loc_in_text.reset(token)

    _loc_substitutions.interpolate = _loc_interpolate
    _loc_substitutions.substitute = _loc_substitute
    _loc_text_module.Text.set_text = _loc_set_text
