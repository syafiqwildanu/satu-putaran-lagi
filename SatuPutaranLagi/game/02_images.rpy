## 02_images.rpy — Definisi karakter, sprite, side image, background, CG, dan transform AV

## Karakter Dialog
define narrator = Character(None, what_color="#f3f5fa")
define raka = Character("Raka", color="#60a5fa", image="raka")
define raka_batin = Character("Raka (Batin)", color="#93c5fd", what_italic=True, image="raka")
define bima = Character("Bima", color="#fb923c")
define sari = Character("Sari", color="#f472b6")
define ibu = Character("Ibu", color="#34d399")
define dinda = Character("Dinda", color="#38bdf8")
define ardi = Character("Mas Ardi", color="#cbd5e1")
define admin_gacor = Character("Admin GACOR88", color="#facc15")
define dc = Character("Penagih Pinjol", color="#f87171")

## Sprite Sari (5 ekspresi)
image sari normal = "images/characters/sari_normal.png"
image sari khawatir = "images/characters/sari_khawatir.png"
image sari kaget = "images/characters/sari_kaget.png"
image sari serius = "images/characters/sari_serius.png"
image sari kecewa = "images/characters/sari_kecewa.png"

## Sprite Bima (4 ekspresi)
image bima tengil = "images/characters/bima_tengil.png"
image bima ketawa = "images/characters/bima_ketawa.png"
image bima lesu = "images/characters/bima_lesu.png"
image bima menyesal = "images/characters/bima_menyesal.png"

## Sprite Ibu (4 ekspresi)
image ibu senyum = "images/characters/ibu_senyum.png"
image ibu khawatir = "images/characters/ibu_khawatir.png"
image ibu sedih = "images/characters/ibu_sedih.png"
image ibu kecewa = "images/characters/ibu_kecewa.png"

## Sprite Dinda (3 variasi)
image dinda ceria = "images/characters/dinda_ceria.png"
image dinda sedih = "images/characters/dinda_sedih.png"
image dinda sma = "images/characters/dinda_sma_bangga.png"

## Sprite & Side Image Raka (5 ekspresi)
image raka normal = "images/characters/raka_normal.png"
image raka senyum = "images/characters/raka_senyum.png"
image raka pusing = "images/characters/raka_pusing.png"
image raka panik = "images/characters/raka_panik.png"
image raka terpuruk = "images/characters/raka_terpuruk.png"

image side raka normal = "images/ui/side_raka_normal.png"
image side raka senyum = "images/ui/side_raka_senyum.png"
image side raka pusing = "images/ui/side_raka_pusing.png"
image side raka panik = "images/ui/side_raka_panik.png"
image side raka terpuruk = "images/ui/side_raka_terpuruk.png"

## Backgrounds (1920x1080)
image bg kos_siang = "images/backgrounds/bg_kos_siang.jpg"
image bg kos_malam = "images/backgrounds/bg_kos_malam.jpg"
image bg kamar_gelap = "images/backgrounds/bg_kamar_gelap.jpg"
image bg lorong_kos = "images/backgrounds/bg_lorong_kos.jpg"
image bg kafe = "images/backgrounds/bg_kafe.jpg"
image bg jalan = "images/backgrounds/bg_jalan.jpg"
image bg kampus = "images/backgrounds/bg_kampus.jpg"
image bg kelas = "images/backgrounds/bg_kelas.jpg"
image bg warung = "images/backgrounds/bg_warung.jpg"
image bg rumah_kampung = "images/backgrounds/bg_rumah_kampung.jpg"
image bg hitam = Solid("#090b10")
image bg putih = Solid("#ffffff")

## CG Ending (1920x1080)
image cg ending_rahasia = "images/backgrounds/cg_ending_rahasia.jpg"
image cg ending_pulih = "images/backgrounds/cg_ending_pulih.jpg"
image cg ending_bangkit = "images/backgrounds/cg_ending_bangkit.jpg"
image cg ending_loop = "images/backgrounds/cg_ending_loop.jpg"
image cg ending_kehilangan = "images/backgrounds/cg_ending_kehilangan.jpg"

## Transforms & Efek Audio-Visual Dinamis (M9)
transform pos_tengah:
    xalign 0.5 yalign 1.0

transform pos_kiri:
    xalign 0.28 yalign 1.0

transform pos_kanan:
    xalign 0.72 yalign 1.0

transform shake_light:
    linear 0.05 xoffset -10 yoffset 4
    linear 0.05 xoffset 10 yoffset -4
    linear 0.05 xoffset -6 yoffset 2
    linear 0.05 xoffset 6 yoffset -2
    linear 0.05 xoffset 0 yoffset 0

transform shake_heavy:
    linear 0.04 xoffset -22 yoffset 10
    linear 0.04 xoffset 22 yoffset -10
    linear 0.04 xoffset -18 yoffset -8
    linear 0.04 xoffset 18 yoffset 8
    linear 0.04 xoffset -10 yoffset 4
    linear 0.04 xoffset 0 yoffset 0

transform pulse_btn:
    ease 0.7 zoom 1.08
    ease 0.7 zoom 1.0
    repeat

transform shake_btn:
    linear 0.07 xoffset -5
    linear 0.07 xoffset 5
    repeat

transform toast_slide:
    on show:
        alpha 0.0 xoffset 40
        easein 0.25 alpha 1.0 xoffset 0
    on hide:
        easeout 0.25 alpha 0.0 xoffset 40

transform stress_pulse:
    alpha 0.28
    ease 0.55 alpha 0.55
    ease 0.55 alpha 0.28
    repeat

define flash_gold = Fade(0.08, 0.08, 0.25, color="#ffe885")
define flash_white = Fade(0.05, 0.08, 0.25, color="#ffffff")
