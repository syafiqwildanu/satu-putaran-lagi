## 07_endscreen_extras.rpy — Buku Kas, Lihat di Balik Layar, Galeri Ending, Flowchart, & Layar Bantuan

init python:
    ENDING_META = {
        "PULIH": {
            "title": "Ending 1: Pulih",
            "cg": "cg ending_pulih",
            "hint": "Akui semuanya dengan jujur ke Ibu di akhir, hapus akses judol, jaga kepercayaan Ibu >= 50, dan jaga Dorongan < 40.",
            "quote": "Berhenti dari judi online memang nggak gampang dilakukan sendirian. Tapi kejujuran selalu jadi langkah pertama untuk keluar.",
        },
        "BANGKIT": {
            "title": "Ending 2: Bangkit Perlahan",
            "cg": "cg ending_bangkit",
            "hint": "Berhenti bermain (Dorongan < 70), meski kepercayaan sempat retak atau sebagian keputusan telanjur menyisakan beban.",
            "quote": "Pemulihan bukan tombol reset yang langsung menghapus semua akibat. Tapi berhenti sekarang jauh lebih baik daripada terus menggali lubang.",
        },
        "LOOP": {
            "title": "Ending 3: Satu Putaran Lagi (Loop)",
            "cg": "cg ending_loop",
            "hint": "Terus ikuti dorongan bermain dan kejar kekalahan hingga skor Dorongan mencapai 70 atau lebih.",
            "quote": "\"Cuma sekali ini lagi\" adalah kalimat paling mahal yang selalu diulang oleh korban judi online.",
        },
        "KEHILANGAN": {
            "title": "Ending 4: Kehilangan",
            "cg": "cg ending_kehilangan",
            "hint": "Ambil pinjol ilegal dan biarkan kepercayaan Ibu serta Sari jatuh di bawah 30 (namun tidak terus berputar di loop).",
            "quote": "Judi online nggak pernah cuma ngambil uangmu—tapi juga waktu, kepercayaan, dan masa depan orang-orang yang kamu sayang.",
        },
        "RAHASIA": {
            "title": "Ending Rahasia: Tidak Pernah Mulai",
            "cg": "cg ending_rahasia",
            "hint": "Tolak link situs slot dari Bima sejak malam pertama di Bab 1.",
            "quote": "Kamu memilih untuk tidak pernah memutar yang pertama. Tapi Bima tidak seberuntung itu.",
        },
    }

    FLOWCHART_NODES = [
        ("BAB1", "Bab 1: Hidup Biasa", "Kafe, laptop rusak, & godaan link Bima"),
        ("END_RAHASIA", "Ending Rahasia: Tidak Pernah Mulai", "Menolak link sejak awal"),
        ("BAB2", "Bab 2: Kemenangan Pertama", "3 putaran awal menang & DM jam hoki"),
        ("BAB3", "Bab 3: Kejar Kekalahan", "Uang UKT, kebohongan, & simpang pinjol"),
        ("BAB4A", "Bab 4A: Terjepit", "Tanpa pinjol — utang teman & kehilangan kafe"),
        ("BAB4B", "Bab 4B: Jurang", "Ambil pinjol — teror DC & sebar data KTP"),
        ("TWIST_BIMA", "Pertemuan Bima", "Kebenaran soal saldo 2 juta & referral"),
        ("BAB5", "Bab 5: Titik Balik", "Konfrontasi Ibu & Sari di kosan"),
        ("END_PULIH", "Ending 1: Pulih", "Jujur, blokir akses, mulai konseling"),
        ("END_BANGKIT", "Ending 2: Bangkit Perlahan", "Berhenti, menghadapi sisa utang"),
        ("END_LOOP", "Ending 3: Satu Putaran Lagi", "Kambuh jam 2 pagi (Loop)"),
        ("END_KEHILANGAN", "Ending 4: Kehilangan", "Kuliah nonaktif, Dinda tunda SMA"),
    ]

## M6: Buku Kas — Laporan Akhir (Animasi count-up)
screen buku_kas_screen():
    modal True
    zorder 170
    default prog = 0.0
    timer 0.04 repeat True action [
        If(prog < 1.0, true=SetScreenVariable("prog", min(1.0, prog + 0.04)))
    ]

    python:
        rugi = max(0, total_deposit - total_menang)
        cur_dep = int(total_deposit * prog)
        cur_win = int(total_menang * prog)
        cur_rugi = int(rugi * prog)
        cur_utang = int(utang_pinjol * prog)
        cur_jam = int(round(jam_begadang * prog))
        cur_bohong = int(round(jumlah_bohong * prog))
        cur_dor = int(round(dorongan * prog))
        meta = ENDING_META.get(last_ending_id, ENDING_META["BANGKIT"])

    add Solid("#070b14f2")

    frame:
        xalign 0.5 yalign 0.5
        xsize 1180 ysize 860
        padding (44, 38)
        background Frame("gui/frame.png", 12, 12)
        vbox:
            spacing 18
            xfill True
            text "BUKU KAS: LAPORAN JUJUR PERJALANAN RAKA" size 34 bold True color "#f5a623" xalign 0.5
            text meta["title"] size 24 bold True color "#93c5fd" xalign 0.5

            add Solid("#334155") ysize 2

            vbox:
                spacing 14
                for label_txt, val_txt, col in [
                    ("Total uang yang disetor (Deposit)", fmt_rp(cur_dep), "#f8fafc"),
                    ("Total kemenangan yang sempat kembali", fmt_rp(cur_win), "#4ade80"),
                    ("RUGI BERSIH DARI JUDOL", fmt_rp(cur_rugi), "#f87171"),
                    ("Sisa utang pinjol (termasuk bunga)", fmt_rp(cur_utang), "#fca5a5"),
                    ("Jam tidur yang hilang", str(cur_jam) + " jam", "#e2e8f0"),
                    ("Jumlah kebohongan ke orang terdekat", str(cur_bohong) + " kali", "#fbbf24"),
                    ("Skor DORONGAN (Kecanduan) tersembunyi", str(cur_dor) + " / 100", "#fb7185"),
                ]:
                    frame:
                        xfill True
                        padding (22, 12)
                        background Solid("#11192b")
                        hbox:
                            xfill True
                            text label_txt size 22 color "#cbd5e1"
                            text val_txt size 25 bold True color col xalign 1.0

            frame:
                xfill True
                padding (20, 14)
                background Solid("#172033")
                text ("\"" + meta["quote"] + "\"") size 21 italic True color "#fde68a" xalign 0.5

            hbox:
                xalign 0.5
                spacing 24
                textbutton "Lihat di Balik Layar Mesin Slot":
                    padding (24, 14)
                    background Solid("#4c1d95")
                    hover_background Solid("#6d28d9")
                    text_size 23
                    text_bold True
                    text_color "#ffffff"
                    action Show("behind_scenes_screen")

                textbutton "Lanjut ke Layanan Bantuan":
                    padding (24, 14)
                    background Solid("#0f766e")
                    hover_background Solid("#0d9488")
                    text_size 23
                    text_bold True
                    text_color "#ffffff"
                    action Return()

## M3: Lihat di Balik Layar (Transparansi Skrip Manipulasi Slot)
screen behind_scenes_screen():
    modal True
    zorder 180
    add Solid("#060911f5")
    frame:
        xalign 0.5 yalign 0.5
        xsize 1380 ysize 880
        padding (40, 34)
        background Frame("gui/frame.png", 12, 12)
        vbox:
            spacing 18
            hbox:
                xfill True
                text "LIHAT DI BALIK LAYAR: CARA MESIN SLOT MEMANIPULASIMU" size 32 bold True color "#c084fc"
                textbutton "Tutup (X)":
                    xalign 1.0
                    text_size 24
                    action Hide("behind_scenes_screen")

            frame:
                xfill True
                padding (22, 18)
                background Solid("#17122b")
                vbox:
                    spacing 10
                    text "Peluang jackpot murni yang kamu kejar: 0%." size 26 bold True color "#f87171"
                    text "• Putaran 1 – 3: DIPAKSA MENANG (2x–5x) agar muncul rasa percaya diri palsu (Beginner's Luck)." size 21 color "#e2e8f0"
                    text "• Putaran 4 – 10: 60% sengaja dibuat NEAR-MISS (2 simbol 777 sama, 1 meleset) agar otakmu penasaran terus." size 21 color "#e2e8f0"
                    text "• Putaran 11+: 90% PASTI KALAH, sisanya menang kecil < modal tapi tetap diberi efek jackpot meriah." size 21 color "#e2e8f0"

            text ("Log Putaran Kamu di Permainan Ini (" + str(len(slot_log)) + " putaran):") size 23 bold True color "#ffd478"
            viewport:
                scrollbars "vertical"
                mousewheel True
                draggable True
                ysize 380
                vbox:
                    spacing 8
                    if not slot_log:
                        text "Kamu tidak pernah memutar mesin slot pada playthrough ini (Rugi Rp0)." size 22 color "#4ade80"
                    for item in slot_log:
                        frame:
                            xfill True
                            padding (16, 10)
                            background Solid("#111827")
                            hbox:
                                xfill True
                                text item["reason"] size 20 color "#e2e8f0"
                                text ("Bet " + fmt_rp(item["bet"]) + "  →  " + fmt_rp(item["payout"])) size 20 bold True color ("#4ade80" if item["payout"] > 0 else "#f87171") xalign 1.0

## Layar Informasi Bantuan Resmi (NFR-7)
screen help_official_screen():
    modal True
    zorder 175
    add Solid("#070b14f2")
    frame:
        xalign 0.5 yalign 0.5
        xsize 1280 ysize 800
        padding (44, 38)
        background Frame("gui/frame.png", 12, 12)
        vbox:
            spacing 20
            text "KALAU KAMU ATAU TEMANMU SEDANG MENGALAMI HAL INI" size 32 bold True color "#34d399" xalign 0.5
            frame:
                xfill True
                padding (24, 18)
                background Solid("#11192b")
                vbox:
                    spacing 12
                    text "1. Jangan simpan sendirian. Cerita ke keluarga atau sahabat tepercaya sebelum lubangnya makin dalam." size 22 color "#f1f5f9"
                    text "2. Putus aksesnya. Hapus aplikasi, blokir nomor admin/bandar, dan pasang pemblokir situs judi." size 22 color "#f1f5f9"
                    text "3. Laporkan situs/iklan judol ke Kemkomdigi: aduankonten.id  •  WA Stop Judi Online: 0811-1001-5080." size 22 color "#93c5fd"
                    text "4. Pengaduan pinjol ilegal ke OJK: Telepon 157  •  WA: 081-157-157-157  •  kontak157.ojk.go.id." size 22 color "#fde68a"
                    text "5. Konseling kesehatan mental gratis 24 jam Kemenkes RI: www.healing119.id atau telepon 119 ekstensi 8." size 22 color "#6ee7b7"

            hbox:
                xalign 0.5
                spacing 22
                textbutton "Buka Galeri Ending":
                    padding (24, 14)
                    background Solid("#1e293b")
                    hover_background Solid("#334155")
                    text_size 22
                    action ShowMenu("gallery_endings")
                textbutton "Selesai (Kembali ke Menu Utama)":
                    padding (24, 14)
                    background Solid("#d97706")
                    hover_background Solid("#f59e0b")
                    text_size 22
                    text_bold True
                    text_color "#ffffff"
                    action Return()

## M8: Galeri Ending (Menu)
screen gallery_endings():
    tag menu
    use game_menu(_("Galeri Ending"), scroll="viewport"):
        vbox:
            spacing 20
            text ("Ending Terbuka: " + str(len(persistent.unlocked_endings)) + " / 5") size 26 bold True color "#f5a623"
            for eid in ["PULIH", "BANGKIT", "LOOP", "KEHILANGAN", "RAHASIA"]:
                $ meta = ENDING_META[eid]
                $ unlocked = (eid in persistent.unlocked_endings)
                frame:
                    xfill True
                    padding (20, 18)
                    background Solid("#141c2f" if unlocked else "#0e1320")
                    hbox:
                        spacing 24
                        if unlocked:
                            add ("images/backgrounds/cg_ending_" + eid.lower() + ".jpg"):
                                xysize (320, 180)
                        else:
                            frame:
                                xsize 320 ysize 180
                                background Solid("#090d16")
                                text "???" size 44 bold True color "#475569" xalign 0.5 yalign 0.5
                        vbox:
                            spacing 8
                            text (meta["title"] if unlocked else "🔒 ??? (Belum Terbuka)") size 26 bold True color ("#ffd478" if unlocked else "#64748b")
                            text (meta["quote"] if unlocked else ("Petunjuk: " + meta["hint"])) size 20 color ("#e2e8f0" if unlocked else "#94a3b8")

## M8: Flowchart Alur Cerita (Menu)
screen flowchart_screen():
    tag menu
    use game_menu(_("Flowchart Alur Cerita"), scroll="viewport"):
        vbox:
            spacing 16
            text "Node yang pernah kamu lalui akan menyala terang (" + str(len(persistent.visited_nodes)) + " / " + str(len(FLOWCHART_NODES)) + " node)." size 22 color "#cbd5e1"
            for nid, title, desc in FLOWCHART_NODES:
                $ hit = (nid in persistent.visited_nodes)
                frame:
                    xfill True
                    padding (20, 14)
                    background Solid("#172542" if hit else "#0f1422")
                    hbox:
                        spacing 16
                        text ("●" if hit else "○") size 26 color ("#4ade80" if hit else "#475569") yalign 0.5
                        vbox:
                            spacing 4
                            text title size 24 bold True color ("#ffd478" if hit else "#64748b")
                            text desc size 19 color ("#cbd5e1" if hit else "#475569")
