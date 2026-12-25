"""Cenários de 'E se todo mundo pudesse ouvir seus pensamentos?' (originais)."""
import math, random
from bg5 import *
from chars import OL


def thought(x, y, text="", w=420, h=200, fs=58, icon=None, tail="left", c="#ffffff", tc=None):
    tc = tc or OL
    tx = x - w * 0.3 if tail == "left" else x + w * 0.3
    sgn = -1 if tail == "left" else 1
    out = (f'<circle cx="{tx + sgn*30}" cy="{y + h/2 + 70}" r="16" fill="{c}" stroke="{OL}" stroke-width="5"/>'
           f'<circle cx="{tx}" cy="{y + h/2 + 30}" r="26" fill="{c}" stroke="{OL}" stroke-width="5"/>')
    # nuvem: elipses sobrepostas
    out += f'<g>'
    for dx, dy, rx, ry in ((-w*0.3, 0, w*0.28, h*0.42), (0, -h*0.12, w*0.32, h*0.5), (w*0.3, 0, w*0.28, h*0.42), (0, h*0.15, w*0.42, h*0.38)):
        out += f'<ellipse cx="{x+dx:.0f}" cy="{y+dy:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="{c}" stroke="{OL}" stroke-width="7"/>'
    for dx, dy, rx, ry in ((-w*0.3, 0, w*0.28, h*0.42), (0, -h*0.12, w*0.32, h*0.5), (w*0.3, 0, w*0.28, h*0.42), (0, h*0.15, w*0.42, h*0.38)):
        out += f'<ellipse cx="{x+dx:.0f}" cy="{y+dy:.0f}" rx="{rx-6:.0f}" ry="{ry-6:.0f}" fill="{c}"/>'
    out += '</g>'
    if text:
        lines = text.split("|")
        for i, ln in enumerate(lines):
            yy = y + fs * 0.35 + (i - (len(lines) - 1) / 2) * fs * 1.1
            out += f'<text x="{x}" y="{yy:.0f}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{fs}" fill="{tc}">{ln}</text>'
    if icon:
        out += icon
    return out


def say(x, y, text, w=420, h=160, fs=60, c="#fff6c8"):
    return (f'<path d="M{x-w/2},{y-h/2} H{x+w/2} V{y+h/2} H{x+30} L{x-20},{y+h/2+60} L{x-30},{y+h/2} H{x-w/2} Z" fill="{c}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<text x="{x}" y="{y+fs*0.35}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{fs}" fill="{OL}">{text}</text>')


def icon_heart(x, y, s=1.0):
    return heart(x, y, s)


def icon_food(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-60,0 Q-60,-50 0,-50 Q60,-50 60,0 Z" fill="#e0a03a" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="-66" y="0" width="132" height="18" rx="6" fill="#6ab04c" stroke="{OL}" stroke-width="4"/><path d="M-60,22 H60 Q60,50 0,50 Q-60,50 -60,22 Z" fill="#c0703a" stroke="{OL}" stroke-width="5"/></g>')


def icon_angry(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle r="50" fill="#e05a4a" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-30,-10 L-10,0 M30,-10 L10,0" stroke="{OL}" stroke-width="7"/><path d="M-20,25 Q0,10 20,25" fill="none" stroke="{OL}" stroke-width="6"/></g>')


def icon_star(x, y, s=1.0, c="#ffd84a"):
    return f'<path transform="translate({x},{y}) scale({s})" d="M0,-60 l18,40 44,4 -34,30 10,44 -38,-22 -38,22 10,-44 -34,-30 44,-4 Z" fill="{c}" stroke="{OL}" stroke-width="5"/>'


def digital_clock(text, sub="", bgc="#141826", c="#5aff9a"):
    return (f'<rect width="{W}" height="{H}" fill="{bgc}"/>'
            + f'<rect x="90" y="700" width="900" height="380" rx="40" fill="#0a0c14" stroke="#3a4060" stroke-width="10"/>'
            + f'<text x="540" y="960" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{230 if len(text) <= 5 else 160}" fill="{c}">{text}</text>'
            + (f'<text x="540" y="1220" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="80" fill="#9aa6c8">{sub}</text>' if sub else ""))


def bus_inside():
    out = wall("#cfd8e0", 1400) + floor("#7a7a86", 1400)
    for x in (60, 400, 740):
        out += f'<rect x="{x}" y="300" width="280" height="300" rx="20" fill="#9ac8e8" stroke="{OL}" stroke-width="7"/>'
        out += cloud(x + 40, 420, 0.5)
    out += f'<path d="M0,240 H{W}" stroke="#9aa0ac" stroke-width="16"/>' + "".join(f'<path d="M{x},240 V330" stroke="#9aa0ac" stroke-width="8"/><rect x="{x-24}" y="330" width="48" height="56" rx="20" fill="none" stroke="#9aa0ac" stroke-width="8"/>' for x in range(120, W, 200))
    return out


def meeting_room():
    out = wall("#e8e4dc", 1350) + floor("#b8a890", 1350)
    out += f'<rect x="120" y="260" width="840" height="460" rx="20" fill="#f8f8f4" stroke="{OL}" stroke-width="8"/>'
    out += f'<path d="M200,620 L380,480 L520,560 L700,380 L880,440" fill="none" stroke="#4a86d9" stroke-width="14"/>'
    out += f'<rect x="40" y="1300" width="1000" height="70" rx="20" fill="#7a5236" stroke="{OL}" stroke-width="7"/>'
    return out


def press_podium():
    out = sky("#2a3a6a", "#4a5a8a") + flag_stripes(80, 260, 360, 240) + flag_stripes(640, 260, 360, 240)
    out += f'<rect x="0" y="1450" width="{W}" height="{H-1450}" fill="#2a2a3a" stroke="{OL}" stroke-width="6"/>'
    return out


def podium_fg():
    out = f'<path d="M300,1300 H780 L740,1700 H340 Z" fill="#6a4a36" stroke="{OL}" stroke-width="8"/>'
    out += f'<circle cx="540" cy="1460" r="60" fill="#e8c14a" stroke="{OL}" stroke-width="6"/>'
    for i, dx in enumerate((-90, -30, 30, 90)):
        out += f'<path d="M{540+dx},1300 L{540+dx*1.4},1180" stroke="{OL}" stroke-width="8"/><rect x="{540+dx*1.4-18}" y="1140" width="36" height="56" rx="16" fill="{["#d23b3b", "#4a86d9", "#2a2a34", "#e0a03a"][i]}" stroke="{OL}" stroke-width="5"/>'
    out += f'<rect x="760" y="300" width="260" height="90" rx="16" fill="#d23b3b" stroke="{OL}" stroke-width="6"/><text x="890" y="364" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="54" fill="#fff">AO VIVO</text>'
    return out


def gavel(x, y, s=1.0, rot=-30):
    return (f'<g transform="translate({x},{y}) scale({s}) rotate({rot})"><rect x="-20" y="-20" width="300" height="40" rx="14" fill="#8a5a36" stroke="{OL}" stroke-width="7"/>'
            f'<rect x="-120" y="-80" width="140" height="160" rx="24" fill="#6a4228" stroke="{OL}" stroke-width="8"/></g>')


def restaurant():
    out = wall("#a85a4a", 1300, "#8a4a3a") + floor("#5a3a2e", 1300)
    out += f'<circle cx="540" cy="200" r="40" fill="#ffd86a" stroke="{OL}" stroke-width="5"/><circle cx="540" cy="200" r="300" fill="#ffd86a" opacity="0.12"/>'
    out += f'<rect x="140" y="1300" width="800" height="60" rx="14" fill="#f8f4ec" stroke="{OL}" stroke-width="7"/><path d="M540,1360 V1600 M420,1600 H660" stroke="{OL}" stroke-width="14"/>'
    out += f'<rect x="510" y="1180" width="60" height="120" rx="10" fill="#f8f0dc" stroke="{OL}" stroke-width="5"/><path d="M540,1180 q-20,-40 0,-70 q20,30 0,70 Z" fill="#ffc93c" stroke="{OL}" stroke-width="4"/>'
    return out


def broken_heart(x, y, s=1.0):
    return (heart(x, y, s, "#e5566b") + f'<path d="M{x},{y-40*s} l-15,{25*s} l20,{15*s} l-15,{30*s}" fill="none" stroke="{OL}" stroke-width="{7*s:.0f}"/>')


def empty_street(dusk=True):
    out = (sky("#c87a5a", "#f0c08a") if dusk else sky("#0b0e24", "#22264e")) + buildings(1450, not dusk, 0.0, seed=71)
    out += f'<rect x="0" y="1450" width="{W}" height="{H-1450}" fill="#6a6a76" stroke="{OL}" stroke-width="5"/>'
    return out


def golden_city():
    return sky("#f6b06a", "#ffe6b0") + sun(540, 1150, 130) + buildings(1500, False, 0.0, seed=72) + f'<rect x="0" y="1500" width="{W}" height="{H-1500}" fill="#9a8a7a" stroke="{OL}" stroke-width="5"/>'


def bubbles_burst(n=10, seed=3):
    r = random.Random(seed)
    out = ""
    for _ in range(n):
        x = r.uniform(120, 960); y = r.uniform(300, 1300); s = r.uniform(0.5, 1.0)
        out += thought(x, y, "", 260 * s, 140 * s)
    return out


def courtroom():
    return (wall("#c89a6a", 1400, "#8a5a36") + flag_stripes(120, 300, 300, 200)
            + f'<rect x="80" y="1050" width="920" height="400" fill="#8a5a36" stroke="{OL}" stroke-width="6"/>'
            + f'<rect x="80" y="1050" width="920" height="40" fill="#6e4628" stroke="{OL}" stroke-width="5"/>' + floor("#7a5a40", 1450))


# desenhos novos (25/12/2026): substituem as versões acima, mesma assinatura
from comidas import icon_food
