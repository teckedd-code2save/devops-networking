"""c3 — lock egress: default deny outgoing, allow three destinations."""
from kit import *


def scene_c3(t, dur):
    im = new_canvas(); d = ImageDraw.Draw(im)
    header(d, t, "", "Lock egress: a short list")

    p = prog(t, 0.4, 0.5)
    if p > 0:
        d.rounded_rectangle((96, 320, 900, 560), radius=14, fill=INK)
        lines = [
            ("$ sudo ufw default deny outgoing", "#e8e8e8"),
            ("$ sudo ufw allow out 53/udp", ACID),
            ("$ sudo ufw allow out to 10.x.x.x port 443", ACID),
            ("$ sudo ufw allow out to <registry> port 443", ACID),
        ]
        for i, (ln, col) in enumerate(lines):
            d.text((124, 356 + i * 46), ln, font=dm(24), fill=col)

    # the allowlist
    p = prog(t, 1.2, 0.5)
    if p > 0:
        d.rounded_rectangle((960, 320, 1824, 720), radius=16, fill=WHITE, outline="#d8d3c3", width=2)
        d.text((994, 348), "THE ALLOWLIST", font=dm(22, "Medium"), fill=MUTED)
        rows = [("DNS", "53 / udp", "resolve names"),
                ("package registry", "443", "deploy-time only"),
                ("the one SaaS API", "443", "the app's real call"),
                ("everything else", "DENY", "the default")]
        for i, (a, b, c) in enumerate(rows):
            y = 400 + i * 76
            col = RED if a == "everything else" else INK
            d.text((994, y), a, font=manrope(32, "ExtraBold"), fill=col)
            d.text((1380, y + 2), b, font=dm(26, "Medium"), fill=col)
            d.text((1380, y + 36), c, font=dm(20), fill=MUTED)

    q = prog(t, 2.4, 0.5)
    if q > 0:
        d.text((96, 630), "The database is local — it never crosses the firewall.", font=manrope(30, "Bold"), fill=INK)
        d.text((96, 760), "Outbound is a list you can read. Not allow-all.", font=manrope(40, "ExtraBold"), fill=INK)

    footnote(d, "Default deny outgoing + an explicit allowlist per destination.")
    return im
