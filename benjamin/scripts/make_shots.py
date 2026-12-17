"""Shot list for the Benjamin video: source in/out, zoom + focus point (kept on faces), optional punch-in.
Output times are cumulative and frame-quantised (30 fps)."""
import json, sys
FPS = 30
# clip, in, out, zoom(start,end), ox, oy (focus %), punch (seconds into the shot, or None), note
SH = [
 ("clip06", 0.90, 3.40, (1.55, 1.62), 47, 57, None, "HOOK Benjamin alone on stage: Hi Mommy Hi Daddy"),
 ("clip06", 3.40, 6.30, (1.22, 1.28), 45, 58, None, "MC + teacher join, Benjamin again, okay bye"),
 ("clip06", 6.30, 9.95, (1.12, 1.18), 52, 66, 1.9, "walks off, MC: dia nak buat catwalk lagi / okay bye"),
 ("clip05", 0.80, 4.30, (1.00, 1.08), 50, 38, None, "Mommy filming the stage"),
 ("clip05", 7.20, 11.00, (1.12, 1.18), 38, 55, None, "kids on stage, prize giving"),
 ("clip04", 8.60, 12.00, (1.10, 1.16), 55, 55, None, "Mommy hugs Benjamin"),
 ("clip04", 12.60, 15.60, (1.12, 1.18), 40, 62, None, "Mommy + Benjamin by the stage"),
 ("clip03", 0.80, 3.80, (1.35, 1.42), 42, 58, None, "playing with the Spiderman balloon"),
 ("clip03", 4.20, 7.80, (1.10, 1.16), 55, 40, 1.8, "Mommy laughing"),
 ("clip03", 8.20, 11.80, (1.04, 1.10), 50, 35, None, "Benjamin close-up"),
 ("clip02", 12.00, 16.00, (1.08, 1.14), 40, 58, 2.0, "with the graduates"),
 ("clip02", 26.00, 29.40, (1.08, 1.14), 40, 40, None, "Daddy filming"),
 ("clip02", 29.60, 32.80, (1.06, 1.12), 45, 45, None, "Daddy kneels for the shot"),
 ("clip02", 36.40, 40.40, (1.08, 1.14), 58, 55, 2.0, "group pose"),
 ("clip01", 0.00, 4.00, (1.06, 1.12), 45, 45, None, "song: little kid / Mommy photographing"),
 ("clip01", 4.00, 7.70, (1.04, 1.10), 50, 45, None, "song: ready to fly / this isn't goodbye"),
]
END_HOLD = 2.6   # freeze on the last frame under the end card
out, t = [], 0
for c, a, b, z, ox, oy, p, note in SH:
    n = round(b * FPS) - round(a * FPS)
    d = n / FPS
    out.append(dict(clip=c, **{"in": a}, out=b, frames=n, t0=round(t, 4), t1=round(t + d, 4), zoom=list(z), ox=ox, oy=oy,
                    punch=(round(t + p, 4) if p else None), note=note))
    t += d
json.dump(dict(fps=FPS, end_hold=END_HOLD, dur=round(t + END_HOLD, 4), shots=out), open(sys.argv[1], "w"), indent=1)
for s in out: print(f"{s['t0']:6.2f}-{s['t1']:6.2f} {s['clip']} {s['in']:5.2f}-{s['out']:5.2f}  {s['note']}")
print("total", round(t + END_HOLD, 2))
