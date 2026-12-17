# Video keluarga Benjamin: 9:16

Status: **preview v2 (minimal), menunggu kelulusan** (`preview/benjamin_preview_v2_minimal.mp4`). Render final hanya selepas diluluskan.

v2: atas permintaan, kurangkan tulisan. Nota pita washi, cop PLAY/tarikh, doodle dan polaroid dibuang. Tinggal caption ucapan sahaja (Hi mommy / Hi daddy, "Dia nak buat K-walk lagi!") dan "Benjamin ♡" kecil pada freeze frame penutup. Peralihan: kilat hangat lembut antara konsert dan graduasi. Generator: `scripts/gen_hf_v2.py` (v1 ialah `scripts/gen_hf.py`).

Gaya: video kenangan keluarga, seolah-olah keluarga sendiri yang edit. Tiada tema "goodbye" atau majlis.

## Klip sumber (6 link Google Drive, 16 Dis 2026)
| fail | masa rakam | isi |
|---|---|---|
| c06 | 08:44 | Benjamin (baju Korea) di pentas: "Hi mommy! Hi daddy!", cikgu bawa turun, MC: "dia nak buat K-walk lagi" |
| c05 | 09:51 | Mommy rakam dari kerusi, sesi penyampaian hadiah |
| c04 | 09:52 | Mommy sambut dan peluk Benjamin di belakang pentas |
| c03 | 10:08 | Mommy bermain dengan budak kecil (tidak digunakan) |
| c02 | 10:34 | Graduasi: Daddy ambil gambar, bouquet Spiderman, gambar berkumpulan; lagu dewan "I'm so proud of you" |
| c01 | 10:36 | Daddy dukung Benjamin dengan sijil, Mommy rakam, kawan menari depan kamera |

Bahagian yang dielakkan: lirik "This isn't goodbye" (c01 6.6s+), MC yang panjang, dan klip keluarga lain (c02 16–25s, 41s+).

## Susunan (43.6s)
Hook: "Hi mommy / Hi daddy" (c06) → concert day (c04 dakapan, c05 Mommy merakam) → graduation day (c02 Daddy jadi jurugambar, bouquet, gambar berkumpulan dengan lagu "I'm so proud of you") → kad polaroid "Benjamin ♡ 16.12.2026" (freeze c01).

## Design (berbeza daripada video Elenour)
- Cop kamkoder "PLAY ▶ / DEC 16 2026" (VT323).
- Belon dialog dan nota tulisan tangan atas pita washi (Caveat Brush / Caveat), dengan doodle yang terlukis sendiri.
- Kad polaroid di hujung. Grade warna hangat "video rumah".
- Caption hanya untuk ucapan sebenar (1–4 perkataan). Kata-kata Benjamin dipaparkan dalam belon dialog, jadi tidak diulang dalam caption.
- SFX halus: bip kamkoder, pop, pita kertas, contengan marker, shutter kamera. Tiada muzik tambahan; bunyi asal dikekalkan (-15 LUFS).
- Semua teks berada dalam safe zone TikTok/Reels/Shorts (y 288–1248, x 120–888, ≤780 di bawah y 840). `hyperframes check` lulus.

## Bina semula
```
python3 scripts/build.py <scratch>          # raw/cNN.mp4 -> edit/broll.mp4, bed_raw.wav, timeline.json, freeze.png
ffmpeg -i <scratch>/edit/bed_raw.wav -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 <scratch>/hf/assets/bed.wav
python3 scripts/gen_hf_v2.py <scratch>      # -> <scratch>/hf/index.html (v1: gen_hf.py)
cd <scratch>/hf && npx hyperframes@0.10.15 render -q delivery --video-frame-format png -o final.mp4
```
Aset dalam `<scratch>/hf/assets`: broll.mp4, bed.wav, freeze.png, fonts/ (Caveat Brush, Caveat 700, VT323 dari @fontsource), sfx/.
