"""Cenários de 'E se todo mundo soubesse a data da própria morte?' (originais)."""
import math, random
from bg15 import *
from chars import OL


def wrist(date, skin="#f0c8a4", bgc="#1a1620", glow=False, col="#b8323a"):
    out = f'<rect width="{W}" height="{H}" fill="{bgc}"/>'
    if glow:
        out += f'<ellipse cx="500" cy="900" rx="480" ry="280" fill="{col}" opacity="0.2"/>'
    out += f'<g transform="rotate(-12 540 900)">'
    out += f'<rect x="-120" y="760" width="900" height="280" rx="130" fill="{skin}" stroke="{OL}" stroke-width="9"/>'
    out += f'<rect x="-140" y="740" width="200" height="320" rx="30" fill="#3a6a9a" stroke="{OL}" stroke-width="9"/>'
    out += (f'<rect x="720" y="730" width="250" height="330" rx="110" fill="{skin}" stroke="{OL}" stroke-width="9"/>'
            f'<path d="M800,800 h120 M800,880 h130 M800,960 h120" stroke="#c89a7a" stroke-width="7" stroke-linecap="round"/>')
    out += f'<text x="400" y="935" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="96" fill="{col}">{date}</text>'
    return out + "</g>"


def feed_phone(posts):
    out = f'<rect width="{W}" height="{H}" fill="#e9d8c0"/>'
    out += (f'<rect x="190" y="300" width="700" height="1240" rx="70" fill="#2a2a34" stroke="{OL}" stroke-width="10"/>'
            f'<rect x="220" y="370" width="640" height="1100" rx="26" fill="#f8f4ec"/>')
    for i, (txt, c) in enumerate(posts):
        y = 410 + i * 260
        out += (f'<rect x="250" y="{y}" width="580" height="230" rx="20" fill="#fff" stroke="#d8d0c4" stroke-width="4"/>'
                f'<circle cx="310" cy="{y+60}" r="34" fill="{["#5ab8c8","#f2c94c","#e07a9a","#7aa05a"][i % 4]}"/>'
                f'<rect x="364" y="{y+40}" width="200" height="18" rx="9" fill="#c8c0b4"/>'
                f'<text x="540" y="{y+170}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="60" fill="{c}">{txt}</text>')
    return out


def parachute(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-220,0 Q-220,-200 0,-220 Q220,-200 220,0 Q165,-30 110,0 Q55,-30 0,0 Q-55,-30 -110,0 Q-165,-30 -220,0 Z" fill="#e5566b" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M-110,-200 Q-80,-100 -110,0 M110,-200 Q80,-100 110,0" fill="none" stroke="#f8f4ec" stroke-width="20"/>'
            f'<path d="M-220,0 L-30,260 M220,0 L30,260 M-110,0 L-20,260 M110,0 L20,260" stroke="{OL}" stroke-width="4"/></g>')


def dice(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-60" y="-60" width="120" height="120" rx="22" fill="#f8f4ec" stroke="{OL}" stroke-width="7"/>'
            + "".join(f'<circle cx="{px}" cy="{py}" r="12" fill="{OL}"/>' for px, py in ((-28, -28), (0, 0), (28, 28), (28, -28), (-28, 28))) + "</g>")


def box_office():
    out = wall("#c8d0d8", 1400) + floor("#8a8a94", 1400)
    out += f'<rect x="640" y="380" width="300" height="220" fill="#9ab8c8" stroke="{OL}" stroke-width="7"/>'
    out += f'<rect x="80" y="1100" width="560" height="40" fill="#7a5236" stroke="{OL}" stroke-width="6"/><rect x="110" y="1140" width="30" height="260" fill="#7a5236"/><rect x="580" y="1140" width="30" height="260" fill="#7a5236"/>'
    out += f'<rect x="260" y="960" width="220" height="140" rx="10" fill="#2a2a34" stroke="{OL}" stroke-width="6"/><rect x="280" y="980" width="180" height="100" fill="#5ab8e0"/>'
    return out


def suitcase(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-150" y="-120" width="300" height="240" rx="24" fill="#e0803a" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M-50,-120 V-170 H50 V-120" fill="none" stroke="{OL}" stroke-width="10"/><path d="M-150,-20 H150" stroke="#c0682a" stroke-width="10"/>'
            f'<circle cx="-80" cy="40" r="28" fill="#5ab8c8" stroke="{OL}" stroke-width="4"/><rect x="40" y="20" width="70" height="44" fill="#f2c94c" stroke="{OL}" stroke-width="4"/></g>')


def bank():
    out = sky("#a8cce0", "#e8f0f0") + f'<rect y="1400" width="{W}" height="{H-1400}" fill="#8a8a94" stroke="{OL}" stroke-width="6"/>'
    out += f'<path d="M120,560 L540,330 L960,560 Z" fill="#e8e0d0" stroke="{OL}" stroke-width="8"/><rect x="120" y="560" width="840" height="60" fill="#d8d0c0" stroke="{OL}" stroke-width="7"/>'
    for x in range(170, 960, 160):
        out += f'<rect x="{x}" y="620" width="70" height="700" fill="#f2ede0" stroke="{OL}" stroke-width="6"/>'
    out += f'<rect x="100" y="1320" width="880" height="80" fill="#d8d0c0" stroke="{OL}" stroke-width="7"/>'
    out += f'<text x="540" y="520" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="70" fill="#3a3440">BANCO</text>'
    return out


def form_card(title, rows, stamp_txt=None, stamp_c="#b8323a"):
    out = f'<rect width="{W}" height="{H}" fill="#2a2630"/>'
    out += (f'<g transform="rotate(-3 540 900)"><rect x="160" y="420" width="760" height="980" fill="#f8f4ec" stroke="{OL}" stroke-width="8"/>'
            f'<text x="540" y="540" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="62" fill="#2a2a5a">{title}</text>')
    for i, (lab, val) in enumerate(rows):
        y = 660 + i * 150
        out += (f'<text x="220" y="{y}" font-family="Poppins" font-weight="700" font-size="40" fill="#6a6470">{lab}</text>'
                f'<path d="M220,{y+50} H860" stroke="#c8c0b4" stroke-width="4"/>'
                f'<text x="230" y="{y+40}" font-family="Poppins" font-weight="700" font-size="48" fill="#b8323a">{val}</text>')
    out += "</g>"
    if stamp_txt:
        out += stamp(stamp_txt, stamp_c, 540, 1180, 110)
    return out


def dating_phone(date):
    out = f'<rect width="{W}" height="{H}" fill="#f6dfe4"/>'
    out += (f'<rect x="190" y="300" width="700" height="1240" rx="70" fill="#2a2a34" stroke="{OL}" stroke-width="10"/>'
            f'<rect x="220" y="370" width="640" height="1100" rx="26" fill="#fff"/>'
            f'<rect x="250" y="420" width="580" height="760" rx="30" fill="#f0c8a4" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M250,980 Q520,880 830,820 V1180 H250 Z" fill="#e8b894"/>'
            f'<text x="460" y="1030" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="58" fill="#b8323a" transform="rotate(-10 460 1030)">{date}</text>'
            f'<circle cx="380" cy="1320" r="70" fill="#f8f4ec" stroke="#e05a5a" stroke-width="8"/><path d="M350,1290 L410,1350 M410,1290 L350,1350" stroke="#e05a5a" stroke-width="10" stroke-linecap="round"/>'
            f'<circle cx="700" cy="1320" r="70" fill="#f8f4ec" stroke="#5ac87a" stroke-width="8"/>'
            f'<path d="M700,1350 C640,1310 660,1270 700,1295 C740,1270 760,1310 700,1350 Z" fill="#5ac87a"/>')
    return out


def hourglass(x, y, s=1.0, k=0.5):
    top = 1 - k
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-170" y="-330" width="340" height="40" rx="12" fill="#7a5236" stroke="{OL}" stroke-width="7"/>'
            f'<rect x="-170" y="290" width="340" height="40" rx="12" fill="#7a5236" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M-140,-290 Q-140,-60 -14,0 Q-140,60 -140,290 H140 Q140,60 14,0 Q140,-60 140,-290 Z" fill="#dff0f6" stroke="{OL}" stroke-width="7" opacity="0.95"/>'
            f'<path d="M{-120*top},{-40-200*top} Q0,{-30-200*top} {120*top},{-40-200*top} L14,-6 L-14,-6 Z" fill="#e2b85a"/>'
            f'<path d="M-130,286 Q0,{286-220*k} 130,286 Z" fill="#e2b85a"/><path d="M0,0 V286" stroke="#e2b85a" stroke-width="6"/></g>')


def world_dots(n=40, red=True):
    out = f'<rect width="{W}" height="{H}" fill="#14182a"/>'
    out += (f'<circle cx="540" cy="900" r="420" fill="#2a4a7a" stroke="{OL}" stroke-width="9"/>'
            f'<path d="M260,700 Q360,600 470,660 Q520,760 430,820 Q360,900 300,840 Q230,780 260,700 Z" fill="#5a9a5a" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M560,560 Q700,520 800,620 Q860,760 760,820 Q680,860 620,780 Q540,680 560,560 Z" fill="#5a9a5a" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M500,960 Q600,920 660,1020 Q680,1160 580,1220 Q500,1180 480,1080 Q470,1000 500,960 Z" fill="#5a9a5a" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M760,1000 Q840,980 880,1060 Q860,1120 790,1110 Z" fill="#5a9a5a" stroke="{OL}" stroke-width="6"/>')
    r = random.Random(9)
    for i in range(n):
        a = r.uniform(0, 6.28); d = r.uniform(0, 380)
        x, y = 540 + math.cos(a) * d, 900 + math.sin(a) * d
        out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="16" fill="#e8202a" opacity="0.35"/><circle cx="{x:.0f}" cy="{y:.0f}" r="8" fill="#ff4a4a"/>'
    return out


def countdown_card(days="1.095", sub="DIAS"):
    out = f'<rect width="{W}" height="{H}" fill="#0e0a10"/>'
    out += (f'<rect x="140" y="720" width="800" height="340" rx="40" fill="#1e1620" stroke="#b8323a" stroke-width="10"/>'
            f'<text x="540" y="960" text-anchor="middle" font-family="DejaVu Sans Mono" font-weight="700" font-size="220" fill="#ff4a4a">{days}</text>'
            f'<text x="540" y="1180" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="90" fill="#f8f4ec">{sub}</text>')
    return out
