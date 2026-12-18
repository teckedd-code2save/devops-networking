"""s5 — Stateful vs stateless; allow vs deny."""
from kit import *


def scene_s5(t, dur):
    im = new_canvas(); d = ImageDraw.Draw(im)
    header(d, t, "", "Stateful remembers. Stateless does not.")

    # two columns
    cols = [
        ("SECURITY GROUP", "stateful", "reply traffic is allowed automatically", "allow only — no deny", INK, WHITE),
        ("NETWORK ACL", "stateless", "return traffic must be allowed explicitly", "allow AND deny — subnet level", BLUE, WHITE),
    ]
    for i, (name, kind, line1, line2, bg, fg) in enumerate(cols):
        x = 96 + i * 880
        p = prog(t, 0.5 + i * 0.4, 0.5)
        if p <= 0:
            continue
        off = int((1 - p) * 22)
        d.rounded_rectangle((x, 300 + off, x + 820, 700 + off), radius=18, fill=bg)
        d.text((x + 34, 334 + off), name, font=dm(22, "Medium"), fill=ACID if bg == INK else "#eef0ff")
        d.text((x + 34, 380 + off), kind, font=manrope(72, "ExtraBold"), fill=fg)
        d.text((x + 34, 500 + off), line1, font=manrope(27, "Medium"), fill="#d9d4c4" if bg == INK else "#eef0ff")
        d.text((x + 34, 560 + off), line2, font=manrope(27, "Bold"), fill=ACID if bg == INK else WHITE)

    # the table
    q = prog(t, 3.0, 0.5)
    if q > 0:
        d.rounded_rectangle((96, 760, 1824, 920), radius=14, fill=WHITE, outline="#d8d3c3", width=2)
        rows = [("who remembers the connection", "stateful — yes", "stateless — no"), ("allow and deny?", "allow only", "allow + deny")]
        for i, (a, b, c) in enumerate(rows):
            y = 786 + i * 62
            d.text((126, y), a, font=dm(24), fill=MUTED)
            d.text((800, y), b, font=dm(26, "Medium"), fill=INK)
            d.text((1300, y), c, font=dm(26, "Medium"), fill=BLUE)

    footnote(d, "AWS VPC docs: security groups are stateful; network ACLs are stateless and subnet-level.")
    return im
