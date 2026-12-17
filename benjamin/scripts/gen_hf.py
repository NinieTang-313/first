"""Generate the HyperFrames composition for Benjamin's family video.
Look: home-video diary. Camcorder PLAY/date stamp (VT323), handwritten notes on washi tape and
speech bubbles (Caveat Brush), hand-drawn doodles that draw themselves on, polaroid end card.
Usage: python3 gen_hf.py <scratch>   -> <scratch>/hf/index.html  (reads <scratch>/edit/timeline.json)"""
import json, sys, os, html
S = sys.argv[1]
P = f"{S}/hf"
tl = json.load(open(f"{S}/edit/timeline.json"))
T = {s["id"]: s for s in tl}
DUR = round(tl[-1]["t1"], 3)
def at(shot, src):  # source time in a shot -> output time
    s = T[shot]; return round(s["t0"] + (src - s["in"]), 3)

# ---- hook: Benjamin calling from the stage (speech bubbles = his words, so no caption repeats them)
BUBBLES = [("b1", "Hi mommy!", at("hook1", 1.45), at("hook1", 2.35)),
           ("b2", "Hi daddy!", at("hook1", 2.40), at("hook2", 3.45)),
           ("b3", "Hi mommy!", at("hook2", 4.15), at("hook2", 5.05)),
           ("b4", "Hi daddy!", at("hook2", 5.10), at("hook3", 5.95))]
# ---- spoken captions (1-4 words). MC on the mic as he walks off.
CAPS = [("Dia nak buat", at("hook3", 6.30), at("hook3", 7.40)),
        ("<em>K-walk</em> lagi!", at("hook3", 7.40), T["hook3"]["t1"] + 0.35)]
# ---- handwritten notes (the family's own words). pos: tl/tr = top-left/right
NOTES = [("n1", "concert day", "tl", T["hug1"]["t0"] + 0.15, T["hug1"]["t1"] - 0.1, "sun"),
         ("n2", "best hug ever", "br", T["hug2"]["t0"] + 0.15, T["hug2"]["t1"] - 0.1, "heart"),
         ("n3", "mommy mode: on", "tl", T["film"]["t0"] + 0.15, T["film"]["t1"] - 0.1, "rec"),
         ("n4", "graduation day", "bl", T["grad1"]["t0"] + 0.15, T["grad1"]["t1"] + 0.9, "cap"),
         ("n5", "daddy on duty", "bl", T["grad3"]["t0"] + 0.15, T["grad4"]["t0"] + 1.0, "cam")]
SPARKS = [T["grad2"]["t0"] + 2.0, T["group"]["t0"] + 2.1]   # doodle stars on the happy beats
SHUTTERS = [at("grad1", 4.1), at("grad3", 27.3), at("grad4", 30.7), at("group", 38.5)]
END = T["end"]["t0"]

DOODLE = {
 "sun": '<svg viewBox="0 0 80 80"><circle cx="40" cy="40" r="14"/><path d="M40 8v12M40 60v12M8 40h12M60 40h12M17 17l8 8M55 55l8 8M63 17l-8 8M25 55l-8 8"/></svg>',
 "heart": '<svg viewBox="0 0 80 72"><path d="M40 66C18 50 6 38 6 23 6 12 15 5 25 5c7 0 12 4 15 10 3-6 8-10 15-10 10 0 19 7 19 18 0 15-12 27-34 43z"/></svg>',
 "rec": '<svg viewBox="0 0 80 60"><rect x="6" y="12" width="50" height="38" rx="7"/><path d="M56 26l18-10v30l-18-10z"/><circle cx="20" cy="24" r="4"/></svg>',
 "cap": '<svg viewBox="0 0 90 70"><path d="M45 8L5 26l40 18 40-18z"/><path d="M22 34v16c8 8 38 8 46 0V34"/><path d="M80 28v22"/><circle cx="80" cy="53" r="3"/></svg>',
 "cam": '<svg viewBox="0 0 84 64"><path d="M8 18h16l6-9h24l6 9h16v38H8z"/><circle cx="42" cy="36" r="12"/><circle cx="68" cy="27" r="2"/></svg>',
}
STAR = '<svg viewBox="0 0 60 60"><path d="M30 4l6 18 19 1-15 11 6 19-16-11-16 11 6-19L5 23l19-1z"/></svg>'

css = """
@font-face { font-family: "Brush"; src: url("assets/fonts/caveat-brush-latin-400-normal.woff2") format("woff2"); }
@font-face { font-family: "Hand"; src: url("assets/fonts/caveat-latin-700-normal.woff2") format("woff2"); font-weight: 700; }
@font-face { font-family: "VCR"; src: url("assets/fonts/vt323-latin-400-normal.woff2") format("woff2"); }
:root { --ink: #1f2a44; --paper: #fffaf0; --tape: rgba(255, 214, 92, .88); --tape2: rgba(255, 158, 128, .86); --tape3: rgba(140, 205, 235, .88); --vcr: #ffc76a; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: #000; }
#root { position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: "Brush", cursive; }
#vwrap, #punch { position: absolute; inset: 0; will-change: transform; }
#vwrap video { width: 1080px; height: 1920px; object-fit: cover; display: block; }
#vig { position: absolute; inset: 0; pointer-events: none;
  background: radial-gradient(ellipse 85% 70% at 50% 48%, rgba(0,0,0,0) 60%, rgba(25,12,0,.38) 100%),
              linear-gradient(180deg, rgba(20,10,0,.22) 0%, rgba(0,0,0,0) 16%); }
/* camcorder playback stamp, top-left inside TikTok/IG safe area */
#hud { position: absolute; right: 192px; top: 300px; text-align: right; padding: 10px 18px 12px; background: rgba(20,14,8,.55); border-radius: 10px; font-family: "VCR", monospace; color: #fff; line-height: .9;
  text-shadow: 0 0 6px rgba(255,180,70,.7), 2px 2px 0 rgba(0,0,0,.55); }
#hud .play { font-size: 50px; letter-spacing: .06em; }
#hud .play i { font-style: normal; display: inline-block; width: 0; height: 0; margin-left: 12px; vertical-align: 2px;
  border-left: 30px solid #fff; border-top: 18px solid transparent; border-bottom: 18px solid transparent; filter: drop-shadow(2px 2px 0 rgba(0,0,0,.5)); }
#hud .date { font-size: 40px; color: var(--vcr); letter-spacing: .08em; margin-top: 6px; }
/* speech bubbles from the stage */
.bub { position: absolute; left: 120px; width: 768px; top: 470px; display: flex; justify-content: center; }
.bub .in { position: relative; padding: 26px 58px 34px; }
.bub svg.shape { position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; }
.bub svg.shape path { fill: #fff; stroke: var(--ink); stroke-width: 6; stroke-linejoin: round; }
.bub span { position: relative; display: block; font-size: 100px; line-height: 1; color: var(--ink); white-space: nowrap; }
.bub.r .in { transform: rotate(3deg) translateX(40px); } .bub.l .in { transform: rotate(-3deg) translateX(-40px); }
/* spoken captions: handwritten, white with ink outline, centred in the safe zone */
.cap { position: absolute; left: 130px; width: 650px; top: 1070px; height: 170px; display: flex; justify-content: center; align-items: flex-start; text-align: center; }
.cap span { display: inline-block; font-size: 96px; line-height: 1; color: #fff; -webkit-text-stroke: 12px var(--ink); paint-order: stroke fill;
  transform: rotate(-2deg); filter: drop-shadow(0 4px 0 rgba(0,0,0,.25)); }
.cap em { font-style: normal; color: #ffd65c; } .cap.left { justify-content: flex-start; }
/* handwritten notes on washi tape */
.note { position: absolute; top: 450px; display: flex; align-items: center; gap: 14px; }
.note.tl, .note.bl { left: 132px; } .note.bl { top: 1040px; } .note.br { right: 300px; top: 1110px; flex-direction: row-reverse; } .note.tr { right: 205px; flex-direction: row-reverse; }
.note .tape { position: relative; padding: 10px 34px 16px; font-family: "Hand"; font-weight: 700; font-size: 68px; line-height: 1; color: var(--ink); white-space: nowrap; isolation: isolate; }
.note .tape::before { content: ""; position: absolute; inset: 0; background: var(--tape); z-index: -1;
  clip-path: polygon(0 6%, 3% 0, 6% 8%, 9% 1%, 12% 7%, 100% 3%, 97% 10%, 100% 18%, 98% 30%, 100% 42%, 97% 56%, 100% 70%, 98% 84%, 100% 96%, 96% 100%, 90% 94%, 4% 100%, 0 92%, 3% 80%, 0 66%, 2% 50%, 0 36%, 3% 22%);
  box-shadow: 0 6px 14px rgba(0,0,0,.25); }
#n2 .tape::before { background: var(--tape2); } #n3 .tape::before { background: var(--tape3); } #n5 .tape::before { background: var(--tape2); }
.note.tl .tape, .note.bl .tape { transform: rotate(-4deg); } .note.tr .tape, .note.br .tape { transform: rotate(3deg); }
.doodle { width: 92px; height: 92px; }
.doodle svg, .spark svg, .pol-doodle svg { width: 100%; height: 100%; overflow: visible; }
.doodle svg *, .pol-doodle svg * { fill: none; stroke: #fff; stroke-width: 6; stroke-linecap: round; stroke-linejoin: round; filter: drop-shadow(0 3px 0 rgba(31,42,68,.85)); }
.spark { position: absolute; width: 74px; height: 74px; }
.spark svg path { fill: #ffd65c; stroke: var(--ink); stroke-width: 4; stroke-linejoin: round; }
/* polaroid end card */
#end { position: absolute; inset: 0; }
#pol { position: absolute; left: 150px; top: 300px; width: 620px; padding: 28px 28px 0; background: var(--paper);
  box-shadow: 0 30px 60px rgba(0,0,0,.45), 0 2px 0 rgba(0,0,0,.08); transform-origin: 50% 40%; }
#pol .ph { width: 564px; height: 650px; overflow: hidden; background: #222; }
#pol .ph img { width: 564px; height: 1003px; object-fit: cover; margin-top: -40px; display: block; filter: sepia(.12) saturate(1.05); }
#pol .txt { height: 160px; display: flex; flex-direction: column; align-items: center; justify-content: center; }
#pol .name { font-size: 92px; line-height: 1; color: var(--ink); }
#pol .name b { font-weight: 400; color: #e8553f; }
#pol .d { font-family: "VCR"; font-size: 40px; color: #8a7d68; letter-spacing: .1em; margin-top: 4px; }
#pol .tp { position: absolute; top: -26px; width: 210px; height: 60px; background: var(--tape); box-shadow: 0 3px 6px rgba(0,0,0,.15); }
#pol .tp.a { left: -40px; transform: rotate(-32deg); } #pol .tp.b { right: -40px; transform: rotate(30deg); background: var(--tape3); }
.pol-doodle { position: absolute; width: 110px; height: 110px; }
"""

h = []
h.append('<div id="vwrap"><div id="punch"><video id="broll" class="clip" src="assets/broll.mp4" data-start="0" '
         f'data-duration="{DUR}" muted playsinline></video></div></div><div id="vig"></div>')
h.append(f'<div id="hud" class="clip" data-start="0" data-duration="{END}"><div class="play">PLAY<i></i></div><div class="date">DEC 16 2026</div></div>')
BUBSVG = ('<svg class="shape" viewBox="0 0 100 60" preserveAspectRatio="none"><path vector-effect="non-scaling-stroke" '
          'd="M8 3 C30 0 70 0 92 3 C99 4 100 10 99 24 C98 38 97 44 90 46 L60 47 L50 59 L46 47 L10 46 C3 45 1 40 1 25 C1 10 2 4 8 3Z"/></svg>')
for i, (bid, txt, t0, t1) in enumerate(BUBBLES):
    side = "l" if i % 2 == 0 else "r"
    h.append(f'<div class="bub {side} clip" id="{bid}" data-start="{t0}" data-duration="{round(t1 - t0, 3)}"><div class="in">{BUBSVG}<span>{txt}</span></div></div>')
for i, (txt, t0, t1) in enumerate(CAPS):
    h.append(f'<div class="cap left clip" id="c{i}" data-start="{t0}" data-duration="{round(t1 - t0, 3)}"><span>{txt}</span></div>')
for nid, txt, pos, t0, t1, d in NOTES:
    h.append(f'<div class="note {pos} clip" id="{nid}" data-start="{round(t0, 3)}" data-duration="{round(t1 - t0, 3)}">'
             f'<div class="tape">{html.escape(txt)}</div><div class="doodle">{DOODLE[d]}</div></div>')
SPARK_POS = [[(150, 760, -10), (840, 640, 14), (880, 1060, -6)], [(170, 600, 12), (860, 720, -14), (520, 520, 4)]]
for k, t0 in enumerate(SPARKS):
    for j, (x, y, r) in enumerate(SPARK_POS[k]):
        h.append(f'<div class="spark clip" id="sp{k}{j}" data-start="{round(t0 + j * .12, 3)}" data-duration="1.6" '
                 f'style="left:{x}px;top:{y}px;transform:rotate({r}deg)">{STAR}</div>')
h.append(f'<div id="end" class="clip" data-start="{END}" data-duration="{round(DUR - END, 3)}"><div id="pol">'
         '<span class="tp a"></span><span class="tp b"></span><div class="ph"><img src="assets/freeze.png"></div>'
         '<div class="txt"><div class="name">Benjamin <b>&#9825;</b></div><div class="d">16 . 12 . 2026</div></div></div>'
         f'<div class="pol-doodle" id="pd1" style="left:70px;top:230px">{STAR.replace("<path", "<path")}</div>'
         f'<div class="pol-doodle" id="pd2" style="left:800px;top:1060px">{DOODLE["heart"]}</div></div>')

# ---- sound effects: subtle, under the natural sound ----
SFX = [("n_tick", 0.0, .18)]
SFX += [("n_pop", b[2], .2) for b in BUBBLES]
SFX += [("paper", n[3] - .05, .22) for n in NOTES]
SFX += [("scribble", n[3] + .35, .12) for n in NOTES]
SFX += [("shutter", t, .3) for t in SHUTTERS]
SFX += [("n_shimmer", t, .12) for t in SPARKS]
SFX += [("n_whoosh", END - .1, .25), ("shutter", END + .05, .32), ("paper", END + .55, .2), ("scribble", END + 1.0, .14)]
SFXDUR = {"n_tick": .05, "n_pop": .11, "paper": .32, "scribble": .45, "shutter": .22, "n_shimmer": .96, "n_whoosh": .45}
h.append(f'<audio id="bed" src="assets/bed.wav" data-start="0" data-duration="{DUR}" data-volume="1"></audio>')
for i, (f, t, v) in enumerate(SFX):
    h.append(f'<audio id="sfx{i}" src="assets/sfx/{f}.wav" data-start="{max(0, round(t, 3))}" data-duration="{SFXDUR[f]}" data-volume="{v}"></audio>')

# ---- motion ----
moves = []
for s in tl:
    if s["id"] == "end": continue
    m = dict(t0=s["t0"], t1=s["t1"], z=[1.0, 1.05], p=None)
    if s.get("punch"): m["p"] = at(s["id"], s["punch"])
    moves.append(m)
moves[1]["p"] = at("hook2", 4.15)   # punch-in as he calls again
js = f"""
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
for (const s of {json.dumps(moves)}) {{
  tl.set("#vwrap", {{ scale: s.z[0], transformOrigin: "50% 45%" }}, s.t0);
  tl.to("#vwrap", {{ scale: s.z[1], ease: "none", duration: s.t1 - s.t0 }}, s.t0);
  if (s.p) {{ tl.set("#punch", {{ scale: 1.15, transformOrigin: "50% 45%" }}, s.p); tl.set("#punch", {{ scale: 1 }}, s.t1); }}
}}
// camcorder stamp: PLAY blinks once at the start
tl.fromTo("#hud", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01 }}, 0.0);
tl.to("#hud .play", {{ opacity: 0, duration: 0.01, repeat: 5, yoyo: true, repeatDelay: 0.22 }}, 0.25);
// speech bubbles: pop with a wobble
for (const id of {json.dumps([b[0] for b in BUBBLES])}) {{
  const t = parseFloat(document.getElementById(id).dataset.start);
  tl.fromTo("#" + id + " .in", {{ scale: 0.3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.22, ease: "back.out(2.6)" }}, t);
  tl.to("#" + id + " span", {{ rotation: 2.5, duration: 0.18, yoyo: true, repeat: 3, ease: "sine.inOut" }}, t + 0.2);
}}
for (const id of {json.dumps([f"c{i}" for i in range(len(CAPS))])}) {{
  const t = parseFloat(document.getElementById(id).dataset.start);
  tl.fromTo("#" + id + " span", {{ y: 26, opacity: 0, scale: 0.9 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.16, ease: "back.out(2)" }}, t);
}}
// notes: tape slaps on, doodle draws itself, then lifts away
for (const n of {json.dumps([dict(id=x[0], t0=x[3], t1=x[4]) for x in NOTES])}) {{
  const tape = "#" + n.id + " .tape", d = "#" + n.id + " .doodle svg *";
  tl.fromTo(tape, {{ scale: 1.35, opacity: 0, y: -30 }}, {{ scale: 1, opacity: 1, y: 0, duration: 0.24, ease: "power3.out" }}, n.t0);
  tl.fromTo(d, {{ strokeDasharray: 400, strokeDashoffset: 400 }}, {{ strokeDashoffset: 0, duration: 0.6, ease: "power1.inOut", stagger: 0.08 }}, n.t0 + 0.3);
  tl.to("#" + n.id + " .doodle", {{ rotation: 8, duration: 0.5, yoyo: true, repeat: 3, ease: "sine.inOut" }}, n.t0 + 0.9);
  tl.to("#" + n.id, {{ opacity: 0, y: -18, duration: 0.2, ease: "power2.in" }}, n.t1 - 0.2);
}}
for (const el of document.querySelectorAll(".spark")) {{
  const t = parseFloat(el.dataset.start);
  tl.fromTo(el, {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(3)" }}, t);
  tl.to(el, {{ scale: 0, opacity: 0, duration: 0.25, ease: "power2.in" }}, t + 1.3);
}}
// polaroid end card: flash, drop in with a tilt, settle; doodles draw on
const E = {END};
tl.fromTo("#pol", {{ y: -1400, rotation: 14 }}, {{ y: 0, rotation: -4, duration: 0.7, ease: "back.out(1.1)" }}, E + 0.1);
tl.fromTo("#pol .ph img", {{ filter: "brightness(2.4) sepia(.12)" }}, {{ filter: "brightness(1) sepia(.12)", duration: 0.9, ease: "power2.out" }}, E + 0.3);
tl.fromTo("#pol .txt", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power2.out" }}, E + 1.0);
tl.fromTo(".pol-doodle svg *", {{ strokeDasharray: 400, strokeDashoffset: 400 }}, {{ strokeDashoffset: 0, duration: 0.7, stagger: 0.2 }}, E + 1.2);
tl.to("#pol", {{ rotation: -2.5, scale: 1.02, duration: {round(DUR - END - 1.0, 2)}, ease: "sine.inOut" }}, E + 0.9);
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
json.dump(dict(bubbles=BUBBLES, captions=CAPS, notes=NOTES, sfx=SFX, duration=DUR), open(f"{P}/captions.json", "w"), indent=1, ensure_ascii=False)
print("ok", DUR, len(SFX), "sfx")
