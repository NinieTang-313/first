import json, sys, os, glob, wave
import numpy as np
def load(p):
    w=wave.open(p); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768; return a
from faster_whisper import WhisperModel

work = sys.argv[1]
model = WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
for wav in sorted(glob.glob(os.path.join(work, "clip*.wav"))):
    out = wav.replace(".wav", ".json")
    if os.path.exists(out):
        continue
    segs, info = model.transcribe(load(wav), word_timestamps=True, beam_size=5, vad_filter=True, vad_parameters=dict(min_silence_duration_ms=300, speech_pad_ms=150), language="ms",
                                  condition_on_previous_text=False)
    data = {"lang": info.language, "prob": info.language_probability, "segments": []}
    for s in segs:
        data["segments"].append({"start": s.start, "end": s.end, "text": s.text,
                                 "words": [{"w": w.word, "s": w.start, "e": w.end, "p": w.probability} for w in (s.words or [])]})
    json.dump(data, open(out, "w"), ensure_ascii=False, indent=1)
    print(os.path.basename(wav), info.language, round(info.language_probability, 2), flush=True)
