"""s12 — Egress is quiet: SSRF, exfiltration, metadata service."""
from kit import *


def scene_s12(t, dur):
    im = new_canvas(); d = ImageDraw.Draw(im)
    header(d, t, "", "Ingress is visible. Egress is quiet.")

    # left: visible ingress
    p = prog(t, 0.5, 0.5)
    if p > 0:
        d.rounded_rectangle((96, 320, 860, 700), radius=18, fill=WHITE, outline="#d8d3c3", width=2)
        d.text((130, 348), "WHAT YOU CAN SEE", font=dm(22, "Medium"), fill=BLUE)
        for i, it in enumerate(["a listener", "a port", "a certificate", "a log line"]):
            d.text((130, 402 + i * 66), it, font=manrope(38, "Bold"), fill=INK)
            d.ellipse((770, 418 + i * 66, 798, 446 + i * 66), fill=BLUE)

    # right: quiet egress
    p2 = prog(t, 1.6, 0.5)
    if p2 > 0:
        d.rounded_rectangle((940, 320, 1824, 700), radius=18, fill=INK)
        d.text((974, 348), "WHAT YOU DON'T", font=dm(22, "Medium"), fill=ACID)
        draw_wrapped(d, (974, 396), "if nothing restricts it, a compromised app can call out to anywhere", manrope(32, "Bold"), WHITE, 800)
        for i, it in enumerate(["exfiltration", "server-side request forgery", "reaching a metadata service"]):
            d.text((974, 520 + i * 54), it, font=dm(26), fill="#cfc9b8")

    q = prog(t, 4.2, 0.5)
    if q > 0:
        d.text((96, 800), "The outbound rules are the ones nobody reads — and the ones worth reading.", font=manrope(40, "Bold"), fill=INK)

    footnote(d, "Egress allowlist, not allow-all.")
    return im
