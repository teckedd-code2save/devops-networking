"""s4 — AWS: security group inbound (none by default) vs outbound (allow all)."""
from kit import *


def scene_s4(t, dur):
    im = new_canvas(); d = ImageDraw.Draw(im)
    header(d, t, "", "AWS: closed in, open out")

    # left: inbound rules card, empty
    p = prog(t, 0.5, 0.5)
    if p > 0:
        off = int((1 - p) * 22)
        d.rounded_rectangle((96, 320 + off, 900, 760 + off), radius=18, fill=WHITE, outline="#d8d3c3", width=2)
        d.text((130, 350 + off), "INBOUND RULES", font=dm(22, "Medium"), fill=BLUE)
        d.text((130, 396 + off), "0 rules", font=manrope(60, "ExtraBold"), fill=RED)
        d.text((130, 500 + off), "nothing in — until you add a rule", font=manrope(28, "Medium"), fill=MUTED)
        # an empty slot
        d.rounded_rectangle((130, 570 + off, 866, 640 + off), radius=10, fill=CREAM, outline="#cfc9b8", width=2)
        d.text((150, 590 + off), "(no inbound rules)", font=dm(24), fill=MUTED)
        d.text((130, 690 + off), "default = deny", font=dm(26, "Medium"), fill=RED)

    # right: outbound rules card, allow all
    p2 = prog(t, 1.4, 0.5)
    if p2 > 0:
        off = int((1 - p2) * 22)
        d.rounded_rectangle((960, 320 + off, 1824, 760 + off), radius=18, fill=INK)
        d.text((994, 350 + off), "OUTBOUND RULES", font=dm(22, "Medium"), fill=ACID)
        d.text((994, 396 + off), "1 rule", font=manrope(60, "ExtraBold"), fill=WHITE)
        d.text((994, 500 + off), "allow 0.0.0.0/0  —  all traffic", font=dm(26), fill=ACID)
        d.rounded_rectangle((994, 570 + off, 1790, 640 + off), radius=10, fill="#1e1e1e")
        d.text((1014, 590 + off), "0.0.0.0/0   all ports   allow", font=dm(24), fill="#e8e8e8")
        d.text((994, 690 + off), "default = allow all", font=dm(26, "Medium"), fill=ACID)

    # the hand you were dealt
    q = prog(t, 3.6, 0.5)
    if q > 0:
        d.text((96, 840), "A fresh EC2 instance ships closed in, open out.", font=manrope(42, "Bold"), fill=INK)

    footnote(d, "Security group: inbound and outbound are separate rule lists. AWS VPC docs.")
    return im
