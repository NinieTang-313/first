"""Subtitles: hand-corrected text, 1-4 whole words per card, timed from Whisper word timestamps.
Chunk syntax: "text"            consumes as many Whisper tokens as it has words
              "text|n"          consumes n tokens (when the corrected text has a different word count)
              "~text|n"         consumes tokens but is NOT shown (words already on screen in a motion graphic)
              *word*            highlighted (yellow) word
Writes edit/captions.json with output times."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from edl import BEATS
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(f"{ROOT}/edit/shots.json"))

SPEC = {
    "hook": [["Okay, now", "~the moment of truth.|4"], ["Can't wait to see", "what's *inside*...|2"]],
    "intro": [["Hari ni,", "hari untuk kita", "*spend* masa", "~berdua.|1"]],
    "sushi": [["So, we are", "currently at"], ["*sushi* restaurant.|2"]],
    "juice": [["*Carrot apple* juice."]],
    "try": [["Try it."], ["*Good!*"]],
    "tunggu": [["Okay, kita tunggu", "semua makanan", "sampai dulu, okay?"], ["Boleh tengok je,", "tak boleh *sentuh.*"]],
    "store": [["So kita orang pun", "pergilah", "~KL East Mall.|2", "Dah sampai", "~KL East Mall,|2", "ya Allah,", "ya Tuhanku.",
               "Anak I pula,", "dia nampak", "*Toys R Us.*", "Dia ajak masuk", "*Toys R Us.*",
               "Lepas tu,", "aku kena pula", "beli dekat dia", "*telur* ni."]],
    "boxing": [[]],
    "excited": [["Yeah, dia *excited* sangat,|4", "lama dah sebenarnya,|3", "dia nak *telur* ni.|4"]],
    "reward": [["Lagi satu,", "I bagi dekat dia", "sebab dia dah", "boleh *baca,*", "dia dah pandai", "buat *matematik,*",
                "borrowing, carrying,", "semua tak ada masalah.", "So I rasa", "I boleh *reward* dia", "dan adik-adik dia",
                "pun adalah", "juga dapatkan."]],
    "siapa": [["So, siapa nak", "*unboxing* dulu?", "Ibu ke *kakak?*"], ["*Kakak!*", "Okay, kakak", "*unboxing* dulu."]],
    "u1": [["Oops,", "what's in there?"]],
    "u2": [["Okay, buka ni", "baru boleh keluarkan", "anak-anak telur dia ni.", "*Ta-da!*"]],
    "u3": [["Ya Allah,", "*lamanya* nak buka", "telur kau ni."]],
    "u4": [["Audience,", "apa kata anda?"], ["*Penguin!*"], ["Is it a penguin?"], ["*Penguin unicorn!*"]],
    "u5": [["*Big* one!"], ["Perfect."], ["What's inside?", "*Oh my god!*"]],
    "u6": [None, ["So her reaction|3", "be like,", "*\"Ini apa?\"*"]],
}
# pieces whose Whisper tokens are unreliable (overlapping voices): timed by hand from the waveform / first-pass transcript
MANUAL = {
    ("u6", 0): [("You kena", 266.40, 267.10), ("*terkejut* tau.", 267.10, 268.45), ("You kena *terkejut.*", 268.50, 269.10),
                ("*Terkejut!*", 269.15, 269.75)],
    ("end", 0): [("Okay, you *happy?*", 306.45, 307.25), ("*Happy!*", 307.51, 308.45)],
}

tx = {}
def tokens(src, t0, t1):
    if src not in tx:
        tx[src] = [w for s in json.load(open(f"{ROOT}/work/tx2/{src}.json"))["segments"] for w in s["words"]]
    out = []
    for w in tx[src]:
        m = (w["s"] + w["e"]) / 2
        if not (t0 <= m <= t1): continue
        t = w["w"].strip()
        if t.startswith("-") and out: out[-1]["w"] += t; out[-1]["e"] = w["e"]; continue
        out.append(dict(w=t, s=w["s"], e=w["e"]))
    return out

caps = []
for b in BEATS:
    ps = [p for p in S["pieces"] if p["beat"] == b["id"]]
    for pi, p in enumerate(ps):
        off = p["o0"] - p["t0"]
        clamp = lambda t: min(max(t, p["o0"]), p["o1"])
        if (b["id"], pi) in MANUAL:
            for txt, s, e in MANUAL[(b["id"], pi)]:
                caps.append(dict(text=txt, s=round(clamp(s + off), 3), e=round(clamp(e + off), 3), piece_end=p["o1"]))
            continue
        spec = SPEC.get(b["id"], [[]] * len(ps))[pi]
        if not spec: continue
        toks = tokens(p["src"], p["t0"], p["t1"]); k = 0
        for ch in spec:
            hidden = ch.startswith("~"); txt = ch.lstrip("~")
            n = int(txt.split("|")[1]) if "|" in txt else len(txt.split())
            txt = txt.split("|")[0]
            grp = toks[k:k + n]; k += n
            assert len(grp) == n, (b["id"], pi, ch, [t["w"] for t in toks])
            if not hidden:
                caps.append(dict(text=txt, s=round(clamp(grp[0]["s"] + off), 3), e=round(clamp(grp[-1]["e"] + off), 3), piece_end=p["o1"]))
        assert k == len(toks), (b["id"], pi, "unused tokens", [t["w"] for t in toks[k:]])

# timing polish: show each card until the next one (max +0.35s after the last word, never past its piece by >0.1s)
caps.sort(key=lambda c: c["s"])
for i, c in enumerate(caps):
    nxt = caps[i + 1]["s"] if i + 1 < len(caps) else S["dur"]
    c["e"] = round(min(max(c["e"], c["s"] + 0.45) + 0.3, nxt, c["piece_end"] + 0.1), 3)
    c.pop("piece_end")
    assert 1 <= len(re.sub(r"[*\"]", "", c["text"]).split()) <= 4, c
json.dump(caps, open(f"{ROOT}/edit/captions.json", "w"), ensure_ascii=False, indent=1)
for c in caps: print(f"{c['s']:6.2f}-{c['e']:6.2f}  {c['text']}")
print(len(caps), "captions")
