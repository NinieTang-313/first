"""Edit decision list for 'Date berdua dengan Alya' (9:16, ~90s).
Each beat = list of audio pieces (src, t0, t1) in source seconds; output order = list order.
Audio is always the phone/own-clip audio (cleanest mic). Video is chosen per shot in build_shots.py:
  vid="sync"      -> same clip at the same time (multicam: may switch to the action-cam angle)
  vid=[...]       -> explicit visuals laid over the audio (L-cut), e.g. photos
  ambient=x       -> no speech, natural sound at gain x
pill = motion-graphic label shown at the start of the beat (its words are never repeated in subtitles).
"""
BEATS = [
    # 1 HOOK (H2) - cliffhanger: we cut before the reveal, the reveal comes at the end of the unboxing
    dict(id="hook", a=[("v07", 87.87, 92.22), ("v07", 96.06, 98.79)], vid="sync", angles=["own", "own"],
         pill=dict(text="The moment of truth", emoji="✨", hide_words=["the", "moment", "of", "truth."])),
    # 2 Opening line, restaurant selfie
    dict(id="intro", a=[("v02", 0.87, 4.47)], vid="sync",
         pill=dict(text="Date berdua", emoji="💕", sub="Mommy & Alya", hide_words=["berdua."])),
    dict(id="sushi", a=[("v02", 4.40, 6.69), ("v02", 8.10, 10.62)], vid="sync"),
    # 3 Juice + food
    dict(id="juice", a=[("v02", 21.01, 23.67)], vid="sync"),
    dict(id="try", a=[("v06", 3.82, 4.68), ("v06", 8.44, 11.89)], vid="sync"),
    dict(id="tunggu", a=[("v03", 9.01, 11.45), ("v03", 13.19, 16.38)], vid="sync"),
    # 4 KL East Mall + toy store photos, mum's narration from the home intro (L-cut)
    dict(id="store", a=[("v01", 0.00, 10.75)],
         vid=[("v13.jpg", 3.7), ("v12.jpg", 3.4), ("v11.jpg", None)],
         pill=dict(text="KL East Mall", emoji="📍", hide_words=["KL", "Ismall."], dur=3.7)),
    # 5 Sports store (no speech; car shot dropped: only the car door is visible)
    dict(id="boxing", a=[("v14", 1.00, 4.60)], vid="sync", ambient=0.35, zoom=1.5, focus=[400, 1000],
         pill=dict(text="Alya the boxer", emoji="🥊", hide_words=[])),
    # 6 Home: why the toy (reward) + who unboxes first
    dict(id="excited", a=[("v01", 19.78, 22.41)], vid="sync"),
    dict(id="reward", a=[("v01", 32.17, 41.92)], vid="sync"),
    dict(id="siapa", a=[("v01", 11.20, 13.41), ("v01", 14.80, 17.39)], vid="sync"),
    # 7 Unboxing
    dict(id="u1", a=[("v01", 186.18, 188.95)], vid="sync", angles=["own"],
         pill=dict(text="Unboxing time", emoji="🥚", hide_words=[])),
    dict(id="u2", a=[("v01", 267.62, 272.69)], vid="sync"),
    dict(id="u3", a=[("v07", 20.35, 23.40)], vid="sync", angles=["cam"]),
    dict(id="u4", a=[("v07", 69.48, 71.15), ("v07", 72.63, 73.41), ("v07", 74.62, 75.95), ("v07", 76.40, 78.95)], vid="sync", angles=["own"] * 4),
    dict(id="u5", a=[("v07", 92.60, 94.10), ("v07", 99.03, 100.20), ("v07", 102.81, 107.58)], vid="sync", angles=["own", "cam", "own"]),
    dict(id="u6", a=[("v07", 266.24, 269.79), ("v07", 281.52, 284.06)], vid="sync", angles=["own", "own"]),
    # 8 Ending (no end text, per Ninie: option C)
    dict(id="end", a=[("v07", 306.15, 308.72)], vid="sync", tail=0.6, angles=["own"]),
]

# multicam: action-cam (v10/v08) time = phone time + offset, measured by audio cross-correlation
CAM = {
    "v01": [((78.0, 288.0), "v10", -77.805), ((322.0, 443.0), "v10", -74.860)],
    "v07": [((0.0, 355.0), "v10", 409.329)],
}

# action-cam stretches that must never be used (camera was pointed at Iris in another room)
CAM_EXCLUDE = {"v10": [(466.0, 493.0)]}
