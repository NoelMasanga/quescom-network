# Quescom Internet Services — Chipinge, Zimbabwe

**A production ISP network I designed, operated and owned** — fibre edge, 6 GHz PTMP backhaul, per-site VLANs and a UISP-driven Linux ops box — documented as a sanitized, portfolio-grade project.

| | |
|---|---|
| **Company** | Quescom Internet Services — ISP · Chipinge, Zimbabwe |
| **Owner / Operator** | Noel Masanga (designed, operated & owned — 12 years) |
| **Scale** | ~79 subscriber CPEs across 3 remote sites · 350+ commercial/municipal/educational client base |
| **WAN** | **2 Gb/s / 2 Gb/s dedicated fibre** (PPPoE) |
| **Visuals** | [Animated GIF](assets/topology-animated.gif) · [Interactive diagram](topology.html) |

> **Sanitized & shareable.** This repo documents the *generic architecture* — no live client names, credentials, or identifying site data. It mirrors the network described on my CV, so it doubles as verifiable proof for hiring managers.

---

## Network at a glance

```
   [ ISP — 2 Gb/s / 2 Gb/s dedicated fibre (PPPoE) ]          [ Starlink — backup ]
                        \                                          /
                    [  MIKROTIK CORE ROUTER   ]
                    [ 192.168.88.1/24 · queues]
                        |            \
                 [ SW-CORE-1 8×PoE ]  [ SW-CORE-2 8×PoE ]   ← failover link between them; VLAN trunk/tagged
                        |            \
                          [ 6 GHz BASESTATION POLE ]
                    (3× PowerBeam radios — BB-1/2/3, single pole, PTMP)
                     |              |              |
            [ SITE A ]          [ SITE B ]          [ SITE C ]
            10.10.10.0/24       20.20.20.0/24      30.30.30.0/24
            2 APs (2.4+5 GHz)   3× 5 GHz APs        1× 5 GHz AP
            40 CPEs (bridge)    33 CPEs (bridge)    6 CPEs (bridge)
        [ LINUX SERVER — UISP · NOC · Tailscale · AnyDesk ]   [ NOC · backups ]
```

Open **[topology.html](topology.html)** for the **interactive** version (hover/click any device, layer detail, full reference), or the **[animated GIF](assets/topology-animated.gif)** showing live data-flow.

---

## Architecture

| Layer | Component | Details |
|---|---|---|
| **WAN edge** | 2 Gb/s / 2 Gb/s dedicated fibre | Primary unshared uplink, terminated via **PPPoE**; optional **Starlink** backup |
| | MikroTik core router | **192.168.88.1/24** · PPPoE client · **queues (per-customer bandwidth shaping)** · NAT · firewall · VLAN routing |
| **Distribution** | SW-CORE-1 / SW-CORE-2 · 8-port PoE | **VLAN trunk/tagged**, segmented · **failover link between them** |
| **Backbone** | 6 GHz (PowerBeam) | **3 radios on one basestation pole** · point-to-multipoint 6 GHz |
| **Site A** | gigabit switch · 10.10.10.0/24 | 2 access APs (2.4 GHz + 5 GHz) · 40 CPEs |
| **Site B** | gigabit switch · 20.20.20.0/24 | 3× 5 GHz access APs · 33 CPEs |
| **Site C** | gigabit switch · 30.30.30.0/24 | 1× 5 GHz access AP · 6 CPEs |
| **Access** | CPEs (bridge mode) | UBNT **NanoStation loco / NanoBeam** · VLAN-tagged, segmented end-to-end |
| **OPS/OSS** | Linux server | Self-hosted **UISP** (AAA · billing · bandwidth) + **NOC monitoring** + **Tailscale** & **AnyDesk** for remote management · off-site backups |

## Addressing / VLAN

| Logical role | Subnet |
|---|---|
| Router LAN | 192.168.88.1/24 (PPPoE WAN) |
| Site A switch | 10.10.10.0/24 |
| Site B switch | 20.20.20.0/24 |
| Site C switch | 30.30.30.0/24 |
| Management (Linux · UISP/NOC) | 10.255.0.0/24 |

VLAN IDs (sample): **mgmt 10 · backhaul 20 · access 100+**. All switches run **VLAN tagging** and are segmented; CPEs are **bridge mode**.

## Reliability

1. **2 Gb/s / 2 Gb/s dedicated WAN** (+ optional Starlink backup).
2. **Core switch failover** (SW-1 ↔ SW-2), **6 GHz backbone on one pole** with per-site backhaul.
3. **Out-of-band ADSL management + Tailscale/AnyDesk** reach the edge during an event; **off-site backups** for configs/UISP/docs.

---

## Optional: Docker-based NOC monitoring

A lightweight monitoring plane for this topology on Docker — Prometheus + Grafana (scrape router/switches/APs, per-site signal & throughput). See [`docker-compose.noc.yml`](docker-compose.noc.yml).

```bash
docker compose -f docker-compose.noc.yml up -d
# Grafana → http://localhost:3000   Prometheus → http://localhost:9090
```

## How to view

- **Interactive:** open `topology.html` in any browser (no dependencies).
- **Animated:** `assets/topology-animated.gif`.
- **Regenerate the animation:** `python scripts/gen_topo_gif5.py` (requires Pillow).

## Skills demonstrated

ISP & WISP operations (12-years owner/operator) · PPPoE routing & MikroTik queue shaping · VLAN segmentation & switch failover · 6 GHz PTMP backhaul design · UISP / AAA / OSS-BSS · Linux remote ops (Tailscale, AnyDesk) · Docker/NOC monitoring & automation · technical documentation & diagramming.

## License

MIT — see [LICENSE](LICENSE). Diagrams and text © Quescom / Noel Masanga, published sanitized for portfolio purposes.
