"""s2 — Definitions: what counts as ingress, what counts as egress."""
from kit import *


def scene_s2(t, dur):
    im = new_canvas(); d = ImageDraw.Draw(im)
    header(d, t, "", "Two words, one wire")

    # two columns: INGRESS (blue) / EGRESS (ink)
    colw = 820
    for i, (word, color, items, sub) in enumerate([
        ("INGRESS", BLUE, ["user → web server", "load balancer → app", "webhook → API"], "arriving at your boundary"),
        ("EGRESS", INK, ["app → database", "container → package registry", "server → SaaS API"], "leaving your boundary"),
    ]):
        x = 96 + i * (colw + 88)
        p = prog(t, 0.5 + i * 0.4, 0.5)
        if p <= 0:
            continue
        off = int((1 - p) * 24)
        d.text((x, 300 + off), word, font=manrope(88, "ExtraBold"), fill=color)
        d.text((x, 420 + off), sub, font=dm(26), fill=MUTED)
        y = 500
        for j, it in enumerate(items):
            a = prog(t, 1.6 + i * 0.5 + j * 0.35, 0.4)
            if a <= 0:
                continue
            o = int((1 - a) * 16)
            d.rounded_rectangle((x, y + o, x + colw, y + o + 84), radius=12, fill=WHITE, outline="#d8d3c3", width=2)
            txt(d, (x + 30, y + 22 + o), it, font=dm(30, "Medium"), fill=INK)
            y += 100

    # the verdict line
    v = prog(t, 5.5, 0.5)
    if v > 0:
        d.text((96, 900), "Ingress = inbound.  Egress = outbound.", font=manrope(46, "ExtraBold"), fill=INK)

    footnote(d, "The words are just harder to hide from in a config file than on a whiteboard.")
    return im
