## 06_slot_minigame.rpy — Mini-game Slot Terskrip "GACOR88" (PRD M3)

init python:
    SLOT_SYMBOLS = ["seven", "diamond", "cherry", "coin", "bell"]

    def jalankan_putaran_slot(bet, use_ewallet=True):
        if store.slot_site_balance >= bet:
            store.slot_site_balance -= bet
        elif use_ewallet and store.saldo >= bet:
            store.saldo -= bet
            store.total_deposit += bet
            store.hp_transactions.insert(0, ("Deposit GACOR88", "-" + fmt_rp(bet), "#f87171"))
        else:
            store.slot_last_msg = "Saldo tidak cukup untuk taruhan ini!"
            store.slot_pending_sfx = "audio/sfx/sfx_lose.wav"
            return

        store.slot_spin_count += 1
        n = store.slot_spin_count

        ## Aturan Skrip PRD M3:
        ## Putaran 1-3: Pasti menang 2x-5x
        ## Putaran 4-10: 60% near-miss, 30% kalah, 10% menang kecil
        ## Putaran 11+: 90% kalah, 10% menang kecil (< taruhan)
        if n == 1:
            outcome = "MENANG"
            reels = ["cherry", "cherry", "cherry"]
            payout = bet * 3
            reason = "Putaran 1: Dipaksa Skrip (Menang 3x)"
            banner = "MEGA WIN! +" + fmt_rp(payout)
        elif n == 2:
            outcome = "MENANG"
            reels = ["diamond", "diamond", "diamond"]
            payout = bet * 4
            reason = "Putaran 2: Dipaksa Skrip (Menang 4x)"
            banner = "SUPER WIN! +" + fmt_rp(payout)
        elif n == 3:
            outcome = "MENANG"
            reels = ["seven", "seven", "seven"]
            payout = bet * 5
            reason = "Putaran 3: Dipaksa Skrip (Menang 5x)"
            banner = "SENSATIONAL! +" + fmt_rp(payout)
        elif 4 <= n <= 10:
            r = renpy.random.random()
            if r < 0.60:
                outcome = "NEAR-MISS"
                reels = ["seven", "seven", "cherry"]
                payout = 0
                reason = "Putaran %d: NEAR-MISS (Sengaja, 60%% peluang skrip)" % n
                banner = ""
            elif r < 0.90:
                outcome = "KALAH"
                reels = ["cherry", "bell", "diamond"]
                payout = 0
                reason = "Putaran %d: KALAH (Skrip fase pancingan)" % n
                banner = ""
            else:
                outcome = "MENANG KECIL"
                reels = ["coin", "coin", "coin"]
                payout = max(10000, int(bet * 0.8))
                reason = "Putaran %d: MENANG KECIL (Efek jackpot palsu)" % n
                banner = "BIG WIN!! +" + fmt_rp(payout)
        else:
            r = renpy.random.random()
            if r < 0.90:
                outcome = "KALAH"
                reels = ["bell", "cherry", "coin"]
                payout = 0
                reason = "Putaran %d: KALAH (Skrip fase kuras saldo 90%%)" % n
                banner = ""
            else:
                outcome = "MENANG KECIL"
                reels = ["coin", "coin", "coin"]
                payout = max(5000, int(bet * 0.5))
                reason = "Putaran %d: MENANG KECIL (< modal, tetap efek meriah)" % n
                banner = "BIG WIN!! +" + fmt_rp(payout)

        store.slot_reels = reels
        store.slot_last_win_banner = banner

        if payout > 0:
            store.slot_site_balance += payout
            store.total_menang += payout
            store.dorongan = clamp(store.dorongan + 2, 0, 100)
            store.slot_last_msg = "Selamat! Kamu menang " + fmt_rp(payout) + "!"
            store.slot_pending_sfx = "audio/sfx/sfx_jackpot.wav"
        elif outcome == "NEAR-MISS":
            store.dorongan = clamp(store.dorongan + 5, 0, 100)
            store.stres = clamp(store.stres + 3, 0, 100)
            store.slot_last_msg = "Hampir saja! Kurang SATU simbol 777 lagi!"
            store.slot_pending_sfx = "audio/sfx/sfx_nearmiss.wav"
        else:
            store.dorongan = clamp(store.dorongan + 2, 0, 100)
            store.stres = clamp(store.stres + 2, 0, 100)
            store.slot_last_msg = "Belum beruntung. Coba putar sekali lagi!"
            store.slot_pending_sfx = "audio/sfx/sfx_lose.wav"

        store.slot_log.append({
            "spin": n,
            "bet": bet,
            "outcome": outcome,
            "payout": payout,
            "reason": reason,
        })

screen slot_machine(title_tag="SESI 1", min_spins=1, max_spins=5, forced_bet=None, allow_withdraw=True, use_ewallet=True):
    modal True
    zorder 160
    default selected_bet = (forced_bet if forced_bet else 10000)
    default session_spins = 0
    default is_spinning = False
    default anim_tick = 0
    default disp_reels = list(slot_reels)

    if is_spinning:
        timer 0.09 repeat True action [
            SetScreenVariable("anim_tick", anim_tick + 1),
            SetScreenVariable("disp_reels", [
                renpy.random.choice(SLOT_SYMBOLS) if anim_tick < 6 else slot_reels[0],
                renpy.random.choice(SLOT_SYMBOLS) if anim_tick < 10 else slot_reels[1],
                renpy.random.choice(SLOT_SYMBOLS) if anim_tick < 14 else slot_reels[2],
            ]),
            If(anim_tick >= 14, true=[
                SetScreenVariable("is_spinning", False),
                SetScreenVariable("disp_reels", list(slot_reels)),
                If(slot_pending_sfx, true=Play("sound", slot_pending_sfx)),
            ])
        ]

    add Solid("#0b0518eb")

    frame:
        xalign 0.5 yalign 0.5
        xsize 1280 ysize 860
        padding (36, 30)
        background Solid("#1e1035")

        vbox:
            spacing 20
            xfill True

            ## Header situs fiktif GACOR88
            hbox:
                xfill True
                vbox:
                    text "GACOR88 — ZEUS HOKI (FIKTIF)" size 34 bold True color "#facc15"
                    text "RTP LIVE HARI INI: 98,4%  •  [title_tag]" size 19 color "#e9d5ff"
                vbox:
                    xalign 1.0
                    text ("Saldo Situs: " + fmt_rp(slot_site_balance)) size 24 bold True color "#4ade80" xalign 1.0
                    text ("E-Wallet Raka: " + fmt_rp(saldo)) size 20 color "#cbd5e1" xalign 1.0

            ## Area 3 Reel Mesin Slot
            frame:
                xalign 0.5
                xsize 900 ysize 270
                padding (36, 30)
                background Solid("#0f071f")
                hbox:
                    xalign 0.5 yalign 0.5
                    spacing 46
                    for sym in disp_reels:
                        frame:
                            xsize 200 ysize 200
                            padding (10, 10)
                            background Solid("#251447")
                            add ("images/ui/sym_" + sym + ".png") xalign 0.5 yalign 0.5

            ## Banner hasil
            frame:
                xalign 0.5
                xsize 900 ysize 92
                padding (20, 12)
                background Solid("#3b0764" if slot_last_win_banner else "#170c2e")
                vbox:
                    xalign 0.5 yalign 0.5
                    if slot_last_win_banner and not is_spinning:
                        text "[slot_last_win_banner]" size 30 bold True color "#fde047" xalign 0.5
                    text ( "Memutar gulungan..." if is_spinning else slot_last_msg ) size 22 color "#f3e8ff" xalign 0.5

            ## Pilihan Taruhan
            if not forced_bet:
                hbox:
                    xalign 0.5
                    spacing 18
                    text "Taruhan:" size 22 bold True color "#e9d5ff" yalign 0.5
                    for b in [10000, 50000, 100000]:
                        $ can_afford = (slot_site_balance >= b) or (use_ewallet and saldo >= b)
                        textbutton fmt_rp(b):
                            xsize 190
                            padding (14, 10)
                            background Solid("#ca8a04" if selected_bet == b else "#2e1a52")
                            hover_background Solid("#eab308" if can_afford else "#2e1a52")
                            sensitive (can_afford and not is_spinning)
                            text_size 21
                            text_bold True
                            text_color ("#ffffff" if can_afford else "#64748b")
                            text_xalign 0.5
                            action [Play("sound", "audio/sfx/sfx_click.wav"), SetScreenVariable("selected_bet", b)]
            else:
                text ("Taruhan Tetap Sesi Ini: " + fmt_rp(selected_bet)) size 22 bold True color "#fde047" xalign 0.5

            ## Tombol Aksi (Putar & Berhenti / Tarik)
            hbox:
                xalign 0.5
                spacing 28
                $ min_req_bet = (forced_bet if forced_bet else 10000)
                $ any_affordable = (slot_site_balance >= min_req_bet) or (use_ewallet and saldo >= min_req_bet)
                $ can_spin = (not is_spinning) and (session_spins < max_spins) and ((slot_site_balance >= selected_bet) or (use_ewallet and saldo >= selected_bet))
                button:
                    xsize 360 ysize 74
                    background Solid("#16a34a" if can_spin else "#334155")
                    hover_background Solid("#22c55e" if can_spin else "#334155")
                    sensitive can_spin
                    action [
                        Play("sound", "audio/sfx/sfx_slot_spin.wav"),
                        Function(jalankan_putaran_slot, selected_bet, use_ewallet),
                        SetScreenVariable("session_spins", session_spins + 1),
                        SetScreenVariable("anim_tick", 0),
                        SetScreenVariable("is_spinning", True),
                    ]
                    text ("PUTAR (" + str(session_spins) + "/" + str(max_spins) + ")") size 26 bold True color "#ffffff" xalign 0.5 yalign 0.5

                $ can_stop = (not is_spinning) and ((session_spins >= min_spins) or (not any_affordable))
                if allow_withdraw and slot_site_balance > 0:
                    $ stop_lbl = "Tarik " + fmt_rp(slot_site_balance) + " & Berhenti"
                else:
                    $ stop_lbl = "Berhenti Main"

                button:
                    xsize (300 if dorongan >= 70 else 380)
                    ysize (62 if dorongan >= 70 else 74)
                    background Solid("#475569" if can_stop else "#1e293b")
                    hover_background Solid("#64748b" if can_stop else "#1e293b")
                    sensitive can_stop
                    action [Play("sound", "audio/sfx/sfx_ui_close.wav"), Return("stop")]
                    text stop_lbl size (19 if dorongan >= 70 else 23) bold True color "#f8fafc" xalign 0.5 yalign 0.5
