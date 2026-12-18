"""s13 — Recap card: ingress/egress rules + the remembered pairs."""
from kit import *


def scene_s13(t, dur):
    im = new_canvas(); d = ImageDraw.Draw(im)
    header(d, t, "", "The whole guide on one card")

    # two columns: Ingress vs Egress
    cols = [
        ("INGRESS", BLUE, ["default deny", "front door: LB + WAF + TLS", "one port, one cert, one log"]),
        ("EGRESS", INK, ["named allowlist of destinations", "not allow-all", "the rules nobody reads — read them"]),
    ]
    for i, (name, color, items) in enumerate(cols):
        x = 96 + i * 880
        p = prog(t, 0.5 + i * 0.4, 0.5)
        if p <= 0: continue
        off = int((1 - p) * 20)
        d.rounded_rectangle((x, 300 + off, x + 820, 640 + off), radius=18, fill=WHITE, outline="#d8d3c3", width=2)
        d.text((x + 34, 330 + off), name, font=manrope(54, "ExtraBold"), fill=color)
        for j, it in enumerate(items):
            d.text((x + 34, 430 + j * 62 + off), it, font=dm(26), fill=INK)

    # the remembered pairs
    p2 = prog(t, 2.6, 0.5)
    if p2 > 0:
        d.rounded_rectangle((96, 700, 1824, 900), radius=16, fill=INK)
        d.text((130, 730), "THE PAIRS TO REMEMBER", font=dm(22, "Medium"), fill=ACID)
        pairs = ["security group inbound: none · outbound: allow all",
                 "NetworkPolicy: no isolation until a policy selects a pod",
                 "NAT gateway: outbound only"]
        for i, it in enumerate(pairs):
            d.text((130 + (i % 2) * 850, 782 + (i // 2) * 58), it, font=dm(24), fill=WHITE)

    footnote(d, "One question per arrow: who is allowed, which direction, at which layer.")
    return im
