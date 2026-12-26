"""v5 = v4 + Ayden: after Benjamin's bow, his little brother Ayden (red vest, c06) on stage, then a closing
card with both photos and "Benjamin & Ayden".
v4: Benjamin (black blazer) telling the Ruby Bridges story on stage, from VID_20261216_162348 (c07).
Hook = his "Hi mommy, daddy!" from the stage. Design: storybook look, different from v1-v3 and Elenour:
Nunito 900 captions (spoken words only), one Fraunces-italic name tag when he says his name (the words
"Benjamin Malik ..." are not repeated in the caption), cream page-wipes between parts, and a closing freeze frame.
Usage: python3 gen_hf_v4.py <scratch>  -> <scratch>/hf/index.html   (reads <scratch>/edit/timeline.json)"""
import json, sys
S = sys.argv[1]
P = f"{S}/hf"
tl = json.load(open(f"{S}/edit/timeline.json"))
T = {s["id"]: s for s in tl}
DUR = round(tl[-1]["t1"], 3)
def at(shot, src):
    s = T[shot]; return round(s["t0"] + (src - s["in"]), 3)
def end(shot): return round(T[shot]["t1"], 3)

# (text, shot, source start) - each caption holds until the next one starts or its shot ends
RAW = [("Hi mommy, daddy!", "hi", 72.68), ("Hi mommy, daddy!", "hi", 74.22),
       ("Assalamualaikum", "i1", 20.46), ("to our parents", "i1", 21.70), ("and friends.", "i1", 22.80),
       ("My name is", "i2", 23.58), ("I'm six years old.", "i2", 26.54),
       ("Today I'm going to", "i3", 28.12), ("tell you the story", "i3", 29.66),
       ("of the girl who", "i3", 30.64), ("changed history.", "i3", 31.60),
       ("Based on", "i4", 32.78), ("the true story", "i4", 33.82), ("of Ruby Bridges, USA.", "i4", 34.84),
       ("In 1960, there was", "st", 37.56), ("a little six-year-old", "st", 39.82),
       ("black girl named", "st", 41.10), ("Ruby Bridges.", "st", 41.94),
       ("Despite all the hatred", "d1", 186.52), ("around her,", "d1", 188.00),
       ("Ruby never gave up", "d1", 189.02), ("going to school.", "d1", 190.30),
       ("She continued", "d2", 191.80), ("and eventually", "d2", 192.74), ("became a symbol", "d2", 193.66),
       ("of courage,", "d2", 194.88), ("equality and hope.", "d2", 195.92),
       ("A powerful lesson,", "mo", 296.38), ("sometimes", "mo", 297.90), ("even a little child", "mo", 298.60),
       ("can make", "mo", 300.10), ("a big difference", "mo", 300.60), ("in changing the world.", "mo", 301.82),
       ("Thank you all,", "bye", 304.58), ("bye-bye!", "bye", 305.74)]
NAME = (None, None)   # name tag: appears on "Benjamin" while "My name is" stays up, until "I'm six years old"
CAPS = []
for i, (txt, shot, src) in enumerate(RAW):
    t0 = at(shot, src)
    nxt = RAW[i + 1] if i + 1 < len(RAW) else None
    t1 = at(nxt[1], nxt[2]) if nxt and nxt[1] == shot else end(shot)
    assert len(txt.split()) <= 4, txt
    CAPS.append((txt, t0, t1))
NAME = (at("i2", 24.52), at("i2", 26.54))
END = T["end"]["t0"]
WIPES = [T["d1"]["t0"], T["mo"]["t0"], T["bow1"]["t0"], T["ayden"]["t0"]]   # cream page-turns where time jumps in the show

css = """
@font-face { font-family: "Round"; src: url("assets/fonts/nunito-latin-900-normal.woff2") format("woff2"); font-weight: 900; }
@font-face { font-family: "Story"; src: url("assets/fonts/fraunces-latin-600-italic.woff2") format("woff2"); font-weight: 600; font-style: italic; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: #000; }
#root { position: relative; width: 1080px; height: 1920px; overflow: hidden; }
#vwrap, #punch { position: absolute; inset: 0; will-change: transform; }
#vwrap video { width: 1080px; height: 1920px; object-fit: cover; display: block; }
#vig { position: absolute; inset: 0; pointer-events: none;
  background: radial-gradient(ellipse 95% 80% at 50% 45%, rgba(0,0,0,0) 60%, rgba(10,14,30,.32) 100%); }
#endimg { position: absolute; inset: 0; will-change: transform; }
#endimg img { width: 1080px; height: 1920px; object-fit: cover; display: block; }
#fade { position: absolute; inset: 0; background: #000; opacity: 0; pointer-events: none; }
#flash { position: absolute; inset: 0; background: #fff; opacity: 0; pointer-events: none; }
#wipe { position: absolute; left: -40px; top: 0; width: 1160px; height: 1920px; background: #f6efe1;
  pointer-events: none; box-shadow: 18px 0 40px rgba(0,0,0,.25); }
/* captions: rounded heavy sans, white with a navy outline; inside the TikTok/IG/Shorts safe area */
.cap { position: absolute; left: 135px; width: 635px; top: 1075px; height: 170px; display: flex; justify-content: center; align-items: flex-start; text-align: center; }
.cap span { display: inline-block; font-family: "Round"; font-weight: 900; font-size: 70px; line-height: 1.05; color: #fff; white-space: normal; text-wrap: balance; max-width: 635px;
  -webkit-text-stroke: 10px #14213d; paint-order: stroke fill; text-shadow: 0 5px 0 rgba(20,33,61,.55); letter-spacing: -0.5px; }
.cap.hook { top: 1030px; }
.cap.hook span { font-size: 80px; color: #ffd84d; }
/* name tag: a little storybook label */
#tag { position: absolute; left: 150px; top: 890px; }
#tag .card { display: inline-block; background: #f6efe1; padding: 22px 38px 26px; border-radius: 6px; transform: rotate(-2deg);
  box-shadow: 0 10px 28px rgba(0,0,0,.35); border-left: 10px solid #c8312b; }
#tag .card span { font-family: "Story"; font-style: italic; font-weight: 600; font-size: 76px; line-height: 1; color: #14213d; white-space: nowrap; }
/* closing card: a storybook page with two photos */
#page { position: absolute; inset: 0; background: #f6efe1; }
.photo { position: absolute; width: 390px; height: 590px; background: #fff; padding: 16px 16px 16px; box-shadow: 0 14px 34px rgba(20,33,61,.28); }
.photo img { width: 100%; height: 100%; object-fit: cover; display: block; }
#pb { left: 128px; top: 360px; } #pb img { object-position: 50% 30%; }
#pa { left: 500px; top: 420px; } #pa img { object-position: 50% 45%; }
#endname { position: absolute; left: 135px; width: 635px; top: 1052px; display: flex; flex-direction: column; align-items: center; text-align: center; }
#endname span { font-family: "Story"; font-style: italic; font-weight: 600; font-size: 84px; line-height: 1.04; color: #14213d; white-space: nowrap; }
#endname b { font-weight: 600; color: #c8312b; }
"""
h = ['<div id="vwrap"><div id="punch"><video id="broll" class="clip" src="assets/broll.mp4" data-start="0" '
     f'data-duration="{DUR}" muted playsinline></video></div></div>',
     f'<div id="page" class="clip" data-start="{END}" data-duration="{round(DUR - END, 3)}"></div>',
     f'<div id="pb" class="photo clip" data-start="{END}" data-duration="{round(DUR - END, 3)}"><img src="assets/still_ben.png"></div>',
     f'<div id="pa" class="photo clip" data-start="{END}" data-duration="{round(DUR - END, 3)}"><img src="assets/still_ayden.png"></div>',
     '<div id="vig"></div>',
     f'<div id="flash" class="clip" data-start="0" data-duration="{DUR}"></div>',
     f'<div id="wipe" class="clip" data-start="0" data-duration="{DUR}"></div>']
TAIL = [f'<div id="fade" class="clip" data-start="0" data-duration="{DUR}"></div>']
for i, (txt, t0, t1) in enumerate(CAPS):
    cls = "cap hook" if i < 2 else "cap"
    h.append(f'<div class="{cls} clip" id="c{i}" data-start="{t0}" data-duration="{round(t1 - t0, 3)}"><span>{txt}</span></div>')
h.append(f'<div id="tag" class="clip" data-start="{NAME[0]}" data-duration="{round(NAME[1] - NAME[0], 3)}"><div class="card"><span>Benjamin Malik</span></div></div>')
h.append(f'<div id="endname" class="clip" data-start="{round(END + 0.75, 3)}" data-duration="{round(DUR - END - 0.75, 3)}"><span>Benjamin</span><span>&amp; Ayden <b>&#9825;</b></span></div>')

SFX = [("n_pop", CAPS[0][1], .16), ("n_pop", CAPS[1][1], .16), ("paper", NAME[0], .22)]
SFX += [("n_whoosh", w - .15, .13) for w in WIPES]
SFX += [("shutter", END + 0.05, .28), ("shutter", END + 0.4, .24), ("n_shimmer", END + 0.75, .12)]
SFXDUR = {"n_pop": .11, "shutter": .22, "n_whoosh": .45, "n_shimmer": .96, "paper": .35}
h += TAIL
h.append(f'<audio id="bed" src="assets/bed.wav" data-start="0" data-duration="{DUR}" data-volume="1"></audio>')
for i, (f, t, v) in enumerate(SFX):
    h.append(f'<audio id="sfx{i}" src="assets/sfx/{f}.wav" data-start="{max(0, round(t, 3))}" data-duration="{SFXDUR[f]}" data-volume="{v}"></audio>')

moves = [dict(t0=s["t0"], t1=s["t1"], p=at(s["id"], s["punch"]) if s.get("punch") else None) for s in tl if s["id"] != "end"]
js = f"""
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
tl.set("#flash", {{ opacity: 0 }}, 0);
tl.set("#wipe", {{ x: -1200 }}, 0);
// slow drift on every shot, and a punch-in roughly half way through the longer ones
for (const s of {json.dumps(moves)}) {{
  tl.set("#vwrap", {{ scale: 1.0, transformOrigin: "50% 40%" }}, s.t0);
  tl.to("#vwrap", {{ scale: 1.05, ease: "none", duration: s.t1 - s.t0 }}, s.t0);
  if (s.p) {{ tl.set("#punch", {{ scale: 1.14, transformOrigin: "50% 38%" }}, s.p); tl.set("#punch", {{ scale: 1 }}, s.t1); }}
}}
for (const el of document.querySelectorAll(".cap")) {{
  const t = parseFloat(el.dataset.start), hook = el.classList.contains("hook");
  tl.fromTo(el.querySelector("span"), {{ y: hook ? 30 : 14, opacity: 0, scale: hook ? 0.7 : 0.94 }},
    {{ y: 0, opacity: 1, scale: 1, duration: hook ? 0.22 : 0.14, ease: hook ? "back.out(2.6)" : "power2.out", immediateRender: false }}, t);
  tl.set(el.querySelector("span"), {{ opacity: 0 }}, 0);
}}
// name tag slides in like a label being placed
tl.fromTo("#tag .card", {{ x: -90, opacity: 0, rotation: -7 }}, {{ x: 0, opacity: 1, rotation: -2, duration: 0.4, ease: "back.out(1.8)", immediateRender: false }}, {NAME[0]});
tl.set("#tag .card", {{ opacity: 0 }}, 0);
// cream page-turn across each time jump: covers the cut, then leaves to the right
for (const w of {json.dumps(WIPES)}) {{
  tl.fromTo("#wipe", {{ x: -1200 }}, {{ x: 0, duration: 0.22, ease: "power2.in", immediateRender: false }}, w - 0.22);
  tl.fromTo("#wipe", {{ x: 0 }}, {{ x: 1200, duration: 0.3, ease: "power2.out", immediateRender: false }}, w);
  tl.set("#wipe", {{ x: -1200 }}, w + 0.31);
}}
// closing freeze: camera flash, slow push, name fades in, gentle fade to the end
const E = {END};
// closing card: the two photos are dropped onto the page one after the other, then the names
tl.fromTo("#pb", {{ y: -80, opacity: 0, rotation: -12, scale: 1.08 }}, {{ y: 0, opacity: 1, rotation: -5, scale: 1, duration: 0.35, ease: "back.out(1.6)", immediateRender: false }}, E + 0.05);
tl.fromTo("#pa", {{ y: -80, opacity: 0, rotation: 12, scale: 1.08 }}, {{ y: 0, opacity: 1, rotation: 4, scale: 1, duration: 0.35, ease: "back.out(1.6)", immediateRender: false }}, E + 0.4);
tl.set(["#pb", "#pa"], {{ opacity: 0 }}, 0);
tl.fromTo(["#pb", "#pa"], {{ scale: 1 }}, {{ scale: 1.03, duration: {round(DUR - END - 0.8, 2)}, ease: "none", immediateRender: false }}, E + 0.8);
tl.fromTo("#endname span", {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.5, stagger: 0.15, ease: "power2.out", immediateRender: false }}, E + 0.75);
tl.set("#endname span", {{ opacity: 0 }}, 0);
tl.set("#fade", {{ opacity: 0 }}, 0);
tl.to("#fade", {{ opacity: 1, duration: 0.6, ease: "power1.in" }}, {DUR} - 0.6);
window.__timelines["main"] = tl;
tl.seek(0);
"""
doc = f"""<!doctype html>
<html lang="en" data-resolution="portrait">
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
json.dump(dict(captions=CAPS, name_tag=NAME, sfx=SFX, duration=DUR), open(f"{P}/captions.json", "w"), indent=1, ensure_ascii=False)
print("ok", DUR, len(CAPS), "captions", len(SFX), "sfx")
