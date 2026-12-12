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

SPEC = {
    "hook": [["Okay, now", "~the moment of truth.|4"], ["Can't wait to see", "what's *inside*...|2"]],
    "intro": [["Hari ni,", "hari untuk kita", "*spend* masa", "~berdua.|1"]],
    "sushi": [["So, we are", "currently at"], ["*sushi* restaurant.|2"]],
    "juice": [["*Carrot apple* juice."]],
    "try": [["Try it."], ["*Good!*"]],
    "tunggu": [["Okay, kita tunggu", "semua makanan", "sampai dulu, okay?"], ["Boleh tengok je,", "tak boleh *sentuh.*"]],
    "dish": [["This is my dish,", "*natto,*", "and also", "~tako|1"], []],
    "store": [["So kita orang pun", "pergilah", "~KL East Mall.|2", "Dah sampai", "~KL East Mall,|2", "ya Allah,", "ya Tuhanku.",
               "Anak I pula,", "dia nampak", "*Toys R Us.*", "Dia ajak masuk", "*Toys R Us.*",
               "Lepas tu,", "aku kena pula", "beli dekat dia", "*telur* ni."]],
    "excited": [["Yeah, dia *excited* sangat,|4", "lama dah sebenarnya,|3", "dia nak *telur* ni.|4"]],
    "reward": [["Lagi satu,", "I bagi dekat dia", "sebab dia dah", "boleh *baca,*", "dia dah pandai", "buat *matematik,*",
                "borrowing, carrying,", "semua tak ada masalah.", "So I rasa", "I boleh *reward* dia", "dan adik-adik dia",
                "pun adalah", "juga dapatkan."]],
    "siapa": [["So, siapa nak", "*unboxing* dulu?", "Ibu ke *kakak?*"], ["*Kakak!*", "Okay, kakak", "*unboxing* dulu."]],
    "wait": [["Dia kena buat apa?", "Oh, kena *potong* dulu.|5"],
             ["*Lamanya* lah,|2", "nak tunggu *berjanggut* lah,|4", "aku nak tunggu", "kau buka", "benda ni je."],
             ["Adik ya,", "can you give me", "the *camera?*", "I want to", "record *kakak.*"]],
    "r1": [["Buka ni."], ["Oh, ni ha.|3", "Oops,", "what's in there?"]],
    "stiker": [["*Stiker* je ke?"], ["Stiker je.", "Ni *teddy bear* ni.", "Oh, ada", "sticker je.|3"]],
    "show": [["So, this is?", "*Sticker.*", "Last one", "yang dia dapat.", "Okay, the *stickers.*"], ["Sticker.", "I got the *sticker.*"]],
    "hurry": [["Eh, *cepatlah,* cepatlah."], ["Kau banyak pula", "*songeh* kau,|2", "sticker, sticker,|2", "sticker apa?|2"]],
    "lock": [["Oh, so,", "kat bawah ni,", "dia macam ada *lock.*", "So, kau kena", "buka benda ni."],
             ["Okay, buka ni", "baru boleh keluarkan", "anak-anak telur dia ni.", "*Ta-da!*"],
             ["Tak boleh ya,", "tak boleh,", "ni kakak punya barang.", "Jangan *kacau.*"]],
    "r2": [["This is the second,", "the second *telur.*"], ["Ambil lah.|2", "Macam mana nak tarik", "macam tu ni?"]],
    "hair": [["Ya, rambut ya,", "*serabut* ya.", "Ibu tak nak ya.", "Rambut serabut-serabut,|3", "ibu tak nak", "pergi keluar."],
             ["Ha, rambut,|2", "rambut *serabai* ni.|3"], ["Tolak rambut semua", "pergi *belakang.*"]],
    "r3": [["Third egg.|2", "Egg yang *ketiga.*|3"], ["So the first one", "dapat the *stickers.*"], ["She got *three* stickers."]],
    "bead": [["Nampak macam", "boleh buat sticker.", "Eh, *bracelet!*"], ["Apa tu?", "Dia telur *biru.*"]],
    "u3": [["Ya Allah,", "*lamanya* nak buka", "telur kau ni."]],
    "u4": [["Audience,", "apa kata anda?"], ["*Penguin!*"], ["Is it a penguin?"], ["*Penguin unicorn!*"]],
    "u5": [["*Big* one!"], ["Perfect."], ["What's inside?", "*Oh my god!*"]],
    "tear": [["You have to *tear*|4", "ikut dia punya line.|4", "Kalau tarik belah sini", "sampai bila pun", "tak *terbuka,*",
              "you kena buka", "ikut line ni."]],
    "whoa": [["Okay, now."], ["*Whoa!*"], ["*Fantastic.*", "Can you see?"], ["*Whoa!*", "Oh, *penguin!*|2", "It's a penguin.|3"]],
    "what": [["Oh, my *goodness.*", "What is this?"], ["What is that?", "Cuba *baca.*"], ["What the *heck*", "is this?"],
             ["Oh, ada", "*banyak* lagi ni."]],
    "jangan": [["Eh, jangan, jangan,|3", "jangan, jangan.|2", "Jangan *over,*|2", "jangan *over.*|2", "Eh, ni dah", "buka *tadi.*"]],
    "u6": [None, ["So her reaction|3", "be like,", "*\"Ini apa?\"*"]],
    "kitchen": [["I rasa this one", "boleh buat macam", "*kitchen* kot."], ["Tapi ni dia kata|4", "tak tahu.", "Keluar ke *slime?*|3"]],
    "outro": [["Jadi itulah dia", "sesi *unboxing*", "anak-anak ya.", "*Emosi* mak ya,", "kalau anak-anak", "nak unboxing sekali."]],
}
# beats timed from the targeted window transcripts (work/txw), more accurate than the long-file pass there
TXW = {"dish", "wait", "show", "hurry", "lock", "r2", "hair", "r3", "bead", "tear", "whoa", "what", "jangan", "kitchen", "outro"}
# pieces whose Whisper tokens are unreliable (overlapping voices): timed by hand from the waveform / window transcripts
MANUAL = {
    ("u6", 0): [("You kena", 266.40, 267.10), ("*terkejut* tau.", 267.10, 268.45), ("You kena *terkejut.*", 268.50, 269.10),
                ("*Terkejut!*", 269.15, 269.75)],
    ("end", 0): [("Okay, you *happy?*", 306.45, 307.25), ("*Happy!*", 307.51, 308.45)],
    ("natto", 0): [("This is *natto.*", 89.90, 90.95)],
    ("natto", 1): [("Wanna try natto?", 92.50, 93.60)],
    ("natto", 2): [("Natto, it's *good!*", 100.40, 101.50)],
    ("natto", 3): [("Here it is.", 105.20, 107.10)],
    ("natto", 4): [("Is that natto?", 111.90, 113.00)],
    ("natto", 5): [("Thank you.", 114.10, 114.95)],
}

tx = {}
def words(src, t0, use_txw):
    if use_txw:
        files = sorted(glob.glob(f"{ROOT}/work/txw/{src}_*.json"), key=lambda f: int(f.rsplit("_", 1)[1][:-5]))
        files = [f for f in files if int(f.rsplit("_", 1)[1][:-5]) <= t0 + 0.05]
        assert files, (src, t0)
        return json.load(open(files[-1]))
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
    for pi, p in enumerate(ps):
        off = p["o0"] - p["t0"]
        clamp = lambda t: min(max(t, p["o0"]), p["o1"])
        if (b["id"], pi) in MANUAL:
            for txt, s, e in MANUAL[(b["id"], pi)]:
                caps.append(dict(text=txt, s=round(clamp(s + off), 3), e=round(clamp(e + off), 3), piece_end=p["o1"]))
            continue
        spec = SPEC.get(b["id"], [[]] * len(ps))[pi]
        if not spec: continue
        toks = tokens(p["src"], p["t0"], p["t1"], b["id"] in TXW); k = 0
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
