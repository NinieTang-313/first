# SiiKat × Annahoo Clinic: "Glow From Within, Beyond Tiredness" (community talk, 18.12.2026)

Video 9:16, 110 saat, tanpa muzik dan tanpa voiceover (Ninie rakam VO sendiri, rujuk `SKRIP_VOICEOVER.md`).

## Status
3 preview tema (24 saat pertama) dah dihantar: A. Warm Gold, B. Sage Spa, C. Mocha. Menunggu pilihan.

## Keputusan Ninie
- Collage pembuka ialah video 3 panel: atas pouch SiiKat, tengah pintu SiiKat terbuka (slow-mo), bawah neon "from Scalp to Soul". Panel tengah membesar jadi skrin penuh.
- Tiada muzik dan voiceover dalam edit. Skrip VO diberi selepas edit siap.
- Durasi 1 hingga 2 minit.
- Shot selfie Ninie (VID_20261218_111210) dibuang atas permintaan.

## Sumber
Folder Google Drive (24 fail: 20 video, 4 gambar). Muat turun: `gdown --folder <link> -O src`.
Klip HDR (HLG bt2020) ditonemap ke SDR, kemudian gred "cream" varian B (`scripts/grade.py`).

## Bina semula
1. `python3 scripts/build_broll.py <scratch> <build>`: potong + gred `edit/shots.json` dan panel collage `edit/panels.json`.
2. `python3 scripts/gen_hf.py <build> <projek> <gold|sage|mocha>`: komposisi HyperFrames.
3. `npx hyperframes@0.10.15 render <projek> -q looks --video-frame-format png -o out.mp4`
