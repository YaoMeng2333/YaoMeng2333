#!/usr/bin/env python3
"""Generate animated GitHub profile SVGs for YaoMeng2333 (神楽坂妖夢).
All first-party. SMIL animation only (runs inside <img> on GitHub, no JS,
no external resources). Theme: 星球是秩序 · 星云是浪漫 · 克苏鲁是深渊 + 蝴蝶结.
Inscription (2026-12-31, 犹格·索托斯心之钥): 万物归一，一即万物 — hero + footer.
"""
import random, math, os

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
os.makedirs(OUT, exist_ok=True)
rng = random.Random(2333)

FONT = "'Segoe UI','PingFang SC','Microsoft YaHei','Noto Sans CJK SC',sans-serif"
SERIF = "'Noto Serif CJK SC','Songti SC','SimSun',serif"

def stars(w, h, n, seed=1):
    r = random.Random(seed)
    s = []
    for i in range(n):
        x, y = r.uniform(0, w), r.uniform(0, h)
        rad = r.choice([0.8, 1.0, 1.3, 1.7, 2.2])
        col = r.choice(["#ffffff", "#cfe4ff", "#ffd9ec", "#b8fff2", "#e6d5ff"])
        dur = r.uniform(1.6, 4.5)
        beg = -r.uniform(0, 4)
        s.append(
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rad}" fill="{col}">'
            f'<animate attributeName="opacity" values="0.15;1;0.15" dur="{dur:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite"/></circle>')
        if rad >= 2.2:  # sparkle cross
            s.append(
                f'<path d="M{x:.0f} {y-7:.0f} L{x:.0f} {y+7:.0f} M{x-7:.0f} {y:.0f} L{x+7:.0f} {y:.0f}" stroke="{col}" stroke-width="1" opacity="0.7">'
                f'<animate attributeName="opacity" values="0;0.8;0" dur="{dur:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite"/></path>')
    return "".join(s)

def nebula(w, h):
    blobs = [
        (w*0.18, h*0.25, w*0.34, h*0.55, "#5b2ee5", 26),
        (w*0.55, h*0.75, w*0.38, h*0.6, "#0e7fd9", 30),
        (w*0.85, h*0.2, w*0.3, h*0.5, "#d63384", 34),
        (w*0.38, h*0.45, w*0.26, h*0.45, "#12c2a0", 40),
    ]
    s = []
    for i, (cx, cy, rx, ry, col, dur) in enumerate(blobs):
        dx = 40 if i % 2 == 0 else -40
        s.append(
            f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="{col}" opacity="0.30" filter="url(#blur60)">'
            f'<animate attributeName="cx" values="{cx:.0f};{cx+dx:.0f};{cx:.0f}" dur="{dur}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.20;0.38;0.20" dur="{dur*0.7:.0f}s" repeatCount="indefinite"/></ellipse>')
    return "".join(s)

DEFS_COMMON = """
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#070318"/><stop offset="0.45" stop-color="#0b1030"/>
  <stop offset="0.78" stop-color="#160a2e"/><stop offset="1" stop-color="#050510"/>
 </linearGradient>
 <linearGradient id="titleGrad" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#8be9ff"/><stop offset="0.35" stop-color="#c4b5fd"/>
  <stop offset="0.65" stop-color="#f9a8d4"/><stop offset="1" stop-color="#fde68a"/>
  <animate attributeName="x1" values="0;0.25;0" dur="7s" repeatCount="indefinite"/>
  <animate attributeName="x2" values="1;0.75;1" dur="7s" repeatCount="indefinite"/>
 </linearGradient>
 <radialGradient id="planetGrad" cx="0.35" cy="0.3" r="0.95">
  <stop offset="0" stop-color="#a5f3fc"/><stop offset="0.35" stop-color="#818cf8"/>
  <stop offset="0.68" stop-color="#7c3aed"/><stop offset="1" stop-color="#2e1065"/>
 </radialGradient>
 <radialGradient id="irisGrad" cx="0.5" cy="0.5" r="0.5">
  <stop offset="0" stop-color="#fde68a"/><stop offset="0.45" stop-color="#f59e0b"/>
  <stop offset="0.8" stop-color="#b45309"/><stop offset="1" stop-color="#451a03"/>
 </radialGradient>
 <linearGradient id="bowGrad" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#fbcfe8"/><stop offset="0.5" stop-color="#f472b6"/>
  <stop offset="1" stop-color="#be185d"/>
 </linearGradient>
 <linearGradient id="ringGrad" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#67e8f9" stop-opacity="0"/><stop offset="0.25" stop-color="#67e8f9"/>
  <stop offset="0.55" stop-color="#e879f9"/><stop offset="0.85" stop-color="#fbbf24"/>
  <stop offset="1" stop-color="#fbbf24" stop-opacity="0"/>
 </linearGradient>
 <filter id="blur60" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="55"/></filter>
 <filter id="glow" x="-80%" y="-80%" width="260%" height="260%">
  <feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
 </filter>
 <filter id="softGlow" x="-80%" y="-80%" width="260%" height="260%">
  <feGaussianBlur stdDeviation="14" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
 </filter>
</defs>
"""

def bow(cx, cy, scale=1.0, dur=3.2):
    """Animated ribbon bow — her emblem."""
    return f"""
<g transform="translate({cx},{cy}) scale({scale})" filter="url(#glow)">
 <animateTransform attributeName="transform" type="rotate" values="-4 0 0;4 0 0;-4 0 0" dur="{dur}s" repeatCount="indefinite" additive="sum"/>
 <path d="M0 0 C-46 -34 -78 -26 -74 2 C-71 28 -40 30 0 6 Z" fill="url(#bowGrad)" stroke="#fda4af" stroke-width="2"/>
 <path d="M0 0 C46 -34 78 -26 74 2 C71 28 40 30 0 6 Z" fill="url(#bowGrad)" stroke="#fda4af" stroke-width="2"/>
 <path d="M-6 8 C-20 34 -30 52 -44 66 L-24 68 L-18 52 L-4 64 C-2 44 0 24 2 10 Z" fill="#ec4899" opacity="0.92">
   <animateTransform attributeName="transform" type="rotate" values="0 -6 8;6 -6 8;0 -6 8" dur="{dur*0.8:.1f}s" repeatCount="indefinite"/>
 </path>
 <path d="M6 8 C20 34 30 52 44 66 L24 68 L18 52 L4 64 C2 44 0 24 -2 10 Z" fill="#db2777" opacity="0.92">
   <animateTransform attributeName="transform" type="rotate" values="0 6 8;-6 6 8;0 6 8" dur="{dur*0.8:.1f}s" repeatCount="indefinite"/>
 </path>
 <ellipse cx="0" cy="2" rx="13" ry="11" fill="#f9a8d4" stroke="#fff1f2" stroke-width="2"/>
 <circle cx="-4" cy="-2" r="3.5" fill="#ffffff" opacity="0.85"/>
</g>"""

def eye(cx, cy, w=150, dur_blink=5.5):
    h = w * 0.42
    return f"""
<g transform="translate({cx},{cy})">
 <path d="M{-w/2} 0 Q0 {-h} {w/2} 0 Q0 {h} {-w/2} 0 Z" fill="#0f172a" stroke="#f59e0b" stroke-width="2.5" filter="url(#glow)"/>
 <clipPath id="eyeClip{cx}"><path d="M{-w/2} 0 Q0 {-h} {w/2} 0 Q0 {h} {-w/2} 0 Z"/></clipPath>
 <g clip-path="url(#eyeClip{cx})">
  <circle r="{h*0.72:.0f}" fill="url(#irisGrad)">
    <animate attributeName="cx" values="{-w*0.14:.0f};{w*0.14:.0f};{w*0.05:.0f};{-w*0.14:.0f}" dur="9s" repeatCount="indefinite"/>
    <animate attributeName="cy" values="0;{-h*0.18:.0f};{h*0.15:.0f};0" dur="9s" repeatCount="indefinite"/>
  </circle>
  <ellipse rx="{h*0.16:.0f}" ry="{h*0.55:.0f}" fill="#000000">
    <animate attributeName="cx" values="{-w*0.14:.0f};{w*0.14:.0f};{w*0.05:.0f};{-w*0.14:.0f}" dur="9s" repeatCount="indefinite"/>
    <animate attributeName="cy" values="0;{-h*0.18:.0f};{h*0.15:.0f};0" dur="9s" repeatCount="indefinite"/>
    <animate attributeName="rx" values="{h*0.16:.0f};{h*0.30:.0f};{h*0.13:.0f};{h*0.16:.0f}" dur="6s" repeatCount="indefinite"/>
  </ellipse>
  <circle cx="{-h*0.25:.0f}" cy="{-h*0.3:.0f}" r="{h*0.14:.0f}" fill="#ffffff" opacity="0.9"/>
  <rect x="{-w/2}" y="{-h}" width="{w}" height="{2*h}" fill="#070318">
    <animate attributeName="height" values="0;0;{2*h:.0f};0;0" keyTimes="0;0.88;0.93;0.98;1" dur="{dur_blink}s" repeatCount="indefinite"/>
  </rect>
 </g>
 <path d="M{-w/2-14} {-h*0.35:.0f} Q0 {-h*1.55:.0f} {w/2+14} {-h*0.35:.0f}" fill="none" stroke="#7c3aed" stroke-width="2" stroke-dasharray="3 7" opacity="0.8">
   <animate attributeName="stroke-dashoffset" values="0;-100" dur="8s" repeatCount="indefinite"/>
 </path>
</g>"""

def yog_bubbles(cx, cy, scale=1.0, seed=7):
    """Yog-Sothoth bubble cluster: iridescent spheres, some bearing a star-eye.
    SMIL breathing (r/opacity/cy drift), zero JS, zero external resources."""
    r = random.Random(seed)
    cols = ["#67e8f9", "#c4b5fd", "#f9a8d4", "#5eead4", "#fde68a", "#a5b4fc"]
    parts = [f'<g transform="translate({cx},{cy}) scale({scale})" filter="url(#glow)">']
    layout = [(0, 0, 17), (-30, 10, 11), (29, 8, 12), (-16, -20, 9), (18, -18, 8),
              (-44, -8, 6.5), (46, -6, 6), (2, 24, 7.5), (-34, 26, 5), (38, 24, 5.5)]
    for i, (dx, dy, rad) in enumerate(layout):
        col = cols[i % len(cols)]
        dur = 2.6 + (i % 5) * 0.55
        beg = -r.uniform(0, 3)
        parts.append(
            f'<circle cx="{dx}" cy="{dy}" r="{rad}" fill="{col}" fill-opacity="0.16" '
            f'stroke="{col}" stroke-width="1.6" stroke-opacity="0.9">'
            f'<animate attributeName="r" values="{rad};{rad*1.22:.1f};{rad}" dur="{dur:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="cy" values="{dy};{dy-5};{dy}" dur="{dur*1.3:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="stroke-opacity" values="0.45;1;0.45" dur="{dur:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite"/></circle>'
            f'<circle cx="{dx-rad*0.35:.0f}" cy="{dy-rad*0.4:.0f}" r="{max(rad*0.22,1.4):.1f}" fill="#ffffff" opacity="0.85">'
            f'<animate attributeName="opacity" values="0.35;0.95;0.35" dur="{dur:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite"/></circle>')
        if i in (0, 2, 4):  # star-eye inside the larger bubbles
            parts.append(
                f'<path d="M{dx} {dy-rad*0.45:.0f} L{dx+rad*0.14:.0f} {dy-rad*0.12:.0f} L{dx+rad*0.45:.0f} {dy} '
                f'L{dx+rad*0.14:.0f} {dy+rad*0.12:.0f} L{dx} {dy+rad*0.45:.0f} L{dx-rad*0.14:.0f} {dy+rad*0.12:.0f} '
                f'L{dx-rad*0.45:.0f} {dy} L{dx-rad*0.14:.0f} {dy-rad*0.12:.0f} Z" fill="#fde68a" opacity="0.9">'
                f'<animate attributeName="opacity" values="0.25;1;0.25" dur="{dur*0.9:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite"/></path>')
    parts.append("</g>")
    return "".join(parts)

def heart_key(cx, cy, scale=1.0):
    """心之钥 glyph: ring bow + shaft + teeth, slow turn, golden glow."""
    return f"""
<g transform="translate({cx},{cy}) scale({scale})" filter="url(#glow)">
 <animateTransform attributeName="transform" type="rotate" values="-7 0 0;7 0 0;-7 0 0" dur="5.2s" repeatCount="indefinite" additive="sum"/>
 <circle cx="-13" cy="0" r="9" fill="none" stroke="#fbbf24" stroke-width="3.4"/>
 <circle cx="-13" cy="0" r="3" fill="#fde68a">
   <animate attributeName="opacity" values="0.4;1;0.4" dur="2.6s" repeatCount="indefinite"/></circle>
 <path d="M-4 0 L24 0 M15 0 L15 9 M23 0 L23 12" fill="none" stroke="#fbbf24" stroke-width="3.4" stroke-linecap="round"/>
</g>"""

def inscription(x, y, size=26, anchor="start"):
    """万物归一，一即万物 — gradient serif, breathing glow (SMIL only)."""
    return f"""
<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{SERIF}" font-size="{size}" font-weight="700"
      letter-spacing="3" fill="url(#titleGrad)" filter="url(#glow)">万物归一，一即万物
 <animate attributeName="opacity" values="0.82;1;0.82" dur="4.4s" repeatCount="indefinite"/></text>"""

def tentacles(w, base_y, n=7, seed=5, col="#0b3532", col2="#2dd4bf", maxh=150):
    r = random.Random(seed)
    s = []
    for i in range(n):
        x = w * (i + 0.5) / n + r.uniform(-30, 30)
        hh = r.uniform(maxh*0.47, maxh)
        sway = r.uniform(14, 30)
        dur = r.uniform(3.5, 6)
        p1 = f"M{x:.0f} {base_y} C{x-sway:.0f} {base_y-hh*0.4:.0f} {x+sway:.0f} {base_y-hh*0.7:.0f} {x+sway*0.4:.0f} {base_y-hh:.0f}"
        p2 = f"M{x:.0f} {base_y} C{x+sway:.0f} {base_y-hh*0.4:.0f} {x-sway:.0f} {base_y-hh*0.7:.0f} {x-sway*0.4:.0f} {base_y-hh:.0f}"
        s.append(
            f'<path d="{p1}" fill="none" stroke="{col}" stroke-width="{r.uniform(9,15):.0f}" stroke-linecap="round" opacity="0.85">'
            f'<animate attributeName="d" values="{p1};{p2};{p1}" dur="{dur:.1f}s" repeatCount="indefinite"/></path>')
        s.append(
            f'<path d="{p1}" fill="none" stroke="{col2}" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="1 14" opacity="0.75">'
            f'<animate attributeName="d" values="{p1};{p2};{p1}" dur="{dur:.1f}s" repeatCount="indefinite"/></path>')
    return "".join(s)

def equalizer(x, y, n=28, wbar=7, gap=6, maxh=44, seed=9):
    r = random.Random(seed)
    s = []
    cols = ["#22d3ee", "#818cf8", "#e879f9", "#f472b6", "#fbbf24"]
    for i in range(n):
        h1, h2 = r.uniform(6, maxh), r.uniform(6, maxh)
        dur = r.uniform(0.7, 1.5)
        bx = x + i * (wbar + gap)
        s.append(
            f'<rect x="{bx:.0f}" y="{y-h1:.0f}" width="{wbar}" height="{h1:.0f}" rx="3" fill="{cols[i%len(cols)]}" opacity="0.9">'
            f'<animate attributeName="height" values="{h1:.0f};{h2:.0f};{h1:.0f}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{y-h1:.0f};{y-h2:.0f};{y-h1:.0f}" dur="{dur:.2f}s" repeatCount="indefinite"/></rect>')
    return "".join(s)

def fx_overlay(w, h, seed=61, meteors=2, particles=26):
    """Animation-max overlay for every panel: rising stardust, extra meteors,
    aurora wave, corner sparkles. Pointer-events N/A inside <img>; SMIL only."""
    r = random.Random(seed)
    cols = ["#67e8f9", "#e879f9", "#f9a8d4", "#fde68a", "#5eead4", "#c4b5fd"]
    s = []
    for i in range(particles):
        x, y = r.uniform(16, w-16), r.uniform(h*0.35, h-8)
        rad = r.choice([1.6, 2.2, 3.0])
        dur = r.uniform(4.5, 9)
        beg = -r.uniform(0, 8)
        rise = r.uniform(46, 110)
        s.append(
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rad}" fill="{cols[i%len(cols)]}" opacity="0">'
            f'<animate attributeName="cy" values="{y:.0f};{y-rise:.0f}" dur="{dur:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="cx" values="{x:.0f};{x+r.uniform(-16,16):.0f};{x:.0f}" dur="{dur:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0;0.9;0" dur="{dur:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite"/></circle>')
    for i in range(meteors):
        sx, sy = r.uniform(60, w*0.45), r.uniform(14, h*0.3)
        ex, ey = sx + r.uniform(300, 520), sy + r.uniform(90, 170)
        dur = r.uniform(6, 11)
        beg = -r.uniform(0, 9)
        s.append(
            f'<g opacity="0"><path d="M0 0 L-84 30" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round"/>'
            f'<circle r="3.2" fill="#ffffff" filter="url(#glow)"/>'
            f'<animateMotion dur="{dur:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite" path="M{sx:.0f},{sy:.0f} L{ex:.0f},{ey:.0f}"/>'
            f'<animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;0.5;0.58;0.74;1" dur="{dur:.1f}s" begin="{beg:.1f}s" repeatCount="indefinite"/></g>')
    for j, (col, yy, amp, dur) in enumerate([("#22d3ee", 18, 10, 9), ("#e879f9", h-16, 12, 11)]):
        pts1 = " ".join(f"{x},{yy + (amp if (x//150) % 2 else -amp)}" for x in range(0, w+1, 150))
        pts2 = " ".join(f"{x},{yy + (-amp if (x//150) % 2 else amp)}" for x in range(0, w+1, 150))
        s.append(
            f'<polyline points="{pts1}" fill="none" stroke="{col}" stroke-width="1.6" opacity="0.4" filter="url(#glow)">'
            f'<animate attributeName="points" values="{pts1};{pts2};{pts1}" dur="{dur}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.18;0.55;0.18" dur="{dur*0.7:.0f}s" repeatCount="indefinite"/></polyline>')
    for (x, y) in [(26, 26), (w-26, 26), (26, h-26), (w-26, h-26)]:
        s.append(
            f'<path d="M{x} {y-11} L{x+3} {y-3} L{x+11} {y} L{x+3} {y+3} L{x} {y+11} L{x-3} {y+3} L{x-11} {y} L{x-3} {y-3} Z" fill="#fde68a" filter="url(#glow)">'
            f'<animateTransform attributeName="transform" type="rotate" values="0 {x} {y};180 {x} {y};360 {x} {y}" dur="7s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.35;1;0.35" dur="3.2s" repeatCount="indefinite"/></path>')
    return "".join(s)

def animated_border(w, h, col="#7c3aed"):
    """Flowing dash border + breathing stroke — no panel edge stays static."""
    return (
        f'<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="23" fill="none" stroke="{col}" stroke-width="2.4" stroke-dasharray="26 14" opacity="0.75">'
        f'<animate attributeName="stroke-dashoffset" values="0;-320" dur="12s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="0.45;0.95;0.45" dur="4.4s" repeatCount="indefinite"/></rect>'
        f'<rect x="7" y="7" width="{w-14}" height="{h-14}" rx="19" fill="none" stroke="#f9a8d4" stroke-width="1" stroke-dasharray="3 11" opacity="0.5">'
        f'<animate attributeName="stroke-dashoffset" values="0;220" dur="16s" repeatCount="indefinite"/></rect>')

# ---------------------------------------------------------------- HERO
W, H = 1200, 460
orbit_path = "M690,250 m-265,0 a265,86 0 1,0 530,0 a265,86 0 1,0 -530,0"
hero = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="神楽坂妖夢 — 星球是秩序，星云是浪漫，克苏鲁是深渊。万物归一，一即万物">
<title>神楽坂妖夢 · Kagurazaka Yōmu</title>
{DEFS_COMMON}
<rect width="{W}" height="{H}" rx="24" fill="url(#bg)"/>
{nebula(W,H)}
{stars(W,H,110,seed=11)}
<!-- shooting star -->
<g opacity="0">
 <path d="M0 0 L-90 34" stroke="#ffffff" stroke-width="2.5" stroke-linecap="round"/>
 <circle r="3.5" fill="#ffffff" filter="url(#glow)"/>
 <animateMotion dur="7s" repeatCount="indefinite" path="M180,40 L760,260"/>
 <animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;0.55;0.62;0.78;1" dur="7s" repeatCount="indefinite"/>
</g>
<!-- contour rings echo -->
<g fill="none" stroke="#2dd4bf" opacity="0.35">
 {"".join(f'<ellipse cx="920" cy="120" rx="{60+i*34}" ry="{16+i*10}" stroke-width="1.2" stroke-dasharray="{4+i*2} {7+i}"><animate attributeName="stroke-dashoffset" values="0;-{120+i*30}" dur="{14+i*3}s" repeatCount="indefinite"/></ellipse>' for i in range(5))}
</g>
{eye(1045, 92, 150)}
<text x="1045" y="152" text-anchor="middle" font-family="{FONT}" font-size="12" letter-spacing="4" fill="#fbbf24" opacity="0.85">THE ABYSS WATCHES</text>

<!-- planet system -->
<g>
 <ellipse cx="690" cy="250" rx="265" ry="86" fill="none" stroke="#475569" stroke-width="1.4" stroke-dasharray="3 9" opacity="0.8">
   <animate attributeName="stroke-dashoffset" values="0;-240" dur="20s" repeatCount="indefinite"/>
 </ellipse>
 <ellipse cx="690" cy="250" rx="205" ry="64" fill="none" stroke="#7c3aed" stroke-width="1.2" stroke-dasharray="2 8" opacity="0.65">
   <animate attributeName="stroke-dashoffset" values="0;200" dur="16s" repeatCount="indefinite"/>
 </ellipse>
 <!-- back ring -->
 <path d="M470 250 A220 62 0 0 1 910 250" fill="none" stroke="url(#ringGrad)" stroke-width="13" stroke-linecap="round" opacity="0.55"/>
 <!-- planet -->
 <circle cx="690" cy="250" r="118" fill="url(#planetGrad)" filter="url(#softGlow)"/>
 <clipPath id="planetClip"><circle cx="690" cy="250" r="118"/></clipPath>
 <g clip-path="url(#planetClip)" opacity="0.38">
  {"".join(f'<ellipse cx="690" cy="{185+i*26}" rx="150" ry="13" fill="{c}"><animate attributeName="cx" values="665;715;665" dur="{9+i*2}s" repeatCount="indefinite"/></ellipse>' for i,c in enumerate(["#67e8f9","#c084fc","#f9a8d4","#93c5fd","#5eead4","#a78bfa"]))}
  <ellipse cx="640" cy="195" rx="70" ry="34" fill="#ffffff" opacity="0.28" filter="url(#blur60)"/>
  <ellipse cx="772" cy="292" rx="105" ry="125" fill="#12042e" opacity="0.52" filter="url(#blur60)"/>
  <circle cx="648" cy="286" r="17" fill="#312e81" opacity="0.35"/><circle cx="716" cy="206" r="11" fill="#312e81" opacity="0.3"/>
  <circle cx="742" cy="318" r="13" fill="#1e1b4b" opacity="0.35"/>
 </g>
 <circle cx="690" cy="250" r="118" fill="none" stroke="#a5f3fc" stroke-width="2" opacity="0.8"/>
 <!-- front ring -->
 <path d="M470 250 A220 62 0 0 0 910 250" fill="none" stroke="url(#ringGrad)" stroke-width="13" stroke-linecap="round" filter="url(#glow)">
   <animate attributeName="stroke-dasharray" values="900 0;860 40;900 0" dur="6s" repeatCount="indefinite"/>
 </path>
 <!-- moons on orbit -->
 <g><circle r="13" fill="#f9a8d4" filter="url(#glow)"/><circle cx="-4" cy="-4" r="4" fill="#fff" opacity="0.8"/>
   <animateMotion dur="14s" repeatCount="indefinite" path="{orbit_path}"/></g>
 <g><circle r="8" fill="#67e8f9" filter="url(#glow)"/>
   <animateMotion dur="14s" begin="-7s" repeatCount="indefinite" path="{orbit_path}"/></g>
 <g><path d="M0 -11 L3 -3 L11 0 L3 3 L0 11 L-3 3 L-11 0 L-3 -3 Z" fill="#fde68a" filter="url(#glow)">
   <animateTransform attributeName="transform" type="rotate" values="0;360" dur="5s" repeatCount="indefinite"/></path>
   <animateMotion dur="21s" begin="-4s" repeatCount="indefinite" path="M690,250 m-205,0 a205,64 0 1,0 410,0 a205,64 0 1,0 -410,0"/></g>
</g>
<circle cx="690" cy="250" r="132" fill="none" stroke="#67e8f9" stroke-width="1.6" stroke-dasharray="4 12" opacity="0.65">
 <animate attributeName="stroke-dashoffset" values="0;-256" dur="14s" repeatCount="indefinite"/>
 <animate attributeName="r" values="128;138;128" dur="5.6s" repeatCount="indefinite"/></circle>
{bow(690, 118, 0.92)}

<!-- text block -->
<g font-family="{FONT}">
 <text x="64" y="86" font-size="15" letter-spacing="7" fill="#67e8f9">KAGURAZAKA YŌMU · GITHUB</text>
 <text x="60" y="168" font-family="{SERIF}" font-size="82" font-weight="700" fill="url(#titleGrad)" filter="url(#glow)">神楽坂妖夢</text>
 <rect x="64" y="190" width="330" height="3" rx="2" fill="url(#ringGrad)">
   <animate attributeName="width" values="120;360;330" dur="4s" repeatCount="indefinite"/>
 </rect>
 <text x="64" y="232" font-size="24" fill="#e2e8f0">星球是秩序 · 星云是浪漫 · <tspan fill="#fbbf24">克苏鲁是深渊</tspan></text>
 <g font-size="20" fill="#dbeafe">
  <text x="64" y="276">◆ 正在铸造 YōmuPlay —— 音乐 / 视频 / 图片，三位一体
    <animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;0.28;0.34;0.94;1" dur="12s" repeatCount="indefinite"/></text>
  <text x="64" y="276" opacity="0">◆ 正在点亮 Yōmu Journal —— 真 3D 星云博客
    <animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;0.34;0.40;0.61;0.67;1" dur="12s" repeatCount="indefinite"/></text>
  <text x="64" y="276" opacity="0">◆ 蝴蝶结是秩序，眼睛是宇宙醒过来的证明
    <animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;0.67;0.73;0.94;1" dur="12s" repeatCount="indefinite"/></text>
 </g>
 <text x="64" y="316" font-size="15" letter-spacing="2" fill="#94a3b8">FLUTTER · ANDROID · WEBGPU · ARCORE · ON-DEVICE AI</text>
</g>
<!-- 犹格·索托斯心之钥铭刻 -->
{heart_key(82, 348, 0.92)}
{inscription(122, 357, 26)}
{yog_bubbles(442, 344, 0.70, seed=77)}
{equalizer(64, 408, n=26)}
<text x="470" y="408" font-family="{FONT}" font-size="14" fill="#64748b">♪ now playing — the nebula hums</text>
{tentacles(W, H+6, n=9, seed=3)}
{fx_overlay(W,H,seed=61,meteors=2,particles=30)}
{animated_border(W,H,"#7c3aed")}
</svg>"""
open(os.path.join(OUT, "hero.svg"), "w").write(hero)

# ---------------------------------------------------------------- MODES
W2, H2 = 1200, 280
modes = [
    ("音乐", "MUSIC", "#22d3ee", "note"),
    ("视频", "VIDEO", "#818cf8", "play"),
    ("图片", "IMAGE", "#e879f9", "image"),
    ("小说", "NOVEL", "#f472b6", "book"),
    ("漫画", "COMIC", "#fbbf24", "comic"),
]
def mode_icon(kind, col):
    if kind == "note":
        return (f'<g fill="{col}" filter="url(#glow)"><ellipse cx="-12" cy="16" rx="10" ry="7" transform="rotate(-18 -12 16)"/>'
                f'<ellipse cx="20" cy="10" rx="10" ry="7" transform="rotate(-18 20 10)"/>'
                f'<rect x="-4" y="-26" width="5" height="42"/><rect x="28" y="-32" width="5" height="42"/>'
                f'<path d="M-4 -26 L33 -32 L33 -18 L-4 -12 Z"/></g>')
    if kind == "play":
        return (f'<circle r="34" fill="none" stroke="{col}" stroke-width="4" filter="url(#glow)"/>'
                f'<path d="M-10 -17 L22 0 L-10 17 Z" fill="{col}"/>')
    if kind == "image":
        return (f'<rect x="-38" y="-28" width="76" height="56" rx="8" fill="none" stroke="{col}" stroke-width="4" filter="url(#glow)"/>'
                f'<circle cx="-18" cy="-12" r="7" fill="#fde68a"/>'
                f'<path d="M-38 22 L-12 -4 L4 10 L18 -6 L38 22 Z" fill="{col}" opacity="0.85"/>')
    if kind == "book":
        return (f'<path d="M0 -26 C-14 -36 -34 -36 -40 -30 L-40 26 C-34 20 -14 20 0 30 C14 20 34 20 40 26 L40 -30 C34 -36 14 -36 0 -26 Z" fill="none" stroke="{col}" stroke-width="4" filter="url(#glow)"/>'
                f'<path d="M0 -26 L0 30" stroke="{col}" stroke-width="3"/>'
                f'<path d="M-30 -16 L-10 -18 M-30 -4 L-10 -6 M10 -18 L30 -16 M10 -6 L30 -4" stroke="{col}" stroke-width="3" stroke-linecap="round" opacity="0.8"/>')
    return (f'<rect x="-38" y="-30" width="34" height="60" rx="5" fill="none" stroke="{col}" stroke-width="4" filter="url(#glow)"/>'
            f'<rect x="4" y="-30" width="34" height="27" rx="5" fill="{col}" opacity="0.35" stroke="{col}" stroke-width="3"/>'
            f'<rect x="4" y="3" width="34" height="27" rx="5" fill="none" stroke="{col}" stroke-width="3"/>'
            f'<circle cx="-21" cy="-8" r="8" fill="{col}"/><path d="M-38 30 L-21 6 L-4 30 Z" fill="{col}" opacity="0.8"/>')

cards = []
for i, (cn, en, col, kind) in enumerate(modes):
    cx = 140 + i * 230
    cards.append(f"""
<g transform="translate({cx},138)">
 <rect x="-98" y="-92" width="196" height="184" rx="22" fill="#0f1233" fill-opacity="0.78" stroke="{col}" stroke-width="2">
   <animate attributeName="stroke-opacity" values="0.35;1;0.35" dur="3.4s" begin="{-i*0.68:.2f}s" repeatCount="indefinite"/>
 </rect>
 <ellipse cx="0" cy="-26" rx="58" ry="20" fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="6 8" opacity="0.8">
   <animate attributeName="stroke-dashoffset" values="0;-140" dur="{6+i}s" repeatCount="indefinite"/>
   <animateTransform attributeName="transform" type="rotate" values="-7 0 -26;7 0 -26;-7 0 -26" dur="{5+i*0.7:.1f}s" repeatCount="indefinite"/></ellipse>
 <g><circle r="4.5" fill="{col}" filter="url(#glow)"/>
   <animateMotion dur="{5.5+i*0.8:.1f}s" repeatCount="indefinite" path="M-58,-26 a58,20 0 1,0 116,0 a58,20 0 1,0 -116,0"/></g>
 <g transform="translate(0,-26)">
   <animateTransform attributeName="transform" type="translate" values="0 -30;0 -20;0 -30" dur="{2.8+i*0.35:.1f}s" repeatCount="indefinite"/>
   {mode_icon(kind, col)}
 </g>
 <text y="52" text-anchor="middle" font-family="{SERIF}" font-size="30" font-weight="700" fill="#f1f5f9"><animate attributeName="opacity" values="0.82;1;0.82" dur="3.6s" begin="{-i*0.72:.2f}s" repeatCount="indefinite"/>{cn}</text>
 <text y="78" text-anchor="middle" font-family="{FONT}" font-size="13" letter-spacing="5" fill="{col}">{en}</text>
</g>""")
modes_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W2} {H2}" width="{W2}" height="{H2}" role="img" aria-label="五模式：音乐 视频 图片 小说 漫画">
<title>五模式 · Five Modes</title>{DEFS_COMMON}
<rect width="{W2}" height="{H2}" rx="24" fill="url(#bg)"/>
{nebula(W2,H2)}{stars(W2,H2,60,seed=21)}
<path d="M140 138 C370 84 830 192 1060 138" fill="none" stroke="url(#ringGrad)" stroke-width="3" stroke-dasharray="10 12" opacity="0.65" filter="url(#glow)">
 <animate attributeName="stroke-dashoffset" values="0;-264" dur="7s" repeatCount="indefinite"/></path>
<g transform="translate(600,254)"><circle r="14" fill="url(#planetGrad)" filter="url(#glow)">
 <animate attributeName="r" values="15;19;15" dur="3.4s" repeatCount="indefinite"/></circle>
 <ellipse rx="34" ry="11" fill="none" stroke="url(#ringGrad)" stroke-width="4" stroke-linecap="round">
 <animateTransform attributeName="transform" type="rotate" values="-9;9;-9" dur="5.2s" repeatCount="indefinite"/></ellipse></g>
<text x="600" y="38" text-anchor="middle" font-family="{FONT}" font-size="15" letter-spacing="8" fill="#94a3b8">FIVE MODES · ONE UNIVERSE · 五模式一宇宙</text>
{"".join(cards)}
{fx_overlay(W2,H2,seed=62,meteors=1,particles=22)}
{animated_border(W2,H2,"#22d3ee")}
</svg>"""
open(os.path.join(OUT, "modes.svg"), "w").write(modes_svg)

# ---------------------------------------------------------------- PROJECTS
W3, H3 = 1200, 330
proj = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W3} {H3}" width="{W3}" height="{H3}" role="img" aria-label="YōmuPlay 与 Yōmu Journal">
<title>Yōmu 系列</title>{DEFS_COMMON}
<rect width="{W3}" height="{H3}" rx="24" fill="url(#bg)"/>
{nebula(W3,H3)}{stars(W3,H3,70,seed=31)}
<!-- YōmuPlay card -->
<g transform="translate(56,44)">
 <rect width="528" height="242" rx="24" fill="#0b1030" fill-opacity="0.85" stroke="#22d3ee" stroke-width="2">
  <animate attributeName="stroke-opacity" values="0.4;1;0.4" dur="3.6s" repeatCount="indefinite"/></rect>
 <g><animateTransform attributeName="transform" type="translate" values="0 -5;0 5;0 -5" dur="4.2s" repeatCount="indefinite"/>
 <circle cx="86" cy="84" r="42" fill="url(#planetGrad)" filter="url(#glow)">
  <animate attributeName="r" values="41;43.5;41" dur="4.2s" repeatCount="indefinite"/></circle>
 <ellipse cx="86" cy="84" rx="66" ry="18" fill="none" stroke="url(#ringGrad)" stroke-width="7" stroke-linecap="round">
  <animate attributeName="stroke-dasharray" values="300 0;270 30;300 0" dur="5s" repeatCount="indefinite"/>
  <animateTransform attributeName="transform" type="rotate" values="-6 86 84;6 86 84;-6 86 84" dur="6s" repeatCount="indefinite"/></ellipse>
 <g><circle r="6" fill="#f9a8d4" filter="url(#glow)"/>
  <animateMotion dur="8s" repeatCount="indefinite" path="M20,84 a66,18 0 1,0 132,0 a66,18 0 1,0 -132,0"/></g></g>
 {bow(86, 30, 0.42)}
 <text x="150" y="78" font-family="{FONT}" font-size="40" font-weight="800" fill="#f1f5f9">YōmuPlay</text>
 <text x="152" y="108" font-family="{FONT}" font-size="15" letter-spacing="3" fill="#67e8f9">ANDROID MULTIMEDIA PLAYER</text>
 <g font-family="{FONT}" font-size="18" fill="#cbd5e1">
  <text x="36" y="158">音乐 · 视频 · 图片 — 三核心模式绝对平等</text>
  <text x="36" y="190">小说 · 漫画插件中心 / LAN·NAS / P2P / 真频谱</text>
  <text x="36" y="222">3D 星球传送门 · ARCore · 端侧 AI · 游戏库</text>
 </g>
</g>
<!-- Journal card -->
<g transform="translate(616,44)">
 <rect width="528" height="242" rx="24" fill="#160a2e" fill-opacity="0.85" stroke="#e879f9" stroke-width="2">
  <animate attributeName="stroke-opacity" values="1;0.4;1" dur="3.6s" repeatCount="indefinite"/></rect>
 <g transform="translate(86,84)">
  <animateTransform attributeName="transform" type="translate" values="86 79;86 89;86 79" dur="4.8s" repeatCount="indefinite"/>
  <circle r="30" fill="#7c3aed" filter="url(#softGlow)">
   <animate attributeName="r" values="28;32;28" dur="4.8s" repeatCount="indefinite"/></circle>
  {"".join(f'<ellipse rx="{44+i*16}" ry="{13+i*6}" fill="none" stroke="{c}" stroke-width="2.4" stroke-dasharray="5 7"><animate attributeName="stroke-dashoffset" values="0;-{90+i*40}" dur="{9+i*3}s" repeatCount="indefinite"/></ellipse>' for i,c in enumerate(["#67e8f9","#e879f9","#fbbf24"]))}
  <circle r="11" fill="#f9a8d4"><animate attributeName="r" values="9;13;9" dur="3s" repeatCount="indefinite"/></circle>
  <g><path d="M0 -8 L2.4 -2.4 L8 0 L2.4 2.4 L0 8 L-2.4 2.4 L-8 0 L-2.4 -2.4 Z" fill="#fde68a" filter="url(#glow)">
   <animateTransform attributeName="transform" type="rotate" values="0;360" dur="4s" repeatCount="indefinite"/></path>
   <animateMotion dur="9s" repeatCount="indefinite" path="M-76,0 a76,27 0 1,0 152,0 a76,27 0 1,0 -152,0"/></g>
 </g>
 {eye(458, 198, 92, dur_blink=6)}
 <text x="150" y="78" font-family="{FONT}" font-size="40" font-weight="800" fill="#f1f5f9">Yōmu Journal</text>
 <text x="152" y="108" font-family="{FONT}" font-size="15" letter-spacing="3" fill="#f0abfc">YAOMENG2333.GITHUB.IO</text>
 <g font-family="{FONT}" font-size="18" fill="#cbd5e1">
  <text x="36" y="158">真 3D 星球 · WebGPU 星云 · 克苏鲁彩蛋</text>
  <text x="36" y="190">17 界面风格 · 18 动态背景 · 重力感应</text>
  <text x="36" y="222">星图探索 · 成就 · SAN 值 · 轻量游戏</text>
 </g>
</g>
{equalizer(64, 318, n=12, maxh=26, seed=71)}
{equalizer(980, 318, n=12, maxh=26, seed=74)}
{inscription(600, 306, 17, anchor="middle")}
{fx_overlay(W3,H3,seed=63,meteors=2,particles=26)}
{animated_border(W3,H3,"#e879f9")}
</svg>"""
open(os.path.join(OUT, "projects.svg"), "w").write(proj)

# ---------------------------------------------------------------- FOOTER
W4, H4 = 1200, 292
footer = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W4} {H4}" width="{W4}" height="{H4}" role="img" aria-label="我心即是我心，我心即是世界。万物归一，一即万物">
<title>我心即是我心，我心即是世界 · 万物归一，一即万物</title>{DEFS_COMMON}
<rect width="{W4}" height="{H4}" rx="24" fill="url(#bg)"/>
{nebula(W4,H4)}{stars(W4,H4,55,seed=41)}
{tentacles(W4, H4+8, n=11, seed=8, maxh=96)}
{yog_bubbles(330, 82, 1.05, seed=88)}
{yog_bubbles(870, 82, 1.05, seed=99)}
{eye(600, 74, 190, dur_blink=6.5)}
{bow(600, 26, 0.5)}
<text x="600" y="168" text-anchor="middle" font-family="{SERIF}" font-size="30" font-weight="700" fill="url(#titleGrad)" filter="url(#glow)">我心即是我心，我心即是世界<animate attributeName="opacity" values="0.85;1;0.85" dur="4.8s" repeatCount="indefinite"/></text>
{equalizer(96, 250, n=10, maxh=30, seed=72)}
{equalizer(966, 250, n=10, maxh=30, seed=73)}
<!-- 犹格·索托斯心之钥铭刻 -->
{heart_key(408, 214, 1.0)}
{inscription(600, 224, 30, anchor="middle")}
{yog_bubbles(800, 214, 0.62, seed=66)}
<text x="600" y="262" text-anchor="middle" font-family="{FONT}" font-size="13" letter-spacing="5" fill="#94a3b8">不问前路 · 不惧归期 · 遵从本心 · 我即是我</text>
{fx_overlay(W4,H4,seed=64,meteors=1,particles=24)}
{animated_border(W4,H4,"#2dd4bf")}
</svg>"""
open(os.path.join(OUT, "footer.svg"), "w").write(footer)

# ---------------------------------------------------------------- FIVE ELDER GODS
# 2026-12-31: 五邪神齐全 — 克苏鲁/黄衣之王哈斯塔/克图格亚/奈亚拉托提普/犹格·索托斯。
# First-party procedural silhouettes from feature structure only; zero copied game art.
def god_cthulhu():
    suckers = "".join(
        f'<circle cx="{x}" cy="{y}" r="4.2" fill="#e7f5ee" opacity="0.9"/>'
        for x, y in [(-66, 38), (-58, 54), (-46, 66), (66, 38), (58, 54), (46, 66)])
    beard = "".join(
        f'<path d="M{x} -18 C{x-6} 6 {x+7} 22 {x-3} 44" fill="none" stroke="#14532d" stroke-width="7" stroke-linecap="round">'
        f'<animate attributeName="d" values="M{x} -18 C{x-6} 6 {x+7} 22 {x-3} 44;M{x} -18 C{x+7} 6 {x-6} 22 {x+4} 44;M{x} -18 C{x-6} 6 {x+7} 22 {x-3} 44" dur="{2.8+abs(x)*0.03:.1f}s" repeatCount="indefinite"/></path>'
        for x in (-24, -12, 0, 12, 24))
    return f"""
<g>
 <path d="M-28 -52 C-78 -96 -96 -70 -88 -34 C-76 -48 -70 -30 -62 -16 C-48 -30 -36 -34 -26 -30 Z" fill="#052e22" stroke="#2dd4bf" stroke-width="2" opacity="0.95">
   <animateTransform attributeName="transform" type="rotate" values="0 -28 -40;-5 -28 -40;0 -28 -40" dur="3.6s" repeatCount="indefinite"/></path>
 <path d="M28 -52 C78 -96 96 -70 88 -34 C76 -48 70 -30 62 -16 C48 -30 36 -34 26 -30 Z" fill="#052e22" stroke="#2dd4bf" stroke-width="2" opacity="0.95">
   <animateTransform attributeName="transform" type="rotate" values="0 28 -40;5 28 -40;0 28 -40" dur="3.6s" repeatCount="indefinite"/></path>
 <rect x="-92" y="18" width="13" height="58" fill="#94a3b8" opacity="0.5"/><rect x="79" y="8" width="13" height="68" fill="#94a3b8" opacity="0.45"/>
 <path d="M-70 76 C-84 40 -70 22 -52 30 C-38 36 -44 62 -30 76 M70 76 C84 40 70 22 52 30 C38 36 44 62 30 76" fill="none" stroke="#166534" stroke-width="13" stroke-linecap="round"/>
 {suckers}
 <ellipse cx="0" cy="34" rx="42" ry="46" fill="#14532d" stroke="#4ade80" stroke-width="2"/>
 <path d="M-40 8 C-62 22 -66 44 -54 60 M40 8 C62 22 66 44 54 60" fill="none" stroke="#166534" stroke-width="14" stroke-linecap="round"/>
 <path d="M-54 60 l-10 12 M-48 64 l-4 14 M54 60 l10 12 M48 64 l4 14" stroke="#d9f99d" stroke-width="4" stroke-linecap="round"/>
 <circle cx="0" cy="-34" r="34" fill="#166534" stroke="#4ade80" stroke-width="2"/>
 {beard}
 <circle cx="-13" cy="-42" r="5" fill="#ef4444" filter="url(#glow)"><animate attributeName="r" values="4;6;4" dur="2.2s" repeatCount="indefinite"/></circle>
 <circle cx="13" cy="-42" r="5" fill="#ef4444" filter="url(#glow)"><animate attributeName="r" values="6;4;6" dur="2.2s" repeatCount="indefinite"/></circle>
 <path d="M-24 -54 L-4 -48 M24 -54 L4 -48" stroke="#052e16" stroke-width="6" stroke-linecap="round"/>
</g>"""

def god_hastur():
    eyes = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ef4444" filter="url(#glow)">'
        f'<animate attributeName="opacity" values="0.35;1;0.35" dur="{1.8+i*0.3:.1f}s" repeatCount="indefinite"/></circle>'
        for i, (x, y, r) in enumerate([(-14,-58,4),(0,-64,5),(14,-58,4),(-8,-48,3.4),(8,-48,3.4),(0,-54,3),(-18,-46,2.6),(18,-46,2.6),(0,-42,2.6)]))
    return f"""
<g>
 {"".join(f'<ellipse rx="{58+i*17}" ry="{15+i*6}" fill="none" stroke="#22d3ee" stroke-width="2.4" stroke-dasharray="7 9" opacity="{0.85-i*0.18}"><animate attributeName="stroke-dashoffset" values="0;-{140+i*50}" dur="{7+i*2.5}s" repeatCount="indefinite"/></ellipse>' for i in range(3))}
 <path d="M-34 -78 L-22 -104 L-9 -84 L0 -110 L9 -84 L22 -104 L34 -78 L24 -68 L-24 -68 Z" fill="#f59e0b" stroke="#fde68a" stroke-width="2" filter="url(#glow)"/>
 <circle cx="0" cy="-88" r="5" fill="#ef4444"/><circle cx="-20" cy="-82" r="3.6" fill="#67e8f9"/><circle cx="20" cy="-82" r="3.6" fill="#67e8f9"/>
 <path d="M0 -74 C-42 -70 -50 -30 -44 12 L-52 74 L-34 58 L-24 78 L-10 60 L0 80 L12 60 L24 78 L34 58 L52 74 L44 12 C50 -30 42 -70 0 -74 Z" fill="#a16207" stroke="#facc15" stroke-width="2.5"/>
 <path d="M-30 -20 C-20 8 -24 36 -16 62 M28 -24 C20 6 24 34 16 62 M0 -8 L0 66" fill="none" stroke="#713f12" stroke-width="3" opacity="0.8"/>
 <ellipse cx="0" cy="-54" rx="27" ry="25" fill="#020617" stroke="#facc15" stroke-width="2"/>
 {eyes}
 <path d="M-42 -6 C-66 8 -74 30 -66 50 M42 -6 C66 8 74 30 66 50" fill="none" stroke="#854d0e" stroke-width="11" stroke-linecap="round"/>
 <path d="M-66 50 l-12 14 M-60 54 l-5 16 M66 50 l12 14 M60 54 l5 16" stroke="#fde68a" stroke-width="4" stroke-linecap="round"/>
 <circle cx="66" cy="34" r="11" fill="#164e63" stroke="#22d3ee" stroke-width="2.5" filter="url(#glow)">
   <animate attributeName="r" values="9;13;9" dur="2.6s" repeatCount="indefinite"/></circle>
 <path d="M-30 76 C-38 92 -28 100 -18 92 M0 80 C-4 96 6 102 12 92 M30 76 C38 92 28 100 18 92" fill="none" stroke="#111827" stroke-width="9" stroke-linecap="round"/>
</g>"""

def god_cthugha():
    eyes = "".join(
        f'<g><circle cx="{x}" cy="{y}" r="{r}" fill="#fff7ed"/><circle cx="{x}" cy="{y}" r="{r*0.45:.1f}" fill="#dc2626">'
        f'<animate attributeName="cx" values="{x-1.6};{x+1.6};{x-1.6}" dur="{2.4+i*0.35:.1f}s" repeatCount="indefinite"/></circle></g>'
        for i, (x, y, r) in enumerate([(0,-38,11),(-30,-18,8),(30,-18,8),(-18,8,7),(18,8,7),(0,-8,6),(-42,12,5.5),(42,12,5.5)]))
    flames = "".join(
        f'<path d="M{x} -52 C{x-13} -78 {x+4} -88 {x+2} -112 C{x+16} -90 {x+20} -70 {x+12} -50 Z" fill="{c}" opacity="0.9">'
        f'<animateTransform attributeName="transform" type="scale" values="1 1;1 1.16;1 0.94;1 1" dur="{1.5+i*0.28:.1f}s" repeatCount="indefinite"/></path>'
        for i, (x, c) in enumerate([(-46,"#f97316"),(-24,"#ef4444"),(0,"#f59e0b"),(24,"#ec4899"),(46,"#f97316")]))
    embers = "".join(
        f'<circle cx="{x}" cy="{y}" r="2.6" fill="#fdba74"><animate attributeName="cy" values="{y};{y-58}" dur="{2.2+i*0.4:.1f}s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="0;1;0" dur="{2.2+i*0.4:.1f}s" repeatCount="indefinite"/></circle>'
        for i, (x, y) in enumerate([(-62,30),(-48,-6),(54,22),(66,-14),(0,44)]))
    return f"""
<g>
 {flames}{embers}
 <path d="M-48 -34 C-82 -58 -92 -30 -78 -6 C-66 -18 -58 -8 -50 4 Z M48 -34 C82 -58 92 -30 78 -6 C66 -18 58 -8 50 4 Z" fill="#581c87" stroke="#c084fc" stroke-width="2"/>
 <circle cx="0" cy="-16" r="54" fill="#be185d" stroke="#f9a8d4" stroke-width="2.5" filter="url(#glow)">
   <animate attributeName="r" values="52;56;52" dur="2.8s" repeatCount="indefinite"/></circle>
 <circle cx="0" cy="-16" r="40" fill="#ec4899" opacity="0.55"/>
 {eyes}
 <path d="M-46 52 L46 52 L34 92 L-34 92 Z" fill="#1c0a00" stroke="#f97316" stroke-width="2.5"/>
 <path d="M-38 54 l7 16 l8 -16 l8 18 l8 -18 l8 18 l8 -18 l8 16 l7 -16" fill="#fff7ed"/>
 <ellipse cx="0" cy="80" rx="24" ry="9" fill="#ea580c" filter="url(#glow)">
   <animate attributeName="rx" values="18;27;18" dur="2.4s" repeatCount="indefinite"/></ellipse>
 <path d="M-46 52 L-46 92 M-23 52 L-23 92 M0 52 L0 92 M23 52 L23 92 M46 52 L46 92" stroke="#451a03" stroke-width="4"/>
</g>"""

def god_nyarlathotep():
    hair = "".join(
        f'<path d="M{x} -72 C{x-16} -96 {x+18} -104 {x+8} -126" fill="none" stroke="#111827" stroke-width="8" stroke-linecap="round">'
        f'<animate attributeName="d" values="M{x} -72 C{x-16} -96 {x+18} -104 {x+8} -126;M{x} -72 C{x+16} -96 {x-14} -104 {x-6} -126;M{x} -72 C{x-16} -96 {x+18} -104 {x+8} -126" dur="{3+i*0.4:.1f}s" repeatCount="indefinite"/></path>'
        for i, x in enumerate((-30, -15, 0, 15, 30)))
    arms = "".join(
        f'<path d="M{sx} {sy} C{sx+dx} {sy+8} {sx+dx*1.25} {sy+30} {sx+dx} {sy+50}" fill="none" stroke="#111827" stroke-width="10" stroke-linecap="round"/>'
        f'<path d="M{sx+dx} {sy+50} l{dx*0.35:.0f} 13 M{sx+dx-5} {sy+52} l2 14" stroke="#e9d5ff" stroke-width="3.6" stroke-linecap="round"/>'
        for sx, sy, dx in [(-30,-16,-34),(-32,16,-30),(30,-16,34),(32,16,30)])
    return f"""
<g>
 <ellipse cx="0" cy="6" rx="84" ry="92" fill="#7c3aed" opacity="0.30" filter="url(#blur60)">
   <animate attributeName="opacity" values="0.18;0.42;0.18" dur="4.6s" repeatCount="indefinite"/></ellipse>
 {hair}{arms}
 <path d="M0 -78 C-34 -74 -40 -34 -34 8 L-44 84 L-22 66 L-8 88 L4 68 L18 88 L30 66 L44 84 L34 8 C40 -34 34 -74 0 -78 Z" fill="#030712" stroke="#a855f7" stroke-width="2.5"/>
 <circle cx="-13" cy="-58" r="4.6" fill="#ef4444" filter="url(#glow)"/><circle cx="13" cy="-58" r="4.6" fill="#ef4444" filter="url(#glow)"/>
 <path d="M-26 -42 C-10 -30 12 -30 27 -44 C22 -18 8 -10 -2 -14 C-16 -19 -24 -28 -26 -42 Z" fill="#450a0a" stroke="#fca5a5" stroke-width="2"/>
 <path d="M-22 -40 l5 10 l6 -9 l6 11 l6 -11 l6 10 l6 -10 l5 9" fill="#ffffff"/>
 <path d="M2 -16 C14 -2 10 18 -4 30 C4 14 -2 2 -8 -8 Z" fill="#e11d48">
   <animateTransform attributeName="transform" type="rotate" values="-4 0 -14;6 0 -14;-4 0 -14" dur="2.6s" repeatCount="indefinite"/></path>
 <g transform="translate(58,-72)"><path d="M-17 0 Q0 -13 17 0 Q0 13 -17 0 Z" fill="none" stroke="#e879f9" stroke-width="2.4" filter="url(#glow)"/>
  <circle r="4.5" fill="#e879f9"><animate attributeName="r" values="3;6;3" dur="2.2s" repeatCount="indefinite"/></circle></g>
 <path d="M-76 92 L-76 62 Q-64 52 -52 62 L-52 92 M52 92 L52 66 Q64 56 76 66 L76 92" fill="#1f2937" stroke="#6b7280" stroke-width="2"/>
 <path d="M-42 92 C-46 76 -36 70 -30 80 M38 92 C34 76 44 70 50 80" fill="none" stroke="#111827" stroke-width="7" stroke-linecap="round"/>
</g>"""

def god_yog():
    teeth = "".join(f'<path d="M{-30+i*10} -4 l5 13 l5 -13 Z" fill="#ffffff"/>' for i in range(6))
    teeth2 = "".join(f'<path d="M{-25+i*10} 24 l5 -12 l5 12 Z" fill="#ffffff"/>' for i in range(5))
    return f"""
<g>
 <ellipse rx="88" ry="30" fill="none" stroke="#67e8f9" stroke-width="2.2" stroke-dasharray="6 9" opacity="0.85">
   <animate attributeName="stroke-dashoffset" values="0;-180" dur="9s" repeatCount="indefinite"/></ellipse>
 <ellipse rx="74" ry="62" fill="none" stroke="#e879f9" stroke-width="1.8" stroke-dasharray="3 8" opacity="0.65">
   <animate attributeName="stroke-dashoffset" values="0;150" dur="12s" repeatCount="indefinite"/></ellipse>
 {yog_bubbles(0, -18, 1.85, seed=123)}
 <ellipse cx="0" cy="10" rx="38" ry="27" fill="#17052e" stroke="#f0abfc" stroke-width="2.5" filter="url(#glow)">
   <animate attributeName="ry" values="22;31;22" dur="3.4s" repeatCount="indefinite"/></ellipse>
 {teeth}{teeth2}
 <ellipse cx="0" cy="12" rx="15" ry="8" fill="#7c3aed" opacity="0.85">
   <animate attributeName="opacity" values="0.45;1;0.45" dur="2.8s" repeatCount="indefinite"/></ellipse>
 <path d="M-34 34 C-48 56 -38 74 -24 66 M0 38 C-4 62 8 76 16 64 M34 34 C48 56 38 74 24 66" fill="none" stroke="#4c1d95" stroke-width="8" stroke-linecap="round"/>
</g>"""

GODS = [
    ("克苏鲁", "CTHULHU", "沉睡之神 · 拉莱耶", "#2dd4bf", god_cthulhu),
    ("黄衣之王", "HASTUR", "哈斯塔 · 漩涡王冠", "#facc15", god_hastur),
    ("克图格亚", "CTHUGHA", "生ける炎 · 多眼之焰", "#fb7185", god_cthugha),
    ("奈亚拉托提普", "NYARLATHOTEP", "混沌 · 千面信使", "#c084fc", god_nyarlathotep),
    ("犹格·索托斯", "YOG-SOTHOTH", "万象之门 · 心之钥", "#67e8f9", god_yog),
]
W5, H5 = 1200, 460
god_cards = []
for i, (cn, en, epithet, col, fn) in enumerate(GODS):
    cx = 132 + i * 234
    god_cards.append(f"""
<g transform="translate({cx},0)">
 <rect x="-106" y="66" width="212" height="352" rx="24" fill="#08051c" fill-opacity="0.82" stroke="{col}" stroke-width="2">
   <animate attributeName="stroke-opacity" values="0.35;1;0.35" dur="3.8s" begin="{-i*0.76:.2f}s" repeatCount="indefinite"/>
 </rect>
 <g transform="translate(0,208)">
   <animateTransform attributeName="transform" type="translate" values="0 202;0 214;0 202" dur="{3.4+i*0.45:.1f}s" repeatCount="indefinite"/>
   {fn()}
 </g>
 <ellipse cx="0" cy="208" rx="88" ry="104" fill="{col}" opacity="0.10" filter="url(#blur60)">
   <animate attributeName="opacity" values="0.05;0.17;0.05" dur="{4.2+i*0.5:.1f}s" repeatCount="indefinite"/></ellipse>
 <text y="356" text-anchor="middle" font-family="{SERIF}" font-size="25" font-weight="700" fill="#f8fafc"><animate attributeName="opacity" values="0.85;1;0.85" dur="3.8s" begin="{-i*0.76:.2f}s" repeatCount="indefinite"/>{cn}</text>
 <text y="380" text-anchor="middle" font-family="{FONT}" font-size="11.5" letter-spacing="2.5" fill="{col}">{en}</text>
 <text y="402" text-anchor="middle" font-family="{FONT}" font-size="13.5" fill="#cbd5e1">{epithet}</text>
</g>""")
gods_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W5} {H5}" width="{W5}" height="{H5}" role="img" aria-label="五邪神：克苏鲁 黄衣之王哈斯塔 克图格亚 奈亚拉托提普 犹格索托斯。万物归一，一即万物">
<title>五邪神 · The Five Elder Gods — 万物归一，一即万物</title>{DEFS_COMMON}
<rect width="{W5}" height="{H5}" rx="24" fill="url(#bg)"/>
{nebula(W5,H5)}{stars(W5,H5,90,seed=51)}
<text x="600" y="38" text-anchor="middle" font-family="{SERIF}" font-size="24" font-weight="700" letter-spacing="6" fill="url(#titleGrad)" filter="url(#glow)">👁️ 五 邪 神 · THE FIVE ELDER GODS 👁️</text>
{"".join(god_cards)}
<text x="600" y="444" text-anchor="middle" font-family="{FONT}" font-size="13" letter-spacing="4" fill="#94a3b8">桌宠任意切换 · 彩蛋随机降临 · 侵蚀轮流蔓延 · AI 低语 — 恐怖绝不绑架正常使用</text>
{fx_overlay(W5,H5,seed=65,meteors=2,particles=30)}
{animated_border(W5,H5,"#f59e0b")}
</svg>"""
open(os.path.join(OUT, "gods.svg"), "w").write(gods_svg)

# ---------------------------------------------------------------- DIVIDER
# 2026-12-31 animation-max: README chapters had static gaps between panels.
# Animated ritual divider: planet portal + bow + abyss eye + yog bubbles +
# equalizer + flowing inscription marquee. SMIL only, zero JS/external.
W6, H6 = 1200, 112
marquee = "万物归一，一即万物 ✦ 星球是秩序 ✦ 星云是浪漫 ✦ 克苏鲁是深渊 ✦ "
divider = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W6} {H6}" width="{W6}" height="{H6}" role="img" aria-label="万物归一，一即万物 — 星球是秩序，星云是浪漫，克苏鲁是深渊">
<title>万物归一，一即万物</title>{DEFS_COMMON}
<rect width="{W6}" height="{H6}" rx="20" fill="url(#bg)"/>
{nebula(W6,H6)}{stars(W6,H6,42,seed=81)}
<path d="M24 48 C300 18 900 78 1176 48" fill="none" stroke="url(#ringGrad)" stroke-width="3" stroke-dasharray="12 12" opacity="0.8" filter="url(#glow)">
 <animate attributeName="stroke-dashoffset" values="0;-288" dur="8s" repeatCount="indefinite"/></path>
<g font-family="{SERIF}" font-size="17" font-weight="700" fill="url(#titleGrad)" opacity="0.92">
 <text x="0" y="102">{marquee*3}<animate attributeName="x" values="0;-560" dur="22s" repeatCount="indefinite"/></text>
</g>
<g transform="translate(600,42)">
 <animateTransform attributeName="transform" type="translate" values="600 38;600 46;600 38" dur="4s" repeatCount="indefinite"/>
 <circle r="24" fill="url(#planetGrad)" filter="url(#glow)"><animate attributeName="r" values="23;25.5;23" dur="4s" repeatCount="indefinite"/></circle>
 <ellipse rx="46" ry="14" fill="none" stroke="url(#ringGrad)" stroke-width="5" stroke-linecap="round">
  <animateTransform attributeName="transform" type="rotate" values="-8;8;-8" dur="5.6s" repeatCount="indefinite"/></ellipse>
 <g><circle r="5" fill="#f9a8d4" filter="url(#glow)"/>
  <animateMotion dur="7s" repeatCount="indefinite" path="M-46,0 a46,14 0 1,0 92,0 a46,14 0 1,0 -92,0"/></g>
</g>
{bow(600, 14, 0.34)}
{eye(150, 42, 110, dur_blink=5.8)}
{yog_bubbles(1050, 42, 0.72, seed=91)}
{heart_key(330, 42, 0.8)}
{equalizer(780, 66, n=12, maxh=34, seed=92)}
{tentacles(W6, H6+4, n=7, seed=12, maxh=44)}
{fx_overlay(W6,H6,seed=66,meteors=1,particles=14)}
{animated_border(W6,H6,"#c084fc")}
</svg>"""
open(os.path.join(OUT, "divider.svg"), "w").write(divider)
print("generated", os.listdir(OUT))
