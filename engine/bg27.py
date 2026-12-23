"""Cenários: Esqueceram de Mim (sótão, ferro de passar, pá de neve, maçaneta quente, escada congelada, aeroporto),
E se você morasse em Marte? (superfície de Marte, planeta, radiação, sinal atrasado), Solo Leveling (janela do Sistema,
cartão de rank, masmorra, portão duplo, soldado de sombra, rei formiga). Desenhos ORIGINAIS nossos."""
import math, random
from bg26 import *
from bg21 import _earth


# ---------------- Esqueceram de Mim ----------------
def attic(night=True):
    g = f'<rect width="{W}" height="{H}" fill="{"#3a2a24" if night else "#8a6a4a"}"/>'
    g += f'<path d="M0,700 L540,120 L1080,700 L1080,{H} L0,{H} Z" fill="{"#5a4030" if night else "#a8845a"}"/>'
    for k in range(9):
        g += f'<path d="M{540-k*70},{120+k*75} L{540+k*70},{120+k*75}" stroke="#2a1a14" stroke-width="10" opacity="0.5"/>'
    g += f'<path d="M0,700 L540,120 L1080,700" fill="none" stroke="{OL}" stroke-width="16"/>'
    g += f'<rect x="420" y="430" width="240" height="200" fill="{"#1a2440" if night else "#bfe2f2"}" stroke="{OL}" stroke-width="10"/>'
    g += f'<path d="M540,430 V630 M420,530 H660" stroke="{OL}" stroke-width="8"/>'
    g += floor("#4a3424", 1420)
    for (x, y, w, h) in [(120, 1240, 220, 180), (780, 1280, 200, 140), (840, 1160, 140, 120)]:
        g += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#b08a5a" stroke="{OL}" stroke-width="7"/><path d="M{x},{y+30} H{x+w}" stroke="{OL}" stroke-width="5"/>'
    g += f'<ellipse cx="540" cy="380" rx="300" ry="80" fill="#fff6c8" opacity="0.08"/>'
    return g


def airport():
    g = sky("#9ccaf0", "#e8f4fa", 0, 1100)
    g += f'<rect x="0" y="300" width="{W}" height="800" fill="#bfe2f2" opacity="0.6"/>'
    for x in range(0, W, 180):
        g += f'<path d="M{x},300 V1100" stroke="#6a7a8a" stroke-width="10"/>'
    g += plane(780, 640, 1.2)
    g += floor("#c8c0b4", 1100)
    g += f'<rect x="60" y="180" width="520" height="120" rx="12" fill="#1a1e2e" stroke="{OL}" stroke-width="8"/>'
    g += f'<text x="320" y="262" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="62" fill="#f2c94c">PARIS  ✈  09:00</text>'
    return g


def clothes_iron(x, y, s=1.0, rot=0, hot=True):
    g = f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
    g += f'<path d="M-150,60 Q-120,-60 60,-70 L150,-70 Q170,0 150,60 Z" fill="#6ab0d8" stroke="{OL}" stroke-width="8"/>'
    g += f'<path d="M-160,60 H160 L150,90 H-150 Z" fill="#c8ccd4" stroke="{OL}" stroke-width="7"/>'
    g += f'<path d="M-40,-70 Q20,-170 120,-140 L130,-70" fill="none" stroke="{OL}" stroke-width="30" stroke-linecap="round"/>'
    g += f'<path d="M-40,-70 Q20,-170 120,-140 L130,-70" fill="none" stroke="#2a2e3a" stroke-width="18" stroke-linecap="round"/>'
    if hot:
        for k in range(3):
            g += f'<path d="M{-80+k*70},110 q-18,30 0,60 q18,30 0,60" fill="none" stroke="#ff8a3a" stroke-width="8" stroke-linecap="round" opacity="0.8"/>'
    return g + '</g>'


def snow_shovel(x, y, s=1.0, rot=-20):
    g = f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
    g += f'<rect x="-14" y="-320" width="28" height="360" rx="10" fill="#a8743a" stroke="{OL}" stroke-width="7"/>'
    g += f'<rect x="-60" y="-370" width="120" height="50" rx="20" fill="none" stroke="{OL}" stroke-width="22"/>'
    g += f'<rect x="-60" y="-370" width="120" height="50" rx="20" fill="none" stroke="#2a2a34" stroke-width="12"/>'
    g += f'<path d="M-130,30 H130 L110,230 Q0,260 -110,230 Z" fill="#c83a3a" stroke="{OL}" stroke-width="8"/>'
    g += f'<path d="M-90,80 L-80,200 M0,80 V215 M90,80 L80,200" stroke="#00000030" stroke-width="10"/>'
    return g + '</g>'


def hot_knob(x, y, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += f'<rect x="-120" y="-260" width="240" height="520" fill="#8a5a3a" stroke="{OL}" stroke-width="8"/>'
    g += f'<circle cx="0" cy="0" r="150" fill="#ff6a2a" opacity="0.35"/>'
    g += f'<circle cx="0" cy="0" r="80" fill="#ff8a3a" stroke="{OL}" stroke-width="8"/>'
    g += f'<circle cx="-20" cy="-20" r="24" fill="#ffe08a"/>'
    for k in range(3):
        g += f'<path d="M{-60+k*60},-120 q-15,-30 0,-60 q15,-30 0,-60" fill="none" stroke="#f8f4ec" stroke-width="8" stroke-linecap="round" opacity="0.7"/>'
    return g + '</g>'


def icy_stairs():
    g = interior(True, "#6a4a5a")
    for k in range(7):
        y = 700 + k * 120
        x0 = 200 + k * 40
        g += f'<rect x="{x0}" y="{y}" width="{900-x0}" height="120" fill="#a8743a" stroke="{OL}" stroke-width="7"/>'
        g += f'<rect x="{x0}" y="{y}" width="{900-x0}" height="30" fill="#bfe8ff" opacity="0.85"/>'
        g += f'<path d="M{x0+40},{y+30} l10,30 l10,-30 M{x0+200},{y+30} l8,40 l8,-40" fill="#bfe8ff" stroke="#8ac8e8" stroke-width="3"/>'
    g += f'<path d="M180,700 V1560" stroke="{OL}" stroke-width="16"/>'
    return g


def head_count(n, total, c="#f2c94c"):
    g = f'<rect width="{W}" height="{H}" fill="#1a2440"/>'
    for k in range(total):
        x, y = 160 + (k % 4) * 250, 520 + (k // 4) * 330
        col = c if k < n else "#3a4460"
        g += f'<circle cx="{x}" cy="{y}" r="70" fill="{col}" stroke="{OL}" stroke-width="8"/><path d="M{x-90},{y+190} Q{x},{y+40} {x+90},{y+190} Z" fill="{col}" stroke="{OL}" stroke-width="8"/>'
    return g


# ---------------- Marte ----------------
def mars_surface(dome=False, sky_top="#c88a5a", sky_bot="#f0c08a"):
    g = sky(sky_top, sky_bot, 0, 1200)
    g += f'<circle cx="820" cy="300" r="46" fill="#f8f0dc" opacity="0.85"/>'
    g += f'<path d="M0,1000 Q200,880 420,960 T820,920 T1080,960 V1200 H0 Z" fill="#a85a34" opacity="0.8"/>'
    g += f'<rect x="0" y="1150" width="{W}" height="{H-1150}" fill="#b8643a"/>'
    rnd = random.Random(7)
    for _ in range(26):
        x, y, r = rnd.randint(0, W), rnd.randint(1200, H - 60), rnd.randint(10, 46)
        g += f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*0.5:.0f}" fill="#8a4426" stroke="{OL}" stroke-width="4"/>'
    g += f'<ellipse cx="300" cy="1600" rx="200" ry="50" fill="#9a4c2c" stroke="{OL}" stroke-width="5"/>'
    if dome:
        g += f'<path d="M560,1180 A260,200 0 0 1 1080,1180 Z" fill="#bfe8ff" opacity="0.45" stroke="{OL}" stroke-width="8"/>'
        g += f'<rect x="700" y="1090" width="90" height="90" fill="#e8e4dc" stroke="{OL}" stroke-width="6"/>'
    return g


def mars_planet(x, y, r=200):
    g = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#c8643a" stroke="{OL}" stroke-width="8"/>'
    for (dx, dy, rr) in [(-0.3, -0.2, 0.18), (0.25, 0.1, 0.12), (-0.05, 0.4, 0.1), (0.35, -0.35, 0.08)]:
        g += f'<circle cx="{x+dx*r:.0f}" cy="{y+dy*r:.0f}" r="{rr*r:.0f}" fill="#9a4426" opacity="0.8"/>'
    g += f'<path d="M{x-r*0.9:.0f},{y+r*0.1:.0f} Q{x},{y+r*0.3:.0f} {x+r*0.9:.0f},{y:.0f}" stroke="#8a3a20" stroke-width="{r*0.06:.0f}" fill="none" opacity="0.6"/>'
    g += f'<ellipse cx="{x}" cy="{y-r*0.9:.0f}" rx="{r*0.3:.0f}" ry="{r*0.08:.0f}" fill="#f8f4ec"/>'
    return g


def radiation(x, y, s=1.0, c="#f2c94c"):
    g = f'<g transform="translate({x},{y}) scale({s})"><circle r="130" fill="{c}" stroke="{OL}" stroke-width="8"/>'
    for k in range(3):
        a = math.radians(-90 + k * 120)
        a1, a2 = a - 0.5, a + 0.5
        g += (f'<path d="M{30*math.cos(a1):.0f},{30*math.sin(a1):.0f} L{110*math.cos(a1):.0f},{110*math.sin(a1):.0f} '
              f'A110,110 0 0 1 {110*math.cos(a2):.0f},{110*math.sin(a2):.0f} L{30*math.cos(a2):.0f},{30*math.sin(a2):.0f} Z" fill="#1a1a1e"/>')
    g += f'<circle r="22" fill="#1a1a1e"/>'
    return g + '</g>'


def signal_card(mins="22", sub="MINUTOS"):
    g = space(120, 4)
    g += _earth(200, 1250, 130)
    g += mars_planet(880, 520, 110)
    g += f'<path d="M290,1160 Q540,700 790,600" fill="none" stroke="#6ad0ff" stroke-width="10" stroke-dasharray="30 24"/>'
    g += f'<text x="540" y="1010" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="220" fill="#f2c94c" stroke="{OL}" stroke-width="14" paint-order="stroke">{mins}</text>'
    g += f'<text x="540" y="1110" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="80" fill="#f8f4ec" stroke="{OL}" stroke-width="10" paint-order="stroke">{sub}</text>'
    return g


def capsule_cabin():
    g = f'<rect width="{W}" height="{H}" fill="#2a3040"/>'
    g += f'<path d="M80,300 Q540,120 1000,300 V1500 Q540,1650 80,1500 Z" fill="#d8dce4" stroke="{OL}" stroke-width="12"/>'
    for k in range(5):
        g += f'<rect x="{150+k*160}" y="420" width="120" height="80" rx="10" fill="#3a4a5a" stroke="{OL}" stroke-width="5"/><circle cx="{190+k*160}" cy="460" r="12" fill="{["#5aff9a","#ff6a5a","#f2c94c","#6ad0ff","#5aff9a"][k]}"/>'
    g += f'<circle cx="540" cy="760" r="150" fill="#05060f" stroke="{OL}" stroke-width="14"/>'
    g += f'<circle cx="590" cy="720" r="40" fill="#c8643a"/>'
    for x, y in [(480, 700), (520, 830), (600, 800), (460, 790)]:
        g += f'<circle cx="{x}" cy="{y}" r="4" fill="#fff"/>'
    g += floor("#8a8e98", 1450)
    return g


# ---------------- Solo Leveling ----------------
def system_window(title, lines=(), c="#6ad0ff"):
    g = f'<rect x="90" y="560" width="900" height="{200+90*len(lines)}" rx="18" fill="#0a1a30" opacity="0.92" stroke="{c}" stroke-width="10"/>'
    g += f'<rect x="90" y="560" width="900" height="110" rx="18" fill="{c}" opacity="0.25"/>'
    g += f'<text x="540" y="640" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="64" fill="#e8f8ff">{title}</text>'
    for k, ln in enumerate(lines):
        g += f'<text x="150" y="{760+k*90}" font-family="Poppins" font-weight="700" font-size="56" fill="#bfe8ff">{ln}</text>'
    return g


def rank_card(letter, sub="", c="#9a9a9e"):
    g = f'<rect width="{W}" height="{H}" fill="#0e1424"/>'
    g += f'<polygon points="540,420 820,620 820,1060 540,1260 260,1060 260,620" fill="{c}" stroke="{OL}" stroke-width="14"/>'
    g += f'<text x="540" y="990" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="400" fill="#f8f4ec" stroke="{OL}" stroke-width="16" paint-order="stroke">{letter}</text>'
    if sub:
        g += f'<text x="540" y="1420" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="90" fill="{c}" stroke="{OL}" stroke-width="12" paint-order="stroke">{sub}</text>'
    return g


def dungeon_hall(red=False, door=False):
    base = "#1a1424" if not red else "#2a0e14"
    g = f'<rect width="{W}" height="{H}" fill="{base}"/>'
    for k in range(6):
        x = 60 + k * 190
        g += f'<rect x="{x}" y="200" width="110" height="1300" fill="#3a3046" stroke="{OL}" stroke-width="7"/>'
        g += f'<path d="M{x+20},{300} V1450" stroke="#00000040" stroke-width="10"/>'
    for x in (180, 900):
        g += f'<path d="M{x},560 q-24,-50 0,-100 q24,50 0,100 Z" fill="#6ad0ff" stroke="{OL}" stroke-width="5"/>'
    if door:
        g += f'<path d="M340,1450 V760 Q540,560 740,760 V1450 Z" fill="#05060f" stroke="#6ad0ff" stroke-width="14"/>'
    g += floor("#2a2434", 1450)
    return g


def stone_giant(x, y, s=1.0, eyes="#e02a2a"):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += f'<path d="M-200,520 L-160,80 Q0,0 160,80 L200,520 Z" fill="#8a8478" stroke="{OL}" stroke-width="10"/>'
    g += f'<path d="M-240,140 L-320,460 L-250,480 L-180,200 M240,140 L320,460 L250,480 L180,200" fill="#8a8478" stroke="{OL}" stroke-width="10" stroke-linejoin="round"/>'
    g += f'<ellipse cx="0" cy="-60" rx="120" ry="140" fill="#9a9488" stroke="{OL}" stroke-width="10"/>'
    for sx in (-1, 1):
        g += f'<ellipse cx="{sx*45}" cy="-70" rx="26" ry="16" fill="{eyes}"/><ellipse cx="{sx*45}" cy="-70" rx="50" ry="34" fill="{eyes}" opacity="0.25"/>'
    g += f'<path d="M-50,10 Q0,50 50,10" fill="none" stroke="{OL}" stroke-width="8"/>'
    g += f'<path d="M-60,200 l40,60 M80,300 l-30,50 M-120,380 l50,30" stroke="#5a564c" stroke-width="6"/>'
    return g + '</g>'


def shadow_soldier(x, y, s=1.0, c="#7a4ad8"):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += f'<ellipse cx="0" cy="300" rx="120" ry="24" fill="{c}" opacity="0.5"/>'
    g += f'<path d="M-90,300 L-70,40 Q0,-10 70,40 L90,300 Z" fill="#14101e" stroke="{c}" stroke-width="8"/>'
    g += f'<ellipse cx="0" cy="-50" rx="64" ry="74" fill="#14101e" stroke="{c}" stroke-width="8"/>'
    g += f'<path d="M-30,-60 h20 M10,-60 h20" stroke="#bfa8ff" stroke-width="12" stroke-linecap="round"/>'
    for k in range(5):
        g += f'<path d="M{-80+k*40},300 q10,-60 -6,-120" stroke="{c}" stroke-width="6" fill="none" opacity="0.6"/>'
    return g + '</g>'


def ant_king(x, y, s=1.0, servant=False):
    body = "#3a2a4a" if not servant else "#14101e"
    rim = "#6a4a8a" if not servant else "#7a4ad8"
    g = f'<g transform="translate({x},{y}) scale({s})">'
    for sx in (-1, 1):
        for k in range(3):
            g += f'<path d="M{sx*60},{120+k*70} L{sx*210},{60+k*90} L{sx*240},{240+k*80}" fill="none" stroke="{OL}" stroke-width="20" stroke-linecap="round"/>'
            g += f'<path d="M{sx*60},{120+k*70} L{sx*210},{60+k*90} L{sx*240},{240+k*80}" fill="none" stroke="{rim}" stroke-width="10" stroke-linecap="round"/>'
    g += f'<ellipse cx="0" cy="360" rx="120" ry="150" fill="{body}" stroke="{OL}" stroke-width="9"/>'
    g += f'<ellipse cx="0" cy="140" rx="90" ry="110" fill="{body}" stroke="{OL}" stroke-width="9"/>'
    g += f'<ellipse cx="0" cy="-60" rx="110" ry="100" fill="{body}" stroke="{OL}" stroke-width="9"/>'
    for sx in (-1, 1):
        g += f'<path d="M{sx*40},-150 Q{sx*120},-300 {sx*200},-280" fill="none" stroke="{OL}" stroke-width="10"/>'
        g += f'<ellipse cx="{sx*48}" cy="-70" rx="28" ry="20" fill="{"#e02a2a" if not servant else "#bfa8ff"}"/>'
        g += f'<path d="M{sx*30},10 L{sx*70},70 L{sx*20},50 Z" fill="#e8d8b8" stroke="{OL}" stroke-width="5"/>'
    return g + '</g>'


def shadow_army(n=9, c="#7a4ad8"):
    g = f'<rect width="{W}" height="{H}" fill="#0a0814"/>'
    g += f'<ellipse cx="540" cy="1500" rx="700" ry="140" fill="{c}" opacity="0.3"/>'
    rnd = random.Random(3)
    for k in range(n):
        x = 100 + (k % 5) * 220 + rnd.randint(-30, 30)
        y = 1000 + (k // 5) * 220
        g += shadow_soldier(x, y, 0.7 + (k // 5) * 0.2, c)
    return g
