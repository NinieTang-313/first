import json, sys, wave, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
for name in sys.argv[2:]:
    w=wave.open(f"tx/{name}.wav"); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
    for lang in ["en"]:
        segs,info=m.transcribe(a,word_timestamps=True,beam_size=5,vad_filter=False,language=lang,condition_on_previous_text=False,initial_prompt=sys.argv[1])
        out=[]
        print("=====",name,lang)
        for s in segs:
            print(f"{s.start:6.2f}-{s.end:6.2f} {s.text}")
            print("    "," ".join(f"{x.word.strip()}[{x.start:.2f}-{x.end:.2f},{x.probability:.2f}]" for x in s.words))
            out.append({"start":s.start,"end":s.end,"text":s.text,"words":[{"w":x.word,"s":x.start,"e":x.end,"p":x.probability} for x in s.words]})
        json.dump({"segments":out},open(f"tx/{name}_{lang}_novad.json","w"),indent=1)
