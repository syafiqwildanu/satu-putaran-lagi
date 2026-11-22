## bab3.rpy — BAB 3: KEJAR KEKALAHAN (Chasing Losses, Kebohongan, & Simpang Pinjol)

label bab3:
    $ catat_node("BAB3")

    ## Scene 3.1 — Uang Amanat Ibu
    scene bg kos_malam with dissolve
    play music "audio/bgm/bgm_tegang.ogg" fadein 1.0

    if saldo <= 55000:
        "Kamis malam. Perut bunyi, tapi saldo e-wallet cuma tinggal [fmt_rp(saldo)]—paling cukup buat beli nasi telur dua kali. Untuk makan minggu depan udah nggak ada pegangan."
    elif saldo <= 300000:
        "Kamis malam. Perut bunyi, dan saldo e-wallet tinggal [fmt_rp(saldo)]. Masih ada dikit sih, tapi jelas nggak bakal cukup buat makan sampai akhir bulan apalagi servis laptop."
    else:
        "Kamis malam. Saldo e-wallet masih sisa [fmt_rp(saldo)], tapi besok udah jatuh tempo biaya servis laptop sama kebutuhan sebulan—habis itu nggak ada pegangan lagi."

    $ tambah_chat("Ibu", "Ibu", "Nak, ini baru Ibu transfer Rp2.500.000 buat bayar UKT semester ini ya.")
    $ tambah_chat("Ibu", "Ibu", "Maaf ya agak malem, tadi nunggu setoran kue dari warung depan dulu. Besok langsung dibayarin ke bank atau portal kampus ya, Nak, biar nggak kena denda.")
    $ ubah_stat(saldo_d=2500000, tx_label="Kiriman Ibu (Amanat UKT)")

    $ bersihkan_unread()
    call screen hp_screen(initial_tab="ewallet", as_call=True)

    "Layar e-wallet langsung berubah jadi hijau terang. Dua juta lima ratus ribu rupiah."
    "Tapi begitu aku liat rincian riwayatku minggu ini... total uang yang udah ku-top-up ke situs itu ternyata udah [fmt_rp(total_deposit)]."

    scene bg kamar_gelap with dissolve

    "Lampu kamar udah kumatikan, tapi layar HP di tanganku nyala paling terang. Di kepalaku muncul itung-itungan yang terasa masuk akal banget."
    $ sisa_setelah_ukt = max(0, saldo - 2500000)
    if sisa_setelah_ukt <= 150000:
        raka_batin pusing "Kalau UKT Rp2.500.000 dibayar sekarang, sisa duitku tinggal [fmt_rp(sisa_setelah_ukt)]. Nggak cukup buat makan sampai akhir bulan, laptop juga masih mati."
    else:
        raka_batin pusing "Kalau UKT Rp2.500.000 dibayar sekarang, sisa duitku tinggal [fmt_rp(sisa_setelah_ukt)]—tetap jauh dari cukup buat servis laptop 1,2 juta sama makan sampai akhir bulan."
    raka_batin pusing "Tapi... aku udah kalah berkali-kali kemarin. Secara logika, peluang menangnya pasti udah deket banget dong? Masa iya kalah terus? Kalau pakai Rp500.000 aja dari sini... sekali dapet 5x lipat, uang UKT balik utuh!"

    $ buka_codex("chasing_losses")
    $ buka_codex("gamblers_fallacy")

    call screen bisikan_choice(
        "Cuma pinjam sebentar kok, bukan nyuri! Kalah berkali-kali itu tandanya mesinnya udah mau muntahin jackpot!",
        "Itu duit Ibu bangun jam tiga pagi ngadon kue, Ka. Kalau hilang, kamu mau bilang apa?",
        [
            {"id": "PAKAI", "label": "Pakai Rp500.000 uang UKT buat \"balikin modal\"", "role": "dorongan"},
            {"id": "CHAT_SARI", "label": "Tahan tangan, tutup browser, langsung chat Sari temani belajar", "role": "akal"},
            {"id": "BLOKIR", "label": "Hapus akun, hapus bookmark, dan blokir situs GACOR88 sekarang", "role": "akal"},
        ],
        default_timeout_id="PAKAI"
    )

    if _return == "PAKAI":
        $ pakai_uang_ukt = True
        $ jam_begadang += 3
        $ ubah_stat(stres_d=15, dor_d=20)
        $ notif_konsekuensi("Ibu akan mengingat ini.")
        raka pusing "Sebentar doang. Menang langsung kubalikin, langsung kubayar UKT-nya."

        $ slot_site_balance = 0
        $ slot_last_win_banner = ""
        $ slot_last_msg = "Modal kejar kekalahan Rp500.000: putar 5 kali dengan taruhan Rp100.000."
        call screen slot_machine(title_tag="KEJAR KEKALAHAN", min_spins=5, max_spins=5, forced_bet=100000, allow_withdraw=False)
        $ buka_codex("nearmiss")

        if slot_site_balance > 0:
            $ ubah_stat(saldo_d=slot_site_balance, tx_label="Sisa saldo slot")
            $ slot_site_balance = 0

        "Dadaku sesak, tenggorokan kering. Uang UKT-nya udah kepotong! Kalau aku nggak balikin sekarang, besok tetap nggak bakal bisa dibayar!"
        "Dengan tangan gemetar dan keringat dingin, aku transfer Rp1.000.000 lagi dari uang UKT untuk taruhan besar..."

        $ ubah_stat(saldo_d=-1000000, stres_d=15, dor_d=15, tx_label="Deposit panik GACOR88")
        $ total_deposit += 1000000
        $ total_menang += 0
        play sound "audio/sfx/sfx_lose.wav"
        "Jam tiga pagi. Satu juta itu ikut lenyap. Yang tersisa di rekening cuma [fmt_rp(saldo)]—nggak cukup buat bayar UKT Rp2.500.000, nggak cukup buat nutup apa-apa."

    elif _return == "CHAT_SARI":
        $ pakai_uang_ukt = False
        $ ubah_stat(stres_d=10, dor_d=-10, sari_d=5)
        raka pusing "Nggak, gila kali aku pakai uang UKT. Jangan disentuh!"
        $ tambah_chat("Sari", "Raka", "Sar, masih melek? Bantu bahas materi ujian buat minggu depan yuk, kepalaku lagi mumet banget.", False)
        $ tambah_chat("Sari", "Sari", "Eh masih! Yuk bahas bareng, semangat Ka, jangan begadang kelamaan ya.")
        "Aku buru-buru tutup browser dan chat Sari sampai mataku akhirnya ketiduran."

    else:
        $ pakai_uang_ukt = False
        $ hapus_aplikasi = True
        $ ubah_stat(dor_d=-20, stres_d=15)
        raka pusing "Cukup, Ka. Kalau dibiarin, lama-lama uang Ibu beneran habis."
        "Rasanya kayak ada yang narik tanganku buat batalin niat. Jantung berdebar, keringat dingin keluar—tapi tombol blokir akhirnya kupencet juga."

    ## Scene 3.2 — Telepon dari Kampung
    scene bg kos_siang with dissolve
    play music "audio/bgm/bgm_sedih.wav" fadein 1.0

    if not pakai_uang_ukt:
        $ ubah_stat(saldo_d=-2500000, tx_label="Pembayaran UKT Semester", notif=False)
        "Pagi tadi aku udah langsung bayar UKT Rp2.500.000 lewat mobile banking. Saldoku sekarang tinggal [fmt_rp(saldo)], tapi setidaknya urusan kuliah aman."

    play sound "audio/sfx/sfx_ringtone.wav"
    "HP bunyi pas aku lagi bengong di tepi kasur. Nama Ibu muncul di layar."

    raka pusing "Halo, Bu..."
    ibu "Halo, Nak. Gimana, UKT-nya udah dibayar?"

    if not pakai_uang_ukt:
        raka senyum "Udah barusan, Bu. Ini buktinya lagi Raka kirim ke WA Ibu ya."
        ibu "Alhamdulillah... lega Ibu dengernya. Suaramu kok agak serak, Nak? Jangan kecapekan kerja di kafe ya. Ini Dinda mau ngomong katanya."
        dinda "Kak Raka! Nanti kalau Dinda udah diterima di SMA, Kakak pulang ya!"
        $ ubah_stat(ibu_d=10, stres_d=-5)
        "Tutup telepon, senyumku langsung ilang pas liat isi dompet dan e-wallet: cuma tinggal [fmt_rp(saldo)] buat hidup berminggu-minggu ke depan, sementara duit yang udah habis di slot tetap nggak balik."
    else:
        "Perutku langsung melilit. Mulutku kering banget."
        menu:
            "Uang UKT udah terpakai hampir habis. Apa jawabanmu ke Ibu?"

            "Bohong soal biaya buku praktikum tambahan":
                $ bohong_uang_buku = True
                $ jumlah_bohong += 1
                raka pusing "Uangnya udah masuk, Bu, cuma... tadi ternyata ada tambahan biaya buku praktikum sama modul lab yang harus dibayar juga minggu ini, jadi belum sempet cetak struk lunasnya."
                ibu "Loh, ada biaya tambahan lagi? Berapa emangnya, Nak? Ibu belum ada pegangan lagi minggu ini..."
                raka pusing "Nggak usah dipikirin, Bu, nanti Raka atur dari gaji kafe kok. Ibu nggak usah kirim lagi ya."
                $ ubah_stat(ibu_d=-10, stres_d=10)
                $ notif_konsekuensi("Ibu akan mengingat ini.")

            "Ngeles bilang portal kampusnya lagi error":
                $ jumlah_bohong += 1
                raka pusing "Ini lagi diurus, Bu. Dari tadi pagi portal pembayaran kampusnya error terus, nggak bisa login. Besok paling baru normal."
                ibu "Oh gitu... ya udah, nanti kalau udah berhasil langsung kabarin Ibu ya, Nak. Jangan ditunda-tunda."
                $ ubah_stat(ibu_d=-10, stres_d=15)
                play sound "audio/sfx/sfx_consequence.wav"

            "Ngaku sebagian bahwa uangnya kepakai servis laptop":
                raka pusing "Bu... maaf. Uangnya baru kepakai sebagian buat benerin laptop tugas yang mati total kemarin. Sisanya nanti Raka tambahin dari gaji kafe."
                ibu "...Kok nggak bilang Ibu dulu, Nak? Ya udah, yang penting kuliahmu jangan sampe kelewat gara-gara telat bayar ya. Cepat cari kekurangannya, tapi jangan yang aneh-aneh."
                $ ubah_stat(ibu_d=-15, stres_d=5)

    ## Scene 3.3 — Peringatan di Kafe & Simpang Pinjol
    scene bg kafe with dissolve
    play music "audio/bgm/bgm_tegang.ogg" fadein 1.0

    "Siangnya di kafe, kepalaku nggak bisa fokus sama sekali. Kopi pelanggan tumpah di nampan, orderan meja dua salah catat, dan aku dateng telat empat puluh menit."
    ardi "Ka, ke belakang bentar. Ini udah tiga kali minggu ini kamu telat dan salah order terus. Kalau minggu depan masih kayak gini lagi, maaf ya, aku harus cari pengganti. Ini gajimu minggu ini juga aku potong."
    $ ubah_stat(akd_d=-15, stres_d=10)

    "Aku cuma bisa nunduk. Keluar dari kafe, rasanya semua jalan buntu."

    scene bg kamar_gelap with dissolve
    $ buka_codex("sunk_cost")
    $ buka_codex("pinjol_ilegal")

    "Malamnya di kosan, angka di layar HP nggak cukup buat nutup kekurangan ataupun buat hidup sampai bulan depan. Di kepalaku terus muter satu penyesalan: aku udah habis banyak di situ... masa iya berhenti dengan tangan kosong?"

    $ tambah_chat("Admin GACOR88", "Admin GACOR88", "Sayang banget Kak udah keluar modal segitu kalau berhenti sekarang. Sekali aja tembus pola malam ini, semua modal kemarin langsung ketutup plus untung!")
    "Tiba-tiba muncul iklan pop-up pinjaman online di media sosial: \"CEPATCAIR — Cair Rp1.500.000 dalam 5 Menit! Cukup KTP + Selfie!\""

    call screen bisikan_choice(
        "Ambil sejuta setengah aja dari CepatCair. Putar lima ratus ribu, sisanya buat nutup UKT dan makan. Besok langsung dilunasin!",
        "Jangan sentuh pinjol ilegal, Ka! Bunganya nggak masuk akal dan mereka bakal ngakses semua kontak di HP-mu!",
        [
            {"id": "PINJOL", "label": "Unduh \"CepatCair\", upload KTP & selfie, pinjam Rp1.500.000", "role": "dorongan"},
            {"id": "PINJAM_TEMAN", "label": "Tolak pinjol, pinjam teman kelas & tahan lapar sampai akhir bulan", "role": "akal"},
            {"id": "BLOKIR_ALL", "label": "Tolak pinjol, hapus akun judol, dan blokir nomor Admin", "role": "akal"},
        ],
        default_timeout_id="PINJOL"
    )

    if _return == "PINJOL":
        $ ambil_pinjol = True
        $ utang_pinjol = 1500000
        $ ubah_stat(dor_d=15, stres_d=15)
        raka panik "Cuma sebentar. Besok juga langsung kulunasin."
        "Aplikasi minta izin akses kontak, galeri, dan lokasi. Tanpa baca panjang, semua kupencet Allow. Yang cair cuma Rp1.150.000 karena dipotong admin di depan, padahal tagihannya tetap Rp1.500.000 plus bunga harian."
        "Dan bodohnya aku... sebelum sempat dipakai buat nutup utang, jariku balik lagi buka situs slot buat \"nggandain\" duit pinjaman itu."
        $ total_deposit += 1500000
        $ total_menang += 150000
        $ hp_transactions.insert(0, ("Pencairan Pinjol CepatCair", "+Rp1.150.000", "#fbbf24"))
        $ hp_transactions.insert(0, ("Deposit CepatCair ke GACOR88", "-Rp1.150.000", "#f87171"))
        jump bab4b

    elif _return == "PINJAM_TEMAN":
        $ ambil_pinjol = False
        $ ubah_stat(stres_d=10, dor_d=-10)
        raka pusing "Jangan pinjol. Sejelek-jeleknya keadaan, aku masih bisa minta tolong teman."
        jump bab4a

    else:
        $ ambil_pinjol = False
        $ hapus_aplikasi = True
        $ ubah_stat(dor_d=-20, stres_d=15)
        raka pusing "Cukup. Nggak ada lagi putaran terakhir. Aku udah nggak mau gali lubang lebih dalam lagi."
        jump bab4a
