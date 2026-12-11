import json, sys, os, glob, wave
import numpy as np
def load(p):
    w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
from faster_whisper import WhisperModel
m = WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
order = sorted(glob.glob("audio/*.wav"), key=os.path.getsize)
for wav in order:
    out = "tx/" + os.path.basename(wav).replace(".wav", ".json")
    if os.path.exists(out): continue
    segs, info = m.transcribe(load(wav), word_timestamps=True, beam_size=5, vad_filter=True, language="ms", condition_on_previous_text=False)
    d = {"segments": [{"start": s.start, "end": s.end, "text": s.text, "words": [{"w": w.word, "s": w.start, "e": w.end} for w in (s.words or [])]} for s in segs]}
    json.dump(d, open(out, "w"), ensure_ascii=False, indent=1)
    print("done", out, len(d["segments"]), flush=True)
