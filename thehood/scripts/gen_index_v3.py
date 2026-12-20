"""Write hyperframes/index.html for v3 "aesthetic": soft crossfades (0.4 s), a slow zoom on every shot, slow-mo on 2 shots,
no on-screen text, ambient sound + very soft SFX. Edit SHOTS and re-run."""
import sys
XF = 0.4
# Film Memory grade (warm, soft, faded + light grain), as written by `hyperframes media-treatment`.
GRADE = '{&quot;preset&quot;:&quot;vintage-wash&quot;,&quot;intensity&quot;:0.72,&quot;adjust&quot;:{&quot;exposure&quot;:0.03,&quot;contrast&quot;:-0.12,&quot;highlights&quot;:-0.1,&quot;shadows&quot;:0.16,&quot;whites&quot;:-0.04,&quot;blacks&quot;:0.08,&quot;temperature&quot;:0.13,&quot;tint&quot;:0,&quot;vibrance&quot;:-0.08,&quot;saturation&quot;:-0.08},&quot;details&quot;:{&quot;vignette&quot;:0.14,&quot;vignetteMidpoint&quot;:0.5,&quot;vignetteRoundness&quot;:0,&quot;vignetteFeather&quot;:0.65,&quot;grain&quot;:0.14,&quot;grainSize&quot;:0.2,&quot;grainRoughness&quot;:0.6},&quot;effects&quot;:{&quot;blur&quot;:0,&quot;pixelate&quot;:0,&quot;chromaBleed&quot;:0,&quot;tapeDamage&quot;:0,&quot;tapeTracking&quot;:0,&quot;tapeNoise&quot;:1,&quot;tapeSpeed&quot;:0.5,&quot;filmArtifacts&quot;:0,&quot;halftone&quot;:0,&quot;halftoneSize&quot;:0,&quot;twoInkPrint&quot;:0,&quot;twoInkPrintSize&quot;:0,&quot;ascii&quot;:0,&quot;asciiSize&quot;:0.06578947368421052,&quot;asciiInvert&quot;:0,&quot;asciiStyle&quot;:0,&quot;asciiColor&quot;:1,&quot;asciiRotation&quot;:0,&quot;dither&quot;:0,&quot;ditherSize&quot;:0,&quot;bloom&quot;:0,&quot;bloomRadius&quot;:8,&quot;monoScreen&quot;:0,&quot;monoScreenSize&quot;:0,&quot;monoScreenAngle&quot;:0,&quot;monoScreenSpread&quot;:0,&quot;monoScreenShape&quot;:0,&quot;monoScreenInvert&quot;:0,&quot;scanlines&quot;:0,&quot;scanlineCount&quot;:0,&quot;scanlineSoftness&quot;:0,&quot;chromaticAberration&quot;:0,&quot;chromaticAngle&quot;:0,&quot;crtCurvature&quot;:0,&quot;digitalGlitch&quot;:0,&quot;digitalGlitchColorSplit&quot;:0,&quot;digitalGlitchLineTear&quot;:0,&quot;digitalGlitchPixelate&quot;:0,&quot;digitalGlitchBlockAmount&quot;:0,&quot;digitalGlitchBlockDisplacement&quot;:0,&quot;digitalGlitchBlockOpacity&quot;:0,&quot;digitalGlitchSpeed&quot;:0,&quot;engraving&quot;:0,&quot;engravingSpacing&quot;:0.4117647058823529,&quot;engravingMinThickness&quot;:0.2,&quot;engravingMaxThickness&quot;:0.4571428571428572,&quot;engravingAngle&quot;:0.25,&quot;engravingContrast&quot;:0.4666666666666667,&quot;engravingSharpness&quot;:0.59,&quot;engravingWave&quot;:0.2,&quot;engravingWaveFrequency&quot;:0.2222222222222222,&quot;crosshatch&quot;:0,&quot;crosshatchSpacing&quot;:0.28,&quot;crosshatchThickness&quot;:0.25,&quot;crosshatchAngle&quot;:0.25,&quot;crosshatchContrast&quot;:0.3333333333333333,&quot;crosshatchEdges&quot;:0.5,&quot;crosshatchLineWeight&quot;:0,&quot;crosshatchWave&quot;:0.33,&quot;crosshatchWaveFrequency&quot;:0.2222222222222222,&quot;kuwahara&quot;:0,&quot;kuwaharaRadius&quot;:0.14285714285714285,&quot;kuwaharaSharpness&quot;:0.3125,&quot;kuwaharaSaturation&quot;:0.5},&quot;lut&quot;:null,&quot;colorSpace&quot;:&quot;rec709&quot;}'
GQ = '"'
# id, kind, src, media-start, visible length, zoom from->to, transform-origin, volume (None = muted, ambience from AMB)
SHOTS = [
 ("s1", "v", "dance.mp4",       5.5, 1.9, (1.0, 1.08), "42% 24%", None),
 ("s2", "v", "sign.mp4",        0.7, 2.8, (1.08, 1.0), "50% 40%", None),
 ("s3", "v", "arrive_slow.mp4", 0.0, 2.86, (1.0, 1.07), "50% 45%", None),
 ("s4", "v", "mirror.mp4",      1.3, 2.7, (1.1, 1.0), "50% 30%", None),
 ("s5", "v", "walkin.mp4",      0.9, 2.6, (1.0, 1.07), "50% 50%", None),
 ("s5b", "v", "walkin.mp4",     4.0, 2.8, (1.07, 1.0), "50% 60%", None),
 ("banner", "i", "banner.jpg",  0.0, 2.6, (1.0, 1.08), "50% 40%", None),
 ("s6", "v", "court.mp4",       0.1, 2.6, (1.07, 1.0), "50% 50%", None),
 ("s7a", "v", "play.mp4",       0.5, 3.0, (1.0, 1.08), "40% 60%", 0.8),
 ("s7", "v", "play.mp4",       11.0, 3.0, (1.08, 1.0), "42% 68%", 0.8),
 ("serve", "c", "serve.html",   0.0, 2.94, None, None, None),
 ("s9", "v", "play.mp4",        7.4, 2.8, (1.0, 1.08), "30% 62%", 0.8),
 ("s10", "v", "adik_slow.mp4",  0.0, 2.86, (1.0, 1.12), "55% 33%", None),
 ("s10b", "v", "adik.mp4",      2.5, 3.0, (1.06, 1.0), "48% 25%", None),
 ("group", "c", "group.html",   0.0, 3.0, None, None, None),
 ("s12", "v", "dance.mp4",      2.0, 3.4, (1.0, 1.06), "45% 35%", None),
]
AMB = {  # Ninie: mute everything except the court ball hits -> only the serve burst gets court audio
 "serve": ("assets/audio/amb_court.wav", 0.2, 0.8)}
t, rows, amb, js = 0.0, [], [], []
starts = {}
for i, (sid, kind, src, ms, L, zoom, origin, vol) in enumerate(SHOTS):
    last = i == len(SHOTS) - 1
    dur = L if last else L + XF
    starts[sid] = (t, dur)
    z = 10 + i
    if kind == "v":
        audio = f'data-has-audio="true" data-volume="{vol}" data-fade-in="{XF if i else 0.05}" data-fade-out="{0.3 if last else XF}"' if vol else 'muted'
        rows.append(f'''      <div class="shot" id="w-{sid}" style="z-index: {z}; transform-origin: {origin}">
        <video id="{sid}" class="clip" src="assets/video/{src}" data-start="{t:.2f}" data-duration="{dur:.2f}" data-media-start="{ms}" data-track-index="{i % 2}" {audio} data-color-grading={GQ}{GRADE}{GQ} playsinline></video>
      </div>''')
        js.append(f'      tl.fromTo("#w-{sid}", {{ scale: {zoom[0]} }}, {{ scale: {zoom[1]}, duration: {dur:.2f}, ease: "sine.inOut" }}, {t:.2f});')
        target = f"#w-{sid}"
    elif kind == "i":  # still photo with the same slow zoom and grade
        rows.append(f'''      <div class="shot" id="w-{sid}" style="z-index: {z}; transform-origin: {origin}">
        <img id="{sid}" class="clip" src="assets/img/{src}" data-start="{t:.2f}" data-duration="{dur:.2f}" data-track-index="{i % 2}" data-color-grading={GQ}{GRADE}{GQ} alt="" />
      </div>''')
        js.append(f'      tl.fromTo("#w-{sid}", {{ scale: {zoom[0]} }}, {{ scale: {zoom[1]}, duration: {dur:.2f}, ease: "sine.inOut" }}, {t:.2f});')
        target = f"#w-{sid}"
    else:
        rows.append(f'      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{src}" data-start="{t:.2f}" data-duration="{dur:.2f}" data-track-index="{i % 2}" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index: {z}"></div>')
        target = f"#{sid}"
    if i:  # crossfade in over the previous shot
        js.append(f'      tl.fromTo("{target}", {{ opacity: 0 }}, {{ opacity: 1, duration: {XF}, ease: "sine.inOut" }}, {t:.2f});')
    if sid in AMB:
        a_src, a_ms, a_vol = AMB[sid]
        amb.append(f'      <audio id="amb-{sid}" src="{a_src}" data-start="{t:.2f}" data-duration="{dur:.2f}" data-media-start="{a_ms}" data-track-index="{4 + len(amb) % 2}" data-volume="{a_vol}" data-fade-in="{XF}" data-fade-out="{XF}"></audio>')
    t += L
TOTAL = t
s2 = starts["s2"][0]; sv = starts["serve"][0]; gp = starts["group"][0]
sfx = []  # no SFX in v4 (only court ball hits)
_unused = [f'      <audio id="sfx-whoosh-hook" src="assets/sfx/whoosh.mp3" data-start="{s2 + 0.2 - 0.16:.2f}" data-duration="0.575" data-track-index="3" data-volume="0.14"></audio>']
for k in range(0):
    sfx.append(f'      <audio id="sfx-click-{k+1}" src="assets/sfx/click-soft.mp3" data-start="{sv + 0.2 + k*0.42 - 0.012:.2f}" data-duration="0.366" data-track-index="3" data-volume="0.12"></audio>')
_unused.append(f'      <audio id="sfx-whoosh-group" src="assets/sfx/whoosh-low.wav" data-start="{gp + 0.15:.2f}" data-duration="0.68" data-track-index="3" data-volume="0.14"></audio>')
html = f'''<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <!--
      The Hood · Sabtu malam (9:16, {TOTAL:.2f} s), v3 "aesthetic". Generated by scripts/gen_index_v3.py.
      No on-screen text. Hook = flash-forward to the girl smiling at the mirror; the film ends just before that turn (loop).
      Soft 0.4 s crossfades, a slow zoom on every shot, smooth slow-mo on the car-park walk and adik, warm faded film grade.
      Sound: only the court ball hits (the two rally shots + court audio under the serve burst); everything else muted, no SFX, no music.
    -->
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #efe8dc; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
      .shot {{ position: absolute; inset: 0; will-change: transform, opacity; }}
      .shot video, .shot img {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; display: block; }}
      #serve, #group {{ position: absolute; inset: 0; }}
      #flash {{ position: absolute; inset: 0; z-index: 50; background: #fff8ee; opacity: 0; pointer-events: none; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL:.2f}" data-width="1080" data-height="1920">
{chr(10).join(rows)}

      <!-- Soft warm flash out of the flash-forward hook. -->
      <div id="flash"></div>


      <!-- Court sound under the serve burst (lane 4) -->
{chr(10).join(amb)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
      tl.fromTo("#flash", {{ opacity: 0 }}, {{ opacity: 0.45, duration: 0.2, ease: "sine.in" }}, {s2:.2f});
      tl.to("#flash", {{ opacity: 0, duration: 0.35, ease: "sine.out" }}, {s2 + 0.2:.2f});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open(sys.argv[1], "w").write(html)
print("total", round(TOTAL, 2), {k: (round(a, 2), round(b, 2)) for k, (a, b) in starts.items()})
