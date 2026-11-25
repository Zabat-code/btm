define config.name = "Braviestale"
define config.version = "1.8.5"
define build.name = "Braviestale"

# Distribución autocontenida para testers: solo motor y recursos del juego.
init python:
    build.directory_name = "Braviestale-demo-1.8.5"
    build.executable_name = "Braviestale"
    build.include_old_themes = False
    build.package("pc", "zip", "windows linux renpy all", "Windows/Linux")
    build.package("linux", "tar.bz2", "linux renpy all", "Linux")
    build.package("mac", "app-zip", "mac renpy all", "macOS")
    build.package("win", "zip", "windows renpy all", "Windows")
    build.package("market", "bare-zip", "windows linux mac renpy all", "All Desktop")
    build.package("web", "zip", "web renpy all", "Web")
    build.package("android", "directory", "android renpy all", description="Android")
    build.archive("jh", "all")
    for patron in ("game/*_qa_*.rpyc", "game/97_regresion_aldea.rpyc", "game/98_battle_lab.rpyc", "game/98_dev_*.rpyc", "game/99_dev_*.rpyc", "game/99_gameshark.rpyc", "game/99_qa_*.rpyc", "game/99_revision_recorrido.rpyc", "game/99_continuidad*.rpyc",
                   "game/00_dev_flags.rpyc", "game/98_*.rpyc", "game/99_examen_aldric.rpyc", "game/99_bestiario.rpyc",
                   "game/saves/**", "game/cache/**", "game/docs_audio/**", "game/tools/**", "game/docs/**",
                   "**.md", "**.xlsx", "**.xls", "**.doc", "**.docx", "**.pdf", "**.txt", "**.psd", "**.blend", "**.kra", "**.xcf",
                   "game/images/design_refs/**", "game/images/dev_placeholders/**", "game/images/bestiario/bocetos*/**", "game/images/**/wip/**", "game/images/**/ref/**",
                   "**.bak*", "**.rpy", "**.rpy.bak*", "**/.git/**", "**/.vscode/**", "**/__pycache__/**"):
        build.classify(patron, None)
    # Las traducciones de los scripts QA también deben quedar fuera del build.
    for patron in ("game/tl/**/*_qa_*.rpyc", "game/tl/**/97_regresion_aldea.rpyc",
                   "game/tl/**/98_battle_lab.rpyc", "game/tl/**/98_dev_*.rpyc",
                   "game/tl/**/99_dev_*.rpyc", "game/tl/**/99_gameshark.rpyc",
                   "game/tl/**/99_qa_*.rpyc", "game/tl/**/99_revision_recorrido.rpyc",
                   "game/tl/**/99_continuidad*.rpyc", "game/tl/**/00_dev_flags.rpyc",
                   "game/tl/**/98_*.rpyc", "game/tl/**/99_examen_aldric.rpyc",
                   "game/tl/**/99_bestiario.rpyc"):
        build.classify(patron, None)
    build.classify("game/python-packages/**.py", "jh")
    build.classify("game/localization_runtime.py", "jh")
    for extension in ("rpyc", "png", "jpg", "jpeg", "webp", "ogg", "opus", "mp3", "wav", "ttf", "otf", "json"):
        build.classify("game/**." + extension, "jh")
    build.classify("game/", "all")
    build.classify("game/**/", "all")
    build.classify("**", None)

# Imagen mínima usada por Ren'Py durante la comprobación inicial del renderer.
# Sin esta definición, config.gl_test_image apunta a un nombre inexistente.
image white = Solid("#ffffff")

define config.exit_transition = dissolve

define config.has_sound = True
define config.has_music = True
define config.has_voice = True

default preferences.text_cps = 0
default preferences.afm_enable = False
default preferences.afm_time = 15

init python:
    config.keymap['rollback'] = ['K_PAGEUP', 'K_PAGEDOWN', 'repeat_K_PAGEUP', 'repeat_K_PAGEDOWN', 'K_AC_BACK']
    config.keymap['screenshot'] = ['K_F12', 'alt_K_F12']
    config.keymap['toggle_fullscreen'] = ['K_F11', 'alt_K_F12', 'meta_shift_K_f']
    config.keymap['game_menu'] = ['K_ESCAPE', 'K_MENU', 'meta_shift_K_p']
    config.keymap['hide_windows'] = ['K_h', 'meta_shift_K_h']
    config.keymap['self_voicing'] = ['K_v', 'alt_K_v']
    config.keymap['clipboard_voicing'] = ['K_c', 'alt_K_c']
    config.keymap['debug_enable'] = []
    config.keymap['inspector'] = []
    config.keymap['developer'] = []
    config.keymap['progress_screen'] = []
    config.keymap['accessibility'] = ['K_a', 'alt_K_a']
    config.keymap['reload_game'] = ['K_F5', 'meta_shift_K_F5', 'alt_K_F5']

    config.layers = ['master', 'transient', 'screens', 'overlay']
    config.menu_clear_layers = ['screens']
    config.gl_test_image = "white"

    config.default_music_volume = 0.5
    config.default_sfx_volume = 0.5
    config.default_voice_volume = 0.5

    config.window_title = "Braviestale"
    config.screen_width = 1280
    config.screen_height = 720

# Mensajes estándar del motor (confirmaciones, accesibilidad y guardado).
default preferences.language = None
define config.default_language = "spanish"
