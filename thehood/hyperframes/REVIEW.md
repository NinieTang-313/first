# REVIEW — The Hood · Sabtu malam (preview v1)

9:16, 1080×1920, 30 fps, 37.66 s. Preview: `../preview/thehood_preview_v1_full.mp4` (draft quality).

## Creative calls
- **There is no voiceover in the footage.** Whisper (large-v3 + VAD) found only ambient sound: a "Wow" (dance clip), "What are you doing?" (mirror clip), background chatter. So there were no silences or repeated sentences to cut. The captions are short story text I wrote (1–4 words), and the clips' own ambience (crowd, pickleball hits) is kept low under them.
- **Hook:** the little one's close-up looking unimpressed on the chair + "POV: AJAK ANAK-ANAK TEMAN MAIN PICKLEBALL". Her face fills frame 0 (thumbnail) and the text is already readable there.
- **Order:** hook → night sign (date/time chip) → car park → mirror selfie → walk inside → empty court ("COURT INDOOR") → game → 7-photo serve burst as stop-motion ("SERVE!") → second rally → the little one as "juri" → group photo card ("GENG PICKLEBALL") → girl dancing at the "Keep Showing Up" mirror → CTA "Korang pernah cuba? / Komen bawah!".
- **New design "Courtside Night"** (different from Elenour's pink Montserrat outline / Quicksand ribbon): League Gothic slanted titles, Outfit 800 captions in dark-green pills, Space Mono scoreboard chips, court green #0E3B2D + pickleball lime #D8F23E, court-line and pickleball motifs.
- Cut or punch-in every 2.6–3.4 s. Every caption sits in the TikTok/Reels/Shorts safe area (x 120–780, y ≤ 1240). In both pickleball game shots the captions go to the top because a player stands in the bottom band.
- Caption words never repeat the motion graphic on screen at the same time.

## Checked
- `check`: 0 errors. Kept warnings: `timeline_track_too_dense` (17 caption groups in one captions host, which is the intended structure); info `container_overflow` on the masked "COURT INDOOR" rise (intentional mask).
- Visual: review sheets (each beat, every cut ±0.2 s, phone width). No text over a face; no jump or blank frame at any cut.
- Audio (measured, not heard): sound present the whole way, no silence gaps, no clipping, true peak −1.9 dBTP, **−19.7 LUFS (below the −14 to −16 social target)**: to be raised at the final render.

## Weakest shot / next
- The group photo is small (landscape photo in a 9:16 frame). It is shown as a tilted card over a court graphic to make that a design choice.
- Captions are my words: easy to change in `scripts/gen_captions.py` (then re-run it).
