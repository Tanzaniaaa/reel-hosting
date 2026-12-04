"""Post look for grade.txt (pure python, no bpy). make_captions(look=...) appends it automatically."""
LOOKS = {
    'night':  "colorbalance=rs=-0.03:bs=0.06:bm=0.03,eq=contrast=1.14:saturation=0.9:gamma=0.9",
    'horror': "colorbalance=rs=-0.03:gs=0.02:bs=0.04:rh=0.04,eq=contrast=1.18:saturation=0.75:gamma=0.88",
    'warm':   "colorbalance=rs=0.08:gs=0.03:bs=-0.06:rh=0.05,eq=contrast=1.08:saturation=1.08",
    'neon':   "colorbalance=rs=0.06:bs=0.12:gh=-0.04,eq=contrast=1.15:saturation=1.25",
    # THE PAGE LOOK (documentary diorama): teal shadows, amber highlights, low saturation. Use this for every reel.
    'case':   "colorbalance=rs=-0.05:gs=0.0:bs=0.07:rm=0.02:bm=0.0:rh=0.07:gh=0.03:bh=-0.05,eq=contrast=1.16:saturation=0.74:gamma=0.92",
    'day':    "eq=contrast=1.06:saturation=1.1",
}
def cinema_grade(style='case', bloom=0.32, vignette=True, grain=6):
    """filter string: look + bloom (glow on bright things: windows, neon, beams) + vignette + film grain"""
    parts = ['format=gbrp', LOOKS.get(style, LOOKS['day'])]
    if vignette: parts.append("vignette=angle=PI/3.6" if style == "case" else "vignette=angle=PI/4.5")
    if grain: parts.append(f"noise=alls={grain}:allf=t")
    g = ','.join(parts)
    if bloom:
        g += (f",format=gbrp,split[cA][cB];[cB]curves=all='0/0 0.6/0.05 1/1',gblur=sigma=28[cBl];"
              f"[cA][cBl]blend=all_mode=screen:all_opacity={bloom},format=yuv420p")
    else:
        g += ",format=yuv420p"
    return g

