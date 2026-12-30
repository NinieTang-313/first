"""Second edit (another TikTok account): Sage theme, opens on a hook line instead of the collage.
usage: gen_hf_v2.py <build dir (broll.mp4, shots_timed.json)> <project dir>
Speaker soundbites are in the b-roll audio track; the silent stretches are for Ninie's voiceover (SKRIP_VOICEOVER_V2.md)."""
import json, sys, os, shutil, html

B, P = sys.argv[1], sys.argv[2]
FONTS = os.environ.get("FONTS", "/tmp/claude-0/s/448532141561/scratchpad/fonts")
shots = json.load(open(f"{B}/shots_timed.json"))
SH = {s["id"]: s for s in shots}
DUR = shots[-1]["t1"]

# ---- assets -------------------------------------------------------------------
os.makedirs(f"{P}/assets/fonts", exist_ok=True)
dst = f"{P}/assets/broll.mp4"
if os.path.exists(dst): os.remove(dst)
os.link(f"{B}/broll.mp4", dst)
face_css = []
for fam, pkg, w, st in [("Playfair Display", "playfair-display", "400", "italic"), ("Playfair Display", "playfair-display", "500", "normal"),
                        ("Jost", "jost", "400", "normal"), ("Jost", "jost", "500", "normal")]:
    fn = f"{pkg}-latin-{w}-{st}.woff2"
    src = [d for d in os.listdir(FONTS) if d.startswith(f"fontsource-{pkg}-") and os.path.isdir(f"{FONTS}/{d}")][0]
    shutil.copy(f"{FONTS}/{src}/files/{fn}", f"{P}/assets/fonts/{fn}")
    face_css.append(f'@font-face {{ font-family: "{fam}"; src: url("assets/fonts/{fn}") format("woff2"); font-weight: {w}; font-style: {st}; }}')

# ---- on-screen text -----------------------------------------------------------------
# kinds: hook (big opening line), title (event title), chapter, chip (one word/phrase pill), lower (name tag), end
def at(shot, off): return round(SH[shot]["t0"] + off, 3)
def end_of(shot, off=0): return round(SH[shot]["t1"] + off, 3)
CARDS = [
  dict(kind="hook",    t0=0.15,                t1=end_of("hook", -0.05), label="real talk", title="Penat yang tidur<br>pun tak hilang?"),
  dict(kind="title",   t0=at("pouch", 0.25),   t1=end_of("pouch", 0.2), label="community talk", title="Glow from within,<br>beyond tiredness", sub="SiiKat Natural Head Spa &nbsp;×&nbsp; Annahoo Clinic"),
  dict(kind="chapter", t0=at("spaB", 0.2),     t1=end_of("spaB", -0.1), pos="low", label="SiiKat Natural Head Spa", title="where rest begins"),
  dict(kind="lower",   t0=at("drF", 0.2),      t1=at("drF", 3.6),       name="Dr. Fatin Nabilah", role="Annahoo Clinic"),
  dict(kind="chapter", t0=at("walkin", 0.2),   t1=end_of("walkin", -0.1), pos="top", label="glow from within", title="three women,<br>three perspectives"),
  dict(kind="lower",   t0=at("priscaHi", 0.1), t1=end_of("priscaHi", -0.05), name="Prisca", role="sound healer · NLP practitioner · author"),
  dict(kind="chip",    t0=at("pP1", 0.15),     t1=end_of("pP1", -0.05), label="the inside", title="Dr. Fatin"),
  dict(kind="chip",    t0=at("pP2", 0.15),     t1=end_of("pP2", -0.05), label="the outside", title="the founder of SiiKat"),
  dict(kind="chip",    t0=at("pP3", 0.15),     t1=end_of("pP3", -0.05), label="the soul", title="Prisca"),
  dict(kind="chip",    t0=at("nutri2", 0.2),   t1=end_of("nutri2", -0.1), pos="low", label="from within", title="nutrition &amp; collagen"),
  dict(kind="chapter", t0=at("menu", 0.2),     t1=end_of("menu", -0.1), pos="top", label="13 steps · 1.5 hours", title="Signature<br>Ratu Headspa"),
  dict(kind="chip",    t0=at("stA", 0.15),     t1=end_of("stA", -0.05), label="step by step", title="scalp oiling &amp; scrub"),
  dict(kind="chip",    t0=at("stB", 0.15),     t1=end_of("stB", -0.05), label="step by step", title="breathe, relax"),
  dict(kind="chip",    t0=at("stC", 0.15),     t1=end_of("stC", -0.05), label="step by step", title="lymphatic massage"),
  dict(kind="chip",    t0=at("stD", 0.1),      t1=end_of("stD", -0.05), label="step by step", title="double shampoo"),
  dict(kind="chip",    t0=at("stE", 0.15),     t1=end_of("stE", -0.05), label="step by step", title="hair mask &amp; steam"),
  dict(kind="chapter", t0=at("scanI", 0.2),    t1=end_of("scanI", -0.1), pos="low", label="scalp scan", title="what your scalp<br>is telling you"),
  dict(kind="chapter", t0=at("tourA", 0.2),    t1=end_of("tourB", -0.1), pos="top", label="behind the doors", title="a peek inside"),
  dict(kind="chip",    t0=at("tG2", 0.2),      t1=end_of("tG2", -0.1), label="the waterfall basin", title="colour therapy"),
  dict(kind="end",     t0=at("endbg", 0.3),    t1=DUR),
]
# subtitles: (shot, start, end in the soundbite's source time, text); Whisper word times, text checked by ear-context
CAPS_SRC = [
  ("drF", 6.45, 8.40, "But I need to know my audience first,"),
  ("drF", 8.93, 9.70, "before we start."),
  ("drF", 10.59, 14.84, "So that at least I know how to deliver my topic."),
  ("drF", 15.92, 19.50, "And I can help to assist you guys if you have anything."),
  ("priscaHi", 1.73, 3.30, "Hello, good morning everyone."),
  ("priscaHi", 3.71, 4.40, "My name is Prisca."),
  ("pP1", 41.89, 44.95, "Dr. Fatin works on the physical aspect of it,"),
  ("pP1", 45.21, 46.20, "internal medicine,"),
  ("pP2", 46.27, 50.10, "and SiiKat supports with the external part,"),
  ("pP3", 50.43, 53.40, "and mainly I support with the emotional"),
  ("pP3", 53.57, 55.60, "and energetic aspect."),
  ("nutri2", 0.63, 3.50, "So, you need a cell, you need tissues,"),
  ("nutri2", 3.67, 6.15, "you need to hold the cells, tissues together,"),
  ("nutri2", 6.29, 8.60, "you need the structure, which is the collagen."),
  ("stA", 21.42, 23.50, "Lepas tu kita akan buat scalp oiling,"),
  ("stA", 23.62, 25.58, "and then kita akan buat deep scalp scrub lah."),
  ("stA", 25.84, 26.95, "Dia akan pakai tools je."),
  ("stB", 38.18, 39.40, "Untuk bagi you bau dulu,"),
  ("stB", 40.00, 41.45, "bagi you macam relax dulu,"),
  ("stB", 41.58, 43.30, "before start the treatment."),
  ("stC", 43.96, 46.20, "And then barulah kita start dengan lymphatic massage,"),
  ("stC", 46.28, 48.30, "kita akan fokus dekat neck and shoulder."),
  ("stD", 110.84, 113.10, "Shampoo pun bukan sekarang, kita buat double shampoo."),
  ("stE", 118.26, 120.00, "And then barulah kita letak hair mask."),
  ("stE", 121.62, 124.45, "Lepas tu, terapis akan buat steam pula."),
  ("scF1", 0.20, 0.95, "5 points lah."),
  ("scF1", 1.08, 4.50, "Dekat tengah-tengah, kanan, kiri dan belakang."),
  ("scF1", 4.82, 9.10, "Sebab kulit kita, ada orang dia ada mixture of scalp type kan."),
  ("scF2", 34.13, 37.25, "Kita tak judge pun kat sini."),
  ("scF2", 37.35, 38.85, "Kita dapat klien macam-macam."),
  ("tG1", 17.49, 19.10, "Ini yang special sikit lah,"),
  ("tG1", 19.18, 20.70, "dia boleh angkat, boleh baring."),
  ("tG2", 40.54, 44.40, "Waterfall tu actually one of the healing instruments."),
  ("tG2", 44.47, 47.50, "Bila nampak colour tu kan, colour tu adalah colour therapy."),
]
# Ninie's own voiceover (recorded over this cut): (start, end on the timeline, text, raised?) from Whisper on her export;
# "raised" lifts the line above the event-title card on the pouch shot
VO_CAPS = [
  (2.79, 3.61, "Same here.", True),
  (3.97, 7.27, "Hari tu, I spend my day dekat SiiKat Natural Head Spa", True),
  (7.27, 10.13, "untuk community talk bersama dengan Annahoo Clinic.", False),
  (24.45, 26.87, "Tiga speakers, three different lenses.", False),
  (27.17, 28.65, "Untuk satu topik yang sama.", False),
  (54.81, 56.27, "Then, the star of the day:", False),
  (56.57, 57.95, "Signature Ratu Headspa.", False),
  (83.27, 84.99, "Before anything,", False),
  (84.99, 87.17, "scalp you di-scan dulu.", False),
  (101.71, 103.15, "And a little peek,", False),
  (103.15, 105.17, "masuk ke bilik-bilik rawatannya.", False),
  (116.07, 118.73, "I balik dengan hati yang lebih ringan,", False),
  (118.73, 120.13, "and one gentle reminder:", False),
  (120.13, 122.69, "rehat bukan luxury, it's a necessity.", False),
  (122.69, 123.83, "Jaga diri, okay?", False),
]
CAPS = []
for sid, s, e, txt in CAPS_SRC:
    sh = SH[sid]; off = sh["t0"] - sh["audio"]["in"]
    CAPS.append(dict(t0=round(max(sh["t0"], s + off - 0.05), 3), t1=round(min(sh["t1"], e + off + 0.25), 3), text=txt, cls=""))
for s0, e0, txt, hi in VO_CAPS:
    CAPS.append(dict(t0=round(s0 - 0.05, 3), t1=round(min(DUR, e0 + 0.25), 3), text=txt, cls="vo hi" if hi else "vo"))
CAPS.sort(key=lambda c: c["t0"])
for i in range(len(CAPS) - 1):   # never overlap the next line
    CAPS[i]["t1"] = min(CAPS[i]["t1"], CAPS[i + 1]["t0"])
# soft sage-paper wipes on the cuts between chapters
DIPS = [SH[k]["t0"] for k in ("drF", "walkin", "nutri2", "menu", "scanI", "tourA", "jac", "endbg")]

def card_html(i, c):
    k = c["kind"]; d = round(c["t1"] - c["t0"], 3)
    head = f'<div class="card {k} {c.get("pos", "")} clip" id="k{i}" data-start="{c["t0"]}" data-duration="{d}">'
    if k == "lower":
        return head + f'<div class="in"><span class="bar"></span><div><div class="name">{c["name"]}</div><div class="role">{c["role"]}</div></div></div></div>'
    if k == "end":
        return head + ('<div class="in"><div class="label">a gentle reminder</div><div class="title">rest is not a luxury,<br>it\'s a necessity.</div>'
                       '<span class="rule"></span><div class="small">Glow from within, beyond tiredness</div>'
                       '<div class="small dim">SiiKat Natural Head Spa &nbsp;×&nbsp; Annahoo Clinic</div></div></div>')
    lab = f'<div class="label">{c["label"]}</div>' if c.get("label") else ""
    sub = f'<div class="sub">{c["sub"]}</div>' if c.get("sub") else ""
    return head + f'<div class="in">{lab}<div class="title">{c["title"]}</div>{sub}</div></div>'

CSS = """
* { margin: 0; padding: 0; box-sizing: border-box; }
:root { --paper:#ece8dc; --cream:rgba(248,245,237,.9); --ink:#46553d; --accent:#8b9c7c; --leaf:#a9b89a; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: var(--paper); }
#root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--paper); font-family: 'Jost', sans-serif; }
#vwrap { position: absolute; inset: 0; will-change: transform; }
#vwrap video { width: 1080px; height: 1920px; object-fit: cover; display: block; }
#veil { position: absolute; inset: 0; pointer-events: none;
  background: linear-gradient(180deg, rgba(30,38,26,.18) 0%, rgba(30,38,26,0) 22%, rgba(30,38,26,0) 70%, rgba(30,38,26,.22) 100%); }
#hookveil { position: absolute; inset: 0; pointer-events: none; background: rgba(25,32,22,.35); }
#wipe { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; background: var(--paper); pointer-events: none; }
.card { position: absolute; left: 90px; width: 900px; display: flex; justify-content: center; text-align: center; pointer-events: none; }
.card .in { display: flex; flex-direction: column; align-items: center; background: var(--cream); border-radius: 24px;
  padding: 18px 34px 20px; box-shadow: 0 6px 24px rgba(35,45,30,.16); }
.card.top { top: 250px; } .card.low { top: 1180px; }
.title { font-family: 'Playfair Display', serif; font-style: italic; font-weight: 400; color: var(--ink); font-size: 48px; line-height: 1.1; }
.label { font-weight: 500; font-size: 18px; letter-spacing: .3em; text-transform: uppercase; color: var(--accent); margin-bottom: 8px; }
.sub { font-weight: 400; font-size: 22px; letter-spacing: .06em; color: var(--accent); margin-top: 16px; white-space: nowrap; }
/* hook: the first line, big and centred over a darkened shot */
.card.hook { top: 690px; }
.card.hook .in { background: none; box-shadow: none; padding: 0; }
.card.hook .label { color: #e9efdf; }
.card.hook .title { color: #fbfaf4; font-size: 90px; text-shadow: 0 4px 30px rgba(15,20,12,.55); }
/* event title over the pouch */
.card.title { top: 1470px; }
.card.title .title { font-size: 60px; }
/* chips: a small pill near the top */
.card.chip { top: 210px; } .card.chip.low { top: 1270px; }
.card.chip .in { border-radius: 999px; padding: 12px 30px 14px; flex-direction: row; align-items: baseline; gap: 18px; }
.card.chip .label { margin: 0; font-size: 16px; }
.card.chip .title { font-size: 36px; white-space: nowrap; }
/* name tags */
.card.lower { top: 1150px; left: 70px; width: 940px; justify-content: flex-start; text-align: left; }
.card.lower .in { flex-direction: row; align-items: stretch; gap: 18px; padding: 18px 32px 20px 22px; border-radius: 22px; }
.lower .bar { width: 6px; border-radius: 3px; background: var(--accent); }
.lower .name { font-family: 'Playfair Display', serif; font-weight: 500; font-size: 44px; color: var(--ink); }
.lower .role { font-weight: 500; font-size: 18px; letter-spacing: .16em; text-transform: uppercase; color: var(--accent); margin-top: 6px; white-space: nowrap; }
/* end card */
.card.end { top: 0; left: 0; width: 1080px; height: 1920px; align-items: center; }
.card.end .in { padding: 48px 56px 46px; border-radius: 34px; }
.card.end .title { font-size: 64px; }
.card.end .rule { display: block; width: 160px; height: 2px; margin: 30px 0 24px; background: var(--accent); }
.card.end .small { font-weight: 500; font-size: 22px; letter-spacing: .12em; text-transform: uppercase; color: var(--ink); white-space: nowrap; }
.card.end .small.dim { color: var(--accent); font-size: 22px; margin-top: 10px; }
/* speaker subtitles: cream pill, sage ink */
.cap { position: absolute; left: 90px; width: 900px; top: 1420px; display: flex; justify-content: center; text-align: center; pointer-events: none; }
.cap span { display: inline-block; text-wrap: balance; font-weight: 500; font-size: 44px; line-height: 1.2; color: var(--ink);
  background: var(--cream); border-radius: 22px; padding: 12px 28px 14px; box-shadow: 0 6px 22px rgba(35,45,30,.18); }
/* Ninie's voiceover lines: same pill, in the italic serif, so narration reads apart from the speakers */
.cap.vo span { font-family: 'Playfair Display', serif; font-style: italic; font-weight: 400; font-size: 44px; }
.cap.hi { top: 1290px; }
.leaf { position: absolute; width: 110px; height: 60px; } .leaf path { fill: none; stroke: var(--cream); stroke-width: 2.4; stroke-linecap: round; }
"""
LEAF = '<svg class="leaf" id="{id}" style="{st}" viewBox="0 0 90 50"><path d="M4 46 C20 20 50 6 86 4"/><path d="M30 26 C30 14 38 8 46 6 C46 16 40 24 30 26Z"/><path d="M52 14 C54 4 62 2 70 2 C68 10 60 14 52 14Z"/></svg>'
DECO = LEAF.format(id="lf1", st="left:120px;top:1395px") + LEAF.format(id="lf2", st="right:120px;top:1395px;transform:scaleX(-1)")

zoom_js = json.dumps([dict(t0=s["t0"], t1=s["t1"], z=s["zoom"], oy=s.get("oy", 50)) for s in shots])
cards_js = json.dumps([dict(id=f"k{i}", t0=c["t0"], t1=c["t1"], kind=c["kind"]) for i, c in enumerate(CARDS)])
cards = "\n".join("      " + card_html(i, c) for i, c in enumerate(CARDS))
cards += "\n" + "\n".join(f'      <div class="cap {c["cls"]} clip" id="c{i}" data-start="{c["t0"]}" data-duration="{round(c["t1"]-c["t0"],3)}"><span>{html.escape(c["text"])}</span></div>'
                          for i, c in enumerate(CAPS))
caps_js = json.dumps([dict(id=f"c{i}", t0=c["t0"], t1=c["t1"]) for i, c in enumerate(CAPS)])
HOOK_END = SH["hook"]["t1"]; TITLE_T0 = SH["pouch"]["t0"]; TITLE_T1 = SH["pouch"]["t1"]

doc = f"""<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      /* SiiKat x Annahoo Clinic recap, second edit. Theme: sage. Opens on a hook line, then the event title over the SiiKat pouch. */
      {" ".join(face_css)}
      {CSS}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
      <div id="vwrap">
        <video id="broll" class="clip" src="assets/broll.mp4" data-start="0" data-duration="{DUR}" muted playsinline></video>
      </div>
      <div id="veil"></div>
      <div id="hookveil"></div>
      {DECO}
{cards}
      <div id="wipe"></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      // ---- slow push on every shot -------------------------------------------------
      for (const s of {zoom_js}) {{
        tl.set("#vwrap", {{ scale: s.z[0], transformOrigin: "50% " + s.oy + "%" }}, s.t0);
        tl.to("#vwrap", {{ scale: s.z[1], ease: "none", duration: s.t1 - s.t0 }}, s.t0);
      }}
      // ---- hook: darkened first shot, the line types in word by word ---------------------
      tl.to("#hookveil", {{ opacity: 0, duration: 0.5, ease: "power2.out" }}, {HOOK_END - 0.2});
      // ---- leaves frame the event title -----------------------------------------------
      tl.fromTo(".leaf", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.7, ease: "power2.out", stagger: 0.15 }}, {TITLE_T0 + 0.6});
      tl.to(".leaf", {{ opacity: 0, duration: 0.35 }}, {TITLE_T1 - 0.2});
      // ---- sage-paper wipe across chapter cuts (in from the left, out to the right) -----
      tl.set("#wipe", {{ xPercent: -101 }}, 0);
      for (const t of {json.dumps(DIPS)}) {{
        tl.fromTo("#wipe", {{ xPercent: -101 }}, {{ xPercent: 0, duration: 0.22, ease: "power2.in", immediateRender: false }}, t - 0.22);
        tl.fromTo("#wipe", {{ xPercent: 0 }}, {{ xPercent: 101, duration: 0.34, ease: "power2.out", immediateRender: false }}, t);
      }}
      // ---- text cards ---------------------------------------------------------------
      for (const c of {cards_js}) {{
        const el = "#" + c.id + " .in";
        if (c.kind === "lower") {{
          tl.from(el, {{ opacity: 0, x: -30, duration: 0.55, ease: "power3.out" }}, c.t0);
          tl.from("#" + c.id + " .bar", {{ scaleY: 0, transformOrigin: "50% 100%", duration: 0.5, ease: "power3.out" }}, c.t0 + 0.1);
          tl.from("#" + c.id + " .name, #" + c.id + " .role", {{ opacity: 0, x: -18, duration: 0.5, ease: "power3.out", stagger: 0.1 }}, c.t0 + 0.15);
        }} else if (c.kind === "hook") {{
          tl.from("#" + c.id + " .label", {{ opacity: 0, y: 10, duration: 0.4, ease: "power2.out" }}, c.t0);
          tl.from("#" + c.id + " .title", {{ opacity: 0, scale: 1.06, filter: "blur(10px)", duration: 0.7, ease: "power3.out" }}, c.t0 + 0.15);
        }} else if (c.kind === "chip") {{
          tl.from(el, {{ opacity: 0, y: -18, scale: 0.92, duration: 0.45, ease: "back.out(1.8)" }}, c.t0);
        }} else if (c.kind === "end") {{
          tl.from(el, {{ opacity: 0, y: 30, duration: 0.8, ease: "power2.out" }}, c.t0);
          tl.from("#" + c.id + " .in > *", {{ opacity: 0, y: 16, filter: "blur(5px)", duration: 0.8, ease: "power2.out", stagger: 0.22 }}, c.t0 + 0.1);
        }} else {{
          tl.from(el, {{ opacity: 0, y: 26, duration: 0.65, ease: "power2.out" }}, c.t0);
          tl.from("#" + c.id + " .in > *", {{ opacity: 0, y: 12, filter: "blur(4px)", duration: 0.65, ease: "power2.out", stagger: 0.14 }}, c.t0 + 0.05);
        }}
        if (c.t1 < {DUR} - 0.05) tl.to(el, {{ opacity: 0, y: -10, duration: 0.3, ease: "power2.in" }}, c.t1 - 0.3);
      }}
      // ---- speaker subtitles -------------------------------------------------------------
      for (const c of {caps_js}) {{
        tl.fromTo("#" + c.id + " span", {{ opacity: 0, y: 8 }}, {{ opacity: 1, y: 0, duration: 0.16, ease: "power2.out" }}, c.t0);
        tl.to("#" + c.id + " span", {{ opacity: 0, duration: 0.12 }}, c.t1 - 0.12);
      }}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
open(f"{P}/index.html", "w").write(doc)
json.dump({"id": "siikat-v2-sage", "name": "siikat-v2-sage"}, open(f"{P}/meta.json", "w"))
json.dump({"name": "siikat-v2-sage", "private": True, "type": "module"}, open(f"{P}/package.json", "w"))
print("v2 sage duration", DUR, "cards", len(CARDS), "caps", len(CAPS))
