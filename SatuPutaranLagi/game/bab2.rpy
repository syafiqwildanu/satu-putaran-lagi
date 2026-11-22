## bab2.rpy — BAB 2: KEMENANGAN PERTAMA (Bulan Madu & Manipulasi Awal)

label bab2:
    $ catat_node("BAB2")

    ## Scene 2.1 — Mesin Warna-Warni
    scene bg kos_malam with dissolve
    play music "audio/bgm/bgm_tegang.ogg" fadein 1.0

    "Tanganku agak bergetar pas link itu kebuka. Tampilannya nggak kelihatan seram sama sekali—malah meriah banget, penuh warna ungu, emas, dan ikon koin berkilau."
    "Di pojok atas ada tulisan besar menyala: \"RTP LIVE HARI INI: 98,4%% — LAGI GACOR!\""

    $ buka_codex("rtp")

    raka_batin normal "98 persen? Berarti peluang baliknya gede dong. Ya udah, masukin lima puluh ribu aja. Anggap aja jajan."

    $ ubah_stat(saldo_d=-50000, dor_d=5, tx_label="Deposit perdana GACOR88")
    $ total_deposit += 50000
    $ slot_site_balance = 50000
    $ slot_last_win_banner = ""
    $ slot_last_msg = "Saldo situs Rp50.000 siap diputar! Putaran 1: Rp10.000."

    "Saatnya mencoba 3 putaran pertamamu di mesin slot fiktif GACOR88..."

    ## 3 Putaran awal dipaksa menang (Beginner's Luck Buatan — pakai saldo deposit Rp50.000)
    call screen slot_machine(title_tag="SESI 1 — PUTARAN AWAL", min_spins=3, max_spins=3, allow_withdraw=False, use_ewallet=False)

    $ buka_codex("beginners_luck")

    raka senyum "Gila... gampang banget pencet doang! Dari modal gocap, sekarang saldo di layar udah [fmt_rp(slot_site_balance)]! Baru lima menit, ini setara gaji tiga kali nge-shift di kafe."

    call screen bisikan_choice(
        "Liat tuh, lagi gacor banget! Sekali lagi aja, siapa tau langsung dapet buat servis laptop malam ini!",
        "Tarik aja sekarang, Ka. Udah untung gede dari modal gocap, jangan serakah.",
        [
            {"id": "WD", "label": "Tarik dana (" + fmt_rp(slot_site_balance) + ") sekarang dan tutup situs", "role": "akal"},
            {"id": "SPIN", "label": "Putar terus mumpung mesinnya lagi panas!", "role": "dorongan"},
        ],
        default_timeout_id="SPIN"
    )

    if _return == "WD":
        $ wd_amt = slot_site_balance
        $ slot_site_balance = 0
        $ ubah_stat(saldo_d=wd_amt, dor_d=5, tx_label="Penarikan (WD) GACOR88")
        raka senyum "Oke, cukup. Tarik dulu biar aman."
        "Beneran masuk ke e-wallet-ku. Aku senyum sendiri di kasur. Ternyata segampang ini ya dapet duit tambahan..."
    else:
        raka senyum "Tanggung ah, naikkin taruhan biar cepet tembus sejuta!"
        $ slot_last_win_banner = ""
        $ slot_last_msg = "Mesin lagi panas! Putar 3 kali lagi."
        call screen slot_machine(title_tag="SESI LANJUTAN", min_spins=3, max_spins=3, allow_withdraw=True)
        $ buka_codex("nearmiss")
        $ ubah_stat(stres_d=10, dor_d=15)
        if slot_site_balance > 0:
            "Saldoku yang sempat gede merosot sisa [fmt_rp(slot_site_balance)] lalu kutarik cepat dengan rasa penasaran."
            $ ubah_stat(saldo_d=slot_site_balance, tx_label="Sisa WD GACOR88")
            $ slot_site_balance = 0
        else:
            raka pusing "Kok... langsung habis? Padahal tadi udah dapet ratusan ribu dan nyaris 777 lagi!"

    ## Scene 2.2 — Jam 2 Pagi
    scene bg kamar_gelap with dissolve

    "Jam 02.14 dini hari. Lampu kamar udah mati dari tadi, tapi mataku masih melek natap langit-langit. Di kepalaku masih kebayang jelas suara koin jatuh dan simbol tujuh yang nyaris sejajar."

    play sound "audio/sfx/sfx_vibrate.wav"
    $ tambah_chat("Admin GACOR88", "Admin GACOR88", "Halo Bossku Raka! Akun kamu lagi terpilih dapet BONUS DEPOSIT 100% khusus jam hoki 02.00 - 03.00 WIB! Pola gacor lagi turun deras, jangan sampai ketinggalan!")
    $ buka_codex("jam_gacor")

    "Tiba-tiba HP di sebelah bantal getar. Ada DM masuk dari akun berlogo mahkota emas."
    $ bersihkan_unread()
    call screen hp_screen(initial_tab="chat", as_call=True)

    call screen bisikan_choice(
        "Jam hoki nih, bonusnya dobel lagi. Masuk seratus ribu langsung jadi dua ratus. Sayang banget kalau dilewatin!",
        "Udah jam dua pagi, Ka. Besok kuliah jam delapan.",
        [
            {"id": "DEPO", "label": "Deposit Rp100.000 dan ikuti \"jam hoki\"", "role": "dorongan"},
            {"id": "TIDUR", "label": "Abaikan DM, paksa taruh HP dan tidur", "role": "akal"},
        ],
        default_timeout_id="DEPO"
    )

    if _return == "DEPO":
        $ ubah_stat(saldo_d=-100000, stres_d=10, dor_d=20, tx_label="Deposit Jam Hoki GACOR88")
        $ total_deposit += 100000
        $ jam_begadang += 3
        $ slot_site_balance = 200000
        $ slot_last_win_banner = ""
        $ slot_last_msg = "Bonus 100% masuk (Total Rp200.000 — syarat turnover: tidak bisa WD sebelum habis diputar)."
        call screen slot_machine(title_tag="JAM HOKI 02.00 WIB", min_spins=4, max_spins=4, forced_bet=50000, allow_withdraw=False, use_ewallet=False)
        $ slot_site_balance = 0
        "Jam 02.15 berubah jadi jam 03.30. Bonusnya ternyata dikunci syarat turnover—nggak bisa ditarik sebelum terus diputar, sampai sepuluh menit kemudian seluruh Rp200.000 itu habis tak berbekas. Aku baru merem pas azan subuh hampir bunyi."
    else:
        $ ubah_stat(stres_d=5, dor_d=5)
        raka pusing "Nggak, besok pagi ada kelas. Tidur, Ka, tidur."
        "HP kubalik ke kasur. Tapi butuh sejam lebih buat merem karena di kepala terus kepikiran satu hal: kalau tadi aku pasang seratus ribu pas jam dua, dapet berapa ya?"

    ## Scene 2.3 — Satu Minggu Kemudian
    scene bg kampus with dissolve
    play music "audio/bgm/bgm_santai.ogg" fadein 1.0

    "Seminggu berlalu. Awalnya aku yakin bisa ngendaliin diri. Tapi entah kenapa, tiap lagi bengong, tiap nunggu pesanan di kafe, atau tiap sebelum tidur, jempolku selalu aja balik buka situs itu."
    "Lima puluh ribu. Tiga puluh ribu. Lima puluh ribu lagi—ditambah bayar uang kosan sama makan seminggu, saldo e-wallet langsung menipis drastis. Tugas mingguan kemarin juga kelewat deadline karena ketiduran pagi."

    python:
        kos_makan = min(550000, max(0, saldo - 150000))
        if kos_makan > 0:
            ubah_stat(saldo_d=-kos_makan, tx_label="Uang kosan & makan seminggu", notif=False)
        potong = min(550000, max(0, saldo - 45000))
        if potong > 0:
            ubah_stat(saldo_d=-potong, akd_d=-10, dor_d=10, tx_label="Akumulasi top-up minggu ini")
            total_deposit += potong
        else:
            ubah_stat(akd_d=-10, dor_d=10)
        total_menang += 50000

    show sari khawatir at pos_tengah with dissolve
    sari "Ka, kamu nggak apa-apa? Tadi pas Pak Hendra manggil absen, kamu bengong aja liatin HP di bawah meja. Mata kamu juga merah banget."
    raka pusing "Eh? Iya, Sar... agak pusing dikit."
    show sari serius at pos_tengah
    sari "Kamu beneran oke nggak sih? Seminggu ini susah banget diajak ngobrol, tiap diajak makan bareng juga bilangnya nggak lapar melulu."

    menu:
        "Bagaimana kamu menjawab Sari?"

        "Ngeles soal kerjaan kafe":
            $ jumlah_bohong += 1
            raka normal "Cuma kebanyakan ambil lembur di kafe aja kok, Sar. Biar cepet kekumpul buat servis laptop."
            show sari khawatir at pos_tengah
            sari "Masa lembur tiap hari? Ya udah deh... jangan sampe sakit tapi."
            $ ubah_stat(sari_d=-5)

        "Jawab ketus karena lagi sensitif":
            raka pusing "Udah ah, Sar, aku cuma kurang tidur doang. Nggak usah terlalu ngurusin semua deh, aku bisa ngatur diri sendiri."
            show sari kecewa at pos_tengah
            sari "...Oh. Maaf deh kalau aku kelihatan ikut campur. Aku cuma khawatir."
            $ ubah_stat(sari_d=-15, stres_d=5)

        "Jujur dikit soal pusing duit":
            raka pusing "Jujur agak mumet aja mikirin duit, Sar. Pengeluaran lagi numpuk banget."
            if curhat_sari_bab1:
                show sari serius at pos_tengah
                sari "Ka... kamu nggak lagi nyari uang instan yang aneh-aneh kan? Kemarin aku nggak sengaja liat layar HP-mu nyala warna-warni kayak game gituan soalnya."
                raka normal "Nggak lah, cuma scroll video doang."
                $ jumlah_bohong += 1
                $ ubah_stat(sari_d=5)
            else:
                $ ubah_stat(sari_d=5)

    hide sari with dissolve
    jump bab3
