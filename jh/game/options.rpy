define config.name = "Braviestale"
define config.version = "0.1"
define build.name = "Braviestale"

# Imagen mínima usada por Ren'Py durante la comprobación inicial del renderer.
# Sin esta definición, config.gl_test_image apunta a un nombre inexistente.
image white = Solid("#ffffff")

define config.exit_transition = dissolve

define config.has_sound = True
define config.has_music = True
define config.has_voice = True

default preferences.text_cps = 0
default preferences.afm_enable = True
default preferences.afm_time = 15

init python:
    config.keymap['rollback'] = ['K_PAGEUP', 'K_PAGEDOWN', 'repeat_K_PAGEUP', 'repeat_K_PAGEDOWN', 'K_AC_BACK']
    config.keymap['screenshot'] = ['K_F12', 'alt_K_F12']
    config.keymap['toggle_fullscreen'] = ['K_F11', 'alt_K_F12', 'meta_shift_K_f']
    config.keymap['game_menu'] = ['K_ESCAPE', 'K_MENU', 'meta_shift_K_p']
    config.keymap['hide_windows'] = ['K_h', 'meta_shift_K_h']
    config.keymap['self_voicing'] = ['K_v', 'alt_K_v']
    config.keymap['clipboard_voicing'] = ['K_c', 'alt_K_c']
    config.keymap['debug_enable'] = ['shift_K_d', 'alt_K_d']
    config.keymap['inspector'] = ['ctrl_K_i', 'meta_shift_K_i']
    config.keymap['developer'] = ['ctrl_K_d', 'shift_K_d', 'alt_K_d', 'meta_shift_K_q']
    config.keymap['progress_screen'] = ['alt_K_p', 'ctrl_K_p']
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
