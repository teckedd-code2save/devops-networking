"""s3 — The map: one layer table, every layer names the same pair."""
from kit import *


def scene_s3(t, dur):
    im = new_canvas(); d = ImageDraw.Draw(im)
    header(d, t, "", "The map you can keep")

    facts = load_facts()["layers"]
    # table header
    y0 = 330
    d.text((96, y0), "LAYER", font=dm(22, "Medium"), fill=MUTED)
    d.text((420, y0), "INGRESS  (in)", font=dm(22, "Medium"), fill=BLUE)
    d.text((1120, y0), "EGRESS  (out)", font=dm(22, "Medium"), fill=INK)
    d.line((96, y0 + 40, 1824, y0 + 40), fill="#d8d3c3", width=2)

    y = y0 + 70
    for i, row in enumerate(facts):
        p = prog(t, 0.6 + i * 0.5, 0.45)
        if p <= 0:
            continue
        off = int((1 - p) * 16)
        d.text((96, y + off), row["layer"], font=manrope(36, "ExtraBold"), fill=INK)
        d.text((420, y + 4 + off), row["ingress"], font=dm(26), fill=BLUE)
        d.text((1120, y + 4 + off), row["egress"], font=dm(26), fill=INK)
        d.line((96, y + 72, 96 + int(1728 * p), y + 72), fill="#e4dfd0", width=2)
        y += 96

    # closing takeaway
    c = prog(t, 3.8, 0.5)
    if c > 0:
        d.text((96, 800), "Every layer repeats the same rule:", font=manrope(36, "Bold"), fill=MUTED)
        d.text((96, 856), "nothing gets in unless you said so — nothing gets out unless you said so.", font=manrope(44, "ExtraBold"), fill=INK)

    footnote(d, "Cloud · network · cluster · edge — same pair, different object.")
    return im
