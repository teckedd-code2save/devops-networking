"""s7 — GCP: firewall rules are ingress OR egress, priority, action; default network footgun."""
from kit import *


def scene_s7(t, dur):
    im = new_canvas(); d = ImageDraw.Draw(im)
    header(d, t, "", "GCP: a rule is one direction, with a priority")

    # anatomy of a rule: three parts
    parts = [("DIRECTION", "ingress or egress", BLUE), ("PRIORITY", "lower number wins", INK), ("ACTION", "allow or deny", INK)]
    for i, (k, v, c) in enumerate(parts):
        p = prog(t, 0.5 + i * 0.35, 0.4)
        if p <= 0: continue
        x = 96 + i * 600
        off = int((1 - p) * 16)
        d.rounded_rectangle((x, 300 + off, x + 540, 470 + off), radius=16, fill=WHITE, outline="#d8d3c3", width=2)
        d.text((x + 30, 328 + off), k, font=dm(22, "Medium"), fill=MUTED)
        d.text((x + 30, 372 + off), v, font=manrope(38, "ExtraBold"), fill=c)

    # the default network rules table — the footgun
    p2 = prog(t, 2.2, 0.6)
    if p2 > 0:
        off = int((1 - p2) * 20)
        d.rounded_rectangle((96, 520 + off, 1824, 860 + off), radius=16, fill=INK)
        d.text((130, 548 + off), "THE DEFAULT NETWORK SHIPS WITH THESE", font=dm(22, "Medium"), fill=ACID)
        rules = [("default-allow-internal", "ingress   10.128.0.0/9"), ("default-allow-ssh", "ingress   0.0.0.0/0   tcp:22"), ("default-allow-rdp", "ingress   0.0.0.0/0   tcp:3389"), ("default-allow-icmp", "ingress   0.0.0.0/0   icmp")]
        for i, (n, v) in enumerate(rules):
            yy = 600 + i * 58 + off
            d.text((130, yy), n, font=dm(26, "Medium"), fill=WHITE)
            d.text((760, yy), v, font=dm(24), fill="#cfc9b8")
        d.text((1500, 600 + off), "read them", font=manrope(30, "ExtraBold"), fill=ACID)

    footnote(d, "GCP VPC firewall docs: each rule applies to incoming (ingress) or outgoing (egress) — not both.")
    return im
