"""Cenários: Clube da Luta (porão de luta, grupo de apoio, sabão, cartão, prédios caindo), E se fizesse 50 graus?
(cidade fervendo, gotas de suor, termômetro de bulbo úmido), Code Geass (sigilo do poder, desfile, império). Desenhos originais."""
import math, random
from bg24 import *


def soap(x, y, s=1.0, rot=-8, c="#f29ab8"):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-150" y="-80" width="300" height="160" rx="50" fill="{c}" stroke="{OL}" stroke-width="9"/>'
            f'<rect x="-110" y="-50" width="220" height="100" rx="34" fill="#ffffff" opacity="0.25"/>'
            f'<text x="0" y="18" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="54" fill="#8a2a4a">SABÃO</text>'
            f'<circle cx="170" cy="-90" r="26" fill="#ffffff" opacity="0.6" stroke="{OL}" stroke-width="4"/><circle cx="210" cy="-150" r="16" fill="#ffffff" opacity="0.6" stroke="{OL}" stroke-width="4"/></g>')


def credit_card(x, y, s=1.0, rot=-10, c="#3a6ac8", cut=False):
    g = (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-200" y="-125" width="400" height="250" rx="24" fill="{c}" stroke="{OL}" stroke-width="9"/>'
         f'<rect x="-150" y="-60" width="80" height="60" rx="10" fill="#e8c04a" stroke="{OL}" stroke-width="5"/>'
         f'<text x="-160" y="70" font-family="Poppins" font-weight="700" font-size="34" fill="#f8f4ec">0000 0000 0000</text>')
    if cut:
        g += f'<path d="M-230,110 L230,-110" stroke="#e5383b" stroke-width="26"/>'
    return g + '</g>'


def fight_basement(crowd=True):
    out = f'<rect width="{W}" height="{H}" fill="#1a1416"/>'
    for k in range(9):
        out += f'<rect x="{k*130-20}" y="0" width="120" height="1450" fill="#241a1c" opacity="0.7"/>'
    out += f'<rect x="0" y="1380" width="{W}" height="{H-1380}" fill="#2a2224"/>'
    out += f'<ellipse cx="540" cy="1480" rx="520" ry="120" fill="#3a2e28" opacity="0.8"/>'
    out += f'<line x1="540" y1="0" x2="540" y2="380" stroke="#0a0808" stroke-width="6"/>' + bulb(540, 450, 0.9, True)
    if crowd:
        r = random.Random(7)
        for i in range(11):
            x = 40 + i * 100 + r.randint(-20, 20); h = r.randint(260, 360)
            out += (f'<ellipse cx="{x}" cy="{1720-h}" rx="58" ry="62" fill="#0e0a0c"/>'
                    f'<path d="M{x-90},1920 Q{x-80},{1760-h} {x},{1770-h} Q{x+80},{1760-h} {x+90},1920 Z" fill="#0e0a0c"/>')
    return out


def support_group():
    out = f'<rect width="{W}" height="{H}" fill="#e8dcc4"/>' + f'<rect x="0" y="1300" width="{W}" height="{H-1300}" fill="#b89a74"/>'
    out += f'<rect x="300" y="250" width="480" height="200" rx="10" fill="#f8f4ec" stroke="{OL}" stroke-width="7"/>'
    out += '<text x="540" y="340" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="54" fill="#3a5a8a">GRUPO DE</text>'
    out += '<text x="540" y="410" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="54" fill="#3a5a8a">APOIO</text>'
    for i, x in enumerate((140, 940)):
        out += (f'<rect x="{x-70}" y="1180" width="140" height="30" fill="#6a4a3a" stroke="{OL}" stroke-width="5"/>'
                f'<rect x="{x-70}" y="1040" width="24" height="170" fill="#6a4a3a" stroke="{OL}" stroke-width="5"/>'
                f'<line x1="{x-60}" y1="1210" x2="{x-60}" y2="1330" stroke="{OL}" stroke-width="8"/><line x1="{x+60}" y1="1210" x2="{x+60}" y2="1330" stroke="{OL}" stroke-width="8"/>')
    out += f'<rect x="760" y="1080" width="120" height="150" rx="10" fill="#f8f4ec" stroke="{OL}" stroke-width="6"/><text x="820" y="1170" text-anchor="middle" font-family="Poppins" font-size="40" fill="#b8323a">☕</text>'
    return out


def falling_towers(fall=True):
    out = f'<rect width="{W}" height="{H}" fill="#120e1a"/>' + stars(40, 800, 5)
    for i, (x, h, rot) in enumerate([(160, 900, -9), (420, 1150, 7), (700, 1000, -6), (940, 850, 10)]):
        r = rot if fall else 0
        out += (f'<g transform="rotate({r} {x} 1500)"><rect x="{x-100}" y="{1500-h}" width="200" height="{h}" fill="#2a2e44" stroke="{OL}" stroke-width="7"/>'
                + "".join(f'<rect x="{x-70+c*50}" y="{1540-h+k*90}" width="30" height="46" fill="#f2c94c" opacity="0.7"/>' for k in range(int(h/90)-1) for c in range(3)) + '</g>')
        if fall:
            out += explosion(x, 1500 - h * 0.6, 0.7)
    out += f'<rect x="0" y="1500" width="{W}" height="{H-1500}" fill="#1e1a24"/>' + smoke(300, 1450, 1.4) + smoke(800, 1430, 1.2)
    return out


def geass_sigil(x, y, s=1.0, c="#e5383b", glow=True):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    if glow:
        g += f'<circle r="260" fill="{c}" opacity="0.18"/><circle r="180" fill="{c}" opacity="0.18"/>'
    g += (f'<path d="M0,-40 C-60,-120 -180,-120 -240,-40 C-170,-70 -90,-50 -40,0 C-90,40 -150,110 -120,170 C-80,100 -30,60 0,40 '
          f'C30,60 80,100 120,170 C150,110 90,40 40,0 C90,-50 170,-70 240,-40 C180,-120 60,-120 0,-40 Z" fill="{c}" stroke="{OL}" stroke-width="7"/>'
          f'<circle r="26" fill="#f8f4ec" stroke="{OL}" stroke-width="5"/></g>')
    return g


def eye_sigil(col="#7a3ac8"):
    out = f'<rect width="{W}" height="{H}" fill="#0c0812"/>'
    out += (f'<ellipse cx="540" cy="900" rx="420" ry="230" fill="#f8f4ec" stroke="{OL}" stroke-width="12"/>'
            f'<circle cx="540" cy="900" r="200" fill="{col}" stroke="{OL}" stroke-width="10"/>' + geass_sigil(540, 900, 0.62, "#e5383b", False))
    return out


def parade(crowd=True):
    out = sky("#7ab8e8", "#e8f0f6") + f'<rect x="0" y="1250" width="{W}" height="{H-1250}" fill="#9a9a9e"/>'
    out += buildings(1250, False, 0.3, 9)
    for k in range(6):
        x = 90 + k * 180
        out += f'<path d="M{x},300 L{x+80},300 L{x+80},560 L{x+40},520 L{x},560 Z" fill="{["#7a3ac8", "#f2c94c"][k % 2]}" stroke="{OL}" stroke-width="5"/>'
    out += f'<rect x="0" y="1420" width="{W}" height="70" fill="#b8323a"/>'
    if crowd:
        out += crowd_row(1820, 1.0, 8, 4)
    return out


def sweat(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0,-70 Q45,0 40,30 Q30,70 0,70 Q-30,70 -40,30 Q-45,0 0,-70 Z" fill="#8ad0f8" stroke="{OL}" stroke-width="6"/>'
            f'<ellipse cx="-12" cy="20" rx="10" ry="18" fill="#ffffff" opacity="0.7"/></g>')


def sweat_rain(n=12, seed=3):
    r = random.Random(seed)
    return "".join(sweat(r.randint(80, 1000), r.randint(300, 1300), r.uniform(0.5, 1.0)) for _ in range(n))


def heat_city(hot=1.0):
    top = "#f29a3a" if hot > 0.5 else "#8ac0e8"
    out = sky(top, "#ffe0a0") + sun(820, 380, 150, "#fff2a0") + buildings(1450, False, 0.2, 6) + ground("#c89a6a", 1450)
    for k in range(5):
        y = 1500 + k * 70
        out += f'<path d="M0,{y} Q135,{y-30} 270,{y} T540,{y} T810,{y} T1080,{y}" fill="none" stroke="#fff2c8" stroke-width="6" opacity="0.5"/>'
    return out


def wetbulb(x, y, s=1.0, k=0.8):
    return (thermometer(x - 110, y, s, k) + thermometer(x + 110, y, s, k * 0.8)
            + f'<g transform="translate({x+110},{y}) scale({s})"><ellipse cx="0" cy="-10" rx="62" ry="70" fill="#6ab8e8" opacity="0.85" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-20,50 Q-25,120 -10,160" stroke="#6ab8e8" stroke-width="14" fill="none"/></g>')
