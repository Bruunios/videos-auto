"""Cenários do resumo (originais)."""
import math, random
from bg10 import *
from chars import OL


def empty_plate():
    return (f'<rect width="{W}" height="{H}" fill="#1e1a24"/>'
            + f'<rect x="0" y="1200" width="{W}" height="{H-1200}" fill="#5a3a2e" stroke="{OL}" stroke-width="6"/>'
            + f'<ellipse cx="540" cy="1260" rx="360" ry="90" fill="#f8f4ec" stroke="{OL}" stroke-width="9"/><ellipse cx="540" cy="1250" rx="250" ry="56" fill="#e8e4dc"/>'
            + f'<path d="M140,1280 V1100 M120,1100 V1160 M160,1100 V1160 M940,1280 L940,1100 Q990,1150 940,1200" fill="none" stroke="#c8ccd4" stroke-width="14" stroke-linecap="round"/>')


def library():
    out = wall("#c8a87a", 1400) + floor("#8a6a4a", 1400)
    for row in range(4):
        y = 260 + row * 260
        out += f'<rect x="40" y="{y}" width="1000" height="24" fill="#6a4a36" stroke="{OL}" stroke-width="5"/>'
        r = random.Random(row)
        x = 60
        while x < 1010:
            w = r.uniform(30, 60)
            out += f'<rect x="{x:.0f}" y="{y-180}" width="{w:.0f}" height="180" fill="{r.choice(["#b8323a", "#3a6aa8", "#4a8a4a", "#e0a03a", "#7a4a8a"])}" stroke="{OL}" stroke-width="4"/>'
            x += w + 4
    return out


def book_hand(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-200,-120 Q0,-80 0,-60 Q0,-80 200,-120 V120 Q0,150 0,160 Q0,150 -200,120 Z" fill="#f8f4ec" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M0,-60 V160" stroke="{OL}" stroke-width="5"/>' + "".join(f'<path d="M-170,{-60+k*40} H-30 M30,{-60+k*40} H170" stroke="#c8c0b0" stroke-width="7"/>' for k in range(5)) + '</g>')


def night_street_date():
    return (sky("#1a1e3a", "#4a3a6a") + moon(820, 320) + stars(40, 700)
            + buildings(1450, True, 0.6, seed=81) + f'<rect x="0" y="1450" width="{W}" height="{H-1450}" fill="#2a2a3a" stroke="{OL}" stroke-width="5"/>'
            + "".join(f'<path d="M{x},1450 V900" stroke="#3a3a4a" stroke-width="16"/><circle cx="{x}" cy="890" r="30" fill="#ffd86a" stroke="{OL}" stroke-width="5"/><circle cx="{x}" cy="890" r="120" fill="#ffd86a" opacity="0.15"/>' for x in (120, 960)))


def red_eye(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="260" ry="150" fill="#14101a" stroke="{OL}" stroke-width="10"/>'
            f'<circle cx="0" cy="0" r="110" fill="#e02a2a"/><circle cx="0" cy="0" r="46" fill="#14101a"/><circle cx="-30" cy="-36" r="18" fill="#fff"/>'
            + "".join(f'<path d="M{150+k*20},{-30+k*30} q30,10 60,0" fill="none" stroke="#e02a2a" stroke-width="6"/>' for k in range(3)) + '</g>')


def construction(falling=False):
    out = sky("#1a1e3a", "#3a3a5a") + stars(30, 600)
    out += f'<path d="M760,{H} V200 M940,{H} V200 M760,200 H940" stroke="#c8a040" stroke-width="20"/>'
    out += "".join(f'<path d="M760,{y} L940,{y+200} M940,{y} L760,{y+200}" stroke="#c8a040" stroke-width="10"/>' for y in range(200, H, 200))
    out += f'<path d="M940,240 H{W} M200,240 H760" stroke="#c8a040" stroke-width="18"/><path d="M300,240 V600" stroke="#3a3e4a" stroke-width="6"/>'
    out += f'<rect x="0" y="1550" width="{W}" height="{H-1550}" fill="#3a3a46" stroke="{OL}" stroke-width="5"/>'
    return out


def beam(w=700, rot=0):
    return f'<g transform="rotate({rot} {w/2} 60)"><rect x="0" y="20" width="{w}" height="80" fill="#9a9aa8" stroke="{OL}" stroke-width="8"/><path d="M0,40 H{w} M0,80 H{w}" stroke="#7a7a86" stroke-width="5"/></g>'


def surgery():
    out = wall("#bfe0dc", 1400) + floor("#d8e0e0", 1400)
    out += f'<rect x="140" y="1200" width="800" height="90" rx="16" fill="#f8f8f4" stroke="{OL}" stroke-width="7"/>'
    out += f'<path d="M540,0 V200" stroke="{OL}" stroke-width="8"/><ellipse cx="540" cy="240" rx="220" ry="60" fill="#e8ecf0" stroke="{OL}" stroke-width="8"/><ellipse cx="540" cy="250" rx="180" ry="30" fill="#fff8d0"/>'
    out += f'<path d="M320,300 L140,1200 H940 L760,300 Z" fill="#fff8d0" opacity="0.15"/>'
    out += f'<rect x="800" y="700" width="220" height="170" rx="14" fill="#1a2a2a" stroke="{OL}" stroke-width="7"/><path d="M820,790 h40 l15,-40 l20,80 l15,-40 h30 l12,-24 l12,24 h40" fill="none" stroke="#6ae06a" stroke-width="6"/>'
    return out


def gross_plate():
    return (f'<rect width="{W}" height="{H}" fill="#2a3a2a"/>' + f'<rect x="0" y="1200" width="{W}" height="{H-1200}" fill="#5a3a2e" stroke="{OL}" stroke-width="6"/>'
            + f'<ellipse cx="540" cy="1250" rx="360" ry="90" fill="#f8f4ec" stroke="{OL}" stroke-width="9"/>'
            + f'<path d="M380,1240 q60,-60 140,-20 q80,-50 140,10 q-60,40 -140,30 q-80,20 -140,-20 Z" fill="#7a8a4a" stroke="{OL}" stroke-width="6"/>'
            + "".join(f'<g transform="translate({x},{y})"><ellipse rx="14" ry="9" fill="#2a2230"/><ellipse cx="-8" cy="-10" rx="10" ry="6" fill="#c8e0f0" opacity="0.8"/><ellipse cx="8" cy="-10" rx="10" ry="6" fill="#c8e0f0" opacity="0.8"/></g>' for x, y in ((420, 1080), (640, 1040), (560, 1140))))


def split_face_bg():
    return (f'<rect width="540" height="{H}" fill="#f3e3c8"/><rect x="540" y="0" width="540" height="{H}" fill="#2a1418"/>'
            + f'<path d="M540,0 V{H}" stroke="{OL}" stroke-width="10"/>')


def cafe():
    out = wall("#8a5a3a", 1300, "#6a4228") + floor("#5a3a26", 1300)
    out += f'<rect x="0" y="1120" width="{W}" height="60" fill="#a87a4a" stroke="{OL}" stroke-width="7"/><rect x="0" y="1180" width="{W}" height="120" fill="#7a4a2a" stroke="{OL}" stroke-width="6"/>'
    out += "".join(f'<path d="M{x},0 V180" stroke="{OL}" stroke-width="5"/><path d="M{x-60},180 H{x+60} L{x+40},240 H{x-40} Z" fill="#e0a03a" stroke="{OL}" stroke-width="5"/><circle cx="{x}" cy="250" r="140" fill="#ffd86a" opacity="0.12"/>' for x in (220, 540, 860))
    out += f'<rect x="360" y="420" width="360" height="200" rx="10" fill="#3a2a20" stroke="{OL}" stroke-width="7"/><text x="540" y="545" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="70" fill="#f8e8c8">CAFÉ</text>'
    return out


def coffee_cup(x, y, s=1.0):
    return coffee(x, y, s, True)


def hunters_bg():
    out = sky("#1a1e2a", "#3a4050") + buildings(1450, True, 0.3, seed=82) + f'<rect x="0" y="1450" width="{W}" height="{H-1450}" fill="#2a2a34" stroke="{OL}" stroke-width="5"/>'
    out += "".join(f'<path d="M{x},0 L{x-200},{H} H{x+200} Z" fill="#cfe0ff" opacity="0.08"/>' for x in (300, 800))
    return out


def briefcase(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-80" y="-60" width="160" height="120" rx="12" fill="#5a5e6e" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-30,-60 V-84 H30 V-60" fill="none" stroke="{OL}" stroke-width="8"/><rect x="-14" y="-10" width="28" height="18" fill="#e8c14a" stroke="{OL}" stroke-width="3"/></g>')


def rain_street():
    return sky("#2a3040", "#5a6070") + buildings(1450, True, 0.2, seed=83) + f'<rect x="0" y="1450" width="{W}" height="{H-1450}" fill="#3a3e4a" stroke="{OL}" stroke-width="5"/>'


def dark_room():
    out = f'<rect width="{W}" height="{H}" fill="#0a0a0e"/>'
    out += f'<path d="M540,0 V260" stroke="#3a3a46" stroke-width="6"/><path d="M440,260 H640 L600,320 H480 Z" fill="#5a5a66" stroke="{OL}" stroke-width="5"/>'
    out += f'<path d="M480,320 L140,1700 H940 L600,320 Z" fill="#fff8d0" opacity="0.14"/>'
    out += f'<rect x="0" y="1650" width="{W}" height="{H-1650}" fill="#14141c"/>'
    out += f'<path d="M400,1700 V1300 H680 V1700 M400,1450 H680" fill="none" stroke="#3a3a46" stroke-width="18"/>'
    return out


def countdown(nums, c="#e02a2a"):
    return (f'<rect width="{W}" height="{H}" fill="#0a0a0e"/>'
            + "".join(f'<text x="540" y="{560+i*420}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{(280 if len(str(n)) <= 4 else 170)-i*30}" fill="{c}" opacity="{1-i*0.3:.2f}">{n}</text>' for i, n in enumerate(nums)))


def mask_original(x, y, s=1.0):
    """máscara original: lisa, escura, um único recorte em forma de meia-lua"""
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-200,-260 Q0,-330 200,-260 Q240,0 150,200 Q0,300 -150,200 Q-240,0 -200,-260 Z" fill="#1e1e26" stroke="#5a5a6a" stroke-width="10"/>'
            f'<path d="M30,-90 Q110,-150 170,-70 Q110,-110 30,-90 Z" fill="#e02a2a" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-160,40 Q0,90 160,40" fill="none" stroke="#3a3a46" stroke-width="10"/></g>')


def white_storm():
    out = f'<rect width="{W}" height="{H}" fill="#e8e8ec"/>'
    for k in range(18):
        a = k / 18 * 2 * math.pi
        out += f'<path d="M540,900 L{540+math.cos(a)*1200:.0f},{900+math.sin(a)*1200:.0f}" stroke="#ffffff" stroke-width="40" opacity="0.6"/>'
    return out


def glass_crack():
    out = f'<rect width="{W}" height="{H}" fill="#14141c"/>'
    for k in range(14):
        a = k / 14 * 2 * math.pi
        out += f'<path d="M540,960 L{540+math.cos(a)*900:.0f},{960+math.sin(a)*900:.0f}" stroke="#d8dce4" stroke-width="6"/>'
    for r in (160, 340, 560):
        out += f'<circle cx="540" cy="960" r="{r}" fill="none" stroke="#d8dce4" stroke-width="4" stroke-dasharray="30 40"/>'
    return out


