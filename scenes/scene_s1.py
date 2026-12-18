"""s1 — Ingress is inbound. Egress is outbound. The two directions on one boundary."""
from kit import *


def scene_s1(t, dur):
    im = new_canvas(); d = ImageDraw.Draw(im)
    header(d, t, "", "Ingress is inbound. Egress is outbound.")

    # the boundary box in the middle
    bx, by, bw, bh = 520, 400, 560, 420
    p = prog(t, 0.8, 0.6)
    if p > 0:
        d.rounded_rectangle((bx, by, bx + bw, by + bh), radius=20, fill=WHITE, outline=INK, width=4)
        d.text((bx + bw / 2, by + bh / 2 - 16), "YOUR BOUNDARY", font=manrope(30, "ExtraBold"), fill=MUTED, anchor="ma")

    # ingress arrow from left into box
    pi = prog(t, 2.0, 0.9)
    if pi > 0:
        xe = 520 - 40
        xs = xe - int(330 * pi)
        d.rectangle((xs - 50, 560, 960, 660), fill=CREAM) if False else None
        arrow(d, xs, 590, xe, 590, color=BLUE, width=10, head=30)
        d.text((110, 480), "INGRESS", font=manrope(64, "ExtraBold"), fill=BLUE)
        d.text((110, 640), "inbound — arriving", font=dm(26), fill=INK)

    # egress arrow from box to right
    pe = prog(t, 3.5, 0.9)
    if pe > 0:
        xs = bx + bw + 40
        xe = xs + int(330 * pe)
        arrow(d, xs, 590, xe, 590, color=INK, width=10, head=30)
        d.text((1120, 480), "EGRESS", font=manrope(64, "ExtraBold"), fill=INK)
        d.text((1120, 640), "outbound — leaving", font=dm(26), fill=INK)

    # bottom: the one-liner echoed
    q = prog(t, 6.0, 0.6)
    if q > 0:
        d.line((96, 900, 96 + int(1728 * q), 900), fill="#d8d3c3", width=2)
        d.text((96, 930), "Same wire. Two directions. Every config file.", font=manrope(40, "Bold"), fill=INK)

    footnote(d, "Every cloud, firewall, and cluster control is a rule about one of these two directions.")
    return im
