"""Cenários e props do resumo de 'O Poço' (desenhos originais)."""
import math, random
from bg3 import *
from chars import OL

CONC = "#8a8680"
CONC_D = "#6e6a64"


def cell(level, tone="gray"):
    pal = {"gray": ("#9a958e", "#7a766f", "#c8c2b8"), "red": ("#7a4a48", "#5a3432", "#b08a80"),
           "dark": ("#3e4252", "#2c303e", "#6a6e80"), "warm": ("#b8a48a", "#9a876e", "#e0cfb0")}[tone]
    w, d, light = pal
    out = f'<rect width="{W}" height="{H}" fill="{w}"/>'
    out += "".join(f'<path d="M0,{y} H{W}" stroke="{d}" stroke-width="4" opacity="0.5"/>' for y in range(120, 1300, 160))
    out += f'<text x="540" y="560" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="300" fill="{d}" opacity="0.85">{level}</text>'
    out += f'<rect x="0" y="1300" width="{W}" height="{H-1300}" fill="{d}" stroke="{OL}" stroke-width="6"/>'
    out += f'<ellipse cx="540" cy="1560" rx="330" ry="110" fill="#0a0a0e" stroke="{OL}" stroke-width="8"/>'
    out += f'<ellipse cx="540" cy="1540" rx="300" ry="80" fill="#000" opacity="0.6"/>'
    out += f'<rect x="20" y="1080" width="200" height="60" rx="8" fill="{light}" stroke="{OL}" stroke-width="5"/><rect x="860" y="1080" width="200" height="60" rx="8" fill="{light}" stroke="{OL}" stroke-width="5"/>'
    out += f'<path d="M40,1140 V1300 M200,1140 V1300 M880,1140 V1300 M1040,1140 V1300" stroke="{OL}" stroke-width="10"/>'
    return out


def pit_section(levels=7, tone="gray", start=47, glow_top=False):
    out = f'<rect width="{W}" height="{H}" fill="#0c0c10"/>'
    h = H / levels
    for i in range(levels):
        y = i * h
        shade = max(0.25, 1 - i * 0.11) if tone == "gray" else 0.6
        c = f"rgb({int(150*shade)},{int(144*shade)},{int(136*shade)})"
        out += f'<rect x="0" y="{y:.0f}" width="{W}" height="{h:.0f}" fill="{c}" stroke="{OL}" stroke-width="5"/>'
        out += f'<rect x="340" y="{y+h*0.72:.0f}" width="400" height="{h*0.28:.0f}" fill="#050507"/>'
        out += f'<text x="150" y="{y+h*0.55:.0f}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="80" fill="#2a2620" opacity="0.7">{start+i}</text>'
    out += f'<rect x="340" y="0" width="400" height="{H}" fill="#050507" opacity="0.55"/>'
    if glow_top:
        out += f'<rect x="340" y="0" width="400" height="{H}" fill="#ffd86a" opacity="0.08"/>'
    return out


def platform(w=400, food="full"):
    """plataforma vista de lado, w de largura (desenho em caixa w x 260)"""
    out = f'<rect x="0" y="150" width="{w}" height="70" rx="10" fill="#b8b4ae" stroke="{OL}" stroke-width="7"/>'
    out += f'<rect x="10" y="220" width="{w-20}" height="30" fill="#8a8680" stroke="{OL}" stroke-width="5"/>'
    if food == "full":
        out += (f'<ellipse cx="{w*0.2}" cy="140" rx="{w*0.13}" ry="26" fill="#fff" stroke="{OL}" stroke-width="4"/><path d="M{w*0.12},132 q{w*0.08},-50 {w*0.16},0 Z" fill="#c0703a" stroke="{OL}" stroke-width="4"/>'
                f'<ellipse cx="{w*0.5}" cy="140" rx="{w*0.15}" ry="28" fill="#fff" stroke="{OL}" stroke-width="4"/><circle cx="{w*0.45}" cy="118" r="20" fill="#d23b3b" stroke="{OL}" stroke-width="4"/><circle cx="{w*0.55}" cy="114" r="22" fill="#6ab04c" stroke="{OL}" stroke-width="4"/>'
                f'<ellipse cx="{w*0.8}" cy="140" rx="{w*0.13}" ry="26" fill="#fff" stroke="{OL}" stroke-width="4"/><path d="M{w*0.74},130 L{w*0.8},70 L{w*0.86},130 Z" fill="#f2c94c" stroke="{OL}" stroke-width="4"/>'
                f'<path d="M{w*0.32},150 V60 M{w*0.66},150 V70" stroke="{OL}" stroke-width="6"/><path d="M{w*0.3},60 h{w*0.04} v30 h-{w*0.04} Z M{w*0.64},70 h{w*0.04} v30 h-{w*0.04} Z" fill="#a8d0e8" stroke="{OL}" stroke-width="4"/>')
    elif food == "leftovers":
        out += (f'<ellipse cx="{w*0.25}" cy="142" rx="{w*0.14}" ry="24" fill="#e8e0d0" stroke="{OL}" stroke-width="4"/><path d="M{w*0.18},138 q30,-14 60,4" fill="none" stroke="#8a6a3a" stroke-width="10"/>'
                f'<path d="M{w*0.5},150 l40,-60 50,10 -20,50 Z" fill="#e8e0d0" stroke="{OL}" stroke-width="4"/><circle cx="{w*0.8}" cy="136" r="18" fill="#7a6a3a" stroke="{OL}" stroke-width="4"/>'
                f'<ellipse cx="{w*0.75}" cy="146" rx="{w*0.1}" ry="12" fill="#a08a5a" opacity="0.8"/>')
    elif food == "panna":
        out += panna(w / 2, 150, 0.6)
    return out


def panna(cx, base, s=1.0):
    return (f'<g transform="translate({cx},{base}) scale({s})"><ellipse cx="0" cy="0" rx="150" ry="34" fill="#fff" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M-90,-8 L-70,-150 Q0,-175 70,-150 L90,-8 Q0,10 -90,-8 Z" fill="#fbf2dc" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M-72,-148 Q0,-175 72,-148 Q60,-110 30,-120 Q0,-100 -30,-122 Q-60,-110 -72,-148 Z" fill="#c0392b" stroke="{OL}" stroke-width="5"/>'
            f'<circle cx="0" cy="-170" r="18" fill="#d23b3b" stroke="{OL}" stroke-width="4"/><path d="M0,-188 q10,-20 24,-22" fill="none" stroke="#4a8a3a" stroke-width="5"/>'
            f'<path d="M-50,-100 Q-46,-60 -40,-30" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity="0.8"/></g>')


def kitchen_lux():
    out = wall("#f4efe4", 1300) + "".join(f'<rect x="{x}" y="0" width="12" height="1300" fill="#e0d8c8"/>' for x in range(60, W, 120))
    out += f'<rect x="0" y="1300" width="{W}" height="{H-1300}" fill="#d8d0c0" stroke="{OL}" stroke-width="5"/>'
    out += "".join(f'<rect x="{x}" y="{y}" width="120" height="120" fill="#ece4d4" stroke="#c8bea8" stroke-width="3"/>' for x in range(0, W, 120) for y in range(1300, H, 120))
    out += f'<path d="M140,240 H940 L900,360 H180 Z" fill="#c8ccd4" stroke="{OL}" stroke-width="6"/>'
    out += "".join(f'<path d="M{x},360 V420" stroke="{OL}" stroke-width="4"/><circle cx="{x}" cy="430" r="14" fill="#ffe08a" stroke="{OL}" stroke-width="4"/>' for x in (300, 540, 780))
    return out


def long_table_feast():
    return (f'<g><rect x="60" y="1220" width="960" height="60" rx="10" fill="#f8f4ec" stroke="{OL}" stroke-width="6"/>'
            + "".join(f'<ellipse cx="{x}" cy="1210" rx="70" ry="20" fill="#fff" stroke="{OL}" stroke-width="4"/><path d="M{x-45},1204 q45,-60 90,0 Z" fill="{c}" stroke="{OL}" stroke-width="4"/>'
                      for x, c in ((160, "#c0703a"), (330, "#d23b3b"), (500, "#6ab04c"), (670, "#f2c94c"), (840, "#e5566b")))
            + panna(980, 1220, 0.45) + '</g>')


def knife_icon(x, y, s=1.0, rot=-30):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M0,-200 Q50,-150 40,0 H-10 Z" fill="#d8dce4" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<rect x="-20" y="0" width="70" height="26" rx="6" fill="#4a4a52" stroke="{OL}" stroke-width="6"/><rect x="-2" y="26" width="34" height="140" rx="12" fill="#7a5236" stroke="{OL}" stroke-width="6"/></g>')


def book_icon(x, y, s=1.0, rot=-8):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-150" y="-200" width="300" height="400" rx="10" fill="#8a3a34" stroke="{OL}" stroke-width="8"/>'
            f'<rect x="-120" y="-170" width="240" height="340" fill="none" stroke="#e8c14a" stroke-width="5"/><path d="M-60,-60 H60 M-60,-20 H60" stroke="#e8c14a" stroke-width="10"/></g>')


def diploma(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-200" y="-130" width="400" height="260" rx="10" fill="#fbf6ea" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M-140,-60 H140 M-140,-10 H140 M-140,40 H60" stroke="#c8bea8" stroke-width="10"/><circle cx="130" cy="70" r="40" fill="#d23b3b" stroke="{OL}" stroke-width="5"/></g>')


def rope_bed():
    return (f'<path d="M80,1080 Q300,1000 540,1100" fill="none" stroke="#d8b878" stroke-width="12"/>'
            f'<path d="M500,1060 Q720,1000 1000,1080" fill="none" stroke="#d8b878" stroke-width="12"/>')


def dog(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="90" ry="55" fill="#f0e6d8" stroke="{OL}" stroke-width="6"/>'
            f'<circle cx="80" cy="-50" r="52" fill="#f0e6d8" stroke="{OL}" stroke-width="6"/><ellipse cx="50" cy="-90" rx="20" ry="36" fill="#c8a882" stroke="{OL}" stroke-width="5"/><ellipse cx="114" cy="-88" rx="20" ry="36" fill="#c8a882" stroke="{OL}" stroke-width="5"/>'
            + face(84, -46, 46, "smile") + f'<path d="M-60,50 V90 M-20,50 V90 M30,50 V90 M70,50 V90" stroke="{OL}" stroke-width="12" stroke-linecap="round"/></g>')


def portions():
    return ("".join(f'<g transform="translate({x},900)"><ellipse cx="0" cy="0" rx="120" ry="34" fill="#fff" stroke="{OL}" stroke-width="6"/><path d="M-60,-6 q60,-60 120,0 Z" fill="#c0703a" stroke="{OL}" stroke-width="5"/></g>' for x in (220, 540, 860))
            + f'<path d="M380,900 V820 M700,900 V820" stroke="{OL}" stroke-width="6" stroke-dasharray="14 10"/>')


def level_ticker(nums):
    return (f'<rect width="{W}" height="{H}" fill="#0c0c10"/>'
            + "".join(f'<text x="540" y="{380+i*360}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{220-i*20}" fill="#c8c2b8" opacity="{1-i*0.18:.2f}">{n}</text>' for i, n in enumerate(nums)))


def iron_bar(x, y, s=1.0, rot=-30):
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-14" y="-260" width="28" height="520" rx="10" fill="#6a6e7c" stroke="{OL}" stroke-width="6"/></g>'


def bottom_dark():
    return (f'<rect width="{W}" height="{H}" fill="#06060a"/>'
            + f'<text x="540" y="900" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="300" fill="#1c1c26">333</text>'
            + f'<rect x="0" y="1300" width="{W}" height="{H-1300}" fill="#14141c" stroke="{OL}" stroke-width="6"/>')


def bed_under():
    return (f'<rect width="{W}" height="{H}" fill="#121218"/>' + f'<rect x="0" y="1300" width="{W}" height="{H-1300}" fill="#1c1c26" stroke="{OL}" stroke-width="6"/>'
            + f'<rect x="80" y="980" width="920" height="80" rx="10" fill="#3a3a48" stroke="{OL}" stroke-width="7"/>'
            + f'<path d="M110,1060 V1320 M970,1060 V1320" stroke="{OL}" stroke-width="16"/>'
            + f'<rect x="120" y="1060" width="840" height="260" fill="#050508"/>')


def ascend_shaft():
    out = f'<rect width="{W}" height="{H}" fill="#0c0c10"/>'
    for i in range(10):
        y = i * 200
        out += f'<rect x="0" y="{y}" width="260" height="200" fill="#8a8680" stroke="{OL}" stroke-width="4"/><rect x="820" y="{y}" width="260" height="200" fill="#8a8680" stroke="{OL}" stroke-width="4"/>'
    out += f'<path d="M260,0 L540,{H} L820,0 Z" fill="#ffd86a" opacity="0.10"/>'
    return out


def pit_top_view():
    out = f'<rect width="{W}" height="{H}" fill="#0a0a0e"/>'
    for k in range(12, 0, -1):
        s = k / 12
        w, h = 900 * s, 1400 * s
        sh = int(40 + 120 * s)
        out += f'<rect x="{540-w/2:.0f}" y="{960-h/2:.0f}" width="{w:.0f}" height="{h:.0f}" fill="rgb({sh},{sh-4},{sh-10})" stroke="{OL}" stroke-width="4"/>'
    out += f'<rect x="490" y="890" width="100" height="140" fill="#ffd86a" opacity="0.5"/>'
    return out


# desenhos novos (25/12/2026): substituem as versões acima, mesma assinatura
from bichos import dog
