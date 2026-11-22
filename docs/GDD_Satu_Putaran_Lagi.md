# 🎰 "SATU PUTARAN LAGI": Game Design Document (Draft v1)

> Visual novel edukasi tentang bahaya judi online (judol). Pemain mengikuti hidup **Raka**: sebelum kenal judol, saat terjerat, sampai akibat yang datang setelahnya. Setiap keputusan pemain punya konsekuensi, ada yang langsung terasa dan ada yang baru muncul belakangan.

| Info | Detail |
|---|---|
| Genre | Visual Novel, Drama, Edukasi |
| Target pemain | Remaja–dewasa muda (15–25 tahun) |
| Durasi 1x main | ± 20–30 menit |
| Jumlah ending | 4 ending + 1 ending rahasia |
| Pesan utama | Judol **didesain** supaya pemainnya kalah. Yang kamu rasakan sebagai "hampir menang" itu memang sengaja dibuat. |

---

## 1. Karakter

| Karakter | Peran | Fungsi dalam cerita |
|---|---|---|
| **Raka** (20) | Protagonis, mahasiswa rantau, kerja part-time di kafe | Dikendalikan pemain. Butuh uang untuk ganti laptop yang rusak dan bantu bayar UKT. |
| **Bima** (21) | Teman satu kos | Yang pertama mengenalkan judol. Sering pamer "menang". Nasibnya ikut berubah tergantung pilihan pemain. |
| **Sari** (20) | Sahabat dan teman sekelas | Suara akal sehat. Kepercayaannya bisa naik atau hancur. |
| **Ibu** | Penjual kue di kampung | Taruhan emosional terbesar. Sering kirim chat dan uang. |
| **Dinda** (15) | Adik Raka | Mau masuk SMA dan butuh biaya. Muncul lewat chat dan telepon. |
| **"Admin Gacor"** | Akun admin situs judol | Muncul di DM dengan bujukan seperti bonus deposit, "pola gacor", dan "jam hoki". |
| **Debt collector pinjol** | Antagonis di babak akhir | Teror lewat telepon dan chat, lalu menyebar data ke kontak. |

---

## 2. Struktur Cerita (5 Bab)

```mermaid
flowchart TD
    A["Bab 1: Hidup Biasa"] --> B{"Klik link dari Bima?"}
    B -- Tidak --> S["🌟 Ending Rahasia: Tidak Pernah Mulai"]
    B -- Ya --> C["Bab 2: Kemenangan Pertama"]
    C --> D["Bab 3: Kejar Kekalahan"]
    D --> E{"Ambil pinjol?"}
    E -- Tidak --> F["Bab 4A: Terjepit"]
    E -- Ya --> G["Bab 4B: Jurang"]
    F --> H["Bab 5: Titik Balik"]
    G --> H
    H --> E1["✅ Ending Pulih"]
    H --> E2["⚖️ Ending Bangkit Perlahan"]
    H --> E3["🔁 Ending Satu Putaran Lagi"]
    H --> E4["💔 Ending Kehilangan"]
```

### Bab 1: Hidup Biasa (sebelum kenal judol)
- Perkenalan kehidupan Raka: kuliah, kerja di kafe, telepon dengan Ibu, laptop rusak saat deadline tugas.
- Bima pamer saldo "menang Rp2 juta dari 50 ribu". Iklan slot muncul di siaran live streamer favorit Raka.
- **Pilihan kunci:** klik link dari Bima / tolak / tanya Sari dulu.
- 🎓 *Edukasi:* cara judol menyusup lewat iklan influencer, komentar spam, dan teman sendiri.

### Bab 2: Kemenangan Pertama
- Raka coba deposit Rp50.000. **Mini-game slot**: 3 putaran pertama **pasti menang** (sesuai skrip).
- Admin Gacor kirim DM: "Bonus new member 100%!", "Jam gacor jam 2 pagi kak".
- Raka mulai main tengah malam dan sering terlambat kuliah.
- 🎓 *Edukasi:* *beginner's luck* yang disengaja, efek **near-miss** ("hampir jackpot"), dan RTP.

### Bab 3: Kejar Kekalahan
- Kemenangan berhenti. Saldo turun terus. Raka mulai pakai uang makan, lalu uang UKT kiriman Ibu.
- Mulai berbohong: ke Ibu ("uangnya buat buku"), ke Sari ("aku sakit"), ke bos kafe.
- **Pilihan kunci:** jujur atau bohong, berhenti atau "balikin modal dulu", jual HP atau ambil pinjol.
- 🎓 *Edukasi:* *chasing losses*, *gambler's fallacy* ("sudah kalah 10x, pasti habis ini menang"), *sunk cost*.

### Bab 4: Terjepit / Jurang
- **4A (tanpa pinjol):** utang ke teman, hubungan dengan Sari dan Bima retak, nilai anjlok, dipecat dari kafe.
- **4B (dengan pinjol):** bunga membengkak, teror DC, foto Raka disebar ke kontak HP termasuk Ibu dan dosen.
- Twist: Bima ternyata sudah lebih dulu terjerat. Ia menjual motor dan berhenti kuliah.
- 🎓 *Edukasi:* pinjol ilegal vs legal, penyalahgunaan data pribadi, dan dampak judol ke keluarga.

### Bab 5: Titik Balik
- Ibu datang ke kos tanpa kabar, atau Sari mengonfrontasi Raka (tergantung stat).
- Pilihan akhir ditentukan oleh **akumulasi stat dan pilihan sebelumnya**, tidak cukup satu pilihan terakhir saja.

---

## 3. Ending

| Ending | Syarat (contoh) | Isi |
|---|---|---|
| ✅ **Pulih** | Kepercayaan tinggi, jujur ke Ibu, Dorongan rendah | Raka mengaku, memblokir semua situs, ikut konseling, dan mencicil utang dibantu keluarga. |
| ⚖️ **Bangkit Perlahan** | Stat campuran | Raka berhenti, tapi utang dan rasa malu masih ada. Ending realistis: pemulihan itu proses. |
| 🔁 **Satu Putaran Lagi** | Dorongan tinggi di akhir | Raka bilang akan berhenti, lalu jam 2 pagi membuka aplikasi lagi. Layar kembali ke adegan Bab 2 (loop). |
| 💔 **Kehilangan** | Kepercayaan dan uang hancur, ambil pinjol | Raka kehilangan kuliah, pekerjaan, dan kepercayaan keluarga. Dinda batal masuk SMA pilihannya. |
| 🌟 **Rahasia: Tidak Pernah Mulai** | Menolak link di Bab 1 | Ending singkat dan damai. Lalu muncul teks: *"Tapi Bima tidak seberuntung kamu..."* yang memancing pemain untuk main ulang. |

> [!IMPORTANT]
> Hindari menggambarkan percobaan bunuh diri atau tindakan menyakiti diri secara eksplisit. Kalau ingin menyinggung beratnya tekanan mental, tampilkan secara tersirat dan sertakan **informasi layanan bantuan** di akhir game.

---

## 4. Sistem Stat & Konsekuensi

| Stat | Tampil? | Pengaruh |
|---|---|---|
| 💰 **Saldo** | Ya (aplikasi e-wallet di HP) | Menentukan bisa makan, bayar UKT, dan bayar utang |
| 🧠 **Stres** | Ya | Kalau tinggi, layar mulai blur dan suara jantung terdengar |
| 🤝 **Kepercayaan** (Ibu, Sari) | Ya, berupa ikon hati di kontak HP | Membuka atau menutup ending baik |
| 📚 **Akademik/Kerja** | Ya | Nilai dan status pekerjaan |
| 🎰 **Dorongan** (Kecanduan) | **Tersembunyi**, baru ditampilkan di akhir | Stat terpenting. Memengaruhi mekanik "Bisikan" (lihat di bawah) |

### Konsekuensi tertunda (*delayed consequence*)
Muncul notifikasi kecil seperti di game Telltale:
> 💬 *"Ibu akan mengingat ini."*

Contoh: kebohongan soal uang buku di Bab 3 akan terbongkar di Bab 5 saat Ibu menelepon pihak kampus.

---

## 5. Mekanik Unggulan ⭐

### ① Mini-game Slot "Jujur"
- Pemain benar-benar memutar slot di dalam game.
- Hasilnya **diatur oleh skrip**: menang di awal, lalu banyak *near-miss*, lalu kalah terus.
- Di akhir game ada fitur **"Lihat di Balik Layar"** yang menunjukkan kode dan peluang aslinya, misalnya *"Peluang jackpot yang kamu kejar: 0,001%. Putaran 1–3 memang dibuat menang."*
- 👉 Ini momen edukasi paling kuat karena pemain mengalami sendiri manipulasinya.

### ② "Bisikan": Pilihan yang Dipengaruhi Kecanduan
- Ada dua suara batin: 😈 **Dorongan** dan 😇 **Akal Sehat**.
- Semakin tinggi stat Dorongan:
  - tombol "Berhenti" **mengecil dan memudar**, sedangkan tombol "Main lagi" membesar dan bergetar,
  - muncul **timer**, jadi pemain harus memilih cepat seperti orang yang sedang impulsif,
  - kadang teks pilihan "Berhenti" berubah sendiri menjadi *"...satu putaran lagi"*.
- 👉 Pemain merasakan langsung bagaimana kecanduan **mengambil alih kendali**.

### ③ Simulasi HP Raka
- Grup chat, chat Ibu, DM Admin Gacor, aplikasi e-wallet, dan notifikasi pinjol.
- Pemain memilih balasan chat (jujur atau bohong), dan riwayat chat bisa dibaca ulang.
- Di Bab 4B, notifikasi teror DC menumpuk memenuhi layar.

### ④ Buku Kas (Laporan Akhir)
Di akhir game muncul ringkasan yang jujur:
> Total deposit: Rp4.750.000 · Total menang: Rp350.000 · **Rugi bersih: Rp4.400.000**
> Jam tidur yang hilang: 63 jam · Kebohongan: 7 kali

### ⑤ Codex "Fakta Judol"
Setiap istilah baru otomatis masuk ke ensiklopedia: RTP, *near-miss*, *gambler's fallacy*, *chasing losses*, pinjol ilegal, aturan hukum terkait judi, dan cara melapor situs judol.

### ⑥ Galeri Ending & Flowchart
Pemain bisa melihat cabang yang sudah dan belum terbuka, sehingga terdorong untuk main ulang.

---

## 6. Contoh Adegan + Pilihan

> **[Bab 3, Kos Raka, 02.14 dini hari]**
> *(Saldo: Rp12.000 · uang UKT Rp2.500.000 baru masuk dari Ibu)*
> 😈 **Dorongan:** "Tinggal sekali lagi. Pakai 500 ribu aja, kalau menang langsung balik modal."
> 😇 **Akal Sehat:** "Itu uang Ibu jualan kue berbulan-bulan..."

| Pilihan | Konsekuensi langsung | Konsekuensi tertunda |
|---|---|---|
| Deposit Rp500.000 | Dorongan +20, Saldo −500rb | UKT tidak terbayar di Bab 4 |
| Tutup aplikasi, chat Sari | Stres +10, Dorongan −10 | Sari menjadi penolong di Bab 5 |
| Hapus aplikasi + blokir situs | Dorongan −25 (muncul godaan dari Admin) | Membuka syarat Ending Pulih |

---

## 7. Daftar Aset (Scope Proyek)

| Jenis | Jumlah minimal |
|---|---|
| Sprite karakter | 5 karakter × 4–5 ekspresi |
| Background | 8 (kos, kampus, kafe, kamar malam, rumah kampung, warung, jalan, layar HP) |
| CG (gambar adegan spesial) | 4–5 (satu per ending) |
| BGM | 5 (santai, ceria, tegang, sedih, harapan) |
| SFX | notifikasi HP, putaran slot, jackpot, detak jantung, telepon, pintu |
| UI khusus | HP, mesin slot, stat bar, codex, buku kas |

---

## 8. Catatan Penting

> [!NOTE]
> Sebelum memasukkan pasal hukum, nomor layanan konseling, dan kanal pelaporan situs judol ke codex, **cek ulang ke sumber resmi yang terbaru** supaya informasinya akurat.

> [!TIP]
> Jangan pernah menampilkan nama atau logo situs judol asli. Pakai nama fiktif, misalnya *"GACOR88"* atau *"SlotHoki"*.
