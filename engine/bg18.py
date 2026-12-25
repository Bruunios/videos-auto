"""Cenários: Show de Truman, 100 anos no futuro, Your Name (originais)."""
import math, random
from bg17 import *
from chars import OL


# ---------- cidade-estúdio ----------
def dome_town(dome=True, sky_top="#8ad0f0", sky_bot="#e8f4fa"):
    out = sky(sky_top, sky_bot) + cloud(120, 380, 0.9) + cloud(640, 520, 0.7)
    out += sun(840, 260, 70, "#ffe27a")
    for i, x in enumerate((40, 300, 560, 820)):
        c = ["#f2c4a8", "#a8d0c8", "#f2e0a8", "#c8b8e0"][i]
        out += (f'<rect x="{x}" y="1080" width="220" height="320" fill="{c}" stroke="{OL}" stroke-width="7"/>'
                f'<path d="M{x-20},1080 L{x+110},960 L{x+240},1080 Z" fill="#c8504a" stroke="{OL}" stroke-width="7"/>'
                f'<rect x="{x+80}" y="1260" width="60" height="140" fill="#7a5236" stroke="{OL}" stroke-width="5"/>'
                f'<rect x="{x+30}" y="1130" width="50" height="50" fill="#bfe2f2" stroke="{OL}" stroke-width="5"/><rect x="{x+140}" y="1130" width="50" height="50" fill="#bfe2f2" stroke="{OL}" stroke-width="5"/>')
    out += f'<rect y="1400" width="{W}" height="{H-1400}" fill="#8ac058" stroke="{OL}" stroke-width="6"/>'
    out += f'<rect y="1460" width="{W}" height="120" fill="#7a7a84"/>'
    if dome:
        out += f'<path d="M-200,1460 Q540,-500 1280,1460" fill="none" stroke="#ffffff" stroke-width="10" opacity="0.5"/>'
        out += f'<path d="M-160,1460 Q540,-420 1240,1460" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.35"/>'
    return out


def spotlight(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-90" y="-70" width="180" height="140" rx="20" fill="#3a3a44" stroke="{OL}" stroke-width="7"/>'
            f'<circle cx="0" cy="0" r="52" fill="#fff6c8" stroke="{OL}" stroke-width="6"/><path d="M-40,-70 L-60,-120 M40,-70 L60,-120" stroke="{OL}" stroke-width="8"/>'
            f'<text x="0" y="110" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="34" fill="#f2c94c">SIRIUS</text></g>')


def control_room():
    out = wall("#1e2230", 1400) + floor("#14161e", 1400)
    for r in range(3):
        for c in range(3):
            x, y = 100 + c * 300, 260 + r * 240
            out += f'<rect x="{x}" y="{y}" width="260" height="200" fill="#2a4a6a" stroke="{OL}" stroke-width="6"/><circle cx="{x+130}" cy="{y+80}" r="34" fill="#f0c8a4"/><path d="M{x+80},{y+200} Q{x+130},{y+120} {x+180},{y+200} Z" fill="#8ab4d8"/>'
            out += f'<circle cx="{x+30}" cy="{y+28}" r="10" fill="#e5383b"/>'
    out += f'<rect x="40" y="1100" width="1000" height="80" fill="#3a3a48" stroke="{OL}" stroke-width="6"/>'
    for x in range(80, 1000, 70):
        out += f'<rect x="{x}" y="1120" width="40" height="30" rx="6" fill="{random.Random(x).choice(["#5ac87a", "#f2c94c", "#e5383b", "#5ab8e0"])}"/>'
    out += f'<text x="540" y="220" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="60" fill="#e5383b">● AO VIVO 24H</text>'
    return out


def viewers_tv():
    out = wall("#e8d8c0", 1400) + floor("#a8805a", 1400)
    out += tv(540, 820, 1.6)
    out += f'<rect x="80" y="1180" width="920" height="220" rx="60" fill="#c8504a" stroke="{OL}" stroke-width="7"/>'
    return out


def travel_agency():
    out = wall("#e8e0d0", 1400) + floor("#9a8a74", 1400)
    out += f'<rect x="140" y="320" width="380" height="520" fill="#9ad0f0" stroke="{OL}" stroke-width="7"/><path d="M160,800 L330,520 L500,800 Z" fill="#7ab85a"/><text x="330" y="420" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="44" fill="#fff" stroke="{OL}" stroke-width="6" paint-order="stroke">VIAJE!</text>'
    out += f'<rect x="580" y="320" width="380" height="520" fill="#2a2a44" stroke="{OL}" stroke-width="7"/><path d="M640,700 L770,420 L900,700 Z" fill="#f2c94c" opacity="0.9"/><text x="770" y="800" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="34" fill="#f2c94c">CUIDADO! RAIOS</text>'
    out += f'<rect x="80" y="1120" width="920" height="60" fill="#7a5236" stroke="{OL}" stroke-width="6"/><rect x="100" y="1180" width="880" height="220" fill="#8a6244" stroke="{OL}" stroke-width="6"/>'
    return out


def burning_road():
    out = sky("#e88a5a", "#f6c890") + f'<rect y="1300" width="{W}" height="{H-1300}" fill="#6a8a4a" stroke="{OL}" stroke-width="6"/>'
    out += f'<path d="M380,1300 L700,1300 L1080,{H} L0,{H} Z" fill="#5a5a64" stroke="{OL}" stroke-width="6"/>'
    out += flames(300, 1500, 1.2) + flames(800, 1520, 1.3) + smoke(200, 900, 1.6, "#4a3a3a") + smoke(760, 820, 1.4, "#4a3a3a")
    return out


def boat(x, y, s=1.0, sail=True):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += f'<path d="M-200,0 H200 L150,80 H-150 Z" fill="#f2ede0" stroke="{OL}" stroke-width="7"/><path d="M-200,0 H200" stroke="#3b6fc4" stroke-width="14"/>'
    if sail:
        g += f'<path d="M0,-10 V-360" stroke="#7a5236" stroke-width="14"/><path d="M10,-350 Q170,-180 10,-30 Z" fill="#f8f4ec" stroke="{OL}" stroke-width="6"/>'
    return g + "</g>"


def storm_sea(calm=False):
    out = sky("#2a3048", "#5a6478") if not calm else sky("#8ad0f0", "#e8f4fa")
    out += f'<rect y="1200" width="{W}" height="{H-1200}" fill="{"#2e4a62" if not calm else "#3d6f9e"}" stroke="{OL}" stroke-width="6"/>'
    if not calm:
        out += (f'<path d="M-50,1260 Q150,1000 320,1180 Q480,880 700,1150 Q880,900 1130,1180 V1400 H-50 Z" fill="#24405a" stroke="{OL}" stroke-width="7"/>'
                f'<path d="M120,1120 q60,-60 120,-20 M560,1000 q80,-60 150,-10" fill="none" stroke="#e8f4f8" stroke-width="14" stroke-linecap="round"/>')
    return out


def sky_wall(door=False):
    out = sky("#8ad0f0", "#e8f4fa") + cloud(100, 520, 1.0) + cloud(620, 780, 0.8)
    for y in range(0, H, 220):
        out += f'<path d="M0,{y} H{W}" stroke="#7ab0d0" stroke-width="3" opacity="0.6"/>'
    out += f'<rect y="1500" width="{W}" height="{H-1500}" fill="#3d6f9e" stroke="{OL}" stroke-width="6"/>'
    if door:
        for i in range(8):
            out += f'<rect x="{420 + i*30}" y="{1500 - i*50}" width="200" height="50" fill="#e8e4d8" stroke="{OL}" stroke-width="4"/>'
        out += (f'<rect x="620" y="900" width="200" height="300" fill="#2a2a34" stroke="{OL}" stroke-width="8"/>'
                f'<rect x="620" y="900" width="200" height="300" fill="#141418"/>'
                f'<text x="720" y="870" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="50" fill="#e5383b" stroke="{OL}" stroke-width="6" paint-order="stroke">SAÍDA</text>')
    return out


# ---------- futuro ----------
def flying_car(x, y, s=1.0, c="#5ab8e0"):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="150" ry="46" fill="{c}" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M-70,-20 Q0,-100 70,-20 Z" fill="#bfe6f6" stroke="{OL}" stroke-width="6"/>'
            f'<ellipse cx="-90" cy="40" rx="40" ry="10" fill="#9ae8ff" opacity="0.8"/><ellipse cx="90" cy="40" rx="40" ry="10" fill="#9ae8ff" opacity="0.8"/></g>')


def future_city(night=False):
    out = sky("#14183a", "#5a4a8a") if night else sky("#a8d8f0", "#f0e8f8")
    r = random.Random(11)
    x = -20
    while x < W:
        w = r.randint(120, 200); h = r.randint(700, 1300)
        c = r.choice(["#c8d4e8", "#b0c4dc", "#d8d0e8", "#a8bcd4"]) if not night else r.choice(["#2a3058", "#343a68", "#3a3460"])
        out += f'<path d="M{x},{1450} V{1450-h+60} Q{x+w/2},{1450-h-40} {x+w},{1450-h+60} V1450 Z" fill="{c}" stroke="{OL}" stroke-width="6"/>'
        for yy in range(1450 - h + 120, 1400, 90):
            out += f'<rect x="{x+20}" y="{yy}" width="{w-40}" height="20" rx="10" fill="{"#5ae8ff" if night else "#e8f8ff"}" opacity="0.8"/>'
        x += w + 16
    out += f'<rect y="1450" width="{W}" height="{H-1450}" fill="#8aa0b8" stroke="{OL}" stroke-width="6"/>'
    for i, (fx, fy) in enumerate(((240, 600), (760, 820), (420, 1050))):
        out += flying_car(fx, fy, 0.8, ["#e5566b", "#5ab8e0", "#f2c94c"][i])
    return out


def hud_eye():
    out = f'<rect width="{W}" height="{H}" fill="#0e1a2a"/>'
    out += f'<ellipse cx="540" cy="900" rx="420" ry="230" fill="#f8f4ec" stroke="{OL}" stroke-width="10"/><circle cx="540" cy="900" r="170" fill="#4a7fbf"/><circle cx="540" cy="900" r="80" fill="#0a0a14"/>'
    out += f'<circle cx="540" cy="900" r="210" fill="none" stroke="#5ae8ff" stroke-width="8" stroke-dasharray="30 20"/>'
    out += (f'<rect x="120" y="480" width="300" height="90" rx="14" fill="#5ae8ff" opacity="0.25" stroke="#5ae8ff" stroke-width="4"/>'
            f'<text x="270" y="540" text-anchor="middle" font-family="DejaVu Sans Mono" font-weight="700" font-size="40" fill="#5ae8ff">2126 · 09:41</text>'
            f'<rect x="640" y="1240" width="320" height="90" rx="14" fill="#5ae8ff" opacity="0.25" stroke="#5ae8ff" stroke-width="4"/>'
            f'<text x="800" y="1300" text-anchor="middle" font-family="DejaVu Sans Mono" font-weight="700" font-size="40" fill="#5ae8ff">MENSAGEM: 3</text>')
    return out


def flooded_city():
    out = sky("#9ab8c8", "#d8e4e8")
    for i, x in enumerate((60, 330, 600, 860)):
        h = [700, 900, 600, 800][i]
        out += f'<rect x="{x}" y="{1400-h}" width="180" height="{h}" fill="#8a96a8" stroke="{OL}" stroke-width="6"/>'
    out += f'<rect y="1050" width="{W}" height="{H-1050}" fill="#4a7a9a" opacity="0.92" stroke="{OL}" stroke-width="6"/>'
    for y in range(1100, H, 90):
        out += f'<path d="M{100 + y % 180},{y} h200 M{640 - y % 180},{y+30} h200" stroke="#7aa8c4" stroke-width="6" stroke-linecap="round"/>'
    return out


def food_printer():
    out = wall("#e8ecf4", 1400) + floor("#c8d0dc", 1400)
    out += (f'<rect x="300" y="500" width="480" height="640" rx="40" fill="#d8dce8" stroke="{OL}" stroke-width="8"/>'
            f'<rect x="350" y="560" width="380" height="380" rx="20" fill="#1e2a3a" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="420" y="760" width="240" height="40" rx="10" fill="#e8b860"/><path d="M540,600 V740" stroke="#5ae8ff" stroke-width="10"/>'
            f'<circle cx="540" cy="1040" r="40" fill="#5ac87a" stroke="{OL}" stroke-width="6"/>'
            f'<text x="540" y="470" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="48" fill="#3a3a48">IMPRESSORA DE COMIDA</text>')
    out += f'<rect x="100" y="1180" width="880" height="40" fill="#b0b8c8" stroke="{OL}" stroke-width="6"/>'
    return out


def robot(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-70" y="-300" width="140" height="120" rx="30" fill="#d8dce8" stroke="{OL}" stroke-width="7"/>'
            f'<circle cx="-30" cy="-240" r="18" fill="#5ae8ff"/><circle cx="30" cy="-240" r="18" fill="#5ae8ff"/><path d="M0,-300 V-340" stroke="{OL}" stroke-width="6"/><circle cx="0" cy="-350" r="12" fill="#e5383b"/>'
            f'<rect x="-90" y="-170" width="180" height="170" rx="30" fill="#c0c6d6" stroke="{OL}" stroke-width="7"/>'
            f'<rect x="-140" y="-160" width="40" height="130" rx="20" fill="#c0c6d6" stroke="{OL}" stroke-width="6"/><rect x="100" y="-160" width="40" height="130" rx="20" fill="#c0c6d6" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="-70" y="0" width="50" height="90" fill="#9aa4b8" stroke="{OL}" stroke-width="6"/><rect x="20" y="0" width="50" height="90" fill="#9aa4b8" stroke="{OL}" stroke-width="6"/></g>')


def museum_money():
    out = wall("#2a2632", 1400) + floor("#1e1a24", 1400)
    out += f'<rect x="300" y="1000" width="480" height="400" fill="#4a4250" stroke="{OL}" stroke-width="7"/>'
    out += f'<rect x="320" y="560" width="440" height="440" fill="#bfe6f6" fill-opacity="0.18" stroke="#e8f4f8" stroke-width="8"/>'
    out += bill(540, 800, -10, 1.6)
    out += f'<path d="M540,0 L300,1000 H780 Z" fill="#fff6c8" opacity="0.08"/>'
    out += f'<rect x="380" y="1080" width="320" height="70" fill="#e8d8b0" stroke="{OL}" stroke-width="4"/><text x="540" y="1128" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="36" fill="#3a3440">DINHEIRO · 2026</text>'
    return out


def id_error():
    out = f'<rect width="{W}" height="{H}" fill="#0e1420"/>'
    out += (f'<rect x="120" y="560" width="840" height="640" rx="30" fill="#1e2a3a" stroke="#e5383b" stroke-width="10"/>'
            f'<circle cx="540" cy="760" r="90" fill="#2a3a4a" stroke="#e5383b" stroke-width="8"/><text x="540" y="795" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="110" fill="#e5383b">?</text>'
            f'<text x="540" y="980" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="58" fill="#f8f4ec">PESSOA</text>'
            f'<text x="540" y="1070" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="58" fill="#e5383b">NÃO ENCONTRADA</text>')
    return out


def memory_glow():
    out = f'<rect width="{W}" height="{H}" fill="#1a1428"/>'
    r = random.Random(5)
    for i in range(7):
        x, y = r.randint(140, 940), r.randint(380, 1300)
        out += (f'<g transform="rotate({r.randint(-12, 12)} {x} {y})"><rect x="{x-110}" y="{y-80}" width="220" height="160" fill="#fff" stroke="{OL}" stroke-width="5"/>'
                f'<rect x="{x-96}" y="{y-66}" width="192" height="104" fill="{r.choice(["#e8b860", "#7ab8e0", "#e88a9a", "#7ac08a"])}"/></g>')
    out += f'<circle cx="540" cy="900" r="460" fill="#ffd88a" opacity="0.12"/>'
    return out


# ---------- Your Name ----------
def lake_town(dusk=False):
    out = sky("#f2a86a", "#f8d8a8") if dusk else sky("#9ad0f0", "#e8f4fa")
    out += f'<path d="M-50,1050 L200,700 L420,980 L640,620 L900,960 L1130,760 V1150 H-50 Z" fill="#5a8a5a" stroke="{OL}" stroke-width="7"/>'
    out += f'<ellipse cx="540" cy="1260" rx="520" ry="150" fill="#5a9ac8" stroke="{OL}" stroke-width="7"/>'
    for i, x in enumerate((80, 240, 760, 900)):
        out += f'<rect x="{x}" y="1380" width="140" height="110" fill="#e8dcc4" stroke="{OL}" stroke-width="5"/><path d="M{x-14},1380 L{x+70},1320 L{x+154},1380 Z" fill="#4a5a7a" stroke="{OL}" stroke-width="5"/>'
    out += f'<rect y="1490" width="{W}" height="{H-1490}" fill="#7aa05a" stroke="{OL}" stroke-width="6"/>'
    return out


def tokyo_modern(night=False):
    out = sky("#14183a", "#3a3a6a") if night else sky("#a8cce0", "#e8f0f0")
    r = random.Random(21)
    x = -10
    while x < W:
        w = r.randint(130, 210); h = r.randint(600, 1150)
        c = r.choice(["#8a96a8", "#a8b0bc", "#7a8698"]) if not night else r.choice(["#2a2e48", "#323650"])
        out += f'<rect x="{x}" y="{1400-h}" width="{w}" height="{h}" fill="{c}" stroke="{OL}" stroke-width="6"/>'
        for yy in range(1400 - h + 40, 1360, 64):
            for xx in range(x + 18, x + w - 28, 42):
                out += f'<rect x="{xx}" y="{yy}" width="24" height="34" fill="{"#ffe27a" if night and r.random() < 0.5 else "#d8ecf4"}" stroke="{OL}" stroke-width="2"/>'
        x += w + 8
    out += f'<rect y="1400" width="{W}" height="{H-1400}" fill="#4a4a54" stroke="{OL}" stroke-width="6"/>'
    out += "".join(f'<rect x="{x}" y="1520" width="70" height="200" fill="#e8e0c8"/>' for x in range(30, W, 140))
    return out


def phone_notes(lines):
    out = f'<rect width="{W}" height="{H}" fill="#e9d8c0"/>'
    out += (f'<rect x="190" y="300" width="700" height="1240" rx="70" fill="#2a2a34" stroke="{OL}" stroke-width="10"/>'
            f'<rect x="220" y="370" width="640" height="1100" rx="26" fill="#fffbe8"/>'
            f'<text x="260" y="450" font-family="Poppins" font-weight="700" font-size="40" fill="#b8323a">NOTAS</text>')
    for i, t in enumerate(lines):
        out += f'<text x="260" y="{560 + i*100}" font-family="Poppins" font-weight="700" font-size="44" fill="#2a2a44">{t}</text><path d="M250,{580 + i*100} H830" stroke="#e8dcc0" stroke-width="3"/>'
    return out


def comet_sky(split=False, night=True):
    out = sky("#141a3a", "#4a3a6a") if night else sky("#f2a86a", "#f8d8a8")
    out += stars(60, 1000, 4) if night else ""
    out += f'<path d="M1100,120 L560,760" stroke="#bfe6ff" stroke-width="40" stroke-linecap="round" opacity="0.5"/><circle cx="560" cy="760" r="34" fill="#f8f4ff"/>'
    if split:
        out += f'<path d="M620,690 L300,1180" stroke="#ff9a6a" stroke-width="26" stroke-linecap="round" opacity="0.8"/><circle cx="300" cy="1180" r="26" fill="#ffd0a8"/>'
    out += f'<path d="M-50,1500 L250,1250 L520,1450 L780,1200 L1130,1480 V{H} H-50 Z" fill="#1e2a3a" stroke="{OL}" stroke-width="6"/>'
    return out


def crater():
    out = sky("#a8b8c8", "#e0e4e8")
    out += f'<path d="M-50,1050 L250,780 L520,980 L800,720 L1130,980 V1200 H-50 Z" fill="#6a7a6a" stroke="{OL}" stroke-width="7"/>'
    out += f'<ellipse cx="540" cy="1360" rx="560" ry="230" fill="#5a6a5a" stroke="{OL}" stroke-width="7"/><ellipse cx="540" cy="1380" rx="440" ry="160" fill="#4a8ab0" stroke="{OL}" stroke-width="6"/>'
    out += f'<rect y="1600" width="{W}" height="{H-1600}" fill="#7a8a6a"/>'
    for x in (120, 900):
        out += f'<rect x="{x}" y="1560" width="60" height="60" fill="#5a4a3a" opacity="0.8" transform="rotate(20 {x} 1590)"/>'
    return out


def shrine():
    out = sky("#8ab0c8", "#e0e8e8") + f'<path d="M-50,1400 Q540,900 1130,1400 V{H} H-50 Z" fill="#7a8a6a" stroke="{OL}" stroke-width="7"/>'
    out += (f'<rect x="300" y="900" width="40" height="420" fill="#c8423a" stroke="{OL}" stroke-width="6"/><rect x="740" y="900" width="40" height="420" fill="#c8423a" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M220,880 Q540,820 860,880 L860,920 Q540,860 220,920 Z" fill="#c8423a" stroke="{OL}" stroke-width="6"/><rect x="270" y="960" width="540" height="30" fill="#c8423a" stroke="{OL}" stroke-width="5"/>')
    out += f'<rect x="460" y="1220" width="160" height="100" fill="#8a7a6a" stroke="{OL}" stroke-width="6"/><circle cx="540" cy="1200" r="30" fill="#f2ede0" stroke="{OL}" stroke-width="5"/>'
    return out


def stairs_city():
    out = tokyo_modern()
    for i in range(10):
        y = 1300 + i * 62
        out += f'<rect x="{-40}" y="{y}" width="{W+80}" height="62" fill="#c8c4bc" stroke="{OL}" stroke-width="4"/>'
    out += f'<path d="M60,1300 V{H} M1020,1300 V{H}" stroke="#7a7a84" stroke-width="16"/>'
    return out


def red_thread(x1, y1, x2, y2):
    return f'<path d="M{x1},{y1} Q{(x1+x2)/2},{min(y1,y2)-260} {x2},{y2}" fill="none" stroke="#e5383b" stroke-width="10" stroke-linecap="round"/>'


# desenhos novos (25/12/2026): substituem as versões acima, mesma assinatura
from bichos import flying_car
