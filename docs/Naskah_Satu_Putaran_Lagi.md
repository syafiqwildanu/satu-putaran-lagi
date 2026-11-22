# Naskah Lengkap: "SATU PUTARAN LAGI"
### Visual Novel Edukasi Bahaya Judi Online (Judol)

> **Catatan Gaya Bahasa untuk Tim & Pengisi Suara:**
> Naskah ini sengaja **menghindari bahasa baku yang kaku** (seperti *saya, anda, mengapa, apakah, baiklah*) kecuali untuk pesan sistem, notifikasi formal, atau chat penagih pinjol yang memang bernada dingin/mengintimidasi. Setiap tokoh punya cara ngomong sendiri yang disesuaikan dengan suasana adegannya:
> - **Raka:** Santai, apa adanya, gaya anak rantau (*aku, gak/nggak, udah, aja, banget, pusing, duit*). Saat mulai kecanduan dan panik di Bab 3–4, kalimatnya makin pendek, terburu-buru, dan gelisah.
> - **Bima:** Gaya anak kos tengil dan heboh di awal (*gue–lo, bro, buset, gila, cuan, modal receh*). Di Bab 4 pas kedoknya kebongkar, nadanya turun drastis: serak, capek, dan nyesel.
> - **Sari:** Hangat, ceplas-ceplos, peduli (*aku–kamu, Ka, parah sih, jangan aneh-aneh*). Kalau kecewa, nggak teriak-teriak, tapi kalimatnya dingin dan singkat.
> - **Ibu:** Lembut, sederhana, khas ibu di kampung (*Nak, Ibu tuh cuma..., jangan telat makan*). Pas kecewa di Bab 5, nadanya pelan dan nyesek.
> - **Dinda:** Polos, ceria, semangat khas anak baru mau masuk SMA (*Kak Raka!, Ih seriusan?, nanti Dinda...*).
> - **Admin "Gacor":** Bahasa promosi palsu sok akrab (*Bossku, Kak, auto cuan, jam hoki, jangan ketinggalan*).
> - **Debt Collector (DC) Pinjol:** Kasar, dingin, menekan, kalimat pendek dan ngancem (*Anda, jatuh tempo, sebar data*).
> - **Suara Batin (Bisikan):** **Dorongan** membujuk halus dan licik; **Akal Sehat** mengingatkan kenyataan secara singkat.

---

## Panduan Tag Teknis di Naskah
- `[BG: nama_bg]` — Pergantian latar belakang (8 latar utama + UI khusus).
- `[BGM: nama_bgm]` / `[SFX: nama_sfx]` — Musik latar dan efek suara.
- `[SPRITE: Karakter (ekspresi)]` — Sprite karakter yang tampil di layar.
- `[UI HP: ...]` — Tampilan antarmuka HP Raka (Chat / E-Wallet / Pinjol / Notifikasi).
- `[MINI-GAME: ...]` — Masuk ke mesin slot fiktif **GACOR88**.
- `[BISIKAN: level]` — Pilihan dipengaruhi stat `dorongan` (tombol mengecil/memudar/timer).
- `[CODEX: Judul Entri]` — Membuka entri ensiklopedia otomatis + notifikasi kecil.
- `[NOTIF KONSEKUENSI: "..."]` — Notifikasi tertunda di pojok kanan atas.
- `[STAT: ...]` / `[FLAG: ...]` — Perubahan variabel Ren'Py.

**Nilai Awal Stat:**
`saldo = 850.000` · `stres = 20` · `trust_ibu = 80` · `trust_sari = 70` · `akademik = 70` · `dorongan = 0` *(tersembunyi)*  
**Penghitung:** `total_deposit = 0` · `total_menang = 0` · `utang_pinjol = 0` · `jam_begadang = 0` · `jumlah_bohong = 0`

---

## PROLOG: PERINGATAN KONTEN (`CONTENT_WARNING`)

`[BG: layar_hitam]` · `[BGM: none]`

> **TEKS DI LAYAR:**
> Game ini adalah karya fiksi edukatif tentang bahaya judi online, tekanan psikologis, dan jeratan pinjaman online.
> Tidak ada uang nyata yang digunakan, dan seluruh situs maupun aplikasi di dalam game ini bersifat fiktif.
> Kalau kamu atau orang terdekatmu sedang mengalami kecanduan judi, informasi layanan bantuan tersedia di bagian akhir permainan.

*(Tombol: **Mulai Cerita**)*

---

## BAB 1: HIDUP BIASA

### Scene 1.1 — Sore di Kafe (`BAB1_S1`)
`[BG: bg_kafe]` · `[BGM: bgm_santai]` · `[SFX: ambient kafe, suara cangkir dan mesin kopi]`

**NARASI**  
Jam lima sore. Bau kopi gosong bercampur sama suara blender yang akhirnya berhenti bunyi. Shift part-time-ku hari ini kelar juga.  
Pegel sih di kaki, tapi lumayan lah—barusan Mas Ardi udah transfer gaji mingguan ke e-wallet.

**MAS ARDI (Offscreen)**  
"Ka, meja tiga tadi beres semua ya? Mantap. Minggu depan jamnya sama kayak biasa, kalau butuh lembur kabarin aja."

**RAKA**  
"Siap, Mas. Duluan ya, mau langsung balik ngejar tugas."

`[SFX: sfx_notif]`  
Baru juga keluar pintu kafe, HP di saku getar dua kali.

`[UI HP: CHAT MASUK]`

> **Ibu** *(Ikon Hati: 80%)*  
> **Ibu:** Nak, udah pulang kerja? Jangan lupa makan ya, jangan mi instan terus.  
> **Ibu:** Alhamdulillah kue bolu Ibu hari ini habis semua di warung. Minggu depan insyaallah Ibu kirim buat UKT ya, Ka.

> **Dinda**  
> **Dinda:** Kak Raka!! Minggu depan Dinda udah mulai daftar ulang SMA nih 😆  
> **Dinda:** Nanti kalau Kakak pulang pas libur, ajarin Dinda naik motor ya! Janji lho!

**PILIHAN BALAS CHAT:**
1. **Balas panjang dan hangat ke Ibu & Dinda**
   - *(Chat Raka ke Ibu):* "Udah beres shift, Bu. Alhamdulillah kuenya laris! Ibu juga jangan terlalu capek ya, nanti Raka sisihin gaji buat bantu dikit."
   - *(Chat Raka ke Dinda):* "Siap bos kecil! Belajar yang bener dulu, nanti Kakak beliin buku tulis pas balik."
   - `[STAT: trust_ibu +5, stres -5]`
2. **Balas singkat aja biar cepat jalan**
   - *(Chat Raka ke Ibu):* "Udah Bu, aman. Raka lagi di jalan balik ke kosan, ada tugas deadline."
   - *(Chat Raka ke Dinda):* "Iya Din, siap. Nanti dikabarin ya."
   - `[STAT: trust_ibu +0]`

**NARASI**  
Saldoku di e-wallet sekarang **Rp850.000**. Cukup lah buat makan sampai akhir bulan, asal nggak jajan aneh-aneh dan nggak ada kejadian mendadak.  
Masalahnya, hidup mahasiswa rantau itu jarang banget sepi dari kata "mendadak".

---

### Scene 1.2 — Laptop Mati Total (`BAB1_S2`)
`[BG: bg_jalan]` → `[BG: bg_kos_siang]` · `[BGM: bgm_santai]` → *(berhenti mendadak)*

**NARASI**  
Sampai di kosan, aku langsung buka tas dan nyalain laptop. Malam ini giliran aku ngerapihin slide presentasi kelompok bareng Sari buat besok pagi.  
Baru aja buka file tugas—

`[SFX: sfx_glitch]` *(layar berkedip)*

**RAKA**  
"Lah? Kok layarnya bergaris?"

`[SFX: klik mati total]` · `[BGM: bgm_tegang (pelan)]`

**NARASI**  
Layar laptop langsung gelap. Pas tombol power dipencet lagi, lampu indikatornya cuma kedip sebentar terus mati. Dari sela-sela keyboard kecium bau hangat yang nggak enak.  
Tanganku langsung dingin. Aku foto kondisinya, terus kirim ke Mas Dedi, tukang servis langganan dekat kampus.

`[UI HP: CHAT MASUK]`

> **Servis Laptop Mas Dedi**  
> **Mas Dedi:** Wah ini kena IC power sama fleksibelnya, Ka. Kalau mau bener dan awet lagi, kisaran 1,2 juta. Paling cepet 3 hari.

**RAKA** *(dalam hati)*  
Satu juta dua ratus...  
Aku buka e-wallet. Angka **Rp850.000** di layar rasanya kayak ngejek. Ini aja belum dipotong uang makan tiga minggu ke depan. Mau minta ke Ibu? Ibu aja lagi ngumpulin duit kue buat UKT sama masuk sekolahnya Dinda. Nggak mungkin banget.

---

### Scene 1.3 — Pagi di Kampus (`BAB1_S3`)
`[BG: bg_kampus]` · `[BGM: bgm_santai]` · `[SPRITE: Sari (khawatir)]`

**NARASI**  
Pagi-pagi di koridor kampus, mata rasanya sepet karena semalaman ngerapihin slide lewat HP. Untung Sari dateng lebih awal.

**SARI** *(ekspresi: cemas)*  
"Ka! Mukamu kusut banget, kayak baju nggak disetrika seminggu. Udah beres kan bagian kita?"

**RAKA**  
"Udah, Sar. Tinggal pindahin ke flashdisk aja, semalam ngeditnya di HP soalnya."

**SARI** *(ekspresi: kaget)*  
"Hah, di HP? Emangnya laptopmu kenapa?"

**PILIHAN:**
1. **Cerita jujur soal laptop rusak dan lagi pusing mikirin biaya servisnya**
   - **RAKA:** "Mati total semalam, Sar. Katanya kena IC, servisnya sejuta dua ratus. Padahal duitku tinggal delapan ratus lima puluh, itu pun buat makan sebulan."
   - **SARI** *(ekspresi: serius)*: "Aduh, parah banget... Ya udah, sementara ini kalau ada tugas kelompok pake punyaku dulu aja. Jangan sampe kamu nyari pinjaman aneh-aneh atau nekat ya, Ka. Nanti malah makin runyam."
   - `[STAT: trust_sari +10, stres -5]` · `[FLAG: curhat_sari_bab1 = True]`
   - `[NOTIF KONSEKUENSI: "Sari akan mengingat ini."]`
2. **Tutupin aja, nggak enak ngeluh terus**
   - **RAKA:** "Nggak kenapa-napa kok, cuma lagi error dikit aja Windows-nya. Nanti malem juga udah bener lagi, aman lah."
   - **SARI** *(ekspresi: bingung)*: "Oh... ya udah deh. Tapi kalau butuh bantuan bilang aja ya, jangan sok kuat."
   - `[STAT: jumlah_bohong +1, stres +5]`

---

### Scene 1.4 — Godaan Pertama di Kamar Kos (`BAB1_S4`)
`[BG: bg_kos_malam]` · `[BGM: bgm_santai]` · `[SFX: ambient malam]`

**NARASI**  
Malemnya, kamar kosan terasa pengap. Tugas udah beres pakai komputer lab tadi siang, tapi kepala masih penuh sama angka 1,2 juta.  
Buat ngilangin penat, aku buka live streaming game di HP.

`[SFX: suara streamer dari HP]`  
Baru sepuluh menit nonton, di bagian bawah layar si streamer muncul banner berkedip warna emas: **"GACOR88 — DEPOSIT 50RB AUTO JADI JUTAAN!"**  
Di kolom komentar, puluhan akun nyepam hal yang sama: *"Gue baru WD 3 juta bang, makasih link-nya!"*

**RAKA** *(dalam hati)*  
Streamer gede aja masang iklannya, masa iya nipu semua? Eh... tapi ah, paling cuma iklan settingan.

`[SFX: sfx_knock]` *(pintu diketuk semangat)* · `[BGM: bgm_ceria]`

**BIMA (Offscreen)**  
"Ka! Woi, buka pintunya! Gue bawa martabak nih, masih anget!"

`[SPRITE: Bima (tengil)]`

**NARASI**  
Pintu kubuka, dan Bima—anak kos sebelah—langsung nyengir lebar sambil ngacungin kotak martabak keju cokelat. Tumben banget anak ini traktir-traktir, biasanya akhir bulan aja ngutang mi instan.

**RAKA**  
"Wah, kesambet apa lo, Bim? Baru gajian dari ortu?"

**BIMA** *(ekspresi: senyum bangga)*  
"Ortu apaan. Nih, liat sendiri."

**NARASI**  
Bima nyodorin layar HP-nya ke depan mukaku. Di aplikasi e-wallet-nya, tertera angka yang bikin mataku langsung melek: **Rp2.150.000**.

**RAKA**  
"Buset... duit apaan tuh?"

**BIMA** *(ekspresi: tengil)*  
"Modal gocap doang, Ka! Baru sejam lalu gue main bentar, eh langsung dikasih. Barusan sejuta udah gue tarik buat bayar cicilan, sisanya buat beli martabak ini. Santai banget."

**RAKA**  
"Main apaan? Slot yang di iklan-iklan itu? Ah, bukannya itu ujung-ujungnya bohongan ya, Bim?"

**BIMA** *(ekspresi: ketawa santai)*  
"Yaelah, lo tuh kebanyakan mikir. Yang kalah tuh yang serakah nggak tahu jam mainnya. Nih, udah gue kirim link situsnya ke WA lo. Ada bonus member baru 100% lagi. Cobain aja gocap, rugi juga paling seharga dua porsi nasi padang."

`[SFX: sfx_notif]` · `[BGM: bgm_tegang (pelan)]`

**NARASI**  
Bima balik ke kamarnya sambil nyanyi pelan. Aku duduk sendirian di tepi kasur, natap pesan masuk dari Bima di layar HP: sebuah tautan bernama `gacor88-vip.xyz`.  
Di kepalaku, suara Mas Dedi soal servis laptop 1,2 juta dan foto martabak Bima tadi muter barengan.

**PILIHAN KUNCI BAB 1:**
1. **Klik link dari Bima, penasaran mau coba Rp50.000 aja**
   - **RAKA** *(dalam hati)*: "Cuma lima puluh ribu. Sekali nyoba doang buat tau rasanya, kalau kalah ya udah langsung stop."
   - `[FLAG: klik_link = True]` · `[STAT: dorongan +10]` → **Lanjut ke BAB 2 (`BAB2_S1`)**
2. **Tanya pendapat Sari dulu lewat chat sebelum ngeklik**
   - *(Raka nge-chat Sari tentang Bima yang pamer menang slot dari modal Rp50.000).*
   - `[UI HP: CHAT SARI]`
   - **Sari:** "Ka, jangan gila! Sepupuku tahun lalu hampir DO gara-gara begituan. Yang dipamerin orang-orang itu cuma awalnya doang biar kita kepancing. Hapus aja link-nya, Ka, sumpah."
   - **SUB-PILIHAN:**
     - **2a. Percaya sama Sari, hapus chat link dari Bima** → `[FLAG: klik_link = False]` → **Lanjut ke ENDING RAHASIA (`END_RAHASIA`)**
     - **2b. "Sari cuma parno. Aku nggak bakal separah sepupunya kok, nyoba 50rb doang."** → `[FLAG: klik_link = True]` · `[STAT: dorongan +10, trust_sari -5]` → **Lanjut ke BAB 2 (`BAB2_S1`)**
3. **Tolak mentah-mentah, blokir link, dan matiin HP buat tidur**
   - **RAKA** *(dalam hati)*: "Nggak deh. Duit segitu aja masih susah nyarinya, masa mau dibuang ke hal nggak jelas."
   - `[FLAG: klik_link = False]` → **Lanjut ke ENDING RAHASIA (`END_RAHASIA`)**

---

## ENDING RAHASIA: TIDAK PERNAH MULAI (`END_RAHASIA`)

`[BG: bg_kos_malam]` → `[BG: bg_kampus]` · `[BGM: bgm_harapan]`

**NARASI**  
Jempolku berhenti di atas layar, lalu aku pencet tombol hapus chat. HP kutaruh di meja, lampu kamar kumatikan.  
Malam itu aku tidur nyenyak tanpa kebangun-bangun.

Besok paginya, aku pinjam komputer lab kampus buat nyelesein tugas. Pelan-pelan aku nambah jam shift di kafe pas akhir pekan. Tiga minggu kemudian, laptopku akhirnya bener juga—nggak langsung baru sih, tapi cukup buat kuliah sampai lulus.

`[BG: bg_kos_siang]` · `[BGM: bgm_sedih (pelan)]`

**NARASI**  
Sampai suatu sore pas aku baru pulang kerja, suasana lorong kosan terasa aneh. Pintu kamar Bima terbuka lebar.  
Kamarnya kosong. Kasurnya digulung, motornya yang biasa parkir di depan udah nggak ada berminggu-minggu. Di daun pintu tertempel kertas putih tulisan tangan ibu kos: *"Nunggak 3 bulan, barang diamankan."*

Aku berdiri diam di depan pintu kamar itu. Di HP-ku, pesan promosi situs slot masih sesekali lewat di kolom komentar media sosial.

> **TEKS DI LAYAR:**  
> **🌟 ENDING RAHASIA: TIDAK PERNAH MULAI**  
> *Kamu memilih untuk tidak pernah memutar yang pertama.*  
> *Tapi Bima tidak seberuntung itu.*

*(Lanjut ke **Buku Kas** — Rugi Bersih: Rp0 — lalu **Galeri Ending**)*

---

## BAB 2: KEMENANGAN PERTAMA

### Scene 2.1 — Mesin Warna-Warni (`BAB2_S1`)
`[BG: bg_kos_malam]` · `[BGM: bgm_tegang]`

**NARASI**  
Tanganku agak bergetar pas link itu kebuka. Tampilannya nggak kelihatan seram sama sekali—malah meriah banget, penuh warna ungu, emas, dan maskot kakek-kakek senyum ramah. Di pojok atas ada tulisan besar menyala:  
**"🔥 RTP LIVE HARI INI: 98,4% — LAGI GACOR!"**

`[CODEX: RTP (Return to Player)]`

**RAKA** *(dalam hati)*  
98 persen? Berarti peluang baliknya gede dong. Ya udah, masukin lima puluh ribu aja. Anggap aja jajan.

`[SFX: sfx_notif]` *(E-wallet terpotong Rp50.000)*  
`[STAT: saldo -50.000, total_deposit +50.000, dorongan +5]`

`[MINI-GAME: SLOT GACOR88 — SESI 1]`

- **PUTARAN 1 (Taruhan Rp10.000):**  
  `[SFX: sfx_slot_spin]` ... Gulungan berhenti satu per satu: 🍒 - 🍒 - 🍒!  
  `[SFX: sfx_jackpot]` *(Layar kilat emas! Koin jatuh berhamburan!)*  
  **"MEGA WIN! +Rp30.000!"**  
  **RAKA:** "Eh?! Beneran langsung balik tiga kali lipat?!"
- **PUTARAN 2 (Taruhan Rp20.000):**  
  `[SFX: sfx_slot_spin]` ... 💎 - 💎 - 💎!  
  `[SFX: sfx_jackpot]`  
  **"SUPER WIN! +Rp80.000!"**  
  **RAKA:** "Gila... gampang banget pencet doang dapet delapan puluh ribu!"
- **PUTARAN 3 (Taruhan Rp50.000):**  
  `[SFX: sfx_slot_spin]` ... 7️⃣ - 7️⃣ - 7️⃣!  
  `[SFX: sfx_jackpot]` *(Musik meriah, efek kembang api!)*  
  **"SENSATIONAL! +Rp250.000!"**

`[CODEX: Beginner's Luck Buatan]`

**NARASI**  
Jantungku berdebar kencang banget, rasanya hangat sampai ke ujung jari. Dari modal gocap, sekarang saldo di layar udah **Rp350.000**! Baru lima menit, ini setara gaji tiga kali nge-shift di kafe.

`[BISIKAN: Level 1 (Dorongan ~15 — Tombol masih normal)]`  
😈 **Dorongan:** *"Liat tuh, lagi gacor banget! Sekali lagi aja, siapa tau langsung dapet buat servis laptop malam ini!"*  
😇 **Akal Sehat:** *"Tarik aja sekarang, Ka. Udah untung tiga ratus ribu, jangan serakah."*

**PILIHAN:**
1. **Tarik dana (Withdraw) Rp300.000 sekarang dan tutup situs**
   - **RAKA:** "Oke, cukup. Tarik dulu biar aman, sisain dikit."
   - `[SFX: sfx_notif]` *(Uang masuk ke e-wallet!)*
   - `[STAT: saldo +300.000, total_menang +300.000, dorongan +5]`
   - **NARASI:** Beneran masuk ke e-wallet-ku. Aku senyum sendiri di kasur. Ternyata segampang ini ya dapet duit tambahan...
2. **Putar terus mumpung mesinnya lagi panas!**
   - **RAKA:** "Tanggung ah, naikkin taruhan dikit biar langsung sejuta!"
   - **PUTARAN 4, 5, 6:**  
     `[SFX: sfx_slot_spin]` → 7️⃣ - 7️⃣ - *(simbol ketiga lewat tipis satu baris!)* → `[SFX: sfx_nearmiss]` *(layar bergetar ringan)*.  
     **RAKA:** "Aduh! Kurang satu doang! Dikit lagi tuh!"  
     `[CODEX: Efek Near-Miss]`  
     Tanpa sadar jempolku terus mencet tombol *Spin*. Menang kecil sekali (+Rp50.000, tapi efeknya tetep dibuat meriah seolah menang gede), lalu kalah berturut-turut sampai saldo Rp350.000 itu ludes nggak bersisa.
   - `[STAT: total_menang +50.000, dorongan +15, stres +10]`
   - **RAKA:** "Kok... langsung habis? Padahal tadi udah dapet tiga ratus ribu..."

---

### Scene 2.2 — Jam 2 Pagi (`BAB2_S2`)
`[BG: bg_kamar_gelap]` · `[BGM: bgm_tegang]` · `[SFX: sfx_notif, sfx_vibrate]`

**NARASI**  
Jam 02.14 dini hari. Lampu kamar udah mati dari tadi, tapi mataku masih melek natap langit-langit. Di kepalaku masih kebayang jelas suara *tring!* koin jatuh dan simbol tujuh yang nyaris sejajar.

Tiba-tiba HP di sebelah bantal bunyi. Ada DM masuk dari akun berlogo mahkota emas.

`[UI HP: DM ADMIN GACOR]`

> **Admin GACOR88_Official**  
> Halo Bossku Raka! 👑 Akun kamu lagi terpilih dapet **BONUS DEPOSIT 100%** khusus jam hoki **02.00 – 03.00 WIB**!  
> Info dari pusat, malam ini pola gacor lagi turun deras. Jangan sampai ketinggalan ya Kak, mumpung saldo server lagi kebuka! 🔥💸

`[CODEX: Bonus Deposit & Jam Gacor]`

`[BISIKAN: Level 1 (Dorongan ~20–30 — Tombol "Main lagi" mulai sedikit berkedip)]`  
😈 **Dorongan:** *"Jam hoki nih, bonusnya dobel lagi. Masuk seratus ribu langsung jadi dua ratus. Sayang banget kalau dilewatin!"*  
😇 **Akal Sehat:** *"Udah jam dua pagi, Ka. Besok kuliah jam delapan."*

**PILIHAN:**
1. **Deposit Rp100.000 dan ikuti "jam hoki"**
   - **RAKA:** "Cuma seratus ribu, dapet bonusnya seratus ribu juga. Sekali ini doang habis itu tidur."
   - `[STAT: saldo -100.000, total_deposit +100.000, jam_begadang +3, dorongan +20, stres +10]`
   - **NARASI:** Jam 02.15 jadi jam 03.30. Putaran pertama sempat menang Rp40.000 dengan efek kembang api yang sama, bikin aku makin yakin. Sepuluh menit kemudian, Rp200.000 itu habis tak berbekas. Aku baru merem pas azan subuh hampir bunyi.
2. **Abaikan DM, paksa taruh HP dan tidur**
   - **RAKA:** "Nggak, besok pagi ada kelas. Tidur, Ka, tidur."
   - `[STAT: stres +5, dorongan +5]`
   - **NARASI:** HP kubalik ke kasur. Tapi butuh sejam lebih buat merem karena di kepala terus kepikiran satu hal: *kalau tadi aku pasang seratus ribu pas jam dua, dapet berapa ya?*

---

### Scene 2.3 — Satu Minggu Kemudian (`BAB2_S3`)
`[BG: bg_kampus]` · `[BGM: bgm_santai (agak lambat)]` · `[SPRITE: Sari (khawatir)]`

**NARASI**  
Seminggu berlalu. Awalnya aku yakin bisa ngendaliin diri. Tapi entah kenapa, tiap lagi bengong, tiap nunggu pesanan di kafe, atau tiap sebelum tidur, jempolku selalu aja balik buka situs itu.  
Lima puluh ribu. Tiga puluh ribu. Lima puluh ribu lagi. Nggak kerasa, riwayat transfer e-wallet udah penuh sama kode top-up. Tugas mingguan kemarin juga kelewat deadline karena ketiduran pagi.

`[STAT: akademik -10, saldo -350.000 (atau sisa ~Rp280.000), total_deposit +350.000, total_menang +50.000, dorongan +10]`  
*(Catatan sistem: Jika saldo turun di bawah Rp100.000 akibat cabang sebelumnya, diset minimal sisa Rp80.000 untuk uang makan minggu ini).*

**SARI** *(ekspresi: khawatir)*  
"Ka, kamu nggak apa-apa? Tadi pas Pak Hendra manggil absen, kamu bengong aja liatin HP di bawah meja. Mata kamu juga merah banget."

**RAKA**  
"Eh? Iya, Sar... agak pusing dikit."

**SARI** *(ekspresi: serius)*  
"Kamu beneran oke nggak sih? Seminggu ini susah banget diajak ngobrol, tiap diajak makan bareng juga bilangnya nggak lapar melulu."

**PILIHAN:**
1. **Ngeles soal kerjaan kafe**
   - **RAKA:** "Cuma kebanyakan ambil lembur di kafe aja kok, Sar. Biar cepet kekumpul buat servis laptop."
   - **SARI** *(ekspresi: bingung)*: "Masa lembur tiap hari? Ya udah deh... jangan sampe sakit tapi."
   - `[STAT: jumlah_bohong +1, trust_sari -5]`
2. **Jawab ketus karena lagi sensitif**
   - **RAKA:** "Udah ah, Sar, aku cuma kurang tidur doang. Nggak usah terlalu ngurusin semua deh, aku bisa ngatur diri sendiri."
   - **SARI** *(ekspresi: kaget → sedih)*: "...Oh. Maaf deh kalau aku kelihatan ikut campur. Aku cuma khawatir."
   - `[STAT: trust_sari -15, stres +5]`
3. **Jujur dikit soal pusing duit**
   - **RAKA:** "Jujur agak mumet aja mikirin duit, Sar. Pengeluaran lagi numpuk banget."
   - *(Jika `curhat_sari_bab1 == True`):* **SARI** *(ekspresi: curiga)*: "Ka... kamu nggak lagi nyari uang instan yang aneh-aneh kan? Kemarin aku nggak sengaja liat layar HP-mu nyala warna-warni kayak game gituan soalnya."
   - **RAKA:** "Nggak lah, cuma scroll video doang." *(mengalihkan pandangan)*
   - `[STAT: trust_sari +5, jumlah_bohong +1 (jika curhat_sari_bab1)]`

---

## BAB 3: KEJAR KEKALAHAN

### Scene 3.1 — Uang Amanat Ibu (`BAB3_S1`)
`[BG: bg_kos_malam]` · `[BGM: bgm_tegang]` · `[SFX: sfx_notif]`

**NARASI**  
Kamis malam. Perut bunyi, tapi saldo e-wallet tinggal cukup buat beli nasi telur dua kali. Besok udah harus bayar kosan atau uang makan minggu depan nggak ada.

`[UI HP: CHAT MASUK]`

> **Ibu** *(Ikon Hati: cek trust_ibu)*  
> **Ibu:** Nak, ini baru Ibu transfer **Rp2.500.000** buat bayar UKT semester ini ya.  
> **Ibu:** Maaf ya agak malem, tadi nunggu setoran kue dari warung depan dulu. Besok langsung dibayarin ke bank atau portal kampus ya, Nak, biar nggak kena denda.

`[STAT: saldo +2.500.000]`

**NARASI**  
Layar e-wallet langsung berubah jadi hijau terang. Dua juta lima ratus ribu rupiah.  
Tapi begitu aku liat rincian riwayatku minggu ini... total uang yang udah hilang dari dompetku gara-gara "iseng lima puluh ribu" ternyata hampir sejuta.

`[BG: bg_kamar_gelap]`  
Lampu kamar udah kumatikan, tapi layar HP di tanganku nyala paling terang. Di kepalaku muncul itung-itungan yang terasa masuk akal banget.

**RAKA** *(dalam hati)*  
Kalau UKT dibayar sekarang, aku pegang duit tinggal puluhan ribu. Nggak cukup buat makan sampai akhir bulan, laptop juga masih mati.  
Tapi... aku udah kalah hampir sepuluh kali berturut-turut kemarin. Secara logika, peluang menangnya pasti udah deket banget dong? Masa iya kalah terus?  
Kalau aku pakai **Rp500.000** aja dari uang ini... sekali dapet 5x lipat, uang UKT balik utuh, uang makanku juga aman!

`[CODEX: Chasing Losses]` · `[CODEX: Gambler's Fallacy]`

`[BISIKAN: Level 2 (Dorongan ~35–55 — Tombol "Pakai 500rb" lebih besar dan berkedip)]`  
😈 **Dorongan:** *"Cuma pinjam sebentar kok, bukan nyuri! Kalah sepuluh kali itu tandanya mesinnya udah mau muntahin jackpot!"*  
😇 **Akal Sehat:** *"Itu duit Ibu bangun jam tiga pagi ngadon kue, Ka. Kalau hilang, kamu mau bilang apa?"*

**PILIHAN KUNCI:**
1. **Pakai Rp500.000 dari uang UKT buat "balikin modal"**
   - **RAKA:** "Sebentar doang. Menang langsung kubalikin, langsung kubayar UKT-nya."
   - `[FLAG: pakai_uang_ukt = True]` · `[STAT: saldo -500.000, total_deposit +500.000, dorongan +20, stres +15, jam_begadang +3]`
   - `[NOTIF KONSEKUENSI: "Ibu akan mengingat ini."]`
   - `[MINI-GAME: SLOT GACOR88 — SESI KEJAR KEKALAHAN]`  
     Putaran 7: Kalah.  
     Putaran 8: **NEAR-MISS!** *(dua simbol jackpot keluar, satu meleset).* `[SFX: sfx_nearmiss]`  
     Putaran 9: Menang kecil **+Rp120.000** *(tapi efeknya tetap meriah seperti jackpot!)*. **RAKA:** "Tuh kan, udah mulai naik!"  
     Putaran 10–12: Kalah, kalah, kalah. Lima ratus ribu habis dalam dua puluh menit.
   - **NARASI:** Dadaku sesak, tenggorokan kering. *Masa iya hilang? Nggak mungkin!* Uang UKT-nya sekarang tinggal dua juta—kalau aku nggak balikin sekarang, besok tetap nggak bakal bisa dibayar!  
     Dengan tangan gemetar dan keringat dingin, aku transfer **Rp1.000.000 lagi** dari uang UKT.
   - `[STAT: saldo -1.000.000, total_deposit +1.000.000, dorongan +15, stres +15]`
   - **NARASI:** Jam tiga pagi. Satu juta itu ikut lenyap. Yang tersisa di rekening cuma satu juta, nggak cukup buat bayar UKT, nggak cukup buat nutup apa-apa.
2. **Tahan tangan, tutup browser, langsung chat Sari minta ditemani belajar**
   - **RAKA:** "Nggak, gila kali aku pakai uang UKT. Jangan disentuh!"
   - `[STAT: stres +10, dorongan -10, trust_sari +5]`
   - **NARASI:** Aku buru-buru tutup browser dan nge-chat Sari, nanya soal materi ujian minggu depan. Kepala rasanya berat banget pengen buka situs itu lagi, tapi untungnya Sari balas cepet dan ngajak diskusi sampai mataku akhirnya ketiduran.
3. **Hapus akun, hapus bookmark, dan blokir situs GACOR88 sekarang juga**
   - **RAKA:** "Cukup, Ka. Kalau dibiarin, lama-lama uang Ibu beneran habis."
   - `[FLAG: hapus_aplikasi = True]` · `[STAT: dorongan -20, stres +15]`
   - **NARASI:** Rasanya kayak ada yang narik tanganku buat batalin niat. Jantung berdebar, keringat dingin keluar—tapi tombol blokir akhirnya kupencet juga.

---

### Scene 3.2 — Telepon dari Kampung (`BAB3_S2`)
`[BG: bg_kos_siang]` · `[BGM: bgm_sedih]` · `[SFX: sfx_ringtone]`

**NARASI**  
Pagi harinya, HP bunyi pas aku lagi bengong di tepi kasur. Nama **Ibu** muncul di layar.  
*(Jika `pakai_uang_ukt == False`):* Pagi tadi aku udah langsung bayar UKT Rp2.500.000 lewat mobile banking. Saldoku sekarang tinggal Rp80.000, tapi setidaknya urusan kuliah aman.

**RAKA (di telepon)**  
"Halo, Bu..."

**IBU (di telepon)**  
*"Halo, Nak. Gimana, UKT-nya udah dibayar?"*

---

#### *Cabang Dialog A: Jika `pakai_uang_ukt == False` (UKT Sudah Lunas)*
- **RAKA:** "Udah barusan, Bu. Ini buktinya lagi Raka kirim ke WA Ibu ya."
- **IBU:** *"Alhamdulillah... lega Ibu dengernya. Suaramu kok agak serak, Nak? Jangan kecapekan kerja di kafe ya. Ini Dinda mau ngomong katanya."*
- **DINDA:** *"Kak Raka! Nanti kalau Dinda udah diterima di SMA, Kakak pulang ya!"*
- `[STAT: trust_ibu +10, stres -5]`
- **NARASI:** Tutup telepon, senyumku langsung ilang pas liat isi dompet dan e-wallet: tinggal puluhan ribu buat hidup berminggu-minggu ke depan, sementara duit yang udah habis di slot tetap nggak balik.

---

#### *Cabang Dialog B: Jika `pakai_uang_ukt == True` (Uang UKT Sudah Terpakai)*
**NARASI**  
Perutku langsung melilit. Mulutku kering banget.

**PILIHAN:**
1. **Bohong soal biaya buku praktikum**
   - **RAKA:** "Uangnya udah masuk, Bu, cuma... tadi ternyata ada tambahan biaya buku praktikum sama modul lab yang harus dibayar juga minggu ini, jadi belum sempet cetak struk lunasnya."
   - **IBU:** *"Loh, ada biaya tambahan lagi? Berapa emangnya, Nak? Ibu belum ada pegangan lagi minggu ini..."*
   - **RAKA:** "Nggak usah dipikirin, Bu, nanti Raka atur dari gaji kafe kok. Ibu nggak usah kirim lagi ya."
   - `[SFX: sfx_consequence]` · `[FLAG: bohong_uang_buku = True]` · `[STAT: jumlah_bohong +1, trust_ibu -10, stres +10]`
   - `[NOTIF KONSEKUENSI: "Ibu akan mengingat ini."]`
2. **Ngeles bilang portal kampus error**
   - **RAKA:** "Ini lagi diurus, Bu. Dari tadi pagi portal pembayaran kampusnya error terus, nggak bisa login. Besok paling baru normal."
   - **IBU:** *"Oh gitu... ya udah, nanti kalau udah berhasil langsung kabarin Ibu ya, Nak. Jangan ditunda-tunda."*
   - `[SFX: sfx_consequence]` · `[STAT: jumlah_bohong +1, trust_ibu -10, stres +15]`
3. **Ngaku sebagian bahwa uangnya kepakai**
   - **RAKA:** "Bu... maaf. Uangnya baru kepakai sebagian buat benerin laptop tugas yang mati total kemarin. Sisanya nanti Raka tambahin dari gaji kafe."
   - **IBU** *(terdiam dua detik)*: *"...Kok nggak bilang Ibu dulu, Nak? Ya udah, yang penting kuliahmu jangan sampe kelewat gara-gara telat bayar ya. Cepat cari kekurangannya, tapi jangan yang aneh-aneh."*
   - `[STAT: trust_ibu -15, stres +5]` *(Tidak memicu `bohong_uang_buku`)*

---

### Scene 3.3 — Peringatan di Kafe & Simpang Pinjol (`BAB3_S3`)
`[BG: bg_kafe]` · `[BGM: bgm_tegang]`

**NARASI**  
Siangnya di kafe, kepalaku nggak bisa fokus sama sekali. Kopi pelanggan tumpah di nampan, orderan meja dua salah catat, dan aku dateng telat empat puluh menit karena semalaman nggak bisa tidur.

**MAS ARDI (Offscreen)**  
"Ka, ke belakang bentar. Ini udah tiga kali minggu ini kamu telat dan salah order terus. Kalau minggu depan masih kayak gini lagi, maaf ya, aku harus cari pengganti. Ini gajimu minggu ini juga aku potong sesuai jam telat."

`[STAT: akademik -15, stres +10]`

**NARASI**  
Aku cuma bisa nunduk. Keluar dari kafe, rasanya semua jalan buntu.

`[BG: bg_kamar_gelap]` · `[SFX: sfx_notif]`

**NARASI**  
Malamnya di kosan, angka di layar HP nggak cukup buat bayar UKT *(jika pakai uang UKT)* ataupun buat hidup sampai bulan depan. Terus di kepalaku cuma muter satu penyesalan: *aku udah habis sejuta lebih di situ... masa iya aku berhenti dengan tangan kosong?*

`[CODEX: Sunk Cost Fallacy]`

Tiba-tiba muncul iklan pop-up aplikasi di media sosial:  
**"CEPATCAIR — Butuh Dana Darurat? Cair Rp1.500.000 dalam 5 Menit! Cukup KTP + Selfie! Bunga Ringan!"**

`[CODEX: Pinjol Legal vs Ilegal]`

Bersamaan dengan itu, DM dari **Admin GACOR88** masuk lagi:  
> **Admin GACOR88:** Sayang banget Kak udah keluar modal segitu kalau berhenti sekarang. Sekali aja tembus pola malam ini, semua modal kemarin langsung ketutup plus untung! 🔥

`[BISIKAN: Level 3 (Dorongan bisa mencapai 50–80!)]`  
*(Catatan sistem: Jika `dorongan` 60–79, tombol berhenti mengecil 85%, pudar 70%, timer 8 detik. Jika `dorongan` >= 80, timer 5 detik, tombol "Ambil pinjol" bergetar!)*

😈 **Dorongan:** *"Ambil sejuta setengah aja dari CepatCair. Putar lima ratus ribu, sejuta buat nutup UKT dan makan. Kalau menang, sore besok langsung dilunasin semua!"*  
😇 **Akal Sehat:** *"Jangan sentuh pinjol ilegal, Ka! Bunganya nggak masuk akal dan mereka bakal ngakses semua kontak di HP-mu!"*

**PILIHAN KUNCI BAB 3 (`ambil_pinjol`):**
1. **Unduh "CepatCair", upload KTP & selfie, pinjam Rp1.500.000**
   - **RAKA:** "Cuma sebentar. Besok juga langsung kulunasin."
   - `[FLAG: ambil_pinjol = True]` · `[STAT: utang_pinjol = 1.500.000, dorongan +15, stres +15]`
   - **NARASI:** Aplikasi minta izin akses kontak, galeri, dan lokasi. Tanpa baca panjang, semua kupencet *Allow*. Sepuluh menit kemudian masuk notif transfer: yang cair cuma Rp1.150.000 karena dipotong biaya admin di depan, padahal tagihannya tetap Rp1.500.000 plus bunga harian.  
     Dan bodohnya aku... sebelum sempat dipakai buat nutup utang, jariku balik lagi buka situs slot buat "nggandain" duit pinjaman itu.
   - `[STAT: total_deposit +1.500.000, total_menang +150.000]` → **Lanjut ke BAB 4B: JURANG (`BAB4B_S1`)**
2. **Tolak pinjol, pinjam ke teman kelas & tahan lapar sampai akhir bulan**
   - **RAKA:** "Jangan pinjol. Sejelek-jeleknya keadaan, aku masih bisa minta tolong teman atau jual barang."
   - `[FLAG: ambil_pinjol = False]` · `[STAT: stres +10, dorongan -10]` → **Lanjut ke BAB 4A: TERJEPIT (`BAB4A_S1`)**
3. **Tolak pinjol, hapus akun judol, dan blokir nomor Admin**
   - **RAKA:** "Cukup. Nggak ada lagi putaran terakhir. Aku udah nggak mau gali lubang lebih dalam lagi."
   - `[FLAG: ambil_pinjol = False, hapus_aplikasi = True]` · `[STAT: dorongan -20, stres +15]` → **Lanjut ke BAB 4A: TERJEPIT (`BAB4A_S1`)**

---

## BAB 4: TERJEPIT / JURANG

### Cabang 4A: Terjepit (Jika `ambil_pinjol == False`) (`BAB4A_S1`)
`[BG: bg_warung]` → `[BG: bg_kampus]` · `[BGM: bgm_sedih]` · `[SPRITE: Sari (kecewa)]`

**NARASI**  
Dua minggu berikutnya berasa kayak jalan di atas pecahan kaca.  
Nggak ngambil pinjol memang nyelamatin aku dari utang berbunga gila, tapi bukan berarti masalahku ilang. Karena di kafe kemarin udah kena surat peringatan terakhir dan aku masih terus telat bangun, Mas Ardi akhirnya beneran mutus kontrak part-time-ku.  
Buat makan sehari-hari, aku minjem seratus ribu ke teman kelas, dua ratus ribu ke anak himpunan. Tiap liat notifikasi WA masuk, jantungku selalu nyut-nyutan karena takut ditagih.

Sore itu, pas aku lagi beresin tas di lorong kampus yang udah sepi, Sari tiba-tiba berdiri di depan pintu kelas.

**SARI** *(ekspresi: serius)*  
"Ka, tunggu bentar. Jangan pergi dulu."

**RAKA**  
"Eh, Sar... kenapa? Aku buru-buru nih mau balik ke kosan."

**SARI** *(ekspresi: kecewa)*  
"Kamu minjem duit ke Danu sama Bagas juga ya? Tadi mereka nanya ke aku, katanya kamu nggak bisa dihubungi dua hari. Nilai kuis kita kemarin juga cuma dapet empat puluh. Kamu sebenarnya ngapain sih, Ka?"

**NARASI**  
Aku nggak bisa liat matanya. Di tas, HP-ku terasa berat banget.

**PILIHAN:**
1. **Tetap nutupin dan menghindar dari Sari**
   - **RAKA:** "Cuma lagi seret aja kok, Sar. Nanti awal bulan juga kubalikin semua. Udah ya, aku duluan."
   - **SARI** *(ekspresi: sedih → dingin)*: "Terserah kamu deh, Ka. Aku udah capek nanya tapi selalu dikasih jawaban bohong."
   - `[STAT: trust_sari -20, jumlah_bohong +1, stres +10, akademik -15]`
2. **Nyerah, ngaku ke Sari soal judol yang ngabisin duitnya**
   - **RAKA:** *(suara pelan)* "Sar... aku kalah. Duitku habis buat main slot dari link Bima."
   - **SARI** *(ekspresi: kaget → marah tertahan)*: "Hah?! Ka... seriusan?! Bukannya dari awal udah kuingetin?"
   - **NARASI:** Sari diem lama banget, napasnya berat. Aku udah siap dimaki abis-abisan. Tapi akhirnya dia cuma geleng pelan.
   - **SARI** *(ekspresi: serius)*: "Aku kecewa banget kamu bohong terus dari kemarin. Tapi... syukurlah kamu akhirnya mau ngomong daripada terus-terusan hancur sendirian. HP kamu mana? Siniin, sekarang kita cek bareng."
   - `[STAT: trust_sari +5, dorongan -15, stres -5, akademik -15]`

*(Jika `hapus_aplikasi == False`)*  
**NARASI (Malam di Kosan):**  
Malemnya pas sendirian lagi, rasa penyesalan dan utang ke teman-teman bikin kepalaku serasa mau pecah.

`[BISIKAN: Level 2/3]`  
😈 **Dorongan:** *"Cuma butuh dua ratus ribu buat bayar Danu besok. Pinjem sisa limit e-wallet atau jual headset, putar sekali aja!"*  
😇 **Akal Sehat:** *"Jangan, Ka. Tiap kali kamu nyoba balikin modal, yang ada utangnya malah nambah."*

**SUB-PILIHAN:**
- **A. Buka situs lagi buat terakhir kalinya** → `[STAT: dorongan +20, stres +10]` *(tanpa hasil, saldo makin nol)* → Lanjut ke **`BAB4_TWIST_BIMA`**.
- **B. Tahan dan hapus semua akses situs judol sekarang juga** → `[FLAG: hapus_aplikasi = True]` · `[STAT: dorongan -15, stres +10]` → Lanjut ke **`BAB4_TWIST_BIMA`**.

---

### Cabang 4B: Jurang (Jika `ambil_pinjol == True`) (`BAB4B_S1`)
`[BG: bg_kamar_gelap]` · `[BGM: bgm_tegang]` · `[SFX: sfx_vibrate beruntun, sfx_notif bertumpuk, sfx_heartbeat]`

**NARASI**  
Dua minggu setelah ngambil "CepatCair".  
Uang pinjaman yang niatnya buat nutup masalah malah ikut habis tersedot di mesin slot dalam tiga hari. Dan sekarang, hari jatuh tempo datang. Tagihan yang awalnya Rp1.500.000 ternyata udah membengkak karena bunga harian dan denda jadi **Rp2.850.000**.

`[STAT: utang_pinjol = 2.850.000]`

Jam sepuluh pagi, HP-ku mulai bunyi tanpa jeda. Satu pesan, lima pesan, sepuluh notifikasi dalam lima detik! Layar sampai macet saking banyaknya chat dan telepon dari belasan nomor nggak dikenal.

`[UI HP: TEROR DEBT COLLECTOR]`

> **+62 812-XXXX-9910:** WOY RAKA! JATUH TEMPO HARI INI! BAYAR RP2.850.000 SEKARANG JUGA!  
> **+62 857-XXXX-3312:** JANGAN PURA-PURA MATI! DATA KTP DAN FOTO SELFIE ANDA SUDAH DI TANGAN KAMI!  
> **+62 819-XXXX-4408:** 30 MENIT LAGI TIDAK MASUK TRANSFERAN, KAMI SEBAR FOTO ANDA DENGAN TULISAN "PENIPU & PEMAKAN UANG HARAM" KE SEMUA KONTAK HP ANDA, TERMASUK ORANG TUA DAN DOSEN!

`[CODEX: Penyalahgunaan Data Pribadi]`

**RAKA** *(napas tersengal)*  
"Tunggu... tolong jangan—aku belum ada duitnya, kasih waktu dua hari lagi..."

`[SFX: sfx_notif]` *(beruntun dari grup kampus!)*

**NARASI**  
Nggak ada balasan manusiawi. Lima belas menit kemudian, HP-ku malah bunyi dari grup WA kelas, lalu dari nomor dosen pembimbing, lalu dari telepon Sari... dan terakhir dari nomor **Ibu**.  
Foto KTP-ku plus selfie pegang KTP udah disebar ke seluruh kontak HP-ku dengan caption yang bikin mukaku rasanya pengen hilang dari bumi.  
Dari kafe, Mas Ardi langsung kirim chat pendek: *"Maaf Ka, nama baik kafe ikut kebawa. Mulai besok nggak usah masuk lagi."*

`[STAT: akademik -25, stres +25, trust_sari -35]`  
*(Jika `bohong_uang_buku == True`):* `[STAT: trust_ibu -45]` *(Ibu juga dapet kabar dari pihak kampus bahwa UKT belum dibayar!)*  
*(Jika `bohong_uang_buku == False`):* `[STAT: trust_ibu -35]`

**NARASI**  
Tanganku gemetar parah di atas kasur. Layar HP penuh sama tanda seru merah dan panggilan tak terjawab dari Sari.

**PILIHAN:**
1. **Matikan notifikasi, lari dari semua orang, dan tetap buka situs judol buat nyari "keajaiban" dari sisa receh**
   - **RAKA** *(pikiran kacau)*: "Kalau aku dapet jackpot sekarang... sejuta aja... aku masih bisa bayar mereka dan jelasin semuanya..."
   - `[STAT: dorongan +20, trust_sari -15, trust_ibu -10]` → Lanjut ke **`BAB4_TWIST_BIMA`**.
2. **Tersadar semuanya udah hancur, hapus paksa aplikasi judol & pinjol di HP, hadapi kenyataan**
   - **RAKA:** *(suara serak)* "Cukup... udah hancur semua. Nggak ada keajaiban di situ. Nggak pernah ada."
   - `[FLAG: hapus_aplikasi = True]` · `[STAT: dorongan -25, stres +10]` → Lanjut ke **`BAB4_TWIST_BIMA`**.

---

### Adegan Pertemuan (4A & 4B): Rahasia Bima (`BAB4_TWIST_BIMA`)
`[BG: bg_kos_siang]` · `[BGM: bgm_sedih]` · `[SPRITE: Bima (lesu)]`

**NARASI**  
Keluar dari kamar dengan kepala masih berat banget, aku ngeliat pintu kamar Bima kebuka lebar.  
Di dalem, kamar yang biasanya berisik suara game itu berantakan. Dua kardus mie instan diikat tali rafia, kasur udah digulung ke pojok, dan Bima lagi masukin baju ke tas ransel besar.

**RAKA**  
"Bim? Lo mau ke mana? Pindah kosan?"

`[SPRITE: Bima (menyesal)]`

**NARASI**  
Bima noleh pelan. Wajahnya pucat, kantong matanya item banget. Nggak ada lagi Bima yang tengil dan nyengir sambil bawa martabak kayak beberapa minggu lalu.

**BIMA**  
"Balik ke rumah bokap, Ka. Diusir halus sama ibu kos. Gue udah nunggak tiga bulan."

**RAKA**  
"Loh? Bukannya kemarin lo baru menang dua juta, Bim? Terus motor lo mana?"

**BIMA** *(ketawa hambar, pelan banget)*  
"Dua juta apaan... Yang gue pamerin ke lo malem itu sisa duit pinjol dicampur modal terakhir yang besok subuhnya langsung ludes lagi. Motor udah gue jual bulan lalu buat nutupin sebagian tagihan. Kuliah? Udah di-DO dari minggu kemarin, absen gue merah semua."

**NARASI**  
Aku kaku di depan pintu.

**BIMA** *(nunduk)*  
"Sorry ya, Ka. Malem itu gue ngirimin link ke lo... sebenernya bukan karena gue pengen lo ikut kaya. Gue butuh bonus referral lima puluh ribu dari akun baru lo buat muter saldo gue lagi. Maafin gue, Ka."

**NARASI**  
Di depan mataku, orang yang pertama kali ngebuka pintu lubang ini ternyata udah jatuh jauh lebih dalam sejak awal.

**PILIHAN (`tolong_bima`):**
1. **Walau lagi sama-sama susah, bagi sedikit sisa makanan/ongkos dan kasih info layanan bantuan ke Bima**
   - **RAKA:** "Nih, Bim... aku nggak punya banyak, cuma ada roti sama ongkos segini. Nanti pas nyampe rumah, jangan diem aja ya, cari bantuan."
   - **BIMA:** *(matanya berkaca-kaca)* "...Makasih, Ka. Gue nggak pantes dapet ini dari lo. Jangan kayak gue ya, Ka."
   - `[FLAG: tolong_bima = True]` · `[STAT: saldo -50.000 (jika saldo >= 50rb, atau 0 jika habis), dorongan -5]`
2. **Diem aja dan balik ke kamar, terlalu marah sama diri sendiri dan dia**
   - **RAKA:** *(pelan)* "Hati-hati di jalan, Bim."
   - **NARASI:** Bima ngangguk pelan, ngangkat tasnya, lalu pergi ninggalin kamar yang kosong.
   - `[FLAG: tolong_bima = False]`

---

## BAB 5: TITIK BALIK (`BAB5_S1`)

`[BG: bg_kos_siang]` · `[BGM: bgm_sedih]` · `[SFX: sfx_knock]`

**NARASI**  
Keesokan paginya. Kamar kosan terasa dingin banget. Aku duduk di pinggir kasur sambil megang HP yang baterainya hampir habis.

`[SFX: sfx_knock]` *(ketukan pelan di pintu)*

**SARI (Offscreen)**  
"Ka... buka pintunya. Ada yang nyariin kamu."

`[SPRITE: Ibu (khawatir), Sari (serius)]`

**NARASI**  
Pas pintu kubuka, napasku rasanya langsung berhenti.  
Di depan pintu, berdiri **Sari** dengan mata sembab... dan di sebelahnya berdiri **Ibu**. Di tangan kanan Ibu ada tas plastik isi rantang kue basah yang biasa beliau bawa kalau lagi ke kota.

---

#### *Dialog Pembuka (Berubah sesuai pilihan sebelumnya):*
- **Jika `bohong_uang_buku == True`:**  
  **IBU** *(suara pelan, gemetar)*: "Ka... kemarin Ibu sempet telepon bagian keuangan kampusmu. Niatnya cuma mau tanya biaya buku praktikum yang kamu bilang itu, biar Ibu bisa nyicil nabung buat semester depan..."  
  **IBU** *(ekspresi: kecewa & sedih)*: "Tapi kata petugasnya... UKT-mu belum dibayar sama sekali, Nak. Uangnya ke mana, Ka?"
- **Jika `ambil_pinjol == True` dan `bohong_uang_buku == False`:**  
  **IBU** *(ekspresi: sedih)*: "Kemarin nomor-nomor nggak dikenal kirim foto KTP-mu ke HP Ibu, Nak. Katanya kamu penipu. Sari yang ngasih tahu alamat kosan ini waktu Ibu telepon sambil nangis."
- **Jika `ambil_pinjol == False` dan `bohong_uang_buku == False`:**  
  **IBU** *(ekspresi: khawatir)*: "Dari suaramu di telepon kemarin, Ibu ngerasa ada yang nggak beres, Nak. Pas Ibu tanya Sari, katanya kamu lagi kena masalah berat. Cerita sama Ibu, Ka..."

**NARASI**  
Nggak ada teriakan. Nggak ada tamparan.  
Justru tatapan capek dan tangan Ibu yang agak kapalan karena tiap subuh ngadon kue di rumah bikin dadaku perih banget.

**IBU** *(suara lirih)*  
"Ibu nggak pernah nuntut kamu jadi mahasiswa paling hebat, Ka. Ibu cuma pengen kamu jujur. Sebenarnya kamu kenapa?"

`[BISIKAN TERAKHIR]`  
*(Jika `dorongan >= 60`: Pilihan C muncul dengan timer 5 detik, tombol Pilihan A mengecil dan agak pudar!)*

**PILIHAN TERAKHIR (`jujur_ke_ibu`):**
1. **Akui semuanya dengan jujur ke Ibu dan Sari, serahkan HP untuk diblokir total, dan minta tolong diarahkan ke konseling**
   - **RAKA** *(suara pecah, nunduk)*: "Maafin Raka, Bu... Raka salah. Duitnya habis buat judi online. Raka bodoh banget mikir bisa menang gampang..."
   - **RAKA:** "Ini HP Raka, Bu, Sar. Tolong bantu blokir semuanya. Raka nggak kuat kalau nahan sendirian."
   - `[FLAG: jujur_ke_ibu = True, hapus_aplikasi = True]` · `[STAT: dorongan -15, trust_ibu +10]`
2. **Minta maaf tapi masih nutupin besarnya masalah ("Cuma khilaf sekali doang Bu, udah aman sekarang")**
   - **RAKA:** "Maaf, Bu... Raka cuma khilaf sekali doang buat servis laptop. Sisanya udah aman kok, Ibu nggak usah khawatir."
   - **SARI** *(ekspresi: kecewa)*: "Ka... bahkan di depan Ibu sendiri kamu masih belum mau cerita semuanya?"
   - `[FLAG: jujur_ke_ibu = False]` · `[STAT: jumlah_bohong +1, trust_ibu -10]`
3. ***(Khusus jika `dorongan >= 60`)* Janji palsu untuk berhenti, tapi di kepala masih nyimpan niat main diam-diam**
   - **RAKA:** "Iya, Bu, Raka janji nggak bakal buka situs itu lagi. Beneran. Udah Raka hapus kok semuanya."
   - **RAKA** *(dalam hati)*: *Cuma perlu nunggu semuanya tenang sebentar... habis itu aku cari modal sekali lagi buat balikin semuanya.*
   - `[FLAG: jujur_ke_ibu = False]` · `[STAT: dorongan +15, jumlah_bohong +1]`

---

## PENENTUAN ENDING (CEK LOGIKA SISTEM)

```python
if not klik_link:
    ending = "RAHASIA_TIDAK_PERNAH_MULAI"
elif dorongan >= 70:
    ending = "SATU_PUTARAN_LAGI"
elif ambil_pinjol and trust_ibu < 30 and trust_sari < 30:
    ending = "KEHILANGAN"
elif hapus_aplikasi and jujur_ke_ibu and trust_ibu >= 50 and dorongan < 40:
    ending = "PULIH"
else:
    ending = "BANGKIT_PERLAHAN"
```

---

### ENDING 1: PULIH (`END_PULIH`)
`[CG: ending_pulih — Raka duduk bersama Ibu dan Sari di kosan, HP diblokir, cahaya pagi masuk dari jendela]`  
`[BGM: bgm_harapan]`

**NARASI**  
Hari itu aku nangis untuk pertama kalinya sejak merantau. Aku ceritain semuanya tanpa ada yang ditutupin lagi—dari laptop rusak, lima puluh ribu pertama dari Bima, sampai gimana rasanya nggak bisa tidur gara-gara nunggu "jam hoki".

Ibu diam lama banget sambil megang tanganku. Air matanya netes, tapi Ibu nggak pergi.  
*"Uang bisa dicari lagi pelan-pelan, Nak. Yang Ibu takutin tuh kalau kamu kehilangan dirimu sendiri dan takut pulang,"* kata Ibu pelan.

Sore itu juga, bareng Sari, kami ganti semua password, pasang pemblokir situs judi di HP, dan laporin situsnya ke kanal aduan resmi. Besoknya, Sari nemenin aku ke layanan konseling mahasiswa di kampus. Ternyata aku nggak sendirian—konselornya udah sering nemuin kasus mahasiswa yang terjebak dengan pola yang persis sama.

`[CODEX: Tempat Mencari Bantuan]` · `[CODEX: Cara Melapor Situs/Iklan Judol]`

Enam bulan kemudian.  
Aku kerja part-time lagi di tempat fotokopi dekat kampus buat nyicil utang pelan-pelan. Belum lunas semua memang, tapi tiap malam aku bisa tidur tenang.  
Bulan lalu, **Dinda** ngirimin foto pakai seragam putih abu-abu barunya di hari pertama masuk SMA.  
*(Jika `tolong_bima == True`):* Minggu kemarin, Bima sempat nge-chat—katanya dia udah mulai ikut konseling juga di kampung dan lagi belajar usaha bareng keluarganya.  
*(Jika `tolong_bima == False`):* Kadang aku masih kepikiran kabar Bima di kampung sana. Semoga dia nemu jalan keluar juga.

> **TEKS DI LAYAR:**  
> **✅ ENDING 1: PULIH**  
> *Berhenti dari judi online memang nggak gampang dilakukan sendirian. Tapi kejujuran selalu jadi langkah pertama untuk keluar.*

*(Lanjut ke **Buku Kas** & **Lihat di Balik Layar**)*

---

### ENDING 2: BANGKIT PERLAHAN (`END_BANGKIT_PERLAHAN`)
`[CG: ending_bangkit — Raka di warung/kafe baru dengan catatan utang di buku tulis, senyum tipis yang lelah]`  
`[BGM: bgm_santai (pelan)]`

**NARASI**  
Aku beneran berhenti. Situsnya udah nggak pernah kubuka lagi sejak hari itu.  
Tapi hidup nggak otomatis berubah jadi mudah seperti di film.

Karena pernah bohong atau telat ngambil keputusan, kepercayaan Ibu dan Sari masih retak. Ibu sekarang masih sering nanya dua kali kalau aku minta sesuatu, dan Sari butuh waktu buat bisa sesantai dulu lagi pas ngobrol denganku. Aku juga terpaksa ngambil cuti kuliah satu semester supaya bisa kerja penuh waktu di toko bangunan buat nutupin sisa utang yang kemarin kubuat sendiri.

Tiap gajian, setengah langsung kepotong buat bayar cicilan. Capek? Banget. Malu? Masih, apalagi pas ketemu teman-teman kampus.  
Tapi setidaknya, tiap bulan angka utangku berkurang, bukan bertambah. Lukanya belum sembuh total, tapi aku udah berhenti nambahin luka baru.

> **TEKS DI LAYAR:**  
> **⚖️ ENDING 2: BANGKIT PERLAHAN**  
> *Pemulihan bukan tombol reset yang langsung menghapus semua akibat. Tapi berhenti sekarang jauh lebih baik daripada terus menggali lubang.*

*(Lanjut ke **Buku Kas** & **Lihat di Balik Layar**)*

---

### ENDING 3: SATU PUTARAN LAGI (`END_SATU_PUTARAN_LAGI`)
`[CG: ending_loop — Raka sendirian jam 2 pagi di kamar gelap, wajahnya diterangi warna ungu-emas layar slot]`  
`[BGM: bgm_tegang (pelan, terus naik)]`

**NARASI**  
Di depan Ibu dan Sari, aku ngangguk mantap dan janji nggak bakal nyentuh situs itu lagi. Mereka pulang dengan sedikit lega.

Tapi malamnya... kamar kembali sepi. Jam di pojok kanan atas HP menunjukkan angka **02.04**.  
Aku nggak bisa tidur. Di kepalaku cuma ada satu itungan: utang masih ada, malu masih numpuk, dan rasanya cuma ada satu cara biar semua masalah ini hilang dalam semalam.

`[SFX: sfx_notif]`  
Ada pesan promo masuk ke email cadangan. *"Bonus Kembali Bermain! Klaim saldo gratis sekarang."*

Tanganku bergerak sendiri sebelum kepalaku sempat mikir panjang. Browser incognito kebuka. Password kuketik hafal di luar kepala.

**RAKA** *(berbisik ke diri sendiri)*  
"Lima puluh ribu aja. Cuma buat nutup yang kemarin. Habis dapet, besok pagi beneran berhenti..."

`[SFX: sfx_slot_spin]` → `[LAYAR PUTIH TERANG]`  
*(Layar memotong langsung kembali ke adegan **BAB 2 — Putaran Slot Pertama** selama 2 detik, lalu berhenti dan pecah menjadi layar statik!)*

> **TEKS DI LAYAR:**  
> **🔁 ENDING 3: SATU PUTARAN LAGI**  
> *"Cuma sekali ini lagi" adalah kalimat paling mahal yang selalu diulang oleh korban judi online.*

*(Lanjut ke **Buku Kas** & **Lihat di Balik Layar**)*

---

### ENDING 4: KEHILANGAN (`END_KEHILANGAN`)
`[CG: ending_kehilangan — Kamar kos kosong dan koper, HP dengan layar retak/notifikasi menumpuk]`  
`[BGM: bgm_sedih]`

**NARASI**  
Teror penagih pinjol itu beneran ngeruntuhin semuanya satu per satu.  
Bukan cuma foto KTP yang nyebar ke kontak dosen dan keluarga—tapi nomor telepon ibu kos dan teman-teman juga ikut diteror tiap hari. Akhirnya aku diminta keluar dari kosan akhir bulan itu juga. Status kuliahku nonaktif karena UKT nggak kebayar dan nilai semester ini jatuh semua.

Sari, yang berkali-kali kubohongi, akhirnya bilang kalau dia nggak bisa terus-terusan nolongin orang yang nggak mau jujur sama dirinya sendiri. Pesan terakhirnya cuma singkat: *"Jaga diri baik-baik ya, Ka."*

Di kampung, demi menghentikan teror yang sampai ke tetangga, Ibu terpaksa ngejual perabot rumah dan ngerelain tabungan yang udah beliau kumpulin berbulan-bulan.

`[SFX: sfx_ringtone]`  
Sore itu, pas aku lagi duduk di terminal nunggu bus pulang kampung, ada telepon masuk dari **Dinda**. Suaranya nggak seceria dulu.

**DINDA (di telepon)**  
*"Kak Raka... udah mau naik bus ya? Hati-hati di jalan, Kak..."*  
*"Oh ya, nggak apa-apa kok, Kak. Kata Ibu tahun ini Dinda nggak usah daftar SMA dulu, bantu Ibu jualan kue di rumah aja biar cepet kekumpul lagi."*

**NARASI**  
Aku nggak sanggup jawab sepatah kata pun. Cuma bisa dengerin suara adikku di seberang telepon sambil nunduk dalam-dalam.

> **TEKS DI LAYAR:**  
> **💔 ENDING 4: KEHILANGAN**  
> *Judi online nggak pernah cuma ngambil uangmu—tapi juga waktu, kepercayaan, dan masa depan orang-orang yang kamu sayang.*

*(Lanjut ke **Buku Kas**, **Lihat di Balik Layar**, dan **Layar Bantuan**)*

---

## LAYAR PENUTUP SETELAH SEMUA ENDING

### 1. BUKU KAS (`BUKU_KAS`)
`[BG: ui_buku_kas]` · `[BGM: bgm_sedih (pelan)]`

Angka muncul satu per satu dengan animasi hitung naik (*count-up*):

| Catatan Perjalanan Raka | Nilai |
|---|---|
| Total uang yang disetor (Deposit) | `Rp [total_deposit]` |
| Total uang yang sempat kembali | `Rp [total_menang]` |
| **Rugi bersih dari judol** | **`Rp [total_deposit - total_menang]`** |
| Sisa utang pinjol (termasuk bunga) | `Rp [utang_pinjol]` |
| Jam tidur yang hilang | `[jam_begadang] jam` |
| Jumlah kebohongan ke orang terdekat | `[jumlah_bohong] kali` |
| **Skor Dorongan (Kecanduan) tersembunyi** | **`[dorongan] / 100`** |

*(Kalimat penutup dinamis sesuai ending yang didapat)*

---

### 2. LIHAT DI BALIK LAYAR (`BEHIND_THE_SCENES`)
`[BG: ui_kode_slot]`

> **KENAPA TADI KAMU BISA MENANG DI AWAL, LALU KALAH TERUS?**
> Mesin slot **GACOR88** di game ini tidak pernah memakai keberuntungan murni. Ini aturan kode yang berjalan di belakang layar selama kamu bermain:
>
> - **Putaran 1 – 3:** Diatur **PASTI MENANG** (2x–5x taruhan) supaya kamu ngerasa "gampang banget cari duit".
> - **Putaran 4 – 10:** **60% dibuat NEAR-MISS** (dua simbol sama, satu meleset tipis) supaya otakmu mikir *"dikit lagi jackpot!"*.
> - **Putaran 11 ke atas:** **90% PASTI KALAH**, dan 10% menang kecil yang nilainya lebih kecil dari modalmu—tapi efek suaranya tetap meriah seolah menang besar!
>
> **Peluang jackpot asli yang kamu kejar: 0%.**
> Di dunia nyata, bandar judol memang mengatur algoritma supaya secara keseluruhan pemain **pasti kalah**.

*(Di bawahnya tampil log putaran pemain sendiri: misal "Putaran 1: MENANG (Dipaksa Skrip) · Putaran 5: NEAR-MISS (Sengaja)" dst.)*

---

### 3. DAFTAR LENGKAP ISI CODEX "FAKTA JUDOL" (`CODEX_CONTENT`)
*(Ditulis santai, gampang dipahami, dan tidak menggurui)*

1. **RTP (Return to Player):** Angka persentase yang sering dipamerin situs judi (misal "RTP 98%"). Padahal angka itu hitungan jangka panjang milik server, bukan jaminan kamu bakal balik modal dalam sekali main. Tulisan "RTP Live Gacor" di situs judol itu murni trik iklan.
2. **Efek Near-Miss (Hampir Menang):** Waktu dua simbol udah sejajar dan simbol ketiga meleset satu kotak aja. Secara psikologis, otak kita merespons kejadian ini mirip dengan menang—akhirnya kita terdorong pencet *spin* lagi, padahal hasil kalah 1 kotak atau meleset jauh itu nilainya sama-sama kalah.
3. **Beginner's Luck Buatan:** Banyak situs ngasih kemenangan gampang ke akun baru biar muncul rasa percaya diri berlebih dan ketagihan sensasi menang cepat.
4. **Bonus Deposit & "Jam Gacor":** Nggak ada yang namanya "jam hoki" atau "pola gacor". Mesin judol berjalan pakai server dan algoritma bandar. Bonus deposit pun biasanya dikunci syarat *turnover* (harus diputar berkali-kali sampai habis duluan) sebelum bisa ditarik.
5. **Gambler's Fallacy:** Pikiran keliru bahwa setelah kalah sepuluh kali berturut-turut, putaran kesebelas "pasti" menang. Setiap putaran di mesin tetap independen (atau malah diatur kalah oleh bandar).
6. **Chasing Losses:** Kebiasaan terus naruh duit lebih besar demi "ngejar modal yang kemarin hilang". Ini titik paling berbahaya karena mulai nyentuh uang makan, uang kuliah, dan barang pribadi.
7. **Sunk Cost Fallacy:** Perasaan sayang berhenti karena merasa *"udah telanjur keluar duit banyak"*. Padahal makin dilanjutin, yang hilang makin besar.
8. **Pinjol Legal vs Ilegal:** Pinjol legal terdaftar dan diawasi OJK, bunganya dibatasi, dan dilarang ngakses daftar kontak atau galeri HP. Pinjol ilegal sering muncul lewat iklan mencurigakan, minta akses penuh data HP, dan bunganya mencekik.
9. **Penyalahgunaan Data Pribadi:** Saat kamu kasih izin akses kontak & galeri ke aplikasi ilegal, penagih bisa nyebar foto KTP atau fitnah ke keluarga, teman, dan dosen untuk menekan kamu bayar.
10. **Aturan Hukum Judi Online:** `[VERIFIKASI PASAL TERBARU SEBELUM RILIS]` Secara hukum di Indonesia, baik pengelola, promotor/influencer yang mempromosikan, maupun pelaku perjudian online dapat dikenakan sanksi pidana berdasarkan KUHP dan UU ITE beserta perubahannya.
11. **Cara Melapor Situs & Iklan Judol:** `[VERIFIKASI KANAL RESMI TERBARU SEBELUM RILIS]` Laporkan tautan situs atau iklan judi online melalui kanal aduan resmi Kementerian Komunikasi dan Digital (Komdigi), blokir DNS/SafeSearch di perangkat, dan laporkan akun pengiklan di media sosial.
12. **Tempat Mencari Bantuan:** `[VERIFIKASI NOMOR LAYANAN RESMI SEBELUM RILIS]` Kecanduan judi bukan sekadar "kurang iman" atau "bodoh"—ini masalah perilaku yang butuh dukungan. Cerita ke orang tepercaya, hubungi konselor kampus/psikolog terdekat, atau hubungi layanan dukungan psikologi/kesehatan mental resmi pemerintah (Kemenkes / layanan konseling resmi) serta OJK jika terjerat pinjol ilegal.

---

### 4. LAYAR INFORMASI BANTUAN AKHIR (`HELP_SCREEN`)
`[BG: layar_hitam]` · `[BGM: bgm_harapan (pelan)]`

> **KALAU KAMU ATAU TEMANMU SEDANG MENGALAMI HAL INI:**
> 1. **Jangan simpan sendirian.** Cerita ke keluarga atau sahabat tepercaya sebelum lubangnya makin dalam.
> 2. **Putus aksesnya.** Hapus aplikasi, blokir nomor admin/bandar, pasang DNS pemblokir situs, dan serahkan sementara akses keuangan ke orang yang dipercaya jika perlu.
> 3. **Cari bantuan profesional.** Hubungi unit konseling kampus, puskesmas/psikolog klinis, atau layanan konseling resmi pemerintah.
>
> *[Catatan Pengembang: Cantumkan nomor kontak resmi konseling Kemenkes, aduan Komdigi, dan Satgas/OJK yang sudah diverifikasi sebelum game didistribusikan.]*
