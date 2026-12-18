# Ingress vs Egress — video description

**Title:** Ingress vs Egress: the two directions of every network path
**Duration:** 7:59 · 1920×1080 · 30 fps · H.264 + AAC

---

## Description

Ingress is inbound. Egress is outbound. That one sentence unpicks every security group, firewall rule, and Kubernetes NetworkPolicy — because at every layer it is the same pair: one set of rules for traffic coming in, another for traffic going out.

The video walks the map layer by layer (cloud → network → cluster → edge), then does one concrete case: a small web app on a single VPS.

**Chapters**
00:00 Ingress is inbound. Egress is outbound.
00:28 Two words, one wire
00:48 The map: every layer
01:23 AWS: closed in, open out
01:51 Stateful vs stateless
02:12 Routing objects are a direction
02:49 GCP: one direction, with a priority
03:23 Kubernetes: Ingress and NetworkPolicy
04:01 NetworkPolicy caveats
04:23 The move: delete the front door
04:52 Case: one small web app
05:12 Case: lock ingress
05:37 Case: lock egress
05:56 Case: the Docker × ufw trap
06:19 Case on one screen
06:35 Egress is quiet
07:06 Recap — the whole guide
07:44 Close

**The case, on one screen**
- inbound: one door (443, +80 for the ACME challenge), TLS at Caddy, app + database bound to 127.0.0.1, nothing else listening
- outbound: default deny, three destinations (DNS, package registry, one SaaS API), database local
- the trap: Docker publishes a port in the nat table before ufw's chains — `-p 0.0.0.0:5432` quietly ignores your firewall; publish to 127.0.0.1 instead

**Facts cited (checked 2026-12-17)**
- AWS VPC docs — security group rules apply to inbound (ingress) or outbound (egress); a new SG has no inbound rules and one outbound allowing all; allow-only rules; security groups stateful, network ACLs stateless and subnet-level
- AWS VPC docs — NAT gateway: private-subnet instances can connect out, external services can't initiate back in; internet gateway does NAT for IPv4; egress-only internet gateway for IPv6
- GCP VPC firewall docs — each rule applies to incoming (ingress) or outgoing (egress), not both; priority (lowest number wins) + allow/deny action; the default network ships default-allow-internal / ssh / rdp / icmp
- Kubernetes docs — pod is not isolated by default; isolation is per direction (policyTypes); default-deny = select all pods with no rules; L3/L4 only; node traffic always allowed; needs a CNI that enforces it
- Cloudflare Tunnel docs — cloudflared makes outbound-only connections; origin needs no publicly routable IP
- Docker docs — Docker and ufw are incompatible: published container ports are DNAT'd in the nat table before ufw's INPUT/OUTPUT chains

**Links**
- AWS VPC security group rules: https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html
- AWS NAT gateway: https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html
- GCP firewall: https://cloud.google.com/firewall/docs/firewalls
- Kubernetes NetworkPolicy: https://kubernetes.io/docs/concepts/services-networking/network-policies/
- Cloudflare Tunnel: https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/
- Docker & ufw: https://docs.docker.com/engine/network/packet-filtering-firewalls/
