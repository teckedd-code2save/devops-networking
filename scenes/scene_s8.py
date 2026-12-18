"""s8 — Kubernetes: Ingress resource (inbound only) + NetworkPolicy default is NOT isolated."""
from kit import *


def scene_s8(t, dur):
    im = new_canvas(); d = ImageDraw.Draw(im)
    header(d, t, "", "Kubernetes: inbound has a resource")

    # top: Ingress resource — inbound only
    p = prog(t, 0.5, 0.5)
    if p > 0:
        off = int((1 - p) * 18)
        d.text((96, 300 + off), "THE INGRESS RESOURCE", font=dm(22, "Medium"), fill=BLUE)
        d.text((96, 346 + off), "host + path → service, TLS at the edge", font=manrope(34, "Bold"), fill=INK)
        d.text((1500, 340 + off), "INBOUND ONLY", font=manrope(30, "ExtraBold"), fill=BLUE)

    # arrow down to policy
    p2 = prog(t, 1.6, 0.5)
    if p2 > 0:
        d.line((96, 470, 1824, 470), fill="#d8d3c3", width=2)
        d.text((96, 500), "AND FOR OUTBOUND?", font=dm(22, "Medium"), fill=INK)
        d.text((96, 546), "NetworkPolicy — but there is no default deny until you write one", font=manrope(34, "Bold"), fill=INK)

    # the kicker: pods are NOT isolated by default
    p3 = prog(t, 2.8, 0.5)
    if p3 > 0:
        off = int((1 - p3) * 20)
        d.rounded_rectangle((96, 640 + off, 900, 880 + off), radius=16, fill=WHITE, outline="#d8d3c3", width=2)
        d.text((130, 668 + off), "BY DEFAULT", font=dm(22, "Medium"), fill=MUTED)
        d.text((130, 710 + off), "a pod is NOT isolated", font=manrope(44, "ExtraBold"), fill=RED)
        d.text((130, 786 + off), "all ingress and egress is allowed", font=dm(24), fill=INK)
        d.text((130, 826 + off), "until a policy selects it", font=dm(24), fill=INK)

        # the default-deny yaml
        d.rounded_rectangle((960, 640 + off, 1824, 880 + off), radius=16, fill=INK)
        d.text((994, 668 + off), "TO GET DEFAULT DENY", font=dm(22, "Medium"), fill=ACID)
        lines = ["kind: NetworkPolicy", "podSelector: {}", "policyTypes:", "  - Ingress"]
        for i, ln in enumerate(lines):
            d.text((994, 712 + i * 38 + off), ln, font=dm(24), fill="#e8e8e8")

    footnote(d, "Kubernetes docs: default-deny = select all pods, no rules — and it is per direction.")
    return im
