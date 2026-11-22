# PRD: "Satu Putaran Lagi"
### Visual Novel Edukasi Bahaya Judi Online (Judol)

| Item | Keterangan |
|---|---|
| Dokumen | Product Requirements Document (PRD) |
| Versi | 1.0 (Draft) |
| Tanggal | 15 November 2026 |
| Proyek | Projek Multimedia, Universitas Sriwijaya |
| Status | Perancangan |
| Dokumen terkait | `GDD_Satu_Putaran_Lagi.md` (cerita, karakter, alur) |

---

## 1. Ringkasan Produk

**Satu Putaran Lagi** adalah game visual novel interaktif. Pemain mengendalikan **Raka**, mahasiswa rantau, dalam tiga fase hidupnya: sebelum mengenal judi online, saat terjerat, dan saat menerima akibatnya. Setiap keputusan pemain mengubah stat karakter, membuka atau menutup cabang cerita, dan menentukan ending.

Game ini tidak menyampaikan edukasi lewat ceramah. Edukasinya datang dari **mekanik yang membuat pemain mengalami sendiri** cara judol memanipulasi pemainnya.

---

## 2. Latar Belakang & Masalah

- Judi online banyak menyasar remaja dan dewasa muda lewat iklan influencer, komentar spam, dan ajakan teman.
- Kampanye anti-judol umumnya berupa poster atau video satu arah yang mudah diabaikan.
- Banyak korban yang tidak sadar bahwa sistem judol **didesain** untuk membuat pemain kalah, misalnya lewat *near-miss*, bonus awal, dan "jam gacor".

**Solusi:** media interaktif yang menempatkan pemain di posisi korban. Pemain bisa merasakan godaan, kehilangan kendali, dan akibatnya tanpa risiko nyata.

---

## 3. Tujuan & Metrik Keberhasilan

| Tujuan | Indikator keberhasilan |
|---|---|
| Pemain memahami cara kerja manipulasi judol | ≥ 80% penguji bisa menjelaskan minimal 2 istilah (near-miss, RTP, chasing losses) setelah bermain |
| Pemain terlibat secara emosional | ≥ 70% penguji menyatakan "merasakan tekanan/emosi" pada kuesioner |
| Pemain mau main ulang | ≥ 50% penguji mencoba lebih dari 1 ending |
| Proyek memenuhi aspek multimedia | Ada teks, gambar, audio, animasi, dan interaktivitas dalam satu produk |

---

## 4. Target Pengguna

| Persona | Deskripsi | Kebutuhan |
|---|---|---|
| **Pelajar SMA (15–18)** | Aktif di media sosial dan game online, sering terpapar iklan slot | Cerita relatable, cepat, tidak menggurui |
| **Mahasiswa (18–25)** | Mulai mengelola uang sendiri dan rentan godaan "uang cepat" | Konsekuensi realistis (UKT, pinjol, hubungan) |
| **Dosen/Penilai** | Menilai aspek multimedia dan edukasi | Fitur lengkap, pesan jelas, kualitas aset |

---

## 5. Ruang Lingkup

### 5.1 Termasuk (In Scope)
- 5 bab cerita, 4 ending utama, dan 1 ending rahasia
- 8 mekanik inti (lihat Bagian 6)
- Save/Load, pengaturan audio, galeri
- Durasi 1x main ± 15–20 menit

### 5.2 Tidak Termasuk (Out of Scope)
- Full voice acting (hanya voice pendek atau *barks*)
- Mode online atau multiplayer
- Versi mobile (opsional jika waktu cukup)
- Transaksi uang nyata dalam bentuk apa pun

---

## 6. Spesifikasi Mekanik (Functional Requirements)

Prioritas: **P0** = wajib ada · **P1** = penting · **P2** = tambahan jika sempat

### M1. Sistem Stat (P0)

Lima stat disimpan sebagai variabel global.

| Stat | ID Variabel | Rentang | Nilai Awal | Tampil ke pemain |
|---|---|---|---|---|
| Saldo | `saldo` | 0 – ∞ (Rupiah) | 850.000 | Ya, di aplikasi e-wallet HP |
| Stres | `stres` | 0 – 100 | 20 | Ya, bar di HUD |
| Kepercayaan Ibu | `trust_ibu` | 0 – 100 | 80 | Ya, ikon hati di kontak HP |
| Kepercayaan Sari | `trust_sari` | 0 – 100 | 70 | Ya, ikon hati di kontak HP |
| Akademik/Kerja | `akademik` | 0 – 100 | 70 | Ya, bar di HUD |
| Dorongan (Kecanduan) | `dorongan` | 0 – 100 | 0 | **Tidak.** Baru ditampilkan di layar akhir |

**Requirement:**
- FR-1.1: Semua stat otomatis dibatasi (*clamp*) pada rentangnya.
- FR-1.2: Setiap perubahan stat yang terlihat memunculkan animasi kecil (misal `+10 Stres` berwarna merah) selama 1,5 detik.
- FR-1.3: Saldo tidak boleh negatif. Kalau kurang, pilihan yang butuh uang dinonaktifkan atau diarahkan ke cabang "pinjam/pinjol".

**Acceptance criteria:** stat berubah sesuai tabel pilihan di naskah, tersimpan saat save, dan terbaca kembali saat load.

---

### M2. Pilihan & Konsekuensi Tertunda (P0)

- FR-2.1: Setiap pilihan bisa mengubah satu atau lebih stat **dan** menyimpan *flag* (contoh: `bohong_uang_buku = True`).
- FR-2.2: Pilihan yang punya konsekuensi tertunda memunculkan notifikasi di pojok kanan atas:
  > 💬 *"Ibu akan mengingat ini."*
- FR-2.3: Flag dicek pada bab berikutnya untuk memunculkan adegan atau dialog berbeda.
- FR-2.4: Penghitung `jumlah_bohong` bertambah setiap kali pemain memilih berbohong.

**Daftar flag utama:**

| Flag | Diset di | Dipakai di |
|---|---|---|
| `klik_link` | Bab 1 | Menentukan masuk cerita utama atau Ending Rahasia |
| `curhat_sari_bab1` | Bab 1 | Sari lebih cepat curiga di Bab 3 |
| `pakai_uang_ukt` | Bab 3 | Masalah UKT di Bab 4 |
| `bohong_uang_buku` | Bab 3 | Ibu menelepon kampus di Bab 5 |
| `ambil_pinjol` | Bab 3 | Cabang Bab 4A atau 4B |
| `hapus_aplikasi` | Bab 3/4 | Syarat Ending Pulih |
| `tolong_bima` | Bab 4 | Nasib Bima di epilog |

---

### M3. Mini-game Slot Terskrip (P0) ⭐

Pemain memutar mesin slot fiktif ("GACOR88"). Hasilnya **tidak acak**, melainkan mengikuti skrip untuk mensimulasikan pola manipulasi judol.

| Putaran ke- | Hasil | Tujuan edukasi |
|---|---|---|
| 1 – 3 | **Menang** (2x–5x taruhan) | *Beginner's luck* buatan, memancing rasa percaya diri |
| 4 – 10 | 60% *near-miss* (2 simbol sama, simbol ke-3 meleset tipis), 30% kalah, 10% menang kecil | Efek "hampir menang" |
| 11+ | 90% kalah, 10% menang kecil (kurang dari taruhan) | Saldo pelan-pelan habis |

**Requirement:**
- FR-3.1: 3 gulungan (*reel*) dengan animasi putar ± 1,5 detik, berhenti satu per satu.
- FR-3.2: Pilihan taruhan Rp10.000 / Rp50.000 / Rp100.000, dipotong dari `saldo`.
- FR-3.3: Setiap putaran menambah `dorongan` (+2, atau +5 jika near-miss) dan menambah `total_deposit` / `total_menang`.
- FR-3.4: Efek jackpot palsu (kilatan cahaya, koin berjatuhan, SFX meriah) **tetap muncul meskipun kemenangan kecil**, sama seperti slot asli.
- FR-3.5: Tombol "Berhenti" selalu tersedia, tapi ikut dipengaruhi M4.
- FR-3.6: Semua hasil putaran dicatat ke log untuk fitur "Lihat di Balik Layar".

**Fitur "Lihat di Balik Layar" (P0):** setelah ending, pemain bisa membuka layar yang menampilkan:
- tabel skrip di atas,
- riwayat putaran pemain beserta label (contoh: *"Putaran 6: NEAR-MISS (sengaja)"*),
- teks: *"Peluang jackpot yang kamu kejar: 0%. Mesin ini memang tidak pernah diprogram untuk memberi jackpot."*

---

### M4. "Bisikan": Pilihan yang Dipengaruhi Kecanduan (P0) ⭐

Saat ada pilihan terkait judi, muncul dua suara batin: 😈 **Dorongan** dan 😇 **Akal Sehat**. Tampilan pilihan berubah sesuai nilai `dorongan`.

| Nilai `dorongan` | Efek pada pilihan |
|---|---|
| 0 – 39 | Normal. Semua tombol berukuran sama, tanpa timer |
| 40 – 59 | Tombol "Main lagi" sedikit lebih besar (110%) dan berkedip pelan |
| 60 – 79 | Tombol "Berhenti" mengecil (85%) dan transparansinya 70%. **Timer 8 detik** |
| 80 – 100 | Tombol "Berhenti" 70% dan transparansi 50%. "Main lagi" bergetar. **Timer 5 detik**. Ada peluang 30% teks "Berhenti" berganti sendiri menjadi *"...satu putaran lagi"* selama 1 detik |

**Requirement:**
- FR-4.1: Kalau timer habis, otomatis terpilih opsi Dorongan. Ini menggambarkan perilaku impulsif.
- FR-4.2: Tombol "Berhenti" **harus tetap bisa diklik** di semua level, supaya pemain selalu punya pilihan untuk pulih.
- FR-4.3: Memilih "Berhenti" saat `dorongan` ≥ 60 memberi `stres +10` (rasa *sakau*) dan `dorongan -10`.
- FR-4.4: Saat stres ≥ 70, terdengar SFX detak jantung dan layar sedikit blur atau bergoyang (lihat M9).

---

### M5. Simulasi HP Raka (P0)

Antarmuka HP yang bisa dibuka lewat ikon HP di HUD.

| Aplikasi | Fungsi | Prioritas |
|---|---|---|
| **Chat** | Percakapan dengan Ibu, Sari, Bima, Dinda, grup kelas, dan DM Admin Gacor. Pemain memilih balasan | P0 |
| **E-Wallet** | Menampilkan `saldo` dan riwayat transaksi (deposit, kiriman Ibu, gaji) | P0 |
| **Notifikasi** | Pop-up pesan masuk, iklan slot, tagihan pinjol | P0 |
| **Pinjol** | Aplikasi pinjaman fiktif. Bunga terus bertambah setiap hari dalam game | P1 |
| **Kalender** | Hari ke-berapa, deadline UKT, jadwal ujian | P2 |

**Requirement:**
- FR-5.1: Riwayat chat tersimpan dan bisa dibaca ulang.
- FR-5.2: Balasan chat bisa mengubah stat dan flag (terhubung dengan M1 dan M2).
- FR-5.3: Di Bab 4B, notifikasi teror DC muncul bertumpuk (minimal 10 dalam 5 detik) dengan SFX getar.
- FR-5.4: Kontak menampilkan ikon hati sesuai `trust_ibu` dan `trust_sari`.

---

### M6. Buku Kas: Laporan Akhir (P0)

Layar ringkasan yang muncul setelah ending, sebelum kredit.

| Data | Sumber |
|---|---|
| Total deposit | `total_deposit` |
| Total kemenangan | `total_menang` |
| **Rugi bersih** | `total_deposit - total_menang` |
| Utang pinjol (jika ada) | `utang_pinjol` |
| Jam tidur yang hilang | `jam_begadang` (+3 setiap adegan main tengah malam) |
| Jumlah kebohongan | `jumlah_bohong` |
| Nilai Dorongan akhir | `dorongan` (stat tersembunyi akhirnya terlihat) |

- FR-6.1: Angka tampil dengan animasi menghitung naik (*count-up*).
- FR-6.2: Ditutup dengan satu kalimat reflektif sesuai ending.

---

### M7. Codex "Fakta Judol" (P1)

- FR-7.1: Istilah penting di dialog diberi warna/garis bawah. Saat muncul pertama kali, istilah itu otomatis masuk ke codex dengan notifikasi *"📖 Entri baru: Near-Miss"*.
- FR-7.2: Codex bisa dibuka kapan saja dari menu tanpa memutus cerita.
- FR-7.3: Minimal 10 entri:

| # | Entri | Kategori |
|---|---|---|
| 1 | RTP (Return to Player) | Cara kerja judol |
| 2 | Efek Near-Miss | Psikologi |
| 3 | Beginner's Luck buatan | Cara kerja judol |
| 4 | Gambler's Fallacy | Psikologi |
| 5 | Chasing Losses | Psikologi |
| 6 | Sunk Cost Fallacy | Psikologi |
| 7 | Bonus deposit & "jam gacor" | Taktik pemasaran |
| 8 | Pinjol legal vs ilegal | Keuangan |
| 9 | Penyalahgunaan data pribadi | Keamanan digital |
| 10 | Aturan hukum tentang judi di Indonesia | Hukum |
| 11 | Cara melapor situs/iklan judol | Aksi |
| 12 | Tempat mencari bantuan | Kesehatan mental |

> ⚠️ Entri hukum, kanal pelaporan, dan layanan bantuan **wajib dicek ulang ke sumber resmi terbaru** sebelum dimasukkan.

---

### M8. Galeri Ending & Flowchart (P1)

- FR-8.1: Galeri menampilkan 5 slot ending. Ending yang belum terbuka tampil sebagai siluet "???" beserta petunjuk singkat.
- FR-8.2: Flowchart menampilkan node bab dan cabang. Node yang sudah dilewati diberi warna.
- FR-8.3: Progres galeri tersimpan permanen (*persistent*), terpisah dari slot save.

---

### M9. Efek Audio-Visual Dinamis (P1)

| Pemicu | Efek |
|---|---|
| `stres` ≥ 70 | Vignette gelap di tepi layar, SFX detak jantung, BGM sedikit diredam |
| Near-miss di slot | *Screen shake* ringan + SFX "hampir" |
| Jackpot palsu | Flash putih + partikel koin + SFX meriah |
| Notifikasi DC | Getar layar + SFX vibrate beruntun |
| Kebohongan | SFX "dung" pelan + notifikasi konsekuensi |

---

### M10. Fitur Standar VN (P0)

Save/Load (minimal 6 slot), auto-play, skip teks yang sudah dibaca, riwayat dialog (*backlog*), pengaturan volume BGM/SFX/Voice, kecepatan teks, dan mode layar penuh.

---

## 7. Logika Penentuan Ending

Ending dicek berurutan dari atas. Ending pertama yang syaratnya terpenuhi adalah ending yang didapat.

```python
if not klik_link:
    ending = "RAHASIA_TIDAK_PERNAH_MULAI"
elif dorongan >= 70:
    ending = "SATU_PUTARAN_LAGI"      # loop kembali ke Bab 2
elif ambil_pinjol and trust_ibu < 30 and trust_sari < 30:
    ending = "KEHILANGAN"
elif hapus_aplikasi and jujur_ke_ibu and trust_ibu >= 50 and dorongan < 40:
    ending = "PULIH"
else:
    ending = "BANGKIT_PERLAHAN"
```

| Ending | Ringkasan |
|---|---|
| ✅ Pulih | Mengaku ke keluarga, memblokir situs, konseling, mencicil utang |
| ⚖️ Bangkit Perlahan | Berhenti, tapi utang dan rasa malu masih ada. Pemulihan adalah proses |
| 🔁 Satu Putaran Lagi | Berjanji berhenti, lalu membuka aplikasi lagi jam 2 pagi (loop) |
| 💔 Kehilangan | Kehilangan kuliah, pekerjaan, dan kepercayaan keluarga |
| 🌟 Tidak Pernah Mulai | Menolak sejak awal, lalu muncul teks *"Tapi Bima tidak seberuntung kamu..."* |

---

## 8. Kebutuhan Non-Fungsional

| ID | Kebutuhan |
|---|---|
| NFR-1 | Berjalan lancar di laptop spesifikasi rendah (RAM 4 GB, tanpa GPU khusus) |
| NFR-2 | Resolusi dasar 1920×1080, bisa diskalakan ke 1280×720 |
| NFR-3 | Ukuran build ≤ 500 MB |
| NFR-4 | Seluruh teks berbahasa Indonesia yang santai, tanpa kata kasar berlebihan |
| NFR-5 | Waktu loading antar-adegan ≤ 2 detik |
| NFR-6 | Tidak memakai nama, logo, atau tautan situs judi asli |
| NFR-7 | Tidak menggambarkan tindakan menyakiti diri secara eksplisit. Ada layar informasi bantuan di akhir game |
| NFR-8 | Ada peringatan konten (*content warning*) di awal game |

---

## 9. Kebutuhan Aset Multimedia

| Jenis | Jumlah | Keterangan |
|---|---|---|
| Sprite karakter | 5 karakter × 2–5 ekspresi | Raka, Bima, Sari, Ibu, Dinda (lihat rincian di bawah) |
| Background | 8 | Kos (siang/malam), kampus, kafe, rumah kampung, warung, jalan, kamar gelap |
| CG adegan | 5 | Satu per ending |
| UI | HP, mesin slot, HUD stat, codex, buku kas, galeri, menu | Gaya konsisten |
| BGM | 5 | Santai, ceria, tegang, sedih, harapan |
| SFX | ± 15 | Notifikasi, getar, slot berputar, jackpot, near-miss, detak jantung, telepon, pintu, langkah kaki |
| Voice (barks) | ± 20 klip pendek | "Hah?!", "Raka...", "Sekali lagi!" |

### 9.1 Rincian Ekspresi Karakter (Sinkron dengan Naskah)

| Karakter | Peran Tampil | Ekspresi yang Dibutuhkan |
|---|---|---|
| **Sari** | Sprite penuh (Bab 1, 2, 4A, 5) | `normal/senyum`, `khawatir/cemas`, `kaget`, `serius/curiga`, `kecewa/sedih` (5) |
| **Bima** | Sprite penuh (Bab 1 & Bab 4) | `tengil/senyum bangga`, `ketawa santai`, `lesu/pucat`, `menyesal/nunduk` (4) |
| **Ibu** | Sprite penuh (Bab 5) + profil HP | `hangat/senyum` (profil HP), `khawatir`, `sedih`, `kecewa` (4) |
| **Raka** | *Side image* kotak dialog + profil HP (POV) | `normal`, `senyum/lega`, `pusing/capek`, `panik/kaget`, `terpuruk/nunduk` (5) |
| **Dinda** | Profil HP / potret layar telepon & foto | `ceria/semangat`, `murung/sedih` (+ opsional `bangga` seragam SMA untuk epilog) (2–3) |

> **Catatan:** **Admin "Gacor"** dan **Penagih Pinjol (DC)** tidak membutuhkan sprite manusia penuh—cukup ikon/avatar kecil di antarmuka chat HP. **Mas Ardi** (bos kafe) dan **Mas Dedi** (servis laptop) hanya muncul lewat suara (*offscreen*) dan chat HP.

---

## 10. Teknologi

| Komponen | Rekomendasi | Alasan |
|---|---|---|
| Engine | **Ren'Py 8.x** (Python) | Khusus visual novel, gratis, mendukung *screen language* untuk UI HP & mini-game |
| Gambar | Krita / Ibis Paint / Photoshop | Sprite, background, UI |
| Audio | Audacity + aset bebas lisensi | Editing BGM/SFX |
| Versi kode | Git + GitHub | Kolaborasi dan backup |

> Alternatif: Unity (lebih fleksibel, tapi kurva belajarnya lebih tinggi) atau Godot + plugin Dialogic.

---

## 11. Rencana Pengerjaan (Milestone)

Total waktu pengerjaan: **7 hari**. Pengumpulan aset dikerjakan paralel dengan pembuatan, dan placeholder dipakai sejak awal.

| Hari | Target |
|---|---|
| 1 | Finalisasi konsep, naskah Bab 1–2, flowchart cerita, desain karakter |
| 2 | Naskah Bab 3–5 + semua ending, rancangan UI, mulai sprite & background |
| 3 | Setup Ren'Py: sistem stat (M1), pilihan & flag (M2), mini-game slot (M3) |
| 4 | Bisikan (M4), simulasi HP (M5), input naskah Bab 1–3, kumpulkan audio |
| 5 | Input naskah Bab 4–5 + ending, buku kas (M6), codex (M7), galeri (M8), aset final |
| 6 | Uji black box semua cabang, playtest, perbaikan bug, efek AV (M9) |
| 7 | Build final Windows, unggah game, laporan & presentasi |

> Jika waktu tidak cukup, fitur P1/P2 (flowchart, kalender HP, voice) dipotong lebih dulu.

---

## 12. Risiko & Mitigasi

| Risiko | Dampak | Mitigasi |
|---|---|---|
| Aset gambar tidak selesai | Tinggi | Pakai placeholder sejak awal, prioritaskan sprite Raka & BG utama |
| Cerita terlalu panjang | Sedang | Batasi tiap bab ± 5 menit, potong adegan non-esensial |
| Mekanik slot terkesan "mempromosikan" judi | Tinggi | Wajib ada "Lihat di Balik Layar" + buku kas, dan tidak ada ending yang memberi hadiah karena berjudi |
| Informasi hukum/layanan bantuan keliru | Sedang | Verifikasi ke sumber resmi sebelum rilis |
| Bug pada logika ending | Sedang | Buat tabel uji untuk tiap kombinasi syarat ending |

---

## 13. Rencana Pengujian

- **Uji fungsional:** setiap pilihan mengubah stat dan flag sesuai naskah, dan setiap ending bisa dicapai.
- **Uji alur:** minimal 5 jalur permainan (satu per ending) dimainkan dari awal sampai akhir.
- **Playtest pengguna:** 10–15 responden, mengisi kuesioner sebelum dan sesudah bermain (pemahaman istilah, keterlibatan emosi, keinginan main ulang).

---

*Dokumen ini akan diperbarui seiring perkembangan proyek.*
