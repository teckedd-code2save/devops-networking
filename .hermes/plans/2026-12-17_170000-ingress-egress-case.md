# Ingress vs Egress — VPS walkthrough (plan v2: add the concrete case, keep ≤ 8:00)

**Goal:** Add a concrete engineering case to the existing 7:29 video without going past 8:00. Case = **one small web app on a single VPS**: user → Caddy (443) → app on loopback → Postgres on loopback, and an egress allowlist. The viewer sees both directions in real commands.

**Hard cap:** 8:00 (480 s). Current: 447.7 s = 7:27.7. Budget for the insert: **≤ 150 s** → must trim ~90 s of the abstract material first (see trim list).

**Case (grounded):**
- ingress: open 443 + 80 only (80 for ACME), everything else denied. Nothing but Caddy binds a public interface; the app and Postgres listen on 127.0.0.1.
- egress: default deny, allow the specific destinations (Postgres is local; package registry; the one SaaS API), plus DNS.
- the footgun: **Docker and ufw are incompatible** — a published container port is DNAT'd in the nat table before ufw's INPUT/OUTPUT chains run, "effectively ignoring your firewall configuration" (Docker docs). → demonstrate with a publish to 0.0.0.0.

## Trim list (to free ~90 s)

| Cut | Now | Frees |
|---|---|---|
| s2 "Two words, one wire" examples | 30.0 s | ~30 s (fold 2 examples into s1) |
| s5 stateful/stateless table | 33.2 s | shrink to ~20 s |
| s11 "Nothing in. One out." | 23.3 s | fold into s10's takeaway |
| s9 "Four caveats" reduce to 2 cards | 35.6 s | ~20 s |
| **recover** | | **~90 s** |

New timeline target: 447.7 − 90 + 150 ≈ **508 s = 8:28** — too much. Tighter: cut 110 s, add 130 s → 468 s = **7:48**. OK.

## New scenes (after s10, the tunnel/inversion section — the case is the payoff)

| id | VO | ~s | Scene |
|---|---|---|---|
| case1 | "Let's make that concrete. One small web app on a single VPS: a domain, a Caddy on 443, an app on port 3000, and Postgres. Right now, what can reach what?" | 18 | box diagram: internet → 443 Caddy → 127.0.0.1:3000 app → 127.0.0.1:5432 PG; all bound 0.0.0.0 in red |
| case2 | "Lock ingress first. One port: 443. And 80, only so Let's Encrypt can answer a challenge. The app and the database bind to 127.0.0.1, so they are not on the internet at all. `ufw default deny incoming` gives you exactly that." | 22 | ufw status output + `netstat` showing 127.0.0.1:3000 / 127.0.0.1:5432 |
| case3 | "Now outbound. The app needs the database, the package registry on deploy, and one SaaS API. Everything else should be denied. `ufw default deny outgoing`, then allow those three destinations." | 20 | egress table: allow 10.0.0.0/8? no: allow 127.0.0.1:5432 is local; allow registry host:443, saas host:443, DNS 53 |
| case4 | "Here is the trap that eats an afternoon: Docker and ufw do not see each other. A published container port is NAT'd before the firewall, so a `-p 0.0.0.0:5432` quietly ignores your ufw rules. Publish to 127.0.0.1, or put the rule in the Docker chain." | 24 | terminal: `docker port db`; the README note; ufw says REJECT but connection works |
| case5 | "And that is the whole case on one screen: inbound — one door, 443, TLS in front, nothing else listening. outbound — a list of three destinations, denied by default. Same pair, one machine." | 20 | two-column before/after card |

## Facts to cite
- Docker docs: "Docker and ufw use firewall rules in ways that make them incompatible … packets are diverted before it reaches the INPUT and OUTPUT chains that ufw uses … effectively ignoring your firewall configuration."
- ufw docs: `Default: deny (incoming), allow (outgoing)` after `ufw enable`; `ufw default deny incoming`; `ufw allow 443/tcp`.
- Caddy `reverse_proxy localhost:4000` upstream syntax (`127.0.0.1:4000`, `localhost:4000`).
- Docker published ports: "all ports of containers on bridge networks are accessible from the Docker host" / not accessible from outside unless published.

## Files
- new scenes: `scene_case1.py` … `scene_case5.py` (or s11a–s11e)
- edited scene list + `order` in `render.py`, `vo_script.json` adds the 5 case lines
- `make_extras.py` chapters updated
- keep total ≤ 480 s: print total before render

## Verification
- ffprobe duration ≤ 480 s
- whisper round-trip on final audio: whole script incl. case
- vision per new scene + one final frame per chapter
