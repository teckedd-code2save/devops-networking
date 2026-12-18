"""s10 — The inversion: no public IP, outbound-only tunnel (cloudflared/mesh), relay routes inbound."""
from kit import *


def scene_s10(t, dur):
    im = new_canvas(); d = ImageDraw.Draw(im)
    header(d, t, "", "The modern move: delete the front door")

    # left: origin behind firewall (no public IP)
    p = prog(t, 0.5, 0.5)
    if p > 0:
        d.rounded_rectangle((96, 380, 520, 700), radius=18, fill=INK)
        d.text((130, 410), "YOUR ORIGIN", font=manrope(34, "ExtraBold"), fill=WHITE)
        d.text((130, 470), "no public IP", font=dm(24), fill=ACID)
        d.text((130, 510), "no open inbound ports", font=dm(24), fill="#cfc9b8")
        d.text((130, 590), "cloudflared / mesh agent", font=dm(24), fill="#cfc9b8")
        d.rounded_rectangle((130, 630, 486, 676), radius=10, fill=BLUE)
        d.text((152, 640), "outbound-only connection", font=dm(20), fill=WHITE)

    # arrow: outbound to relay
    p2 = prog(t, 1.8, 0.6)
    if p2 > 0:
        arrow(d, 540, 540, 540 + int(360 * p2), 540, color=BLUE, width=10, head=28)

    # relay box
    p3 = prog(t, 2.4, 0.5)
    if p3 > 0:
        d.rounded_rectangle((920, 380, 1420, 700), radius=18, fill=BLUE)
        d.text((950, 410), "RELAY / EDGE", font=manrope(34, "ExtraBold"), fill=WHITE)
        d.text((950, 470), "the only public thing", font=dm(24), fill="#eef0ff")
        d.text((950, 530), "cloudflared", font=dm(24), fill="#eef0ff")
        d.text((950, 570), "teams / tunnel", font=dm(24), fill="#eef0ff")

    # client arrow in to relay
    p4 = prog(t, 3.4, 0.5)
    if p4 > 0:
        arrow(d, 1700, 540, 1700 - int(230 * p4), 540, color=INK, width=10, head=28)
        d.text((1500, 440), "USERS", font=manrope(30, "ExtraBold"), fill=INK)

    # recap line
    p5 = prog(t, 4.8, 0.5)
    if p5 > 0:
        d.text((96, 800), "Ingress becomes a permission over an outbound tunnel — not a port you open.", font=manrope(40, "Bold"), fill=INK)

    footnote(d, "Cloudflare Tunnel: outbound-only connections — origin needs no publicly routable IP.")
    return im
