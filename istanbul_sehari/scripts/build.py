import sys;sys.path.insert(0,'scripts')
from edl import *
v=[];t=[];js=[];L=len(SHOTS)-1
for i,(s,(a,d)) in enumerate(zip(SHOTS,T)):
    tag=f'<video id="v{i}" class="clip" src="assets/clips/{s[0]}.mp4" data-start="{a}" data-duration="{d}" data-track-index="0" muted playsinline></video>'
    if i<L: v.append(tag)
    else: last=tag
    t.append(f'<div id="t{i}" class="clip cap" data-start="{a}" data-duration="{d}" data-track-index="1"><p class="jam">{s[5]}</p><p class="kata">{s[6]}</p></div>')
    if i: js.append(f'tl.to("#bg",{{backgroundColor:"{s[7]}",duration:.5,ease:"sine.inOut"}},{round(a-.1,3)});')
E0=T[L][0]
js.append(f'tl.fromTo("#penuh",{{clipPath:"inset(440px 108px 300px 108px round 28px)"}},{{clipPath:"inset(0px 0px 0px 0px round 0px)",duration:1.3,ease:"power2.inOut"}},{E0+.35});')
js.append(f'tl.fromTo("#shade",{{opacity:0}},{{opacity:1,duration:1,ease:"sine.inOut"}},{E0+.5});')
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
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
      #bg {{ position: absolute; inset: 0; background-color: {SHOTS[0][7]}; }}
      #win {{ position: absolute; left: 108px; top: 440px; width: 864px; height: 1180px; border-radius: 28px; overflow: hidden; }}
      #win video {{ position: absolute; left: 0; top: 0; width: 864px; height: 1180px; object-fit: cover; }}
      #penuh, #shade, #out {{ position: absolute; inset: 0; }}
      #penuh video {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      #shade {{ opacity: 0; background: linear-gradient(180deg, rgba(25,28,48,.5) 0%, rgba(25,28,48,.5) 20%, rgba(25,28,48,0) 40%); }}
      #out {{ opacity: 0; background: #1b2036; z-index: 9; }}
      .cap {{ position: absolute; left: 108px; width: 864px; top: 244px; text-align: center; font-family: "Outfit Memori", sans-serif; font-weight: 500; color: #33231a; }}
      .jam {{ font-size: 92px; line-height: 1; letter-spacing: -.03em; }}
      .kata {{ font-size: 54px; line-height: 1.15; margin-top: 8px; }}
      #t{L-1}, #t{L} {{ color: #fff3dc; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <div id="bg"></div>
      <div id="win">
      {J.join(v)}
      </div>
      <div id="penuh">{last}</div>
      <div id="shade"></div>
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
print(TOTAL)
