"""c5 — the case on one screen: inbound / outbound before → after."""
from kit import *


def scene_c5(t, dur):
    im = new_canvas(); d = ImageDraw.Draw(im)
    header(d, t, "", "The case on one screen")

    cols = [
        ("INBOUND", BLUE, ["1 door: 443 (+80 for ACME)", "TLS straight at Caddy", "app + db on 127.0.0.1", "nothing else listening"]),
        ("OUTBOUND", INK, ["default deny", "3 destinations: DNS, registry, API", "database is local", "docker publish to 127.0.0.1"]),
    ]
    for i, (name, color, items) in enumerate(cols):
        x = 96 + i * 880
        p = prog(t, 0.4 + i * 0.4, 0.5)
        if p <= 0: continue
        off = int((1 - p) * 18)
        d.rounded_rectangle((x, 320 + off, x + 820, 760 + off), radius=18, fill=WHITE, outline="#d8d3c3", width=2)
        d.text((x + 34, 350 + off), name, font=manrope(52, "ExtraBold"), fill=color)
        for j, it in enumerate(items):
            d.text((x + 34, 450 + j * 66 + off), it, font=dm(27), fill=INK)

    q = prog(t, 2.2, 0.5)
    if q > 0:
        d.text((96, 850), "Same pair. One machine.", font=manrope(46, "ExtraBold"), fill=INK)

    footnote(d, "Ingress: one door, TLS in front. Egress: a list of three destinations, denied by default.")
    return im
