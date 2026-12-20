# REVIEW — The Hood · Sabtu malam (preview v4 "aesthetic", court sound only)

9:16, 1080×1920, 30 fps, 33.76 s. Preview: `../preview/thehood_preview_v4_bunyicourt.mp4` (draft video, audio normalised).
Built by `../scripts/gen_index_v3.py` (index.html) + `compositions/serve.html`, `compositions/group.html`.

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
