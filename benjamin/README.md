# Video keluarga Benjamin: 9:16

Status: **preview v5, menunggu kelulusan** (`preview/benjamin_preview_v5.mp4`, 61.2 s). v5 = v4 + Ayden di hujung (pilihan pemilik). Render final hanya selepas diluluskan.

**Siapa siapa (pembetulan v4, disahkan dengan screenshot daripada pemilik):** Benjamin = budak berambut panjang, berblazer hitam dan berbaju biru muda. Dia bercerita tentang Ruby Bridges di pentas, dengan latar torii dan Gunung Fuji (klip c07). Budak berbaju Korea dan budak graduasi = Ayden, adiknya. MC berbaju kuning **bukan** Benjamin; v3 tersilap tentang ini.

Gaya: video kenangan keluarga, seolah-olah keluarga sendiri yang edit. Tiada tema "goodbye" atau majlis. Tulisan minimum: hanya caption untuk kata-kata Benjamin, satu tag nama, dan nama di hujung.

## Klip sumber (Google Drive, 16 Dis 2026)
| fail | masa rakam | isi |
|---|---|---|
| **c07** | 16:23 | **Benjamin bercerita tentang Ruby Bridges (6 minit). Digunakan untuk v4.** "Hi mommy, daddy!" 72.7s, perkenalan 20.5s, cerita 37–58s dan 108–197s, pengajaran 286–303s, "Thank you all, bye-bye" 304.6s, tunduk hormat di depan torii 324–334s |
| c06 | 16:44 | Ayden (baju merah/Korea, disahkan oleh pemilik) di pentas. 0.3–3.85s digunakan dalam v5 |
| c05 | 17:51 | Sesi penyampaian hadiah |
| c04 | 17:52 | MC baju kuning, Mommy peluk Ayden |
| c03 | 18:08 | Mommy bermain dengan budak kecil |
| c02 | 18:34 | Graduasi Ayden |
| c01 | 18:36 | Daddy dukung Ayden dengan sijil |

v5 menggunakan c07 (Benjamin) dan c06 0.3–3.85s (Ayden). c01–c05 tidak digunakan.

## Susunan v4 (`edit/shots.json`)
1. Hook: "Hi mommy, daddy!" dua kali (c07 72.3s), Benjamin tersenyum di mikrofon.
2. "Assalamualaikum to our parents and friends." → "My name is" + tag nama "Benjamin Malik" → "I'm six years old." → "...the story of the girl who changed history. Based on the true story of Ruby Bridges, USA." ("in 1960" yang berulang dibuang.)
3. "In 1960, there was a little six-year-old black girl named Ruby Bridges."
4. Page-turn → "Despite all the hatred around her, Ruby never gave up going to school. She continued and eventually became a symbol of courage, equality and hope."
5. Page-turn → "A powerful lesson, sometimes even a little child can make a big difference in changing the world." → "Thank you all, bye-bye!"
6. Page-turn → Benjamin dan kawan-kawan di depan torii, tangan diangkat dan tunduk hormat.
7. (v5) Page-turn → Ayden di pentas dengan baju merah (c06).
8. (v5) Kad penutup: halaman krim dengan dua gambar (Benjamin angkat tangan, Ayden) dan "Benjamin & Ayden ♡"; bunyi tepukan dewan (c07 316–319s). Generator: `scripts/gen_hf_v5.py`.

## Design v4 (berbeza daripada v1–v3 dan Elenour)
- Gaya "storybook": caption Nunito 900 putih dengan garis navy. Hook berwarna kuning dan lebih besar.
- Tag nama "Benjamin Malik" dalam Fraunces italic, pada kad krim dengan jalur merah. Nama ini tidak diulang dalam caption.
- Page-turn berwarna krim pada lompatan masa. Kilat kamera dan freeze dengan slow push di hujung.
- Zoom perlahan pada setiap shot, dan punch-in (1.14x) di tengah shot yang panjang.
- SFX halus: pop (hook), kertas (tag nama), whoosh (page-turn), shutter dan shimmer (hujung). Tiada muzik; suara Benjamin jelas (-15 LUFS, puncak -1.6 dBFS).
- Semua teks dalam safe zone TikTok/Reels/Shorts. `hyperframes check` lulus (ok: true). Beberapa amaran `line_unread` kekal sebab Benjamin bercakap laju.

## Bina semula
```
python3 scripts/build.py <scratch>          # raw/cNN.mp4 -> edit/broll.mp4, bed_raw.wav, timeline.json, freeze.png
ffmpeg -i <scratch>/edit/bed_raw.wav -af loudnorm=I=-15:TP=-1.5:LRA=11 -ar 48000 <scratch>/hf/assets/bed.wav
cp <scratch>/edit/broll.mp4 <scratch>/edit/freeze.png <scratch>/hf/assets/
cp <scratch>/edit/still_*.png <scratch>/hf/assets/
python3 scripts/gen_hf_v5.py <scratch>      # -> <scratch>/hf/index.html (v1–v4: gen_hf.py … gen_hf_v4.py)
cd <scratch>/hf && npx hyperframes@0.10.15 render -q delivery --video-frame-format png -o final.mp4
```
Aset dalam `<scratch>/hf/assets`: broll.mp4, bed.wav, freeze.png, fonts/ (Nunito 900, Fraunces 600 italic dari @fontsource), sfx/.
Shot list lama: `edit/shots_v1.json` (v1/v2), `edit/shots_v3.json` (v3). Transkrip c07: `transcripts/p_07_*.json`.
