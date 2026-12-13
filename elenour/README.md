# Elenour Glow Serum Mist — video pendek 9:16

Status: menunggu voiceover daripada Ninie.

## Pilihan yang disahkan
- Font: A. Montserrat Black (HURUF BESAR, outline sahaja, tanpa kotak)
- Warna: 1. Rose Berry — tulisan putih, outline #6b1d3a, kata kunci #ff9fbc
- Motion graphics: Bingkai editorial (bingkai putih nipis + cop ELENOUR · LAUNCH)
- Suara: voiceover dirakam (tanpa muzik, SFX halus)
- Hook: "Glow lepas solat?"
- Durasi: ±60 saat
- Susunan klip: bebas, ikut cerita

## Skrip voiceover (campur)
1. [Hook] Glow lepas solat? Yes, that's a thing now.
2. So I got invited to the Elenour launch. All-white dress code, soft pink everything. So pretty, I can't.
3. Fun fact: the founder dah nineteen years in beauty. Started at thirteen. Respect.
4. Meet Glow Serum Mist. Rose-scented, super lightweight. Lepas wuduk, a few spritzes, and my skin terus nampak fresh and dewy.
5. Then we had a flower arranging workshop. Kena bagi bouquet tu dekat partner, sambil cakap "I love you". Mine? Let's just say… effort was made.
6. RM89.90. Made in Malaysia.
7. Would you keep a serum mist in your handbag? Tell me in the comments.

## Peta klip (masa rakaman, 6 Dis 2026)
- 01 tiba di venue · 02 fact sheet atas meja · 03 deko meja · 04 penyanyi · 05 MC
- 06–08 founder bercakap (19 tahun dalam beauty, sejak umur 13) · 09 hero shot botol + beg
- 10 MC: jemputan affiliate · 11–12 bunga meja · 13–14, 19 suasana akhir
- 15 awak dengan bouquet · 16 hijab + produk · 17 bengkel bunga (8 min) · 18 cuba produk · 20 selfie dengan kawan
- Klip 01–14, 19 asalnya landscape-rotated (rotation -90) = portrait 1080×1920; 15–18, 20 ialah 720×1280.
- Front camera (17, 18) dicerminkan: tulisan botol terbalik, perlu hflip.

## Fakta produk (fact sheet)
Hydrating · Glowing · Brightening · rose-scented · pick-me-up termasuk lepas solat · RM89.90 · Made in Malaysia · @elenour.skin

## Video sumber
20 link Google Drive (lihat mesej asal). Muat turun: `https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t`

## Seterusnya
1. Transkrip voiceover (Whisper, word timestamps), buang senyap >0.25s dan ayat berulang.
2. Susun B-roll ikut skrip, cut/zoom setiap 2.5–4s, jangan tutup muka.
3. HyperFrames: subtitle 1–4 perkataan, bingkai editorial, SFX halus, dalam safe zone TikTok/IG.
4. Preview → kelulusan → render final.

## Final v2 (suara baru)

`final/Elenour_GlowSerumMist_9x16_v2_suarabaru.mp4`: 1080×1920, 30fps, 51.6s, ±13.5 Mbps, -14.2 LUFS.

- Audio: Ninie's re-recorded voiceover only (from the Drive video), silences >0.25s removed, voice treatment C.
- Video: the original 20 clips, shots remapped to the new voice by word alignment (`v2_audio_baru/scripts/remap_v2.py`).
- Colour: grade "natural" (`GRADE=natural` in `scripts/build_broll.py`): correct HLG→SDR conversion, white balance, light saturation and sharpening; founder shots get a skin fix.
- Rebuild: `GRADE=natural python3 scripts/build_broll.py <scratch> edit/shots_v2.json edit/broll_v2.mp4`, then `gen_hf_v2.py`, then `npx hyperframes render -q delivery --video-frame-format png`.

## Akaun 2 v2 (font Quicksand, bingkai reben/bunga)
- `final/Elenour_GlowSerumMist_9x16_akaun2_v2_quicksand.mp4`: 51.6s, 1080×1920, -14.2 LUFS.
- Font Quicksand 700, warna Mocha, reben/bunga kecil di 4 penjuru, kad RM89.90 dibuang (harga jadi subtitle).
- Rebuild: `THEME=quicksand FRAME=ribbon NOPRICE=1 SHOTS=edit/shots_v3.json OUTP=<proj> python3 v3_akaun2/scripts/gen_hf_v3.py <scratch>`.

## v4 Bengkel (3 klip baharu: venue, buka beg + cuba produk, bengkel bunga)
- Preview: `preview/v4_bengkel/elenour_bengkel_preview_v3.mp4` (42.5s, 1080×1920, -13.2 LUFS). v3: tiada "rewind pagi tadi", tiada CTA; ending bersih (senyum dengan kertas pink, bengkel 7:19). Ninie mahu ending tukar bunga dengan kawan: footage itu tiada dalam 3 klip ini (klip lama clip15).
- Audio: suara asli daripada video (tiada VO baharu); muzik venue dibuang dengan Demucs (stem vokal sahaja), bunyi latar perlahan pada B-roll.
- Hook: "Inilah hasil kalau tak dengar cakap cikgu." (bengkel 8:14) → rewind ke venue → buka beg → spray serentak + kiraan 5-1 → bengkel bunga (montaj 4 langkah) → CTA "Cantik ke tak?".
- Design "Sage Studio" (berbeza daripada v1–v3): caption huruf biasa dalam chip krim (Plus Jakarta Sans 800), kata kunci blok sage, sticker scrapbook + pita washi (Caveat), tajuk & nombor Fraunces, doodle coral, wipe kertas antara bab.
- Safe zone ikut `hyperframes check` (y 288–1248, x 120–888; x ≤ 780 bawah y 840).
- Rebuild: `python3 v4_bengkel/scripts/build_edit.py <scratch> v4_bengkel/edit/edl.json <out>` → salin `broll.mp4`, `voice.wav` ke `hyperframes/assets/` → `python3 v4_bengkel/scripts/gen_hf_v4.py <out>/timeline.json v4_bengkel/hyperframes` → `npx hyperframes render`.
