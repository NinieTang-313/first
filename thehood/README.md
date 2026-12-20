# The Hood Racquet Club · Sabtu malam — video pendek 9:16

Status: **preview v1, waiting for Ninie's approval** before the final render.

- Source: Google Drive folder (8 videos + 11 photos, 19 Dec 2026). Raw files are not in git.
- Preview: `preview/thehood_preview_v1_full.mp4` (37.7 s, draft quality).
- HyperFrames project: `hyperframes/` (index.html + `compositions/`: hook, chip, court, serve, group, captions).
- Notes: `hyperframes/REVIEW.md`.

## Rebuild
1. Download the Drive files into a folder `<raw>`.
2. `python3 scripts/prep_media.py <raw> hyperframes` (HLG HDR → SDR 1080×1920 30 fps, natural grade; photos to 1440 px).
3. Copy the SFX (`pop`, `whoosh`, `click-soft` from the media-use skill) into `hyperframes/assets/sfx/`, make `whoosh-low.wav` (whoosh at 0.84× pitch) and `assets/audio/amb_court.wav` (play.mp4 0–7 s); commands in the project history.
4. Captions: edit `scripts/gen_captions.py`, then `python3 scripts/gen_captions.py hyperframes/compositions/captions.html`.
5. `npx hyperframes check`, then `npx hyperframes render -q delivery`.

## Design (different from Elenour)
League Gothic (slanted titles) · Outfit 800 captions in dark-green pills · Space Mono scoreboard chips · court green #0E3B2D · pickleball lime #D8F23E.
