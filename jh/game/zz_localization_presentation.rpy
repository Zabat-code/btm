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
    with renpy.file('localization_es.json') as _loc_file:
        _loc_es = _loc_json.load(_loc_file)
    _loc_presenter = _loc_runtime.Presenter({'english': _loc_en, 'spanish': _loc_es})
    _loc_in_text = _loc_contextvars.ContextVar('braviestale_ui_translation', default=False)
    _loc_translated_values = {'english': set(_loc_en.values()), 'spanish': set(_loc_es.values())}

    def localize_presentation(text, protect_name=True):
        return _loc_presenter.text(text, _preferences.language or 'spanish',
            str(getattr(store, 'player_name', '')) if protect_name else '')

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
