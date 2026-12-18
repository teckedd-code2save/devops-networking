"""c2 — lock ingress: 443 + 80, app and DB on 127.0.0.1, ufw default deny incoming."""
from kit import *


def scene_c2(t, dur):
    im = new_canvas(); d = ImageDraw.Draw(im)
    header(d, t, "", "Lock ingress: one door")

    # terminal-style block: ufw output
    p = prog(t, 0.4, 0.5)
    if p > 0:
        d.rounded_rectangle((96, 320, 900, 640), radius=14, fill=INK)
        for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
            d.ellipse((122 + i * 26, 338, 140 + i * 26, 356), fill=c)
        d.text((232, 334), "root@vps:~", font=dm(20), fill="#9a9a9a")
        lines = [
            ("$ sudo ufw default deny incoming", "#e8e8e8"),
            ("$ sudo ufw allow 443/tcp", "#e8e8e8"),
            ("$ sudo ufw allow 80/tcp", "#e8e8e8"),
            ("$ sudo ufw status verbose", "#e8e8e8"),
            ("Default: deny (incoming), allow (outgoing)", "#cfc9b8"),
            ("443/tcp                    ALLOW IN", ACID),
            ("80/tcp                     ALLOW IN", ACID),
        ]
        for i, (ln, col) in enumerate(lines):
            d.text((124, 392 + i * 34), ln, font=dm(22), fill=col)

    # right: what's listening
    p = prog(t, 1.2, 0.5)
    if p > 0:
        d.rounded_rectangle((960, 320, 1824, 640), radius=14, fill=WHITE, outline="#d8d3c3", width=2)
        d.text((994, 348), "WHAT IS LISTENING", font=dm(22, "Medium"), fill=MUTED)
        rows = [("0.0.0.0:443   Caddy", "public — on purpose", BLUE),
                ("127.0.0.1:3000  app", "loopback only", INK),
                ("127.0.0.1:5432  postgres", "loopback only", INK)]
        for i, (a, b, c) in enumerate(rows):
            d.text((994, 404 + i * 64), a, font=dm(25, "Medium"), fill=c)
            d.text((994, 436 + i * 64), b, font=dm(20), fill=MUTED)

    q = prog(t, 2.6, 0.5)
    if q > 0:
        d.text((96, 720), "Bind the app and the database to 127.0.0.1 — they are not on the internet at all.", font=manrope(36, "Bold"), fill=INK)
        d.text((96, 780), "80 stays open only so the certificate challenge can answer.", font=manrope(30, "Medium"), fill=MUTED)

    footnote(d, "ufw: default deny (incoming), then allow the two ports you actually serve.")
    return im
