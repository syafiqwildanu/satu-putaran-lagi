## bab1.rpy — BAB 1: HIDUP BIASA (Sebelum Kenal Judol)

label bab1:
    $ catat_node("BAB1")

    ## Scene 1.1 — Sore di Kafe
    scene bg kafe with dissolve
    play music "audio/bgm/bgm_santai.ogg" fadein 1.0

    "Jam lima sore. Bau kopi gosong bercampur sama suara blender yang akhirnya berhenti bunyi. Shift part-time-ku hari ini kelar juga."
    "Pegel sih di kaki, tapi lumayan lah—barusan Mas Ardi udah transfer gaji mingguan ke e-wallet."

    ardi "Ka, meja tiga tadi beres semua ya? Mantap. Minggu depan jamnya sama kayak biasa, kalau butuh lembur kabarin aja."
    raka senyum "Siap, Mas. Duluan ya, mau langsung balik ngejar tugas."

    $ tambah_chat("Ibu", "Ibu", "Nak, udah pulang kerja? Jangan lupa makan ya, jangan mi instan terus.")
    $ tambah_chat("Ibu", "Ibu", "Alhamdulillah kue bolu Ibu hari ini habis semua di warung. Minggu depan insyaallah Ibu kirim buat UKT ya, Ka.")
    $ tambah_chat("Dinda", "Dinda", "Kak Raka!! Minggu depan Dinda udah mulai daftar ulang SMA nih!")
    $ tambah_chat("Dinda", "Dinda", "Nanti kalau Kakak pulang pas libur, ajarin Dinda naik motor ya! Janji lho!")

    "Baru juga keluar pintu kafe, HP di saku getar dua kali. Ada pesan masuk dari Ibu sama Dinda."

    $ bersihkan_unread()
    call screen hp_screen(initial_tab="chat", as_call=True)

    menu:
        "Mau balas chat mereka gimana?"

        "Balas panjang dan hangat ke Ibu & Dinda":
            $ tambah_chat("Ibu", "Raka", "Udah beres shift, Bu. Alhamdulillah kuenya laris! Ibu juga jangan terlalu capek ya, nanti Raka sisihin gaji buat bantu dikit.", False)
            $ tambah_chat("Dinda", "Raka", "Siap bos kecil! Belajar yang bener dulu, nanti Kakak beliin buku tulis pas balik.", False)
            play sound "audio/sfx/sfx_chat.wav"
            $ ubah_stat(ibu_d=5, stres_d=-5)
            "Lumayan bikin senyum di jalan. Capek seharian langsung agak ilang."

        "Balas singkat aja biar cepat jalan":
            $ tambah_chat("Ibu", "Raka", "Udah Bu, aman. Raka lagi di jalan balik ke kosan, ada tugas deadline.", False)
            $ tambah_chat("Dinda", "Raka", "Iya Din, siap. Nanti dikabarin ya.", False)
            play sound "audio/sfx/sfx_chat.wav"
            "Buru-buru balas singkat aja biar cepet sampai kosan."

    "Saldoku di e-wallet sekarang [fmt_rp(saldo)]. Cukup lah buat makan sampai akhir bulan, asal nggak jajan aneh-aneh dan nggak ada kejadian mendadak."
    "Masalahnya, hidup mahasiswa rantau itu jarang banget sepi dari kata \"mendadak\"."

    ## Scene 1.2 — Laptop Mati Total
    scene bg jalan with dissolve
    pause 0.4
    scene bg kos_siang with dissolve

    "Sampai di kosan, aku langsung buka tas dan nyalain laptop. Malam ini giliran aku ngerapihin slide presentasi kelompok bareng Sari buat besok pagi."
    "Baru aja buka file tugas—"

    stop music
    play sound "audio/sfx/sfx_glitch.wav"
    show bg kos_siang at shake_light

    raka panik "Lah?! Kok layarnya bergaris?!"

    scene bg hitam with Dissolve(0.15)
    play music "audio/bgm/bgm_tegang.ogg" fadein 1.0
    scene bg kos_siang with dissolve

    "Layar laptop langsung gelap. Pas tombol power dipencet lagi, lampu indikatornya cuma kedip sebentar terus mati. Dari sela-sela keyboard kecium bau hangat yang nggak enak."
    "Tanganku langsung dingin. Aku foto kondisinya, terus kirim ke Mas Dedi, tukang servis langganan dekat kampus."

    $ tambah_chat("Mas Dedi", "Mas Dedi", "Wah ini kena IC power sama fleksibelnya, Ka. Kalau mau bener dan awet lagi, kisaran 1,2 juta. Paling cepet 3 hari.")
    $ bersihkan_unread()
    call screen hp_screen(initial_tab="chat", as_call=True)

    raka_batin pusing "Satu juta dua ratus..."
    "Aku buka e-wallet. Angka [fmt_rp(saldo)] di layar rasanya kayak ngejek. Ini aja belum dipotong uang makan tiga minggu ke depan."
    "Mau minta ke Ibu? Ibu aja lagi ngumpulin duit kue buat UKT sama masuk sekolahnya Dinda. Nggak mungkin banget."
    $ ubah_stat(stres_d=10)

    ## Scene 1.3 — Pagi di Kampus
    scene bg kampus with dissolve
    play music "audio/bgm/bgm_santai.ogg" fadein 1.0
    show sari khawatir at pos_tengah with dissolve

    "Pagi-pagi di koridor kampus, mata rasanya sepet karena semalaman ngerapihin slide lewat HP. Untung Sari dateng lebih awal."

    sari "Ka! Mukamu kusut banget, kayak baju nggak disetrika seminggu. Udah beres kan bagian kita?"
    raka pusing "Udah, Sar. Tinggal pindahin ke flashdisk aja, semalam ngeditnya di HP soalnya."
    show sari kaget at pos_tengah
    sari "Hah, di HP? Emangnya laptopmu kenapa?"

    menu:
        "Ceritakan masalahnya ke Sari atau tutupin?"

        "Cerita jujur soal laptop rusak dan lagi pusing mikirin biayanya":
            $ curhat_sari_bab1 = True
            raka pusing "Mati total semalam, Sar. Katanya kena IC, servisnya sejuta dua ratus. Padahal duitku tinggal delapan ratus lima puluh, itu pun buat makan sebulan."
            show sari serius at pos_tengah
            sari "Aduh, parah banget... Ya udah, sementara ini kalau ada tugas kelompok pake punyaku dulu aja. Jangan sampe kamu nyari pinjaman aneh-aneh atau nekat ya, Ka. Nanti malah makin runyam."
            $ ubah_stat(sari_d=10, stres_d=-5)
            $ notif_konsekuensi("Sari akan mengingat ini.")

        "Tutupin aja, nggak enak ngeluh terus":
            $ jumlah_bohong += 1
            raka normal "Nggak kenapa-napa kok, cuma lagi error dikit aja Windows-nya. Nanti malem juga udah bener lagi, aman lah."
            show sari khawatir at pos_tengah
            sari "Oh... ya udah deh. Tapi kalau butuh bantuan bilang aja ya, jangan sok kuat."
            $ ubah_stat(stres_d=5)

    hide sari with dissolve

    ## Scene 1.4 — Godaan Pertama di Kamar Kos
    scene bg kos_malam with dissolve

    "Malemnya, kamar kosan terasa pengap. Tugas udah beres pakai komputer lab tadi siang, tapi kepala masih penuh sama angka 1,2 juta."
    "Buat ngilangin penat, aku buka live streaming game di HP."
    "Baru sepuluh menit nonton, di bagian bawah layar si streamer muncul banner berkedip warna emas: \"GACOR88 — DEPOSIT 50RB AUTO JADI JUTAAN!\""
    "Di kolom komentar, puluhan akun nyepam hal yang sama: \"Gue baru WD 3 juta bang, makasih link-nya!\""

    raka_batin normal "Streamer gede aja masang iklannya, masa iya nipu semua? Eh... tapi ah, paling cuma iklan settingan."

    play sound "audio/sfx/sfx_knock.wav"
    play music "audio/bgm/bgm_ceria.mp3" fadein 0.8

    bima "Ka! Woi, buka pintunya! Gue bawa martabak nih, masih anget!"

    show bima ketawa at pos_tengah with dissolve

    "Pintu kubuka, dan Bima—anak kos sebelah—langsung nyengir lebar sambil ngacungin kotak martabak keju cokelat. Tumben banget anak ini traktir-traktir, biasanya akhir bulan aja ngutang mi instan."

    raka normal "Wah, kesambet apa lo, Bim? Baru gajian dari ortu?"
    show bima tengil at pos_tengah
    bima "Ortu apaan. Nih, liat sendiri."

    "Bima nyodorin layar HP-nya ke depan mukaku. Di aplikasi e-wallet-nya, tertera angka yang bikin mataku langsung melek: Rp2.150.000."

    raka panik "Buset... duit apaan tuh?"
    bima "Modal gocap doang, Ka! Baru sejam lalu gue main bentar, eh langsung dikasih. Barusan sejuta udah gue tarik buat bayar cicilan, sisanya buat beli martabak ini. Santai banget."
    raka normal "Main apaan? Slot yang di iklan-iklan itu? Ah, bukannya itu ujung-ujungnya bohongan ya, Bim?"
    show bima ketawa at pos_tengah
    bima "Yaelah, lo tuh kebanyakan mikir. Yang kalah tuh yang serakah nggak tahu jam mainnya. Nih, udah gue kirim link situsnya ke WA lo. Ada bonus member baru 100%% lagi. Cobain aja gocap, rugi juga paling seharga dua porsi nasi padang."

    $ tambah_chat("Bima", "Bima", "Nih link-nya bro: gacor88-vip.xyz (FIKTIF) — daftar terus depo gocap aja, bonus member baru 100% langsung masuk!")
    hide bima with dissolve
    play music "audio/bgm/bgm_tegang.ogg" fadein 1.0

    "Bima balik ke kamarnya sambil nyanyi pelan. Aku duduk sendirian di tepi kasur, natap pesan masuk dari Bima di layar HP."
    "Di kepalaku, suara Mas Dedi soal servis laptop 1,2 juta dan foto martabak Bima tadi muter barengan."

    $ bersihkan_unread()
    call screen hp_screen(initial_tab="chat", as_call=True)

    label .pilihan_link:
        menu:
            "Link situs slot itu terpampang di layar HP. Apa yang kamu lakukan?"

            "Klik link dari Bima, penasaran mau coba Rp50.000 aja":
                $ klik_link = True
                $ ubah_stat(dor_d=10, notif=False)
                raka_batin normal "Cuma lima puluh ribu. Sekali nyoba doang buat tau rasanya, kalau kalah ya udah langsung stop."
                jump bab2

            "Tanya pendapat Sari dulu lewat chat sebelum ngeklik":
                $ tambah_chat("Sari", "Raka", "Sar, Bima barusan pamer menang slot 2 juta dari modal 50rb. Beneran bisa ya?", False)
                $ tambah_chat("Sari", "Sari", "Ka, jangan gila! Sepupuku tahun lalu hampir DO gara-gara begituan. Yang dipamerin orang-orang itu cuma awalnya doang biar kita kepancing. Hapus aja link-nya, Ka, sumpah.")
                $ bersihkan_unread()
                call screen hp_screen(initial_tab="chat", as_call=True)
                menu:
                    "Sari sudah mengingatkan keras lewat chat. Keputusanmu?"

                    "Percaya sama Sari, hapus chat link dari Bima":
                        $ klik_link = False
                        jump end_rahasia

                    "\"Sari cuma parno. Aku nggak bakal separah sepupunya kok, nyoba 50rb doang.\"":
                        $ klik_link = True
                        $ ubah_stat(sari_d=-5, dor_d=10)
                        jump bab2

            "Tolak mentah-mentah, hapus link, dan matiin HP buat tidur":
                $ klik_link = False
                raka_batin normal "Nggak deh. Duit segitu aja masih susah nyarinya, masa mau dibuang ke hal nggak jelas."
                jump end_rahasia
