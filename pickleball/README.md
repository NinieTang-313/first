# Pickleball — video pendek 9:16 (aesthetic)

Status: **final** — `final/Pickleball_9x16_final.mp4` (1080×1920, 30fps, 33.8s, -14 LUFS).

## Sumber
6 klip Google Drive (iPhone, 4K HLG HDR, portrait, ±60s mentah):
- 01 bola lantun atas court (1.1s) · 02 rally panjang + panggil skor "sepuluh… tujuh" (22.6s)
- 03 Kak Reni main + gelak (9.3s) · 04 serve + main dekat net (9.2s) · 05 warm-up geng lelaki (5.9s) · 06 rehat di sideline (12.3s)

Muat turun: `https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t`

## Transkrip (Whisper large-v3-turbo + VAD)
Tiada voiceover. Satu-satunya ucapan sebenar: panggilan skor dalam clip02 (≈6.0–7.0s, "sepuluh… tujuh").
Selebihnya halusinasi Whisper atas bunyi court ("Terima kasih kerana menonton", dsb.) — diabaikan.
Masa pukulan paddle dikesan dari audio (`transcripts/hits.json`) dan digunakan untuk letak cut.

## Edit v2 (25.6s): fokus pada Ninie
Ninie = tudung putih, seluar putih, kasut putih-oren, cermin mata, lengan hitam.
Ada dalam: clip04 0–4.9s (serve), clip02 ±6.6–13.2s (baseline, jauh), clip06 (bench kanan, tangkap bola 0.6–2.3s).
- Hook: Ninie tangkap bola nonchalant (clip06), zoom pada dia + tajuk "my pickleball era".
- bola lantun → 01 let's play: serve (close-up) → serve slow-mo 0.5x → baseline (crop 4K mengikut Ninie, skor 10–7) →
  tangkap bola slow-mo 0.5x ("nonchalant.") → 02 rehat (bench, fokus Ninie) → end card (dikekalkan).
- Dibuang: semua shot Kak Reni (clip03, clip04 selepas 5.5s, pemain dekat dalam clip02), warm-up lelaki (clip05).
- Crop dari 4K (zoom 1.35–2.2x) supaya muka Ninie besar; clip02 guna crop bergerak (`kx` keyframes dalam shots.json).
- Slow-mo guna footage 60fps (`speed: 0.5`), audio court diregang (atempo) tanpa ubah pic.
- Caption hanya di bawah muka Ninie (disemak setiap shot).

## v3: teks English, minimum + blur
- Semua tulisan dalam English dan sedikit sahaja (permintaan Ninie): tajuk "my pickleball era", caption "game on." /
  "focus." / "stay cool." / "nonchalant.", papan skor 10–7, end card "one more round?". Chip bab dan tag dibuang.
- Blur perut kawan sebelah Ninie (atas permintaan dia) dalam semua shot bench (clip06): blur elips lembut,
  keyframe dalam `shots.json` (`blur`), digunakan pada sumber 4K sebelum crop.

## v4: tambah sikit orang lain (35.1s)
- Ninie minta ada orang lain sikit supaya tak nampak macam shot sendiri; Ninie masih ±70% video.
- Ditambah: Kak Reni di net (clip04 5.6–8.9, lepas serve), rally wide (clip02 13.4–16.6, Kak Reni depan + Ninie belakang),
  opponent baju hitam bertopi dengan Kak Reni (clip02 18.0–21.0). Shot gelak Kak Reni masih tak digunakan.

## Final
- Shot baseline dipendekkan ke 11.8s supaya tangan penonton (masuk dari kiri pada 11.9s) tak masuk.
- Render: `npx hyperframes@0.10.15 render -q delivery --video-frame-format png`, kemudian loudnorm -14 LUFS (2-pass)
  dan x264 CRF 17 (maks 16 Mbps), AAC 256k.

## Versi tanpa tulisan
- `final/Pickleball_9x16_final_notext.mp4`: sama edit, tiada tulisan langsung (tajuk, caption, papan skor, end card dibuang),
  tiada SFX yang ikut tulisan, tiada shade. Rally line, blur, slow-mo dan whoosh kekal.
- Rebuild: `NOTEXT=1 python3 scripts/gen_hf.py <build> <sfx> <fonts> <proj>` kemudian render seperti biasa.

## v5: recut dengan footage baru (preview sahaja, final belum render)
- Sumber baru: clip07–11 (iPhone 1080p HLG 30fps, jersi hijau) + `photo01.jpg` (Ninie + partner, depan banner PICKLE LIFETIME).
- Whisper (large-v3-turbo) + VAD: tiada suara sebenar dalam clip07–11 (cuma bunyi orang ramai; hasil Whisper = halusinasi).
  Potongan ikut pukulan paddle (`transcripts/hits_v5.json`) dan gerakan.
- Susunan (36.5s): hook tangkap bola (clip06) → jalan masuk court (clip10) → serve baru (clip11) → serve slow-mo (clip04)
  → forehand (clip10) → papan skor 10–7 (clip02) → baseline → bola rendah (clip11) → rally Kak Reni → opponent
  → overhead dengan partner (clip10) → polaroid foto → jalan balik (clip07) → tangkap bola slow-mo → end card.
- Hook kicker: "first time ever" (game pertama). Caption: "game on.", "focus.", "stay cool.", "nonchalant.".
- Foto: latar kabur + kad polaroid (flash + bunyi shutter). Polaroid kekal dalam versi tanpa tulisan.
- Blur perut jiran kekal pada semua shot clip06; gelak Kak Reni dan tangan penonton masih tak digunakan.
- Preview: `preview/pickleball_preview_v5.mp4`.

## v6 (preview)
- Garisan "rally line" (line + bola bergerak di tengah) dibuang: Ninie rasa ia mengganggu, terutama tanpa tulisan.
- End card: "3 wins. / day one." (Ninie menang 3 game hari pertama, dengan teammate bertukar-tukar).
- Preview: `preview/pickleball_preview_v6.mp4`. Final belum render.

## v7 (preview)
- End card dibuang terus: tiada tulisan pada shot terakhir (bench2).
- Bunyi senyap pada hujung video (dulu 36s+, sekarang 37.0s+ sebab foto bertambah): fade 0.4s kemudian senyap.
- 7 foto baru (`raw/photo02–08.jpg`, burst Ninie + partner): 5 polaroid jatuh bertindih satu-satu (flash + shutter
  setiap satu), foto asal jadi yang terakhir. Shot foto jadi 3.4s; jumlah 37.5s.
- "nonchalant." dipanjangkan (tulisan terakhir, perlu ≥2s).
- Preview: `preview/pickleball_preview_v7.mp4`. Final belum render.

## v8 (preview)
- Mute penuh dari 36.0s sampai habis (bench2 `fade_out`: fade 0.15s, senyap sebelum 36.0s).
- Preview: `preview/pickleball_preview_v8.mp4`. Final belum render.

## v9 (preview, tanpa tulisan)
- Ninie mahu tiada tulisan langsung sepanjang video: versi `NOTEXT=1` (tiada tajuk, caption, papan skor; tiada shade).
  Polaroid foto, blur, slow-mo, whoosh dan shutter kekal. Mute dari 36.0s.
- Preview: `preview/pickleball_preview_v9_notext.mp4`.
- **Final:** `final/Pickleball_9x16_v9_final_notext.mp4`: 37.6s, 1080x1920 30fps, -14.2 LUFS, ~16.5 Mbps,
  render `-q delivery`, x264 CRF 17 (maks 16 Mbps), AAC 256k. Senyap dari 36.0s.

## Rupa (berbeza daripada Elenour)
- Font: Instrument Serif (tajuk, italic), DM Mono (label), Inter Tight (caption). Huruf kecil, tiada outline.
- Warna: cream `#fbf6ea`, hijau jersi `#10261c`, lime bola `#dcff4a`. Grade "film" (hitam matte, highlight hangat, grain halus).
- Motion graphics: papan skor flip ikut suara sebenar, bola lime melantun pada "era",
  tiada end card sejak v7; rally line dibuang sejak v6.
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
