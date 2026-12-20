"""Write compositions/captions.html from the caption list below (1-4 words per group).
pos: 'low' = bottom band (bottom edge y=1240), 'high' = top band (top y=330) for shots where a face sits low."""
import sys, html
CAPS = [  # start, end, text (*word* = lime highlight), pos
    (3.75, 5.62, "Malam *minggu* kami", "low"),
    (5.85, 7.20, "Semua dah *ready*", "low"),
    (7.20, 8.62, "jom masuk!", "low"),
    (8.85, 10.15, "Tapi *selfie* dulu", "low"),
    (10.15, 11.42, "baru sah", "low"),
    (11.65, 12.95, "Wah, *besarnya*", "low"),
    (12.95, 14.32, "tempat ni", "low"),
    (17.15, 18.55, "Okay, *game on*", "high"),
    (18.55, 20.12, "semua serius!", "high"),
    (23.00, 24.40, "Rally *laju* gila", "high"),
    (24.40, 25.78, "tak sempat kelip", "high"),
    (26.00, 27.30, "Yang kecik pulak…", "low"),
    (27.30, 28.58, "jadi *juri*", "low"),
    (32.00, 33.50, "Tapi last-last…", "low"),
    (33.50, 35.18, "dia paling *happy*", "low"),
    (35.40, 36.50, "Korang pernah cuba?", "low"),
    (36.50, 37.60, "*Komen* bawah!", "low"),
]
def fmt(t):
    out, hl = [], False
    for part in t.split("*"):
        if part: out.append(f"<em>{html.escape(part)}</em>" if hl else html.escape(part))
        hl = not hl
    return "".join(out)
groups, js = [], []
for i, (s, e, t, pos) in enumerate(CAPS, 1):
    assert 1 <= len(t.replace("*", "").split()) <= 4, t
    groups.append(f'    <div id="cap{i}" class="clip cap {pos}" data-start="{s:.2f}" data-duration="{e - s:.2f}"><span class="pill">{fmt(t)}</span></div>')
    js.append(f'    tl.fromTo("#cap{i} .pill", {{ opacity: 0, scale: 0.9 }}, {{ opacity: 1, scale: 1, duration: 0.14, ease: "expo.out" }}, {s:.2f});')
    js.append(f'    tl.to("#cap{i} .pill", {{ opacity: 0, duration: 0.08, ease: "power2.in" }}, {e - 0.08:.2f});')
    js.append(f'    tl.set("#cap{i} .pill", {{ opacity: 0 }}, {e:.2f});')
out = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    /* TikTok/Reels/Shorts safe: x 120-780 under y 840, text never on a face. */
    .cap {{ position: absolute; left: 120px; width: 660px; text-align: center; overflow: visible; }}
    .cap.low {{ bottom: 680px; }}
    .cap.high {{ top: 330px; }}
    .pill {{
      display: inline-block; padding: 12px 26px 14px; border-radius: 20px; background: rgba(10, 42, 32, 0.9);
      font-family: "Outfit", sans-serif; font-weight: 800; font-size: 54px; line-height: 1.1; color: #fff; letter-spacing: -0.005em;
      box-shadow: 0 8px 22px rgba(0, 0, 0, 0.25); white-space: nowrap;
    }}
    .pill em {{ font-style: normal; color: #d8f23e; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920">
{chr(10).join(groups)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
    window.__timelines["captions"] = tl;
  </script>
</template>
"""
open(sys.argv[1], "w").write(out)
print(len(CAPS), "caption groups")
