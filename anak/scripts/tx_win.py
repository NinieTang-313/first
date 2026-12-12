"""Targeted transcription of short windows (no VAD, vocabulary prompt); prints absolute word times.
usage: tx_win.py src:start:end ...   -> work/txw/<src>_<start>.json"""
import json, os, sys, subprocess, numpy as np
from faster_whisper import WhisperModel
PROMPT = ("Vlog ibu dengan anak, Alya umur enam tahun. Kakak, Adik, Iris, ibu. Sushi, natto, wasabi, octopus, eel, "
          "carrot apple juice. Unboxing, telur, sticker, gelang, bracelet, slime, penguin unicorn. Okay, so, I, you, dia.")
m = WhisperModel("mobiuslabsgmbh/faster-whisper-large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
os.makedirs("work/txw", exist_ok=True)
for arg in sys.argv[1:]:
    src, a, b = arg.split(":"); a, b = float(a), float(b)
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", f"raw/{src}.mp4", "-ac", "1", "-ar", "16000",
                          "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    segs, _ = m.transcribe(x, word_timestamps=True, beam_size=5, vad_filter=False, language="ms", initial_prompt=PROMPT,
                           condition_on_previous_text=False)
    words = [dict(w=w.word.strip(), s=round(w.start + a, 2), e=round(w.end + a, 2), p=round(w.probability, 2)) for s in segs for w in s.words]
    json.dump(words, open(f"work/txw/{src}_{int(a)}.json", "w"), ensure_ascii=False, indent=0)
    print(f"== {src} {a}-{b}: " + " ".join(f"{w['w']}[{w['s']:.1f}]" for w in words), flush=True)
