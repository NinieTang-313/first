# REVIEW — The Hood · Sabtu malam (FINAL, v5, 44.86 s)

Final render 2026-12-21: `render -q delivery --sdr --video-frame-format png`, then loudnorm -14. Measured: -14.4 LUFS, TP -1.4 dBTP, no clipping; silence 0–20.875 s and 32.995–44.885 s (sound only in the court section). Frames spot-checked at 1/10/22/27/35/43 s.

9:16, 1080×1920, 30 fps, 44.86 s. Preview: `../preview/thehood_preview_v5_panjang.mp4` (draft video, audio normalised).
Built by `../scripts/gen_index_v3.py` (index.html) + `compositions/serve.html`, `compositions/group.html`.

## v5 change (Ninie: "panjangkan sikit lagi")
- 33.8 s → 44.9 s with 4 unused shots, same look and rules: walk past the café (walkin 4.0–7.2 s), the THE HOOD banner photo (IMG_20261219_195015) with a slow zoom, a wide rally (play 0.5–3.9 s, with its court sound), adik close-up (adik 2.5–5.9 s, muted).
- Sound only in the court section: 20.88–32.99 s (measured); −15.2 LUFS, true peak −1.2 dBTP, no clipping (measured, not heard).

## v4 change (Ninie: "Sound semua mute ja kecuali yang ada dalam court pukul bola")
- Every shot muted except the two rally shots (play.mp4) and the court audio under the 7-photo serve burst; all SFX removed. Sound runs 15.78–24.88 s only; silent before and after (measured).
- Level: −15.4 LUFS integrated over the court section, true peak −1.2 dBTP, no clipping (measured, not heard).

## v3 changes (Ninie: "Careful eh takpayah" + "nak aesthetic")
- **"Careful eh" removed**: it is in the car-park clip (VID_20261219_194144, 6.2–6.8 s; Whisper heard "It's full, eh?"). That shot now starts at 7.6 s, and its ambience comes from 2.0 s of the same clip, where there is no speech. Whisper on the new render finds no words.
- **Aesthetic look**: HF "Film Memory" grade on every video and photo (vintage-wash 0.72, vignette 0.14, grain 0.14), soft 0.4 s crossfades instead of hard cuts, a slow zoom in or out on every shot (sine.inOut), smooth 0.5× slow-mo on the car-park walk (60 fps source) and adik (120 fps source), group photo as a print on cream paper.
- Still **no on-screen text**; same flash-forward hook (girl smiling at the mirror) and loop ending.
- SFX softer: hook whoosh 0.14, 7 shutter clicks at 0.12 on the serve burst, a low whoosh as the print lands.

## Checked
- `check`: 0 errors; kept `timeline_track_too_dense` (7 serve frames in one scene, intended).
- Visual: before/after grade sheet, crossfade frames at 2.1, 4.9, 18.95, 27.6 s, last frame.
- Audio (measured, not heard): −14.0 LUFS after `scripts/loudnorm.py`, no clipping, sound the whole way. Whisper/VAD on the render: no words; short background-voice blips only (sign clip chatter, a child in the mirror clip).
