"""Generate the HyperFrames composition for the v4 'bengkel' short (Elenour launch: unboxing + spray + flower workshop).
Design 'Sage Studio' (new, unlike v1-v3): sentence-case captions in cream chips (Plus Jakarta Sans 800),
sage keyword highlight, scrapbook stickers with washi tape (Caveat), Fraunces serif titles and countdown,
hand-drawn coral doodles that draw on, cream paper-wipe between chapters.
usage: gen_hf_v4.py <timeline.json> <project dir>"""
import json, sys, html

TL = json.load(open(sys.argv[1])); P = sys.argv[2]
DUR = TL["duration"]
SH = {s["id"]: s for s in TL["shots"]}
T = lambda i: SH[i]["t0"]; E = lambda i: SH[i]["t1"]

# ---- captions (1-4 full words). Words shown by a graphic at the same moment are left out (5..1 are the countdown graphic).
CAPS = [
    (0.00, 0.90, "Inilah <b>hasil</b>"),
    (0.90, 1.50, "kalau tak dengar"),
    (1.50, E("hook"), "cakap <b>cikgu.</b>"),
    (T("spray"), 13.95, "Secara <b>serentak,</b>"),
    (13.95, 15.15, "you guys <b>spray</b>"),
    (15.15, 16.82, "dekat belakang tangan"),
    (16.82, E("spray"), "dan <b>sapukan.</b>"),
    (T("n5"), 18.50, "Dalam kiraan"),
    (22.10, E("n1"), "<b>Spray</b> sekarang!"),
]

# ---- doodles
ARROW_HOOK = '<svg class="doodle" viewBox="0 0 220 200" style="left:170px;top:990px;width:200px;height:190px"><path d="M40 10 C 10 60, 30 120, 120 170"/><path d="M92 176 L122 171 L112 142"/></svg>'
CIRCLE = '<svg class="doodle ring" viewBox="0 0 400 400"><path d="M200 30 C 320 28, 372 120, 366 210 C 360 310, 270 372, 190 368 C 90 362, 30 290, 34 196 C 38 104, 110 40, 214 40"/></svg>'
TICK = '<svg class="tick" viewBox="0 0 40 40"><path d="M6 21 L16 31 L35 8"/></svg>'
ARROW_RES = '<svg class="doodle" viewBox="0 0 120 150" style="left:360px;top:1110px;width:80px;height:120px"><path d="M30 8 C 60 40, 40 90, 66 136"/><path d="M42 118 L66 138 L84 108"/></svg>'
RING_RES = '<svg class="doodle" viewBox="0 0 480 380" style="left:10px;top:1270px;width:480px;height:380px"><path d="M250 20 C 400 18, 470 110, 462 200 C 452 300, 340 364, 230 360 C 100 356, 18 280, 22 186 C 26 96, 110 28, 270 32"/></svg>'
ARROW_END = '<svg class="doodle" viewBox="0 0 120 150" style="left:420px;top:1110px;width:80px;height:110px"><path d="M60 8 C 48 50, 70 90, 58 136"/><path d="M36 112 L58 138 L80 110"/></svg>'

def tape(rot=-6): return f'<i class="tape" style="transform:translateX(-50%) rotate({rot}deg)"></i>'

GFX = [  # id, t0, t1, html (absolute-positioned children), sfx in
    ("g_hook", 0.0, E("hook"),
     '<div class="chip" style="left:120px;top:300px"><i class="dot"></i>bengkel bunga</div>'
     f'<div class="sticker note" style="left:124px;top:860px;transform:rotate(-5deg)">{tape(-8)}my bouquet...</div>' + ARROW_HOOK),
    ("g_venue", T("venue") + 0.08, E("venue"),
     '<div class="title dark" style="left:120px;top:320px"><span class="serif">Elenour</span><span class="hand">launch day</span></div>'),
    ("g_bag", T("bag") + 0.15, E("bag"),
     f'<div class="sticker note" style="left:124px;top:312px;transform:rotate(-4deg)">{tape(5)}goodie bag!</div>'),
    ("g_box", T("box") + 0.2, E("box"),
     '<div class="label" style="left:120px;top:1030px"><span class="lk">by Elenour</span><span class="ln">Glow Serum Mist</span><span class="lr"></span></div>'),
    ("g_spray", T("spray") + 0.05, E("spray"),
     '<div class="chip" style="left:120px;top:300px"><i class="dot"></i>test time</div>'),
    ("g_rub", T("rub") + 0.15, E("rub") - 0.22,
     f'<div class="sticker list" style="left:124px;top:316px;transform:rotate(-3deg)">{tape(4)}'
     f'<p>{TICK}rose-scented</p><p>{TICK}lightweight</p><p>{TICK}hydrating</p></div>'),
    ("g_w1", T("w1") + 0.3, E("w1"),
     '<div class="chip" style="left:120px;top:300px"><i class="dot"></i>part 2</div>'
     '<div class="title" style="left:120px;top:372px"><span class="serif it">Bengkel</span><span class="serif it">bunga</span></div>'),
    ("g_w2", T("w2") + 0.12, E("w2"), f'<div class="sticker step" style="left:124px;top:316px;transform:rotate(-4deg)">{tape(6)}<em>1.</em> pilih</div>'),
    ("g_w3", T("w3") + 0.12, E("w3"), f'<div class="sticker step" style="left:124px;top:316px;transform:rotate(3deg)">{tape(-5)}<em>2.</em> susun</div>'),
    ("g_w4", T("w4") + 0.12, E("w4"), f'<div class="sticker step" style="left:124px;top:316px;transform:rotate(-3deg)">{tape(4)}<em>3.</em> balut</div>'),
    ("g_w5", T("w5") + 0.12, E("w5"), f'<div class="sticker step" style="left:124px;top:316px;transform:rotate(4deg)">{tape(-6)}<em>4.</em> improvise...</div>'),
    ("g_end1", T("end1") + 0.12, E("end1"),
     f'<div class="sticker note" style="left:124px;top:1010px;transform:rotate(-4deg)">{tape(6)}hasil akhir...</div>' + ARROW_RES + RING_RES),
    ("g_end2", T("end2") + 0.1, DUR,
     '<div class="cta" style="left:120px;top:880px"><span class="serif">Markah berapa?</span>'
     '<span class="hand">1 sampai 10, komen kat bawah</span></div>' + ARROW_END),
]
# countdown numerals (graphic carries the words lima..satu, so the captions skip them)
NUMS = [("5", 18.50, T("n4")), ("4", T("n4") + 0.03, T("n3")), ("3", T("n3") + 0.03, T("n2")),
        ("2", T("n2") + 0.03, T("n1")), ("1", T("n1") + 0.03, 22.90)]

# ---- camera: slow push per shot + punch-ins, origin kept on the face (right/upper third)
CAM = {  # id: (z0, z1, ox%, oy%, punch_at or None)
    "hook": (1.10, 1.02, 78, 22, 1.50), "venue": (1.0, 1.07, 50, 40, None), "bag": (1.0, 1.06, 62, 30, None),
    "ribbon": (1.12, 1.18, 60, 45, None), "box": (1.0, 1.05, 65, 25, None), "spray": (1.0, 1.04, 72, 28, 15.15),
    "n5": (1.0, 1.03, 70, 30, None), "n4": (1.12, 1.14, 70, 30, None), "n3": (1.0, 1.02, 70, 30, None),
    "n2": (1.14, 1.16, 70, 30, None), "n1": (1.04, 1.12, 68, 40, None), "rub": (1.0, 1.06, 70, 35, None),
    "w1": (1.0, 1.06, 70, 22, None), "w2": (1.08, 1.02, 60, 40, None), "w3": (1.0, 1.06, 55, 30, None),
    "w4": (1.06, 1.0, 70, 35, None), "w5": (1.0, 1.06, 72, 25, None), "end1": (1.0, 1.04, 30, 95, None), "end2": (1.12, 1.16, 50, 95, None),
}
cams = [dict(t0=SH[k]["t0"], t1=SH[k]["t1"], z=[v[0], v[1]], ox=v[2], oy=v[3], p=v[4]) for k, v in CAM.items()]

WIPES = [T("venue"), T("w1")]   # chapter changes

SFX = [  # file, t, vol
    ("v4_pluck", 0.10, 0.16), ("v4_scribble", 0.40, 0.16), ("v4_rise", E("hook") - 0.62, 0.16),
    ("v4_swish", T("venue") - 0.08, 0.30), ("v4_pluck", T("bag") + 0.18, 0.18), ("v4_swish", T("ribbon") - 0.05, 0.10),
    ("v4_pluck", T("box") + 0.25, 0.16), ("v4_swish", T("spray") - 0.06, 0.14), ("v4_tap", T("spray") + 0.08, 0.14),
    ("v4_tap", 18.50, 0.22), ("v4_tap", T("n4") + 0.03, 0.22), ("v4_tap", T("n3") + 0.03, 0.22), ("v4_tap", T("n2") + 0.03, 0.22),
    ("v4_tap", T("n1") + 0.03, 0.24), ("v4_ding", 22.12, 0.16),
    ("v4_pluck", T("rub") + 0.18, 0.14), ("v4_scribble", T("rub") + 0.45, 0.10), ("v4_scribble", T("rub") + 0.80, 0.10), ("v4_scribble", T("rub") + 1.15, 0.10),
    ("v4_swish", T("w1") - 0.08, 0.30), ("v4_pluck", T("w1") + 0.32, 0.14),
    ("v4_pluck", T("w2") + 0.15, 0.13), ("v4_pluck", T("w3") + 0.15, 0.13), ("v4_pluck", T("w4") + 0.15, 0.13), ("v4_pluck", T("w5") + 0.15, 0.13),
    ("v4_swish", T("end1") - 0.05, 0.12), ("v4_pluck", T("end1") + 0.15, 0.14), ("v4_scribble", T("end1") + 0.45, 0.14),
    ("v4_tap", T("end2") + 0.02, 0.16), ("v4_ding", T("end2") + 0.15, 0.14), ("v4_scribble", T("end2") + 0.7, 0.12),
]
SFXLEN = {"v4_pluck": 0.25, "v4_scribble": 0.55, "v4_rise": 0.7, "v4_swish": 0.42, "v4_tap": 0.09, "v4_ding": 1.1}

CSS = r"""
@font-face { font-family: "Jakarta"; src: url("assets/fonts/plus-jakarta-sans-latin-800-normal.woff2") format("woff2"); font-weight: 800; }
@font-face { font-family: "Jakarta"; src: url("assets/fonts/plus-jakarta-sans-latin-700-normal.woff2") format("woff2"); font-weight: 700; }
@font-face { font-family: "Fraunces"; src: url("assets/fonts/fraunces-latin-800-normal.woff2") format("woff2"); font-weight: 800; font-style: normal; }
@font-face { font-family: "Fraunces"; src: url("assets/fonts/fraunces-latin-700-italic.woff2") format("woff2"); font-weight: 700; font-style: italic; }
@font-face { font-family: "Caveat"; src: url("assets/fonts/caveat-latin-700-normal.woff2") format("woff2"); font-weight: 700; }
:root { --cream: #fbf6ee; --paper: #fffdf8; --ink: #2b2622; --sage: #7f9c79; --sage-d: #4c6a48; --coral: #ff7f6e; --coral-d: #c8402b; --tape: rgba(206,225,196,.82); }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: #000; }
#root { position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: "Jakarta", sans-serif; }
#vwrap, #punch { position: absolute; inset: 0; will-change: transform; }
#vwrap video { width: 1080px; height: 1920px; object-fit: cover; display: block; }
/* captions: safe zone x 100-890, y 1180-1330 (clear of TikTok / Reels / Shorts UI) */
.cap { position: absolute; left: 120px; width: 660px; top: 1000px; height: 240px; display: flex; justify-content: center; align-items: flex-end; }
.cap span { display: inline-block; background: var(--cream); color: var(--ink); font-weight: 800; font-size: 52px; line-height: 1.14;
  padding: 12px 26px 15px; border-radius: 24px; letter-spacing: -.01em; text-align: center; max-width: 660px; text-wrap: balance;
  box-shadow: 0 10px 26px rgba(43,38,34,.22), 0 2px 0 rgba(43,38,34,.08); }
.cap b { font-weight: 800; color: var(--cream); background: var(--sage-d); padding: 0 12px 4px; border-radius: 12px; margin: 0 -2px; }
/* graphics */
.g { position: absolute; inset: 0; pointer-events: none; }
.g > * { position: absolute; }
.chip { display: flex; align-items: center; gap: 14px; background: var(--sage-d); color: var(--cream); font-weight: 700; font-size: 32px;
  padding: 12px 26px 14px 20px; border-radius: 40px; box-shadow: 0 6px 16px rgba(43,38,34,.25); }
.chip .dot { width: 14px; height: 14px; border-radius: 50%; background: var(--coral); display: block; }
.chip.ghost { background: rgba(251,246,238,.94); color: var(--sage-d); }
.sticker { background: var(--paper); color: var(--ink); font-family: "Caveat", cursive; font-weight: 700; font-size: 66px; line-height: 1;
  padding: 26px 34px 24px; border-radius: 6px; box-shadow: 0 12px 24px rgba(43,38,34,.24); }
.sticker .tape { position: absolute; left: 50%; top: -18px; width: 120px; height: 34px; background: var(--tape); display: block;
  box-shadow: 0 1px 2px rgba(0,0,0,.08); }
.sticker.step em { font-style: normal; color: var(--coral-d); margin-right: 6px; }
.sticker.list { font-size: 54px; padding: 30px 34px 22px 26px; }
.sticker.list p { display: flex; align-items: center; gap: 14px; margin-bottom: 8px; }
.tick { width: 40px; height: 40px; flex: none; }
.tick path { fill: none; stroke: var(--sage-d); stroke-width: 6; stroke-linecap: round; stroke-linejoin: round; }
.title { display: flex; flex-direction: column; color: var(--paper); text-shadow: 0 4px 18px rgba(43,38,34,.6), 0 1px 3px rgba(43,38,34,.55); }
.title.dark { color: var(--sage-d); text-shadow: 0 2px 16px rgba(255,253,248,.95), 0 0 4px rgba(255,253,248,.9); }
.title.dark .hand { color: var(--coral-d); }
.title .serif { font-family: "Fraunces", serif; font-weight: 800; font-size: 150px; line-height: .95; letter-spacing: -.02em; }
.title .serif.it { font-style: italic; font-weight: 700; font-size: 128px; line-height: .98; }
.title .hand { font-family: "Caveat", cursive; font-weight: 700; font-size: 78px; color: var(--cream); margin: 4px 0 0 10px; transform: rotate(-3deg); }
.label { display: flex; flex-direction: column; background: var(--paper); border: 4px solid var(--sage); border-radius: 18px; padding: 18px 32px 22px;
  box-shadow: 0 12px 26px rgba(43,38,34,.24); }
.label .lk { font-weight: 700; font-size: 30px; color: var(--sage-d); letter-spacing: .14em; text-transform: uppercase; }
.label .ln { font-family: "Fraunces", serif; font-style: italic; font-weight: 700; font-size: 72px; color: var(--ink); line-height: 1.02; }
.label .lr { display: block; height: 6px; width: 120px; background: var(--coral); border-radius: 3px; margin-top: 10px; }
.cta { display: flex; flex-direction: column; align-items: flex-start; background: var(--paper); border-radius: 26px; padding: 24px 32px 28px;
  box-shadow: 0 14px 30px rgba(43,38,34,.26); }
.cta .serif { font-family: "Fraunces", serif; font-style: italic; font-weight: 700; font-size: 74px; color: var(--ink); line-height: 1; }
.cta .hand { font-family: "Caveat", cursive; font-weight: 700; font-size: 50px; color: var(--sage-d); margin-top: 6px; }
.doodle { fill: none; overflow: visible; }
.doodle path { fill: none; stroke: var(--coral); stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; }
/* countdown */
.num { position: absolute; left: 110px; top: 292px; width: 360px; height: 360px; display: flex; align-items: center; justify-content: center; }
.num span { font-family: "Fraunces", serif; font-style: italic; font-weight: 700; font-size: 270px; line-height: 1; color: var(--sage-d);
  -webkit-text-stroke: 14px var(--paper); paint-order: stroke fill; text-shadow: 0 8px 24px rgba(43,38,34,.3); margin-top: -26px; }
.num .ring { position: absolute; inset: 0; width: 360px; height: 360px; }
.num .ring path { stroke: var(--coral); stroke-width: 9; }
/* paper wipe between chapters */
#wipe { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; background: var(--cream); }
#wipe i { position: absolute; right: 0; top: 0; width: 26px; height: 100%; background: var(--sage); display: block; }
"""

def esc(s): return s  # captions are authored HTML

def build():
    caps = [f'      <div class="cap clip" id="c{i}" data-start="{round(a,3)}" data-duration="{round(b-a,3)}"><span>{t}</span></div>'
            for i, (a, b, t) in enumerate(CAPS)]
    gfx = [f'      <div class="g clip" id="{gid}" data-start="{round(a,3)}" data-duration="{round(b-a,3)}">{h}</div>'
           for gid, a, b, h in GFX]
    nums = [f'      <div class="g clip num-wrap" id="n{n}" data-start="{round(a,3)}" data-duration="{round(b-a,3)}"><div class="num"><span>{n}</span>{CIRCLE}</div></div>'
            for n, a, b in NUMS]
    sfx = [f'    <audio id="sfx{i}" src="assets/sfx/{f}.wav" data-start="{t:.2f}" data-duration="{SFXLEN[f]}" data-volume="{round(v * 0.72, 3)}"></audio>'
           for i, (f, t, v) in enumerate(SFX)]
    js_g = json.dumps([{"id": g[0], "t0": round(g[1], 3), "t1": round(g[2], 3)} for g in GFX])
    js_n = json.dumps([{"id": "n" + n, "t0": round(a, 3), "t1": round(b, 3)} for n, a, b in NUMS])
    js_c = json.dumps([{"id": f"c{i}", "t0": round(a, 3), "r": (-1.5 if i % 2 else 1.5)} for i, (a, b, t) in enumerate(CAPS)])
    return f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>{CSS}</style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
      <div id="vwrap"><div id="punch">
        <video id="broll" class="clip" src="assets/broll.mp4" data-start="0" data-duration="{DUR}" muted playsinline></video>
      </div></div>
{chr(10).join(gfx)}
{chr(10).join(nums)}
{chr(10).join(caps)}
      <div id="wipe"><i></i></div>
    </div>
    <audio id="voice" src="assets/voice.wav" data-start="0" data-duration="{DUR}" data-volume="1"></audio>
{chr(10).join(sfx)}
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      const DUR = {DUR};
      // camera
      for (const s of {json.dumps(cams)}) {{
        const o = s.ox + "% " + s.oy + "%";
        tl.set("#vwrap", {{ scale: s.z[0], transformOrigin: o }}, s.t0);
        tl.to("#vwrap", {{ scale: s.z[1], ease: "none", duration: s.t1 - s.t0 }}, s.t0);
        if (s.p) {{ tl.set("#punch", {{ scale: 1.15, transformOrigin: o }}, s.p); tl.set("#punch", {{ scale: 1 }}, s.t1); }}
      }}
      // paper wipe at chapter changes: sweeps across in 0.36s, the cut happens under it
      {json.dumps(WIPES)}.forEach((t, i) => {{
        tl.fromTo("#wipe", {{ xPercent: -106 }}, {{ xPercent: 0, duration: 0.18, ease: "power2.in", immediateRender: i === 0 }}, t - 0.18);
        tl.to("#wipe", {{ xPercent: 106, duration: 0.2, ease: "power2.out" }}, t);
      }});
      // doodles draw on
      document.querySelectorAll(".doodle path, .tick path").forEach(p => {{ const L = p.getTotalLength(); p.style.strokeDasharray = L; p.style.strokeDashoffset = L; p.dataset.len = L; }});
      // graphics: stickers flop in with a little overshoot, titles rise, doodles draw
      for (const g of {js_g}) {{
        const root = "#" + g.id;
        const kids = document.querySelectorAll(root + " > *:not(svg)");
        kids.forEach((k, i) => {{
          if (g.t0 < 0.01 && i === 0) return;
          const rot = (k.style.transform.match(/rotate\\(([-\\d.]+)deg\\)/) || [0, 0])[1];
          tl.fromTo(k, {{ opacity: 0, scale: 0.55, rotation: rot - 10, y: 20 }}, {{ opacity: 1, scale: 1, rotation: +rot, y: 0, duration: 0.34, ease: "back.out(2.2)" }}, g.t0 + i * 0.12);
        }});
        document.querySelectorAll(root + " .doodle path").forEach((p, i) => tl.to(p, {{ strokeDashoffset: 0, duration: i ? 0.14 : 0.42, ease: "power1.inOut" }}, g.t0 + 0.25 + i * 0.42));
        document.querySelectorAll(root + " .tick path").forEach((p, i) => tl.to(p, {{ strokeDashoffset: 0, duration: 0.22, ease: "power2.out" }}, g.t0 + 0.3 + i * 0.35));
        document.querySelectorAll(root + " .title > span").forEach((s, i) => tl.from(s, {{ yPercent: 40, opacity: 0, duration: 0.36, ease: "power3.out" }}, g.t0 + 0.08 + i * 0.12));
        if (g.t1 < DUR - 0.05) tl.to(kids, {{ opacity: 0, scale: 0.92, duration: 0.16, ease: "power2.in" }}, g.t1 - 0.16);
      }}
      // countdown: numeral drops in, ring draws round it
      for (const n of {js_n}) {{
        const r = "#" + n.id;
        tl.fromTo(r + " .num span", {{ scale: 1.7, opacity: 0, rotation: -8 }}, {{ scale: 1, opacity: 1, rotation: 0, duration: 0.22, ease: "back.out(2)" }}, n.t0);
        const p = document.querySelector(r + " .ring path");
        tl.to(p, {{ strokeDashoffset: 0, duration: Math.min(0.5, n.t1 - n.t0 - 0.1), ease: "power2.out" }}, n.t0 + 0.02);
      }}
      // captions: chip pops up with a slight tilt that settles
      for (const c of {js_c}) {{
        if (c.t0 < 0.01) continue;
        tl.fromTo("#" + c.id + " span", {{ y: 22, scale: 0.9, rotation: c.r, opacity: 0 }}, {{ y: 0, scale: 1, rotation: 0, opacity: 1, duration: 0.16, ease: "back.out(2.4)" }}, c.t0);
      }}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""

open(f"{P}/index.html", "w").write(build())
json.dump([{"start": a, "end": b, "text": t} for a, b, t in CAPS], open(f"{P}/captions.json", "w"), ensure_ascii=False, indent=1)
print("ok", DUR, len(CAPS), "captions", len(GFX), "graphics", len(SFX), "sfx")
