## 01_variables.rpy — Variabel global, persistent progress, dan helper sistem stat/HP/Codex

## Progres permanen lintas playthrough (Galeri Ending, Flowchart, Codex)
default persistent.unlocked_endings = []
default persistent.visited_nodes = []
default persistent.unlocked_codex = []

## Stat utama Raka (M1)
default saldo = 850000
default stres = 20
default trust_ibu = 80
default trust_sari = 70
default akademik = 70
default dorongan = 0

## Penghitung Buku Kas (M6)
default total_deposit = 0
default total_menang = 0
default utang_pinjol = 0
default jam_begadang = 0
default jumlah_bohong = 0

## Flag cerita utama (M2)
default klik_link = False
default curhat_sari_bab1 = False
default pakai_uang_ukt = False
default bohong_uang_buku = False
default ambil_pinjol = False
default hapus_aplikasi = False
default tolong_bima = False
default jujur_ke_ibu = False

## State UI & Mekanik
default hud_visible = False
default stat_toast_text = ""
default stat_toast_id = 0
default consequence_toast = ""
default consequence_toast_id = 0
default codex_toast = ""
default codex_toast_id = 0
default hp_unread = 0
default hp_active_contact = "Ibu"
default hp_chats = {
    "Ibu": [],
    "Dinda": [],
    "Sari": [],
    "Bima": [],
    "Mas Dedi": [],
    "Mas Ardi": [],
    "Admin GACOR88": [],
    "Penagih Pinjol": [],
}
default hp_transactions = [
    ("Gaji shift kafe mingguan (Mas Ardi)", "+Rp350.000", "#4ade80"),
    ("Sisa uang bulanan kosan", "+Rp500.000", "#4ade80"),
]

## State Mini-game Slot (M3)
default slot_spin_count = 0
default slot_log = []
default slot_reels = ["coin", "diamond", "bell"]
default slot_last_msg = "Pilih nominal taruhan lalu tekan PUTAR."
default slot_last_win_banner = ""
default slot_spinning = False
default slot_site_balance = 0
default slot_pending_sfx = ""

## Tracking alur & ending
default visited_this_run = []
default last_ending_id = ""

init python:
    def fmt_rp(angka):
        s = "{:,}".format(int(max(0, angka))).replace(",", ".")
        return "Rp" + s

    def clamp(val, lo, hi):
        return max(lo, min(hi, val))

    def _push_stat_toast(msg):
        store.stat_toast_text = msg
        store.stat_toast_id += 1
        renpy.show_screen("toast_stat", tid=store.stat_toast_id)

    def ubah_stat(saldo_d=0, stres_d=0, ibu_d=0, sari_d=0, akd_d=0, dor_d=0, tx_label=None, notif=True):
        parts = []
        if saldo_d != 0:
            store.saldo = max(0, store.saldo + saldo_d)
            tanda = "+" if saldo_d > 0 else "-"
            warna = "#4ade80" if saldo_d > 0 else "#f87171"
            parts.append("%s%s" % (tanda, fmt_rp(abs(saldo_d))))
            if tx_label:
                store.hp_transactions.insert(0, (tx_label, "%s%s" % (tanda, fmt_rp(abs(saldo_d))), warna))
        if stres_d != 0:
            store.stres = clamp(store.stres + stres_d, 0, 100)
            parts.append("%+d Stres" % stres_d)
        if ibu_d != 0:
            store.trust_ibu = clamp(store.trust_ibu + ibu_d, 0, 100)
            parts.append("%+d Kepercayaan Ibu" % ibu_d)
        if sari_d != 0:
            store.trust_sari = clamp(store.trust_sari + sari_d, 0, 100)
            parts.append("%+d Kepercayaan Sari" % sari_d)
        if akd_d != 0:
            store.akademik = clamp(store.akademik + akd_d, 0, 100)
            parts.append("%+d Akademik/Kerja" % akd_d)
        if dor_d != 0:
            ## Tersembunyi — tidak pernah ditampilkan ke toast pemain (PRD M1)
            store.dorongan = clamp(store.dorongan + dor_d, 0, 100)

        if notif and parts:
            _push_stat_toast("  •  ".join(parts))

    def notif_konsekuensi(teks):
        store.consequence_toast = teks
        store.consequence_toast_id += 1
        renpy.play("audio/sfx/sfx_consequence.wav", channel="sound")
        renpy.show_screen("toast_consequence", tid=store.consequence_toast_id)

    def buka_codex(entry_id):
        if entry_id not in store.persistent.unlocked_codex:
            store.persistent.unlocked_codex = list(store.persistent.unlocked_codex) + [entry_id]
            title = CODEX_MAP[entry_id]["title"] if entry_id in CODEX_MAP else entry_id
            store.codex_toast = "Entri Codex Baru: " + title
            store.codex_toast_id += 1
            renpy.play("audio/sfx/sfx_codex.wav", channel="sound")
            renpy.show_screen("toast_codex", tid=store.codex_toast_id)

    def catat_node(node_id):
        if node_id not in store.visited_this_run:
            store.visited_this_run.append(node_id)
        if node_id not in store.persistent.visited_nodes:
            store.persistent.visited_nodes = list(store.persistent.visited_nodes) + [node_id]

    def catat_ending(ending_id):
        store.last_ending_id = ending_id
        if ending_id not in store.persistent.unlocked_endings:
            store.persistent.unlocked_endings = list(store.persistent.unlocked_endings) + [ending_id]

    def tambah_chat(kontak, pengirim, teks, bunyi=True):
        if kontak not in store.hp_chats:
            store.hp_chats[kontak] = []
        store.hp_chats[kontak].append((pengirim, teks))
        store.hp_active_contact = kontak
        if pengirim != "Raka":
            store.hp_unread += 1
            if bunyi:
                renpy.play("audio/sfx/sfx_notif.wav", channel="sound")

    def bersihkan_unread():
        store.hp_unread = 0

    def tentukan_ending():
        if not store.klik_link:
            return "RAHASIA"
        elif store.dorongan >= 70:
            return "LOOP"
        elif store.ambil_pinjol and store.trust_ibu < 30 and store.trust_sari < 30:
            return "KEHILANGAN"
        elif store.hapus_aplikasi and store.jujur_ke_ibu and store.trust_ibu >= 50 and store.dorongan < 40:
            return "PULIH"
        else:
            return "BANGKIT"
