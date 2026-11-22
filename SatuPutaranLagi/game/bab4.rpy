## bab4.rpy — BAB 4: TERJEPIT (4A) / JURANG (4B) + RAHASIA BIMA

label bab4a:
    $ catat_node("BAB4A")

    scene bg warung with dissolve
    play music "audio/bgm/bgm_sedih.wav" fadein 1.0

    "Dua minggu berikutnya berasa kayak jalan di atas pecahan kaca."
    "Nggak ngambil pinjol memang nyelamatin aku dari utang berbunga gila, tapi bukan berarti masalahku ilang. Karena di kafe kemarin udah kena surat peringatan terakhir dan aku masih terus telat bangun, Mas Ardi akhirnya beneran mutus kontrak part-time-ku."
    "Buat makan sehari-hari, aku minjem seratus ribu ke teman kelas, dua ratus ribu ke anak himpunan. Tiap liat notifikasi WA masuk, jantungku selalu nyut-nyutan karena takut ditagih."

    $ tambah_chat("Mas Ardi", "Mas Ardi", "Ka, maaf banget ya. Mulai minggu ini shift-mu saya kasih ke anak baru dulu. Terima kasih selama ini.")
    $ ubah_stat(akd_d=-15)

    scene bg kampus with dissolve
    "Sore itu, pas aku lagi beresin tas di lorong kampus yang udah sepi, Sari tiba-tiba berdiri di depan pintu kelas."

    show sari serius at pos_tengah with dissolve
    sari "Ka, tunggu bentar. Jangan pergi dulu."
    raka pusing "Eh, Sar... kenapa? Aku buru-buru nih mau balik ke kosan."
    show sari kecewa at pos_tengah
    sari "Kamu minjem duit ke Danu sama Bagas juga ya? Tadi mereka nanya ke aku, katanya kamu nggak bisa dihubungi dua hari. Nilai kuis kita kemarin juga cuma dapet empat puluh. Kamu sebenarnya ngapain sih, Ka?"
    "Aku nggak bisa liat matanya. Di tas, HP-ku terasa berat banget."

    menu:
        "Sari sudah mulai tahu kondisi sebenarnya. Apa jawabanmu?"

        "Tetap nutupin dan menghindar dari Sari":
            $ jumlah_bohong += 1
            raka pusing "Cuma lagi seret aja kok, Sar. Nanti awal bulan juga kubalikin semua. Udah ya, aku duluan."
            show sari kecewa at pos_tengah
            sari "Terserah kamu deh, Ka. Aku udah capek nanya tapi selalu dikasih jawaban bohong."
            $ ubah_stat(sari_d=-20, stres_d=10)

        "Nyerah, ngaku ke Sari soal judol yang ngabisin duitnya":
            raka terpuruk "Sar... aku kalah. Duitku habis buat main slot dari link Bima."
            show sari kaget at pos_tengah
            sari "Hah?! Ka... seriusan?! Bukannya dari awal udah kuingetin?"
            "Sari diem lama banget, napasnya berat. Aku udah siap dimaki abis-abisan. Tapi akhirnya dia cuma geleng pelan."
            show sari serius at pos_tengah
            sari "Aku kecewa banget kamu bohong terus dari kemarin. Tapi... syukurlah kamu akhirnya mau ngomong daripada terus-terusan hancur sendirian. HP kamu mana? Siniin, sekarang kita cek bareng."
            $ ubah_stat(sari_d=5, dor_d=-15, stres_d=-5)

    hide sari with dissolve

    if not hapus_aplikasi:
        scene bg kos_malam with dissolve
        "Malemnya pas sendirian lagi, rasa penyesalan dan utang ke teman-teman bikin kepalaku serasa mau pecah."

        call screen bisikan_choice(
            "Cuma butuh dua ratus ribu buat bayar Danu besok. Jual barang atau pakai sisa receh, putar sekali aja!",
            "Jangan, Ka. Tiap kali kamu nyoba balikin modal, yang ada utangnya malah nambah.",
            [
                {"id": "MAIN", "label": "Buka situs lagi buat terakhir kalinya", "role": "dorongan"},
                {"id": "STOP", "label": "Tahan dan hapus semua akses situs judol sekarang juga", "role": "akal"},
            ],
            default_timeout_id="MAIN"
        )
        if _return == "MAIN":
            $ ubah_stat(dor_d=20, stres_d=10)
            $ saldo = 0
            play sound "audio/sfx/sfx_lose.wav"
            "Lima belas menit kemudian, sisa uang terakhir di dompet ikut ludes tak bersisa."
        else:
            $ hapus_aplikasi = True
            $ ubah_stat(dor_d=-15, stres_d=10)
            "Tangan gemetar, tapi aku akhirnya menghapus semua bookmark dan memblokir alamat situsnya."

    jump bab4_twist_bima


label bab4b:
    $ catat_node("BAB4B")

    scene bg kamar_gelap with dissolve
    play music "audio/bgm/bgm_tegang.ogg" fadein 1.0

    "Dua minggu setelah ngambil \"CepatCair\"."
    "Uang pinjaman yang niatnya buat nutup masalah malah ikut habis tersedot di mesin slot dalam tiga hari. Dan sekarang, hari jatuh tempo datang. Tagihan yang awalnya Rp1.500.000 ternyata udah membengkak karena bunga harian dan denda jadi Rp2.850.000."

    $ utang_pinjol = 2850000
    $ saldo = 0

    "Jam sepuluh pagi, HP-ku mulai bunyi tanpa jeda. Satu pesan, lima pesan, sepuluh notifikasi dalam lima detik! Layar sampai macet."

    $ tambah_chat("Penagih Pinjol", "+62 812-XXXX-9910", "WOY RAKA! JATUH TEMPO HARI INI! BAYAR RP2.850.000 SEKARANG JUGA!", False)
    $ tambah_chat("Penagih Pinjol", "+62 857-XXXX-3312", "JANGAN PURA-PURA MATI! DATA KTP DAN FOTO SELFIE ANDA SUDAH DI TANGAN KAMI!", False)
    $ tambah_chat("Penagih Pinjol", "+62 819-XXXX-4408", "30 MENIT LAGI TIDAK MASUK TRANSFERAN, KAMI SEBAR FOTO ANDA DENGAN TULISAN 'PENIPU' KE SEMUA KONTAK HP ANDA, TERMASUK ORANG TUA DAN DOSEN!", False)
    $ tambah_chat("Mas Ardi", "Mas Ardi", "Maaf Ka, nama baik kafe ikut kebawa karena nomor saya ikut diteror. Mulai besok nggak usah masuk lagi.", False)
    $ buka_codex("sebar_data")

    call screen dc_terror_flood

    raka panik "Tunggu... tolong jangan—aku belum ada duitnya, kasih waktu dua hari lagi..."

    "Nggak ada balasan manusiawi. Lima belas menit kemudian, HP-ku malah bunyi dari grup WA kelas, lalu dari nomor dosen pembimbing, lalu dari telepon Sari... dan terakhir dari nomor Ibu."
    "Foto KTP-ku plus selfie pegang KTP udah disebar ke seluruh kontak HP-ku dengan caption yang bikin mukaku rasanya pengen hilang dari bumi."
    "Dari kafe, Mas Ardi langsung kirim chat memutus kerja part-time-ku."

    if bohong_uang_buku:
        $ ubah_stat(akd_d=-25, stres_d=25, sari_d=-35, ibu_d=-45)
    else:
        $ ubah_stat(akd_d=-25, stres_d=25, sari_d=-35, ibu_d=-35)

    "Tanganku gemetar parah di atas kasur. Layar HP penuh sama tanda seru merah dan panggilan tak terjawab dari Sari."

    menu:
        "Semua sudah terbongkar dan teror terus masuk. Apa reaksimu?"

        "Matikan notifikasi, lari dari semua orang, dan tetap buka situs nyari keajaiban":
            raka panik "Kalau aku dapet jackpot sekarang... sejuta aja... aku masih bisa bayar mereka dan jelasin semuanya..."
            $ ubah_stat(dor_d=20, sari_d=-15, ibu_d=-10)

        "Tersadar semuanya udah hancur, hapus paksa aplikasi judol & pinjol, hadapi kenyataan":
            $ hapus_aplikasi = True
            raka terpuruk "Cukup... udah hancur semua. Nggak ada keajaiban di situ. Nggak pernah ada."
            $ ubah_stat(dor_d=-25, stres_d=10)

    jump bab4_twist_bima


label bab4_twist_bima:
    $ catat_node("TWIST_BIMA")

    scene bg lorong_kos with dissolve
    play music "audio/bgm/bgm_sedih.wav" fadein 1.0

    "Keluar dari kamar dengan kepala masih berat banget, aku ngeliat pintu kamar Bima kebuka lebar."
    "Di dalem, kamar yang biasanya berisik suara game itu berantakan. Dua kardus mie instan diikat tali rafia, kasur udah digulung ke pojok, dan Bima lagi masukin baju ke tas ransel besar."

    raka pusing "Bim? Lo mau ke mana? Pindah kosan?"

    show bima lesu at pos_tengah with dissolve
    "Bima noleh pelan. Wajahnya pucat, kantong matanya item banget. Nggak ada lagi Bima yang tengil dan nyengir sambil bawa martabak kayak beberapa minggu lalu."

    bima "Balik ke rumah bokap, Ka. Diusir halus sama ibu kos. Gue udah nunggak tiga bulan."
    raka pusing "Loh? Bukannya kemarin lo baru menang dua juta, Bim? Terus motor lo mana?"

    show bima menyesal at pos_tengah
    bima "Dua juta apaan... Yang gue pamerin ke lo malem itu sisa duit pinjol dicampur modal terakhir yang besok subuhnya langsung ludes lagi. Motor udah gue jual bulan lalu buat nutupin sebagian tagihan. Kuliah? Udah di-DO dari minggu kemarin, absen gue merah semua."
    "Aku kaku di depan pintu."
    bima "Sorry ya, Ka. Malem itu gue ngirimin link ke lo... sebenernya bukan karena gue pengen lo ikut kaya. Gue butuh bonus referral lima puluh ribu dari akun baru lo buat muter saldo gue lagi. Maafin gue, Ka."

    "Di depan mataku, orang yang pertama kali ngebuka pintu lubang ini ternyata udah jatuh jauh lebih dalam sejak awal."

    menu:
        "Melihat Bima pergi dengan keadaan berantakan, apa yang kamu lakukan?"

        "Bagi sisa roti/ongkos secukupnya & kasih info layanan bantuan ke Bima":
            $ tolong_bima = True
            raka pusing "Nih, Bim... aku nggak punya banyak, cuma ada roti sama ongkos segini. Nanti pas nyampe rumah, jangan diem aja ya, cari bantuan ke layanan konseling atau cerita ke keluargamu."
            bima "...Makasih, Ka. Gue nggak pantes dapet ini dari lo. Jangan kayak gue ya, Ka."
            if saldo >= 50000:
                $ ubah_stat(saldo_d=-50000, dor_d=-5, tx_label="Bantu ongkos pulang Bima")
            else:
                $ ubah_stat(dor_d=-5)

        "Diem aja dan balik ke kamar, terlalu marah sama diri sendiri dan dia":
            $ tolong_bima = False
            raka terpuruk "Hati-hati di jalan, Bim."
            "Bima ngangguk pelan, ngangkat tasnya, lalu pergi ninggalin kamar yang kosong."

    hide bima with dissolve
    jump bab5
