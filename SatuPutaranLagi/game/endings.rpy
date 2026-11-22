## endings.rpy — Penentuan 5 Ending, Buku Kas, Lihat di Balik Layar, dan Layar Bantuan

label penentuan_ending:
    $ target_ending = tentukan_ending()
    if target_ending == "RAHASIA":
        jump end_rahasia
    elif target_ending == "LOOP":
        jump end_loop
    elif target_ending == "KEHILANGAN":
        jump end_kehilangan
    elif target_ending == "PULIH":
        jump end_pulih
    else:
        jump end_bangkit


label end_pulih:
    $ catat_node("END_PULIH")
    $ catat_ending("PULIH")
    $ hud_visible = False
    $ buka_codex("hukum_judol")
    $ buka_codex("lapor_judol")
    $ buka_codex("bantuan_pulih")

    scene cg ending_pulih with dissolve
    play music "audio/bgm/bgm_harapan.ogg" fadein 1.2

    "Hari itu aku nangis untuk pertama kalinya sejak merantau. Aku ceritain semuanya tanpa ada yang ditutupin lagi—dari laptop rusak, lima puluh ribu pertama dari Bima, sampai gimana rasanya nggak bisa tidur gara-gara nunggu \"jam hoki\"."
    "Ibu diam lama banget sambil megang tanganku. Air matanya netes, tapi Ibu nggak pergi."
    ibu "Uang bisa dicari lagi pelan-pelan, Nak. Yang Ibu takutin tuh kalau kamu kehilangan dirimu sendiri dan takut pulang."
    "Sore itu juga, bareng Sari, kami ganti semua password, pasang pemblokir situs judi di HP, dan laporin situsnya ke kanal aduan resmi Kemkomdigi. Besoknya, Sari nemenin aku ke layanan konseling mahasiswa di kampus."

    "Enam bulan kemudian..."
    "Aku kerja part-time lagi di tempat fotokopi dekat kampus buat nyicil utang pelan-pelan. Belum lunas semua memang, tapi tiap malam aku bisa tidur tenang."

    show dinda sma at pos_tengah with dissolve
    "Bulan lalu, Dinda ngirimin foto pakai seragam putih abu-abu barunya di hari pertama masuk SMA."
    dinda "Kak Raka! Dinda udah resmi anak SMA nih! Semangat juga ya kuliahnya di sana!"
    hide dinda with dissolve

    if tolong_bima:
        "Minggu kemarin, Bima sempat nge-chat—katanya dia udah mulai ikut konseling juga di kampung dan lagi belajar usaha bareng keluarganya."
    else:
        "Kadang aku masih kepikiran kabar Bima di kampung sana. Semoga dia nemu jalan keluar juga."

    centered "{size=+8}{color=#4ade80}{b}ENDING 1: PULIH{/b}{/color}{/size}\n\nBerhenti dari judi online memang nggak gampang dilakukan sendirian.\nTapi kejujuran selalu jadi langkah pertama untuk keluar."

    jump penutup_layar_akhir


label end_bangkit:
    $ catat_node("END_BANGKIT")
    $ catat_ending("BANGKIT")
    $ hud_visible = False
    $ buka_codex("hukum_judol")
    $ buka_codex("lapor_judol")
    $ buka_codex("bantuan_pulih")

    scene cg ending_bangkit with dissolve
    play music "audio/bgm/bgm_santai.ogg" fadein 1.2

    "Aku beneran berhenti. Situsnya udah nggak pernah kubuka lagi sejak hari itu."
    "Tapi hidup nggak otomatis berubah jadi mudah seperti di film."
    "Karena pernah bohong atau telat ngambil keputusan, kepercayaan Ibu dan Sari masih retak. Ibu sekarang masih sering nanya dua kali kalau aku minta sesuatu, dan Sari butuh waktu buat bisa sesantai dulu lagi pas ngobrol denganku."
    "Aku juga terpaksa ngambil cuti kuliah satu semester supaya bisa kerja penuh waktu di toko bangunan buat nutupin sisa utang yang kemarin kubuat sendiri."
    "Tiap gajian, setengah langsung kepotong buat bayar cicilan. Capek? Banget. Malu? Masih, apalagi pas ketemu teman-teman kampus."
    "Tapi setidaknya, tiap bulan angka utangku berkurang, bukan bertambah. Lukanya belum sembuh total, tapi aku udah berhenti nambahin luka baru."

    centered "{size=+8}{color=#fbbf24}{b}ENDING 2: BANGKIT PERLAHAN{/b}{/color}{/size}\n\nPemulihan bukan tombol reset yang langsung menghapus semua akibat.\nTapi berhenti sekarang jauh lebih baik daripada terus menggali lubang."

    jump penutup_layar_akhir


label end_loop:
    $ catat_node("END_LOOP")
    $ catat_ending("LOOP")
    $ hud_visible = False
    $ buka_codex("hukum_judol")
    $ buka_codex("bantuan_pulih")

    scene cg ending_loop with dissolve
    play music "audio/bgm/bgm_tegang.ogg" fadein 1.0

    "Di depan Ibu dan Sari, aku ngangguk mantap dan janji nggak bakal nyentuh situs itu lagi. Mereka pulang dengan sedikit lega."
    "Tapi malamnya... kamar kembali sepi. Jam di pojok kanan atas HP menunjukkan angka 02.04."
    "Aku nggak bisa tidur. Di kepalaku cuma ada satu itungan: utang masih ada, malu masih numpuk, dan rasanya cuma ada satu cara biar semua masalah ini hilang dalam semalam."

    play sound "audio/sfx/sfx_notif.wav"
    "Ada pesan promo masuk ke email cadangan. \"Bonus Kembali Bermain! Klaim saldo gratis sekarang.\""
    "Tanganku bergerak sendiri sebelum kepalaku sempat mikir panjang. Browser incognito kebuka. Password kuketik hafal di luar kepala."

    raka_batin pusing "Lima puluh ribu aja. Cuma buat nutup yang kemarin. Habis dapet, besok pagi beneran berhenti..."

    ## Efek Loop singkat kembali ke adegan slot Bab 2 lalu pecah
    play sound "audio/sfx/sfx_slot_spin.wav"
    scene bg putih with flash_white
    scene bg kos_malam with Dissolve(0.1)
    play sound "audio/sfx/sfx_jackpot.wav"
    "MEGA WIN! Putaran 1 kembali dimulai..."
    play sound "audio/sfx/sfx_glitch.wav"
    scene bg hitam with Dissolve(0.15)

    centered "{size=+8}{color=#f87171}{b}ENDING 3: SATU PUTARAN LAGI{/b}{/color}{/size}\n\n\"Cuma sekali ini lagi\" adalah kalimat paling mahal yang selalu diulang oleh korban judi online."

    jump penutup_layar_akhir


label end_kehilangan:
    $ catat_node("END_KEHILANGAN")
    $ catat_ending("KEHILANGAN")
    $ hud_visible = False
    $ buka_codex("hukum_judol")
    $ buka_codex("bantuan_pulih")

    scene cg ending_kehilangan with dissolve
    play music "audio/bgm/bgm_sedih.wav" fadein 1.2

    "Teror penagih pinjol itu beneran ngeruntuhin semuanya satu per satu."
    "Bukan cuma foto KTP yang nyebar ke kontak dosen dan keluarga—tapi nomor telepon ibu kos dan teman-teman juga ikut diteror tiap hari. Akhirnya aku diminta keluar dari kosan akhir bulan itu juga. Status kuliahku nonaktif karena UKT nggak kebayar dan nilai semester ini jatuh semua."
    "Sari, yang berkali-kali kubohongi, akhirnya bilang kalau dia nggak bisa terus-terusan nolongin orang yang nggak mau jujur sama dirinya sendiri. Pesan terakhirnya cuma singkat: \"Jaga diri baik-baik ya, Ka.\""
    "Di kampung, demi menghentikan teror yang sampai ke tetangga, Ibu terpaksa ngejual perabot rumah dan ngerelain tabungan yang udah beliau kumpulin berbulan-bulan."

    play sound "audio/sfx/sfx_ringtone.wav"
    "Sore itu, pas aku lagi duduk di terminal nunggu bus pulang kampung, ada telepon masuk dari Dinda. Suaranya nggak seceria dulu."

    show dinda sedih at pos_tengah with dissolve
    dinda "Kak Raka... udah mau naik bus ya? Hati-hati di jalan, Kak..."
    dinda "Oh ya, nggak apa-apa kok, Kak. Kata Ibu tahun ini Dinda nggak usah daftar SMA dulu, bantu Ibu jualan kue di rumah aja biar cepet kekumpul lagi."
    hide dinda with dissolve

    "Aku nggak sanggup jawab sepatah kata pun. Cuma bisa dengerin suara adikku di seberang telepon sambil nunduk dalam-dalam."

    centered "{size=+8}{color=#ef4444}{b}ENDING 4: KEHILANGAN{/b}{/color}{/size}\n\nJudi online nggak pernah cuma ngambil uangmu—tapi juga waktu, kepercayaan, dan masa depan orang-orang yang kamu sayang."

    jump penutup_layar_akhir


label end_rahasia:
    $ catat_node("END_RAHASIA")
    $ catat_ending("RAHASIA")
    $ hud_visible = False

    scene bg kos_malam with dissolve
    play music "audio/bgm/bgm_harapan.ogg" fadein 1.2

    "Jempolku berhenti di atas layar, lalu aku pencet tombol hapus chat. HP kutaruh di meja, lampu kamar kumatikan."
    "Malam itu aku tidur nyenyak tanpa kebangun-bangun."

    scene bg kampus with dissolve
    "Besok paginya, aku pinjam komputer lab kampus buat nyelesein tugas bareng Sari. Pelan-pelan aku nambah jam shift di kafe pas akhir pekan. Tiga minggu kemudian, laptopku akhirnya bener juga—nggak langsung baru sih, tapi cukup buat kuliah sampai lulus."

    scene cg ending_rahasia with dissolve
    play music "audio/bgm/bgm_sedih.wav" fadein 1.2

    "Sampai suatu sore pas aku baru pulang kerja, suasana lorong kosan terasa aneh. Pintu kamar Bima terbuka lebar."
    "Kamarnya kosong. Kasurnya digulung, motornya yang biasa parkir di depan udah nggak ada berminggu-minggu. Di daun pintu tertempel kertas putih tulisan tangan ibu kos: \"Nunggak 3 bulan, barang diamankan.\""
    "Aku berdiri diam di depan pintu kamar itu. Di HP-ku, pesan promosi situs slot masih sesekali lewat di kolom komentar media sosial."

    centered "{size=+8}{color=#38bdf8}{b}ENDING RAHASIA: TIDAK PERNAH MULAI{/b}{/color}{/size}\n\nKamu memilih untuk tidak pernah memutar yang pertama.\nTapi Bima tidak seberuntung itu."

    jump penutup_layar_akhir


label penutup_layar_akhir:
    scene bg hitam with dissolve
    call screen buku_kas_screen
    call screen help_official_screen
    return
