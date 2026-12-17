"""Generate the HyperFrames composition for the Arronax AOX62 paddle short ("Court Energy" look).
usage: CTA=tiktok|shopee|ig  python3 gen_hf.py <project_dir>
<project_dir>/assets must hold broll.mp4, beat.wav, ball_pop.wav, sfx/*.wav, fonts/*.woff2."""
import json, os, sys, wave
P = sys.argv[1]
CTA = os.environ.get("CTA", "tiktok")
MUSIC_VOL = float(os.environ.get("MUSIC_VOL", "0.55"))
shots = json.load(open(os.path.join(os.path.dirname(__file__), "..", "edit", "shots.json")))
cuts = []; t = 0
for s in shots: cuts.append(round(t, 3)); t += s["dur"]
DUR = round(t, 3)

CTA_TXT = {"tiktok": "TEKAN BEG KUNING", "shopee": "TEKAN PRODUK DI BAWAH", "ig": "LINK DI BIO"}[CTA]
CHECK = '<svg viewBox="0 0 40 40" class="ck"><rect x="2" y="2" width="36" height="36" rx="6"/><path d="M10 21 l7 7 l14 -16"/></svg>'
CART = '<svg viewBox="0 0 48 48" class="cart"><path d="M4 8h6l5 22h22l5-16H13"/><circle cx="18" cy="38" r="3.5"/><circle cx="34" cy="38" r="3.5"/></svg>'
# cards: id, in, out, css position, html
CARDS = [
  ("g1", 0.05, 1.45, "left:80px;top:1390px", '<span class="tag">BARU NAK MULA</span><span class="big">PICKLEBALL?</span>'),
  ("g2", 1.60, 4.42, "left:80px;top:220px",  '<span class="tag">ARRONAX</span><span class="big xl">AOX62</span><span class="sub">PICKLEBALL PADDLE</span>'),
  ("g3", 4.58, 5.95, "left:70px;top:700px",  '<span class="num">16<small>MM</small></span><span class="tag">KETEBALAN</span>'),
  ("g4", 6.05, 6.80, "left:80px;top:1130px", '<span class="tag">PERMUKAAN</span><span class="big">FIBERGLASS</span>'),
  ("g5", 6.85, 7.55, "left:80px;top:1130px", '<span class="tag">PP CORE</span><span class="big">HONEYCOMB</span>'),
  ("g6", 7.68, 9.95, "left:80px;top:220px",  '<span class="tag">NON-SLIP &middot; SELESA</span><span class="big">COMFORT<br>GRIP</span>'),
  ("g7", 10.08, 12.45, "left:70px;top:1080px", '<span class="num">227<small>G</small></span><span class="tag">&plusmn;5G &middot; RINGAN</span>'),
  ("g8", 12.58, 14.95, "left:80px;top:240px", f'<span class="row">{CHECK}<span class="big md">CONTROL</span></span><span class="row">{CHECK}<span class="big md">POWER</span></span><span class="row">{CHECK}<span class="big md">RINGAN</span></span>'),
  ("g9", 15.08, 17.95, "left:80px;top:220px", '<span class="tag">SESUAI UNTUK</span><span class="big md">BEGINNER &amp;<br>RECREATIONAL</span>'),
  ("g10", 18.10, DUR, "left:80px;top:1120px", f'<span class="big">NAK TRY?</span><span class="btn">{CART}<b>{CTA_TXT}</b></span>'),
]
if os.environ.get("NOCTA"):  # final ends on the smile shot with no CTA card
    CARDS = [c for c in CARDS if c[0] != "g10"]
HIT = 1.12  # ball meets paddle in shot 1

SL = lambda n: round(wave.open(f"{P}/assets/sfx/{n}.wav").getnframes() / wave.open(f"{P}/assets/sfx/{n}.wav").getframerate(), 3)
SFX = [("ball_pop", HIT, 0.9, "assets/ball_pop.wav"), ("ball_pop", HIT + 0.33, 0.35, "assets/ball_pop.wav")]
for c in cuts[1:]:
    if abs(c - 4.5) > 0.01: SFX.append(("n_whoosh", c - 0.12, 0.45, None))
for cid, t0, *_ in CARDS[1:]:
    SFX.append(("n_thump", t0 + 0.02, 0.35, None))
if not os.environ.get("NOCTA"): SFX.append(("n_shimmer", 18.15, 0.3, None))
def src(n, p): return p or f"assets/sfx/{n}.wav"
def dur_of(n, p):
    f = wave.open(os.path.join(P, src(n, p))); return round(f.getnframes() / f.getframerate(), 3)
audio = "\n".join(f'    <audio id="a{i}" src="{src(n, p)}" data-start="{t:.2f}" data-duration="{dur_of(n, p)}" data-volume="{v}"></audio>'
                  for i, (n, t, v, p) in enumerate(sorted(SFX, key=lambda x: x[1])))
cards_html = "\n".join(f'      <div class="card clip" id="{c}" style="{pos}" data-start="{t0}" data-duration="{round(t1 - t0, 3)}"><div class="in">{h}</div></div>'
                       for c, t0, t1, pos, h in CARDS)
LINES = "".join(f'<i style="top:{y}px;width:{w}px;animation-delay:0s"></i>' for y, w in
                [(260, 520), (430, 300), (610, 680), (820, 420), (1010, 600), (1230, 360), (1420, 560), (1620, 300)])
html = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      /* Arronax AOX62 paddle - "Court Energy": condensed italic sport type, ball-lime + black, orange CTA,
         court-line corners, white flash + speed lines on every cut. Safe zone x 70-930, y 200-1600. */
      @font-face {{ font-family: "Anton"; src: url("assets/fonts/anton-latin-400-normal.woff2") format("woff2"); }}
      @font-face {{ font-family: "Barlow Condensed"; src: url("assets/fonts/barlow-condensed-latin-800-italic.woff2") format("woff2"); font-weight: 800; font-style: italic; }}
      :root {{ --lime: #d4ff00; --ink: #0b0b0b; --orange: #ff5a1f; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
      #vwrap, #punch {{ position: absolute; inset: 0; will-change: transform; }}
      #vwrap video {{ width: 1080px; height: 1920px; object-fit: cover; display: block; }}
      #shade {{ position: absolute; inset: 0; pointer-events: none;
        background: linear-gradient(180deg, rgba(0,0,0,.30) 0%, rgba(0,0,0,0) 22%, rgba(0,0,0,0) 72%, rgba(0,0,0,.38) 100%); }}
      #flash {{ position: absolute; inset: 0; background: #fff; opacity: 0; mix-blend-mode: screen; }}
      #speed {{ position: absolute; inset: 0; overflow: hidden; opacity: 0; }}
      #speed i {{ position: absolute; right: -40px; height: 6px; background: linear-gradient(90deg, rgba(212,255,0,0), var(--lime)); border-radius: 3px; transform: skewX(-20deg); }}
      #speed i:nth-child(even) {{ background: linear-gradient(90deg, rgba(255,255,255,0), #fff); height: 4px; }}
      /* court-line corners */
      .cr {{ position: absolute; width: 90px; height: 90px; border: 0 solid var(--lime); filter: drop-shadow(0 0 6px rgba(0,0,0,.5)); }}
      #cTL {{ left: 44px; top: 160px; border-left-width: 7px; border-top-width: 7px; }}
      #cTR {{ right: 44px; top: 160px; border-right-width: 7px; border-top-width: 7px; }}
      #cBL {{ left: 44px; bottom: 120px; border-left-width: 7px; border-bottom-width: 7px; }}
      #cBR {{ right: 44px; bottom: 120px; border-right-width: 7px; border-bottom-width: 7px; }}
      /* cards */
      .card {{ position: absolute; width: 860px; color: #fff; }}
      .card .in {{ display: flex; flex-direction: column; align-items: flex-start; gap: 6px; transform: skewX(-8deg); transform-origin: left bottom; }}
      .tag {{ font-family: "Barlow Condensed"; font-weight: 800; font-style: italic; font-size: 46px; letter-spacing: .04em;
        background: var(--lime); color: var(--ink); padding: 4px 20px 2px; line-height: 1.1; box-shadow: 6px 6px 0 var(--ink); }}
      .big {{ font-family: "Anton"; font-size: 150px; line-height: .98; letter-spacing: .01em; color: #fff;
        -webkit-text-stroke: 14px var(--ink); paint-order: stroke fill; text-shadow: 8px 8px 0 rgba(0,0,0,.55); }}
      .big.xl {{ font-size: 230px; line-height: .9; color: var(--lime); }}
      .big.md {{ font-size: 112px; }}
      .sub {{ font-family: "Barlow Condensed"; font-weight: 800; font-style: italic; font-size: 52px; letter-spacing: .12em; color: #fff;
        -webkit-text-stroke: 8px var(--ink); paint-order: stroke fill; }}
      .num {{ font-family: "Anton"; font-size: 280px; line-height: .86; color: var(--lime);
        -webkit-text-stroke: 16px var(--ink); paint-order: stroke fill; text-shadow: 10px 10px 0 rgba(0,0,0,.55); }}
      .num small {{ font-size: 120px; margin-left: 8px; color: #fff; }}
      .row {{ display: flex; align-items: center; gap: 22px; }}
      .ck {{ width: 92px; height: 92px; flex: none; filter: drop-shadow(6px 6px 0 rgba(0,0,0,.55)); }}
      .ck rect {{ fill: var(--lime); stroke: var(--ink); stroke-width: 3; }}
      .ck path {{ fill: none; stroke: var(--ink); stroke-width: 6; stroke-linecap: round; stroke-linejoin: round; }}
      .btn {{ display: flex; align-items: center; gap: 18px; margin-top: 18px; background: var(--orange); color: #fff; border-radius: 18px;
        padding: 18px 34px 16px 26px; box-shadow: 8px 8px 0 var(--ink); border: 5px solid var(--ink); }}
      .btn b {{ font-family: "Anton"; font-weight: 400; font-size: 72px; line-height: 1; letter-spacing: .02em; }}
      .cart {{ width: 76px; height: 76px; fill: none; stroke: #fff; stroke-width: 4.5; stroke-linecap: round; stroke-linejoin: round; }}
      #note {{ position: absolute; left: 0; right: 0; bottom: 34px; text-align: center; font-family: "Barlow Condensed"; font-weight: 800; font-style: italic;
        font-size: 25px; line-height: 1.25; color: rgba(255,255,255,.88); letter-spacing: .02em; text-shadow: 0 1px 3px rgba(0,0,0,.9); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
      <div id="vwrap"><div id="punch">
        <video id="broll" class="clip" src="assets/broll.mp4" data-start="0" data-duration="{DUR}" muted playsinline></video>
      </div></div>
      <div id="shade"></div>
      <div id="speed">{LINES}</div>
      <div id="flash"></div>
      <div class="cr" id="cTL"></div><div class="cr" id="cTR"></div><div class="cr" id="cBL"></div><div class="cr" id="cBR"></div>
{cards_html}
      <div id="note">Visual produk dijana AI untuk tujuan pemasaran.<br>Sila rujuk gambar &amp; review sebenar sebelum membeli.</div>
    </div>
    <audio id="music" src="assets/beat.wav" data-start="0" data-duration="{DUR}" data-volume="{MUSIC_VOL}"></audio>
{audio}
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      const cuts = {json.dumps(cuts)}, DUR = {DUR};
      // each shot: punch-in on the cut, then a slow push
      cuts.forEach((c, i) => {{
        const e = i + 1 < cuts.length ? cuts[i + 1] : DUR;
        tl.fromTo("#vwrap", {{ scale: 1.10 }}, {{ scale: 1.0, duration: 0.28, ease: "power3.out", immediateRender: false }}, c);
        tl.to("#vwrap", {{ scale: 1.05, duration: Math.max(0.1, e - c - 0.28), ease: "none" }}, c + 0.28);
        if (i > 0 && Math.abs(c - 4.5) > 0.01) {{
          tl.fromTo("#flash", {{ opacity: 0.55 }}, {{ opacity: 0, duration: 0.18, ease: "power2.out", immediateRender: false }}, c);
          tl.fromTo("#speed", {{ opacity: 1, x: 300 }}, {{ opacity: 0, x: -900, duration: 0.3, ease: "power2.in", immediateRender: false }}, c - 0.08);
        }}
      }});
      // ball hit: bigger flash + shake
      tl.fromTo("#flash", {{ opacity: 0.7 }}, {{ opacity: 0, duration: 0.22, immediateRender: false }}, {HIT});
      tl.fromTo("#punch", {{ x: -14, y: 8 }}, {{ x: 0, y: 0, duration: 0.25, ease: "elastic.out(1.2, 0.3)", immediateRender: false }}, {HIT});
      // court corners snap in
      tl.from(".cr", {{ opacity: 0, scale: 1.6, duration: 0.35, ease: "back.out(2)", stagger: 0.05 }}, 0.05);
      // cards slam in, children stagger, quick out
      for (const c of {json.dumps([dict(id=c[0], t0=c[1], t1=c[2]) for c in CARDS])}) {{
        const el = "#" + c.id + " .in";
        tl.fromTo(el, {{ opacity: 0, scale: 1.35, x: -60 }}, {{ opacity: 1, scale: 1, x: 0, duration: 0.22, ease: "back.out(2.2)" }}, c.t0);
        tl.from("#" + c.id + " .in > *", {{ x: -120, opacity: 0, duration: 0.2, ease: "power3.out", stagger: 0.07 }}, c.t0 + 0.04);
        if (c.t1 < DUR - 0.05) tl.to(el, {{ opacity: 0, x: 80, duration: 0.14, ease: "power2.in" }}, c.t1 - 0.14);
      }}
      // CTA button pulses
      if (document.querySelector("#g10")) tl.to("#g10 .btn", {{ scale: 1.06, duration: 0.25, ease: "sine.inOut", yoyo: true, repeat: 5, transformOrigin: "left center" }}, 18.6);
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
open(os.path.join(P, "index.html"), "w").write(html)
print("wrote", os.path.join(P, "index.html"), "dur", DUR, "cuts", cuts)
