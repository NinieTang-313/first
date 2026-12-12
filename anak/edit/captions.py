"""Subtitles: hand-corrected text, 1-4 whole words per card, timed from Whisper word timestamps.
Chunk syntax: "text"            consumes as many Whisper tokens as it has words
              "text|n"          consumes n tokens (when the corrected text has a different word count)
              "~text|n"         consumes tokens but is NOT shown (words already on screen in a motion graphic)
              *word*            highlighted (yellow) word
Writes edit/captions.json with output times."""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from edl import BEATS
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(f"{ROOT}/edit/shots.json"))

SPEC = {   # one flat list per beat (chunks run across the beat's pieces)
    "hook": ["Okay, now,", "~the moment of truth.|4", "*Big* one.", "A big one.", "Can't wait to see", "what's *inside*...|2"],
    "intro": ["Hari ni,", "hari untuk kita", "*spend* masa", "~berdua.|1", "So, we are", "currently at", "*sushi* restaurant.|1"],
    "juice": ["*Carrot apple* juice."],
    "try": ["Try it.", "*Good!*"],
    "dish": ["This is my dish,", "*natto,*", "and also", "~tako wasabi|2"],
    "home": ["So kita orang pun", "pergilah", "~KL East Mall.|2", "Dah sampai", "~KL East Mall,|2", "ya Allah,", "ya Tuhanku.",
             "Anak I pula,|3", "dia nampak", "*Toys R Us.*", "Dia ajak masuk", "*Toys R Us.*", "Lepas tu,", "aku kena pula",
             "beli dekat dia", "*telur* ni.",
             "So, siapa nak", "*unboxing* dulu?", "Ibu ke *kakak?*", "*Kakak!*", "Okay, kakak", "*unboxing* dulu.",
             "Okay, so,", "kita biarlah dia", "*unboxing* dulu.", "Yeah, dia *excited* sangat,", "dah lama dah sebenarnya,",
             "dia nak *telur* ni.",
             "I bagi dekat dia", "sebab dia dah", "boleh *baca,*", "dia dah pandai", "buat *matematik,*", "borrowing, carrying,",
             "semua tak ada masalah.|3", "So I rasa", "I boleh *reward* dia", "dan adik-adik dia|3", "pun adalah", "juga dapatkan."],
    "wait": ["Dia kena buat apa?", "Oh, kena *potong* dulu.|5"],
    "r1": ["Buka ni.", "Oh, ni ha.|3", "Oops,", "what's in there?"],
    "stiker": ["*Stiker* je ke?", "Stiker je.", "Ni *teddy bear* ni.", "Oh, ada", "sticker je.|3"],
    "show": ["So, this is?", "*Sticker.*", "Last one", "yang dia dapat.", "Okay, the *stickers.*", "Sticker.", "I got the *sticker.*"],
    "lock": ["Oh, so,", "kat bawah ni,", "dia macam ada *lock.*", "So, kau kena", "buka benda ni.", "Okay, buka ni",
             "baru boleh keluarkan", "anak-anak telur dia ni.", "*Ta-da!*"],
    "r2": ["This is the second,", "the second *telur.*", "Ambil lah.|2", "Macam mana nak tarik", "macam tu ni?"],
    "r3": ["*Third* egg.|2", "Egg yang ketiga.|3", "So the first one", "dapat the *stickers.*", "Isn't it?", "This is",
           "the first one.", "She got *three* stickers."],
    "bead": ["Nampak macam", "boleh buat sticker.", "Eh, *bracelet!*", "Apa tu?", "Dia telur *biru.*"],
    "u4": ["Audience,", "apa kata anda?", "*Penguin!*", "Penguin?", "Is it a penguin?", "*Penguin unicorn!*"],
    "big": ["*Big* one.", "A big one.", "Can't wait to see", "what's inside.|2", "Perfect.", "Perfect.", "What's inside?", "*Oh my god!*"],
    "tear": ["You have to *tear*|4", "ikut dia punya line.|4", "Kalau tarik belah sini", "sampai bila pun", "tak *terbuka,*",
             "you kena buka", "ikut line ni."],
    "whoa": ["*Whoa!*", "*Fantastic.*", "Can you see?", "*Whoa!*", "Oh, *penguin!*|2", "It's a penguin.|3"],
    "what": ["Oh, my *goodness.*", "What is this?", "What is that?", "Cuba *baca.*", "Oh, ada", "*banyak* lagi ni."],
    "reaction": ["So her reaction|3", "be like,", "*\"Ini apa?\"*"],
    "kitchen": ["I rasa this one", "boleh buat macam", "*kitchen* kot.", "Tapi ni dia kata|4", "tak tahu.", "Keluar ke *slime?*|3"],
    "outro": ["Jadi itulah dia", "sesi *unboxing*", "anak-anak ya.", "*Emosi* mak ya,", "kalau anak-anak", "nak unboxing sekali."],
}
# beats timed from the targeted window transcripts (work/txw) where one covers the piece
TXW = {"hook", "dish", "home", "wait", "show", "lock", "r2", "r3", "bead", "u4", "big", "tear", "whoa", "what", "kitchen", "outro"}
# hand-timed cards (overlapping voices / unreliable tokens): (text, source, start, end) in source seconds
MANUAL = {
    "natto": [("This is *natto.*", "v02", 90.28, 90.95), ("Wanna try natto?", "v02", 92.50, 93.60), ("Natto, it's *good!*", "v02", 100.40, 101.50),
              ("Here it is.", "v02", 105.20, 107.10), ("Is that natto?", "v02", 111.90, 113.00), ("Thank you.", "v02", 114.10, 114.95)],
    "end": [("Okay, you *happy?*", "v07", 306.45, 307.25), ("*Happy!*", "v07", 307.51, 308.45)],
}

tx = {}
def words(src, t0, use_txw):
    if use_txw:
        files = sorted(glob.glob(f"{ROOT}/work/txw/{src}_*.json"), key=lambda f: int(f.rsplit("_", 1)[1][:-5]))
        files = [f for f in files if int(f.rsplit("_", 1)[1][:-5]) <= t0 + 0.05]
        if files: return json.load(open(files[-1]))      # else: no window here, fall back to the long-file pass
    if src not in tx:
        tx[src] = [w for s in json.load(open(f"{ROOT}/work/tx2/{src}.json"))["segments"] for w in s["words"]]
    return tx[src]

def tokens(src, t0, t1, use_txw=False):
    out = []
    for w in words(src, t0, use_txw):
        if use_txw:      # window transcripts stretch word ends into the silence after them: go by word start
            if not (t0 - 0.05 <= w["s"] <= t1 - 0.15): continue
        elif not (t0 <= (w["s"] + w["e"]) / 2 <= t1): continue
        t = w["w"].strip()
        if t.startswith("-") and out: out[-1]["w"] += t; out[-1]["e"] = w["e"]; continue
        out.append(dict(w=t, s=w["s"], e=w["e"]))
    return out

caps = []
for b in BEATS:
    ps = [p for p in S["pieces"] if p["beat"] == b["id"]]
    if not ps: continue
    def place(t_src, src):      # source time -> (output time, piece end) through the piece that holds it
        best = min((p for p in ps if p["src"] == src), key=lambda p: 0 if p["t0"] <= t_src <= p["t1"] else min(abs(t_src - p["t0"]), abs(t_src - p["t1"])))
        o = min(max(t_src + best["o0"] - best["t0"], best["o0"]), best["o1"])
        return o, best["o1"]
    if b["id"] in MANUAL:
        for txt, src, s0, e0 in MANUAL[b["id"]]:
            o0, pe = place(s0, src); o1, _ = place(e0, src)
            caps.append(dict(text=txt, s=round(o0, 3), e=round(o1, 3), piece_end=pe))
        continue
    spec = SPEC.get(b["id"], [])
    if not spec: continue          # ambient beats: no subtitles
    toks = []
    for p in ps:
        off = p["o0"] - p["t0"]
        for t in tokens(p["src"], p["t0"], p["t1"] - p.get("tail", 0), b["id"] in TXW):
            toks.append(dict(w=t["w"], s=min(max(t["s"] + off, p["o0"]), p["o1"]), e=min(max(t["e"] + off, p["o0"]), p["o1"]), pe=p["o1"]))
    k = 0
    for ch in spec:
        hidden = ch.startswith("~"); txt = ch.lstrip("~")
        n = int(txt.split("|")[1]) if "|" in txt else len(txt.split())
        txt = txt.split("|")[0]
        grp = toks[k:k + n]; k += n
        assert len(grp) == n, (b["id"], ch, [t["w"] for t in toks])
        if not hidden:
            caps.append(dict(text=txt, s=round(grp[0]["s"], 3), e=round(grp[-1]["e"], 3), piece_end=grp[-1]["pe"]))
    assert k == len(toks), (b["id"], "unused tokens", [t["w"] for t in toks[k:]])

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
