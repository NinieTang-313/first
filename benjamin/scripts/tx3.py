import sys, wave, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
w=wave.open("tx/clip06.wav"); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
for (s0,s1) in [(0,1.5),(3.1,5.6),(0,6.2),(7.8,10.5)]:
    seg=a[int(s0*16000):int(s1*16000)]
    for prompt in [None,"Hi mommy! Hi daddy!"]:
        segs,_=m.transcribe(seg,word_timestamps=True,beam_size=5,vad_filter=False,language="en",condition_on_previous_text=False,initial_prompt=prompt)
        print(s0,s1,prompt,"->"," | ".join(" ".join(f"{x.word.strip()}@{x.start+s0:.2f}" for x in s.words) for s in segs))
