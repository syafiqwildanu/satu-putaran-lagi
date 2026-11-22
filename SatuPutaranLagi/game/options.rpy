## Konfigurasi Proyek "Satu Putaran Lagi"

define config.name = _("Satu Putaran Lagi")
define gui.show_name = True
define config.version = "1.0"

define gui.about = _p("""
{b}Satu Putaran Lagi{/b}
Visual Novel Edukasi Interaktif tentang Bahaya Judi Online

Projek Multimedia — Universitas Sriwijaya (2026)

{b}Kredit Aset:{/b}
• Karakter Raka & Bima: Male Sprite by Sutemo (itch.io)
• Karakter Sari, Ibu, & Dinda: Ilustrasi 2D Anime Custom
• Latar Belakang (Backgrounds): Uncle Mugen / mugenjohncel
• Efek Suara (SFX): Kenney Interface Sounds (CC0) & Efek Tambahan
• Musik Latar (BGM): OpenGameArt.org (CC0 Public Domain)

Dibuat menggunakan Ren'Py [renpy.version_only].
""")

define build.name = "SatuPutaranLagi"
define config.save_directory = "SatuPutaranLagi-Unsri-1"

define config.has_sound = True
define config.has_music = True
define config.has_voice = False

define config.sample_sound = "audio/sfx/sfx_notif.wav"
define config.main_menu_music = "audio/bgm/bgm_santai.ogg"

define config.enter_transition = dissolve
define config.exit_transition = dissolve
define config.intra_transition = dissolve
define config.after_load_transition = dissolve
define config.end_game_transition = dissolve

define config.window = "auto"
define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)

default preferences.text_cps = 42
default preferences.afm_time = 15

define config.window_icon = "gui/window_icon.png"

init python:
    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
    build.documentation('*.html')
    build.documentation('*.txt')
