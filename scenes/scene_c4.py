"""c4 — the Docker × ufw trap: published port is DNAT'd before the firewall."""
from kit import *


def scene_c4(t, dur):
    im = new_canvas(); d = ImageDraw.Draw(im)
    header(d, t, "", "The trap: Docker and ufw don't see each other")

    # left: docker publish to 0.0.0.0
    p = prog(t, 0.4, 0.5)
    if p > 0:
        d.rounded_rectangle((96, 330, 900, 560), radius=14, fill=INK)
        d.text((124, 362), "$ docker run -d -p 0.0.0.0:5432:5432 postgres", font=dm(24), fill="#e8e8e8")
        d.text((124, 420), "$ docker port db", font=dm(24), fill="#e8e8e8")
        d.text((124, 462), "5432/tcp -> 0.0.0.0:5432", font=dm(24), fill=ACID)
        d.text((124, 520), "ufw says REJECT — the port answers anyway", font=dm(22), fill=RED)

    # right: why — packet path
    p = prog(t, 1.3, 0.5)
    if p > 0:
        d.rounded_rectangle((960, 330, 1824, 640), radius=16, fill=WHITE, outline="#d8d3c3", width=2)
        d.text((994, 358), "WHY", font=dm(22, "Medium"), fill=MUTED)
        draw_wrapped(d, (994, 400), "The published port is DNAT'd in the nat table — before the INPUT chain ufw uses.", manrope(32, "Bold"), INK, 800)
        d.text((994, 520), "Docker rule", font=dm(22), fill=MUTED)
        d.text((994, 554), "publish to 127.0.0.1:5432:5432", font=dm(26, "Medium"), fill=BLUE)
        d.text((994, 596), "or add a rule to the Docker chain", font=dm(26, "Medium"), fill=INK)

    q = prog(t, 2.6, 0.5)
    if q > 0:
        d.text((96, 700), "A publish on 0.0.0.0 quietly ignores your firewall.", font=manrope(40, "Bold"), fill=INK)
        d.text((96, 760), "Docker routes container traffic in the nat table, before ufw's chains.", font=manrope(28, "Medium"), fill=MUTED)

    footnote(d, "Docker docs: Docker and ufw are incompatible — packets are diverted before the INPUT/OUTPUT chains.")
    return im
