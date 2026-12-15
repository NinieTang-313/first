"""Generate the HyperFrames project for the pickleball short.
Look ('court diary'), deliberately unlike the Elenour edits (Montserrat/Quicksand caps, outlines, frames):
  Instrument Serif display + DM Mono labels + Inter Tight captions, sentence case, no outlines;
  colours: cream #fbf6ea, jersey green #10261c, ball lime #dcff4a; film grade; motion = chapter chips,
  bouncing ball dot, flip scoreboard synced to the real score call, rally-line progress bar.
usage: python3 gen_hf.py <build dir with broll.mp4 court.wav> <sfx dir> <fonts dir> <project out dir>
"""
import json, os, re, shutil, sys

B, SFX, FONTS, P = sys.argv[1:5]
SHOTS_JSON = os.environ.get("SHOTS", os.path.join(os.path.dirname(__file__), "..", "edit", "shots.json"))
os.makedirs(f"{P}/assets/sfx", exist_ok=True); os.makedirs(f"{P}/assets/fonts", exist_ok=True)
for f in ["broll.mp4", "court.wav"]: shutil.copy(f"{B}/{f}", f"{P}/assets/{f}")
for f in os.listdir(SFX): shutil.copy(f"{SFX}/{f}", f"{P}/assets/sfx/{f}")
for f in os.listdir(FONTS): shutil.copy(f"{FONTS}/{f}", f"{P}/assets/fonts/{f}")

# ---- shot timeline (same frame rounding as build_broll.py); everything below is timed per shot --
FPS = 30
shots, T = json.load(open(SHOTS_JSON)), {}
t = 0.0
for sh in shots:
    d = (round(sh["out"] * FPS) - round(sh["in"] * FPS)) / FPS
    T[sh["id"]] = (round(t, 3), round(t + d, 3)); sh["t0"], sh["t1"] = T[sh["id"]]; t += d
DUR = round(t, 3)
def at(shot, rel):          # shot-relative seconds -> film seconds; negative = from the shot's end
    a, b = T[shot]; return round((b + rel) if rel < 0 else (a + rel), 3)

# ---- motion graphics (their words are never repeated in captions) -------------------------
MG = [
    dict(id="hook", t0=0.0, t1=at("hook", -0.1), text="vol. 01 my pickleball era"),
    dict(id="ch1", t0=at("wu1", 0.05), t1=at("wu1", 2.5), text="01 warm-up"),
    dict(id="ch2", t0=at("serve", 0.05), t1=at("serve", 2.45), text="02 let's play"),
    dict(id="score", t0=at("score", 0.25), t1=at("score", 2.65), text="10 7 score"),
    dict(id="ch3", t0=at("bench1", 0.05), t1=at("bench1", 2.5), text="03 rehat"),
    dict(id="end", t0=at("bench2", 0.05), t1=DUR, text="one more round? tag geng main kau"),
]
SCORE_FLIPS = [at("score", 0.70), at("score", 1.60)]      # on the spoken 'sepuluh' / 'tujuh'
# ---- captions: 1-4 whole words, *word* = keyword (serif italic lime); (shot, rel start, rel end, text)
CAPS_REL = [
    ("ball", 0.10, 1.05, "game *on.*"),
    ("wu1", 0.22, 1.35, "regangan dulu,"), ("wu1", 1.35, 2.58, "badan kena *ready.*"),
    ("wu2", 0.15, 1.30, "squat sikit,"), ("wu2", 1.30, 2.52, "jangan *cedera.*"),
    ("serve", 0.30, 1.40, "tarik nafas…"), ("serve", 1.40, 2.50, "*fokus.*"),
    ("net", 0.15, 1.60, "jaga *kitchen,*"), ("net", 1.60, 3.22, "*soft* hands."),
    ("wide", 0.15, 1.50, "rally *panjang,*"), ("wide", 1.50, 2.92, "jangan *mengalah.*"),
    ("rally", 0.15, 1.60, "satu lagi *point.*"), ("rally", 1.60, 3.12, "kejar!"),
    ("partner", 0.20, 1.40, "partner paling"), ("partner", 1.40, 2.92, "*sporting.*"),
    ("hit", 0.25, 1.50, "pukul…"), ("hit", 1.50, 2.72, "rasa *pro.*"),
    ("walk", 0.15, 2.22, "no *regrets.*"),
    ("bench1", 0.30, 1.90, "kaki lenguh,"), ("bench1", 1.90, 3.52, "hati *happy.*"),
]
CAPS = [(at(s, a), at(s, b), c) for s, a, b, c in CAPS_REL]
def words(s): return {w for w in re.findall(r"[a-z0-9']+", s.lower().replace("*", "")) if w not in {"s"}}
mgw = set().union(*(words(m["text"]) for m in MG))
for t0, t1, c in CAPS:
    n = len(c.replace("*", "").split())
    assert 1 <= n <= 4, c
    clash = words(c) & mgw
    assert not clash, f"caption '{c}' repeats motion-graphic word(s) {clash}"
assert all(a[1] <= b[0] for a, b in zip(CAPS, CAPS[1:])), "caption overlap"

def cap_html(c):
    return re.sub(r"\*([^*]+)\*", r"<em>\1</em>", c)

# ---- shots for slow push + punch-ins (origin kept on the face) ---------------------------------
SHOTS = [(sh["t0"], sh["t1"], sh.get("ox", 50), sh.get("oy", 45), at(sh["id"], sh["punch"]) if "punch" in sh else None) for sh in shots]
SFXL = [  # file, t, volume  (subtle: under the court sound, never on top of the score call)
    ("pb_air", 0.00, 0.22), ("pb_bloop", 0.78, 0.20),
    ("pb_tap", at("wu1", 0.05), 0.20), ("pb_tap", at("serve", 0.05), 0.20),
    ("pb_tick", at("score", 0.28), 0.16), ("pb_tick", SCORE_FLIPS[0] + 0.55, 0.14), ("pb_tick", SCORE_FLIPS[1] + 0.40, 0.14),
    ("pb_glint", at("walk", 0.15), 0.10),
    ("pb_tap", at("bench1", 0.05), 0.20),
    ("pb_air", at("bench2", -0.05) - 3.25, 0.22), ("pb_bloop", at("bench2", 0.85), 0.20),
]
SFXD = {"pb_air": 0.42, "pb_bloop": 0.16, "pb_tap": 0.09, "pb_tick": 0.04, "pb_glint": 0.9}

caps = "\n".join(f'      <div class="cap clip" id="c{i}" data-start="{a:.2f}" data-duration="{b - a:.2f}"><span>{cap_html(c)}</span></div>'
                 for i, (a, b, c) in enumerate(CAPS))
sfx = "\n".join(f'    <audio id="sfx{i}" src="assets/sfx/{f}.wav" data-start="{t:.2f}" data-duration="{SFXD[f]}" data-volume="{v}"></audio>'
                for i, (f, t, v) in enumerate(SFXL))
mg = {m["id"]: m for m in MG}
def clip(i): m = mg[i]; return f'class="mg clip" id="{i}" data-start="{m["t0"]}" data-duration="{m["t1"] - m["t0"]:.2f}"'

html = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      /* Pickleball 'court diary' short. Safe zone for TikTok / Reels / Shorts UI: y 288-1248, x 120-888 (x 120-780 below y 840). */
      @font-face {{ font-family: "Instrument Serif"; src: url("assets/fonts/instrument-serif-latin-400-normal.woff2") format("woff2"); font-style: normal; }}
      @font-face {{ font-family: "Instrument Serif"; src: url("assets/fonts/instrument-serif-latin-400-italic.woff2") format("woff2"); font-style: italic; }}
      @font-face {{ font-family: "DM Mono"; src: url("assets/fonts/dm-mono-latin-500-normal.woff2") format("woff2"); font-weight: 500; }}
      @font-face {{ font-family: "Inter Tight"; src: url("assets/fonts/inter-tight-latin-600-normal.woff2") format("woff2"); font-weight: 600; }}
      :root {{ --cream: #fbf6ea; --ink: #10261c; --lime: #dcff4a; --sh: rgba(8, 22, 15, .55); }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: var(--ink); }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
      #vwrap, #punch {{ position: absolute; inset: 0; will-change: transform; }}
      #vwrap video {{ width: 1080px; height: 1920px; object-fit: cover; display: block; }}
      /* soft green wash top and bottom so cream text reads on the bright court */
      #shade {{ position: absolute; inset: 0; pointer-events: none;
        background: linear-gradient(180deg, rgba(16,38,28,.34) 0%, rgba(16,38,28,.10) 26%, rgba(16,38,28,0) 40%, rgba(16,38,28,0) 50%, rgba(16,38,28,.40) 62%, rgba(16,38,28,.12) 74%, rgba(16,38,28,0) 100%); }}
      /* captions: inside the TikTok/Reels/Shorts clear area (y <= 1248, x 120-780 below y 840) */
      .cap {{ position: absolute; left: 120px; width: 660px; top: 1092px; height: 150px; display: flex; align-items: center; justify-content: center; text-align: center; }}
      .cap span {{ display: inline-block; font-family: "Inter Tight", sans-serif; font-weight: 600; font-size: 60px; line-height: 1.05; color: var(--cream);
        letter-spacing: -.01em; text-shadow: 0 2px 18px var(--sh), 0 1px 3px rgba(8,22,15,.7); }}
      .cap em {{ font-family: "Instrument Serif", serif; font-style: italic; font-weight: 400; font-size: 84px; color: var(--lime); letter-spacing: 0; }}
      /* hook title */
      #hook {{ position: absolute; left: 120px; width: 768px; top: 300px; text-align: center; color: var(--cream); }}
      #hook::before {{ content: ""; position: absolute; left: 50%; top: 50%; width: 900px; height: 420px; transform: translate(-50%, -50%);
        background: radial-gradient(closest-side, rgba(16,38,28,.62), rgba(16,38,28,.38) 55%, rgba(16,38,28,0)); }}
      #hook .kick, #hook .l1 {{ position: relative; }}
      #hook .kick {{ font-family: "DM Mono", monospace; font-size: 28px; letter-spacing: .32em; text-transform: uppercase; opacity: .92; text-shadow: 0 1px 8px var(--sh); }}
      #hook .l1 {{ font-family: "Instrument Serif", serif; font-size: 124px; line-height: .92; margin-top: 10px; text-shadow: 0 4px 26px var(--sh); }}
      #hook .l1 i, #end i {{ font-style: italic; }}
      #hook .my {{ font-size: 84px; margin-right: 10px; }}
      #hook .era {{ color: var(--lime); font-style: italic; }}
      .dot {{ display: inline-block; width: 34px; height: 34px; border-radius: 50%; background: var(--lime); margin-left: 8px;
        box-shadow: inset -5px -6px 0 rgba(16,38,28,.18), 0 6px 18px rgba(8,22,15,.35); vertical-align: baseline; }}
      /* chapter chips */
      .chip {{ position: absolute; left: 120px; top: 300px; display: flex; align-items: center; gap: 16px; padding: 14px 26px 14px 18px;
        background: rgba(251,246,234,.94); color: var(--ink); border-radius: 60px; font-family: "DM Mono", monospace; font-size: 33px; letter-spacing: .06em;
        box-shadow: 0 8px 26px rgba(8,22,15,.28); }}
      .chip .b {{ width: 22px; height: 22px; border-radius: 50%; background: var(--lime); border: 3px solid var(--ink); }}
      .chip .n {{ opacity: .55; }}
      /* scoreboard */
      #score {{ position: absolute; left: 120px; width: 768px; top: 300px; display: flex; justify-content: center; }}
      #score .card {{ display: flex; flex-direction: column; align-items: center; gap: 14px; padding: 22px 34px 26px; background: rgba(251,246,234,.95);
        border-radius: 28px; box-shadow: 0 10px 30px rgba(8,22,15,.3); }}
      #score .lab {{ font-family: "DM Mono", monospace; font-size: 28px; letter-spacing: .3em; color: var(--ink); opacity: .6; text-transform: uppercase; }}
      #score .row {{ display: flex; align-items: center; gap: 18px; }}
      #score .sep {{ width: 14px; height: 14px; border-radius: 50%; background: var(--ink); opacity: .5; }}
      #score .d {{ position: relative; width: 170px; height: 150px; border-radius: 18px; background: var(--ink); perspective: 600px; overflow: hidden; }}
      #score .d span {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; font-family: "DM Mono", monospace;
        font-size: 104px; color: var(--lime); backface-visibility: hidden; }}
      #score .d .dash {{ color: rgba(220,255,74,.5); }}
      /* end card */
      #end {{ position: absolute; left: 120px; width: 768px; top: 300px; display: flex; flex-direction: column; align-items: center; text-align: center; }}
      #end .l1 {{ font-family: "Instrument Serif", serif; font-size: 128px; line-height: .95; color: var(--ink); background: rgba(251,246,234,.95);
        padding: 34px 56px 40px; border-radius: 34px; box-shadow: 0 10px 30px rgba(8,22,15,.3); }}
      #end .l1 i {{ background: linear-gradient(180deg, transparent 58%, var(--lime) 58%, var(--lime) 92%, transparent 92%); padding: 0 6px; }}
      #end .tag {{ display: inline-block; margin-top: 26px; font-family: "DM Mono", monospace; font-size: 30px; letter-spacing: .08em; color: var(--ink);
        background: rgba(251,246,234,.94); padding: 12px 24px; border-radius: 60px; }}
      /* rally line: progress along a baseline, ball at its head */
      #rail {{ position: absolute; left: 120px; width: 660px; top: 1262px; height: 3px; background: rgba(251,246,234,.32); border-radius: 3px; }}
      #fill {{ position: absolute; left: 0; top: 0; height: 3px; width: 660px; background: var(--lime); transform-origin: 0 50%; border-radius: 3px; }}
      #head {{ position: absolute; top: -8px; left: -9px; width: 19px; height: 19px; border-radius: 50%; background: var(--lime); box-shadow: 0 2px 8px rgba(8,22,15,.4); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
      <div id="vwrap"><div id="punch">
        <video id="broll" class="clip" src="assets/broll.mp4" data-start="0" data-duration="{DUR}" muted playsinline></video>
      </div></div>
      <div id="shade"></div>
      <div id="rail"><i id="fill"></i><i id="head"></i></div>
      <div {clip("hook")}><div class="kick">vol. 01</div><div class="l1"><i class="my">my</i>pickleball<br><span class="era">era</span><i class="dot" id="hdot"></i></div></div>
      <div {clip("ch1")}><div class="chip"><i class="b"></i><span class="n">01</span><span>warm-up</span></div></div>
      <div {clip("ch2")}><div class="chip"><i class="b"></i><span class="n">02</span><span>let's play</span></div></div>
      <div {clip("ch3")}><div class="chip"><i class="b"></i><span class="n">03</span><span>rehat</span></div></div>
      <div {clip("score")}><div class="card"><div class="lab">score</div><div class="row">
        <div class="d"><span class="dash" id="d1a">–</span><span id="d1b">10</span></div><i class="sep"></i>
        <div class="d"><span class="dash" id="d2a">–</span><span id="d2b">7</span></div></div></div></div>
      <div {clip("end")}><div class="l1">one more<br><i>round?</i></div><div class="tag">tag geng main kau ↓</div></div>
{caps}
    </div>
    <audio id="court" src="assets/court.wav" data-start="0" data-duration="{DUR}" data-volume="1"></audio>
{sfx}
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      const D = {DUR};
      // footage: slow push every shot, punch-in on the beat for longer shots (origin on the face)
      for (const [t0, t1, ox, oy, p] of {json.dumps(SHOTS)}) {{
        const o = ox + "% " + oy + "%";
        tl.set("#vwrap", {{ scale: 1.0, transformOrigin: o }}, t0);
        tl.to("#vwrap", {{ scale: 1.05, ease: "none", duration: t1 - t0 }}, t0);
        tl.set("#punch", {{ scale: 1, transformOrigin: o }}, t0);
        if (p !== null) tl.to("#punch", {{ scale: 1.12, duration: 0.18, ease: "power2.out" }}, p);
      }}
      // rally line
      tl.fromTo("#fill", {{ scaleX: 0 }}, {{ scaleX: 1, ease: "none", duration: D }}, 0);
      tl.fromTo("#head", {{ x: 0 }}, {{ x: 660, ease: "none", duration: D }}, 0);
      tl.from("#rail", {{ opacity: 0, duration: 0.4 }}, 0.2);
      // hook: words rise in, ball drops onto 'era'
      tl.from("#hook .kick", {{ opacity: 0, y: 14, duration: 0.3, ease: "power2.out" }}, 0.05);
      tl.from("#hook .l1", {{ opacity: 0, y: 40, duration: 0.45, ease: "power3.out" }}, 0.1);
      tl.fromTo("#hdot", {{ y: -260, scale: 0.8 }}, {{ y: 0, scale: 1, duration: 0.62, ease: "bounce.out" }}, 0.25);
      tl.to("#hook", {{ opacity: 0, y: -20, duration: 0.22, ease: "power2.in" }}, {mg["hook"]["t1"] - 0.22});
      // chapter chips: slide from the left, leave to the left
      for (const [id, t0, t1] of {json.dumps([["#" + k, mg[k]["t0"], mg[k]["t1"]] for k in ("ch1", "ch2", "ch3")])}) {{
        tl.fromTo(id + " .chip", {{ x: -60, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, t0);
        tl.from(id + " .b", {{ scale: 0, duration: 0.3, ease: "back.out(3)" }}, t0 + 0.12);
        tl.to(id + " .chip", {{ x: -40, opacity: 0, duration: 0.22, ease: "power2.in" }}, t1 - 0.22);
      }}
      // scoreboard: card in, digits flip on the spoken call ('sepuluh' / 'tujuh')
      tl.fromTo("#score .card", {{ y: -30, opacity: 0, scale: .96 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.35, ease: "power3.out" }}, {mg["score"]["t0"]});
      tl.set(["#d1b", "#d2b"], {{ rotateX: -90, opacity: 0 }}, {mg["score"]["t0"]});
      for (const [a, b, t] of [["#d1a", "#d1b", {SCORE_FLIPS[0]}], ["#d2a", "#d2b", {SCORE_FLIPS[1]}]]) {{
        tl.to(a, {{ rotateX: 90, opacity: 0, duration: 0.14, ease: "power2.in" }}, t);
        tl.to(b, {{ rotateX: 0, opacity: 1, duration: 0.2, ease: "back.out(2)" }}, t + 0.12);
      }}
      tl.to("#score .card", {{ y: -20, opacity: 0, duration: 0.22, ease: "power2.in" }}, {mg["score"]["t1"] - 0.22});
      // end card
      tl.from("#end .l1", {{ opacity: 0, y: 40, duration: 0.5, ease: "power3.out" }}, {mg["end"]["t0"]});
      tl.from("#end .tag", {{ opacity: 0, y: 20, duration: 0.35, ease: "power2.out" }}, {mg["end"]["t0"] + 0.75});
      tl.to("#rail", {{ opacity: 0, duration: 0.3 }}, {mg["end"]["t0"] - 0.05});
      // captions: soft rise + fade in, quick fade out
      for (const el of document.querySelectorAll(".cap")) {{
        const a = parseFloat(el.dataset.start), d = parseFloat(el.dataset.duration);
        tl.fromTo(el.querySelector("span"), {{ opacity: 0, y: 18, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.2, ease: "power2.out" }}, a);
        tl.to(el.querySelector("span"), {{ opacity: 0, duration: 0.1 }}, a + d - 0.1);
      }}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
open(f"{P}/index.html", "w").write(html)
json.dump({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
           "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
           "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"},
           "media": {"autoProxy": True}}, open(f"{P}/hyperframes.json", "w"), indent=2)
json.dump({"name": "pickleball", "private": True, "type": "module",
           "scripts": {k: f"npx --yes hyperframes@0.10.15 {k}" for k in ["preview", "check", "render"]}},
          open(f"{P}/package.json", "w"), indent=2)
json.dump({"id": "pickleball", "name": "pickleball", "createdAt": "2026-12-15T06:30:00.000Z"}, open(f"{P}/meta.json", "w"), indent=2)
json.dump([{"t0": a, "t1": b, "text": c.replace("*", "")} for a, b, c in CAPS], open(f"{P}/captions.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(CAPS), "captions,", len(SFXL), "sfx; motion-graphic words:", sorted(mgw))
