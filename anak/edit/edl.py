"""Edit decision list for 'Date berdua dengan Alya' v3 (9:16, videos only).
v3 rules (Ninie's review of v2): whole sentences only - a piece starts and ends at a sentence boundary, long pauses are
tightened automatically in edit/pieces.py (cuts always land in silence); chronological order; nothing where mum scolds or
nags (Sofia, "jangan kacau", "songeh", "lamanya", messy hair, "kena terkejut"), no "tunggu makanan" line.
Each beat = list of audio pieces (src, t0, t1) in source seconds; output order = list order.
  vid="sync"   -> same clip at the same time (multicam: the Lumos camera angle is preferred when Alya's face is sharp there)
  angles=[...] -> force "own"/"cam" per piece;  vshift -> picture offset;  fit -> whole landscape frame over a blur
  ambient=x    -> no speech, natural sound
  pill         -> motion-graphic label; at_src = (src, t) to start it at that source moment
"""
BEATS = [
    # ---------------- HOOK (H2): cliffhanger, answered in the final round ----------------
    dict(id="hook", a=[("v07", 87.40, 98.88)], vid="sync", angles=["own"],
         pill=dict(text="The moment of truth", emoji="✨", at_src=("v07", 88.9), dur=3.0)),
    # ---------------- RESTAURANT ----------------
    dict(id="intro", a=[("v02", 0.87, 6.69), ("v02", 8.10, 10.62)], vid="sync",
         pill=dict(text="Date berdua", emoji="💕", sub="Mommy & Alya")),
    dict(id="juice", a=[("v02", 21.01, 23.67)], vid="sync"),
    dict(id="try", a=[("v06", 3.82, 4.95), ("v06", 8.44, 12.18)], vid="sync"),
    dict(id="dish", a=[("v04", 0.00, 8.45)], vid="sync", pill=dict(text="Tako wasabi", emoji="🐙", at_src=("v04", 4.0), dur=2.2)),
    dict(id="natto", a=[("v02", 89.43, 91.08), ("v02", 92.17, 93.84), ("v02", 99.99, 101.65), ("v02", 104.74, 107.34),
                        ("v02", 111.71, 113.10), ("v02", 113.76, 115.21)], vid="sync",
         pill=dict(text="Berani tak?", emoji="😝")),
    dict(id="nyam", a=[("v02", 140.00, 143.00), ("v02", 262.20, 265.60), ("v02", 473.00, 478.60)], vid="sync", ambient=0.35,
         pill=dict(text="Nyam nyam", emoji="😋")),
    # ---------------- SPORTS STORE ----------------
    dict(id="boxing", a=[("v14", 1.00, 4.60)], vid="sync", ambient=0.35, zoom=1.5, focus=[400, 1000],
         pill=dict(text="Alya the boxer", emoji="🥊")),
    # ---------------- HOME: mum tells the story (one take), then who goes first ----------------
    dict(id="home", a=[("v01", 0.00, 22.33), ("v01", 32.86, 41.80)], vid="sync",
         pill=[dict(text="KL East Mall", emoji="📍", dur=3.7), dict(text="Hadiah untuk Alya", emoji="🎁", at_src=("v01", 33.0), dur=3.0)]),
    dict(id="wait", a=[("v01", 47.27, 49.98)], vid="sync"),
    dict(id="struggle", a=[("v01", 153.00, 158.50)], vid="sync", ambient=0.5, pill=dict(text="Susahnya nak buka", emoji="😤")),
    # ---------------- ROUND 1 ----------------
    dict(id="r1", a=[("v01", 181.77, 189.21)], vid="sync", pill=dict(text="Round 1", emoji="🥚", sub="Unboxing time")),
    dict(id="stiker", a=[("v01", 192.72, 199.20)], vid="sync"),
    dict(id="show", a=[("v01", 200.34, 207.45), ("v01", 218.96, 223.65)], vid="sync"),
    dict(id="lock", a=[("v01", 262.00, 272.69)], vid="sync"),
    # ---------------- ROUND 2 ----------------
    dict(id="r2", a=[("v01", 326.98, 329.92), ("v01", 338.42, 341.41)], vid="sync", pill=dict(text="Round 2", emoji="🥚")),
    # ---------------- ROUND 3 ----------------
    dict(id="r3", a=[("v01", 417.85, 422.35), ("v01", 425.36, 434.30)], vid="sync", pill=dict(text="Round 3", emoji="🥚")),
    # the phone had stopped: Lumos camera sound and picture
    dict(id="bead", a=[("v10", 370.87, 376.95), ("v10", 388.84, 392.06)], vid="sync", vshift=[-1.5, 0.0], fit=[False, True]),
    # ---------------- FINAL ROUND: the big egg ----------------
    dict(id="u4", a=[("v07", 69.00, 77.80)], vid="sync", pill=dict(text="Final round", emoji="🦄")),
    dict(id="big", a=[("v07", 92.30, 107.30)], vid="sync"),
    dict(id="tear", a=[("v07", 116.97, 124.78)], vid="sync"),
    dict(id="whoa", a=[("v07", 179.99, 186.94), ("v07", 190.56, 194.42)], vid="sync", angles=["own", "own"]),
    dict(id="what", a=[("v07", 216.02, 224.49), ("v07", 246.90, 249.89)], vid="sync"),
    dict(id="reaction", a=[("v07", 281.52, 284.06)], vid="sync"),
    dict(id="kitchen", a=[("v07", 287.30, 296.55)], vid="sync", angles=["own"]),
    dict(id="end", a=[("v07", 306.15, 308.72)], vid="sync"),
    # mum's closing line (no end text: option C)
    dict(id="outro", a=[("v07", 403.47, 409.23)], vid="sync", tail=0.6, angles=["own"]),
]
# edges that were set by hand (the next sound follows immediately; do not move them)
KEEP = {("intro", 0, "out"), ("intro", 1, "in"), ("end", 0, "out"), ("home", 0, "out"), ("home", 1, "in"), ("bead", 1, "out"), ("hook", 0, "out")}

# multicam: action-cam (v10/v08) time = phone time + offset, measured by audio cross-correlation
CAM = {
    "v01": [((78.0, 288.0), "v10", -77.805), ((322.0, 443.0), "v10", -74.860)],
    "v07": [((0.0, 355.0), "v10", 409.329)],
}

# action-cam stretches that must never be used (camera was pointed at Iris in another room)
CAM_EXCLUDE = {"v10": [(466.0, 493.0)]}
