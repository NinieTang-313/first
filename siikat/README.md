# SiiKat × Annahoo Clinic: "Glow From Within, Beyond Tiredness" (community talk, 18.12.2026)

Video 9:16, 2:16 (136.17 s), termasuk babak room tour bilik treatment (fail Drive berasingan 1xWgoAoR…, disimpan sebagai `src/VID_room.mp4`), tanpa muzik. Ada petikan suara speaker asal (bersubtitle); slot selebihnya untuk VO Ninie (rujuk `SKRIP_VOICEOVER.md`).

## Status
Tema dipilih: **A. Warm Gold** (Great Vibes + Cormorant Garamond, bingkai emas nipis, glow gelap lembut di belakang teks).
Final: `final/SiiKat_AnnahooClinic_GlowFromWithin_9x16_gold.mp4` (1080×1920, 30fps, 10.4 Mbps, 148 MB, audio speaker -16 LUFS). Tidak di-commit: melebihi had 100 MB GitHub.

## Keputusan Ninie
- Collage pembuka ialah video 3 panel: atas pouch SiiKat, tengah pintu SiiKat terbuka (slow-mo), bawah neon "from Scalp to Soul". Panel tengah membesar jadi skrin penuh.
- Tiada muzik. VO Ninie dirakam sendiri; petikan suara speaker dikekalkan (hos, Dr. Fatin, Prisca, nutrisi, minuman, 13 step Ratu Headspa, scalp scan). Audio: highpass/lowpass, afftdn, compressor, setiap petikan -18 LUFS, master +2 dB.
- Durasi 1 hingga 2 minit.
- Shot selfie Ninie (VID_20261218_111210) dibuang atas permintaan.
- Shot pintu kaca "FOR WOMEN" (VID_20261218_110848) dibuang sebab bergegar (vidstabdetect: 8–18 px/frame). Diganti pan stabil ruang spa (VID_20261218_111124), yang juga jadi shot skrin penuh selepas collage.

## Sumber
Folder Google Drive (24 fail: 20 video, 4 gambar). Muat turun: `gdown --folder <link> -O src`.
Klip HDR (HLG bt2020) ditonemap ke SDR, kemudian gred "cream" varian B (`scripts/grade.py`).

## Bina semula
1. `python3 scripts/build_broll.py <scratch> <build>`: potong + gred `edit/shots.json` dan panel collage `edit/panels.json`.
2. `python3 scripts/gen_hf.py <build> <projek> <gold|sage|mocha>`: komposisi HyperFrames.
3. Render dalam 4 bahagian (boleh disambung jika terhenti): `npx hyperframes@0.10.15 render <projek> --start A --end B -q delivery --video-frame-format png`, gabung dengan concat, mux `speakers.wav`, encode CRF 18.

## Video kedua (tema Sage, account TikTok lain)
- Senarai babak: `edit_v2/shots.json` (2:06). Pembukaan hook ayat, tiada collage; ayat speaker dan babak berbeza dari video pertama.
- Bina: `SHOTS=edit_v2/shots.json LOOK=sage python3 scripts/build_broll.py <scratch> <build_v2>`, kemudian `python3 scripts/gen_hf_v2.py <build_v2> <hf>/v2`, render dengan HyperFrames.
- Skrip VO: `SKRIP_VOICEOVER_V2.md`.

### v2 FINAL dengan VO Ninie
- Audio diambil daripada export VO Ninie (vicut), selari dengan render v2 (lag 0.00 s). Hanya highpass 70 Hz + loudnorm -16 LUFS.
- Sari kata VO (italic serif) ditambah dalam `VO_CAPS` di `scripts/gen_hf_v2.py`.
- Shot tourA ditukar (room 9.6 s) supaya tiada orang lalu depan kamera.
- Output: `final/SiiKat_GlowFromWithin_9x16_sage_FINAL_VO.mp4` + `_LITE.mp4` (2:06).
