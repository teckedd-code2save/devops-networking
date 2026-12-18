"""Generate thumbnail + chapters + description for the Ingress vs Egress video."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "scenes"))
from kit import *

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "out")


def thumbnail():
    W2, H2 = 1280, 720
    im = Image.new("RGB", (W2, H2), CREAM)
    d = ImageDraw.Draw(im)
    # center box = "you"
    bx, by, bw, bh = 440, 220, 400, 300
    d.rounded_rectangle((bx, by, bx + bw, by + bh), radius=20, fill=INK)
    d.text((bx + bw / 2, by + bh / 2 - 20), "YOUR", font=manrope(46, "ExtraBold"), fill=WHITE, anchor="ma")
    d.text((bx + bw / 2, by + bh / 2 + 30), "APP", font=manrope(46, "ExtraBold"), fill=ACID, anchor="ma")
    # ingress blue arrow in from the left
    arrow(d, 80, by + bh / 2, bx - 30, by + bh / 2, color=BLUE, width=14, head=40)
    d.text((70, by - 70), "INGRESS", font=manrope(56, "ExtraBold"), fill=BLUE)
    # egress ink arrow out to right
    arrow(d, bx + bw + 30, by + bh / 2, 1200, by + bh / 2, color=INK, width=14, head=40)
    d.text((930, by - 70), "EGRESS", font=manrope(56, "ExtraBold"), fill=INK)
    # bottom band
    d.rounded_rectangle((0, 560, W2, H2), radius=0, fill=INK)
    d.text((60, 598), "BOTH DIRECTIONS, LOCKED", font=manrope(62, "ExtraBold"), fill=ACID)
    im.save(os.path.join(OUT, "thumbnail_1280x720.png"))
    print("thumbnail ok")


def chapters():
    durs = json.load(open(os.path.join(ROOT, "audio", "vo_durations.json")))
    PAD_IN, PAD_OUT = 0.35, 0.75
    titles = {
        "s1": "Ingress is inbound. Egress is outbound.",
        "s2": "Two words, one wire",
        "s3": "The map: every layer",
        "s4": "AWS: closed in, open out",
        "s5": "Stateful vs stateless",
        "s6": "Routing objects are a direction",
        "s7": "GCP: one direction, with a priority",
        "s8": "Kubernetes: Ingress and NetworkPolicy",
        "s9": "NetworkPolicy caveats",
        "s10": "The move: delete the front door",
        "c1": "Case: one small web app",
        "c2": "Case: lock ingress",
        "c3": "Case: lock egress",
        "c4": "Case: the Docker × ufw trap",
        "c5": "Case on one screen",
        "s12": "Egress is quiet",
        "s13": "Recap — the whole guide",
        "s14": "Close",
    }
    order = ["s1","s2","s3","s4","s5","s6","s7","s8","s9","s10","c1","c2","c3","c4","c5","s12","s13","s14"]
    t = 0.0
    lines = []
    for k in order:
        mm = int(t // 60); ss = int(t % 60)
        lines.append(f"{mm:02d}:{ss:02d} {titles[k]}")
        t += 0.30 + durs[k] + 0.50
    open(os.path.join(OUT, "chapters.txt"), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    thumbnail()
    chapters()
