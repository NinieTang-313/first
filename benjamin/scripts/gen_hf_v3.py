"""v3: minimal text, Benjamin (the MC with the mic) and his little brother Ayden.
v2 notes: Only spoken words are captioned (Benjamin's "Hi mommy / Hi daddy", the MC's
"K-walk" line) plus one small "Benjamin ♡" on the closing freeze frame. No notes, stamps or doodles.
Usage: python3 gen_hf_v2.py <scratch>  -> <scratch>/hf/index.html   (reads <scratch>/edit/timeline.json)"""
import json, sys
S = sys.argv[1]
P = f"{S}/hf"
tl = json.load(open(f"{S}/edit/timeline.json"))
T = {s["id"]: s for s in tl}
DUR = round(tl[-1]["t1"], 3)
def at(shot, src):
    s = T[shot]; return round(s["t0"] + (src - s["in"]), 3)

# spoken captions, 1-4 words, held on screen until the next line
def au(shot, src):  # output time of a moment in the shot's sound (which may come from "ain")
    s = T[shot]; return round(s["t0"] + (src - s.get("ain", s["in"])), 3)
CAPS = [("Hi mommy!", at("a1", 1.34), at("a1", 2.40)),
        ("Hi daddy!", at("a1", 2.40), at("a2", 3.75)),
        ("Okay, bye!", at("a3", 4.95), at("a3", 5.60)),
        ("Dia nak buat", at("a4", 6.45), at("a4", 7.35)),
        ("K-walk lagi!", at("a4", 7.35), T["a4"]["t1"]),
        ("Okay, kita akan", at("b1", 0.0), at("b1", 1.78)),
        ("ke sesi", at("b1", 1.78), at("b2", 3.28)),
        ("yang berikutnya.", at("b2", 3.28), T["b2"]["t1"]),
        ("Okay, kita", au("pod", 19.38), au("pod", 20.46)),
        ("teruskan sesi.", au("pod", 20.46), T["pod"]["t1"])]
SHUTTERS = [at("grad1", 4.1), at("grad3", 27.3), at("grad4", 30.7), at("group", 37.6)]
END = T["end"]["t0"]
CHAPTER = [T["grad1"]["t0"]]   # soft warm dip between the concert and the graduation

css = """
@font-face { font-family: "Hand"; src: url("assets/fonts/caveat-latin-700-normal.woff2") format("woff2"); font-weight: 700; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: #000; }
#root { position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: "Hand", cursive; font-weight: 700; }
#vwrap, #punch { position: absolute; inset: 0; will-change: transform; }
#vwrap video { width: 1080px; height: 1920px; object-fit: cover; display: block; }
#vig { position: absolute; inset: 0; pointer-events: none;
  background: radial-gradient(ellipse 90% 75% at 50% 48%, rgba(0,0,0,0) 62%, rgba(20,10,0,.30) 100%); }
#dip { position: absolute; inset: 0; background: #fff4e2; opacity: 0; pointer-events: none; }
#endimg { position: absolute; inset: 0; will-change: transform; }
#endimg img { width: 1080px; height: 1920px; object-fit: cover; display: block; }
/* captions: plain white handwriting with a soft shadow, inside the TikTok/IG/Shorts safe area */
.cap { position: absolute; left: 130px; width: 650px; top: 1080px; height: 150px; display: flex; justify-content: center; align-items: flex-start; text-align: center; }
.cap span { display: inline-block; font-size: 104px; line-height: 1; color: #fff; white-space: nowrap;
  -webkit-text-stroke: 7px rgba(40,22,10,.85); paint-order: stroke fill; text-shadow: 0 4px 14px rgba(0,0,0,.5); }
#c3, #c4 { justify-content: flex-start; } #c8, #c9 { top: 870px; }
#name { position: absolute; left: 130px; width: 650px; top: 1110px; display: flex; justify-content: flex-start; }
#name span { font-size: 84px; line-height: 1; color: #fff; -webkit-text-stroke: 7px rgba(40,22,10,.85); paint-order: stroke fill; text-shadow: 0 4px 14px rgba(0,0,0,.5); }
#name b { font-weight: 700; color: #ff9c86; }
"""
h = ['<div id="vwrap"><div id="punch"><video id="broll" class="clip" src="assets/broll.mp4" data-start="0" '
     f'data-duration="{DUR}" muted playsinline></video></div></div>',
     f'<div id="endimg" class="clip" data-start="{END}" data-duration="{round(DUR - END, 3)}"><img src="assets/freeze.png"></div>',
     '<div id="vig"></div>', f'<div id="dip" class="clip" data-start="0" data-duration="{DUR}"></div>']
for i, (txt, t0, t1) in enumerate(CAPS):
    h.append(f'<div class="cap clip" id="c{i}" data-start="{t0}" data-duration="{round(t1 - t0, 3)}"><span>{txt}</span></div>')
h.append(f'<div id="name" class="clip" data-start="{round(END + 0.9, 3)}" data-duration="{round(DUR - END - 0.9, 3)}"><span>Benjamin &amp; Ayden <b>&#9825;</b></span></div>')

SFX = [("n_pop", c[1], .14) for c in CAPS[:3]]
SFX += [("shutter", t, .28) for t in SHUTTERS]
SFX += [("n_whoosh", c - .2, .14) for c in CHAPTER]
SFX += [("shutter", END, .32), ("n_shimmer", END + 0.85, .12)]
SFXDUR = {"n_pop": .11, "shutter": .22, "n_whoosh": .45, "n_shimmer": .96}
h.append(f'<audio id="bed" src="assets/bed.wav" data-start="0" data-duration="{DUR}" data-volume="1"></audio>')
for i, (f, t, v) in enumerate(SFX):
    h.append(f'<audio id="sfx{i}" src="assets/sfx/{f}.wav" data-start="{max(0, round(t, 3))}" data-duration="{SFXDUR[f]}" data-volume="{v}"></audio>')

moves = []
for s in tl:
    if s["id"] == "end": continue
    m = dict(t0=s["t0"], t1=s["t1"], z=[1.0, 1.05], p=at(s["id"], s["punch"]) if s.get("punch") else None)
    moves.append(m)
js = f"""
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
tl.set("#dip", {{ opacity: 0 }}, 0);
for (const s of {json.dumps(moves)}) {{
  tl.set("#vwrap", {{ scale: s.z[0], transformOrigin: "50% 45%" }}, s.t0);
  tl.to("#vwrap", {{ scale: s.z[1], ease: "none", duration: s.t1 - s.t0 }}, s.t0);
  if (s.p) {{ tl.set("#punch", {{ scale: 1.15, transformOrigin: "50% 45%" }}, s.p); tl.set("#punch", {{ scale: 1 }}, s.t1); }}
}}
for (const el of document.querySelectorAll(".cap")) {{
  const t = parseFloat(el.dataset.start);
  tl.fromTo(el.querySelector("span"), {{ y: 18, opacity: 0, scale: 0.92 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.15, ease: "back.out(2)" }}, t);
}}
for (const c of {json.dumps(CHAPTER)}) {{
  tl.fromTo("#dip", {{ opacity: 0 }}, {{ opacity: 0.85, duration: 0.18, ease: "power1.in", immediateRender: false }}, c - 0.18);
  tl.to("#dip", {{ opacity: 0, duration: 0.35, ease: "power1.out" }}, c);
}}
// closing freeze frame: camera flash, slow push, name fades in, gentle fade at the very end
const E = {END};
tl.fromTo("#dip", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.6, ease: "power2.out", immediateRender: false }}, E);
tl.fromTo("#endimg", {{ scale: 1.0, transformOrigin: "50% 40%" }}, {{ scale: 1.08, duration: {round(DUR - END, 2)}, ease: "none" }}, E);
tl.fromTo("#name span", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.6, ease: "power2.out" }}, E + 0.9);
tl.to("#dip", {{ opacity: 0.9, duration: 0.9, ease: "power1.in" }}, {DUR} - 0.9);
window.__timelines["main"] = tl;
tl.seek(0);
"""
doc = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>{css}</style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
      {chr(10).join('      ' + x for x in h).strip()}
    </div>
    <script>{js}</script>
  </body>
</html>
"""
open(f"{P}/index.html", "w").write(doc)
json.dump(dict(captions=CAPS, sfx=SFX, duration=DUR), open(f"{P}/captions.json", "w"), indent=1, ensure_ascii=False)
print("ok", DUR, len(SFX), "sfx")
