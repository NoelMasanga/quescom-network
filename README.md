# Quescom ISP — Chipinge, Zimbabwe

**A production ISP network architecture** — WAN edge, PTMP wireless backhaul and UISP-driven operations — documented as a sanitized, portfolio-grade project.

| | |
|---|---|
| **Company** | Quescom Internet Services (ISP) — Chipinge, Zimbabwe (founded 2011, 12 years of owner/operator) |
| **Scale** | 350+ commercial / municipal / educational client base, 79 remote CPEs across the coverage area |
| **Visuals** | [Animated GIF](assets/topology-animated.gif) · [Interactive diagram](topology.html) |

> **Sanitized & shareable.** This repo contains the *generic architecture* — no live client names, credentials, or identifying site data. It mirrors exactly the network described on my CV, so it doubles as a verifiable portfolio artifact.

---

## Network at a glance

```
         [ 10 Gb/s unshared fibre ]        [ Starlink — backup ]
                        \                        /
                     [ ENTERPRISE EDGE ROUTER ] <── [ ADSL · out-of-band mgmt ]
                        |            \
                [ SW-1 8×PoE VLANs ]  [ SW-2 8×PoE VLANs ]
                        |            \
        [ AP-H1 · PTMP ]  [ AP-H2 · PTMP ]   [ AP-H3 · PTMP ]   ← 3× Ubiquiti 5 GHz hub radios
                |              |               |
       [ REP-1 · 3×AP · ≥4 CPE ][ REP-2 · 3×AP · ≥4 CPE ][ REP-3 · 3×AP · ≥4 CPE ]  ← 3 repeater stations
                    backhaul CPEs (79× UBNT M5 NanoStation) feed back to the hub APs
        [ UISP — self-hosted: AAA · invoicing · bandwidth management ]    [ NOC · backups ]
```

Open **[topology.html](topology.html)** in any browser for the **interactive** version (hover any device for details; expand each repeater panel), or view the **[animated GIF](assets/topology-animated.gif)** showing live data-flow and Starlink failover.

---

## Architecture

| Layer | Component | Details |
|---|---|---|
| **WAN edge** | 10 Gb/s dedicated fibre | Unshared primary uplink to the ISP backbone |
| | Starlink | Automatic **backup** link — same edge router, failover logic |
| | ADSL (OOB) | Low-bandwidth **remote-management** channel reachable even when the main uplink/backhaul is down |
| **Core** | Enterprise edge router | Firewall / NAT / QoS / VLAN routing / WAN failover |
| **Distribution** | 2 × 8-port PoE switches | VLAN segmentation (voice, data, management, customer), PoE to APs, trunk to edge router |
| **Wireless** | 3 × Ubiquiti APs (PTMP) | 5 GHz point-to-multipoint hub radios — 3 sectors |
| **Backhaul** | 3 × repeater stations | Each with **3 APs**; each AP serves **≥ 4 CPE** |
| **Access** | 79 × UBNT M5 NanoStation CPEs | Shared across the hub APs; distant sites relay via repeaters back to the main APs |
| **OPS/OSS** | UISP (self-hosted) | **AAA** (RADIUS auth/accounting/authorization), **invoicing/billing**, **bandwidth / rate-limit** management — the central management plane for APs and CPEs |
| **Resilience** | NOC + backups | Monitoring dashboards; scheduled off-site backups of configs, UISP DB, and docs |

## VLAN & addressing

- **VLAN plan:** management / tr-unk voice / data / customer segments isolated at the edge switch; customer traffic VLAN-tagged end-to-end to the router.
- **AAA:** RADIUS (UISP-backed) authenticates subscribers, enforces per-customer rate limits, and feeds usage **accounting** straight into **billing/invoicing**.
- **Remote management:** edge + CPEs reachable over the OOB ADSL channel for out-of-band rescue.

## Reliability story

1. **Dual WAN** — 10 Gb/s fibre primary + Starlink backup with automated failover at the edge router.
2. **Repeater resilience** — 3 backhaul paths per distant site; PTMP sectors provide path diversity.
3. **OOB management + backups** — reachable and restorable even during an uplink event; off-site copies.

---

## Optional: Docker-based NOC monitoring

Want to run a lightweight monitoring plane for this topology on Docker (the same way I operate services in the lab)? A small **Prometheus + Grafana + UISP-style exporter** compose stack is included — see [`docker-compose.noc.yml`](docker-compose.noc.yml). It scrapes the router/switches/APs and renders per-site signal & throughput dashboards.

```bash
docker compose -f docker-compose.noc.yml up -d
# Grafana → http://localhost:3000   Prometheus → http://localhost:9090
```

## How to view

- **Interactive:** open `topology.html` in any browser (no dependencies, works offline).
- **Animated:** `assets/topology-animated.gif` anywhere that renders GIFs.
- **Regenerate the animation:** `python scripts/gen_topo_gif.py` (requires Pillow).

## Skills demonstrated

ISP & WISP operations · PTMP/backhaul wireless design · VLAN segmentation · WAN edge & failover engineering · UISP / AAA / OSS-BSS · systems & network support (Windows Server, Active Directory, M365) · Docker-based monitoring & automation · documentation and diagramming.

## License

MIT — see [LICENSE](LICENSE). Diagrams and text © Quescom / Noel Masanga, published sanitized for portfolio purposes.
