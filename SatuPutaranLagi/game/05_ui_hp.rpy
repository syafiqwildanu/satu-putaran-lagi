## 05_ui_hp.rpy — Simulasi HP Raka (Chat, E-Wallet, Pinjol, Kontak, & Teror DC)

screen hp_screen(initial_tab="chat", as_call=False):
    modal True
    zorder 180
    default tab = initial_tab

    add Solid("#060911cc")

    ## Bingkai Smartphone
    frame:
        xalign 0.5 yalign 0.5
        xsize 1020 ysize 900
        padding (22, 22)
        background Solid("#111827")

        vbox:
            spacing 16
            ## Header status bar HP
            frame:
                xfill True
                padding (20, 12)
                background Solid("#1e293b")
                hbox:
                    xfill True
                    text "HP RAKA  •  4G  •  Baterai 38%" size 20 bold True color "#cbd5e1"
                    textbutton "Tutup HP (X)":
                        xalign 1.0
                        text_size 20
                        text_color "#f87171"
                        if as_call:
                            action [Play("sound", "audio/sfx/sfx_ui_close.wav"), Return()]
                        else:
                            action [Play("sound", "audio/sfx/sfx_ui_close.wav"), Hide("hp_screen")]

            ## Tab Navigasi Aplikasi
            hbox:
                spacing 12
                xalign 0.5
                for t_id, t_lbl in [("chat", "Chat"), ("ewallet", "E-Wallet"), ("pinjol", "CepatCair"), ("kontak", "Kontak")]:
                    textbutton t_lbl:
                        xsize 220
                        padding (14, 12)
                        background Solid("#f5a623" if tab == t_id else "#1e293b")
                        hover_background Solid("#fbbf24" if tab == t_id else "#334155")
                        text_color ("#111827" if tab == t_id else "#e2e8f0")
                        text_bold True
                        text_size 22
                        text_xalign 0.5
                        action [Play("sound", "audio/sfx/sfx_click.wav"), SetScreenVariable("tab", t_id)]

            ## Isi Tab Aktif
            if tab == "chat":
                hbox:
                    spacing 16
                    ysize 680
                    ## Daftar Kontak Chat
                    frame:
                        xsize 300 yfill True
                        padding (10, 10)
                        background Solid("#0f172a")
                        viewport:
                            scrollbars "vertical"
                            mousewheel True
                            vscrollbar_unscrollable "hide"
                            vbox:
                                spacing 8
                                for k in ["Ibu", "Sari", "Dinda", "Bima", "Mas Dedi", "Mas Ardi", "Admin GACOR88", "Penagih Pinjol"]:
                                    $ msgs = hp_chats.get(k, [])
                                    if msgs or k in ("Ibu", "Sari", "Dinda", "Bima"):
                                        textbutton (k + " (" + str(len(msgs)) + ")"):
                                            xfill True
                                            padding (12, 10)
                                            background Solid("#253552" if hp_active_contact == k else "#162033")
                                            hover_background Solid("#2e4266")
                                            text_size 20
                                            text_color ("#ffd478" if hp_active_contact == k else "#e2e8f0")
                                            action [Play("sound", "audio/sfx/sfx_click.wav"), SetVariable("hp_active_contact", k)]

                    ## Isi Gelembung Chat
                    frame:
                        xfill True yfill True
                        padding (16, 16)
                        background Solid("#0b1120")
                        vbox:
                            spacing 10
                            text ("Obrolan: " + hp_active_contact) size 24 bold True color "#ffd478"
                            add Solid("#1e293b") ysize 2
                            viewport:
                                scrollbars "vertical"
                                mousewheel True
                                draggable True
                                vscrollbar_unscrollable "hide"
                                yinitial 1.0
                                ysize 580
                                vbox:
                                    spacing 12
                                    $ cur_msgs = hp_chats.get(hp_active_contact, [])
                                    if not cur_msgs:
                                        text "Belum ada pesan di obrolan ini." size 20 color "#64748b"
                                    for sender, body in cur_msgs:
                                        $ is_me = (sender == "Raka")
                                        frame:
                                            xalign (1.0 if is_me else 0.0)
                                            xmaximum 560
                                            padding (14, 10)
                                            background Solid("#1d4ed8" if is_me else ("#7f1d1d" if hp_active_contact == "Penagih Pinjol" else "#1e293b"))
                                            vbox:
                                                spacing 4
                                                text sender size 16 bold True color ("#bfdbfe" if is_me else "#fbbf24")
                                                text body size 20 color "#f8fafc"

            elif tab == "ewallet":
                frame:
                    xfill True ysize 680
                    padding (24, 24)
                    background Solid("#0f172a")
                    vbox:
                        spacing 18
                        frame:
                            xfill True
                            padding (24, 20)
                            background Solid("#064e3b")
                            vbox:
                                spacing 6
                                text "SALDO DOMPET DIGITAL RAKA" size 18 bold True color "#a7f3d0"
                                text fmt_rp(saldo) size 46 bold True color "#ffffff"
                        text "Riwayat Transaksi Terbaru:" size 22 bold True color "#cbd5e1"
                        viewport:
                            scrollbars "vertical"
                            mousewheel True
                            vscrollbar_unscrollable "hide"
                            ysize 410
                            vbox:
                                spacing 10
                                for ket, nom, col in hp_transactions:
                                    frame:
                                        xfill True
                                        padding (16, 12)
                                        background Solid("#1e293b")
                                        hbox:
                                            xfill True
                                            text ket size 20 color "#e2e8f0"
                                            text nom size 21 bold True color col xalign 1.0

            elif tab == "pinjol":
                frame:
                    xfill True ysize 680
                    padding (28, 28)
                    background Solid("#0f172a")
                    vbox:
                        spacing 20
                        text "CEPATCAIR — Pinjaman Kilat Online" size 28 bold True color "#f87171"
                        if not ambil_pinjol:
                            frame:
                                xfill True
                                padding (24, 24)
                                background Solid("#1e293b")
                                vbox:
                                    spacing 12
                                    text "Status: Tidak ada pinjaman aktif." size 24 bold True color "#4ade80"
                                    text "Penawaran Iklan: Cair hingga Rp1.500.000 dalam 5 menit hanya dengan KTP & selfie! (Catatan Edukasi: aplikasi ilegal meminta izin akses kontak & galeri dengan bunga mencekik)." size 20 color "#cbd5e1"
                        else:
                            frame:
                                xfill True
                                padding (24, 24)
                                background Solid("#450a0a")
                                vbox:
                                    spacing 12
                                    text "TAGIHAN AKTIF — JATUH TEMPO!" size 26 bold True color "#fca5a5"
                                    text ("Total Kewajiban Saat Ini: " + fmt_rp(utang_pinjol)) size 36 bold True color "#ffffff"
                                    text "Rincian: Pokok pinjaman Rp1.500.000 (dana cair hanya Rp1.150.000 dipotong admin) + bunga harian & denda keterlambatan." size 20 color "#fecaca"
                                    text "Izin Perangkat Aktif: Kontak, Galeri Foto, Lokasi" size 20 bold True color "#fde047"

            elif tab == "kontak":
                frame:
                    xfill True ysize 680
                    padding (28, 28)
                    background Solid("#0f172a")
                    vbox:
                        spacing 20
                        text "Kontak Orang Terdekat & Kepercayaan" size 26 bold True color "#ffd478"
                        for nama, nilai, peran in [
                            ("Ibu (Kampung)", trust_ibu, "Penjual kue, tumpuan amanat UKT"),
                            ("Sari (Kampus)", trust_sari, "Sahabat sekelas & teman kelompok"),
                        ]:
                            frame:
                                xfill True
                                padding (22, 18)
                                background Solid("#1e293b")
                                vbox:
                                    spacing 8
                                    hbox:
                                        xfill True
                                        text nama size 24 bold True color "#ffffff"
                                        text ("♥ Kepercayaan: " + str(nilai) + "/100") size 22 bold True color ("#4ade80" if nilai >= 50 else "#f87171") xalign 1.0
                                    text peran size 19 color "#94a3b8"
                                    bar value nilai range 100 xsize 860 ysize 18:
                                        left_bar Solid("#34d399" if nilai >= 50 else "#ef4444")
                                        right_bar Solid("#0f172a")


## Popup Teror Debt Collector bertumpuk di Bab 4B (FR-5.3: >= 10 notifikasi)
screen dc_terror_flood():
    modal True
    zorder 190
    default shown_count = 1
    timer 0.35 repeat True action [
        If(shown_count < 11, true=[SetScreenVariable("shown_count", shown_count + 1), Play("sound", "audio/sfx/sfx_vibrate.wav")])
    ]

    add Solid("#090408cc") at shake_heavy
    python:
        dc_alerts = [
            (180, 90, "+62 812-XXXX-9910", "JATUH TEMPO HARI INI! BAYAR RP2.850.000 SEKARANG!"),
            (720, 150, "+62 857-XXXX-3312", "FOTO KTP & SELFIE ANDA SUDAH DI TANGAN KAMI!"),
            (310, 250, "+62 819-XXXX-4408", "30 MENIT TIDAK TRANSFER, KAMI SEBAR KE SEMUA KONTAK!"),
            (920, 320, "+62 838-XXXX-7721", "JANGAN KABUR! KAMI HUBUNGI DOSEN DAN ORANG TUA ANDA!"),
            (160, 410, "+62 878-XXXX-1055", "TAGIHAN TERUS BERJALAN! DENDA HARIAN AKTIF!"),
            (650, 490, "+62 852-XXXX-6640", "BROADCAST KONTAK SIAP DIKIRIM DALAM 5 MENIT!"),
            (1080, 210, "+62 896-XXXX-2201", "PANGGILAN TAK TERJAWAB (8x) — CEPATCAIR PENAGIHAN"),
            (250, 590, "+62 813-XXXX-5590", "KELUARGA ANDA AKAN TERIMA FOTO LABEL PENIPU!"),
            (830, 640, "+62 858-XXXX-8812", "BAYAR SEKARANG ATAU MALU SEUMUR HIDUP!"),
            (500, 740, "Grup Kelas WA", "Teman-teman: 'Ka, ini beneran foto KTP kamu?!'"),
            (540, 390, "Panggilan Masuk: IBU", "Ibu menelepon... (3 panggilan tak terjawab)"),
        ]

    for idx in range(min(shown_count, len(dc_alerts))):
        $ px, py, judul, isi = dc_alerts[idx]
        frame:
            xpos px ypos py
            xmaximum 720
            padding (18, 14)
            background Solid("#1e293bef" if idx >= 9 else "#7f1d1df2")
            vbox:
                spacing 4
                text judul size 20 bold True color ("#fbbf24" if idx >= 9 else "#fecaca")
                text isi size 21 bold True color "#ffffff"

    if shown_count >= 11:
        textbutton "Tutup Layar Notifikasi":
            xalign 0.5 yalign 0.92
            padding (32, 16)
            background Solid("#b91c1c")
            hover_background Solid("#dc2626")
            text_size 25
            text_bold True
            text_color "#ffffff"
            action Return()
