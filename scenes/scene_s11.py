"""s11 — The inversion, stated: allow nothing in, one outbound you allow."""
from kit import *


def scene_s11(t, dur):
    im = new_canvas(); d = ImageDraw.Draw(im)
    header(d, t, "", "Nothing in. One out. That's it.")

    # three statements stacked
    lines = [
        ("no inbound rule", "port scans see nothing — there's no port", BLUE),
        ("one outbound", "to exactly one place: the relay", INK),
        ("ingress = permission", "granted over that tunnel, not opened and prayed about", INK),
    ]
    y = 340
    for i, (head, body, c) in enumerate(lines):
        p = prog(t, 0.6 + i * 0.7, 0.5)
        if p <= 0: continue
        off = int((1 - p) * 16)
        d.rounded_rectangle((96, y + off, 1824, y + 120 + off), radius=14, fill=WHITE, outline="#d8d3c3", width=2)
        d.text((130, y + 34 + off), head, font=manrope(40, "ExtraBold"), fill=c)
        d.text((760, y + 44 + off), body, font=dm(26), fill=INK)
        y += 150

    footnote(d, "No inbound port to discover, no firewall rule per service.")
    return im
