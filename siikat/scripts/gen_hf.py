"""Generate the HyperFrames composition for the SiiKat x Annahoo Clinic community-talk recap.
usage: gen_hf.py <build dir (broll.mp4, panel_*.mp4, shots_timed.json)> <project dir> <theme: gold|sage|mocha>
No music and no voiceover: Ninie records the voiceover later over this cut."""
import json, sys, os, shutil, html

B, P, THEME = sys.argv[1], sys.argv[2], sys.argv[3]
FONTS = os.environ.get("FONTS", "/tmp/claude-0/s/448532141561/scratchpad/fonts")
shots = json.load(open(f"{B}/shots_timed.json"))
SH = {s["id"]: s for s in shots}
DUR = shots[-1]["t1"]
COLLAGE_OUT = 5.2          # collage starts opening up to full screen here
COLLAGE_END = 6.2

# ---- assets -------------------------------------------------------------------
os.makedirs(f"{P}/assets/fonts", exist_ok=True)
for f in ("broll.mp4", "panel_top.mp4", "panel_bottom.mp4"):
    dst = f"{P}/assets/{f}"
    if os.path.exists(dst): os.remove(dst)
    os.link(f"{B}/{f}", dst)
FONTFILES = {
  "gold":  [("Great Vibes", "great-vibes", "400", "normal"), ("Cormorant Garamond", "cormorant-garamond", "500", "normal"),
            ("Cormorant Garamond", "cormorant-garamond", "500", "italic"), ("Cormorant Garamond", "cormorant-garamond", "600", "normal")],
  "sage":  [("Playfair Display", "playfair-display", "400", "italic"), ("Playfair Display", "playfair-display", "500", "normal"),
            ("Jost", "jost", "400", "normal"), ("Jost", "jost", "500", "normal")],
  "mocha": [("Quicksand", "quicksand", "500", "normal"), ("Quicksand", "quicksand", "700", "normal"),
            ("Pinyon Script", "pinyon-script", "400", "normal")],
}[THEME]
face_css = []
for fam, pkg, w, st in FONTFILES:
    fn = f"{pkg}-latin-{w}-{st}.woff2"
    src = [d for d in os.listdir(FONTS) if d.startswith(f"fontsource-{pkg}-") and os.path.isdir(f"{FONTS}/{d}")][0]
    shutil.copy(f"{FONTS}/{src}/files/{fn}", f"{P}/assets/fonts/{fn}")
    face_css.append(f'@font-face {{ font-family: "{fam}"; src: url("assets/fonts/{fn}") format("woff2"); font-weight: {w}; font-style: {st}; }}')

# ---- on-screen text (kept light: Ninie's voiceover goes on top later) -------------
# kind: chapter (small label + script/serif title), quote, lower (name tag), end
def at(shot, off): return round(SH[shot]["t0"] + off, 3)
CARDS = [
  dict(kind="chapter", t0=at("spa", 2.8),    t1=at("spa", 5.9),    pos="bottom", label="SiiKat Natural Head Spa", title="a safe space<br>for women"),
  dict(kind="quote",   t0=at("neon", 0.3),   t1=at("neon", 3.4),   pos="bottom", title="dear tired me,", sub="this one's for you."),
  dict(kind="chapter", t0=at("host", 0.3),   t1=at("host", 3.4),   pos="top", label="community talk", title="the talk"),
  dict(kind="chapter", t0=at("lineup", 0.3), t1=at("lineup", 4.4), pos="top", label="glow from within", title="inside, outside<br>&amp; the soul"),
  dict(kind="lower",   t0=at("dr", 0.1),     t1=at("dr", 2.95),    name="Dr. Fatin Nabilah", role="Annahoo Clinic"),
  dict(kind="lower",   t0=at("brown", 0.3),  t1=at("brown", 4.3),   name="The Founder", role="SiiKat Natural Head Spa"),
  dict(kind="lower",   t0=at("prisca", 0.3), t1=at("priscaSB", 2.6), name="Prisca", role="sound healer · NLP practitioner · author"),
  dict(kind="chapter", t0=at("drink", 0.3),  t1=at("drink", 3.6),  pos="top", label="a little treat", title="pink pick-me-up"),
  dict(kind="chapter", t0=at("ratu", 0.4),   t1=at("ratu", 5.6),   pos="top", label="13 steps · 1.5 hours", title="Signature<br>Ratu Headspa"),
  dict(kind="chapter", t0=at("scan1", 0.3),  t1=at("scan1", 4.0),  pos="top", label="scalp scan", title="your scalp<br>tells your story"),
  dict(kind="chapter", t0=at("tour1", 0.3),  t1=at("tour2", 2.7),  pos="top", label="behind the doors", title="the treatment<br>rooms"),
  dict(kind="chapter", t0=at("bag", 0.3),    t1=at("bag", 3.4),    pos="top", label="goodie bag", title="a little something<br>to take home"),
  dict(kind="end",     t0=at("endbg", 0.3),  t1=DUR),
]
# subtitles for the speakers' own voices: (shot, start, end in the source clip's time, text); Whisper's
# word times, text corrected by ear-context (e.g. "kalau tak sikit" -> "kalau dekat SiiKat", "baby head" -> "baby hair")
CAPS_SRC = [
  ("host", 0.42, 2.54, "kerana kita take things for granted,"),
  ("host", 2.90, 6.80, "kita tak really take care of ourselves."),
  ("host2", 7.04, 8.68, "So, kalau dekat SiiKat,"),
  ("host2", 9.14, 13.68, "scalp care is the most yang kita highlight sebenarnya."),
  ("dr", 2.00, 3.16, "I'm Dr. Fatin."),
  ("dr", 3.30, 4.70, "Dr. Fatin Nabilah."),
  ("priscaSB", 34.57, 37.55, "So one of my pillars,"),
  ("priscaSB", 38.61, 41.30, "I would say, of healing, is self-love."),
  ("nutri", 11.44, 12.62, "When we are aging,"),
  ("nutri", 13.60, 16.99, "one of the things our body don't have capacity"),
  ("nutri", 16.99, 19.49, "is producing enough collagen to your body."),
  ("nutri", 19.85, 21.95, "That's why we can see the wrinkles coming out,"),
  ("nutri", 22.37, 22.95, "the hair loss."),
  ("drinkSB", 2.03, 3.95, "So, let's enjoy the drink first."),
  ("ratu", 7.76, 9.10, "Ni kita punya step."),
  ("ratu", 9.52, 10.30, "Ya Allah, seriously?"),
  ("ratu", 10.86, 12.64, "Kita ada 13 step."),
  ("ratu", 13.08, 15.46, "So, first kita akan buat scalp scan dulu,"),
  ("ratu", 15.68, 19.20, "untuk tengok you punya scalp condition lah."),
  ("scanA", 50.16, 54.78, "Banyak baby hair, banyak baby hair."),
  ("scanA", 54.89, 55.95, "Healthy follicle."),
  ("scanB", 214.19, 215.93, "Sebab follicle tu ada."),
  ("scanB", 215.93, 217.50, "Tapi kalau kita tak rawat,"),
  ("scanB", 217.50, 221.60, "itu yang jadi botak tu."),
  ("scanC", 225.18, 227.64, "Tapi benda tu sebenarnya masih boleh dirawat."),
  ("scanC", 227.64, 229.45, "Just do the treatment."),
  ("tourSB1", 25.71, 26.50, "So, pakai lampu."),
  ("tourSB1", 26.81, 28.30, "Lampu yang malap je."),
  ("tourSB1", 28.55, 29.30, "Menenangkan tu."),
  ("tourSB2", 72.12, 73.30, "Tak cukup tidur, kan?"),
  ("tourSB2", 73.40, 75.85, "So memang akan lena lah."),
  ("tourSB3", 230.04, 232.30, "Badan ada macam sauna tadi,"),
  ("tourSB3", 232.42, 235.90, "lepas tu ada massage, body scrub, body mask."),
]
CAPS = []
for sid, s, e, txt in CAPS_SRC:
    sh = SH[sid]; off = sh["t0"] - sh["audio"]["in"]
    CAPS.append(dict(t0=round(max(sh["t0"], s + off - 0.05), 3), t1=round(min(sh["t1"], e + off + 0.25), 3), text=txt))
for i in range(len(CAPS) - 1):   # never overlap the next line
    CAPS[i]["t1"] = min(CAPS[i]["t1"], CAPS[i + 1]["t0"])
# soft cream dip on the cuts between chapters
DIPS = [SH[k]["t0"] for k in ("host", "drinkSB", "ratu", "scan1", "tour1", "bag", "endbg")]

def card_html(i, c):
    k = c["kind"]
    if k == "lower":
        return (f'<div class="card lower clip" id="k{i}" data-start="{c["t0"]}" data-duration="{round(c["t1"]-c["t0"],3)}">'
                f'<div class="in"><span class="bar"></span><div><div class="name">{c["name"]}</div><div class="role">{c["role"]}</div></div></div></div>')
    if k == "end":
        return (f'<div class="card end clip" id="k{i}" data-start="{c["t0"]}" data-duration="{round(c["t1"]-c["t0"],3)}"><div class="in">'
                f'<div class="title">Glow from within,</div><div class="title t2">beyond tiredness.</div><span class="rule"></span>'
                f'<div class="label">SiiKat Natural Head Spa &nbsp;×&nbsp; Annahoo Clinic</div><div class="label small">community talk · 18.12.2026</div></div></div>')
    lab = f'<div class="label">{c["label"]}</div>' if c.get("label") else ""
    sub = f'<div class="sub">{c["sub"]}</div>' if c.get("sub") else ""
    return (f'<div class="card {k} {c.get("pos","top")} clip" id="k{i}" data-start="{c["t0"]}" data-duration="{round(c["t1"]-c["t0"],3)}">'
            f'<div class="in">{lab}<div class="title">{c["title"]}</div>{sub}</div></div>')

# ---- theme styling --------------------------------------------------------------------
BASE = """
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: var(--paper); }
#root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--paper); }
#mid { position: absolute; inset: 0; overflow: hidden; clip-path: inset(680px 48px 680px 48px round var(--r)); }
#vwrap { position: absolute; inset: 0; will-change: transform; }
#vwrap video { width: 1080px; height: 1920px; object-fit: cover; display: block; }
.panel { position: absolute; left: 48px; width: 984px; height: 560px; overflow: hidden; border-radius: var(--r); }
.panel video { width: 984px; height: 560px; display: block; object-fit: cover; }
#pTop { top: 96px; } #pBot { top: 1264px; }
#shade { position: absolute; inset: 0; pointer-events: none; opacity: 0;
  background: linear-gradient(180deg, rgba(40,25,15,.30) 0%, rgba(40,25,15,0) 30%, rgba(40,25,15,0) 62%, rgba(40,25,15,.26) 100%); }
#dip { position: absolute; inset: 0; background: var(--paper); opacity: 0; pointer-events: none; }
.card { position: absolute; left: 90px; width: 900px; display: flex; justify-content: center; text-align: center; pointer-events: none; }
.card.top { top: 230px; } .card.low { top: 1180px; } .card.bottom { top: 1380px; }
#midveil { position: absolute; inset: 0; opacity: 0; background: radial-gradient(ellipse 60% 22% at 50% 50%, rgba(38,24,14,.55), rgba(38,24,14,0)); }
.card .in { display: flex; flex-direction: column; align-items: center; }
.card.lower { top: 1150px; left: 80px; width: 820px; justify-content: flex-start; text-align: left; }
.card.lower .in { flex-direction: row; align-items: stretch; gap: 22px; }
.card.end { top: 0; left: 0; width: 1080px; height: 1920px; align-items: center; }
.card.end .in { gap: 6px; }
.card .rule { display: block; width: 180px; height: 2px; margin: 26px 0 22px; background: var(--accent); }
/* speaker subtitles: inside the TikTok/IG safe zone, under the name tags */
.cap { position: absolute; left: 100px; width: 880px; top: 1400px; display: flex; justify-content: center; text-align: center; pointer-events: none; }
.cap span { display: inline-block; text-wrap: balance; }
#ctitle { position: absolute; left: 0; width: 1080px; text-align: center; pointer-events: none; }
.card.end .label { white-space: nowrap; }
#chead, #cfoot { position: absolute; left: 0; width: 1080px; text-align: center; pointer-events: none; }
#chead { top: 34px; } #cfoot { top: 1846px; }
"""
THEMES = {
"gold": dict(vars="--paper:#efe5d6; --ink:#fff8ec; --accent:#d9b878; --deep:#4b2f1c; --r:6px;", css="""
#root { font-family: 'Cormorant Garamond', serif; }
.panel, #midline { box-shadow: 0 0 0 2px rgba(217,184,120,.9); }
.card .in, #ctitle .in { position: relative; isolation: isolate; }
.card .in::before { content: ""; position: absolute; inset: -70px -110px; z-index: -1;
  background: radial-gradient(closest-side, rgba(38,24,14,.46), rgba(38,24,14,.22) 55%, rgba(38,24,14,0)); }
.card.end .in::before { inset: -120px -60px; }
.cap span { position: relative; isolation: isolate; font-weight: 600; font-size: 54px; line-height: 1.12; color: var(--ink);
  text-shadow: 0 2px 4px rgba(40,24,12,.7), 0 0 22px rgba(40,24,12,.55); }
.cap span::before { content: ""; position: absolute; inset: -40px -70px; z-index: -1;
  background: radial-gradient(closest-side, rgba(38,24,14,.55), rgba(38,24,14,.2) 60%, rgba(38,24,14,0)); }
.title { font-family: 'Great Vibes', cursive; color: var(--ink); font-size: 120px; line-height: 1.02;
  text-shadow: 0 2px 4px rgba(60,35,15,.45), 0 0 30px rgba(60,35,15,.35); }
.label { font-weight: 600; font-size: 30px; letter-spacing: .32em; text-transform: uppercase; color: var(--ink); margin-bottom: 8px;
  text-shadow: 0 1px 3px rgba(60,35,15,.6), 0 0 18px rgba(60,35,15,.4); }
.sub { font-style: italic; font-weight: 500; font-size: 44px; color: var(--ink); margin-top: 6px; text-shadow: 0 1px 3px rgba(60,35,15,.6), 0 0 18px rgba(60,35,15,.4); }
.quote .title { font-family: 'Cormorant Garamond', serif; font-style: italic; font-weight: 500; font-size: 84px; line-height: 1.05; }
.lower .bar { width: 3px; background: var(--accent); box-shadow: 0 0 8px rgba(60,35,15,.4); }
.lower .name { font-family: 'Great Vibes', cursive; font-size: 88px; line-height: 1; color: var(--ink); text-shadow: 0 2px 4px rgba(60,35,15,.5), 0 0 24px rgba(60,35,15,.4); }
.lower .role { white-space: nowrap; font-weight: 600; font-size: 24px; letter-spacing: .16em; text-transform: uppercase; color: var(--ink); margin-top: 8px; text-shadow: 0 1px 3px rgba(60,35,15,.7), 0 0 14px rgba(60,35,15,.5); }
.end .title { font-size: 136px; } .end .t2 { margin-top: -10px; }
.end .label { font-size: 26px; letter-spacing: .2em; margin-top: 4px; } .end .label.small { font-size: 24px; opacity: .9; }
#ctitle .title { font-size: 150px; } #ctitle .sub { font-size: 50px; letter-spacing: .02em; }
#chead, #cfoot { font-weight: 600; font-size: 25px; letter-spacing: .36em; text-transform: uppercase; color: var(--deep); }
#frame { position: absolute; inset: 30px; border: 2px solid rgba(217,184,120,.85); border-radius: 4px; pointer-events: none; box-shadow: 0 0 10px rgba(60,35,15,.25); }
.spark { position: absolute; width: 34px; height: 34px; }
.spark path { fill: #f6e3b4; filter: drop-shadow(0 0 6px rgba(255,230,170,.9)); }
"""),
"sage": dict(vars="--paper:#ece8dc; --ink:#4f5e45; --accent:#8b9c7c; --deep:#4f5e45; --r:30px;", css="""
#root { font-family: 'Jost', sans-serif; }
.card .in { background: rgba(248,245,237,.88); border-radius: 34px; padding: 34px 54px 38px; box-shadow: 0 10px 40px rgba(40,50,35,.18); }
.card.end .in { background: rgba(248,245,237,.9); padding: 60px 70px; }
.title { font-family: 'Playfair Display', serif; font-style: italic; font-weight: 400; color: var(--ink); font-size: 78px; line-height: 1.08; }
.label { font-weight: 500; font-size: 26px; letter-spacing: .3em; text-transform: uppercase; color: var(--accent); margin-bottom: 14px; }
.sub { font-weight: 400; font-size: 34px; color: var(--accent); margin-top: 12px; }
.lower .in { padding: 26px 40px 28px 30px; border-radius: 26px; }
.lower .bar { width: 6px; border-radius: 3px; background: var(--accent); }
.lower .name { font-family: 'Playfair Display', serif; font-weight: 500; font-size: 56px; color: var(--ink); }
.lower .role { font-weight: 500; font-size: 24px; letter-spacing: .18em; text-transform: uppercase; color: var(--accent); margin-top: 6px; }
.end .title { font-size: 92px; } .end .label { font-size: 22px; letter-spacing: .2em; margin: 0; color: var(--ink); } .end .label.small { color: var(--accent); margin-top: 10px; }
#ctitle .in { display: inline-flex; flex-direction: column; align-items: center; background: rgba(248,245,237,.92); border-radius: 40px; padding: 34px 60px 40px; box-shadow: 0 12px 50px rgba(40,50,35,.22); }
#ctitle .title { font-size: 96px; } #ctitle .sub { font-size: 30px; letter-spacing: .3em; text-transform: uppercase; }
#chead, #cfoot { font-weight: 500; font-size: 24px; letter-spacing: .34em; text-transform: uppercase; color: var(--ink); }
.leaf { position: absolute; width: 90px; height: 50px; } .leaf path { fill: none; stroke: var(--accent); stroke-width: 2.2; stroke-linecap: round; }
"""),
"mocha": dict(vars="--paper:#f3ebe2; --ink:#4a2a1e; --accent:#b98a6a; --deep:#4a2a1e; --r:18px;", css="""
#root { font-family: 'Quicksand', sans-serif; }
.card .in { background: rgba(255,248,240,.94); border-radius: 999px; padding: 22px 56px 26px; box-shadow: 0 6px 24px rgba(74,42,30,.22); }
.card.chapter .in, .card.quote .in { border-radius: 40px; padding: 30px 56px 34px; }
.card.end .in { border-radius: 48px; padding: 56px 64px; }
.title { font-weight: 700; color: var(--ink); font-size: 66px; line-height: 1.1; }
.label { font-family: 'Pinyon Script', cursive; font-size: 54px; color: var(--accent); margin-bottom: 2px; line-height: 1.1; }
.sub { font-weight: 500; font-size: 34px; color: var(--accent); margin-top: 10px; }
.lower .in { border-radius: 30px; padding: 22px 38px 24px 26px; }
.lower .bar { width: 6px; border-radius: 3px; background: var(--accent); }
.lower .name { font-weight: 700; font-size: 52px; color: var(--ink); }
.lower .role { font-weight: 500; font-size: 26px; color: var(--accent); margin-top: 4px; }
.end .title { font-size: 76px; } .end .label { font-family: 'Quicksand'; font-weight: 700; font-size: 28px; color: var(--ink); margin: 0; } .end .label.small { font-weight: 500; color: var(--accent); margin-top: 8px; }
#ctitle .in { display: inline-flex; flex-direction: column; align-items: center; background: rgba(255,248,240,.95); border-radius: 44px; padding: 30px 60px 36px; box-shadow: 0 8px 32px rgba(74,42,30,.25); }
#ctitle .title { font-size: 84px; } #ctitle .sub { font-family: 'Pinyon Script'; font-size: 60px; color: var(--accent); }
#chead, #cfoot { font-weight: 700; font-size: 24px; letter-spacing: .3em; text-transform: uppercase; color: var(--ink); }
.corner { position: absolute; width: 110px; height: 110px; border: 0 solid rgba(255,248,240,.96); filter: drop-shadow(0 0 4px rgba(74,42,30,.35)); }
#kTL { left: 40px; top: 40px; border-top-width: 5px; border-left-width: 5px; } #kTR { right: 40px; top: 40px; border-top-width: 5px; border-right-width: 5px; }
#kBL { left: 40px; bottom: 40px; border-bottom-width: 5px; border-left-width: 5px; } #kBR { right: 40px; bottom: 40px; border-bottom-width: 5px; border-right-width: 5px; }
"""),
}
TH = THEMES[THEME]

# collage title sits across the seam between the middle and bottom panels in 'gold',
# on a cream card in the centre for the other themes
if THEME == "gold":
    CTITLE = '<div id="ctitle" style="top:840px"><div class="in"><div class="title">Glow from within,</div><div class="sub">beyond tiredness</div></div></div>'
    DECO = ('<div id="frame"></div>' + "".join(
        f'<svg class="spark" id="sp{i}" style="left:{x}px;top:{y}px" viewBox="0 0 40 40"><path d="M20 0 C21 13 27 19 40 20 C27 21 21 27 20 40 C19 27 13 21 0 20 C13 19 19 13 20 0Z"/></svg>'
        for i, (x, y) in enumerate([(170, 850), (880, 880), (800, 1090)])))
elif THEME == "sage":
    CTITLE = '<div id="ctitle" style="top:820px"><div class="in"><div class="sub">community talk</div><div class="title">Glow from within,<br>beyond tiredness</div></div></div>'
    LEAF = '<svg class="leaf" id="{id}" style="{st}" viewBox="0 0 90 50"><path d="M4 46 C20 20 50 6 86 4"/><path d="M30 26 C30 14 38 8 46 6 C46 16 40 24 30 26Z"/><path d="M52 14 C54 4 62 2 70 2 C68 10 60 14 52 14Z"/></svg>'
    DECO = LEAF.format(id="lf1", st="left:60px;top:1800px") + LEAF.format(id="lf2", st="right:60px;top:1800px;transform:scaleX(-1)")
else:
    CTITLE = '<div id="ctitle" style="top:830px"><div class="in"><div class="title">Glow from within</div><div class="sub">beyond tiredness</div></div></div>'
    DECO = '<i class="corner" id="kTL"></i><i class="corner" id="kTR"></i><i class="corner" id="kBL"></i><i class="corner" id="kBR"></i>'

zoom_js = json.dumps([dict(t0=s["t0"], t1=s["t1"], z=s["zoom"], oy=s.get("oy", 50)) for s in shots if s["id"] != "door"])
cards_js = json.dumps([dict(id=f"k{i}", t0=c["t0"], t1=c["t1"], kind=c["kind"]) for i, c in enumerate(CARDS)])
cards = "\n".join("      " + card_html(i, c) for i, c in enumerate(CARDS))
cards += "\n" + "\n".join(f'      <div class="cap clip" id="c{i}" data-start="{c["t0"]}" data-duration="{round(c["t1"]-c["t0"],3)}"><span>{html.escape(c["text"])}</span></div>'
                          for i, c in enumerate(CAPS))
caps_js = json.dumps([dict(id=f"c{i}", t0=c["t0"], t1=c["t1"]) for i, c in enumerate(CAPS)])

doc = f"""<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      /* SiiKat x Annahoo Clinic, "Glow from within, beyond tiredness" community talk recap. Theme: {THEME}.
         Opening: 3-panel video collage (pouch / SiiKat door opening / neon), the middle panel opens up to full screen. */
      {" ".join(face_css)}
      :root {{ {TH["vars"]} }}
      {BASE}
      {TH["css"]}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
      <div id="mid"><div id="vwrap">
        <video id="broll" class="clip" src="assets/broll.mp4" data-start="0" data-duration="{DUR}" muted playsinline></video>
      </div><div id="midveil"></div></div>
      <div class="panel" id="pTop"><video id="vTop" class="clip" src="assets/panel_top.mp4" data-start="0" data-duration="{COLLAGE_END + 0.3}" muted playsinline></video></div>
      <div class="panel" id="pBot"><video id="vBot" class="clip" src="assets/panel_bottom.mp4" data-start="0" data-duration="{COLLAGE_END + 0.3}" muted playsinline></video></div>
      <div id="shade"></div>
      <div id="chead">SiiKat &nbsp;×&nbsp; Annahoo Clinic</div>
      <div id="cfoot">community talk · 18.12.2026</div>
      {CTITLE}
      {DECO}
{cards}
      <div id="dip"></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      const R = getComputedStyle(document.documentElement).getPropertyValue("--r").trim();
      // ---- opening collage ------------------------------------------------------
      // clip-path tweens always get explicit start + end strings: the browser shortens a computed
      // inset() with equal sides, which makes GSAP pair up the wrong numbers
      const PANEL = "inset(680px 48px 681px 49px round " + R + ")";
      tl.set("#mid", {{ clipPath: PANEL }}, 0);
      tl.from("#pTop", {{ xPercent: -112, duration: 0.8, ease: "power3.out" }}, 0.0);
      tl.fromTo("#mid", {{ clipPath: "inset(959px 539px 960px 540px round " + R + ")" }}, {{ clipPath: PANEL, duration: 0.85, ease: "power3.out", immediateRender: false }}, 0.3);
      tl.from("#pBot", {{ xPercent: 112, duration: 0.8, ease: "power3.out" }}, 0.55);
      tl.from(["#chead", "#cfoot"], {{ opacity: 0, y: 10, duration: 0.6, ease: "power2.out" }}, 0.9);
      // title comes in once the SiiKat door has opened (3.0 s)
      tl.fromTo("#ctitle .in", {{ opacity: 0, scale: 0.96 }}, {{ opacity: 1, scale: 1, duration: 0.6, ease: "power2.out" }}, 2.95);
      tl.fromTo("#midveil", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6 }}, 2.9);
      tl.to("#midveil", {{ opacity: 0, duration: 0.5 }}, {COLLAGE_OUT});
      tl.from("#ctitle .in > *", {{ opacity: 0, y: 24, filter: "blur(6px)", duration: 0.9, ease: "power2.out", stagger: 0.3 }}, 3.0);
      tl.fromTo("#ctitle .title", {{ clipPath: "inset(-20% 100% -20% 0%)" }}, {{ clipPath: "inset(-20% 0% -20% 0%)", duration: 1.2, ease: "power2.inOut", immediateRender: false }}, 3.0);
      // open up: top/bottom panels leave, the middle panel grows to full screen
      tl.to(["#ctitle", "#chead", "#cfoot"], {{ opacity: 0, duration: 0.45, ease: "power2.in" }}, {COLLAGE_OUT - 0.35});
      tl.to("#pTop", {{ yPercent: -120, duration: 0.9, ease: "power3.inOut" }}, {COLLAGE_OUT});
      tl.to("#pBot", {{ yPercent: 120, duration: 0.9, ease: "power3.inOut" }}, {COLLAGE_OUT});
      tl.fromTo("#mid", {{ clipPath: PANEL }}, {{ clipPath: "inset(0px 0px 1px 1px round 0px)", duration: 1.0, ease: "power3.inOut", immediateRender: false }}, {COLLAGE_OUT});
      tl.to("#shade", {{ opacity: 1, duration: 0.8 }}, {COLLAGE_OUT + 0.4});
      // ---- slow push on every shot -------------------------------------------------
      for (const s of {zoom_js}) {{
        tl.set("#vwrap", {{ scale: s.z[0], transformOrigin: "50% " + s.oy + "%" }}, s.t0);
        tl.to("#vwrap", {{ scale: s.z[1], ease: "none", duration: s.t1 - s.t0 }}, s.t0);
      }}
      // ---- soft cream dips between chapters --------------------------------------------
      for (const t of {json.dumps(DIPS)}) {{
        tl.fromTo("#dip", {{ opacity: 0 }}, {{ opacity: 0.75, duration: 0.16, ease: "power1.in" }}, t - 0.16);
        tl.to("#dip", {{ opacity: 0, duration: 0.42, ease: "power2.out" }}, t);
      }}
      // ---- text cards ---------------------------------------------------------------
      for (const c of {cards_js}) {{
        const el = "#" + c.id + " .in";
        if (c.kind === "lower") {{
          tl.from("#" + c.id + " .bar", {{ scaleY: 0, transformOrigin: "50% 100%", duration: 0.5, ease: "power3.out" }}, c.t0);
          tl.from("#" + c.id + " .name, #" + c.id + " .role", {{ opacity: 0, x: -24, duration: 0.6, ease: "power3.out", stagger: 0.12 }}, c.t0 + 0.1);
        }} else if (c.kind === "end") {{
          tl.from("#" + c.id + " .in > *", {{ opacity: 0, y: 22, filter: "blur(6px)", duration: 0.9, ease: "power2.out", stagger: 0.28 }}, c.t0);
        }} else {{
          tl.from("#" + c.id + " .in", {{ opacity: 0, y: 26, duration: 0.7, ease: "power2.out" }}, c.t0);
          tl.from("#" + c.id + " .in > *", {{ opacity: 0, y: 14, filter: "blur(4px)", duration: 0.7, ease: "power2.out", stagger: 0.16 }}, c.t0 + 0.05);
        }}
        if (c.t1 < {DUR} - 0.05) tl.to(el, {{ opacity: 0, y: -12, filter: "blur(4px)", duration: 0.4, ease: "power2.in" }}, c.t1 - 0.4);
      }}
      // ---- speaker subtitles -------------------------------------------------------------
      for (const c of {caps_js}) {{
        tl.fromTo("#" + c.id + " span", {{ opacity: 0, y: 8 }}, {{ opacity: 1, y: 0, duration: 0.16, ease: "power2.out" }}, c.t0);
        tl.to("#" + c.id + " span", {{ opacity: 0, duration: 0.12 }}, c.t1 - 0.12);
      }}
      // ---- theme decoration -------------------------------------------------------------
      if (document.querySelector("#frame")) {{
        tl.fromTo("#frame", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.8 }}, {COLLAGE_OUT + 0.6});
        tl.fromTo(".spark", {{ opacity: 0, scale: 0.2, rotation: -40 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.6, ease: "back.out(2)", stagger: 0.25 }}, 2.2);
        tl.to(".spark", {{ opacity: 0, scale: 0.4, duration: 0.4, stagger: 0.1 }}, {COLLAGE_OUT - 0.4});
      }}
      if (document.querySelector(".leaf")) {{
        tl.fromTo(".leaf", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.8 }}, 1.4);
        tl.to(".leaf", {{ opacity: 0, duration: 0.4 }}, {COLLAGE_OUT - 0.3});
      }}
      if (document.querySelector(".corner")) {{
        tl.fromTo(".corner", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.55, ease: "power3.out", stagger: 0.07 }}, {COLLAGE_OUT + 0.7});
      }}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
open(f"{P}/index.html", "w").write(doc)
json.dump({"id": f"siikat-{THEME}", "name": f"siikat-{THEME}"}, open(f"{P}/meta.json", "w"))
json.dump({"name": f"siikat-{THEME}", "private": True, "type": "module"}, open(f"{P}/package.json", "w"))
print(THEME, "duration", DUR, "cards", len(CARDS))
