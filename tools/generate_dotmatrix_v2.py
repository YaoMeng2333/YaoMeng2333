#!/usr/bin/env python3
"""Animated dot-matrix profile assets v2: complete & exquisite, zero feature intel.
SMIL animation inside SVG (animates as <img> on GitHub, no JS)."""
import math, random, os
random.seed(2333)
BASE=os.path.join(os.path.dirname(__file__),'..')
OUT=os.path.join(BASE,'assets'); os.makedirs(OUT,exist_ok=True)
PAL=['#22d3ee','#818cf8','#a78bfa','#e879f9','#f472b6','#fbbf24']

def svg(w,h,body,bg='#070b1f'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
      f'<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
      f'<stop offset="0" stop-color="#0a1030"/><stop offset=".55" stop-color="{bg}"/><stop offset="1" stop-color="#1b0f33"/></linearGradient>'
      f'<linearGradient id="tx" x1="0" y1="0" x2="1" y2="0"><animate attributeName="x1" values="0;.35;0" dur="6s" repeatCount="indefinite"/><animate attributeName="x2" values="1;1.35;1" dur="6s" repeatCount="indefinite"/>'
      f'<stop offset="0" stop-color="#67e8f9"/><stop offset=".5" stop-color="#c4b5fd"/><stop offset="1" stop-color="#f9a8d4"/></linearGradient></defs>'
      f'<rect width="{w}" height="{h}" rx="28" fill="url(#bg)"/>'
      f'<rect x="2" y="2" width="{w-4}" height="{h-4}" rx="26" fill="none" stroke="#818cf8" stroke-opacity=".45" stroke-width="2"/>'
      + ''.join(body) + '</svg>')

def circ(x,y,r,c,o,anim=''):
    a=f'<animate attributeName="opacity" values="{o:.2f};{min(1,o*1.9):.2f};{o:.2f}" dur="{2.2+ (int(x+y)%5)*0.7:.1f}s" begin="{(int(x*3+y)%20)/10:.1f}s" repeatCount="indefinite"/>' if anim=='tw' else ''
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{c}" opacity="{o:.2f}">{a}</circle>'

def nebula(w,h,step=13,density=1.0):
    out=[]
    for y in range(step//2,h,step):
        for x in range(step//2,w,step):
            d=math.sin(x/w*6.28+1)*.5+math.cos(y/h*4.5)*.5
            cloud=math.exp(-((x/w-.22)**2+(y/h-.3)**2)*6)+math.exp(-((x/w-.8)**2+(y/h-.72)**2)*5)+math.exp(-((x/w-.55)**2+(y/h-.15)**2)*8)
            if random.random() < (0.16+0.5*cloud+0.22*abs(d))*density:
                c=PAL[int((x/w*3+y/h*2)%len(PAL))]
                out.append(circ(x,y,0.9+3.4*cloud*random.random()+1.4*abs(d),c,.3+.65*random.random(),'tw' if random.random()<.28 else ''))
    # bright stars with cross sparkle, pulsing
    for _ in range(26):
        x,y=random.uniform(20,w-20),random.uniform(16,h-16)
        out.append(f'<g opacity=".9"><animate attributeName="opacity" values=".25;1;.25" dur="{2.6+random.random()*2.4:.1f}s" begin="{random.random()*2:.1f}s" repeatCount="indefinite"/>'
          f'<circle cx="{x:.0f}" cy="{y:.0f}" r="2.4" fill="#fff"/>'
          f'<path d="M{x-9:.0f} {y:.0f} H{x+9:.0f} M{x:.0f} {y-9:.0f} V{y+9:.0f}" stroke="#bae6fd" stroke-width="1.4" stroke-linecap="round"/></g>')
    return out

def planet(cx,cy,R,step=10):
    out=[]
    for y in range(int(cy-R),int(cy+R),step):
        for x in range(int(cx-R),int(cx+R),step):
            dx,dy=(x-cx)/R,(y-cy)/R; d=dx*dx+dy*dy
            if d<=1:
                shade=1-d*.65; band=.5+.5*math.sin(dy*10+dx*2)
                c=['#22d3ee','#38bdf8','#818cf8','#a78bfa','#e879f9','#f472b6'][int(band*5.99)]
                out.append(circ(x,y,1.4+3.6*shade,c,.6+.4*shade))
    # two orbit rings, counter-rotating beads
    for (rx,ry,col,dur,rev) in [(R*1.62,R*.44,'#f472b6',14,0),(R*1.38,R*.62,'#22d3ee',20,1)]:
        ring=''.join(circ(cx+math.cos(math.radians(t))*rx,cy+math.sin(math.radians(t))*ry,2.5,col if t%60<30 else '#c4b5fd',.95) for t in range(0,360,4))
        beads=''.join(f'<circle r="5" fill="#fff"><animateMotion dur="{dur}s" begin="-{dur*i/3:.1f}s" repeatCount="indefinite" path="M{cx-rx:.0f} {cy:.0f} a{rx:.0f} {ry:.0f} 0 1 {0 if rev else 1} {2*rx:.0f} 0 a{rx:.0f} {ry:.0f} 0 1 {0 if rev else 1} {-2*rx:.0f} 0"/></circle>' for i in range(3))
        out.append(ring+beads)
    # bow, breathing scale
    bx,by=cx+R*.72,cy-R*.98; bow=[]; bs=max(.42,R/150)
    for sgn in(-1,1):
        for i in range(6):
            for j in range(6-i):
                bow.append(circ(bx+sgn*(7+i*9)*bs,by+(j-2.5)*8*bs,3.8*bs,'#f472b6' if i%2 else '#f9a8d4',1))
    bow.append(circ(bx,by,5.2*bs,'#fff',1))
    out.append(f'<g><animateTransform attributeName="transform" type="scale" values="1;1.09;1" dur="2.8s" repeatCount="indefinite" additive="sum"/>'
               f'<animateTransform attributeName="transform" type="translate" values="0 0;{-bx*.09:.0f} {-by*.09:.0f};0 0" dur="2.8s" repeatCount="indefinite" additive="sum"/>'+''.join(bow)+'</g>')
    return out

def text(x,y,s,size,fill='url(#tx)',anchor='middle',ls=2,weight='bold',op=1):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="\'Noto Serif CJK SC\',\'Noto Sans CJK SC\',serif" '
            f'font-size="{size}" font-weight="{weight}" letter-spacing="{ls}" fill="{fill}" opacity="{op}">{s}</text>')

# ---- HERO ----
b=nebula(1200,460)
b+=planet(300,230,118)
b.append('<rect x="500" y="92" width="620" height="330" rx="26" fill="#070b1f" fill-opacity=".62"/>')
b.append(text(790,168,'神楽坂妖夢',64,ls=10))
b.append(text(790,222,'KAGURAZAKA YŌMU',25,fill='#a5b4fc',ls=7))
b.append(text(790,286,'万物归一 · 一即万物',34,fill='#f9a8d4',ls=6))
b.append(text(790,338,'星球是秩序　星云是浪漫　克苏鲁是深渊',21,fill='#cbd5e1',ls=3,weight='normal'))
b.append(text(790,392,'· 按自己的心意，铸造自己的宇宙 ·',20,fill='#94a3b8',ls=2,weight='normal'))
open(f'{OUT}/hero-dot.svg','w').write(svg(1200,460,b))

# ---- WORKS cards ----
works=[('YōmuPlay','星云纪元','#22d3ee'),('Yōmu Journal','妖夢手札','#e879f9'),('Yōmu Termux','星云终端','#fbbf24')]
b=nebula(1200,300,step=15,density=.8)
for i,(name,sub,col) in enumerate(works):
    cx=205+i*395
    b.append(f'<rect x="{cx-175}" y="38" width="350" height="224" rx="24" fill="#0d1433" fill-opacity=".82" stroke="{col}" stroke-opacity=".65" stroke-width="2"><animate attributeName="stroke-opacity" values=".35;1;.35" dur="{3+i:.0f}s" repeatCount="indefinite"/><animate attributeName="stroke-width" values="2;3.4;2" dur="{3+i:.0f}s" repeatCount="indefinite"/></rect>')
    b+=planet(cx,128,44,step=8)
    b.append(text(cx,222,name,27,ls=1))
    b.append(text(cx,254,sub,19,fill='#cbd5e1',ls=5,weight='normal'))
open(f'{OUT}/works-dot.svg','w').write(svg(1200,300,b))

# ---- GODS ----
def god(cx,cy,kind):
    cols=['#34d399','#fbbf24','#fb7185','#a78bfa','#22d3ee']; c=cols[kind]; out=[]
    for y in range(-105,106,10):
        for x in range(-105,106,10):
            d=math.hypot(x,y)/105; inside=False
            if kind==0: # Cthulhu: head + tentacle beard + wings
                inside=(d<.62 and y<40) or (y>=20 and abs(x)<62 and abs(math.sin(x*.16+y*.05))>.35) or (abs(x)>55 and abs(x)<105 and y>-55 and y<25 and abs(y+ (abs(x)-55)*.7)<26)
            elif kind==1: # Hastur: hooded robe + crown spikes
                inside=(abs(x)<64-(y+80)*.16 and y>-72 and y<95) or (y<-72 and abs(x)<58 and (x//16)%2==0)
            elif kind==2: # Cthugha flame
                inside=(d<.72 and random.random()>.18) or (y<-40 and abs(x)<34*(1-(-y-40)/75) and random.random()>.3)
            elif kind==3: # Nyarlathotep mask + tentacle arms
                inside=(abs(x)<46 and y>-78 and y<52 and abs(x)<46-abs(y+10)*.22) or (y>30 and abs(abs(x)-70)<13 and y<100)
            else: # Yog orbs ring + keyhole core
                inside=abs(d-.68)<.17 or d<.2 or (abs(x)<11 and y>0 and y<62)
            if inside:
                fl='tw' if kind==2 and random.random()<.4 else ''
                out.append(circ(cx+x,cy+y,1.5+3.2*(1-d),c,.55+.45*(1-d),fl))
    # blinking eyes
    for ex in(-26,26):
        out.append(f'<ellipse cx="{cx+ex}" cy="{cy-16}" rx="5.5" ry="5.5" fill="#fff">'
                   f'<animate attributeName="ry" values="5.5;5.5;0.6;5.5" keyTimes="0;.92;.96;1" dur="{3.4+kind*.7:.1f}s" begin="{kind*.8:.1f}s" repeatCount="indefinite"/></ellipse>')
    return out
b=nebula(1200,360,step=14,density=.85)
names=['克苏鲁','黄衣之王','克图格亚','奈亚拉托提普','犹格·索托斯']
for i in range(5):
    cx=128+i*236
    b.append(f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 {-7-i*1.5:.0f};0 0" dur="{3.6+i*.55:.1f}s" begin="{i*.4:.1f}s" repeatCount="indefinite"/>'+''.join(god(cx,158,i))+'</g>')
    b.append(text(cx,322,names[i],21,ls=3))
open(f'{OUT}/gods-dot.svg','w').write(svg(1200,360,b))

# ---- DIVIDER traveling wave ----
b=[]
for x in range(14,1200,15):
    for ph,col,r in [(0,'#f472b6',3.6),(1,'#22d3ee',2.4)]:
        y=34+math.sin(x/85+ph*3.14)*17
        b.append(f'<circle cx="{x}" cy="{y:.0f}" r="{r}" fill="{col}" opacity=".9">'
                 f'<animate attributeName="cy" values="{y:.0f};{68-y:.0f};{y:.0f}" dur="3.2s" begin="{-x/300:.2f}s" repeatCount="indefinite"/></circle>')
b.append(text(600,42,'✦',20,fill='#fff',ls=0))
open(f'{OUT}/divider-dot.svg','w').write(svg(1200,68,b))

# ---- CREED banner ----
b=nebula(1200,240,step=14,density=.9)
b.append('<rect x="230" y="42" width="740" height="178" rx="24" fill="#070b1f" fill-opacity=".6"/>')
b.append(text(600,96,'精致上限 · 仪式感拉满',42,ls=8))
b.append(text(600,152,'别人有的，咱们超越；别人没有的，咱们干到天花板。',23,fill='#e2e8f0',ls=3,weight='normal'))
b.append(text(600,200,'我心即是我心，我心即是世界。',20,fill='#f9a8d4',ls=4,weight='normal'))
open(f'{OUT}/creed-dot.svg','w').write(svg(1200,240,b))

# ---- FOOTER ----
b=nebula(1200,260)+planet(600,118,62)
b.append(text(600,238,'断舍离：斩断 · 舍弃 · 离开　|　我命由我不由天　|　我即是光',20,fill='#cbd5e1',ls=3,weight='normal'))
open(f'{OUT}/footer-dot.svg','w').write(svg(1200,260,b))
print('animated dot assets v2 done')
for f in sorted(os.listdir(OUT)):
    if f.endswith('-dot.svg'): print(f, os.path.getsize(os.path.join(OUT,f)))
