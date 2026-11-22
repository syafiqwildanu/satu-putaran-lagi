## script.rpy — Titik masuk game, Content Warning, dan alur utama

label start:
    $ hud_visible = False
    stop music fadeout 0.5
    scene bg hitam with dissolve

    centered "{size=+8}{color=#f5a623}{b}PERINGATAN KONTEN{/b}{/color}{/size}\n\nGame ini adalah karya fiksi edukatif tentang bahaya judi online, tekanan psikologis, dan jeratan pinjaman online.\nTidak ada uang nyata yang digunakan, dan seluruh situs maupun aplikasi di dalam game ini bersifat fiktif.\n\nKalau kamu atau orang terdekatmu sedang mengalami kecanduan judi, informasi layanan bantuan resmi tersedia di bagian akhir permainan."

    $ hud_visible = True
    show screen game_hud
    jump bab1
