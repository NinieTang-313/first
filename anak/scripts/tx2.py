"""Re-transcribe with a vocabulary prompt (names, food, toy words) for subtitle accuracy."""
import json, os, sys, wave
import numpy as np
from faster_whisper import WhisperModel
def load(p):
    w = wave.open(p); return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
PROMPT = ("Vlog ibu dengan anak, Alya umur enam tahun. Kakak, Adik, Iris, ibu. Sushi, natto, wasabi, octopus, "
          "carrot apple juice. Toys R Us, unboxing, telur, sticker, gelang, slime, penguin unicorn. Okay, so, I, you, dia.")
m = WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
for n in sys.argv[1:]:
    out = f"tx2/{n}.json"
    if os.path.exists(out): continue
    segs, info = m.transcribe(load(f"audio/{n}.wav"), word_timestamps=True, beam_size=5, vad_filter=True,
                              vad_parameters=dict(min_silence_duration_ms=300, speech_pad_ms=150),
                              language="ms", initial_prompt=PROMPT, condition_on_previous_text=False)
    d = {"segments": [{"start": s.start, "end": s.end, "text": s.text,
                       "words": [{"w": w.word, "s": w.start, "e": w.end, "p": round(w.probability, 2)} for w in (s.words or [])]} for s in segs]}
    json.dump(d, open(out, "w"), ensure_ascii=False, indent=1)
    print("done", n, flush=True)
