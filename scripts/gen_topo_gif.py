#!/usr/bin/env python3
"""Generate 'quescom-network' animated topology GIF (data-flow + Starlink failover)."""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1240, 780
BG = (2, 6, 23)          # slate-950
GRID = (30, 41, 59)
FG  = (226, 232, 240)
DIM = (148, 163, 184)
CYAN=(34,211,238); EM=(52,211,153); AMB=(251,191,36); ROS=(251,113,133)
VIO=(167,139,250); SLO=(148,163,184)

def font(sz, bold=False):
    for p in (r"C:/Windows/Fonts/arialbd.ttf", r"C:/Windows/Fonts/arial.ttf", r"C:/Windows/Fonts/consolab.ttf"):
        try:
            return ImageFont.truetype(p, sz)
        except Exception:
            continue
    return ImageFont.load_default()

F_title = font(26, True)
F_head  = font(17, True)
F_body  = font(14)
F_small = font(11)

def box(d, xy, wh, label, fill, stroke, label_font=None, sub=None):
    x,y,w,h = *xy, *wh
    d.rounded_rectangle([x,y,x+w,y+h], radius=8, fill=fill, outline=stroke, width=2)
    lf = label_font or F_head
    xx = x + w/2
    if sub:
        yy = y + h/2 - 9
        tb = d.textbbox((0,0), label, font=lf)
        d.text((xx-(tb[2]-tb[0])/2, yy-((tb[3]-tb[1])/2)), label, font=lf, fill=FG)
        sf = F_small
        tb2 = d.textbbox((0,0), sub, font=sf)
        d.text((xx-(tb2[2]-tb2[0])/2, yy+16-((tb2[3]-tb2[1])/2)), sub, font=sf, fill=DIM)
    else:
        tb = d.textbbox((0,0), label, font=lf)
        d.text((xx-(tb[2]-tb[0])/2, y+h/2-((tb[3]-tb[1])/2)), label, font=lf, fill=FG)
    return (x,y,w,h)

def arrow(d, p1, p2, color, dashed=False, lw=3):
    x1,y1,x2,y2 = *p1, *p2
    dx,dy = x2-x1, y2-y1
    L = math.hypot(dx,dy) or 1
    ux,uy = dx/L, dy/L
    # shorten to box edge roughly
    sx, sy = x1+ux*(4), y1+uy*(4)
    ex, ey = x2-ux*(6), y2-uy*(6)
    if dashed:
        _dashed(d, (sx,sy,ex,ey), color, lw=lw)
    else:
        d.line([sx,sy,ex,ey], fill=color, width=lw)
    # arrowhead
    hx, hy = ex, ey
    a = math.atan2(ey-sy, ex-sx)
    for ang in (a+math.pi*(150/180), a-math.pi*(150/180)):
        d.line([hx,hy, hx+14*math.cos(ang), hy+14*math.sin(ang)], fill=color, width=lw)

def _dashed(d, seg, color, lw=3, dash=9, gap=6):
    x1,y1,x2,y2 = seg
    L = math.hypot(x2-x1, y2-y1) or 1
    ux,uy = (x2-x1)/L, (y2-y1)/L
    t = 0.0
    while t < L:
        e = min(t+dash, L)
        d.line([x1+ux*t, y1+uy*t, x1+ux*e, y1+uy*e], fill=color, width=lw)
        t = e + gap

def point_on(p1,p2,t):
    return (p1[0]+(p2[0]-p1[0])*t, p1[1]+(p2[1]-p1[1])*t)

def draw_frame(t, NF):
    img = Image.new("RGB",(W,H), BG)
    d = ImageDraw.Draw(img)
    # grid
    for gx in range(0,W,40):
        d.line([gx,0,gx,H], fill=GRID, width=1)
    for gy in range(0,H,40):
        d.line([0,gy,W,gy], fill=GRID, width=1)
    # title
    d.text((24,18), "QUESCOM", font=F_title, fill=FG)
    d.text((24,52), "Internet Service Provider  ·  Chipinge, Zimbabwe", font=F_body, fill=DIM)
    d.text((W-24-360,18), "ISP Network · Data-Flow & Failover", font=F_body, fill=CYAN)

    fill_tr = lambda a: (8,51,68,int(255*a))
    fill_em = lambda a: (6,78,59,int(255*a))
    fill_am = lambda a: (120,53,15,int(a*255))
    fill_ro = lambda a: (136,19,55,int(a*255))
    fill_ex = lambda a: (30,41,59,int(a*255))

    # ---- INTERNET (top)
    box(d, (640,110),(520,70), "INTERNET", fill_em(0.4), EM, F_head, "Uplink carriers + WAN")
    # ADSL OOB / remote mgmt
    box(d, (50,120),(250,78), "ADSL · OOB", fill_ro(0.45), ROS, F_head, "Remote management")
    # UISP + NOC (right col)
    box(d, (950,120),(250,98), "UISP", fill_am(0.45), AMB, F_head, "AAA · Billing · Bandwidth")
    box(d, (950,240),(250,80), "NOC · BACKUP", fill_ex(0.6), SLO, F_head, "Monitoring · DR")

    # failover window
    fo = (t >= int(NF*0.48)) and (t < int(NF*0.72))
    fibre_active = not fo

    # ---- links from internet
    cloud_L = (880-260+200, 110)  # 200ish
    starlink_L = (1140,110)
    rtop = (640-120+10, 345)      # router top area
    # fibre
    arrow(d, (760,110),(560,320), EM if fibre_active else DIM, lw=4)
    arrow(d, (1120,110),(920,320), AMB if fo else DIM, dashed=True, lw=3)
    if fo:
        # starlink pulse ring on router
        d.ellipse([-(4),0,0,0])  # noop
    # ADSL + UISP to router
    arrow(d, (300,180),(430,330), ROS, dashed=True, lw=2)
    arrow(d, (950,230),(840,380), AMB, dashed=True, lw=2)

    # ---- ENTERPRISE ROUTER
    box(d, (420,320),(320,95), "ENTERPRISE", fill_tr(0.4), CYAN, F_head, "Edge router · firewall · NAT")
    rout_xy = (420,320,320,95)

    rsw1 = (505-200+120, 505)     # sw1 top
    rsw2 = (700,505)              # sw2 top
    arrow(d, (560,415),(450,500), CYAN, lw=3)
    arrow(d, (620,415),(715,500), CYAN, lw=3)

    # ---- POE SWITCHES (with VLANs)
    box(d, (300,500),(205,88),"SW-1", fill_em(0.4), EM, F_head, "8×PoE · VLANs")
    box(d, (565,500),(205,88),"SW-2", fill_em(0.4), EM, F_head, "8×PoE · VLANs")

    # sw -> hub APs
    a1 = (402,588); a2=(668,588); a3=(1085,588)
    arrow(d, (400,588),(320,650), EM, lw=3)
    arrow(d, (430,588),(600,650), EM, lw=3)
    arrow(d, (700,588),(670,650), EM, lw=3)
    arrow(d, (760,588),(1020,650), EM, lw=3)

    # ---- HUB APs (PTMP)
    box(d, (150,650),(230,70),"AP-H1", fill_vio, lw0 if False else 1) if False else box(d, (160,650),(220,72), "AP-H1 · PTMP", fill_tr(0.4), CYAN, F_small)
    box(d, (545,650),(220,72), "AP-H2 · PTMP", fill_tr(0.4), CYAN, F_small)
    box(d, (930,650),(220,72), "AP-H3 · PTMP", fill_tr(0.4), CYAN, F_small)

    # beams to repeaters (arc-ish): draw fan lines
    for (ax,ay),(rx,ry),col in [((165,722),(135,756),CYAN),((605,722),(600,756),CYAN),((1030,722),(1065,756),CYAN)]:
        pass

    # ---- REPEATER STATIONS (bottom)
    reps = [ (60,730), (505,730), (960,730) ]
    for i,(rx,ry) in enumerate(reps,1):
        box(d, (rx,ry),(250,42), f"REP-{i} · 3×AP · ≥4 CPE", fill_em(0.4), EM, F_small)

    # footer legend
    d.text((24,H-38), "Main: 10Gb dedicated fibre  ·  Backup: Starlink  ·  2×8-PoE VLAN switches  ·  3× UBNT PTMP APs  ·  3 repeater stations  ·  79× UBNT M5 NanoStation CPEs  ·  UISP AAA/billing/bandwidth", font=F_small, fill=DIM)

    # ---- ANIMATED PACKETS ----
    phase = (t / NF)
    def pdot(p1,p2,off,c):
        tt = (phase*2 + off) % 1.0
        x,y = point_on(p1,p2,tt)
        d.ellipse([x-6,y-6,x+6,y+6], fill=c)
    if fibre_active:
        pdot((760,110),(560,320),0.0,EM)
        pdot((760,110),(560,320),0.5,EM)
    else:
        pdot((1120,110),(920,320),0.0,AMB)
    pdot((560,415),(450,500),0.2,CYAN)
    pdot((620,415),(715,500),0.7,CYAN)
    pdot((400,588),(320,650),0.3,EM)
    pdot((760,588),(1020,650),0.6,EM)

    # wireless beam sweep to repeaters
    for (ax,ay),rx in [((250,722),185),((725,722),630),((1110,722),1085)]:
        pass
    # simple beam dots
    beam_t = (phase*1.5) % 1.0
    d.line([165,715,120,742], fill=CYAN, width=2)
    d.line([665,715,640,742], fill=CYAN, width=2)
    d.line([1045,715,1090,742], fill=CYAN, width=2)

    if fo:
        # failover badge
        d.rounded_rectangle([300,150,520,190], radius=8, fill=ROS, outline=ROS)
        tb=d.textbbox((0,0),"STARLINK FAILOVER",font=F_head)
        d.text((410-(tb[2]-tb[0])/2,170-((tb[3]-tb[1])/2)),"STARLINK FAILOVER",font=F_head,fill=(255,255,255))

    return img

F_total = 40
frames=[]
for t in range(F_total):
    frames.append(draw_frame(t,F_total))

out = r"C:/Users/Cloud-Sec/hermes-first-task/gh-staging/quescom-network/assets/topology-animated.gif"
import os
os.makedirs(os.path.dirname(out), exist_ok=True)
frames[0].save(out, save_all=True, append_images=frames[1:], duration=150, loop=0, optimize=True)
print("GIF written:", out, os.path.getsize(out)//1024, "KiB,", len(frames), "frames")
