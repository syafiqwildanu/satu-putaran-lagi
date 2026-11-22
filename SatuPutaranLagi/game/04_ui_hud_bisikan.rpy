## 04_ui_hud_bisikan.rpy — HUD Stat, Efek Stres >= 70, Notifikasi Konsekuensi, dan Mekanik Bisikan

screen game_hud():
    zorder 90
    if hud_visible:
        ## Efek visual stres tinggi (M9: vignette gelap berdenyut + detak jantung saat stres >= 70)
        if stres >= 70:
            add Solid("#30080c") at stress_pulse
            timer 2.4 repeat True action Play("sound", "audio/sfx/sfx_heartbeat.wav")

        ## Bar status kiri atas
        frame:
            xpos 24 ypos 20
            padding (18, 12)
            background Solid("#0e1422d8")
            hbox:
                spacing 24
                vbox:
                    spacing 6
                    text "STRES: [stres]%" size 19 bold True color ("#f87171" if stres >= 70 else "#e2e8f0")
                    bar value stres range 100 xsize 180 ysize 14:
                        left_bar Solid("#ef4444" if stres >= 70 else "#f59e0b")
                        right_bar Solid("#263147")
                vbox:
                    spacing 6
                    text "AKADEMIK / KERJA: [akademik]%" size 19 bold True color "#e2e8f0"
                    bar value akademik range 100 xsize 180 ysize 14:
                        left_bar Solid("#38bdf8")
                        right_bar Solid("#263147")

        ## Tombol HP & Codex kanan atas
        hbox:
            xpos 1896 xanchor 1.0 ypos 20
            spacing 14
            button:
                padding (18, 12)
                background Solid("#131c30e6")
                hover_background Solid("#223254")
                action [Play("sound", "audio/sfx/sfx_ui_open.wav"), Function(bersihkan_unread), Show("hp_screen")]
                hbox:
                    spacing 10
                    text "HP Raka" size 21 bold True color "#ffd478"
                    text ("(" + fmt_rp(saldo) + ")") size 20 color "#4ade80"
                    if hp_unread > 0:
                        frame:
                            padding (8, 2)
                            background Solid("#ef4444")
                            text "[hp_unread]" size 17 bold True color "#ffffff"

            button:
                padding (18, 12)
                background Solid("#131c30e6")
                hover_background Solid("#223254")
                action [Play("sound", "audio/sfx/sfx_ui_open.wav"), Show("codex_overlay")]
                text "Codex ([len(persistent.unlocked_codex)]/[len(CODEX_ORDER)])" size 21 bold True color "#93c5fd"

screen toast_stat(tid=0):
    zorder 150
    frame at toast_slide:
        xpos 24 ypos 104
        padding (16, 10)
        background Solid("#0f172ae8")
        text "[stat_toast_text]" size 20 bold True color "#fbbf24"
    timer 1.6 action Hide("toast_stat")

screen toast_consequence(tid=0):
    zorder 151
    frame at toast_slide:
        xpos 1896 xanchor 1.0 ypos 92
        padding (20, 12)
        background Solid("#1f162be8")
        hbox:
            spacing 10
            text "!" size 24 bold True color "#f59e0b"
            text "[consequence_toast]" size 21 italic True color "#fde68a"
    timer 2.8 action Hide("toast_consequence")

screen toast_codex(tid=0):
    zorder 152
    frame at toast_slide:
        xpos 1896 xanchor 1.0 ypos 150
        padding (20, 12)
        background Solid("#0e2438eb")
        text "[codex_toast]" size 20 bold True color "#7dd3fc"
    timer 2.8 action Hide("toast_codex")


## Mekanik M4: Bisikan (Suara Batin + Efek Dorongan pada Tombol + Timer)
## options = list of dicts:
##   {"id": "A", "label": "...", "role": "dorongan"|"akal"|"netral"}
screen bisikan_choice(dorongan_whisper, akal_whisper, options, default_timeout_id="A"):
    modal True
    zorder 110

    python:
        use_timer = 0
        if dorongan >= 80:
            use_timer = 5
        elif dorongan >= 60:
            use_timer = 8

    default time_left = use_timer
    default glitch_label = False

    if use_timer > 0:
        timer 1.0 repeat True action [
            SetScreenVariable("time_left", time_left - 1),
            If(time_left <= 1, true=Return(default_timeout_id))
        ]

    if dorongan >= 80:
        timer 1.4 repeat True action [
            SetScreenVariable("glitch_label", renpy.random.random() < 0.30)
        ]

    add Solid("#070a12b8")

    vbox:
        xalign 0.5 yalign 0.45
        spacing 24
        xmaximum 1380

        ## Kotak dua suara batin
        hbox:
            xalign 0.5
            spacing 24
            frame:
                xsize 640
                padding (22, 18)
                background Solid("#2a121be8")
                vbox:
                    spacing 8
                    text "DORONGAN" size 21 bold True color "#fb7185"
                    text ("\"" + dorongan_whisper + "\"") size 22 italic True color "#ffe4e6"
            frame:
                xsize 640
                padding (22, 18)
                background Solid("#0f2432e8")
                vbox:
                    spacing 8
                    text "AKAL SEHAT" size 21 bold True color "#38bdf8"
                    text ("\"" + akal_whisper + "\"") size 22 italic True color "#e0f2fe"

        ## Timer jika Dorongan >= 60
        if use_timer > 0:
            frame:
                xalign 0.5
                padding (24, 8)
                background Solid("#450a0ae6")
                text "Pikiranmu gelisah... pilih sebelum impuls mengambil alih: [time_left] detik" size 22 bold True color "#fca5a5"

        ## Daftar tombol pilihan
        vbox:
            xalign 0.5
            spacing 16
            for opt in options:
                $ role = opt.get("role", "netral")
                $ lbl = opt["label"]
                if role == "akal" and dorongan >= 80 and glitch_label:
                    $ lbl = "...satu putaran lagi"

                if role == "dorongan" and dorongan >= 80:
                    button at shake_btn:
                        xalign 0.5
                        xsize 1160
                        padding (28, 18)
                        background Solid("#6d162be8")
                        hover_background Solid("#991b3be8")
                        action [Play("sound", "audio/sfx/sfx_click.wav"), Return(opt["id"])]
                        text lbl size 27 bold True color "#fff1f2" xalign 0.5
                elif role == "dorongan" and dorongan >= 40:
                    button at pulse_btn:
                        xalign 0.5
                        xsize 1120
                        padding (26, 17)
                        background Solid("#521526e6")
                        hover_background Solid("#7d1c37e6")
                        action [Play("sound", "audio/sfx/sfx_click.wav"), Return(opt["id"])]
                        text lbl size 26 bold True color "#ffe4e6" xalign 0.5
                elif role == "akal" and dorongan >= 80:
                    button:
                        xalign 0.5
                        xsize 760
                        padding (20, 12)
                        background Solid("#16213588")
                        hover_background Solid("#223454cc")
                        action [Play("sound", "audio/sfx/sfx_click.wav"), Return(opt["id"])]
                        text lbl size 19 color "#cbd5e188" xalign 0.5
                elif role == "akal" and dorongan >= 60:
                    button:
                        xalign 0.5
                        xsize 880
                        padding (22, 14)
                        background Solid("#162135b8")
                        hover_background Solid("#223454e8")
                        action [Play("sound", "audio/sfx/sfx_click.wav"), Return(opt["id"])]
                        text lbl size 21 color "#cbd5e1b8" xalign 0.5
                else:
                    button:
                        xalign 0.5
                        xsize 1040
                        padding (24, 16)
                        background Solid("#151e30e6")
                        hover_background Solid("#334466e6")
                        action [Play("sound", "audio/sfx/sfx_click.wav"), Return(opt["id"])]
                        text lbl size 24 color "#f1f5f9" xalign 0.5
