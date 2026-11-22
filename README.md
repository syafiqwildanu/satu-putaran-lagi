# Satu Putaran Lagi

![Engine](https://img.shields.io/badge/Engine-Ren'Py%208.5.3-e63946?style=flat-square)
![Resolution](https://img.shields.io/badge/Resolution-1920x1080-1d3557?style=flat-square)
![Endings](https://img.shields.io/badge/Endings-5%20(4%20Utama%20%2B%201%20Rahasia)-f59e0b?style=flat-square)
![Project](https://img.shields.io/badge/Universitas%20Sriwijaya-Projek%20Multimedia%202026-2a9d8f?style=flat-square)

**Visual Novel Edukasi Interaktif tentang Bahaya Judi Online (*Judol*)**

> *"Cuma sekali ini lagi."* — Kalimat paling mahal yang selalu diulang oleh korban judi online.

---

## Tentang Proyek

**Satu Putaran Lagi** adalah game visual novel edukasi berbasis **Ren'Py** yang menempatkan pemain sebagai **Raka**, seorang mahasiswa rantau yang sedang berjuang menyeimbangkan kuliah, kerja paruh waktu di kafe, dan kebutuhan hidup sehari-hari. Ketika tekanan finansial datang bersamaan dengan ajakan mencoba situs slot daring, setiap keputusan kecil yang diambil pemain akan memicu konsekuensi jangka pendek maupun tertunda terhadap keuangan, akademik, kesehatan mental, hingga kepercayaan keluarga dan sahabat.

Game ini dirancang untuk **tidak menggurui lewat ceramah satu arah**. Sebaliknya, pemain diajak merasakan langsung bagaimana sistem judi online memanipulasi psikologi penggunanya—lalu melihat transparansi di balik mekanisme tersebut di akhir permainan.

- **Durasi bermain:** ± 15–20 menit per *playthrough*
- **Target audiens:** Pelajar SMA, mahasiswa, dan masyarakat umum
- **Konteks proyek:** Projek Multimedia — Universitas Sriwijaya (2026)

---

## Fitur & Mekanik Utama

| Fitur | Deskripsi |
|---|---|
| **5 Bab Cerita & 5 Ending** | Terdiri dari 4 ending utama (*Pulih*, *Bangkit Perlahan*, *Satu Putaran Lagi (Loop)*, *Kehilangan*) dan 1 *Ending Rahasia: Tidak Pernah Mulai*. |
| **Sistem Stat Dinamis & Tersembunyi** | Memantau **Saldo**, **Stres**, **Akademik/Kerja**, **Kepercayaan Ibu**, dan **Kepercayaan Sari**, ditambah stat tersembunyi **Dorongan (Kecanduan)** yang baru terungkap di layar akhir. |
| **Mini-Game Slot Terskrip (*GACOR88*)** | Mesin slot fiktif yang hasilnya sengaja diskrip untuk mensimulasikan *beginner's luck*, efek *near-miss*, dan jebakan *chasing losses* (tanpa uang asli). |
| **Lihat di Balik Layar** | Fitur refleksi pasca-ending yang membongkar log putaran slot dan memperlihatkan rekayasa psikologis di balik tiap putaran. |
| **Sistem *Bisikan* Kecanduan** | Ketika tingkat dorongan meningkat, narasi internal dan pilihan keputusan ikut terdistorsi untuk menggambarkan tekanan adiksi. |
| **Simulasi Smartphone (HP Raka)** | Antarmuka HP interaktif berisi **Chat** (Ibu, Dinda, Sari, Bima, Mas Dedi, Mas Ardi, Admin GACOR88, Penagih Pinjol), **E-Wallet & Mutasi**, **Pinjol CepatCair**, dan **Kontak**. |
| **Buku Kas (Laporan Jujur)** | Rangkuman akhir total deposit, total kemenangan, kerugian bersih, utang pinjol, jam begadang, serta jumlah kebohongan sepanjang permainan. |
| **Codex "Fakta Judol" (12 Entri)** | Ensiklopedia edukasi yang terbuka otomatis saat istilah ditemukan (RTP, *near-miss*, *gambler's fallacy*, pinjol ilegal, sebar data, hukum 2026, kanal lapor, dan konseling). |
| **Galeri Ending & Flowchart Cerita** | Sistem progres permanen lintas *playthrough* untuk melacak cabang cerita dan membuka seluruh ending. |

---

## Karakter Utama

| Karakter | Peran |
|---|---|
| **Raka** | Protagonis; mahasiswa rantau yang bekerja paruh waktu di kafe untuk mencukupi biaya kos dan kuliah. |
| **Bima** | Teman kampus yang mengenalkan Raka pada tautan situs slot daring. |
| **Sari** | Sahabat dekat di kampus yang paling cepat menyadari perubahan perilaku Raka. |
| **Ibu** | Ibu Raka di kampung halaman yang menaruh kepercayaan dan harapan besar pada pendidikan anak-anaknya. |
| **Dinda** | Adik Raka yang sedang bersiap melanjutkan sekolah menengah atas. |

---

## Struktur Repositori

```text
.
├── SatuPutaranLagi/                # Folder proyek game Ren'Py (siap dijalankan)
│   ├── CREDITS.txt                 # Daftar kredit & lisensi aset
│   └── game/
│       ├── options.rpy             # Konfigurasi proyek & metadata game
│       ├── gui.rpy                 # Konfigurasi antarmuka 1920x1080
│       ├── screens.rpy             # Definisi layar utama, menu, dan navigasi
│       ├── 01_variables.rpy        # Variabel global, persistent, & helper stat/HP
│       ├── 02_images.rpy           # Deklarasi sprite karakter, latar, dan CG
│       ├── 03_codex_data.rpy       # 12 entri Codex Fakta Judol + sumber resmi 2026
│       ├── 04_ui_hud_bisikan.rpy   # HUD stat, toast notifikasi, & mekanik Bisikan
│       ├── 05_ui_hp.rpy            # Simulasi smartphone (Chat, E-Wallet, Pinjol, Kontak)
│       ├── 06_slot_minigame.rpy    # Mini-game slot terskrip (GACOR88)
│       ├── 07_endscreen_extras.rpy # Buku Kas, Lihat di Balik Layar, Galeri, & Flowchart
│       ├── script.rpy              # Titik masuk cerita
│       ├── bab1.rpy – bab5.rpy     # Naskah interaktif Bab 1 hingga Bab 5
│       ├── endings.rpy             # Implementasi 5 cabang ending
│       ├── images/                 # Sprite karakter, background, CG ending, & ikon UI
│       ├── audio/                  # Musik latar (BGM) & efek suara (SFX)
│       └── gui/                    # Aset grafis antarmuka Ren'Py
├── docs/                           # Dokumen perancangan & produksi
│   ├── GDD_Satu_Putaran_Lagi.md    # Game Design Document
│   ├── PRD_Satu_Putaran_Lagi.md    # Product Requirements Document
│   ├── Naskah_Satu_Putaran_Lagi.md # Naskah dialog lengkap
│   └── Proposal_Satu_Putaran_Lagi.docx
├── .gitignore
└── README.md
```

> **Catatan:** Seluruh aset final (gambar, audio, dan GUI) sudah tertanam mandiri di dalam `SatuPutaranLagi/game/`. File kompilasi sementara Ren'Py (`*.rpyc`, `cache/`, `saves/`) dan arsip aset mentah dikecualikan melalui `.gitignore` agar repositori tetap ringan.

---

## Cara Menjalankan Game

### Prasyarat
- Unduh dan pasang **Ren'Py SDK 8.5.3** (atau versi 8.x yang kompatibel) dari [renpy.org](https://www.renpy.org/latest.html).

### Menjalankan via Ren'Py Launcher (Disarankan)
1. **Clone** repositori ini ke komputer Anda:
   ```bash
   git clone https://github.com/syafiqwildanu/satu-putaran-lagi.git
   ```
2. Buka **Ren'Py Launcher**.
3. Klik menu **preferences** (pojok kanan bawah) → klik nilai pada **Projects Directory**.
4. Pilih **folder root repositori ini** (folder induk yang di dalamnya terdapat folder `SatuPutaranLagi`, **bukan** masuk langsung ke dalam folder `SatuPutaranLagi`).
5. Klik **Return**. Proyek **`SatuPutaranLagi`** akan muncul pada daftar proyek di sebelah kiri.
6. Pilih **`SatuPutaranLagi`**, lalu klik **Launch Project**.

### Menjalankan / Verifikasi via Command Line (Opsional)
```powershell
# Menjalankan game langsung (Windows)
& "C:\path\to\renpy-8.5.3-sdk\renpy.exe" ".\SatuPutaranLagi"

# Menjalankan pemeriksaan skrip (lint)
& "C:\path\to\renpy-8.5.3-sdk\renpy.exe" ".\SatuPutaranLagi" lint
```

---

## Dokumentasi Proyek

- [Game Design Document (GDD)](docs/GDD_Satu_Putaran_Lagi.md)
- [Product Requirements Document (PRD)](docs/PRD_Satu_Putaran_Lagi.md)
- [Naskah Cerita Lengkap](docs/Naskah_Satu_Putaran_Lagi.md)
- [Proposal Proyek (.docx)](docs/Proposal_Satu_Putaran_Lagi.docx)

---

## Kredit & Lisensi Aset

Rincian lengkap tersedia di [`SatuPutaranLagi/CREDITS.txt`](SatuPutaranLagi/CREDITS.txt):

- **Engine:** [Ren'Py 8.5.3](https://www.renpy.org/)
- **Sprite Karakter:**
  - *Raka & Bima:* ["Male Sprite for Visual Novel" oleh Sutemo](https://sutemo.itch.io/male-character-sprite-for-visual-novel)
  - *Sari, Ibu, & Dinda:* Ilustrasi 2D Anime Custom untuk proyek edukasi ini
- **Latar Belakang & CG:** Uncle Mugen / *mugenjohncel* (Free VN Backgrounds) serta ilustrasi CG custom
- **Audio:**
  - *BGM:* [OpenGameArt.org](https://opengameart.org/) (CC0 Public Domain)
  - *SFX:* [Kenney Interface Sounds](https://kenney.nl/) (CC0 Public Domain) & efek suara sintetis tambahan

---

## Kanal Bantuan & Pelaporan Resmi (Indonesia)

Jika Anda atau orang terdekat membutuhkan bantuan terkait kecanduan judi online, pinjol ilegal, atau ingin melaporkan situs/iklan perjudian daring:

- **Pelaporan Situs, Konten & Rekening Judol (Kemkomdigi):**
  - Situs web: [aduankonten.id](https://aduankonten.id) | [cekrekening.id](https://cekrekening.id) | [aduannomor.id](https://aduannomor.id)
  - WhatsApp Aduan Konten: `0811-9224-545`
  - WhatsApp Chatbot Stop Judi Online: `0811-1001-5080`
- **Konseling & Kesehatan Mental Gratis 24 Jam (Kemenkes RI):**
  - Situs web: [www.healing119.id](https://www.healing119.id) atau telepon `119` ekstensi `8`
  - Halo Kemenkes: `1500-567` atau WhatsApp `0811-10-500-567`
- **Pengaduan Pinjol Ilegal (OJK / Satgas PASTI):**
  - Kontak OJK: `157` | WhatsApp: `081-157-157-157`
  - Situs web: [kontak157.ojk.go.id](https://kontak157.ojk.go.id) | Email: `satgaspasti@ojk.go.id`

---

## Tim Pengembang

Dikembangkan sebagai **Projek Multimedia — Universitas Sriwijaya (2026)**.

> *Silakan tambahkan daftar nama anggota kelompok & NIM di bagian ini sesuai kebutuhan pengumpulan tugas.*
