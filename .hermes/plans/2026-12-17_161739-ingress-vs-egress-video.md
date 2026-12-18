# Ingress vs Egress — a DevOps networking explainer (plan)

**Goal:** A 6–7 minute voiceover-led YouTube explainer on ingress and egress as the two directions of every network path — what they mean at every layer (cloud, Kubernetes, on-prem, app), and how to lock each one down for access and security. The viewer leaves able to draw the inbound path and the outbound path of their own stack and name the control point at each layer.

**Core promise:** Ingress = inbound, egress = outbound, at every layer. Then: inbound is hardened with a front door, outbound with an allowlist — and most stacks leave outbound wide open.

**Audience:** DevOps / platform engineers. Decided depth: cloud-neutral primer, then AWS/GCP firewall pairs, then Kubernetes (Ingress resource + NetworkPolicy), then the zero-trust pattern (no inbound ports). No pricing chart (user: focus is access & security, not the bill).

**Format:** 1080p30, H.264 + AAC, 16:9, ~6:30–7:00. VO-led (same voice as the Dense vs MoE video: `en-US-AndrewMultilingualNeural`), scene duration = clip + 0.35 s lead-in + 0.6 s tail.

**Title options:** "Ingress is inbound. Egress is outbound. — the map of every network path" / "Ingress vs Egress — and why your egress is wide open" / "The two directions of cloud networking (and where they're enforced)". Primary: **"Ingress vs Egress: the two directions of every network path"**.

**Thumbnail:** cream bg, two big arrows — a blue arrow INTO a box ("INGRESS"), an ink arrow OUT of it ("EGRESS") — with a red lock on the egress arrow, text "OPEN OUT?" / "LOCK IT". 1280×720.

---

## Verified facts bank (read from authoritative docs, 2026-12-17)

| Claim | Source |
|---|---|
| AWS security group rules apply to **inbound (ingress)** or **outbound (egress)**; you can specify allow rules, not deny rules; a new SG has **no inbound rules** (none allowed) and **one outbound rule allowing all outbound** | AWS VPC docs, Security group rules |
| Security groups are **stateful**; network ACLs are **stateless** (return traffic is not automatically allowed), subnet-level, and **support deny rules** | AWS VPC docs, NACLs |
| **Internet gateway** does NAT for IPv4; resources on the internet can **initiate** connections to your public IP/subnet | AWS VPC docs, IGW |
| **NAT gateway**: private-subnet instances can connect **out** to services outside the VPC, but external services **can't initiate** a connection back in | AWS VPC docs, NAT gateways |
| **Egress-only internet gateway** = outbound-only IPv6 path (counterpart to NAT gateway for IPv6) | AWS VPC docs, egress-only IGW |
| GCP firewall: each rule applies to **incoming (ingress) or outgoing (egress)** connections, not both; priority = lowest number wins; allow or deny action; impli icit action if no rule matches | GCP VPC firewall docs |
| GCP default network ships pre-populated **ingress** rules `default-allow-internal`, `default-allow-ssh` (tcp:22, 0.0.0.0/0), `default-allow-rdp` (tcp:3389), `default-allow-icmp` — a classic footgun | GCP VPC firewall docs |
| **Kubernetes NetworkPolicy**: pod is **not isolated** by default; a pod is isolated for egress only if a NetworkPolicy that selects it has `Egress` in `policyTypes`; isolation is per-direction; **default-deny** = create a policy selecting all pods with no rules, and it's per direction | Kubernetes docs, Network Policies |
| NetworkPolicy is enforced by the **CNI plugin** — "creating a NetworkPolicy resource without a controller that implements it will have no effect" | Kubernetes docs |
| NetworkPolicy is **L3/L4**; traffic to/from the **node** a pod runs on is always allowed; it can't do DNS-name-based rules (L7) | Kubernetes docs |
| **Cloudflare Tunnel**: `cloudflared` makes **outbound-only** connections to Cloudflare — origin needs **no publicly routable IP**; "serve traffic … without being vulnerable to attacks that bypass Cloudflare" | Cloudflare Docs, Tunnel |
| **Kubernetes Ingress** = HTTP routing into the cluster (host/path → Service), needs an ingress controller; it is **ingress only** — nothing for egress | Kubernetes docs, Ingress |
| Data transfer IN to AWS is $0/GB — only fact we keep from the bill, one line max, optional | AWS EC2 pricing page |
