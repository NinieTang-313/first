#!/usr/bin/env python3
"""Jana index.html daripada shots.txt. Tukar teks dalam TEXT, kemudian run semula."""
shots=[l.split() for l in open('scripts/shots.txt') if l.strip()]
TOTAL=22
# id, mula, tamat, kedudukan, baris
TEXT=[("t1",0.0,1.6,"big",["Istanbul","2026"]),
 ("t2",1.8,3.8,"",["some places"]),
 ("t3",3.95,5.45,"",["stay with you"]),
 ("t4",15.95,17.4,"",["thank you, 2026"]),
 ("t5",18.9,21.95,"",["see you again,","Istanbul"])]
# TANPA_TEKS=1 python3 scripts/build.py -> versi tanpa tulisan
import os
NOTEXT=bool(os.environ.get("TANPA_TEKS"))
if NOTEXT: TEXT=[]
v=[];js=[]
for i,(n,_,_,_,a,b) in enumerate(shots):
    a,b=float(a),float(b); st=0 if i==0 else round(a-.25,3); en=min(TOTAL,b+.15); d=round(en-st,3)
    v.append(f'      <div class="w" id="w{i+1}" style="z-index:{i+1}"><video id="v{i+1}" class="clip" src="assets/clips/{n}.mp4" data-start="{st}" data-duration="{d}" data-track-index="{i%2}" muted playsinline></video></div>')
    if i: js.append(f'tl.fromTo("#w{i+1}",{{opacity:0}},{{opacity:1,duration:.28,ease:"sine.inOut"}},{st});')
    z=(1.0,1.04)
    js.append(f'tl.fromTo("#w{i+1}",{{scale:{z[0]}}},{{scale:{z[1]},duration:{d},ease:"none",immediateRender:false}},{st});')
t=[]
for id,a,b,pos,ls in TEXT:
    t.append(f'      <div id="{id}" class="clip cap {pos}" data-start="{a}" data-duration="{round(b-a,3)}" data-track-index="3"><div class="in">'+''.join(f'<span>{l}</span>' for l in ls)+'</div></div>')
    if a>0: js.append(f'tl.fromTo("#{id} .in",{{opacity:0}},{{opacity:1,duration:.35,ease:"sine.out"}},{a});')
    if b<21: js.append(f'tl.fromTo("#{id} .in",{{opacity:1}},{{opacity:0,duration:.25,ease:"sine.in",immediateRender:false}},{round(b-.28,3)});')
if not NOTEXT: js.append('tl.fromTo("#dusk",{opacity:0},{opacity:1,duration:1,ease:"sine.inOut"},18.2);')
js.append('tl.fromTo("#out",{opacity:0},{opacity:1,duration:.7,ease:"sine.in"},21.25);')
NL="\n"
open('index.html','w').write(f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Outfit Memori"; src: url("assets/fonts/outfit-latin-500-normal.woff2") format("woff2"); font-style: normal; font-weight: 500; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #1c1410; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
      .w {{ position: absolute; inset: 0; }}
      .w video {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      #vig {{ position: absolute; inset: 0; z-index: 40; background: radial-gradient(ellipse 75% 70% at 50% 48%, rgba(40,22,10,0) 55%, rgba(40,22,10,.38) 100%); }}
      #dusk {{ position: absolute; inset: 0; z-index: 41; opacity: 0; background: linear-gradient(180deg, rgba(58,34,22,.42) 0%, rgba(58,34,22,.3) 25%, rgba(58,34,22,0) 45%); }}
      .cap {{ position: absolute; left: 120px; width: 768px; top: 312px; z-index: 50; text-align: center; color: #fff6e6;
        font-family: "Outfit Memori", sans-serif; font-weight: 500; font-size: 92px; letter-spacing: -.01em; line-height: 1.15;
        text-shadow: 0 2px 4px rgba(25,12,4,.55), 0 4px 18px rgba(25,12,4,.55), 0 0 48px rgba(25,12,4,.45); }}
      .cap span {{ display: block; }}
      .big span:first-child {{ font-size: 140px; line-height: 1; }}
      .big span:last-child {{ font-size: 92px; }}
      #out {{ position: absolute; inset: 0; z-index: 60; opacity: 0; background: #1c1410; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{NL.join(v)}
      <div id="vig"></div>
      <div id="dusk"></div>
{NL.join(t)}
      <div id="out"></div>
      <audio id="lagu" src="assets/lagu.m4a" data-start="0" data-duration="21.9" data-track-index="5" data-volume="0.72"></audio>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {(NL+"      ").join(js)}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
''')
