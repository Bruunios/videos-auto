"""Cenários de Obsessão (originais)."""
import math, random
from bg11 import *
from chars import OL


def record_store(night=False):
    wc = "#e9d2b0" if not night else "#3a3448"
    out = wall(wc, 1400, stripe="#c8a880" if not night else None)
    # prateleiras de discos
    for row, y in enumerate((300, 640)):
        out += f'<rect x="40" y="{y}" width="1000" height="260" fill="#8a5a36" stroke="{OL}" stroke-width="6"/>'
        r = random.Random(row + 7)
        x = 60
        while x < 1000:
            w = r.randint(22, 34)
            c = r.choice(["#d9534f", "#3b6fc4", "#f2c94c", "#5aa078", "#7a5aa0", "#e0703a", "#2a2a34"])
            out += f'<rect x="{x}" y="{y+20}" width="{w}" height="220" fill="{c}" stroke="{OL}" stroke-width="3"/>'
            x += w + 2
    # vinil em destaque
    for i, cx in enumerate((240, 540, 840)):
        out += (f'<rect x="{cx-110}" y="980" width="220" height="220" fill="{["#f07a9a","#5ab8c8","#f2c94c"][i]}" stroke="{OL}" stroke-width="6"/>'
                f'<circle cx="{cx+30}" cy="1090" r="90" fill="#1a1a20" stroke="{OL}" stroke-width="5"/><circle cx="{cx+30}" cy="1090" r="26" fill="#f8f4ec"/>')
    out += floor("#8a6a4a" if not night else "#2e2a36", 1400)
    out += f'<rect x="300" y="160" width="480" height="90" rx="20" fill="#2a2a34" stroke="{OL}" stroke-width="6"/>'
    out += f'<text x="540" y="225" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="56" fill="#f2c94c">DISCOS</text>'
    return out


def bar_night():
    out = wall("#3a2a3a", 1400)
    for x in (180, 540, 900):
        out += f'<path d="M{x},0 V140" stroke="{OL}" stroke-width="5"/><path d="M{x-50},180 L{x-30},140 H{x+30} L{x+50},180 Z" fill="#f2c94c" stroke="{OL}" stroke-width="5"/>'
        out += f'<circle cx="{x}" cy="200" r="120" fill="#f2c94c" opacity="0.12"/>'
    out += (f'<rect x="250" y="360" width="580" height="170" rx="24" fill="none" stroke="#ff5aa8" stroke-width="12"/>'
            f'<text x="540" y="480" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="100" fill="#ff8ac8">QUIZ</text>')
    out += f'<rect x="0" y="1130" width="{W}" height="270" fill="#6a4030" stroke="{OL}" stroke-width="6"/>'
    out += f'<rect x="0" y="1110" width="{W}" height="40" fill="#8a5a3e" stroke="{OL}" stroke-width="6"/>'
    for x in (120, 420, 760):
        out += f'<rect x="{x}" y="1040" width="40" height="80" rx="8" fill="#5aa078" stroke="{OL}" stroke-width="4"/>'
    out += floor("#2a2028", 1400)
    return out


def car_inside(night=True):
    out = sky("#0b0e24", "#22264e") + stars(40, 800, 9) if night else sky("#9ad0f0", "#e8f4fb")
    out += skyline(0.7, 12, "#0b0e24", "#22264e", 1000) if night else ""
    out += f'<path d="M0,0 H{W} V260 Q540,180 0,260 Z" fill="#14121e"/>'
    out += f'<path d="M0,260 L60,1000 M{W},260 L{W-60},1000" stroke="#14121e" stroke-width="80"/>'
    out += f'<rect x="0" y="980" width="{W}" height="{H-980}" fill="#1e1a26" stroke="{OL}" stroke-width="6"/>'
    out += f'<path d="M0,980 Q540,900 {W},980 V1060 H0 Z" fill="#2a2632" stroke="{OL}" stroke-width="6"/>'
    # bancos
    for x in (90, 610):
        out += f'<rect x="{x}" y="1100" width="380" height="520" rx="60" fill="#3a3444" stroke="{OL}" stroke-width="6"/>'
    return out


def wish_twig(x, y, s=1.0, broken=False, glow=False):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    if glow:
        g += '<circle cx="0" cy="0" r="230" fill="#ffe9a8" opacity="0.25"/><circle cx="0" cy="0" r="150" fill="#fff6c8" opacity="0.35"/>'
    if broken:
        g += ('<g transform="rotate(-28) translate(-70,0)"><path d="M-150,0 H-10 L-2,-10 L6,8 L-6,14 H-150 Z" fill="#a87a4a" stroke="#2a1e1a" stroke-width="7"/>'
              '<path d="M-110,0 Q-120,-50 -90,-80" fill="none" stroke="#5a8a3a" stroke-width="8"/><ellipse cx="-88" cy="-84" rx="16" ry="10" fill="#7ab85a" stroke="#2a1e1a" stroke-width="4"/></g>'
              '<g transform="rotate(28) translate(70,0)"><path d="M150,0 H10 L2,-10 L-6,8 L6,14 H150 Z" fill="#a87a4a" stroke="#2a1e1a" stroke-width="7"/>'
              '<path d="M100,0 Q110,-50 80,-80" fill="none" stroke="#5a8a3a" stroke-width="8"/><ellipse cx="78" cy="-84" rx="16" ry="10" fill="#7ab85a" stroke="#2a1e1a" stroke-width="4"/></g>')
        for i in range(8):
            a = i * 45
            g += f'<path d="M0,0 L{math.cos(math.radians(a))*120:.0f},{math.sin(math.radians(a))*120:.0f}" stroke="#ffe27a" stroke-width="8" stroke-linecap="round"/>'
    else:
        g += ('<rect x="-170" y="-12" width="340" height="26" rx="13" fill="#a87a4a" stroke="#2a1e1a" stroke-width="7"/>'
              '<path d="M-90,0 Q-100,-60 -60,-95" fill="none" stroke="#5a8a3a" stroke-width="8"/><ellipse cx="-56" cy="-100" rx="18" ry="11" fill="#7ab85a" stroke="#2a1e1a" stroke-width="4"/>'
              '<path d="M60,0 Q70,-50 100,-70" fill="none" stroke="#5a8a3a" stroke-width="8"/><ellipse cx="104" cy="-74" rx="18" ry="11" fill="#7ab85a" stroke="#2a1e1a" stroke-width="4"/>'
              '<rect x="-50" y="20" width="100" height="70" fill="#f8f0dc" stroke="#2a1e1a" stroke-width="5" transform="rotate(8)"/>'
              '<text x="0" y="68" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="22" fill="#b8323a" transform="rotate(8)">1 DESEJO</text>')
    return g + "</g>"


def bedroom(night=True):
    out = wall("#2e3354" if night else "#e9d8c0", 1400) + window(620, 300, 300, 340, night=night)
    out += floor("#3a3448" if night else "#a8805a", 1400)
    # cama
    out += (f'<rect x="60" y="1060" width="560" height="300" rx="20" fill="#6a4a3a" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="40" y="900" width="60" height="460" rx="14" fill="#7a5236" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="80" y="1010" width="530" height="120" rx="30" fill="#e8e0d0" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="100" y="980" width="170" height="80" rx="30" fill="#f8f4ec" stroke="{OL}" stroke-width="6"/>')
    out += f'<rect x="700" y="1150" width="160" height="250" fill="#7a5236" stroke="{OL}" stroke-width="6"/><circle cx="780" cy="1130" r="34" fill="#f2c94c" stroke="{OL}" stroke-width="5"/>'
    return out


def taped_door():
    out = wall("#3a3448", 1400) + floor("#2a2632", 1400)
    out += f'<rect x="300" y="420" width="480" height="980" fill="#8a5a36" stroke="{OL}" stroke-width="8"/><circle cx="720" cy="920" r="20" fill="#e8c14a" stroke="{OL}" stroke-width="5"/>'
    r = random.Random(3)
    for i in range(9):
        y = 480 + i * 105
        rot = r.uniform(-14, 14)
        out += f'<rect x="240" y="{y}" width="600" height="56" fill="#d8c8a0" stroke="{OL}" stroke-width="4" opacity="0.95" transform="rotate({rot:.0f} 540 {y+28})"/>'
    return out


def call_card():
    out = f'<rect width="{W}" height="{H}" fill="#141826"/>'
    out += (f'<g transform="translate(540,880)"><rect x="-220" y="-420" width="440" height="840" rx="56" fill="#2a2a34" stroke="{OL}" stroke-width="9"/>'
            f'<rect x="-190" y="-360" width="380" height="700" rx="22" fill="#1e2a3a"/>'
            f'<circle cx="0" cy="-160" r="90" fill="#4a5a70"/><circle cx="0" cy="-190" r="38" fill="#8a9ab0"/><path d="M-64,-110 Q0,-170 64,-110" fill="#8a9ab0"/>'
            f'<text x="0" y="0" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="40" fill="#f8f4ec">NÚMERO</text>'
            f'<text x="0" y="50" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="40" fill="#f8f4ec">DESCONHECIDO</text>'
            f'<circle cx="0" cy="220" r="60" fill="#5ac87a" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-24,206 q10,-14 20,0 l-8,10 q8,14 22,22 l10,-8 q14,10 0,20 q-40,6 -44,-44 Z" fill="#fff"/></g>')
    return out


def money_room():
    out = wall("#e0cfa8", 1400) + floor("#9a7a5a", 1400) + window(120, 300, 280, 320)
    return out


def bill(x, y, rot=0, s=1.0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-90" y="-45" width="180" height="90" rx="8" fill="#9ad0a0" stroke="{OL}" stroke-width="5"/>'
            f'<circle cx="0" cy="0" r="26" fill="#bfe6c4" stroke="#3a6a40" stroke-width="4"/><text x="0" y="12" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="34" fill="#3a6a40">$</text></g>')


def dark_house():
    out = wall("#1e1a28", 1400) + floor("#16121e", 1400)
    out += f'<rect x="680" y="300" width="260" height="320" fill="#0e0c16" stroke="{OL}" stroke-width="6"/>'
    out += moon(860, 380, 30)
    out += f'<rect x="80" y="420" width="300" height="980" fill="#2a2232" stroke="{OL}" stroke-width="6"/><rect x="80" y="420" width="300" height="980" fill="#000" opacity="0.6"/>'
    return out


def polaroids():
    out = wall("#e8dcc4", 1400) + floor("#8a6a4a", 1400)
    r = random.Random(5)
    for i in range(6):
        x, y = 170 + (i % 3) * 300, 450 + (i // 3) * 420
        rot = r.uniform(-12, 12)
        out += (f'<g transform="rotate({rot:.0f} {x} {y})"><rect x="{x-120}" y="{y-150}" width="240" height="290" fill="#fff" stroke="{OL}" stroke-width="5"/>'
                f'<rect x="{x-100}" y="{y-130}" width="200" height="190" fill="#4a5a70"/>'
                f'<circle cx="{x}" cy="{y-60}" r="40" fill="#f2cdb2"/><path d="M{x-46},{y-60} Q{x},{y-130} {x+46},{y-60} V{y+30} H{x-46} Z" fill="#2a1e1a" opacity="0.9"/>'
                f'<circle cx="{x}" cy="{y-55}" r="36" fill="#f2cdb2"/>'
                f'<text x="{x}" y="{y+110}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="34" fill="#d23b3b">NÃO SOU EU</text></g>')
    return out


def help_text(x, y, text, fs=70):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{fs}" fill="#f8f4ec" stroke="{OL}" stroke-width="10" paint-order="stroke">{text}</text>'
