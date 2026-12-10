"""Generate the HyperFrames composition (index.html) for the Elenour short.
Inputs: vo_cut.json (word timings on the cut voiceover), shots.json (B-roll cuts + zooms)."""
import json, sys, re, html

S = sys.argv[1]
import os
THEME = os.environ.get("THEME", "rose")
P = os.environ.get("OUTP", f"{S}/hf/elenour2")
# alternative looks for a second account: font + outline + keyword colours (Montserrat/Rose Berry is the first account's look)
THEMES = {
  "rose":  dict(css=""),
  "mocha": dict(font="outfit-latin-wght-normal.woff2", fam="Outfit", w="100 900",
                css=":root{--berry:#4a2a1e;--blush:#f7c6a0;} .ln{background:rgba(255,248,240,.95);box-shadow:0 0 6px rgba(74,42,30,.3);} .card .rule{box-shadow:0 2px 8px rgba(74,42,30,.4);}"),
  "navy":  dict(font="archivo-black-latin-400-normal.woff2", fam="Archivo Black", w="400",
                css=":root{--berry:#16254a;--blush:#a6d8ff;} .cap span,.card .big,.card .num{font-weight:400;} .cap span{font-size:54px;} .card .big{font-size:80px;} .card .big.hook{font-size:74px;} .card .big.sm{font-size:62px;} .card .kick,#stamp{font-family:'Archivo Black';font-weight:400;} .ln{box-shadow:0 0 6px rgba(22,37,74,.3);}"),
  "noir":  dict(font="anton-latin-400-normal.woff2", fam="Anton", w="400",
                css=":root{--berry:#141414;--blush:#f3d27a;} .cap span,.card .big,.card .num{font-weight:400;letter-spacing:.02em;} .cap span{font-size:66px;} .card .big{font-size:100px;} .card .big.hook{font-size:96px;} .card .big.sm{font-size:76px;} .card .num{font-size:230px;} .ln{box-shadow:0 0 6px rgba(0,0,0,.3);}"),
}
TH = THEMES[THEME]
FRAME = os.environ.get("FRAME", "editorial")   # "corners" = account-2 look: four corner marks, no side stamp
DUR = 51.6
words = [w for s in json.load(open(f"{S}/vo2/cut.json"))["segments"] for w in s["words"]]
shots = json.load(open(os.environ.get("SHOTS", f"{S}/edit/shots_v2.json")))

# ---- clean words -------------------------------------------------------------
FIX = {"duduk": "wuduk"}
ws = []
for w in words:
    t = w["w"].strip()
    if t.lower().strip(".,?!") == "wait":      # artefact of "lightweight"
        continue
    if t.startswith("-") and ws:                 # post -solat, All -white, Rose -scented
        ws[-1]["w"] += t; ws[-1]["e"] = w["e"]; continue
    if t.startswith(".") and ws:                 # RM89 .90
        ws[-1]["w"] += t; ws[-1]["e"] = w["e"]; continue
    core = t.strip(".,?!").lower()
    if core in FIX: t = t.lower().replace(core, FIX[core])
    ws.append({"w": t, "s": w["s"], "e": w["e"]})

# ---- editorial graphics: words they show are not repeated in the subtitles ------
CARDS = [
    dict(id="g1", t0=0.00, t1=2.00, skip=(0.0, 1.95), pos="top",
         html='<span class="kick">SERUM MIST FOR THAT</span><span class="big hook">POST&#8209;SOLAT<br><em>GLOW?</em></span>'),
    dict(id="g2", t0=7.70, t1=9.60, skip=(7.68, 9.50), pos="top",
         html='<span class="big wide">ELENOUR</span><span class="rule"></span><span class="kick">PRODUCT LAUNCH</span>'),
    dict(id="g3", t0=15.30, t1=17.40, skip=(15.32, 16.08), pos="mid",
         html='<span class="num">19</span><span class="kick">YEARS</span>'),
    dict(id="g4", t0=21.67, t1=22.87, skip=(21.70, 22.76), pos="top",
         html='<span class="kick">BY ELENOUR</span><span class="big">GLOW<br><em>SERUM MIST</em></span>'),
    dict(id="g5", t0=43.24, t1=45.97, skip=(43.28, 45.96), pos="top",
         html='<span class="big"><em>RM89.90</em></span><span class="rule"></span><span class="kick">MADE IN MALAYSIA</span>'),
    dict(id="g6", t0=48.55, t1=49.76, skip=(48.57, 49.71), pos="low",
         html='<span class="bubble"><svg viewBox="0 0 48 44"><path d="M6 4h36a4 4 0 0 1 4 4v20a4 4 0 0 1-4 4H20l-10 9v-9H6a4 4 0 0 1-4-4V8a4 4 0 0 1 4-4z"/></svg></span><span class="big sm">TELL ME IN<br><em>THE COMMENTS</em></span>'),
]
def covered(w):
    m = (w["s"] + w["e"]) / 2
    return any(c["skip"][0] <= m <= c["skip"][1] for c in CARDS)

KEY0 = {"today.", "all-white", "soft", "pink", "pretty.", "founder", "13", "new", "baby.", "rose-scented.",
       "lightweight.", "wuduk", "spritzes", "fresh", "dewy.", "trust", "me.", "flower", "arranging", "workshop.",
       "partner", "husband", "ernie.", "cute", "cringe?", "handbag?", "honestly,", "beauty"}

KEYS = {"today", "all-white", "soft", "pink", "pretty", "founder", "13", "new", "baby", "rose-scented", "lightweight", "wuduk", "spritzes", "fresh", "dewy", "bestie", "flower", "arranging", "workshop", "partner", "husband", "ernie", "cute", "cringe", "handbag", "industry"}
# ---- subtitle chunks: hand-phrased, 1-4 whole words, never across a sentence
PHRASES = """HONESTLY, | I DIDN'T KNOW | I NEEDED THIS | UNTIL TODAY. | SO, TODAY | I GOT INVITED TO |
ALL-WHITE | DRESS CODE. | SOFT PINK. | EVERYTHING | SO PRETTY. | FUN FACT. | THE FOUNDER DAH |
IN THIS INDUSTRY TAU. | SINCE SHE WAS | 13 LAGI. | SO, DIORANG ADA | KELUARKAN DIA | NEW BABY |
ROSE-SCENTED. | SUPER LIGHTWEIGHT. | LEPAS WUDUK JE. | A FEW SPRITZES | ON YOUR SKIN. | AKAN TERUS NAMPAK |
FRESH AND DEWY. | TRUST ME, BESTIE. | THEN WE HAD | A FLOWER ARRANGING | WORKSHOP. | LEPAS TU KENA | BAGI THE FLOWER |
TO THE PARTNER | YANG ADA | DENGAN KITA LAH | DEKAT EVENT TU. | TAPI I TAK BAWA | MY HUSBAND. | SO I SWITCHED |
MY FLOWER | WITH ERNIE. | CUTE OR CRINGE? | YOU DECIDE. | WOULD YOU KEEP | A SERUM MIST | IN YOUR HANDBAG? | BYE!"""
norm = lambda t: re.sub(r"[^a-z0-9'-]", "", t.lower().replace("\u2019", "'"))
avail = [w for w in ws if not covered(w)]
chunks, k = [], 0
for ph in [p.strip() for p in PHRASES.split("|")]:
    toks = ph.split(); grp = []
    for t in toks:
        w = avail[k]; k += 1
        if norm(w["w"]) != norm(t): print("  subst:", w["w"], "->", t, file=sys.stderr)
        grp.append(dict(w, w=t))
    chunks.append(grp)
assert k == len(avail), avail[k:]
caps = []
for i, c in enumerate(chunks):
    s = c[0]["s"]
    nxt = chunks[i + 1][0]["s"] if i + 1 < len(chunks) else DUR
    e = min(c[-1]["e"] + 0.30, nxt)
    # do not let a subtitle sit under a card that starts right after it
    for cd in CARDS:
        if s < cd["t0"] < e: e = cd["t0"]
    def fmt(x):
        t = html.escape(x["w"].upper())
        return f"<em>{t}</em>" if x["w"].lower().strip(".,?!") in KEYS else t
    caps.append(dict(s=round(s, 3), e=round(e, 3), html=" ".join(fmt(x) for x in c)))

# ---- SFX (subtle; the voice stays on top) -----------------------------------------
SFX = [("n_whoosh", c["t0"], 0.32) for c in CARDS] + [
    ("n_shimmer", 1.5, 0.16), ("n_shimmer", 12.27, 0.16), ("n_shimmer", 28.6, 0.16),
    ("n_tick", 3.09, 0.18), ("n_tick", 15.34, 0.14), ("n_pop", 41.26, 0.20), ("n_pop", 42.02, 0.18),
]
for i in (2, 7, 15, 22):  # soft whoosh on a few hard cuts between scenes
    SFX.append(("n_whoosh", shots[i]["t0"] - 0.12, 0.18))

import wave
SL = {n: round(wave.open(f"{P}/assets/sfx/{n}.wav").getnframes() / 48000, 3) for n in ("n_whoosh", "n_shimmer", "n_tick", "n_pop", "n_thump")}
sfx_html = "\n".join(
    f'    <audio id="sfx{i}" src="assets/sfx/{n}.wav" data-start="{max(0, t):.2f}" data-duration="{SL[n]}" data-volume="{v}"></audio>'
    for i, (n, t, v) in enumerate(sorted(SFX, key=lambda x: x[1])))
cap_html = "\n".join(
    f'      <div class="cap clip" id="c{i}" data-start="{c["s"]}" data-duration="{round(c["e"] - c["s"], 3)}"><span>{c["html"]}</span></div>'
    for i, c in enumerate(caps))
card_html = "\n".join(
    f'      <div class="card {c["pos"]} clip" id="{c["id"]}" data-start="{c["t0"]}" data-duration="{round(c["t1"] - c["t0"], 3)}"><div class="in">{c["html"]}</div></div>'
    for c in CARDS)

zoom_js = json.dumps([dict(t0=s["t0"], t1=s["t1"], z=s["zoom"], ox=s["ox"], oy=s["oy"], p=s.get("punch")) for s in shots])
cap_js = json.dumps([f"#c{i}" for i in range(len(caps))])
card_js = json.dumps([dict(id=c["id"], t0=c["t0"], t1=c["t1"]) for c in CARDS])

if FRAME == "corners":
    FRAME_HTML = """      <div id="frame"><i class="corner" id="kTL"></i><i class="corner" id="kTR"></i><i class="corner" id="kBL"></i><i class="corner" id="kBR"></i></div>"""
    FRAME_JS = """      tl.from(".corner", { opacity: 0, scale: 0.4, duration: 0.55, ease: "power3.out", stagger: 0.07 }, 0.05);"""
    TH["css"] += (" .corner{position:absolute;width:120px;height:120px;border:0 solid rgba(255,248,240,.96);filter:drop-shadow(0 0 4px rgba(74,42,30,.35));}"
                  " #kTL{left:44px;top:44px;border-top-width:5px;border-left-width:5px;transform-origin:0 0;}"
                  " #kTR{right:44px;top:44px;border-top-width:5px;border-right-width:5px;transform-origin:100% 0;}"
                  " #kBL{left:44px;bottom:44px;border-bottom-width:5px;border-left-width:5px;transform-origin:0 100%;}"
                  " #kBR{right:44px;bottom:44px;border-bottom-width:5px;border-right-width:5px;transform-origin:100% 100%;}")
else:
    FRAME_HTML = """      <div id="frame"><i class="ln" id="fT"></i><i class="ln" id="fB"></i><i class="ln" id="fR"></i><i class="ln" id="fL1"></i><i class="ln" id="fL2"></i>
        <div id="stamp"><b>ELENOUR</b>  ·  LAUNCH DAY  ·  06.12.26</div></div>"""
    FRAME_JS = """      tl.from(["#fT", "#fB"], { scaleX: 0, transformOrigin: "50% 50%", duration: 0.6, ease: "power3.out" }, 0.05);
      tl.from(["#fR", "#fL1", "#fL2"], { scaleY: 0, transformOrigin: "50% 0%", duration: 0.6, ease: "power3.out" }, 0.15);
      tl.from("#stamp", { opacity: 0, duration: 0.5 }, 0.5);"""

doc = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      /* Elenour Glow Serum Mist launch recap. Style chosen by Ninie:
         font Montserrat Black, colour Rose Berry (white / #6b1d3a outline / #ff9fbc keywords),
         motion = editorial frame, ALL CAPS outline-only subtitles, no boxes. */
      @font-face {{ font-family: "Montserrat"; src: url("assets/fonts/montserrat-latin.woff2") format("woff2"); font-weight: 100 900; }}
{('      @font-face { font-family: "' + TH["fam"] + '"; src: url("assets/fonts/' + TH["font"] + '") format("woff2"); font-weight: ' + TH["w"] + '; }') if "font" in TH else ""}
      :root {{ --ink: #ffffff; --berry: #6b1d3a; --blush: #ff9fbc; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #f6eef0; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: "Montserrat", sans-serif; }}
      #vwrap, #punch {{ position: absolute; inset: 0; will-change: transform; }}
      #vwrap video {{ width: 1080px; height: 1920px; object-fit: cover; display: block; }}
      /* soft vignette so white text reads on white venue */
      #shade {{ position: absolute; inset: 0; pointer-events: none;
        background: linear-gradient(180deg, rgba(60,10,30,.14) 0%, rgba(60,10,30,0) 18%, rgba(60,10,30,0) 70%, rgba(60,10,30,.14) 100%); }}
      /* editorial frame */
      .ln {{ position: absolute; background: rgba(255,255,255,.92); box-shadow: 0 0 6px rgba(60,10,30,.25); }}
      #fT {{ left: 40px; right: 40px; top: 40px; height: 3px; }}
      #fB {{ left: 40px; right: 40px; bottom: 40px; height: 3px; }}
      #fR {{ top: 40px; bottom: 40px; right: 40px; width: 3px; }}
      #fL1 {{ left: 40px; top: 40px; height: 640px; width: 3px; }}
      #fL2 {{ left: 40px; bottom: 40px; height: 640px; width: 3px; }}
      #stamp {{ position: absolute; left: 41px; top: 960px; transform: translate(-50%, -50%) rotate(-90deg);
        white-space: nowrap; color: #fff; font-weight: 800; font-size: 28px; letter-spacing: .3em;
        -webkit-text-stroke: 6px var(--berry); paint-order: stroke fill; }}
      #stamp b {{ font-weight: 900; }}
      /* subtitles: safe zone x 70-930, centred at y 1290 (TikTok/IG UI clear) */
      .cap {{ position: absolute; left: 110px; width: 780px; top: 1250px; height: 160px; display: flex; align-items: flex-start; justify-content: center; text-align: center; }}
      .cap span {{ display: inline-block; font-weight: 900; font-size: 58px; line-height: 1.08; color: var(--ink);
        -webkit-text-stroke: 10px var(--berry); paint-order: stroke fill; letter-spacing: 0; text-wrap: balance; }}
      .cap em, .card em {{ font-style: normal; color: var(--blush); }}
      /* editorial cards */
      .card {{ position: absolute; left: 90px; width: 820px; display: flex; justify-content: center; text-align: center; color: #fff; }}
      .card.top {{ top: 250px; }}
      .card.mid {{ top: 760px; left: 110px; width: 420px; justify-content: flex-start; text-align: left; }}
      .card.low {{ top: 1120px; }}
      .card .in {{ display: flex; flex-direction: column; align-items: center; gap: 10px; }}
      .card.mid .in {{ align-items: flex-start; gap: 0; }}
      .card .kick {{ font-weight: 800; font-size: 28px; letter-spacing: .3em; -webkit-text-stroke: 7px var(--berry); paint-order: stroke fill; }}
      .card .big {{ font-weight: 900; font-size: 88px; line-height: 1; letter-spacing: -.005em;
        -webkit-text-stroke: 11px var(--berry); paint-order: stroke fill; }}
      .card .big.sm {{ font-size: 68px; }}
      .card .big.hook {{ font-size: 84px; white-space: nowrap; }}
      .card .big.wide {{ letter-spacing: .16em; font-size: 80px; margin-right: -.16em; }}
      .card .num {{ font-weight: 900; font-size: 210px; line-height: .86; color: var(--blush);
        -webkit-text-stroke: 13px var(--berry); paint-order: stroke fill; }}
      .card.mid .kick {{ margin-left: 8px; font-size: 34px; }}
      .card .rule {{ display: block; width: 220px; height: 4px; background: #fff; box-shadow: 0 2px 8px rgba(60,10,30,.4); }}
      .card .bubble svg {{ width: 72px; height: 66px; fill: #fff; stroke: var(--berry); stroke-width: 3; paint-order: stroke fill; }}
      {("#root { font-family: '" + TH["fam"] + "', sans-serif; } ") if "fam" in TH else ""}{TH["css"]}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
      <div id="vwrap"><div id="punch">
        <video id="broll" class="clip" src="assets/broll.mp4" data-start="0" data-duration="{DUR}" muted playsinline></video>
      </div></div>
{FRAME_HTML}
{card_html}
{cap_html}
    </div>
    <audio id="vo" src="assets/vo_master.wav" data-start="0" data-duration="50.97" data-volume="1"></audio>
{sfx_html}
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      // footage zooms: slow push per shot, plus a punch-in cut on long shots (origin kept on the face)
      for (const s of {zoom_js}) {{
        const o = s.ox + "% " + s.oy + "%";
        tl.set("#vwrap", {{ scale: s.z[0], transformOrigin: o }}, s.t0);
        tl.to("#vwrap", {{ scale: s.z[1], ease: "none", duration: s.t1 - s.t0 }}, s.t0);
        if (s.p) {{
          tl.set("#punch", {{ scale: 1.14, transformOrigin: o }}, s.p);
          tl.set("#punch", {{ scale: 1 }}, s.t1);
        }}
      }}
      // editorial frame draws on at the start
{FRAME_JS}
      // cards: wipe up in, fade out
      for (const c of {card_js}) {{
        const el = "#" + c.id + " .in";
        tl.fromTo(el, {{ opacity: 0, y: 40, clipPath: "inset(0 0 100% 0)" }}, {{ opacity: 1, y: 0, clipPath: "inset(0 0 0% 0)", duration: 0.32, ease: "power3.out" }}, c.t0);
        if (c.t1 < {DUR} - 0.1) tl.to(el, {{ opacity: 0, y: -16, duration: 0.18, ease: "power2.in" }}, c.t1 - 0.18);
      }}
      // subtitles: quick pop in
      for (const id of {cap_js}) {{
        const el = document.querySelector(id);
        tl.fromTo(id + " span", {{ scale: 0.86, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.12, ease: "back.out(2)" }}, parseFloat(el.dataset.start));
      }}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
open(f"{P}/index.html", "w").write(doc)
json.dump(caps, open(f"{P}/captions.json", "w"), ensure_ascii=False, indent=1)
print(len(caps), "captions;", len(SFX), "sfx")
for c in caps: print(f"{c['s']:6.2f}-{c['e']:6.2f}  {re.sub('<[^>]+>', '', c['html'])}")
