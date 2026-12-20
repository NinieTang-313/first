# The Hood Racquet Club · Sabtu malam — video pendek 9:16

Status: **preview v2 (new hook, no on-screen text), waiting for Ninie's approval** before the final render.

- Source: Google Drive folder (8 videos + 11 photos, 19 Dec 2026). Raw files are not in git.
- Preview: `preview/thehood_preview_v2_tanpatulisan.mp4` (34.4 s, draft quality). v1 (with captions, old hook) kept for reference.
- HyperFrames project: `hyperframes/` (index.html + `compositions/`: serve, group). No text on screen since v2..
- Notes: `hyperframes/REVIEW.md`.

## Rebuild
1. Download the Drive files into a folder `<raw>`.
2. `python3 scripts/prep_media.py <raw> hyperframes` (HLG HDR → SDR 1080×1920 30 fps, natural grade; photos to 1440 px).
3. Copy the SFX (`pop`, `whoosh`, `click-soft` from the media-use skill) into `hyperframes/assets/sfx/`, make `whoosh-low.wav` (whoosh at 0.84× pitch) and `assets/audio/amb_court.wav` (play.mp4 0–7 s); commands in the project history.
4. (v1 only) captions came from `scripts/gen_captions.py`; v2 has no captions.
5. `npx hyperframes check`, then `npx hyperframes render -q delivery`.

## Design (different from Elenour)
League Gothic (slanted titles) · Outfit 800 captions in dark-green pills · Space Mono scoreboard chips · court green #0E3B2D · pickleball lime #D8F23E.
