"""s6 — Routing side: IGW both ways, NAT one way, egress-only IGW (IPv6)."""
from kit import *


def scene_s6(t, dur):
    im = new_canvas(); d = ImageDraw.Draw(im)
    header(d, t, "", "The routing objects are a direction")

    # three rows: IGW / NAT / Egress-only IGW
    rows = [
        ("INTERNET GATEWAY", "both ways", "internet can initiate a connection to your public IP", BLUE, True, True),
        ("NAT GATEWAY", "outbound only", "private subnet out · nobody can initiate back in", INK, False, True),
        ("EGRESS-ONLY IGW", "outbound only (IPv6)", "no inbound path — IPv6 counterpart to NAT", INK, False, True),
    ]
    y = 320
    for i, (name, kind, desc, color, inbound, outbound) in enumerate(rows):
        p = prog(t, 0.6 + i * 0.7, 0.5)
        if p <= 0:
            continue
        off = int((1 - p) * 20)
        d.text((96, y + off), name, font=manrope(40, "ExtraBold"), fill=INK)
        d.text((96, y + 56 + off), desc, font=dm(24), fill=MUTED)

        # arrows to the right: inbound arrow (blue) if allowed, outbound (ink)
        ax = 1120; ay = y + 34 + off
        if inbound:
            arrow(d, ax, ay, ax + 200, ay, color=BLUE, width=8, head=26)
            d.text((ax + 10, ay - 44), "IN", font=dm(22, "Medium"), fill=BLUE)
        else:
            d.line((ax, ay, ax + 200, ay), fill="#cfc9b8", width=6)
            d.text((ax + 10, ay - 44), "NO INBOUND", font=dm(22, "Medium"), fill=RED)
        if outbound:
            arrow(d, ax + 420, ay, ax + 620, ay, color=INK, width=8, head=26)
            d.text((ax + 430, ay - 44), "OUT", font=dm(22, "Medium"), fill=INK)
        d.text((96, y + 100 + off), kind, font=dm(24, "Medium"), fill=color)
        y += 190

    q = prog(t, 4.5, 0.5)
    if q > 0:
        d.line((96, 900, 96 + int(1728 * q), 900), fill="#d8d3c3", width=2)
        d.text((96, 920), "Public or private is entirely a question of which direction you allow.", font=manrope(38, "Bold"), fill=INK)

    footnote(d, "AWS VPC docs: NAT gateway — external services can't initiate a connection back in.")
    return im
