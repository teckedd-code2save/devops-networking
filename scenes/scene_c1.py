"""c1 — the case: one VPS, app on 0.0.0.0 (everything reachable)."""
from kit import *


def scene_c1(t, dur):
    im = new_canvas(); d = ImageDraw.Draw(im)
    header(d, t, "", "The case: one small web app")

    # internet
    p = prog(t, 0.4, 0.5)
    if p > 0:
        d.rounded_rectangle((96, 380, 360, 500), radius=30, fill=INK)
        d.text((228, 420), "INTERNET", font=manrope(30, "ExtraBold"), fill=WHITE, anchor="ma")
        d.text((228, 460), "anyone", font=dm(22), fill="#cfc9b8", anchor="ma")

    # Caddy
    p = prog(t, 0.9, 0.5)
    if p > 0:
        d.rounded_rectangle((480, 370, 800, 510), radius=16, fill=BLUE)
        d.text((520, 394), "CADDY", font=manrope(40, "ExtraBold"), fill=WHITE)
        d.text((520, 452), ":443  :80", font=dm(26), fill="#eef0ff")
        arrow(d, 370, 440, 470, 440, color=BLUE, width=8, head=24)

    # app
    p = prog(t, 1.4, 0.5)
    if p > 0:
        d.rounded_rectangle((900, 370, 1240, 510), radius=16, fill=INK)
        d.text((934, 394), "APP", font=manrope(40, "ExtraBold"), fill=WHITE)
        d.text((934, 452), "0.0.0.0:3000", font=dm(26), fill="#d9d4c4")
        arrow(d, 810, 440, 890, 440, color=INK, width=8, head=24)

    # postgres
    p = prog(t, 1.9, 0.5)
    if p > 0:
        d.rounded_rectangle((1340, 370, 1824, 510), radius=16, fill=WHITE, outline="#d8d3c3", width=2)
        d.text((1374, 394), "POSTGRES", font=manrope(40, "ExtraBold"), fill=INK)
        d.text((1374, 452), "0.0.0.0:5432", font=dm(26), fill=RED)
        arrow(d, 1250, 440, 1330, 440, color=INK, width=8, head=24)

    # one shared annotation under the two 0.0.0.0 boxes (no overlap)
    q = prog(t, 2.4, 0.5)
    if q > 0:
        d.text((900, 540), "0.0.0.0 = open to the world", font=dm(24), fill=RED)
        d.text((900, 578), "loopback would be 127.0.0.1", font=dm(24), fill=MUTED)

    # verdict
    q = prog(t, 2.8, 0.5)
    if q > 0:
        d.text((96, 700), "If the app and the database bind 0.0.0.0, everything is reachable from the internet.", font=manrope(38, "Bold"), fill=INK)
        d.text((96, 760), "That is the starting state of most VPS tutorials.", font=manrope(30, "Medium"), fill=MUTED)

    footnote(d, "The case: internet > Caddy:443 > app:3000 > Postgres:5432 on one VPS.")
    return im
