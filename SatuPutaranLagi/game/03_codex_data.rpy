## 03_codex_data.rpy — Ensiklopedia "Fakta Judol" (12 entri + sumber resmi 2026)

init python:
    CODEX_ORDER = [
        "rtp", "nearmiss", "beginners_luck", "jam_gacor",
        "gamblers_fallacy", "chasing_losses", "sunk_cost",
        "pinjol_ilegal", "sebar_data", "hukum_judol",
        "lapor_judol", "bantuan_pulih"
    ]

    CODEX_MAP = {
        "rtp": {
            "title": "RTP (Return to Player)",
            "cat": "Cara Kerja Judol",
            "body": (
                "Angka persentase seperti \"RTP Live 98%\" yang sering dipamerkan situs judol itu bukan jaminan "
                "uangmu balik dalam sekali main. RTP adalah hitungan statistik jangka sangat panjang di server bandar.\n\n"
                "Artinya, walaupun tertulis 98%, dalam ratusan ribu putaran secara total bandar tetap dipastikan untung, "
                "sedangkan tulisan \"RTP Live Gacor\" murni trik iklan untuk memancing pemain deposit."
            ),
        },
        "nearmiss": {
            "title": "Efek Near-Miss (Hampir Menang)",
            "cat": "Psikologi",
            "body": (
                "Terjadi saat dua simbol jackpot sudah sejajar lalu simbol ketiga meleset tipis satu kotak saja. "
                "Penelitian psikologi menunjukkan otak merespons kejadian \"hampir menang\" mirip dengan saat menang, "
                "sehingga muncul dorongan kuat untuk menekan putar lagi.\n\n"
                "Padahal secara sistem, kalah tipis 1 kotak dan kalah jauh nilainya sama-sama nol."
            ),
        },
        "beginners_luck": {
            "title": "Beginner's Luck Buatan",
            "cat": "Cara Kerja Judol",
            "body": (
                "Banyak platform judol sengaja mengatur akun baru atau putaran awal agar terasa gampang menang. "
                "Tujuannya memicu rasa percaya diri berlebih dan membuat pemain mengira mencari uang di situ semudah menekan tombol.\n\n"
                "Setelah pemain terpancing menaikkan nominal taruhan, pola kemenangan itu langsung ditarik."
            ),
        },
        "jam_gacor": {
            "title": "Bonus Deposit & \"Jam Gacor\"",
            "cat": "Taktik Pemasaran",
            "body": (
                "Istilah \"jam gacor\", \"pola gacor\", atau \"server lagi kebuka\" tidak pernah nyata secara matematis. "
                "Admin situs memakai istilah ini untuk menciptakan rasa takut ketinggalan (FOMO).\n\n"
                "Bonus deposit pun biasanya dikunci syarat turnover (saldo harus diputar berkali-kali lipat dulu sebelum bisa ditarik), "
                "sehingga hampir pasti habis duluan di tengah jalan."
            ),
        },
        "gamblers_fallacy": {
            "title": "Gambler's Fallacy",
            "cat": "Psikologi",
            "body": (
                "Keyakinan keliru bahwa setelah kalah berkali-kali berturut-turut, putaran berikutnya \"pasti\" akan segera menang.\n\n"
                "Nyatanya, setiap putaran tidak saling mengingat kekalahan sebelumnya—dan pada sistem judol ilegal, "
                "algoritma server bisa terus membuat pemain kalah tidak peduli sudah berapa kali mencoba."
            ),
        },
        "chasing_losses": {
            "title": "Chasing Losses (Kejar Kekalahan)",
            "cat": "Psikologi",
            "body": (
                "Dorongan panik untuk terus menyetor uang lebih besar demi mengembalikan modal yang sudah hilang. "
                "Ini titik paling berbahaya karena korban mulai mengorbankan uang makan, uang kuliah (UKT), gaji, hingga mengambil utang."
            ),
        },
        "sunk_cost": {
            "title": "Sunk Cost Fallacy",
            "cat": "Psikologi",
            "body": (
                "Perasaan sayang berhenti karena merasa sudah telanjur keluar uang banyak (\"tanggung udah habis sejuta lebih\").\n\n"
                "Padahal uang yang sudah hilang tidak bisa ditarik kembali dengan terus bermain—melanjutkan taruhan justru memperbesar kerugian."
            ),
        },
        "pinjol_ilegal": {
            "title": "Pinjol Legal vs Ilegal",
            "cat": "Keuangan",
            "body": (
                "Pinjaman online legal terdaftar dan diawasi OJK, tidak boleh mengakses daftar kontak maupun galeri HP, "
                "serta bunganya dibatasi aturan resmi.\n\n"
                "Sebaliknya, pinjol ilegal memotong biaya admin besar di depan, bunganya mencekik harian, dan meminta izin akses penuh "
                "ke kontak serta galeri untuk meneror peminjam."
            ),
        },
        "sebar_data": {
            "title": "Penyalahgunaan Data Pribadi",
            "cat": "Keamanan Digital",
            "body": (
                "Saat mengizinkan akses kontak, foto, dan lokasi pada aplikasi pinjol ilegal, data KTP dan swafoto langsung disedot server mereka. "
                "Ketika telat bayar, penagih mengancam menyebarkan foto fitnah ke keluarga, teman kampus, hingga dosen/atasan.\n\n"
                "Pengaduan pinjol ilegal resmi: Kontak OJK 157, WhatsApp 081-157-157-157, atau email satgaspasti@ojk.go.id."
            ),
        },
        "hukum_judol": {
            "title": "Aturan Hukum Judi Online (2026)",
            "cat": "Hukum",
            "body": (
                "Di Indonesia, aktivitas judi online dilarang keras:\n"
                "• UU No. 1 Tahun 2024 (Perubahan Kedua UU ITE) Pasal 27 ayat (2) jo. Pasal 45 ayat (3): distribusi/transmisi/akses "
                "muatan perjudian diancam pidana penjara paling lama 10 tahun dan/atau denda maksimal Rp10 miliar.\n"
                "• KUHP Baru (UU No. 1 Tahun 2023, berlaku 2026): Pasal 426 menjerat penyelenggara/bandar (maks. 9 tahun penjara / denda kategori VI), "
                "sedangkan Pasal 427 menjerat pemain judi (maks. 3 tahun penjara / denda kategori III maks. Rp50 juta)."
            ),
        },
        "lapor_judol": {
            "title": "Cara Melapor Situs & Iklan Judol",
            "cat": "Aksi Nyata",
            "body": (
                "Kanal resmi Kementerian Komunikasi dan Digital (Kemkomdigi):\n"
                "• Situs web: aduankonten.id (email: aduankonten@kominfo.go.id)\n"
                "• WhatsApp Aduan Konten: 0811-9224-545\n"
                "• WhatsApp Chatbot Stop Judi Online: 0811-1001-5080\n"
                "• Laporkan rekening/e-wallet penampung di cekrekening.id dan nomor promosi di aduannomor.id."
            ),
        },
        "bantuan_pulih": {
            "title": "Tempat Mencari Bantuan",
            "cat": "Kesehatan Mental",
            "body": (
                "Kecanduan judi bukan aib yang harus ditanggung sendirian—ini masalah perilaku yang butuh dukungan nyata.\n"
                "• Layanan Konseling Gratis 24 Jam Kemenkes RI: kunjungi www.healing119.id atau telepon 119 ekstensi 8.\n"
                "• Halo Kemenkes: telepon 1500-567 atau WhatsApp 0811-10-500-567.\n"
                "• Kamu juga bisa mendatangi unit konseling kampus, puskesmas, atau psikolog klinis terdekat serta memutus akses situs lewat DNS pemblokir."
            ),
        },
    }

screen codex_menu_screen():
    tag menu
    use game_menu(_("Codex Fakta Judol"), scroll="viewport"):
        use codex_content_body

screen codex_overlay():
    modal True
    zorder 200
    add Solid("#090d16d9")
    frame:
        xalign 0.5 yalign 0.5
        xsize 1480 ysize 880
        padding (40, 34)
        background Frame("gui/frame.png", 12, 12)
        vbox:
            spacing 18
            hbox:
                xfill True
                text "CODEX: FAKTA JUDI ONLINE" size 38 bold True color "#f5a623"
                textbutton "Tutup (X)":
                    xalign 1.0
                    text_size 26
                    action [Play("sound", "audio/sfx/sfx_ui_close.wav"), Hide("codex_overlay")]
            text "Istilah otomatis terbuka saat kamu menemukannya di cerita ([len(persistent.unlocked_codex)]/[len(CODEX_ORDER)] terbuka)." size 22 color "#b8c4d8"
            viewport:
                scrollbars "vertical"
                mousewheel True
                draggable True
                ysize 680
                use codex_content_body

screen codex_content_body():
    vbox:
        spacing 16
        for cid in CODEX_ORDER:
            $ unlocked = (cid in persistent.unlocked_codex)
            $ entry = CODEX_MAP[cid]
            frame:
                xfill True
                padding (24, 18)
                background Solid("#141b2d" if unlocked else "#0f1422")
                vbox:
                    spacing 6
                    if unlocked:
                        hbox:
                            spacing 14
                            text entry["title"] substitute False size 28 bold True color "#ffd478"
                            text ("[" + entry["cat"] + "]") substitute False size 20 color "#60a5fa" yalign 0.5
                        text entry["body"] substitute False size 22 color "#e2e8f0"
                    else:
                        text "🔒 ??? (Belum Terbuka)" size 26 bold True color "#64748b"
                        text "Kategori: [entry['cat']] — Lanjutkan cerita untuk membuka fakta ini." size 20 color "#64748b"
