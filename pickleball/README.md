# Pickleball — video pendek 9:16 (aesthetic)

Status: **preview** — menunggu semakan Ninie sebelum render final.

## Sumber
6 klip Google Drive (iPhone, 4K HLG HDR, portrait, ±60s mentah):
- 01 bola lantun atas court (1.1s) · 02 rally panjang + panggil skor "sepuluh… tujuh" (22.6s)
- 03 Kak Reni main + gelak (9.3s) · 04 serve + main dekat net (9.2s) · 05 warm-up geng lelaki (5.9s) · 06 rehat di sideline (12.3s)

Muat turun: `https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t`

## Transkrip (Whisper large-v3-turbo + VAD)
Tiada voiceover. Satu-satunya ucapan sebenar: panggilan skor dalam clip02 (≈6.0–7.0s, "sepuluh… tujuh").
Selebihnya halusinasi Whisper atas bunyi court ("Terima kasih kerana menonton", dsb.) — diabaikan.
Masa pukulan paddle dikesan dari audio (`transcripts/hits.json`) dan digunakan untuk letak cut.

## Edit (38.4s)
- Hook: shot serve (clip04) + tajuk "my pickleball era". Shot gelak Kak Reni **dibuang** atas permintaan Ninie
  (bukan muka Ninie). Dua shot clip03 yang muka biasa (pukul bola, jalan senyum) masih ada; buang jika perlu.
- Susunan: hook → bola → 01 warm-up → 02 let's play (serve, net, rally, skor 10–7, partner) → 03 rehat → end card.
- Cut setiap 2.3–3.6s + punch-in pada shot panjang; audio court asal (bunyi paddle) kekal, -14 LUFS.
- Senyap/masa mati antara point dibuang (tiada voiceover untuk dipotong).

## Rupa (berbeza daripada Elenour)
- Font: Instrument Serif (tajuk, italic), DM Mono (label), Inter Tight (caption). Huruf kecil, tiada outline.
- Warna: cream `#fbf6ea`, hijau jersi `#10261c`, lime bola `#dcff4a`. Grade "film" (hitam matte, highlight hangat, grain halus).
- Motion graphics: chip bab (01/02/03), papan skor flip ikut suara sebenar, bola lime melantun pada "era",
  garisan "rally line" progress, end card "one more round?".
- Caption 1–4 perkataan; kata kunci serif italic lime. Skrip menyemak caption tak ulang perkataan motion graphics.
- Semua teks dalam safe zone TikTok + Reels + Shorts (y 288–1248; x 120–780 bawah y 840) — disahkan `hyperframes check`.
- SFX baru (disintesis, `scripts/make_sfx.py`): air, bloop, tap, tick, glint — perlahan, tiada muzik.

## Rebuild
```
python3 scripts/build_broll.py <scratch> edit/shots.json <build>      # <scratch>/raw/clipNN.mov
python3 scripts/make_sfx.py <sfx>
python3 scripts/gen_hf.py <build> <sfx> <fonts> <proj>
cd <proj> && npx hyperframes@0.10.15 check && npx hyperframes@0.10.15 render -q delivery --video-frame-format png
```
Masa caption / grafik / SFX ditulis relatif kepada shot dalam `gen_hf.py`, jadi ubah `edit/shots.json` sahaja untuk recut.
