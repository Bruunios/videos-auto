"""Cenários: O Grande Truque (palco vitoriano, tanque d'água, cartola, laboratório de Tesla, galpão de tanques),
E se nada quebrasse? (lâmpada centenária, quartel de bombeiros, celular, geladeira, fábrica, lixo eletrônico, Câmara),
Fullmetal Alchemist (círculo de transmutação, armadura, pedra filosofal, almas, Portão, covil do Pai). Desenhos originais."""
import math, random
from bg23 import *


# ---------- O Grande Truque ----------
def theater_stage(dark=False, curtain=0.0, crowd=True):
    """palco vitoriano: cortinas vermelhas, tablado, ribalta; curtain 0 = aberta, 1 = fechada"""
    base = "#1a1018" if dark else "#3a1e28"
    out = f'<rect width="{W}" height="{H}" fill="{base}"/>'
    out += f'<rect x="120" y="260" width="840" height="1160" fill="{"#0e0a12" if dark else "#2a1a2e"}"/>'
    if not dark:
        out += '<ellipse cx="540" cy="1380" rx="380" ry="70" fill="#fff4c0" opacity="0.18"/>'
        out += '<path d="M540,260 L300,1400 L780,1400 Z" fill="#fff4c0" opacity="0.07"/>'
    out += f'<rect x="0" y="1400" width="{W}" height="140" fill="#7a4a2a" stroke="{OL}" stroke-width="8"/>'
    for x in range(0, W, 90):
        out += f'<line x1="{x}" y1="1400" x2="{x-30}" y2="1540" stroke="#5a3420" stroke-width="5"/>'
    for x in range(80, W, 130):
        out += f'<ellipse cx="{x}" cy="1410" rx="26" ry="12" fill="#ffe9a8" stroke="{OL}" stroke-width="4"/>'
    out += f'<rect x="0" y="1540" width="{W}" height="{H-1540}" fill="#120a10"/>'
    if crowd:
        for i, x in enumerate(range(-20, W + 60, 110)):
            y = 1700 + (i % 2) * 30
            out += f'<circle cx="{x}" cy="{y}" r="58" fill="#0a0608"/><rect x="{x-80}" y="{y+40}" width="160" height="200" rx="60" fill="#0a0608"/>'
    cl = 120 + curtain * 420
    for side in (-1, 1):
        x0 = 0 if side < 0 else W - cl
        out += f'<rect x="{x0}" y="200" width="{cl}" height="1210" fill="#a8222e" stroke="{OL}" stroke-width="8"/>'
        for k in range(1, int(cl // 45)):
            xx = x0 + k * 45
            out += f'<line x1="{xx}" y1="210" x2="{xx}" y2="1400" stroke="#7a1620" stroke-width="7"/>'
    out += f'<rect x="0" y="150" width="{W}" height="130" fill="#b8323a" stroke="{OL}" stroke-width="8"/>'
    for x in range(0, W, 60):
        out += f'<path d="M{x},280 Q{x+30},330 {x+60},280" fill="#b8323a" stroke="{OL}" stroke-width="5"/>'
    out += f'<rect x="0" y="0" width="{W}" height="150" fill="#2a1418"/>'
    out += f'<text x="540" y="240" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="56" fill="#f2c94c">TEATRO REAL</text>'
    return out


def water_tank(x, y, s=1.0, person=False, bubbles=True, locked=True):
    out = f'<g transform="translate({x},{y}) scale({s})">'
    out += f'<rect x="-170" y="-420" width="340" height="440" rx="14" fill="#8ad0f0" opacity="0.35" stroke="{OL}" stroke-width="10"/>'
    out += f'<rect x="-160" y="-360" width="320" height="370" fill="#3a8ac8" opacity="0.55"/>'
    out += '<path d="M-160,-360 Q-80,-385 0,-360 T160,-360" fill="none" stroke="#c8ecff" stroke-width="6"/>'
    if person:
        out += ('<g opacity="0.85"><circle cx="0" cy="-250" r="44" fill="#2a3a5a"/>'
                '<rect x="-46" y="-205" width="92" height="160" rx="30" fill="#2a3a5a"/>'
                '<path d="M-46,-190 L-110,-280 M46,-190 L110,-280" stroke="#2a3a5a" stroke-width="26" stroke-linecap="round"/></g>')
    if bubbles:
        for i, (bx, by, r) in enumerate([(-60, -120, 14), (40, -200, 10), (-20, -300, 18), (80, -90, 8), (-100, -250, 9), (20, -60, 12)]):
            out += f'<circle cx="{bx}" cy="{by}" r="{r}" fill="none" stroke="#e8f8ff" stroke-width="4"/>'
    out += f'<rect x="-190" y="-440" width="380" height="40" rx="8" fill="#6a6a74" stroke="{OL}" stroke-width="8"/>'
    if locked:
        out += (f'<rect x="-34" y="-470" width="68" height="56" rx="8" fill="#c8a03a" stroke="{OL}" stroke-width="6"/>'
                f'<path d="M-20,-470 Q-20,-505 0,-505 Q20,-505 20,-470" fill="none" stroke="{OL}" stroke-width="8"/>')
    out += f'<rect x="-190" y="10" width="380" height="40" rx="8" fill="#6a6a74" stroke="{OL}" stroke-width="8"/>'
    return out + '</g>'


def top_hat(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<ellipse cx="0" cy="60" rx="170" ry="38" fill="#1e1e28" stroke="{OL}" stroke-width="8"/>'
            f'<rect x="-100" y="-160" width="200" height="220" rx="14" fill="#2a2a36" stroke="{OL}" stroke-width="8"/>'
            f'<rect x="-100" y="10" width="200" height="34" fill="#b8323a" stroke="{OL}" stroke-width="6"/>'
            f'<ellipse cx="0" cy="-160" rx="100" ry="22" fill="#3a3a48" stroke="{OL}" stroke-width="7"/></g>')


def stage_doors(x1=300, x2=780, open1=False, open2=False):
    out = ''
    for x, op in ((x1, open1), (x2, open2)):
        out += f'<rect x="{x-110}" y="900" width="220" height="500" rx="10" fill="#5a3a24" stroke="{OL}" stroke-width="9"/>'
        if op:
            out += f'<rect x="{x-95}" y="915" width="190" height="485" fill="#fff4c0"/>'
            out += f'<path d="M{x-95},915 L{x-160},880 L{x-160},1420 L{x-95},1400 Z" fill="#7a5034" stroke="{OL}" stroke-width="7"/>'
        else:
            out += f'<rect x="{x-95}" y="915" width="190" height="485" fill="#7a5034" stroke="{OL}" stroke-width="5"/>'
            out += f'<circle cx="{x+60}" cy="1160" r="14" fill="#f2c94c" stroke="{OL}" stroke-width="4"/>'
    return out


def tesla_coil(x, y, s=1.0, arcs=True):
    out = f'<g transform="translate({x},{y}) scale({s})">'
    out += f'<rect x="-90" y="-40" width="180" height="60" rx="10" fill="#4a3a2a" stroke="{OL}" stroke-width="8"/>'
    out += f'<rect x="-50" y="-520" width="100" height="490" fill="#c87a3a" stroke="{OL}" stroke-width="8"/>'
    for yy in range(-500, -40, 26):
        out += f'<line x1="-50" y1="{yy}" x2="50" y2="{yy+8}" stroke="#8a4a1e" stroke-width="5"/>'
    out += f'<ellipse cx="0" cy="-560" rx="150" ry="60" fill="#b8bcc8" stroke="{OL}" stroke-width="9"/>'
    if arcs:
        rnd = random.Random(5)
        for k in range(6):
            a = -170 + k * 55
            px, py = 0, -560
            d = f'M{px},{py}'
            for j in range(5):
                px += math.cos(math.radians(a)) * 60 + rnd.uniform(-25, 25)
                py += math.sin(math.radians(a)) * 60 + rnd.uniform(-25, 25)
                d += f' L{px:.0f},{py:.0f}'
            out += f'<path d="{d}" fill="none" stroke="#bfe8ff" stroke-width="12" opacity="0.5"/><path d="{d}" fill="none" stroke="#ffffff" stroke-width="5"/>'
    return out + '</g>'


def tesla_lab(arcs=True):
    out = f'<rect width="{W}" height="{H}" fill="#141a2a"/>'
    out += wall("#1e2436", 1400) + floor("#2a2a34", 1400)
    out += '<circle cx="540" cy="700" r="520" fill="#6ad0ff" opacity="0.08"/>'
    for x in (150, 930):
        out += f'<rect x="{x-40}" y="300" width="80" height="1100" fill="#2a2e40" stroke="{OL}" stroke-width="7"/>'
    out += f'<path d="M0,240 L{W},240" stroke="#3a3e52" stroke-width="30"/>'
    out += tesla_coil(540, 1390, 1.15, arcs)
    out += f'<text x="540" y="190" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="50" fill="#6ad0ff">COLORADO</text>'
    return out


def london_night():
    out = sky("#0e1428", "#2a3050") + stars(30, 600, 4) + moon(850, 300, 70)
    out += buildings(1450, night=True, lit=0.5, seed=9)
    out += ground("#2a2a30", 1450, "#1e1e24")
    for x in (180, 900):
        out += (f'<rect x="{x-10}" y="950" width="20" height="500" fill="#1e1e24" stroke="{OL}" stroke-width="5"/>'
                f'<rect x="{x-40}" y="890" width="80" height="80" rx="10" fill="#ffd87a" stroke="{OL}" stroke-width="6"/>'
                f'<circle cx="{x}" cy="930" r="120" fill="#ffd87a" opacity="0.15"/>')
    return out


def tanks_hall(n=5, lit=True):
    out = f'<rect width="{W}" height="{H}" fill="#0e1014"/>' + wall("#1a1c22", 1400) + floor("#14161a", 1400)
    if lit:
        out += '<path d="M540,0 L120,1450 L960,1450 Z" fill="#fff4c0" opacity="0.06"/>'
    for i in range(n):
        x = 140 + i * (800 / max(1, n - 1))
        sc = 0.62 if i % 2 else 0.7
        y = 1380 - (i % 2) * 60
        out += water_tank(x, y, sc, person=True, bubbles=False, locked=False)
    return out


def knot(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-200,0 Q-60,-40 -30,0 Q0,60 30,0 Q60,-40 200,0" fill="none" stroke="#c8a06a" stroke-width="30" stroke-linecap="round"/>'
            f'<path d="M-200,0 Q-60,-40 -30,0 Q0,60 30,0 Q60,-40 200,0" fill="none" stroke="{OL}" stroke-width="4"/>'
            f'<circle cx="0" cy="20" r="46" fill="#c8a06a" stroke="{OL}" stroke-width="7"/></g>')


# ---------- E se nada quebrasse? ----------
def bulb(x, y, s=1.0, on=True, broken=False, glow=True):
    out = f'<g transform="translate({x},{y}) scale({s})">'
    if on and glow:
        out += '<circle cx="0" cy="-20" r="230" fill="#fff4a0" opacity="0.22"/><circle cx="0" cy="-20" r="150" fill="#fff4a0" opacity="0.3"/>'
    fill = "#fff2a0" if on else "#c8ccd4"
    out += f'<path d="M-90,-40 A110,110 0 1 1 90,-40 Q60,10 55,70 L-55,70 Q-60,10 -90,-40 Z" fill="{fill}" stroke="{OL}" stroke-width="9" opacity="0.95"/>'
    out += f'<path d="M-30,60 L-30,-10 Q0,-60 30,-10 L30,60" fill="none" stroke="{"#e8902a" if on else "#6a6a74"}" stroke-width="7"/>'
    if broken:
        out += f'<path d="M-60,-120 L-20,-60 L-50,-20 L0,20" fill="none" stroke="{OL}" stroke-width="7"/>'
    out += f'<rect x="-58" y="70" width="116" height="70" rx="10" fill="#9a9aa8" stroke="{OL}" stroke-width="8"/>'
    out += f'<path d="M-58,95 L58,95 M-58,118 L58,118" stroke="{OL}" stroke-width="5"/><rect x="-24" y="140" width="48" height="24" rx="8" fill="#5a5a66" stroke="{OL}" stroke-width="6"/>'
    return out + '</g>'


def fire_station(night=False):
    out = sky("#8ac8f0" if not night else "#141a30", "#e8f4fa" if not night else "#2a3050")
    out += ground("#8a8a8a", 1450, "#6a6a6a")
    out += f'<rect x="90" y="560" width="900" height="890" fill="#c8423a" stroke="{OL}" stroke-width="10"/>'
    out += f'<path d="M60,580 L540,380 L1020,580 Z" fill="#8a2a24" stroke="{OL}" stroke-width="10"/>'
    out += f'<rect x="220" y="640" width="640" height="110" rx="10" fill="#f8f4ec" stroke="{OL}" stroke-width="7"/>'
    out += f'<text x="540" y="720" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="72" fill="#c8423a">BOMBEIROS</text>'
    for x in (300, 780):
        out += f'<rect x="{x-170}" y="860" width="340" height="590" fill="#3a3a44" stroke="{OL}" stroke-width="9"/>'
        for yy in range(900, 1440, 70):
            out += f'<line x1="{x-170}" y1="{yy}" x2="{x+170}" y2="{yy}" stroke="#2a2a32" stroke-width="6"/>'
    out += f'<line x1="300" y1="860" x2="300" y2="1000" stroke="{OL}" stroke-width="5"/>' + bulb(300, 1060, 0.55, True)
    return out


def smartphone(x, y, s=1.0, cracked=False, screen="#3a7ac8", txt=""):
    out = f'<g transform="translate({x},{y}) scale({s})">'
    out += f'<rect x="-130" y="-250" width="260" height="500" rx="38" fill="#1e1e26" stroke="{OL}" stroke-width="9"/>'
    out += f'<rect x="-110" y="-215" width="220" height="420" rx="14" fill="{screen}"/>'
    out += '<rect x="-40" y="-236" width="80" height="12" rx="6" fill="#3a3a46"/>'
    if txt:
        out += f'<text x="0" y="10" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="64" fill="#f8f4ec">{txt}</text>'
    if cracked:
        out += f'<path d="M-100,-180 L-20,-60 L-80,40 L30,120 L-10,200 M-20,-60 L90,-120 M-80,40 L-110,90" fill="none" stroke="#f8f4ec" stroke-width="6"/>'
    return out + '</g>'


def fridge(x, y, s=1.0, c="#e8eef2", old=False):
    out = f'<g transform="translate({x},{y}) scale({s})">'
    col = "#d8e8d0" if old else c
    out += f'<rect x="-170" y="-620" width="340" height="620" rx="40" fill="{col}" stroke="{OL}" stroke-width="9"/>'
    out += f'<line x1="-170" y1="-420" x2="170" y2="-420" stroke="{OL}" stroke-width="7"/>'
    out += f'<rect x="120" y="-560" width="18" height="100" rx="9" fill="#9a9aa8" stroke="{OL}" stroke-width="5"/><rect x="120" y="-380" width="18" height="160" rx="9" fill="#9a9aa8" stroke="{OL}" stroke-width="5"/>'
    if old:
        out += f'<text x="0" y="-480" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="40" fill="#5a7a5a">1975</text>'
    return out + '</g>'


def factory(closed=False, smoke_on=True):
    out = sky("#a8c8e0" if not closed else "#6a7484", "#e8eef2" if not closed else "#a8aeb8")
    out += ground("#7a7a6a", 1450, "#5a5a4a")
    for x in (220, 420):
        out += f'<rect x="{x-45}" y="520" width="90" height="500" fill="#8a4a3a" stroke="{OL}" stroke-width="8"/>'
        if smoke_on and not closed:
            out += smoke(x, 470, 1.0, "#8a8a92", 0.8) + smoke(x + 40, 360, 1.3, "#9a9aa2", 0.6)
    out += f'<rect x="100" y="980" width="880" height="470" fill="#b8a88a" stroke="{OL}" stroke-width="9"/>'
    for i in range(4):
        x0 = 100 + i * 220
        out += f'<path d="M{x0},980 L{x0+110},860 L{x0+220},980 Z" fill="#9a8a6a" stroke="{OL}" stroke-width="8"/>'
    out += f'<rect x="420" y="1180" width="240" height="270" fill="{"#5a5a66" if closed else "#3a3a44"}" stroke="{OL}" stroke-width="8"/>'
    for x in (220, 760, 880):
        out += f'<rect x="{x-50}" y="1060" width="100" height="80" fill="{"#2a2a32" if closed else "#ffe9a8"}" stroke="{OL}" stroke-width="6"/>'
    if closed:
        out += stamp("FECHADA", "#d23b3b", 540, 1300, 80, -8)
    return out


def ewaste_pile():
    out = sky("#c8a878", "#e8d8b8") + ground("#8a7a5a", 1300, "#6a5a3a")
    rnd = random.Random(11)
    for i in range(26):
        x = rnd.uniform(40, 1040); y = rnd.uniform(1200, 1500); r = rnd.uniform(-40, 40)
        k = i % 4
        if k == 0:
            out += smartphone(x, y, 0.32, cracked=True, screen="#2a2a34").replace('scale(0.32)', f'rotate({r:.0f}) scale(0.32)')
        elif k == 1:
            out += f'<g transform="translate({x:.0f},{y:.0f}) rotate({r:.0f})"><rect x="-90" y="-60" width="180" height="120" rx="10" fill="#4a4a54" stroke="{OL}" stroke-width="6"/><rect x="-75" y="-48" width="150" height="90" fill="#1e2230"/></g>'
        elif k == 2:
            out += f'<g transform="translate({x:.0f},{y:.0f}) rotate({r:.0f})"><rect x="-70" y="-30" width="140" height="60" rx="8" fill="#3a8a4a" stroke="{OL}" stroke-width="5"/><path d="M-50,-10 L50,-10 M-50,10 L30,10" stroke="#f2c94c" stroke-width="5"/></g>'
        else:
            out += bulb(x, y, 0.3, on=False, broken=True)
    out += f'<path d="M0,1300 Q270,1000 540,1080 Q810,980 1080,1300 Z" fill="#6a5a4a" opacity="0.55"/>'
    return out


def wrench(x, y, s=1.0, rot=-30):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-26" y="-40" width="52" height="300" rx="20" fill="#9aa0ac" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M-80,-120 A85,85 0 1 1 80,-120 L36,-120 L36,-60 L-36,-60 L-36,-120 Z" fill="#9aa0ac" stroke="{OL}" stroke-width="8"/></g>')


def congress_br():
    out = sky("#7ab8e8", "#e8f4fa") + ground("#8ab06a", 1450, "#6a904a")
    out += f'<rect x="80" y="1180" width="920" height="90" fill="#e8e4dc" stroke="{OL}" stroke-width="8"/>'
    out += f'<path d="M180,1180 A150,90 0 0 1 480,1180 Z" fill="#f0ece4" stroke="{OL}" stroke-width="8"/>'
    out += f'<path d="M600,1180 A150,90 0 0 0 900,1180" fill="#f0ece4" stroke="{OL}" stroke-width="8"/>'
    out += f'<path d="M600,1180 L900,1180" stroke="{OL}" stroke-width="8"/>'
    for x in (500, 580):
        out += f'<rect x="{x-30}" y="620" width="60" height="560" fill="#d8d4cc" stroke="{OL}" stroke-width="8"/>'
        for yy in range(660, 1180, 50):
            out += f'<line x1="{x-30}" y1="{yy}" x2="{x+30}" y2="{yy}" stroke="#9aa0ac" stroke-width="4"/>'
    out += f'<rect x="470" y="880" width="140" height="40" fill="#d8d4cc" stroke="{OL}" stroke-width="7"/>'
    out += '<rect x="0" y="1270" width="1080" height="180" fill="#5a8ac8" opacity="0.5"/>'
    return out


def manual_book(x, y, s=1.0, rot=-6):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-150" y="-200" width="300" height="400" rx="12" fill="#3a7ac8" stroke="{OL}" stroke-width="9"/>'
            f'<rect x="-120" y="-160" width="240" height="90" fill="#f8f4ec" stroke="{OL}" stroke-width="5"/>'
            f'<text x="0" y="-100" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="52" fill="#3a7ac8">MANUAL</text>'
            + wrench(0, 60, 0.45, -40) + '</g>')


# ---------- Fullmetal Alchemist ----------
def alch_circle(x, y, s=1.0, c="#6ad0ff", red=False, glow=True):
    c = "#e5383b" if red else c
    out = f'<g transform="translate({x},{y}) scale({s})">'
    if glow:
        out += f'<circle r="360" fill="{c}" opacity="0.14"/>'
    out += f'<circle r="320" fill="none" stroke="{c}" stroke-width="12"/><circle r="270" fill="none" stroke="{c}" stroke-width="6"/>'
    pts = [(270 * math.cos(math.radians(a - 90)), 270 * math.sin(math.radians(a - 90))) for a in (0, 120, 240)]
    out += f'<path d="M{pts[0][0]:.0f},{pts[0][1]:.0f} L{pts[1][0]:.0f},{pts[1][1]:.0f} L{pts[2][0]:.0f},{pts[2][1]:.0f} Z" fill="none" stroke="{c}" stroke-width="8"/>'
    out += f'<rect x="-135" y="-135" width="270" height="270" fill="none" stroke="{c}" stroke-width="8" transform="rotate(45)"/>'
    for a in (0, 90, 180, 270):
        px, py = 190 * math.cos(math.radians(a)), 190 * math.sin(math.radians(a))
        out += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="34" fill="none" stroke="{c}" stroke-width="6"/>'
    out += f'<circle r="90" fill="none" stroke="{c}" stroke-width="8"/>'
    for a in range(0, 360, 30):
        px, py = 295 * math.cos(math.radians(a)), 295 * math.sin(math.radians(a))
        out += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="9" fill="{c}"/>'
    return out + '</g>'


def armor_al(x, y, s=1.0, eyes="#ff5a3a", sad=False, empty=False):
    """armadura original nossa (corpo do irmão): elmo arredondado com crista, olhos brilhando"""
    out = f'<g transform="translate({x},{y}) scale({s})">'
    st = "#7a8a9a"; st2 = "#5a6a7a"
    out += f'<rect x="-110" y="-60" width="80" height="320" rx="30" fill="{st2}" stroke="{OL}" stroke-width="9"/><rect x="30" y="-60" width="80" height="320" rx="30" fill="{st2}" stroke="{OL}" stroke-width="9"/>'
    out += f'<path d="M-200,-560 Q-230,-300 -150,-60 L150,-60 Q230,-300 200,-560 Q0,-640 -200,-560 Z" fill="{st}" stroke="{OL}" stroke-width="10"/>'
    out += f'<circle cx="0" cy="-360" r="50" fill="#d8b05a" stroke="{OL}" stroke-width="7"/>'
    for sx in (-1, 1):
        out += f'<ellipse cx="{sx*240}" cy="-540" rx="90" ry="70" fill="{st2}" stroke="{OL}" stroke-width="9"/>'
        out += f'<rect x="{sx*255-40}" y="-500" width="80" height="330" rx="34" fill="{st}" stroke="{OL}" stroke-width="9"/>'
        out += f'<circle cx="{sx*255}" cy="-150" r="48" fill="{st2}" stroke="{OL}" stroke-width="8"/>'
    out += f'<path d="M-120,-620 Q-130,-840 0,-860 Q130,-840 120,-620 Z" fill="{st}" stroke="{OL}" stroke-width="10"/>'
    out += f'<path d="M0,-860 L0,-940 M-12,-930 Q0,-990 40,-960" stroke="{OL}" stroke-width="10" fill="none"/>'
    out += f'<rect x="-90" y="-760" width="180" height="70" rx="14" fill="#1a1c22" stroke="{OL}" stroke-width="7"/>'
    if not empty:
        ey = -722 if not sad else -716
        out += f'<circle cx="-40" cy="{ey}" r="16" fill="{eyes}"/><circle cx="40" cy="{ey}" r="16" fill="{eyes}"/>'
        out += f'<circle cx="-40" cy="{ey}" r="34" fill="{eyes}" opacity="0.25"/><circle cx="40" cy="{ey}" r="34" fill="{eyes}" opacity="0.25"/>'
    out += f'<path d="M-60,-660 L60,-660 M-40,-640 L40,-640" stroke="{OL}" stroke-width="6"/>'
    return out + '</g>'


def ph_stone(x, y, s=1.0, glow=True):
    out = f'<g transform="translate({x},{y}) scale({s})">'
    if glow:
        out += '<circle r="220" fill="#e5383b" opacity="0.2"/><circle r="140" fill="#ff5a5a" opacity="0.28"/>'
    out += f'<path d="M0,-110 L90,-40 L70,80 L-70,80 L-90,-40 Z" fill="#d81e2e" stroke="{OL}" stroke-width="9"/>'
    out += '<path d="M0,-110 L20,-10 L-90,-40 M20,-10 L70,80 M20,-10 L90,-40" stroke="#ff8a8a" stroke-width="5" fill="none"/>'
    return out + '</g>'


def souls(n=9, seed=3, c="#ff8a8a"):
    rnd = random.Random(seed); out = ''
    for i in range(n):
        x = rnd.uniform(120, 960); y = rnd.uniform(380, 1250); s = rnd.uniform(0.6, 1.1)
        out += (f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.2f})" opacity="0.7"><path d="M-60,40 Q-70,-80 0,-90 Q70,-80 60,40 Q30,20 20,60 Q0,30 -20,60 Q-30,20 -60,40 Z" fill="{c}"/>'
                f'<circle cx="-22" cy="-30" r="12" fill="#2a0e14"/><circle cx="22" cy="-30" r="12" fill="#2a0e14"/><ellipse cx="0" cy="10" rx="14" ry="20" fill="#2a0e14"/></g>')
    return out


def gate_truth(open_=False):
    out = f'<rect width="{W}" height="{H}" fill="#f4f2ee"/>'
    out += f'<rect x="240" y="300" width="600" height="1150" fill="#8a8478" stroke="{OL}" stroke-width="12"/>'
    out += f'<rect x="200" y="260" width="680" height="80" fill="#6a645a" stroke="{OL}" stroke-width="10"/>'
    if open_:
        out += f'<rect x="300" y="360" width="480" height="1090" fill="#0a0a0e"/>'
        for (ex, ey) in [(380, 520), (520, 700), (660, 560), (430, 900), (620, 980), (520, 1200), (700, 1260), (360, 1220)]:
            out += f'<ellipse cx="{ex}" cy="{ey}" rx="34" ry="18" fill="#f8f4ec"/><circle cx="{ex}" cy="{ey}" r="11" fill="#e8202a"/>'
    else:
        out += f'<line x1="540" y1="340" x2="540" y2="1450" stroke="{OL}" stroke-width="10"/>'
        for yy in range(420, 1420, 140):
            out += f'<path d="M300,{yy} Q420,{yy-50} 520,{yy} M560,{yy} Q660,{yy-50} 780,{yy}" fill="none" stroke="#5a544a" stroke-width="8"/>'
    out += f'<rect x="0" y="1450" width="{W}" height="{H-1450}" fill="#e8e4dc"/>'
    out += f'<text x="540" y="210" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="60" fill="#5a544a">O PORTÃO</text>'
    return out


def father_lair(red=True):
    out = f'<rect width="{W}" height="{H}" fill="#120a0e"/>' + wall("#1e1218", 1400) + floor("#16100e", 1400)
    if red:
        out += '<circle cx="540" cy="900" r="600" fill="#e5383b" opacity="0.1"/>'
    for i, x in enumerate(range(80, W, 160)):
        out += f'<path d="M{x},0 Q{x+40},500 {x-20},1400" fill="none" stroke="#3a1e26" stroke-width="{26 + (i%3)*8}"/>'
    out += f'<rect x="340" y="1150" width="400" height="80" rx="10" fill="#3a2a30" stroke="{OL}" stroke-width="8"/>'
    out += f'<rect x="380" y="900" width="320" height="260" rx="20" fill="#2e2228" stroke="{OL}" stroke-width="8"/>'
    return out


def country_circle(lit=False):
    out = f'<rect width="{W}" height="{H}" fill="#1a1620"/>'
    out += (f'<path d="M180,620 Q320,420 560,470 Q820,430 900,640 Q980,900 860,1150 Q700,1380 480,1320 Q240,1300 170,1080 Q100,850 180,620 Z" '
            f'fill="#c8b48a" stroke="{OL}" stroke-width="10"/>')
    rnd = random.Random(8)
    for i in range(14):
        x = rnd.uniform(260, 820); y = rnd.uniform(560, 1220)
        out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="10" fill="#7a5a3a"/>'
    out += alch_circle(540, 900, 1.3, red=True, glow=lit)
    out += f'<circle cx="540" cy="900" r="22" fill="#f2c94c" stroke="{OL}" stroke-width="5"/>'
    out += f'<text x="540" y="380" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="56" fill="#c8b48a">O PAÍS</text>'
    return out


def village_house(night=False):
    out = sky("#8ac8f0" if not night else "#141a30", "#f0e8d0" if not night else "#2a3050")
    if night:
        out += stars(30, 700, 6) + moon(820, 320, 60)
    out += ground("#6a9a4a", 1450, "#4a7a3a") + grass_tufts(1470)
    out += house(540, 1450, 520, 460, "#e8d8b8", "#8a4a3a", "#5a3a24")
    out += tree(150, 1450, 1.3) + tree(940, 1450, 1.1)
    return out


def alch_lab(night=True):
    out = f'<rect width="{W}" height="{H}" fill="#1a1620"/>' + wall("#2a2230" if night else "#8a7a6a", 1400) + floor("#3a2e28", 1400)
    for x in (160, 920):
        out += f'<rect x="{x-90}" y="380" width="180" height="700" fill="#4a3628" stroke="{OL}" stroke-width="8"/>'
        for yy in range(470, 1080, 120):
            out += f'<line x1="{x-90}" y1="{yy}" x2="{x+90}" y2="{yy}" stroke="{OL}" stroke-width="6"/>'
            out += f'<rect x="{x-60}" y="{yy-70}" width="40" height="70" fill="#6a2a2a"/><rect x="{x}" y="{yy-60}" width="34" height="60" fill="#2a4a6a"/>'
    out += '<circle cx="540" cy="420" r="60" fill="#ffd87a" opacity="0.5"/>'
    return out


def diary(x, y, s=1.0, rot=0):
    """diário de couro com fecho (sem símbolos)"""
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-120" y="-150" width="240" height="300" rx="14" fill="#6a3a22" stroke="{OL}" stroke-width="9"/>'
            f'<rect x="-120" y="-150" width="34" height="300" fill="#4a2814" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="96" y="-30" width="40" height="60" rx="8" fill="#c8a03a" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="-60" y="-90" width="140" height="50" rx="6" fill="#e8d8b8" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-45,-65 L65,-65" stroke="#6a3a22" stroke-width="6"/></g>')
