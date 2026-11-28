#!/usr/bin/env python3
"""Quescom GIF v5: owner header, 2/2Gb, queues, SW failover, one-pole 6GHz, Linux ops box, CPEs around sites."""
import math, os
from PIL import Image, ImageDraw, ImageFont
W,H=1320,1000
BG=(2,6,23); GR=(30,41,59); FG=(226,232,240); DIM=(148,163,184)
CY=(34,211,238); EM=(52,211,153); AM=(251,191,36); RO=(251,113,133); VI=(167,139,250); SL=(148,163,184)
def font(sz,bold=False):
    for p in (r"C:/Windows/Fonts/arialbd.ttf",r"C:/Windows/Fonts/arial.ttf",r"C:/Windows/Fonts/consolab.ttf"):
        try: return ImageFont.truetype(p,sz)
        except Exception: pass
    return ImageFont.load_default()
F_T=font(24,True); F_H=font(17,True); F_B=font(13); F_S=font(10); F_X=font(8)
def text(d,xy,s,f,col=FG,mm=True):
    tb=d.textbbox((0,0),s,font=f); x,y=xy
    if mm: x-=(tb[2]-tb[0])/2; y-=(tb[3]-tb[1])/2
    d.text((x,y),s,font=f,fill=col)
def rbox(d,x,y,w,h,lab,sub,fill,line,lf=F_B,ysub=11):
    d.rounded_rectangle([x,y,x+w,y+h],radius=8,fill=fill,outline=line,width=2)
    text(d,(x+w/2,y+h/2-8),lab,lf,FG); text(d,(x+w/2,y+h/2+ysub),sub,F_S,DIM)
def arrow(d,p1,p2,c,lw=3,dash=None):
    x1,y1,x2,y2=*p1,*p2; L=math.hypot(x2-x1,y2-y1) or 1; u,v=(x2-x1)/L,(y2-y1)/L
    ex,ey=x2-u*7,y2-v*7
    if dash:
        t=0; ds,ga=dash
        while t<L:
            e=min(t+ds,L); d.line([x1+u*t,y1+v*t,x1+u*e,y1+v*e],fill=c,width=lw); t=e+ga
    else: d.line([x1+u*4,y1+v*4,ex,ey],fill=c,width=lw)
    a=math.atan2(ey-y1-v*4,ex-x1-u*4)
    for an in (a+math.radians(150),a-math.radians(150)): d.line([ex,ey,ex+11*math.cos(an),ey+11*math.sin(an)],fill=c,width=lw)
def ap(d,cx,cy,c=EM):
    d.line([cx,cy,cx,cy-14],fill=c,width=3); d.arc([cx-6,cy-14,cx+6,cy-2],80,260,fill=c,width=2)
def cpe(d,cx,cy,c=CY):
    d.line([cx,cy,cx,cy-8],fill=c,width=2); d.rounded_rectangle([cx-5,cy,cx+5,cy+6],radius=1,fill=c)
def draw(t,NF):
    img=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(img)
    for gx in range(0,W,40): d.line([gx,0,gx,H],fill=GR,width=1)
    for gy in range(0,H,40): d.line([0,gy,W,gy],fill=GR,width=1)
    text(d,(24,22),"QUESCOM INTERNET SERVICES",F_T,FG,False)
    text(d,(24,56),"Designed, operated & owned by Noel Masanga  ·  Chipinge, Zimbabwe  ·  (sanitized)",F_B,DIM,False)
    A=lambda a:(8,51,68,int(255*a)); E=lambda a:(6,78,59,int(255*a)); B=lambda a:(120,53,15,int(255*a)); R=lambda a:(136,19,55,int(255*a)); X=lambda a:(30,41,59,int(255*a))
    fo=int(NF*0.45)<=t<int(NF*0.72); fibre=not fo
    # cloud
    d.ellipse([300,110,760,230],fill=E(0.45),outline=EM,width=3)
    text(d,(530,158),"ISP / INTERNET",F_H,FG); text(d,(530,186),"2 Gb/s / 2 Gb/s DEDICATED FIBRE",F_S,DIM)
    arrow(d,(420,230),(505,320),EM if fibre else DIM,lw=4)
    arrow(d,(610,230),(615,320),EM if fibre else DIM,lw=4)
    arrow(d,(740,230),(1000,330),AM if fo else DIM,dash=(8,6),lw=3)
    if fo: text(d,(880,240),"STARLINK FAILOVER",F_S,AM)
    # OOB + Linux ops box
    rbox(d,60,300,200,60,"ADSL · OOB","remote mgmt",R(0.45),RO,F_B)
    arrow(d,(260,330),(430,340),RO,lw=2,dash=(6,5))
    rbox(d,1010,120,280,150,"LINUX SERVER","UISP · NOC · Tailscale · AnyDesk",B(0.5),AM,F_B,ysub=3)
    text(d,(1150,236),"AAA · billing · bandwidth",F_X,DIM); text(d,(1150,252),"off-site backups",F_X,DIM)
    arrow(d,(1080,200),(800,340),AM,lw=2,dash=(6,5))
    # router
    rbox(d,420,320,390,96,"MIKROTIK CORE ROUTER","192.168.88.1/24 · PPPoE · queues = shaping",A(0.5),CY,F_H,ysub=3)
    text(d,(615,392),"NAT · firewall · VLAN routing",F_X,DIM)
    # core switches + failover
    rbox(d,330,460,240,56,"SW-CORE-1 · 8×PoE","VLAN trunk",E(0.4),EM,F_S)
    rbox(d,640,460,240,56,"SW-CORE-2 · 8×PoE","VLAN trunk",E(0.4),EM,F_S)
    arrow(d,(620,416),(450,460),CY,lw=3); arrow(d,(700,416),(760,460),CY,lw=3)
    arrow(d,(570,488),(640,488),AM,lw=2,dash=(6,5))
    text(d,(605,478),"FAILOVER",F_X,AM)
    # basestation pole (one point) + 6GHz radios
    px=620
    d.line([px,580,px,470],fill=VI,width=7); d.line([px-20,580,px+20,580],fill=VI,width=6)
    for k in range(3):
        yy=468+k*34; d.rectangle([px-8,yy,px+8,yy+13],fill=VI)
        side = 1 if k%2==0 else -1
        ttxt=f"6GHz BB-{k+1}"
        text(d,(px+side*44, yy+6), ttxt, F_X, FG)
        d.line([px+8,yy+6, px+side*33, yy+6], fill=VI, width=1)
    text(d,(px,600),"POWERBEAM · ONE BASESTATION POLE",F_S,FG); text(d,(px,616),"PTMP 6 GHz",F_X,DIM)
    arrow(d,(450,516),(600,556),EM,lw=3); arrow(d,(760,516),(640,556),EM,lw=3)
    # sites
    sites=[(240,"A","10.10.10.0/24",2,40,"2.4G·5G"),(620,"B","20.20.20.0/24",3,33,"3× 5G"),(1000,"C","30.30.30.0/24",1,6,"1× 5G")]
    text(d,(640,650),"ACCESS — per-site gigabit switches · VLAN segmented · bridge-mode CPEs",F_S,CY)
    for i,(sx,lab,sub,na,nc,band) in enumerate(sites):
        arrow(d,(px,616),(sx,686),VI,lw=3,dash=(5,6))
        d.rounded_rectangle([sx-120,686,sx+120,738],radius=8,fill=X(0.55),outline=(66,80,104),width=2)
        text(d,(sx,708),f"SITE {lab} — gigabit SW",F_B,FG); text(d,(sx,726),sub,F_X,DIM)
        ar=[-55,0,55][:na]
        for j in range(na): ap(d,sx+ar[j],756)
        text(d,(sx,778),band,F_X,DIM)
        ox=300 if na==3 else 260 if na==2 else 150
        d.ellipse([sx-ox//2,790,sx+ox//2,850],fill=X(0.5),outline=(66,80,104),width=2)
        text(d,(sx,812),f"{nc} CPEs · bridge",F_B,FG)
        for j in range(3): cpe(d,sx-40+j*40,832)
    # animated packets (richer flow)
    ph=t/NF
    def pd(p1,p2,o,c):
        tt=(ph*2+o)%1.0
        x=p1[0]+(p2[0]-p1[0])*tt; y=p1[1]+(p2[1]-p1[1])*tt
        d.ellipse([x-6,y-6,x+6,y+6],fill=c)
    if fibre: pd((420,230),(505,320),0.0,EM); pd((610,230),(615,320),0.5,EM)
    else: pd((740,230),(1000,330),0.0,AM)
    pd((620,416),(450,460),0.2,CY); pd((700,416),(760,460),0.7,CY)
    pd((450,516),(600,556),0.1,EM); pd((760,516),(640,556),0.6,EM)
    pd((py:=px,622),(240,686),0.2,VI); pd((px,622),(620,686),0.5,VI); pd((px,622),(1000,686),0.8,VI)
    d.rounded_rectangle([24,H-40,W-24,H-14],radius=6,fill=(15,23,42),outline=(51,65,85),width=1)
    text(d,(W/2,H-27),"2/2 Gb/s fibre · PPPoE router .88.1/24 (queues) · core VLAN w/ failover · 6 GHz on one pole · sites A/B/C (10/20/30.x) · 40/33/6 CPEs bridge · Linux UISP+NOC (Tailscale/AnyDesk)",F_X,DIM)
    return img
NF=44; frs=[]
for t in range(NF): frs.append(draw(t,NF))
out=r"C:/Users/Cloud-Sec/hermes-first-task/gh-staging/quescom-network/assets/topology-animated.gif"
frs[0].save(out,save_all=True,append_images=frs[1:],duration=160,loop=0,optimize=True)
print("GIF v5 written:",out,os.path.getsize(out)//1024,"KiB",NF)
