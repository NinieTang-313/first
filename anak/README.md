# Video kenangan dengan anak — 10 Dis 2026

Status: preview v1 dihantar (preview/preview_v1_kecil.mp4), menunggu komen Ninie sebelum render final.

## Keputusan Ninie
- Post social media (TikTok / IG Reels / YouTube Shorts), 9:16, vlog santai bercerita, suara asal sahaja (tiada muzik), SFX halus.
- Anak: **Alya, 6 tahun**. Fokus: quality time ibu + Alya (babak cuba jaket dibuang, Iris tidak dimasukkan).
- Rekaan **B "Bubble Pop"** tapi tulisan kecil; sarikata **rendah**; tiada teks/grafik atas muka sesiapa.
- Hook **H2** ("The moment of truth… Can't wait to see what's inside…" — cliffhanger, reveal di hujung).
- Penutup **C**: tiada teks, habis dengan "Okay, you happy?" / "Happy!".
- Bahagian "reward" dimasukkan. Mall: **KL East Mall**.

## Pipeline (jalankan dari folder anak/)
1. `python3 edit/build_shots.py`  — EDL (`edit/edl.py`) → shot 2.5–4s, pilih sudut phone/kamera ikut muka, crop 9:16 (muka di atas sarikata)
2. `python3 edit/storyboard.py work/sb.jpg` — semak visual
3. `python3 edit/build_broll.py` — `hf/assets/broll.mp4`
4. `python3 edit/build_audio.py` — `hf/assets/voice.wav` (-14 LUFS)
5. `python3 edit/captions.py` → `python3 edit/make_sfx.py` → `python3 edit/gen_hf.py` — `hf/index.html`
6. `cd hf && npx --yes hyperframes@0.10.15 render -q draft -o ../preview/preview.mp4`

Sync multicam (audio xcorr): v10 = v01 − 77.805 s (sebelum ~v01 290 s), v01 − 74.860 s (selepas); v10 = v07 + 409.329 s; v08 = v07 − 293.451 s.
v10 466–493 s = kamera rakam Iris di bilik lain (jangan guna).

## Peta fail (raw/, dari Google Drive)
| Fail | Masa (waktu tempatan) | Isi |
|---|---|---|
| v06 | 19:47 | Restoran Jepun: anak minum jus, muka comel (15s) |
| v03 | 19:49 | Pinggan makanan, anak tersengih (19s) |
| v04 | 19:53 | Mangkuk makanan close-up (16s) |
| v02 | ? | Makan bersama ibu & anak, 8 min, 720x1280 |
| v05.jpg | 19:53 | Gambar mangkuk makanan |
| v13/v12/v11.jpg | 20:22 | Kedai mainan, anak pegang kotak mainan kapsul (v11 ketawa besar) |
| v14 | 21:01 | Kedai sukan: tumbuk beg tinju (21s) |
| v15 | 21:50 | Balik ke kereta, beg shopping, bola (37s) |
| v01 | malam | Intro ibu + unboxing di rumah (7.4 min, 1080x1920 HEVC) |
| v07 | malam | Unboxing samb., adik main bola lompat (~5:45), ibu cuba jaket hijau (6:35+) (9.9 min, 720x1280) |
| v10 | malam | Action cam unboxing (12.7 min, landskap) |
| v08 | malam | Action cam: 50s pertama gelap, lepas tu bola lompat (1.5 min, landskap) |
| v09 | - | 1.5s, abaikan |

Nota: v03/v04/v06/v14/v15 ada rotation -90 (portrait). Link ke-12 & ke-14 asal sama.
Muat turun: `https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t`

## Skrip
- `work/sheet.sh` — contact sheet 24 frame
- `work/tx.py` — transkrip Whisper (large-v3-turbo) → `work/tx/*.json`
