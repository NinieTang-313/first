"""Generate the HyperFrames composition hf/index.html for 'Date berdua dengan Alya'.
Style B 'Bubble Pop' (chosen by Ninie), kept small: Fredoka, white text with a soft violet edge, yellow keywords,
rounded sticker pills for labels. Subtitles sit low (y 1380-1460), inside TikTok/IG/Shorts safe zones,
and no text or graphic ever overlaps a detected face."""
import json, os, re, html, sys, wave
sys.path.insert(0, os.path.dirname(__file__))
from edl import BEATS
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(f"{ROOT}/edit/shots.json"))
CAPS = json.load(open(f"{ROOT}/edit/captions.json"))
DUR = S["dur"]; W, H = 1080, 1920
CAP_Y = 1450                     # subtitle top (low, but clear of the platform UI at the bottom)
SAFE_X0, SAFE_X1 = 90, 950       # right rail of TikTok/Reels/Shorts starts ~x 960

def shots_between(t0, t1): return [s for s in S["shots"] if s["o0"] < t1 and s["o1"] > t0]
def hits(rect, t0, t1, pad=28):
    x0, y0, x1, y1 = rect
    for s in shots_between(t0, t1):
        for fx, fy, fw, fh in s["faces"]:
            if fx - pad < x1 and fx + fw + pad > x0 and fy - pad < y1 and fy + fh + pad > y0: return True
    return False

# ---- pills (motion-graphic labels) ------------------------------------------------------------
PILLS = []
def src_to_out(ps, src, t):
    """source moment -> output time (through the piece holding it, else the next piece after it)"""
    for x in ps:
        if x["src"] == src and x["t0"] <= t <= x["t1"]: return x["o0"] + t - x["t0"]
    later = [x for x in ps if x["src"] == src and x["t0"] > t]
    return later[0]["o0"] if later else ps[-1]["o0"]

for b in BEATS:
    if "pill" not in b: continue
    ps = [x for x in S["pieces"] if x["beat"] == b["id"]]
    for j, p in enumerate(b["pill"] if isinstance(b["pill"], list) else [b["pill"]]):
        t0 = src_to_out(ps, *p["at_src"]) if "at_src" in p else ps[0]["o0"] + 0.05 + p.get("at", 0)
        t1 = min(t0 + p.get("dur", 2.6), ps[-1]["o1"] - 0.05)
        PILLS.append(dict(id=f"p_{b['id']}{j or ''}", t0=round(t0, 2), t1=round(t1, 2), text=p["text"], emoji=p["emoji"], sub=p.get("sub")))

def pill_size(pl, sc=1.0):
    w = (len(pl["text"]) * 21 + 58 + 56) * sc; h = 74 * sc
    if pl["sub"]: h += 56 * sc
    return w, h
for pl in PILLS:
    found = None
    for sc in (1.0, 0.85, 0.75):
        w, h = pill_size(pl, sc)
        for y in range(200, int(CAP_Y - h - 40), 20):
            for name, x in (("c", 540 - w / 2), ("l", 40), ("r", 950 - w)):
                if not hits((x, y, x + w, y + h), pl["t0"], pl["t1"]):
                    found = (sc, round(x), y, name); break
            if found: break
        if found: break
    if not found: raise SystemExit(f"no face-free place for pill {pl['id']}")
    pl["sc"], pl["x"], pl["y"], pl["where"] = found
    print("pill", pl["id"], pl["t0"], pl["t1"], "scale", pl["sc"], "at", pl["x"], pl["y"], pl["where"])

# ---- stickers: small animated emoji at funny moments (Ninie: "add more something else"), never on a face or a pill --------
STICK = {"*sushi* restaurant.": "🍣", "*Carrot apple* juice.": "🥕", "Natto, it's *good!*": "👍", "*Toys R Us.*": "🛒",
         "boleh *baca,*": "📚", "buat *matematik,*": "➕", "Ni *teddy bear* ni.": "🧸",
         "dia macam ada *lock.*": "🔒", "*Ta-da!*": "🎊", "She got *three* stickers.": "🌟", "Eh, *bracelet!*": "💎",
         "*Penguin!*": "🐧", "*Penguin unicorn!*": "🦄", "*Oh my god!*": "😱", "*Fantastic.*": "🎉", "It's a penguin.": "🐧",
         "What is this?": "🤔", "Keluar ke *slime?*": "🫧", "*Happy!*": "💖"}
STICKERS = []
SZ = 140
def busy(rect, t0, t1, items):
    x0, y0, x1, y1 = rect
    return any(it["t0"] < t1 and it["t1"] > t0 and it["x"] < x1 and it["x"] + it["w"] > x0 and it["y"] < y1 and it["y"] + it["h"] > y0 for it in items)
for pl in PILLS:
    pl["w"], pl["h"] = pill_size(pl, pl["sc"])
for c in CAPS:
    if c["text"] not in STICK: continue
    t0 = c["s"]; t1 = min(c["s"] + 1.8, DUR - 0.1)
    found = None
    for y in range(1240, 240, -40):
        for x in ((110, 800, 210, 700) if len(STICKERS) % 2 == 0 else (800, 110, 700, 210)):     # alternate sides
            r = (x, y, x + SZ, y + SZ)
            if not hits(r, t0, t1, pad=30) and not busy(r, t0, t1, PILLS + STICKERS):
                found = (x, y); break
        if found: break
    if not found: print("no place for sticker", c["text"]); continue
    STICKERS.append(dict(id=f"k{len(STICKERS)}", t0=round(t0, 2), t1=round(t1, 2), x=found[0], y=found[1], w=SZ, h=SZ, em=STICK[c["text"]]))
    print("sticker", STICK[c["text"]], round(t0, 2), "at", found)
missing = set(STICK) - {c["text"] for c in CAPS}
if missing: print("WARNING stickers with no caption:", missing)

# ---- subtitles: check every card is clear of faces at the low position ------------------------------
for c in CAPS:
    plain = re.sub(r"[*]", "", c["text"]); w = min(860, len(plain) * 29 + 40)
    if hits((540 - w / 2, CAP_Y - 6, 540 + w / 2, CAP_Y + 76), c["s"], c["e"], pad=10):
        print("WARNING caption over a face:", c)

def cap_html(t):
    t = html.escape(t, quote=False)
    return re.sub(r"\*([^*]+)\*", r"<b>\1</b>", t)

# ---- SFX (subtle; the voice stays on top) ------------------------------------------------------------
cuts = {b["id"]: [p for p in S["pieces"] if p["beat"] == b["id"]][0]["o0"] for b in BEATS}
SFX = [("pop", pl["t0"] + 0.02, 0.22) for pl in PILLS]
SFX += [("pop", k["t0"] + 0.02, 0.10) for k in STICKERS]
SFX += [("whoosh", cuts[k] - 0.18, 0.15) for k in ("intro", "boxing", "home", "r1", "r2", "r3", "u4", "outro")]
for c in CAPS:
    if any(k in c["text"] for k in ("Ta-da", "Oh my god", "Happy!", "bracelet", "Whoa!")): SFX.append(("sparkle", c["s"] - 0.02, 0.14))
SL = {n: round(wave.open(f"{ROOT}/hf/assets/sfx/{n}.wav").getnframes() / 48000, 3) for n in ("pop", "whoosh", "sparkle")}
SFX = [(n, max(0.0, t), v) for n, t, v in sorted(SFX, key=lambda x: x[1]) if t + SL[n] < DUR]

# ---- shot motion: slow push-in on each shot, origin on the face; Ken Burns on photos -------------
mot = []
for s in S["shots"]:
    x, y, w, h = s["crop"]; fx, fy = s["focus"]
    ox = min(90, max(10, (fx - x) / w * 100)); oy = min(80, max(15, (fy - y) / h * 100))
    z1 = 1.07 if s["clip"].endswith(".jpg") else 1.035
    mot.append(dict(t0=s["o0"], t1=s["o1"], ox=round(ox, 1), oy=round(oy, 1), z1=z1))

sfx_html = "\n".join(f'    <audio id="sfx{i}" src="assets/sfx/{n}.wav" data-start="{t:.2f}" data-duration="{SL[n]}" data-volume="{v}"></audio>'
                     for i, (n, t, v) in enumerate(SFX))
cap_div = "\n".join(f'      <div class="cap clip" id="c{i}" data-start="{c["s"]}" data-duration="{round(c["e"] - c["s"], 3)}"><span>{cap_html(c["text"])}</span></div>'
                    for i, c in enumerate(CAPS))
pill_div = "\n".join(
    f'      <div class="pill clip" id="{p["id"]}" data-start="{p["t0"]}" data-duration="{round(p["t1"] - p["t0"], 2)}" style="left:{p["x"]}px;top:{p["y"]}px;--s:{p["sc"]}">'
    f'<div class="main"><span class="tx">{html.escape(p["text"])}</span><span class="em">{p["emoji"]}</span></div>'
    + (f'<div class="sub">{html.escape(p["sub"])}</div>' if p["sub"] else "")
    + '<i class="st s1">✦</i><i class="st s2">✦</i></div>' for p in PILLS)
stk_div = "\n".join(f'      <div class="stk clip" id="{k["id"]}" data-start="{k["t0"]}" data-duration="{round(k["t1"] - k["t0"], 2)}" '
                     f'style="left:{k["x"]}px;top:{k["y"]}px"><span>{k["em"]}</span></div>' for k in STICKERS)

doc = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      /* Date berdua dengan Alya. Style B "Bubble Pop", small type (Ninie: tulisan kecik, jangan ganggu muka). */
      @font-face {{ font-family: "Fredoka"; src: url("assets/fonts/fredoka-latin-700-normal.woff2") format("woff2"); font-weight: 700; }}
      @font-face {{ font-family: "Fredoka"; src: url("assets/fonts/fredoka-latin-600-normal.woff2") format("woff2"); font-weight: 600; }}
      @font-face {{ font-family: "Noto Color Emoji"; src: url("assets/fonts/NotoColorEmoji.ttf") format("truetype"); }}
      :root {{ --violet: #5b3fd6; --sun: #ffe14d; --sky: #4fc3ff; --sky-d: #2b8fd0; --rose: #ff7eb6; --rose-d: #d9508f; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: "Fredoka", sans-serif; }}
      #vwrap {{ position: absolute; inset: 0; will-change: transform; }}
      #vwrap video {{ width: 1080px; height: 1920px; object-fit: cover; display: block; }}
      /* very soft bottom shade so white subtitles read on bright frames (does not touch faces) */
      #shade {{ position: absolute; left: 0; right: 0; top: 1300px; height: 420px; pointer-events: none;
        background: linear-gradient(180deg, rgba(30,15,60,0) 0%, rgba(30,15,60,.22) 45%, rgba(30,15,60,0) 100%); }}
      .cap {{ position: absolute; left: {SAFE_X0}px; width: {SAFE_X1 - SAFE_X0}px; top: {CAP_Y}px; height: 90px;
        display: flex; align-items: flex-start; justify-content: center; text-align: center; }}
      .cap span {{ display: inline-block; font-weight: 700; font-size: 54px; line-height: 1.1; color: #fff; white-space: nowrap;
        -webkit-text-stroke: 4px var(--violet); paint-order: stroke fill; text-shadow: 0 5px 0 var(--violet), 0 9px 16px rgba(40,20,90,.35); }}
      .cap b {{ font-weight: 700; color: var(--sun); }}
      .pill {{ position: absolute; --s: 1; display: flex; flex-direction: column; align-items: center; gap: 10px; }}
      .pill .main {{ display: flex; align-items: center; gap: 12px; font-weight: 700; font-size: calc(40px * var(--s)); color: #fff; background: var(--sky);
        padding: calc(10px * var(--s)) calc(30px * var(--s)) calc(13px * var(--s)); border-radius: 999px; box-shadow: 0 6px 0 var(--sky-d), 0 12px 22px rgba(0,0,0,.22); transform: rotate(-2.5deg); white-space: nowrap; }}
      .pill .em {{ font-size: calc(38px * var(--s)); line-height: 1; }}
      .pill .sub {{ font-weight: 600; font-size: calc(26px * var(--s)); color: #fff; background: var(--rose); padding: calc(6px * var(--s)) calc(22px * var(--s)) calc(9px * var(--s)); border-radius: 999px;
        box-shadow: 0 5px 0 var(--rose-d), 0 10px 18px rgba(0,0,0,.2); transform: rotate(2deg); white-space: nowrap; }}
      .pill .st {{ position: absolute; font-style: normal; color: var(--sun); font-size: 30px; text-shadow: 0 2px 0 var(--violet); }}
      .stk {{ position: absolute; width: 140px; height: 140px; display: flex; align-items: center; justify-content: center; }}
      .stk span {{ font-family: "Noto Color Emoji", sans-serif; font-size: 84px; line-height: 1; display: block;
        filter: drop-shadow(3px 0 0 #fff) drop-shadow(-3px 0 0 #fff) drop-shadow(0 3px 0 #fff) drop-shadow(0 -3px 0 #fff) drop-shadow(0 6px 8px rgba(40,20,90,.35)); }}
      .pill .em, .stk span {{ font-family: "Noto Color Emoji", sans-serif; }}
      .pill .s1 {{ left: -22px; top: -16px; }} .pill .s2 {{ right: -18px; top: 46px; font-size: 22px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
      <div id="vwrap">
        <video id="broll" class="clip" src="assets/broll.mp4" data-start="0" data-duration="{DUR}" muted playsinline></video>
      </div>
      <div id="shade"></div>
{pill_div}
{stk_div}
{cap_div}
    </div>
    <audio id="voice" src="assets/voice.wav" data-start="0" data-duration="{DUR}" data-volume="1"></audio>
{sfx_html}
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      for (const m of {json.dumps(mot)}) {{
        tl.set("#vwrap", {{ scale: 1, transformOrigin: m.ox + "% " + m.oy + "%" }}, m.t0);
        tl.to("#vwrap", {{ scale: m.z1, ease: "none", duration: m.t1 - m.t0 }}, m.t0);
      }}
      for (const p of {json.dumps([dict(id=p["id"], t0=p["t0"], t1=p["t1"]) for p in PILLS])}) {{
        const el = "#" + p.id;
        tl.fromTo(el + " .main", {{ scale: 0.4, rotate: -10, opacity: 0 }}, {{ scale: 1, rotate: -2.5, opacity: 1, duration: 0.38, ease: "back.out(2.4)" }}, p.t0);
        tl.fromTo(el + " .sub", {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.32, ease: "back.out(2.4)" }}, p.t0 + 0.12);
        tl.fromTo(el + " .st", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, stagger: 0.08, ease: "back.out(3)" }}, p.t0 + 0.18);
        tl.to(el + " .st", {{ rotate: 25, duration: (p.t1 - p.t0) - 0.6, ease: "sine.inOut" }}, p.t0 + 0.5);
        tl.to(el, {{ y: -6, duration: (p.t1 - p.t0) / 2, ease: "sine.inOut", yoyo: true, repeat: 1 }}, p.t0);
        tl.to(el, {{ scale: 0.7, opacity: 0, duration: 0.2, ease: "power2.in" }}, p.t1 - 0.2);
      }}
      for (const k of {json.dumps([dict(id=k["id"], t0=k["t0"], t1=k["t1"], r=(-1) ** i * 8) for i, k in enumerate(STICKERS)])}) {{
        const el = "#" + k.id + " span";
        tl.fromTo(el, {{ scale: 0, rotate: -k.r * 3, opacity: 0 }}, {{ scale: 1, rotate: k.r, opacity: 1, duration: 0.34, ease: "back.out(3)" }}, k.t0);
        tl.to(el, {{ rotate: -k.r, y: -8, duration: 0.42, ease: "sine.inOut", yoyo: true, repeat: Math.max(1, Math.floor((k.t1 - k.t0 - 0.6) / 0.42)) }}, k.t0 + 0.34);
        tl.to(el, {{ scale: 0.3, opacity: 0, duration: 0.18, ease: "power2.in" }}, k.t1 - 0.18);
      }}
      for (const id of {json.dumps([f"#c{i}" for i in range(len(CAPS))])}) {{
        const el = document.querySelector(id);
        tl.fromTo(id + " span", {{ scale: 0.82, y: 8, opacity: 0 }}, {{ scale: 1, y: 0, opacity: 1, duration: 0.14, ease: "back.out(2.2)" }}, parseFloat(el.dataset.start));
      }}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
open(f"{ROOT}/hf/index.html", "w").write(doc)
print(len(CAPS), "captions;", len(PILLS), "pills;", len(STICKERS), "stickers;", len(SFX), "sfx; duration", DUR)
