"""Cenários: Gremlins (bichinho peludo, criaturas, casulos, loja escondida, cidade nevando, cinema, loja com fonte),
Jujutsu Kaisen (dedo amaldiçoado, maldição, caixa-prisão, Shibuya destruída), Por que a ceia dá sono? (mesa da ceia,
peru, panetone, rabanada, cérebro, estômago). Desenhos ORIGINAIS nossos (nada copiado do design oficial)."""
import math, random
from bg25 import *


# ---------------- Gremlins ----------------
def mogwai(x, y, s=1.0, mood="happy", wet=False):
    """bichinho peludo original: lilás com barriga creme, orelhas redondas pequenas, olhos grandes"""
    body, belly = "#b89ad8", "#f6e8cc"
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += f'<ellipse cx="0" cy="150" rx="120" ry="22" fill="#000" opacity="0.18"/>'
    for sx in (-1, 1):  # orelhas
        g += (f'<circle cx="{sx*92}" cy="-92" r="44" fill="{body}" stroke="{OL}" stroke-width="7"/>'
              f'<circle cx="{sx*92}" cy="-92" r="22" fill="#f0a8c0"/>')
    g += f'<ellipse cx="0" cy="30" rx="128" ry="128" fill="{body}" stroke="{OL}" stroke-width="8"/>'
    for k in range(9):  # tufos
        a = math.radians(200 + k * 17)
        g += f'<path d="M{118*math.cos(a):.0f},{30+118*math.sin(a):.0f} l{16*math.cos(a):.0f},{16*math.sin(a):.0f}" stroke="{OL}" stroke-width="5"/>'
    g += f'<ellipse cx="0" cy="70" rx="80" ry="70" fill="{belly}" stroke="{OL}" stroke-width="5"/>'
    for sx in (-1, 1):
        if mood == "sad":
            g += f'<ellipse cx="{sx*44}" cy="0" rx="30" ry="34" fill="#fff" stroke="{OL}" stroke-width="5"/><circle cx="{sx*44}" cy="10" r="16" fill="#2a1a2e"/>'
            g += f'<path d="M{sx*20},{-40} L{sx*66},{-30}" stroke="{OL}" stroke-width="6"/>'
        else:
            g += f'<ellipse cx="{sx*44}" cy="0" rx="32" ry="38" fill="#fff" stroke="{OL}" stroke-width="5"/><circle cx="{sx*44}" cy="4" r="20" fill="#2a1a2e"/><circle cx="{sx*44+8}" cy="-6" r="7" fill="#fff"/>'
        g += f'<ellipse cx="{sx*110}" cy="110" rx="26" ry="20" fill="{body}" stroke="{OL}" stroke-width="5"/>'
    g += f'<ellipse cx="0" cy="38" rx="12" ry="8" fill="#e86a8a"/>'
    if mood == "sad":
        g += f'<path d="M-20,74 Q0,58 20,74" fill="none" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>'
    else:
        g += f'<path d="M-24,58 Q0,84 24,58" fill="none" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>'
    if wet:
        for (dx, dy) in [(-150, -40), (150, -10), (-120, 120), (140, 140), (0, -150)]:
            g += f'<path d="M{dx},{dy-24} Q{dx+16},{dy} {dx},{dy+12} Q{dx-16},{dy} {dx},{dy-24} Z" fill="#6ac0f0" stroke="{OL}" stroke-width="4"/>'
    return g + '</g>'


def creature(x, y, s=1.0, leader=False, grin=True, flip=False):
    """criatura original: roxo-avermelhada, chifrinhos, olhos amarelos, dentes; líder com crista laranja"""
    body = "#8a3a7a" if not leader else "#6a2a8a"
    g = f'<g transform="translate({x},{y}) scale({-s if flip else s},{s})">'
    g += f'<ellipse cx="0" cy="200" rx="120" ry="22" fill="#000" opacity="0.2"/>'
    g += (f'<path d="M-70,190 L-60,100 M70,190 L60,100" stroke="{OL}" stroke-width="30" stroke-linecap="round"/>'
          f'<path d="M-70,190 L-60,100 M70,190 L60,100" stroke="{body}" stroke-width="20" stroke-linecap="round"/>')
    g += f'<ellipse cx="0" cy="70" rx="100" ry="90" fill="{body}" stroke="{OL}" stroke-width="8"/>'
    g += f'<path d="M-90,60 Q-170,20 -160,-30 M90,60 Q170,20 160,-30" stroke="{OL}" stroke-width="26" stroke-linecap="round" fill="none"/>'
    g += f'<path d="M-90,60 Q-170,20 -160,-30 M90,60 Q170,20 160,-30" stroke="{body}" stroke-width="16" stroke-linecap="round" fill="none"/>'
    g += f'<ellipse cx="0" cy="-60" rx="110" ry="88" fill="{body}" stroke="{OL}" stroke-width="8"/>'
    for sx in (-1, 1):
        g += f'<path d="M{sx*60},-130 L{sx*84},-200 L{sx*96},-120 Z" fill="#e8d8b8" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
        g += f'<ellipse cx="{sx*40}" cy="-70" rx="28" ry="22" fill="#ffd83a" stroke="{OL}" stroke-width="5"/><ellipse cx="{sx*40}" cy="-70" rx="6" ry="18" fill="#1a0e14"/>'
        g += f'<path d="M{sx*14},-104 L{sx*70},-92" stroke="{OL}" stroke-width="8" stroke-linecap="round"/>'
    if grin:
        g += f'<path d="M-64,-20 Q0,40 64,-20 Z" fill="#2a0e1a" stroke="{OL}" stroke-width="6"/>'
        for k in range(6):
            X = -50 + k * 20
            g += f'<path d="M{X},-16 l8,16 l8,-16 Z" fill="#fff"/>'
    else:
        g += f'<path d="M-40,-10 H40" stroke="{OL}" stroke-width="7" stroke-linecap="round"/>'
    if leader:
        for k in range(6):
            X = -50 + k * 20
            g += f'<path d="M{X},-140 L{X+10},{-220 - 20*(k in (2, 3))} L{X+20},-140 Z" fill="#f08a2a" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
    return g + '</g>'


def cocoon(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="130" rx="110" ry="20" fill="#000" opacity="0.2"/>'
            f'<path d="M0,-150 C110,-140 120,60 70,120 Q0,150 -70,120 C-120,60 -110,-140 0,-150 Z" fill="#9aa86a" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M-60,-60 Q0,-30 60,-70 M-80,20 Q0,50 80,10 M-60,90 Q0,110 60,90" fill="none" stroke="#6a7a3a" stroke-width="7"/>'
            f'<ellipse cx="-30" cy="-90" rx="16" ry="26" fill="#fff" opacity="0.35"/></g>')


def hidden_shop(lit=True):
    out = f'<rect width="{W}" height="{H}" fill="#2a1a18"/>'
    for r in range(5):
        y = 360 + r * 230
        out += f'<rect x="40" y="{y}" width="1000" height="22" fill="#6a3a22" stroke="{OL}" stroke-width="5"/>'
        rr = random.Random(r)
        for k in range(8):
            X = 80 + k * 120 + rr.randint(-10, 10)
            c = rr.choice(["#3a7a6a", "#a8483a", "#c8a03a", "#5a4a8a", "#8a6a4a"])
            h = rr.randint(70, 140)
            out += f'<rect x="{X}" y="{y-h}" width="70" height="{h}" rx="12" fill="{c}" stroke="{OL}" stroke-width="5" opacity="0.9"/>'
    for X in (200, 540, 880):
        out += (f'<line x1="{X}" y1="0" x2="{X}" y2="140" stroke="{OL}" stroke-width="5"/>'
                f'<ellipse cx="{X}" cy="200" rx="70" ry="80" fill="#e5383b" stroke="{OL}" stroke-width="6"/>'
                f'<rect x="{X-30}" y="110" width="60" height="20" fill="#c8a03a" stroke="{OL}" stroke-width="4"/>')
        if lit:
            out += f'<circle cx="{X}" cy="200" r="150" fill="#ffb84a" opacity="0.18"/>'
    out += f'<rect x="0" y="1450" width="{W}" height="{H-1450}" fill="#3a2418"/>'
    out += f'<rect x="80" y="1250" width="920" height="220" fill="#6a3a22" stroke="{OL}" stroke-width="7"/>'
    return out


def snow_town(night=True, lights=True):
    top, bot = ("#1a1e3a", "#4a4a7a") if night else ("#a8c8e8", "#e8f0f8")
    out = sky(top, bot) + buildings(1450, night, 0.7, 11, snow=True) + ground("#f4f4fa", 1450)
    if lights:
        for k in range(14):
            X = k * 80 + 20
            Y = 1060 + 30 * math.sin(k)
            c = ["#e5383b", "#5ad07a", "#f2c94c", "#6ad0ff"][k % 4]
            out += f'<circle cx="{X}" cy="{Y:.0f}" r="14" fill="{c}" stroke="{OL}" stroke-width="3"/><circle cx="{X}" cy="{Y:.0f}" r="30" fill="{c}" opacity="0.25"/>'
        out += f'<path d="M0,1040 Q270,1110 540,1060 T1080,1060" fill="none" stroke="{OL}" stroke-width="4"/>'
    r = random.Random(4)
    for _ in range(50):
        out += f'<circle cx="{r.randint(0, W)}" cy="{r.randint(0, 1400)}" r="{r.randint(4, 9)}" fill="#fff" opacity="0.8"/>'
    return out


def cinema_hall(boom=False):
    out = f'<rect width="{W}" height="{H}" fill="#1a0e18"/>'
    out += f'<rect x="90" y="220" width="900" height="520" fill="#e8f0ff" stroke="{OL}" stroke-width="10"/>'
    out += f'<rect x="90" y="220" width="900" height="520" fill="#8ac8f0" opacity="0.35"/>'
    out += f'<path d="M40,200 Q60,700 90,760 L90,200 Z M1040,200 Q1020,700 990,760 L990,200 Z" fill="#a8243a" stroke="{OL}" stroke-width="6"/>'
    out += f'<path d="M540,740 L60,1900 L1020,1900 Z" fill="#e8f0ff" opacity="0.07"/>'
    for r_ in range(5):
        y = 1000 + r_ * 200
        for k in range(7):
            X = 40 + k * 150
            out += f'<rect x="{X}" y="{y}" width="130" height="150" rx="24" fill="#6a1e2e" stroke="{OL}" stroke-width="5"/>'
    if boom:
        out += explosion(540, 900, 2.2)
    return out


def store_fountain(sun_in=False):
    out = f'<rect width="{W}" height="{H}" fill="#3a2e3a"/>'
    out += f'<rect x="140" y="160" width="800" height="560" fill="{"#fff2a0" if sun_in else "#1a1e3a"}" stroke="{OL}" stroke-width="10"/>'
    if not sun_in:
        for k in range(10):
            out += f'<rect x="150" y="{170 + k*55}" width="780" height="46" fill="#8a7a6a" stroke="{OL}" stroke-width="3"/>'
    else:
        out += f'<path d="M140,720 L940,720 L1080,1900 L0,1900 Z" fill="#fff2a0" opacity="0.35"/>'
        out += sun(540, 420, 140, "#fff6c0")
    out += f'<rect y="1450" width="{W}" height="{H-1450}" fill="#c8b8a8"/>'
    out += (f'<ellipse cx="540" cy="1500" rx="360" ry="80" fill="#6ac0f0" stroke="{OL}" stroke-width="8"/>'
            f'<rect x="510" y="1220" width="60" height="280" fill="#d8d0c4" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M540,1220 Q420,1160 380,1460 M540,1220 Q660,1160 700,1460" fill="none" stroke="#8ad8ff" stroke-width="12"/>')
    for X in (120, 960):
        out += f'<rect x="{X-70}" y="900" width="140" height="550" fill="#e8d8c8" stroke="{OL}" stroke-width="6"/><circle cx="{X}" cy="840" r="60" fill="#f2c94c" stroke="{OL}" stroke-width="6"/>'
    return out


def pool_hall():
    out = f'<rect width="{W}" height="{H}" fill="#d8e8f0"/>'
    for k in range(7):
        out += f'<rect x="{k*160}" y="200" width="150" height="400" fill="#bcd8e8" stroke="{OL}" stroke-width="4"/>'
    out += f'<rect y="900" width="{W}" height="{H-900}" fill="#3a9ad8" stroke="{OL}" stroke-width="8"/>'
    for k in range(6):
        y = 980 + k * 150
        out += f'<path d="M0,{y} Q135,{y-26} 270,{y} T540,{y} T810,{y} T1080,{y}" fill="none" stroke="#bfe8ff" stroke-width="8" opacity="0.7"/>'
    for X in (180, 540, 900):
        out += f'<path d="M{X},900 V1900" stroke="#f8f4ec" stroke-width="10" stroke-dasharray="40 30" opacity="0.7"/>'
    return out


def rules_card(k=3):
    """três regras: sol, gota, relógio 12h, cada um com X"""
    out = f'<rect width="{W}" height="{H}" fill="#1e1a2a"/>'
    items = [(360, "sol"), (820, "agua"), (1280, "meia")]
    for i, (y, kind) in enumerate(items[:k]):
        out += f'<circle cx="360" cy="{y}" r="170" fill="#f8f4ec" stroke="{OL}" stroke-width="10"/>'
        if kind == "sol":
            out += sun(360, y, 80, "#f2c94c")
            txt = "LUZ"
        elif kind == "agua":
            out += f'<path d="M360,{y-110} Q450,{y+10} 360,{y+90} Q270,{y+10} 360,{y-110} Z" fill="#6ac0f0" stroke="{OL}" stroke-width="8"/>'
            txt = "ÁGUA"
        else:
            out += clock(360, y, 120, 12, 0)
            txt = "COMIDA"
        out += f'<path d="M230,{y-130} L490,{y+130} M490,{y-130} L230,{y+130}" stroke="#e5383b" stroke-width="30" stroke-linecap="round"/>'
        out += f'<text x="580" y="{y+40}" font-family="Poppins" font-weight="800" font-size="100" fill="#f8f4ec" stroke="{OL}" stroke-width="10" paint-order="stroke">{txt}</text>'
    return out


def water_glass(x, y, s=1.0, tip=0):
    g = f'<g transform="translate({x},{y}) rotate({tip}) scale({s})">'
    g += f'<path d="M-70,-110 L-56,110 L56,110 L70,-110 Z" fill="#e8f4ff" opacity="0.7" stroke="{OL}" stroke-width="7"/>'
    g += f'<path d="M-64,-40 L-56,110 L56,110 L64,-40 Z" fill="#6ac0f0" opacity="0.85"/>'
    return g + '</g>'


def drumstick(x, y, s=1.0, rot=-20):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<rect x="40" y="-14" width="110" height="28" rx="14" fill="#f4ecd8" stroke="{OL}" stroke-width="6"/>'
            f'<circle cx="160" cy="-16" r="20" fill="#f4ecd8" stroke="{OL}" stroke-width="6"/><circle cx="160" cy="16" r="20" fill="#f4ecd8" stroke="{OL}" stroke-width="6"/>'
            f'<ellipse cx="-30" cy="0" rx="100" ry="76" fill="#c8782a" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M-90,-20 q20,-20 40,0 M-40,30 q20,-20 40,0" fill="none" stroke="#e8a04a" stroke-width="7"/></g>')


# ---------------- Jujutsu Kaisen ----------------
def cursed_finger(x, y, s=1.0, rot=-20, glow=True):
    g = f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
    if glow:
        g += f'<ellipse cx="0" cy="0" rx="230" ry="110" fill="#e02a3a" opacity="0.25"/>'
    g += (f'<path d="M-170,-34 Q-190,0 -170,34 L120,40 Q180,30 190,0 Q180,-30 120,-40 Z" fill="#7a4a4a" stroke="{OL}" stroke-width="8" stroke-linejoin="round"/>'
          f'<path d="M-60,-36 Q-50,0 -60,36 M40,-38 Q50,0 40,38" fill="none" stroke="#4a2a2a" stroke-width="6"/>'
          f'<path d="M150,-26 Q190,-10 186,8 Q170,26 140,22 Z" fill="#1a0e14" stroke="{OL}" stroke-width="5"/>'
          f'<path d="M-170,-30 L-200,-50 M-170,30 L-205,46" stroke="#e8d8c8" stroke-width="8"/>')
    return g + '</g>'


def curse_blob(x, y, s=1.0, c="#4a2a5a", eyes=3):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += f'<path d="M-200,180 Q-240,-40 -120,-160 Q0,-240 120,-160 Q240,-40 200,180 Q150,120 100,190 Q50,120 0,190 Q-50,120 -100,190 Q-150,120 -200,180 Z" fill="{c}" stroke="{OL}" stroke-width="9"/>'
    pos = [(-70, -60), (60, -80), (0, 10), (-110, 40), (110, 30)][:eyes]
    for (ex, ey) in pos:
        g += f'<circle cx="{ex}" cy="{ey}" r="30" fill="#ffe84a" stroke="{OL}" stroke-width="6"/><circle cx="{ex}" cy="{ey}" r="12" fill="#1a0e14"/>'
    g += f'<path d="M-80,100 Q0,60 80,100 Q0,150 -80,100 Z" fill="#1a0e14"/>'
    for k in range(5):
        g += f'<path d="M{-60+k*30},90 l10,20 l10,-20 Z" fill="#f8f4ec"/>'
    return g + '</g>'


def prison_cube(x, y, s=1.0, shut=True):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += f'<ellipse cx="0" cy="240" rx="260" ry="40" fill="#000" opacity="0.3"/>'
    g += (f'<path d="M-200,-120 L0,-220 L200,-120 L0,-20 Z" fill="#4a3a5a" stroke="{OL}" stroke-width="9" stroke-linejoin="round"/>'
          f'<path d="M-200,-120 L0,-20 L0,240 L-200,140 Z" fill="#2e2440" stroke="{OL}" stroke-width="9" stroke-linejoin="round"/>'
          f'<path d="M200,-120 L0,-20 L0,240 L200,140 Z" fill="#3a2e50" stroke="{OL}" stroke-width="9" stroke-linejoin="round"/>')
    for (a, b) in [((-180, -90), (-20, 200)), ((180, -90), (20, 200)), ((-160, 100), (-20, -10))]:
        g += f'<path d="M{a[0]},{a[1]} L{b[0]},{b[1]}" stroke="#c8a03a" stroke-width="12" stroke-dasharray="26 12"/>'
    for (rx_, ry_) in [(-100, 60), (100, 60), (0, -120)]:
        g += f'<text x="{rx_}" y="{ry_+20}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="70" fill="#e02a3a" opacity="0.9">卍</text>' if False else \
             f'<circle cx="{rx_}" cy="{ry_}" r="30" fill="none" stroke="#e02a3a" stroke-width="7"/><path d="M{rx_-20},{ry_} H{rx_+20} M{rx_},{ry_-20} V{ry_+20}" stroke="#e02a3a" stroke-width="6"/>'
    if not shut:
        g += f'<circle cx="0" cy="-20" r="250" fill="#a8c8ff" opacity="0.25"/>'
    return g + '</g>'


def domain_bg(c1="#1a0a2a", c2="#5a1a4a"):
    out = sky(c1, c2)
    for k in range(18):
        a = math.radians(k * 20)
        out += f'<path d="M540,860 L{540+1400*math.cos(a):.0f},{860+1400*math.sin(a):.0f}" stroke="#e02a3a" stroke-width="6" opacity="0.35"/>'
    out += f'<circle cx="540" cy="860" r="300" fill="none" stroke="#e02a3a" stroke-width="10" opacity="0.6"/>'
    return out


def ruined_city(fire=True):
    out = sky("#2a0e14", "#8a2a1a") + buildings(1450, True, 0.15, 21)
    r = random.Random(9)
    for k in range(6):
        X = 60 + k * 190
        h = r.randint(300, 700)
        out += f'<path d="M{X},1450 L{X},{1450-h} L{X+60},{1450-h+60} L{X+110},{1450-h-30} L{X+150},1450 Z" fill="#3a2a2e" stroke="{OL}" stroke-width="6"/>'
        out += f'<path d="M{X+30},{1450-h+120} l30,60 l-20,40" fill="none" stroke="#1a0e10" stroke-width="5"/>'
    out += ground("#3a2a24", 1450)
    if fire:
        for X in (180, 540, 900):
            out += flames(X, 1440, 1.3)
        out += smoke(300, 600, 1.6) + smoke(800, 500, 1.4)
    return out


def infinity_aura(x, y, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    for k, op in enumerate((0.12, 0.18, 0.28)):
        g += f'<circle cx="0" cy="0" r="{340 - k*80}" fill="#8ab8ff" opacity="{op}"/>'
    g += f'<circle cx="0" cy="0" r="340" fill="none" stroke="#c8e0ff" stroke-width="6" stroke-dasharray="20 14"/>'
    return g + '</g>'


# ---------------- Ceia de Natal ----------------
def ceia_room(tree_=True):
    out = f'<rect width="{W}" height="{H}" fill="#3a2430"/>'
    out += f'<rect x="0" y="0" width="{W}" height="900" fill="#4a2e3a"/>'
    for k in range(9):
        out += f'<rect x="{k*130}" y="0" width="12" height="900" fill="#3a2430"/>'
    if tree_:
        out += f'<path d="M880,200 L1040,620 L720,620 Z M880,380 L1070,820 L690,820 Z" fill="#2e7a4a" stroke="{OL}" stroke-width="7"/>'
        for (bx, by, c) in [(860, 480, "#e5383b"), (930, 560, "#f2c94c"), (800, 700, "#6ad0ff"), (960, 760, "#e5383b")]:
            out += f'<circle cx="{bx}" cy="{by}" r="18" fill="{c}" stroke="{OL}" stroke-width="4"/>'
        out += f'<path d="M880,150 l12,30 32,2 -25,20 9,31 -28,-18 -28,18 9,-31 -25,-20 32,-2 Z" fill="#f2c94c" stroke="{OL}" stroke-width="4"/>'
    out += f'<rect x="0" y="1150" width="{W}" height="80" fill="#e8dcc4" stroke="{OL}" stroke-width="7"/>'
    out += f'<path d="M0,1230 H{W} V1500 Q900,1440 540,1500 Q180,1440 0,1500 Z" fill="#b8243a" stroke="{OL}" stroke-width="7"/>'
    out += f'<rect x="0" y="1500" width="{W}" height="{H-1500}" fill="#2a1a1e"/>'
    return out


def turkey(x, y, s=1.0, steam=True, guilty=False):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += f'<ellipse cx="0" cy="110" rx="260" ry="50" fill="#f4f4f4" stroke="{OL}" stroke-width="7"/>'
    g += f'<ellipse cx="0" cy="30" rx="200" ry="120" fill="#c8702a" stroke="{OL}" stroke-width="8"/>'
    g += f'<path d="M-140,-10 Q-40,-80 100,-40" fill="none" stroke="#e8a04a" stroke-width="12" stroke-linecap="round"/>'
    for sx in (-1, 1):
        g += f'<ellipse cx="{sx*190}" cy="-30" rx="60" ry="40" fill="#c8702a" stroke="{OL}" stroke-width="7" transform="rotate({sx*30} {sx*190} -30)"/>'
        g += f'<rect x="{sx*230 - 14}" y="-110" width="28" height="60" rx="12" fill="#f4ecd8" stroke="{OL}" stroke-width="5" transform="rotate({sx*30} {sx*230} -80)"/>'
    if steam:
        for X in (-60, 0, 60):
            g += f'<path d="M{X},-110 q-20,-40 0,-80 q20,-40 0,-80" fill="none" stroke="#f8f4ec" stroke-width="8" opacity="0.6" stroke-linecap="round"/>'
    if guilty:
        g += f'<rect x="-150" y="-10" width="300" height="70" fill="#f8f4ec" stroke="{OL}" stroke-width="5" transform="rotate(-6)"/>'
        g += f'<text x="0" y="40" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="48" fill="#b8323a" transform="rotate(-6)">CULPADO?</text>'
    return g + '</g>'


def panettone(x, y, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += f'<path d="M-120,160 L-120,0 L120,0 L120,160 Z" fill="#f2c94c" stroke="{OL}" stroke-width="7"/>'
    g += f'<path d="M-120,0 Q-130,-150 0,-160 Q130,-150 120,0 Z" fill="#a8582a" stroke="{OL}" stroke-width="7"/>'
    for (dx, dy) in [(-50, -60), (30, -100), (60, -30), (-10, -20)]:
        g += f'<circle cx="{dx}" cy="{dy}" r="10" fill="#5a2a1a"/>'
    for k in range(5):
        g += f'<path d="M{-120 + k*60},0 V160" stroke="#c8a03a" stroke-width="5"/>'
    return g + '</g>'


def rabanada(x, y, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="50" rx="220" ry="40" fill="#f4f4f4" stroke="{OL}" stroke-width="6"/>'
    for k, (dx, rot) in enumerate([(-80, -12), (20, 6), (100, -4)]):
        g += f'<rect x="{dx-70}" y="-40" width="140" height="80" rx="20" fill="#d8903a" stroke="{OL}" stroke-width="6" transform="rotate({rot} {dx} 0)"/>'
        g += f'<path d="M{dx-50},-20 h40 M{dx},10 h40" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity="0.8"/>'
    return g + '</g>'


def wine_glass(x, y, s=1.0, c="#8a1e3a"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-70,-160 Q-80,-20 0,10 Q80,-20 70,-160 Z" fill="#e8f4ff" opacity="0.6" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M-72,-90 Q-70,-20 0,4 Q70,-20 72,-90 Z" fill="{c}"/>'
            f'<path d="M0,10 V140 M-60,150 H60" stroke="{OL}" stroke-width="10" stroke-linecap="round"/></g>')


def beer_mug(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-80" y="-120" width="160" height="240" rx="16" fill="#f2b83a" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M80,-60 Q150,-60 150,0 Q150,60 80,60" fill="none" stroke="{OL}" stroke-width="16"/>'
            f'<path d="M-90,-120 Q-60,-180 0,-150 Q60,-190 90,-120 Z" fill="#f8f4ec" stroke="{OL}" stroke-width="7"/></g>')


def sandwich(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-180,40 L0,-120 L180,40 Z" fill="#e8b860" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-170,40 L170,40 L170,70 L-170,70 Z" fill="#f2c94c" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-170,70 L170,70 L170,96 L-170,96 Z" fill="#e88a8a" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-180,96 L180,96 L170,140 L-170,140 Z" fill="#e8b860" stroke="{OL}" stroke-width="7"/></g>')


def cheese(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-160,80 L160,80 L160,-20 L-160,-110 Z" fill="#f2c94c" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<circle cx="-60" cy="10" r="20" fill="#d8a83a"/><circle cx="60" cy="40" r="14" fill="#d8a83a"/><circle cx="100" cy="-10" r="10" fill="#d8a83a"/></g>')


def steak(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-170,0 Q-160,-110 0,-100 Q170,-90 160,20 Q140,110 0,90 Q-170,90 -170,0 Z" fill="#a8443a" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M-100,-20 Q0,-60 100,-10 M-80,40 Q20,10 110,50" fill="none" stroke="#f0c8b8" stroke-width="10"/></g>')


def brain(x, y, s=1.0, door_open=False):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += f'<path d="M-200,40 Q-230,-120 -80,-170 Q0,-220 90,-170 Q230,-130 210,30 Q200,140 60,140 Q0,170 -70,140 Q-200,150 -200,40 Z" fill="#f2a8b8" stroke="{OL}" stroke-width="9"/>'
    g += f'<path d="M0,-190 Q-20,-40 10,130 M-150,-60 Q-90,-40 -110,20 M140,-70 Q80,-30 120,40 M-60,-150 Q-40,-100 -80,-60 M60,-150 Q40,-100 80,-60" fill="none" stroke="#c8788a" stroke-width="8" stroke-linecap="round"/>'
    g += f'<rect x="-50" y="140" width="100" height="120" rx="10" fill="#8a5a3a" stroke="{OL}" stroke-width="7"/>'
    if door_open:
        g += f'<path d="M-50,140 L-90,160 L-90,280 L-50,260 Z" fill="#a8744a" stroke="{OL}" stroke-width="6"/><rect x="-46" y="144" width="92" height="112" fill="#fff2a0"/>'
    else:
        g += f'<circle cx="30" cy="200" r="8" fill="#f2c94c"/>'
    return g + '</g>'


def molecule(x, y, s=1.0, c="#5ad07a", txt=""):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += f'<path d="M-50,0 L0,-40 L50,0" stroke="{OL}" stroke-width="8" fill="none"/>'
    for (dx, dy) in [(-50, 0), (0, -40), (50, 0)]:
        g += f'<circle cx="{dx}" cy="{dy}" r="32" fill="{c}" stroke="{OL}" stroke-width="6"/>'
    if txt:
        g += f'<text x="0" y="80" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="44" fill="#f8f4ec" stroke="{OL}" stroke-width="7" paint-order="stroke">{txt}</text>'
    return g + '</g>'


def stomach(x, y, s=1.0, full=False):
    k = 1.25 if full else 1.0
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += (f'<path d="M-60,-220 L-60,-120 Q{-200*k:.0f},-80 {-180*k:.0f},{60*k:.0f} Q{-140*k:.0f},{200*k:.0f} 20,{180*k:.0f} '
          f'Q{180*k:.0f},{150*k:.0f} {150*k:.0f},20 Q120,-60 40,-60 Q0,-60 0,-120 L0,-220 Z" fill="#f08a8a" stroke="{OL}" stroke-width="9" stroke-linejoin="round"/>')
    g += f'<path d="M{-100*k:.0f},0 Q-20,{60*k:.0f} {80*k:.0f},10" fill="none" stroke="#c85a6a" stroke-width="8"/>'
    if full:
        for sx in (-1, 1):
            g += f'<path d="M{sx*230},-40 l{sx*40},-20 M{sx*240},40 l{sx*50},0 M{sx*220},120 l{sx*40},20" stroke="{OL}" stroke-width="8" stroke-linecap="round"/>'
    return g + '</g>'


def key_icon(x, y, s=1.0, c="#f2c94c", rot=-30):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<circle cx="-110" cy="0" r="70" fill="none" stroke="{OL}" stroke-width="30"/><circle cx="-110" cy="0" r="70" fill="none" stroke="{c}" stroke-width="18"/>'
            f'<path d="M-40,0 H170 M120,0 V50 M160,0 V40" stroke="{OL}" stroke-width="32" stroke-linecap="round"/>'
            f'<path d="M-40,0 H170 M120,0 V50 M160,0 V40" stroke="{c}" stroke-width="20" stroke-linecap="round"/></g>')


def sofa(x, y, s=1.0, c="#5a6a9a"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-420" y="-200" width="840" height="220" rx="60" fill="{c}" stroke="{OL}" stroke-width="9"/>'
            f'<rect x="-460" y="-60" width="920" height="200" rx="50" fill="{c}" stroke="{OL}" stroke-width="9"/>'
            f'<rect x="-500" y="-140" width="120" height="280" rx="50" fill="{c}" stroke="{OL}" stroke-width="9"/>'
            f'<rect x="380" y="-140" width="120" height="280" rx="50" fill="{c}" stroke="{OL}" stroke-width="9"/>'
            f'<path d="M-400,140 v60 M400,140 v60" stroke="{OL}" stroke-width="20"/></g>')


def zzz(x, y, s=1.0, c="#f8f4ec"):
    return "".join(f'<text x="{x + k*60*s}" y="{y - k*70*s}" font-family="Poppins" font-weight="800" font-size="{int((90 + k*30)*s)}" fill="{c}" stroke="{OL}" stroke-width="8" paint-order="stroke">Z</text>' for k in range(3))


# desenhos novos (25/12/2026): substituem as versões acima, mesma assinatura
from comidas import cheese, sandwich, turkey, panettone, rabanada, wine_glass, beer_mug, steak, drumstick, water_glass
