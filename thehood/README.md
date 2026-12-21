# The Hood Racquet Club · Sabtu malam — video pendek 9:16

Status: **final rendered** (v5 approved: 44.9 s, aesthetic, no text, sound only from the court ball hits).

- Final (upload copy, in git): `final/TheHood_SabtuMalam_9x16_final_upload.mp4`: 1080×1920, 30 fps, H.264 CRF 18, AAC, -14.4 LUFS, true peak -1.4 dBTP, 67 MB.
- Master (116 MB, too big for git, delivered in chat): `final/TheHood_SabtuMalam_9x16_final.mp4`, same audio.

- Source: Google Drive folder (8 videos + 11 photos, 19 Dec 2026). Raw files are not in git.
- Preview: `preview/thehood_preview_v5_panjang.mp4` (44.9 s). Earlier previews v1–v4 kept for reference.
- HyperFrames project: `hyperframes/` (index.html + `compositions/`: serve, group). No text on screen since v2..
- Notes: `hyperframes/REVIEW.md`.

## Rebuild
1. Download the Drive files into a folder `<raw>`.
2. `python3 scripts/prep_media.py <raw> hyperframes` (HLG HDR → SDR 1080×1920 30 fps, natural grade; photos to 1440 px), then `python3 scripts/prep_slowmo.py <raw> hyperframes`.
3. Copy the SFX (`pop`, `whoosh`, `click-soft` from the media-use skill) into `hyperframes/assets/sfx/`, make `whoosh-low.wav` (whoosh at 0.84× pitch) and `assets/audio/amb_court.wav` (play.mp4 0–7 s); commands in the project history.
4. (v1 only) captions came from `scripts/gen_captions.py`; v2 has no captions.
5. `python3 scripts/gen_index_v3.py hyperframes/index.html`, `npx hyperframes check`, `npx hyperframes render -q delivery`, then `python3 scripts/loudnorm.py <render> <final>`.

## Design (v3, different from Elenour)
No text. Warm faded film grade with light grain, soft crossfades, slow zooms, slow-mo, cream paper (#EFE8DC) for the group print.
