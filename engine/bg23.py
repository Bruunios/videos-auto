"""Cenários: Vingadores: Ultimato (manopla, martelo, túnel quântico, penhasco de Vormir, portais),
E se as baleias sumissem? (cachalote, fundo do mar, cocô/adubo, fitoplâncton, praia de dia, plástico, carbono),
One Punch Man (cidade, nave alienígena, Lua, estouro de soco, academia). Desenhos originais."""
import math, random
from bg22 import *


# ---------- Vingadores: Ultimato ----------
STONES = ("#e5383b", "#f2c94c", "#5ad07a", "#6ad0ff", "#c86ae8", "#ff9a3a")


def gauntlet(x, y, s=1.0, n=6, glow=False):
    out = f'<g transform="translate({x},{y}) scale({s})">'
    if glow:
        out += '<circle cx="0" cy="-40" r="260" fill="#fff4c0" opacity="0.35"/><circle cx="0" cy="-40" r="170" fill="#fff4c0" opacity="0.4"/>'
    out += (f'<rect x="-90" y="60" width="180" height="170" rx="30" fill="#8a6a5a" stroke="{OL}" stroke-width="9"/>'
            f'<path d="M-120,70 Q-130,-80 -80,-120 L80,-120 Q130,-80 120,70 Z" fill="#a8745a" stroke="{OL}" stroke-width="9"/>')
    for i in range(4):
        fx = -84 + i * 56
        out += f'<rect x="{fx-22}" y="-230" width="44" height="130" rx="22" fill="#a8745a" stroke="{OL}" stroke-width="8"/>'
    out += f'<rect x="-170" y="-60" width="60" height="120" rx="28" fill="#a8745a" stroke="{OL}" stroke-width="8" transform="rotate(-30 -140 0)"/>'
    pos = [(-84, -200), (-28, -200), (28, -200), (84, -200), (-150, -10), (0, -20)]
    for i, (sx, sy) in enumerate(pos[:n]):
        out += f'<circle cx="{sx}" cy="{sy}" r="{24 if i < 5 else 38}" fill="{STONES[i]}" stroke="{OL}" stroke-width="6"/>'
    return out + '</g>'


def hammer(x, y, s=1.0, rot=0, glow=False):
    out = f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
    if glow:
        out += '<circle cx="0" cy="-60" r="220" fill="#bfe8ff" opacity="0.35"/>'
    out += (f'<rect x="-22" y="-20" width="44" height="300" rx="14" fill="#7a5236" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M-22,60 L22,80 M-22,120 L22,140 M-22,180 L22,200" stroke="#5a3a26" stroke-width="6"/>'
            f'<rect x="-150" y="-170" width="300" height="170" rx="18" fill="#9aa0aa" stroke="{OL}" stroke-width="10"/>'
            f'<rect x="-150" y="-170" width="300" height="40" rx="14" fill="#c4c8d0"/>'
            f'<circle cx="0" cy="-85" r="34" fill="none" stroke="#6a707a" stroke-width="8"/></g>')
    return out


def quantum_tunnel():
    out = f'<rect width="{W}" height="{H}" fill="#0a0620"/>'
    for i in range(14, 0, -1):
        r = i * 70
        c = ("#5a2ab8", "#2a8ae8", "#c84ae8", "#1e5ad8")[i % 4]
        out += f'<ellipse cx="540" cy="860" rx="{r}" ry="{r*1.25:.0f}" fill="none" stroke="{c}" stroke-width="{10+i}" opacity="{0.25+0.04*i:.2f}"/>'
    random.seed(7)
    for _ in range(60):
        out += f'<circle cx="{random.randint(0, W)}" cy="{random.randint(0, H)}" r="{random.randint(3, 9)}" fill="#e8f0ff" opacity="0.7"/>'
    return out + '<circle cx="540" cy="860" r="60" fill="#ffffff" opacity="0.9"/>'


def vormir(glow=True):
    out = sky("#1a0e2e", "#5a3a7a")
    out += stars(50, 800, 11)
    out += (f'<path d="M0,1100 L420,1060 L470,1120 L470,{H} L0,{H} Z" fill="#3a2e44" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M640,1120 L700,1070 L1080,1090 L1080,{H} L640,{H} Z" fill="#3a2e44" stroke="{OL}" stroke-width="8"/>'
            f'<rect x="470" y="1150" width="170" height="{H-1150}" fill="#0a0612"/>')
    if glow:
        out += '<circle cx="555" cy="1700" r="160" fill="#ff9a3a" opacity="0.35"/><circle cx="555" cy="1700" r="60" fill="#ffd08a" opacity="0.8"/>'
    out += f'<path d="M0,1100 Q200,1080 420,1060" stroke="#8a7a9a" stroke-width="5" fill="none"/>'
    return out


def portal(x, y, r=180):
    out = ''
    for k in range(5):
        out += f'<circle cx="{x}" cy="{y}" r="{r-k*8}" fill="none" stroke="{("#ffb03a", "#ffd86a", "#ff7a2a")[k % 3]}" stroke-width="10" stroke-dasharray="18 14" opacity="0.9"/>'
    return out + f'<circle cx="{x}" cy="{y}" r="{r-50}" fill="#ffe6b0" opacity="0.35"/>'


def portals_field():
    out = battleworld()
    for (x, y, r) in ((200, 980, 150), (540, 860, 200), (880, 1000, 150), (360, 640, 110), (760, 620, 110)):
        out += portal(x, y, r)
    return out


def dust_people(n=8, seed=4):
    random.seed(seed)
    out = ''
    for i in range(n):
        x = 80 + i * 130
        for _ in range(16):
            out += f'<circle cx="{x + random.randint(-40, 60)}" cy="{1200 + random.randint(-300, 200)}" r="{random.randint(4, 12)}" fill="#8a7460" opacity="0.7"/>'
    return out


def base_ruins():
    out = sky("#2a1e1e", "#6a3a2a")
    out += smoke(250, 700, 1.6) + smoke(820, 620, 1.4)
    out += (f'<path d="M0,1450 L120,1180 L260,1300 L380,1120 L520,1340 L650,1160 L800,1320 L940,1150 L1080,1260 L1080,{H} L0,{H} Z" '
            f'fill="#5a5258" stroke="{OL}" stroke-width="9"/>')
    out += explosion(540, 1000, 1.2)
    return out


# ---------- Baleias ----------
def sperm_whale(x, y, s=1.0, rot=0, dead=False, flip=False):
    sx = -s if flip else s
    eye = (f'<path d="M150,-10 l22,22 M172,-10 l-22,22" stroke="{OL}" stroke-width="6"/>' if dead
           else f'<circle cx="160" cy="0" r="12" fill="{OL}"/><circle cx="164" cy="-4" r="4" fill="#fff"/>')
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({sx},{s})">'
            f'<path d="M-380,-10 L-470,-90 L-450,10 L-470,100 L-380,20 Z" fill="#5a6070" stroke="{OL}" stroke-width="9"/>'
            f'<path d="M-390,0 Q-250,-120 -40,-130 L300,-130 Q360,-130 360,-40 L360,60 Q360,110 300,110 L-60,110 Q-250,110 -390,20 Z" '
            f'fill="#6a7284" stroke="{OL}" stroke-width="10"/>'
            f'<path d="M-200,90 Q0,120 300,105" stroke="#8a92a4" stroke-width="10" fill="none"/>'
            f'<path d="M40,100 L0,170 L90,110 Z" fill="#5a6070" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M230,80 L340,80" stroke="{OL}" stroke-width="6"/>'
            f'{eye}<path d="M-120,-125 q20,-30 40,0" fill="#5a6070" stroke="{OL}" stroke-width="6"/></g>')


def ocean_depth(deep=False):
    top, bot = ("#0e3a5a", "#04101e") if deep else ("#2a8ac0", "#0a2a4a")
    out = sky(top, bot)
    out += ''.join(f'<path d="M{x},0 L{x+80},0 L{x+260},{H} L{x+120},{H} Z" fill="#bfe8ff" opacity="0.07"/>' for x in (60, 380, 700))
    if deep:
        out += f'<path d="M0,1600 Q300,1540 540,1600 Q800,1660 1080,1580 V{H} H0 Z" fill="#2a2a30" stroke="{OL}" stroke-width="7"/>'
    return out


def poop_cloud(x, y, s=1.0, seed=2):
    random.seed(seed)
    out = f'<g transform="translate({x},{y}) scale({s})">'
    for _ in range(40):
        out += f'<circle cx="{random.randint(-180, 180)}" cy="{random.randint(-120, 120)}" r="{random.randint(10, 34)}" fill="{random.choice(("#a86a3a", "#c8843a", "#8a5a2a"))}" opacity="0.75"/>'
    return out + '</g>'


def phyto(n=70, seed=5, y0=0, y1=H):
    random.seed(seed)
    out = ''
    for _ in range(n):
        x, y, r = random.randint(0, W), random.randint(y0, y1), random.randint(6, 16)
        out += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#6ae07a" stroke="#2a7a3a" stroke-width="3" opacity="0.85"/>'
    return out


def phyto_close():
    out = sky("#3aa0c8", "#1a5a7a")
    random.seed(9)
    for _ in range(14):
        x, y = random.randint(80, 1000), random.randint(300, 1500)
        r = random.randint(40, 90)
        out += (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#7ae08a" stroke="{OL}" stroke-width="6" opacity="0.9"/>'
                f'<circle cx="{x-r*0.3:.0f}" cy="{y-r*0.3:.0f}" r="{r*0.25:.0f}" fill="#c8ffd0"/>')
    return out


def beach_day(sea_y=1050, shore=1350):
    out = sky("#8ad0f0", "#e8f4fa", 0, sea_y)
    out += sun(860, 260, 90)
    out += cloud(260, 300, 1.2) + cloud(640, 420, 0.8)
    out += f'<rect y="{sea_y}" width="{W}" height="{shore-sea_y}" fill="#3a8ac0"/>'
    out += ''.join(f'<path d="M{x},{y} q30,-14 60,0" stroke="#e8f4fa" stroke-width="5" fill="none"/>' for x, y in ((80, sea_y + 70), (420, sea_y + 150), (780, sea_y + 90)))
    out += f'<path d="M0,{shore} Q540,{shore-50} 1080,{shore} V{H} H0 Z" fill="#e8d0a0" stroke="{OL}" stroke-width="6"/>'
    return out


def plastic_bag(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<path d="M-70,-60 Q-80,90 -50,110 L50,110 Q80,90 70,-60 Z" fill="#e8f0f4" stroke="{OL}" stroke-width="6" opacity="0.9"/>'
            f'<path d="M-50,-60 Q-50,-120 -20,-120 Q0,-120 -10,-60 M50,-60 Q50,-120 20,-120 Q0,-120 10,-60" stroke="{OL}" stroke-width="6" fill="#e8f0f4"/></g>')


def rope_coil(x, y, s=1.0):
    out = f'<g transform="translate({x},{y}) scale({s})">'
    for r in (90, 66, 42):
        out += f'<circle r="{r}" fill="none" stroke="#c8a050" stroke-width="18"/><circle r="{r}" fill="none" stroke="{OL}" stroke-width="3" stroke-dasharray="10 10"/>'
    return out + '</g>'


def co2_cloud(x, y, s=1.0, txt="CO₂"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-170,40 Q-200,-40 -110,-60 Q-90,-130 0,-110 Q80,-150 120,-70 Q210,-60 180,40 Z" fill="#6a6a74" stroke="{OL}" stroke-width="8"/>'
            f'<text x="0" y="20" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="90" fill="#f8f4ec">{txt}</text></g>')


def thermometer(x, y, s=1.0, k=0.8):
    h = 380 * k
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-40" y="-420" width="80" height="440" rx="40" fill="#f8f4ec" stroke="{OL}" stroke-width="8"/>'
            f'<rect x="-22" y="{-h:.0f}" width="44" height="{h:.0f}" fill="#e5383b"/>'
            f'<circle cx="0" cy="40" r="70" fill="#e5383b" stroke="{OL}" stroke-width="8"/></g>')


# ---------- One Punch Man ----------
def city_day(destroyed=False):
    out = sky("#8ac8f0", "#e8f0f4")
    random.seed(12)
    x = -20
    while x < W:
        w, h = random.randint(120, 200), random.randint(400, 900)
        c = random.choice(("#b8c0cc", "#9aa4b4", "#c8ccd4"))
        if destroyed and random.random() < 0.5:
            out += f'<path d="M{x},{1450} L{x},{1450-h*0.5:.0f} L{x+w*0.4:.0f},{1450-h*0.6:.0f} L{x+w},{1450-h*0.35:.0f} L{x+w},1450 Z" fill="{c}" stroke="{OL}" stroke-width="7"/>'
        else:
            out += f'<rect x="{x}" y="{1450-h}" width="{w}" height="{h}" fill="{c}" stroke="{OL}" stroke-width="7"/>'
            for wy in range(1450 - h + 40, 1420, 90):
                for wx in range(x + 25, x + w - 30, 55):
                    out += f'<rect x="{wx}" y="{wy}" width="26" height="40" fill="#5a7a9a"/>'
        x += w + 10
    out += f'<rect y="1450" width="{W}" height="{H-1450}" fill="#6a6a70" stroke="{OL}" stroke-width="7"/>'
    if destroyed:
        out += smoke(200, 900, 1.4) + smoke(860, 800, 1.2) + explosion(600, 1200, 0.9)
    return out


def alien_ship(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<ellipse cx="0" cy="40" rx="520" ry="120" fill="#4a3a5a" stroke="{OL}" stroke-width="12"/>'
            f'<ellipse cx="0" cy="-30" rx="280" ry="150" fill="#6a5a8a" stroke="{OL}" stroke-width="12"/>'
            + ''.join(f'<circle cx="{px}" cy="60" r="22" fill="#ffd86a" stroke="{OL}" stroke-width="5"/>' for px in range(-400, 401, 100))
            + f'<path d="M-200,150 L-260,260 M0,160 L0,290 M200,150 L260,260" stroke="#c86ae8" stroke-width="14" opacity="0.7"/></g>')


def moon_surface():
    out = starfield(80, 21)
    out += f'<circle cx="820" cy="420" r="150" fill="#3a7ac8" stroke="{OL}" stroke-width="8"/>'
    out += f'<path d="M760,360 Q800,330 840,370 Q850,420 800,440 Q760,420 760,360 Z" fill="#5aa05a"/>'
    out += f'<path d="M0,1300 Q540,1200 1080,1300 V{H} H0 Z" fill="#b8b4ac" stroke="{OL}" stroke-width="8"/>'
    for cx, cy, r in ((200, 1500, 70), (640, 1420, 50), (900, 1620, 90), (420, 1700, 40)):
        out += f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*0.4:.0f}" fill="#8a867e" stroke="{OL}" stroke-width="5"/>'
    return out


def punch_burst(x=540, y=860, s=1.0, c="#f2c94c"):
    pts = []
    for i in range(24):
        a = i * math.pi / 12
        r = (360 if i % 2 == 0 else 190) * s
        pts.append(f"{x + r * math.cos(a):.0f},{y + r * math.sin(a):.0f}")
    out = f'<polygon points="{" ".join(pts)}" fill="{c}" stroke="{OL}" stroke-width="10"/>'
    out += f'<circle cx="{x}" cy="{y}" r="{110*s:.0f}" fill="#fff6c8"/>'
    return out


def speed_lines(c="#f8f4ec", bgc="#e5383b"):
    out = f'<rect width="{W}" height="{H}" fill="{bgc}"/>'
    for i in range(48):
        a = i * math.pi / 24
        out += (f'<path d="M{540 + 260*math.cos(a):.0f},{960 + 260*math.sin(a):.0f} L{540 + 1400*math.cos(a+0.03):.0f},{960 + 1400*math.sin(a+0.03):.0f} '
                f'L{540 + 1400*math.cos(a-0.03):.0f},{960 + 1400*math.sin(a-0.03):.0f} Z" fill="{c}" opacity="0.8"/>')
    return out


def dumbbell(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<rect x="-150" y="-14" width="300" height="28" fill="#9aa0aa" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="-190" y="-70" width="60" height="140" rx="12" fill="#3a3a44" stroke="{OL}" stroke-width="7"/>'
            f'<rect x="130" y="-70" width="60" height="140" rx="12" fill="#3a3a44" stroke="{OL}" stroke-width="7"/></g>')


def hair_strands(x, y, s=1.0, seed=3):
    random.seed(seed)
    out = f'<g transform="translate({x},{y}) scale({s})">'
    for _ in range(12):
        x0, y0 = random.randint(-200, 200), random.randint(-150, 150)
        out += f'<path d="M{x0},{y0} q30,-40 60,0 t60,0" stroke="#3a2a20" stroke-width="7" fill="none"/>'
    return out + '</g>'


def gym():
    out = wall("#d8c8a8", 1400) + floor("#8a6a4a", 1400)
    out += window(250, 500, 300, 360) + window(800, 500, 300, 360)
    return out


# desenhos novos (25/12/2026): substituem as versões acima, mesma assinatura
from bichos import sperm_whale
from bg33 import beach_day
