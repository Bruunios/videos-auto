"""Cenários de Ilha do Medo (originais)."""
import math, random
from bg13 import *
from chars import OL


def lighthouse(x, y, s=1.0, beam=False):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    if beam:
        g += '<path d="M0,-560 L-700,-760 L-700,-380 Z" fill="#fff6c8" opacity="0.25"/><path d="M0,-560 L700,-700 L700,-430 Z" fill="#fff6c8" opacity="0.2"/>'
    g += (f'<path d="M-90,0 L-60,-480 H60 L90,0 Z" fill="#f2ede0" stroke="{OL}" stroke-width="7"/>'
          f'<path d="M-80,-150 L-74,-230 H74 L80,-150 Z M-70,-320 L-66,-390 H66 L70,-320 Z" fill="#c8423a" stroke="{OL}" stroke-width="5"/>'
          f'<rect x="-80" y="-500" width="160" height="26" fill="#3a3440" stroke="{OL}" stroke-width="6"/>'
          f'<rect x="-50" y="-600" width="100" height="100" fill="#ffe27a" stroke="{OL}" stroke-width="6"/>'
          f'<path d="M-70,-600 L0,-660 L70,-600 Z" fill="#3a3440" stroke="{OL}" stroke-width="6"/>'
          f'<path d="M-24,0 V-70 Q0,-96 24,-70 V0 Z" fill="#3a3440" stroke="{OL}" stroke-width="5"/>')
    return g + "</g>"


def asylum(x, y, s=1.0, lit=True):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += f'<rect x="-300" y="-340" width="600" height="340" fill="#8a7a6e" stroke="{OL}" stroke-width="7"/>'
    g += f'<path d="M-320,-340 L0,-470 L320,-340 Z" fill="#4a3e44" stroke="{OL}" stroke-width="7"/>'
    g += f'<rect x="-60" y="-540" width="120" height="120" fill="#7a6a5e" stroke="{OL}" stroke-width="6"/><path d="M-70,-540 L0,-600 L70,-540 Z" fill="#4a3e44" stroke="{OL}" stroke-width="6"/>'
    for row in range(2):
        for i in range(6):
            wx, wy = -250 + i * 90, -300 + row * 140
            g += f'<rect x="{wx}" y="{wy}" width="50" height="80" fill="{"#ffe27a" if lit and (i+row) % 3 else "#2a2638"}" stroke="{OL}" stroke-width="4"/>'
            g += f'<path d="M{wx+17},{wy} V{wy+80} M{wx+33},{wy} V{wy+80}" stroke="{OL}" stroke-width="3"/>'
    return g + "</g>"


def island_sea(night=False, storm=False):
    top, bot = ("#1a1e2e", "#3a4058") if (night or storm) else ("#8ab0c8", "#d8e0e0")
    out = sky(top, bot)
    if not (night or storm):
        out += cloud(80, 300, 1.0) + cloud(640, 420, 0.8)
    out += f'<path d="M80,1180 Q200,980 420,960 Q560,880 700,940 Q900,960 1000,1180 Z" fill="#4a6a3a" stroke="{OL}" stroke-width="7"/>'
    out += f'<path d="M80,1180 Q300,1120 540,1140 Q800,1120 1000,1180 Z" fill="#6a6a6a" stroke="{OL}" stroke-width="6"/>'
    out += asylum(470, 1000, 0.55, lit=night or storm) + lighthouse(860, 1000, 0.6, beam=night or storm)
    out += sea(1180, "#2e4a62" if (night or storm) else "#3d6f9e", "#1e3448" if (night or storm) else "#2c5478")
    if storm:
        out += f'<rect width="{W}" height="{H}" fill="#0a0e1a" opacity="0.35"/>'
    return out


def lightning(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0,0 L-60,220 L10,220 L-50,460 L110,160 L30,160 L90,0 Z" fill="#fff6a8" stroke="{OL}" stroke-width="6"/></g>')


def storm_sky():
    out = sky("#0e1220", "#2a3048") + f'<rect y="1300" width="{W}" height="{H-1300}" fill="#1e2a3a" stroke="{OL}" stroke-width="6"/>'
    for i, x in enumerate((-60, 300, 640, 980)):
        out += smoke(x, 260 + (i % 2) * 120, 1.6, "#3a4058", 0.95)
    out += island_sea(storm=True)[0:0]
    for x in (100, 460, 820):
        out += f'<path d="M{x},1300 q-40,-200 -10,-380" fill="none" stroke="#2a4a2a" stroke-width="18"/>'
    return out


def gate():
    out = sky("#7a8a98", "#c8ccc8") + f'<rect y="1380" width="{W}" height="{H-1380}" fill="#6a7a5a" stroke="{OL}" stroke-width="6"/>'
    out += asylum(540, 1100, 1.1, lit=False)
    out += f'<rect x="0" y="1060" width="{W}" height="330" fill="#8a8078" stroke="{OL}" stroke-width="7"/>'
    for yy in range(1100, 1380, 60):
        for xx in range(-40 + (yy // 60 % 2) * 60, W, 120):
            out += f'<rect x="{xx}" y="{yy}" width="120" height="60" fill="none" stroke="#5a524c" stroke-width="3"/>'
    out += f'<rect x="300" y="980" width="480" height="420" fill="#2a2630" stroke="{OL}" stroke-width="7"/>'
    for xx in range(320, 780, 40):
        out += f'<path d="M{xx},990 V1390" stroke="#4a4652" stroke-width="12"/>'
    out += f'<path d="M300,980 Q540,880 780,980" fill="none" stroke="#4a4652" stroke-width="16"/>'
    return out


def bare_room(night=False):
    out = wall("#c8c4b4" if not night else "#4a4a5a", 1400) + floor("#8a8478" if not night else "#3a3a46", 1400)
    out += f'<rect x="660" y="300" width="240" height="280" fill="{"#9ab8c8" if not night else "#1e2236"}" stroke="{OL}" stroke-width="7"/>'
    for xx in range(690, 900, 50):
        out += f'<path d="M{xx},300 V580" stroke="#3a3a44" stroke-width="12"/>'
    out += f'<rect x="80" y="560" width="300" height="840" fill="#7a7468" stroke="{OL}" stroke-width="7"/><rect x="170" y="640" width="120" height="70" fill="#2a2630" stroke="{OL}" stroke-width="5"/>'
    out += f'<circle cx="330" cy="1000" r="18" fill="#c8b45a" stroke="{OL}" stroke-width="5"/>'
    out += f'<rect x="560" y="1160" width="440" height="140" rx="16" fill="#e8e4d8" stroke="{OL}" stroke-width="6"/><rect x="560" y="1300" width="440" height="40" fill="#8a8478" stroke="{OL}" stroke-width="5"/>'
    return out


def note_card():
    out = f'<rect width="{W}" height="{H}" fill="#2a2630"/>'
    out += (f'<g transform="rotate(-4 540 880)"><rect x="170" y="560" width="740" height="640" fill="#f2e6c8" stroke="{OL}" stroke-width="8"/>'
            + "".join(f'<path d="M210,{680+i*80} H870" stroke="#c8bca0" stroke-width="3"/>' for i in range(6))
            + f'<text x="540" y="790" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="76" fill="#2a2a5a">A LEI DOS 4</text>'
            f'<text x="540" y="990" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="90" fill="#b8323a">QUEM É O 67?</text></g>')
    return out


def flames(x, y, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    for i, (dx, h, c) in enumerate([(-120, 260, "#e0502a"), (0, 360, "#f08a2a"), (120, 280, "#e0502a"), (-60, 200, "#f2c94c"), (60, 220, "#f2c94c")]):
        g += f'<path d="M{dx-70},0 Q{dx-80},{-h*0.5} {dx},{-h} Q{dx+80},{-h*0.5} {dx+70},0 Z" fill="{c}" stroke="{OL}" stroke-width="5"/>'
    return g + "</g>"


def fire_room():
    out = wall("#5a3a30", 1400) + floor("#3a2a26", 1400) + window(640, 300, 280, 320, night=True)
    out += flames(220, 1400, 1.4) + flames(840, 1400, 1.0) + smoke(400, 260, 1.4, "#3a2a2a") + smoke(820, 160, 1.2, "#3a2a2a")
    return out


def lake():
    out = sky("#c8b8a0", "#e8dcc8") + f'<path d="M0,1100 Q300,1040 540,1080 T{W},1060 V1200 H0 Z" fill="#6a8a5a" stroke="{OL}" stroke-width="6"/>'
    out += f'<rect y="1180" width="{W}" height="{H-1180}" fill="#5a7a8a" stroke="{OL}" stroke-width="6"/>'
    for y in range(1260, H, 90):
        out += f'<path d="M{100 + (y % 180)},{y} h220 M{620 - (y % 180)},{y+30} h200" stroke="#7a9aaa" stroke-width="6" stroke-linecap="round"/>'
    out += f'<rect x="700" y="1000" width="180" height="200" fill="#e8e0d0" stroke="{OL}" stroke-width="6"/><path d="M680,1000 L790,920 L900,1000 Z" fill="#8a5a46" stroke="{OL}" stroke-width="6"/>'
    out += tree(160, 1080, 1.1, "#5a7a4a")
    return out


def anagram_card(top, bottom, c2="#e5566b"):
    out = f'<rect width="{W}" height="{H}" fill="#14121c"/>'
    out += (f'<text x="540" y="760" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="86" fill="#f8f4ec">{top}</text>'
            f'<path d="M540,830 V960 M500,920 L540,970 L580,920" fill="none" stroke="#f2c94c" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text x="540" y="1110" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="86" fill="{c2}">{bottom}</text>')
    return out


def lighthouse_inside():
    out = wall("#3a3440", 1400) + floor("#2a2630", 1400)
    out += f'<path d="M0,1400 Q300,900 140,500 Q60,300 220,120" fill="none" stroke="#5a5260" stroke-width="40"/>'
    out += f'<rect x="460" y="1120" width="520" height="40" fill="#7a5236" stroke="{OL}" stroke-width="6"/><rect x="490" y="1160" width="30" height="240" fill="#7a5236" stroke="{OL}" stroke-width="5"/><rect x="920" y="1160" width="30" height="240" fill="#7a5236" stroke="{OL}" stroke-width="5"/>'
    out += f'<path d="M820,1120 L800,1020 H880 L860,1120 Z" fill="#3a6a40" stroke="{OL}" stroke-width="5"/><circle cx="840" cy="1000" r="70" fill="#ffe9a8" opacity="0.35"/>'
    out += f'<rect x="560" y="1080" width="150" height="40" fill="#f2e6c8" stroke="{OL}" stroke-width="4"/>'
    return out


def surgery_door():
    out = wall("#c8d4d0", 1400) + floor("#8a948e", 1400)
    out += f'<rect x="300" y="460" width="480" height="940" fill="#e8ecea" stroke="{OL}" stroke-width="8"/><rect x="380" y="560" width="320" height="200" fill="#9ab8c8" stroke="{OL}" stroke-width="6"/>'
    out += f'<rect x="340" y="300" width="400" height="110" rx="18" fill="#b8323a" stroke="{OL}" stroke-width="6"/><text x="540" y="378" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="60" fill="#f8f4ec">CIRURGIA</text>'
    return out


def seaside_dusk():
    out = sky("#e88a5a", "#f6d8a8") + sun(300, 980, 90, "#ffd36a")
    out += lighthouse(860, 1180, 0.8)
    out += sea(1180, "#5a6a98", "#3a4a78")
    out += f'<rect y="1360" width="{W}" height="{H-1360}" fill="#8a7a6a" stroke="{OL}" stroke-width="6"/>'
    out += f'<rect x="80" y="1300" width="420" height="30" fill="#7a5236" stroke="{OL}" stroke-width="5"/><rect x="110" y="1330" width="24" height="70" fill="#7a5236"/><rect x="450" y="1330" width="24" height="70" fill="#7a5236"/>'
    return out


def ferry(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-260,0 H260 L200,90 H-220 Z" fill="#3a4a5a" stroke="{OL}" stroke-width="7"/>'
            f'<rect x="-160" y="-110" width="260" height="110" fill="#e8e4d8" stroke="{OL}" stroke-width="6"/>'
            + "".join(f'<circle cx="{-120+i*60}" cy="-55" r="16" fill="#9ab8c8" stroke="{OL}" stroke-width="4"/>' for i in range(4))
            + f'<rect x="40" y="-200" width="50" height="90" fill="#b8323a" stroke="{OL}" stroke-width="6"/></g>')
