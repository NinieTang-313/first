import json, sys, wave, numpy as np
from faster_whisper import WhisperModel
w=wave.open(sys.argv[1]); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
m=WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=4)
prompt="Glow lepas solat? Yes, that's a thing now. Elenour launch. All-white dress code. Glow Serum Mist. Rose-scented. Lepas wuduk. RM89.90. Made in Malaysia."
segs,info=m.transcribe(a, word_timestamps=True, beam_size=5, language="ms", vad_filter=False, condition_on_previous_text=False, initial_prompt=prompt)
out={"segments":[]}
for s in segs:
    out["segments"].append({"start":s.start,"end":s.end,"text":s.text,"words":[{"w":x.word,"s":x.start,"e":x.end,"p":x.probability} for x in s.words]})
    print(f"[{s.start:.2f}-{s.end:.2f}] {s.text}", flush=True)
json.dump(out, open(sys.argv[2],"w"), ensure_ascii=False, indent=1)
