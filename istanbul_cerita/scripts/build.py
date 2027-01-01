# GAYA=A (highlight, atas) atau GAYA=D (subtitle filem, bawah)
import os,re,sys;sys.path.insert(0,'scripts')
from edl import *
A=os.environ.get("GAYA","A")=="A"
mark=lambda x: re.sub(r"\*(.+?)\*",r"<b>\1</b>" if A else r"\1",x)
CAP=("top: 270px; font-size: 86px; font-weight: 700; letter-spacing: -.02em; color: #fff6e6; text-shadow: 0 3px 6px rgba(25,12,4,.6), 0 0 30px rgba(25,12,4,.5);" if A else
 "top: 1400px; font-size: 68px; font-weight: 500; letter-spacing: -.005em; color: #ffe9a8; text-shadow: 0 0 4px #1c0f05, 0 3px 8px rgba(20,10,4,.9), 0 0 26px rgba(20,10,4,.6);")
SHADE=("linear-gradient(180deg, rgba(30,18,10,.30) 0%, rgba(30,18,10,.42) 17%, rgba(30,18,10,0) 34%)" if A else
 "linear-gradient(180deg, rgba(30,18,10,0) 62%, rgba(30,18,10,.42) 77%, rgba(30,18,10,0) 93%)")
v=[];t=[];js=[];n=0
for i,(s,(a,d)) in enumerate(zip(SHOTS,T)):
    dd=min(d,TOTAL-a)
    v.append(f'<div class="w" id="w{i}"><video id="v{i}" class="clip" src="assets/clips/{s[0]}.mp4" data-start="{a}" data-duration="{round(dd,4)}" data-track-index="0" muted playsinline></video></div>')
    for o,l,*ls in s[6]:
        n+=1; b=round(a+o,3); last=i==len(SHOTS)-1
        t.append(f'<div id="t{n}" class="clip cap" data-start="{b}" data-duration="{round(min(l,TOTAL-b)-.02,3)}" data-track-index="1"><p id="p{n}">{"<br>".join(mark(x) for x in ls)}</p></div>')
        js.append(f'tl.fromTo("#p{n}",{{opacity:0}},{{opacity:1,duration:{.6 if last else .12},ease:"sine.out"}},{b});')
js.append(f'tl.fromTo("#w{len(SHOTS)-1}",{{scale:1}},{{scale:1.05,duration:5,ease:"none"}},{T[-1][0]});')
if A: js.append(f'tl.fromTo("#dusk",{{opacity:0}},{{opacity:1,duration:1,ease:"sine.inOut"}},{T[-1][0]+.9});')
at={s[0]:x[0] for s,x in zip(SHOTS,T)}
js.append(f'tl.set("#shade",{{opacity:1}},0);tl.set("#shade",{{opacity:0}},{at["camar"]});tl.set("#shade",{{opacity:1}},{at["cam4"]});tl.set("#shade",{{opacity:0}},{at["akhir"]});tl.to("#shade",{{opacity:.6,duration:1}},{at["akhir"]+.9});')
js.append(f'tl.fromTo("#out",{{opacity:0}},{{opacity:1,duration:.8,ease:"sine.in"}},{TOTAL-.82});')
J="\n      "
open('index.html','w').write(f'''<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Outfit Memori"; src: url("assets/fonts/outfit-latin-500-normal.woff2") format("woff2"); font-weight: 500; }}
      @font-face {{ font-family: "Outfit Memori"; src: url("assets/fonts/outfit-latin-700-normal.woff2") format("woff2"); font-weight: 700; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #1c1410; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
      .w {{ position: absolute; inset: 0; }}
      .w video {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      #shade {{ position: absolute; inset: 0; z-index: 40; background: {SHADE}; }}
      #dusk {{ position: absolute; inset: 0; z-index: 41; opacity: 0; background: linear-gradient(180deg, rgba(58,34,22,.22) 0%, rgba(58,34,22,.16) 25%, rgba(58,34,22,0) 45%); }}
      .cap {{ position: absolute; left: 120px; width: 768px; z-index: 50; text-align: center; font-family: "Outfit Memori", sans-serif; line-height: 1.14; {CAP} text-wrap: balance; }}
      .cap b {{ font-weight: 700; color: #ffd34d; }}
      #out {{ position: absolute; inset: 0; z-index: 60; opacity: 0; background: #1c1410; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      {J.join(v)}
      <div id="shade"></div><div id="dusk"></div>
      {J.join(t)}
      <div id="out"></div>
      <audio id="bunyi" src="assets/audio.m4a" data-start="0" data-duration="{TOTAL}" data-track-index="2" data-volume="1"></audio>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {J.join(js)}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
''')
print(TOTAL,[(s[0],a) for s,(a,d) in zip(SHOTS,T)])
