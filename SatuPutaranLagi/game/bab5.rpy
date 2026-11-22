## bab5.rpy — BAB 5: TITIK BALIK (Konfrontasi Terakhir)

label bab5:
    $ catat_node("BAB5")

    scene bg kos_siang with dissolve
    play music "audio/bgm/bgm_sedih.wav" fadein 1.0

    "Keesokan paginya. Kamar kosan terasa dingin banget. Aku duduk di pinggir kasur sambil megang HP yang baterainya hampir habis."

    play sound "audio/sfx/sfx_knock.wav"
    sari "Ka... buka pintunya. Ada yang nyariin kamu."

    show ibu khawatir at pos_kiri with dissolve
    show sari serius at pos_kanan with dissolve

    "Pas pintu kubuka, napasku rasanya langsung berhenti."
    "Di depan pintu, berdiri Sari dengan mata sembab... dan di sebelahnya berdiri Ibu. Di tangan kanan Ibu ada tas plastik isi rantang kue basah yang biasa beliau bawa kalau lagi ke kota."

    if bohong_uang_buku:
        show ibu sedih at pos_kiri
        ibu "Ka... kemarin Ibu sempet telepon bagian keuangan kampusmu. Niatnya cuma mau tanya biaya buku praktikum yang kamu bilang itu, biar Ibu bisa nyicil nabung buat semester depan..."
        show ibu kecewa at pos_kiri
        ibu "Tapi kata petugasnya... UKT-mu belum dibayar sama sekali, Nak. Uangnya ke mana, Ka?"
    elif ambil_pinjol:
        show ibu sedih at pos_kiri
        ibu "Kemarin nomor-nomor nggak dikenal kirim foto KTP-mu ke HP Ibu, Nak. Katanya kamu penipu. Sari yang ngasih tahu alamat kosan ini waktu Ibu telepon sambil nangis."
    else:
        show ibu khawatir at pos_kiri
        ibu "Dari suaramu di telepon kemarin, Ibu ngerasa ada yang nggak beres, Nak. Pas Ibu tanya Sari, katanya kamu lagi kena masalah berat. Cerita sama Ibu, Ka..."

    "Nggak ada teriakan. Nggak ada tamparan."
    "Justru tatapan capek dan tangan Ibu yang agak kapalan karena tiap subuh ngadon kue di rumah bikin dadaku perih banget."

    ibu "Ibu nggak pernah nuntut kamu jadi mahasiswa paling hebat, Ka. Ibu cuma pengen kamu jujur. Sebenarnya kamu kenapa?"

    python:
        opsi_akhir = [
            {"id": "JUJUR", "label": "Akui semuanya dengan jujur ke Ibu dan Sari, serahkan HP untuk diblokir total & cari bantuan", "role": "akal"},
            {"id": "TUTUP", "label": "Minta maaf tapi masih nutupin besarnya masalah (\"Cuma khilaf sekali doang Bu\")", "role": "netral"},
        ]
        if dorongan >= 60:
            opsi_akhir.append({"id": "PALSU", "label": "Janji palsu akan berhenti, tapi di hati masih nyimpan niat main diam-diam", "role": "dorongan"})

    call screen bisikan_choice(
        "Jangan cerita semuanya! Kalau mereka tahu habisnya segini, mereka bakal benci banget sama kamu. Bilang aja udah beres, nanti kamu balikin pelan-pelan!",
        "Ini kesempatan terakhirmu buat berhenti bohong, Ka. Jangan hadapi ini sendirian lagi.",
        opsi_akhir,
        default_timeout_id=("PALSU" if dorongan >= 60 else "TUTUP")
    )

    if _return == "JUJUR":
        $ jujur_ke_ibu = True
        $ hapus_aplikasi = True
        $ ubah_stat(dor_d=-15, ibu_d=10)
        raka terpuruk "Maafin Raka, Bu... Raka salah. Duitnya habis buat judi online. Raka bodoh banget mikir bisa menang gampang..."
        raka terpuruk "Ini HP Raka, Bu, Sar. Tolong bantu blokir semuanya. Raka nggak kuat kalau nahan sendirian."

    elif _return == "TUTUP":
        $ jujur_ke_ibu = False
        $ jumlah_bohong += 1
        $ ubah_stat(ibu_d=-10)
        raka pusing "Maaf, Bu... Raka cuma khilaf sekali doang buat servis laptop. Sisanya udah aman kok, Ibu nggak usah khawatir."
        show sari kecewa at pos_kanan
        sari "Ka... bahkan di depan Ibu sendiri kamu masih belum mau cerita semuanya?"

    else:
        $ jujur_ke_ibu = False
        $ jumlah_bohong += 1
        $ ubah_stat(dor_d=15)
        raka normal "Iya, Bu, Raka janji nggak bakal buka situs itu lagi. Beneran. Udah Raka hapus kok semuanya."
        raka_batin pusing "Cuma perlu nunggu semuanya tenang sebentar... habis itu aku cari modal sekali lagi buat balikin semuanya."

    hide ibu with dissolve
    hide sari with dissolve
    jump penentuan_ending
