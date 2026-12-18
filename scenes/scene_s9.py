"""s9 — NetworkPolicy caveats: per-direction, L3/L4, node always allowed, CNI must enforce."""
from kit import *


def scene_s9(t, dur):
    im = new_canvas(); d = ImageDraw.Draw(im)
    header(d, t, "", "Four caveats that bite")

    # per-direction: the default-deny both types
    p = prog(t, 0.5, 0.5)
    if p > 0:
        off = int((1 - p) * 16)
        d.rounded_rectangle((96, 320 + off, 520, 420 + off), radius=12, fill=BLUE)
        d.text((120, 340 + off), "policyTypes:", font=dm(22), fill="#eef0ff")
        d.text((120, 374 + off), "- Ingress", font=dm(26, "Medium"), fill=WHITE)
        d.rounded_rectangle((560, 320 + off, 984, 420 + off), radius=12, fill=WHITE, outline="#d8d3c3", width=2)
        d.text((584, 340 + off), "what about egress?", font=dm(22), fill=MUTED)
        d.text((584, 374 + off), "not covered", font=dm(26, "Medium"), fill=RED)
        d.text((1030, 350 + off), "a default deny is per direction", font=manrope(34, "ExtraBold"), fill=INK)
        d.text((1030, 396 + off), "write the egress policy separately", font=dm(24), fill=MUTED)

    # three cards
    cards = [
        ("L3 / L4 only", "IPs, ports, protocols — no DNS names"),
        ("node traffic is allowed", "to/from the node a pod runs on"),
        ("needs a CNI to enforce", "wrong plugin = a YAML file, nothing else"),
    ]
    for i, (head, body) in enumerate(cards):
        p = prog(t, 2.0 + i * 0.5, 0.45)
        if p <= 0: continue
        x = 96 + i * 600
        off = int((1 - p) * 18)
        d.rounded_rectangle((x, 520 + off, x + 540, 800 + off), radius=16, fill=INK)
        d.text((x + 30, 552 + off), f"0{i+1}", font=dm(22, "Medium"), fill=ACID)
        draw_wrapped(d, (x + 30, 600 + off), head, manrope(40, "ExtraBold"), WHITE, 480)
        draw_wrapped(d, (x + 30, 680 + off), body, manrope(26, "Medium"), "#d9d4c4", 480)

    footnote(d, "Kubernetes NetworkPolicy: a policy without a controller that implements it has no effect.")
    return im
