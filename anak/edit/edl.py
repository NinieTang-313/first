"""Edit decision list for 'Date berdua dengan Alya' v2 (9:16, ~4 min, videos only - no photos).
Each beat = list of audio pieces (src, t0, t1) in source seconds; output order = list order.
Audio is always the own-clip audio (phone; the action cam only where the phone was not recording).
  vid="sync"   -> same clip at the same time (multicam: may switch to the action-cam angle)
  angles=[...] -> force "own"/"cam" per piece
  vshift=x     -> picture taken x seconds later (negative = earlier) than the sound (only for a cutaway with no lips)
  ambient=x    -> no speech, natural sound (quiet)
  pill         -> motion-graphic label (its words are never repeated in subtitles); at = seconds into the beat
"""
BEATS = [
    # ---------------- HOOK (H2): cliffhanger, the answer comes in the final round ----------------
    dict(id="hook", a=[("v07", 87.87, 92.22), ("v07", 96.06, 98.79)], vid="sync", angles=["own", "own"],
         pill=dict(text="The moment of truth", emoji="✨")),
    # ---------------- RESTAURANT ----------------
    dict(id="intro", a=[("v02", 0.87, 4.47)], vid="sync",
         pill=dict(text="Date berdua", emoji="💕", sub="Mommy & Alya")),
    dict(id="sushi", a=[("v02", 4.40, 6.69), ("v02", 8.10, 10.62)], vid="sync"),
    dict(id="juice", a=[("v02", 21.01, 23.67)], vid="sync"),
    dict(id="try", a=[("v06", 3.82, 4.68), ("v06", 8.44, 11.89)], vid="sync"),
    dict(id="tunggu", a=[("v03", 9.01, 11.45), ("v03", 13.19, 16.38)], vid="sync"),
    dict(id="dish", a=[("v04", 0.00, 3.73), ("v04", 7.20, 8.45)], vid="sync",
         pill=dict(text="Tako wasabi", emoji="🐙", at=3.75, dur=1.3)),
    dict(id="natto", a=[("v02", 89.43, 91.08), ("v02", 92.17, 93.84), ("v02", 99.99, 101.65), ("v02", 104.74, 107.34),
                        ("v02", 111.71, 113.10), ("v02", 113.76, 115.21)], vid="sync",
         pill=dict(text="Berani tak?", emoji="😝")),
    dict(id="nyam", a=[("v02", 140.00, 143.00), ("v02", 262.20, 265.60), ("v02", 473.00, 478.60)], vid="sync", ambient=0.35,
         pill=dict(text="Nyam nyam", emoji="😋")),
    # ---------------- MALL ----------------
    dict(id="store", a=[("v01", 0.00, 10.75)], vid="sync", pill=dict(text="KL East Mall", emoji="📍", dur=3.7)),
    dict(id="boxing", a=[("v14", 1.00, 4.60)], vid="sync", ambient=0.35, zoom=1.5, focus=[400, 1000],
         pill=dict(text="Alya the boxer", emoji="🥊")),
    # ---------------- HOME: why the egg, who goes first ----------------
    dict(id="excited", a=[("v01", 19.78, 22.41)], vid="sync"),
    dict(id="reward", a=[("v01", 32.17, 41.92)], vid="sync", pill=dict(text="Hadiah untuk Alya", emoji="🎁", dur=3.0)),
    dict(id="siapa", a=[("v01", 11.20, 13.41), ("v01", 14.80, 17.39)], vid="sync"),
    dict(id="wait", a=[("v01", 47.27, 49.98), ("v01", 62.53, 65.96), ("v01", 72.00, 75.56)], vid="sync"),
    dict(id="struggle", a=[("v01", 153.00, 158.50)], vid="sync", ambient=0.5, pill=dict(text="Susahnya nak buka", emoji="😤")),
    # ---------------- ROUND 1 ----------------
    dict(id="r1", a=[("v01", 181.77, 182.91), ("v01", 184.53, 189.21)], vid="sync", angles=["own", "own"],
         pill=dict(text="Round 1", emoji="🥚", sub="Unboxing time")),
    dict(id="stiker", a=[("v01", 192.72, 194.19), ("v01", 195.46, 199.20)], vid="sync"),
    dict(id="show", a=[("v01", 200.34, 207.45), ("v01", 218.96, 223.65)], vid="sync"),
    dict(id="hurry", a=[("v01", 238.95, 240.20), ("v01", 241.93, 244.99)], vid="sync"),
    dict(id="lock", a=[("v01", 262.00, 266.70), ("v01", 267.62, 272.69), ("v01", 277.61, 280.39)], vid="sync"),
    # ---------------- ROUND 2 ----------------
    dict(id="r2", a=[("v01", 326.98, 329.92), ("v01", 338.42, 341.41)], vid="sync", pill=dict(text="Round 2", emoji="🥚")),
    dict(id="hair", a=[("v01", 396.53, 402.10), ("v01", 402.64, 405.75), ("v01", 408.44, 410.27)], vid="sync", angles=["own"] * 3,
         pill=dict(text="Hair check", emoji="💇")),
    # ---------------- ROUND 3 ----------------
    dict(id="r3", a=[("v01", 417.85, 422.35), ("v01", 425.36, 428.52), ("v01", 431.91, 434.30)], vid="sync",
         pill=dict(text="Round 3", emoji="🥚")),
    # the phone had stopped: action-cam sound and picture
    dict(id="bead", a=[("v10", 370.87, 376.95), ("v10", 388.84, 392.06)], vid="sync", vshift=[-1.5, 0.0], fit=[False, True]),
    # ---------------- FINAL ROUND: the big egg ----------------
    dict(id="u3", a=[("v07", 20.35, 23.40)], vid="sync", angles=["cam"], pill=dict(text="Final round", emoji="🦄")),
    dict(id="u4", a=[("v07", 69.48, 71.15), ("v07", 72.63, 73.41), ("v07", 74.62, 75.95), ("v07", 76.40, 78.95)], vid="sync", angles=["own"] * 4),
    dict(id="u5", a=[("v07", 92.60, 94.10), ("v07", 99.03, 100.20), ("v07", 102.81, 107.58)], vid="sync", angles=["own", "cam", "own"]),
    dict(id="tear", a=[("v07", 116.97, 124.78)], vid="sync"),
    dict(id="whoa", a=[("v07", 170.14, 171.93), ("v07", 179.99, 181.07), ("v07", 184.06, 186.94), ("v07", 190.56, 194.42)], vid="sync"),
    dict(id="what", a=[("v07", 216.02, 219.30), ("v07", 221.33, 224.49), ("v07", 242.15, 244.69), ("v07", 246.90, 249.89)], vid="sync", angles=["own"] * 4),
    dict(id="jangan", a=[("v07", 251.07, 257.05)], vid="sync"),
    dict(id="u6", a=[("v07", 266.24, 269.79), ("v07", 281.52, 284.06)], vid="sync", angles=["own", "own"]),
    dict(id="kitchen", a=[("v07", 287.30, 290.12), ("v07", 292.04, 296.55)], vid="sync"),
    dict(id="end", a=[("v07", 306.15, 308.72)], vid="sync", angles=["own"]),
    # mum's closing line (no end text: option C)
    dict(id="outro", a=[("v07", 403.47, 409.23)], vid="sync", tail=0.6, angles=["own"]),
]

# multicam: action-cam (v10/v08) time = phone time + offset, measured by audio cross-correlation
CAM = {
    "v01": [((78.0, 288.0), "v10", -77.805), ((322.0, 443.0), "v10", -74.860)],
    "v07": [((0.0, 355.0), "v10", 409.329)],
}

# action-cam stretches that must never be used (camera was pointed at Iris in another room)
CAM_EXCLUDE = {"v10": [(466.0, 493.0)]}
