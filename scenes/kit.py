"""Shared design system for the Dense vs MoE explainer."""
import json, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT_DIR = os.path.join(ROOT, "assets", "fonts")

W, H, FPS = 1920, 1080, 30

# Edward's system
CREAM = "#f3f0e7"
INK = "#111111"
BLUE = "#536dff"
ACID = "#d8ff3e"
MUTED = "#8a8578"
CELL = "#e4dfd0"
WHITE = "#ffffff"
RED = "#e0523c"

_manrope = os.path.join(FONT_DIR, "Manrope-Variable.ttf")
_dm_reg = os.path.join(FONT_DIR, "DMMono-Regular.ttf")
_dm_med = os.path.join(FONT_DIR, "DMMono-Medium.ttf")


def manrope(size, weight="Bold"):
    f = ImageFont.truetype(_manrope, size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f


def dm(size, weight="Regular"):
    return ImageFont.truetype(_dm_med if weight == "Medium" else _dm_reg, size)


def clamp01(t):
    return 0.0 if t < 0 else (1.0 if t > 1 else t)


def ease(t):
    """smoothstep 0..1"""
    t = clamp01(t)
    return t * t * (3 - 2 * t)


def prog(t, start, dur):
    """0..1 eased progress for an animation starting at `start` lasting `dur`."""
    return ease((t - start) / max(dur, 1e-6))


def new_canvas():
    return Image.new("RGB", (W, H), CREAM)


def txt(d, xy, s, font, fill=INK, anchor="la"):
    """Draw text; if font lacks '→' (DM Mono renders tofu), draw it with Manrope."""
    if "→" not in s:
        d.text(xy, s, font=font, fill=fill, anchor=anchor)
        return
    parts = s.split("→")
    x, y = xy
    base_anchor = "l" + anchor[1]
    arrow_font = font if font is not None and "Manrope" in font.getname()[0] else manrope(font.size, "Medium")
    for i, part in enumerate(parts):
        if part:
            d.text((x, y), part, font=font, fill=fill, anchor=base_anchor)
            x += d.textlength(part, font=font)
        if i < len(parts) - 1:
            d.text((x + 4, y), "→", font=arrow_font, fill=fill, anchor=base_anchor)
            x += d.textlength("→", font=arrow_font) + 8


def wrap(d, s, font, max_w):
    words = s.split()
    lines, cur = [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if d.textlength(test, font=font) <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, xy, s, font, fill=INK, max_w=900, leading=1.18, anchor="la"):
    x, y = xy
    lines = wrap(d, s, font, max_w)
    lh = int(font.size * leading)
    for i, ln in enumerate(lines):
        d.text((x, y + i * lh), ln, font=font, fill=fill, anchor=anchor)
    return y + len(lines) * lh


def rrect(d, box, r, fill=None, outline=None, width=2):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def grid(d, x, y, cols, rows, cell, gap, lit_idx, lit_fill=BLUE, dark=CELL, radius=4):
    """Draw a grid of square cells; lit_idx = set of indices to fill with lit_fill."""
    for i in range(cols * rows):
        cx = x + (i % cols) * (cell + gap)
        cy = y + (i // cols) * (cell + gap)
        fill = lit_fill if i in lit_idx else dark
        d.rounded_rectangle((cx, cy, cx + cell, cy + cell), radius=radius, fill=fill)


def label(d, x, y, s, size=26, weight="Medium", fill=MUTED, mono=False):
    f = dm(size, weight) if mono else manrope(size, weight)
    d.text((x, y), s, font=f, fill=fill)


def header(d, t, kicker, title, accent=BLUE):
    """Standard scene header: Manrope headline only. No kicker, no rule."""
    p = prog(t, 0.0, 0.45)
    off = int((1 - p) * 26)
    yy = 96 + off
    d.text((96, yy + 12), title, font=manrope(76, "ExtraBold"), fill=INK)


def footnote(d, s, t=None, x=96, y=H - 64):
    d.text((x, y), s, font=dm(22), fill=MUTED)


def pill(d, x, y, s, font, fg=WHITE, bg=INK, padx=18, pady=10):
    w = d.textlength(s, font=font)
    asc, desc = font.getmetrics()
    h = asc + desc
    box = (x, y, x + w + padx * 2, y + h + pady * 2)
    d.rounded_rectangle(box, radius=(h + pady * 2) // 2, fill=bg)
    d.text((x + padx, y + pady), s, font=font, fill=fg)
    return box[2]


def load_facts():
    with open(os.path.join(ROOT, "assets", "facts.json")) as f:
        return json.load(f)


def arrow(d, x1, y1, x2, y2, color=INK, width=6, head=22):
    """Vector arrow from (x1,y1) to (x2,y2) — avoids the DM Mono tofu problem."""
    import math
    d.line((x1, y1, x2, y2), fill=color, width=width)
    ang = math.atan2(y2 - y1, x2 - x1)
    for da in (0.45, -0.45):
        hx = x2 - head * math.cos(ang + da)
        hy = y2 - head * math.sin(ang + da)
        d.line((x2, y2, hx, hy), fill=color, width=width)


def box(d, x, y, w, h, label, sub=None, fill=INK, fg=WHITE, subfg=None, r=14, font=None, subfont=None):
    d.rounded_rectangle((x, y, x + w, y + h), radius=r, fill=fill)
    f = font or manrope(34, "ExtraBold")
    tw = d.textlength(label, font=f)
    d.text((x + (w - tw) / 2, y + h / 2 - f.size * 0.62), label, font=f, fill=fg)
    if sub:
        sf = subfont or dm(20)
        sw = d.textlength(sub, font=sf)
        d.text((x + (w - sw) / 2, y + h / 2 + 10), sub, font=sf, fill=subfg or fg)
    return (x, y, w, h)

