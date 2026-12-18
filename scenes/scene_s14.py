"""s14 — closing card."""
from kit import *


def scene_s14(t, dur):
    im = new_canvas(); d = ImageDraw.Draw(im)
    header(d, t, "", "Same wire. Two directions.")

    p = prog(t, 0.4, 0.6)
    if p > 0:
        off = int((1 - p) * 20)
        d.text((96, 400 + off), "Ingress is inbound.", font=manrope(80, "ExtraBold"), fill=BLUE)
        d.text((96, 510 + off), "Egress is outbound.", font=manrope(80, "ExtraBold"), fill=INK)
    q = prog(t, 2.0, 0.6)
    if q > 0:
        d.text((96, 700), "If you can read one direction, you can read the other.", font=manrope(40, "Bold"), fill=INK)
        d.text((96, 770), "That's the whole trick.", font=manrope(40, "Bold"), fill=INK)
    r = prog(t, 4.0, 0.5)
    if r > 0:
        d.text((96, 920), "Sources: AWS VPC docs · GCP firewall docs · Kubernetes NetworkPolicy docs · Cloudflare Tunnel docs", font=dm(22), fill=MUTED)
    return im
