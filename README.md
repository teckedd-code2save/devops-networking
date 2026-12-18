# Ingress vs Egress — the two directions of every network path

A 7:59 explainer on ingress and egress: what they mean at every layer of a cloud stack (cloud → network → cluster → edge), how to lock each direction down, and one concrete case — a small web app on a single VPS.

**Watch on YouTube:** https://youtu.be/dIUGdavxoPk
**Direct:** [ingress-vs-egress-1080p.mp4](out/ingress-vs-egress-1080p.mp4) · 7:59 · 1920×1080 · 30 fps

## Chapters

| Time | Beat |
| --- | --- |
| 00:00 | Ingress is inbound. Egress is outbound. |
| 00:28 | Two words, one wire |
| 00:48 | The map: every layer |
| 01:23 | AWS: closed in, open out |
| 01:51 | Stateful vs stateless |
| 02:12 | Routing objects are a direction |
| 02:49 | GCP: one direction, with a priority |
| 03:23 | Kubernetes: Ingress and NetworkPolicy |
| 04:01 | NetworkPolicy caveats |
| 04:23 | The move: delete the front door |
| 04:52 | Case: one small web app |
| 05:12 | Case: lock ingress |
| 05:37 | Case: lock egress |
| 05:56 | Case: the Docker × ufw trap |
| 06:19 | Case on one screen |
| 06:35 | Egress is quiet |
| 07:06 | Recap — the whole guide |
| 07:44 | Close |

## The case, on one screen

- **Inbound:** one door (443, +80 for the ACME challenge), TLS at Caddy, app + database bound to 127.0.0.1, nothing else listening
- **Outbound:** default deny, three destinations (DNS, package registry, one SaaS API), database local
- **The trap:** Docker publishes a port in the nat table before ufw's chains — `-p 0.0.0.0:5432` quietly ignores your firewall; publish to 127.0.0.1 instead

## Sources (checked 2026-12-17)

| Claim | Source |
| --- | --- |
| SG rules apply to inbound (ingress) or outbound (egress); new SG has no inbound rules and one outbound allow-all; allow-only; stateful vs stateless NACL | AWS VPC — Security group rules, Network ACLs |
| NAT gateway outbound only; IGW does NAT for IPv4; egress-only IGW for IPv6 | AWS VPC — NAT gateways, Internet gateways |
| A rule applies to ingress or egress, not both; priority, allow/deny; default network ships default-allow-internal/ssh/rdp/icmp | GCP — VPC firewall rules |
| Pod is not isolated by default; isolation per direction (policyTypes); default-deny = select all with no rules; L3/L4; node traffic always allowed; needs a CNI | Kubernetes — Network Policies |
| cloudflared makes outbound-only connections; origin needs no publicly routable IP | Cloudflare — Tunnel docs |
| Docker and ufw are incompatible: published ports are DNAT'd in the nat table before the INPUT/OUTPUT chains | Docker — Packet filtering and firewalls |

## Rebuild

```
python3 render.py          # frames → segments → mp4 (~13 min for 18 scenes)
python3 make_extras.py     # thumbnail + chapters
```

Scenes live in `scenes/scene_*.py`; voice lines in `audio/vo_script.json`; numbers in `assets/facts.json`.
