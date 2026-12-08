"""Cenários e props do resumo (personagens e cenas originais)."""
import math, random
from bg2 import *
from chars import OL


def apartment(night=False):
    c = "#2a2a44" if night else "#e8dcc4"
    out = wall(c, 1400) + window(660, 340, 280, 320, night=night) + floor("#8a6a50" if not night else "#3a3040", 1400)
    out += f'<rect x="80" y="1100" width="460" height="40" rx="8" fill="#7a5236" stroke="{OL}" stroke-width="6"/><path d="M120,1140 V1400 M500,1140 V1400" stroke="{OL}" stroke-width="14"/>'
    r = random.Random(3)
    for k in range(7):
        x = r.uniform(100, 980); y = r.uniform(1450, 1800); rot = r.uniform(-30, 30)
        out += f'<g transform="rotate({rot:.0f} {x:.0f} {y:.0f})"><rect x="{x-50:.0f}" y="{y-35:.0f}" width="100" height="70" fill="#f8f4ec" stroke="{OL}" stroke-width="4"/><path d="M{x-35:.0f},{y-15:.0f} h70 M{x-35:.0f},{y+5:.0f} h50" stroke="#b0a890" stroke-width="5"/></g>'
    out += f'<rect x="160" y="1040" width="140" height="60" fill="#f8f4ec" stroke="{OL}" stroke-width="4"/><rect x="330" y="1050" width="120" height="50" fill="#f8f4ec" stroke="{OL}" stroke-width="4"/>'
    return out


def stamp_rejected(x=540, y=780):
    return (f'<g transform="rotate(-14 {x} {y})"><rect x="{x-300}" y="{y-110}" width="600" height="220" rx="20" fill="none" stroke="#d23b3b" stroke-width="16"/>'
            f'<text x="{x}" y="{y+45}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="130" fill="#d23b3b">RECUSADO</text></g>')


def manga_pages():
    return (f'<rect width="{W}" height="{H}" fill="#e8dcc4"/>'
            + "".join(f'<g transform="rotate({r} 540 900)"><rect x="240" y="440" width="600" height="840" fill="#fbf8f0" stroke="{OL}" stroke-width="8"/>'
                      f'<rect x="290" y="490" width="240" height="300" fill="none" stroke="{OL}" stroke-width="6"/><rect x="550" y="490" width="240" height="300" fill="none" stroke="{OL}" stroke-width="6"/>'
                      f'<rect x="290" y="810" width="500" height="420" fill="none" stroke="{OL}" stroke-width="6"/></g>' for r in (-10, 6, -2)))


def motorbike(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle cx="-150" cy="0" r="70" fill="#2a2230" stroke="{OL}" stroke-width="6"/><circle cx="-150" cy="0" r="28" fill="#9a9aa8"/>'
            f'<circle cx="160" cy="0" r="70" fill="#2a2230" stroke="{OL}" stroke-width="6"/><circle cx="160" cy="0" r="28" fill="#9a9aa8"/>'
            f'<path d="M-180,-40 Q-100,-140 40,-120 L140,-60 L200,-60 L190,-20 L-120,-20 Z" fill="#e06a3a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="-260" y="-200" width="170" height="130" rx="10" fill="#f3ead8" stroke="{OL}" stroke-width="6"/>'
            f'<text x="-175" y="-120" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="40" fill="#d23b3b">PIZZA</text></g>')


def truck(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-300" y="-320" width="420" height="300" rx="12" fill="#e8e0d0" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M120,-260 H250 L320,-160 V-20 H120 Z" fill="#4a78b8" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M150,-240 H240 L290,-170 H150 Z" fill="#bfe2f2" stroke="{OL}" stroke-width="5"/>'
            f'<circle cx="-200" cy="0" r="60" fill="#2a2230" stroke="{OL}" stroke-width="6"/><circle cx="220" cy="0" r="60" fill="#2a2230" stroke="{OL}" stroke-width="6"/>'
            f'<circle cx="310" cy="-60" r="18" fill="#ffe08a" stroke="{OL}" stroke-width="4"/></g>')


def street(t="day"):
    if t == "day":
        s = sky("#9cd0ee", "#e8f4f8") + cloud(100, 260) + cloud(620, 380, 0.8)
    elif t == "dusk":
        s = sky("#e98a5a", "#f6c48a")
    else:
        s = sky("#0b0e24", "#22264e") + stars(40, 700)
    return (s + buildings(1300, t == "night", 0.5 if t == "night" else 0.05, seed=12)
            + f'<rect x="0" y="1300" width="{W}" height="{H-1300}" fill="{"#7a7a86" if t != "night" else "#2e2e3a"}" stroke="{OL}" stroke-width="5"/>'
            + "".join(f'<rect x="{x}" y="1600" width="110" height="18" fill="#f3ead8" opacity="0.7"/>' for x in range(20, W, 200)))


def parking():
    return (sky("#e9a06a", "#f6d4a0") + f'<rect x="60" y="600" width="960" height="560" fill="#d8c8b0" stroke="{OL}" stroke-width="6"/>'
            + f'<text x="540" y="720" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="90" fill="#c0504d">MERCADO</text>'
            + "".join(f'<rect x="{x}" y="800" width="180" height="200" fill="#cfeaf6" stroke="{OL}" stroke-width="5"/>' for x in (120, 450, 780))
            + f'<rect x="0" y="1160" width="{W}" height="{H-1160}" fill="#7a7a86" stroke="{OL}" stroke-width="5"/>'
            + "".join(f'<path d="M{x},1300 L{x-60},{H}" stroke="#f3ead8" stroke-width="10"/>' for x in range(100, W, 260))
            + f'<g transform="translate(830,1360)"><rect x="-150" y="-110" width="300" height="110" rx="30" fill="#5a6a8a" stroke="{OL}" stroke-width="6"/><circle cx="-90" cy="0" r="38" fill="#2a2230"/><circle cx="90" cy="0" r="38" fill="#2a2230"/></g>')


def news_card(title="CRIANÇAS DESAPARECIDAS", year="1988"):
    return (f'<rect width="{W}" height="{H}" fill="#2a2430"/>'
            f'<g transform="rotate(-4 540 900)"><rect x="140" y="380" width="800" height="1060" fill="#e8dcc0" stroke="{OL}" stroke-width="8"/>'
            f'<text x="540" y="490" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="54" fill="{OL}">JORNAL DA CIDADE · {year}</text>'
            f'<path d="M180,520 H900" stroke="{OL}" stroke-width="5"/>'
            f'<text x="540" y="640" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="84" fill="#9a2a2a">{title.split()[0]}</text>'
            f'<text x="540" y="740" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="84" fill="#9a2a2a">{" ".join(title.split()[1:])}</text>'
            + "".join(f'<rect x="{x}" y="800" width="200" height="240" fill="#bfb49a" stroke="{OL}" stroke-width="4"/><circle cx="{x+100}" cy="880" r="50" fill="#9a8e74"/>' for x in (190, 440, 690))
            + "".join(f'<path d="M190,{1100+k*50} H890" stroke="#a89e86" stroke-width="12"/>' for k in range(6)) + '</g>')


def door_scene():
    return (wall("#3a3448", 1400) + f'<rect x="300" y="420" width="480" height="980" fill="#1a1622" stroke="{OL}" stroke-width="8"/>'
            + f'<path d="M780,420 L960,500 V1460 L780,1400 Z" fill="#8a6a50" stroke="{OL}" stroke-width="7"/><circle cx="920" cy="980" r="16" fill="#e8c14a" stroke="{OL}" stroke-width="4"/>'
            + f'<path d="M300,1400 L120,{H} H960 L780,1400 Z" fill="#fff2b0" opacity="0.12"/>' + floor("#2e2838", 1400))


def body_silhouette():
    return f'<g opacity="0.92"><ellipse cx="560" cy="1640" rx="300" ry="70" fill="#14121e"/><circle cx="280" cy="1610" r="70" fill="#14121e"/></g>'


def calendar_card(year, sub=""):
    return (f'<rect width="{W}" height="{H}" fill="#1a2440"/>' + stars(40, H, 21)
            + f'<rect x="240" y="480" width="600" height="700" rx="30" fill="#f8f4ec" stroke="{OL}" stroke-width="10"/>'
            + f'<rect x="240" y="480" width="600" height="170" rx="30" fill="#d23b3b" stroke="{OL}" stroke-width="10"/>'
            + "".join(f'<circle cx="{x}" cy="480" r="22" fill="#4a4a5a" stroke="{OL}" stroke-width="5"/>' for x in (360, 720))
            + f'<text x="540" y="980" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="200" fill="{OL}">{year}</text>'
            + f'<text x="540" y="1100" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="60" fill="#d23b3b">{sub}</text>')


def snowy_school():
    return (sky("#9ab0c8", "#e8eef4") + f'<rect x="120" y="680" width="840" height="720" fill="#d8c8a8" stroke="{OL}" stroke-width="6"/>'
            + f'<path d="M80,690 L540,470 L1000,690 Z" fill="#f4f8fb" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            + "".join(f'<rect x="{x}" y="{y}" width="120" height="120" fill="#cfeaf6" stroke="{OL}" stroke-width="5"/>' for x in (180, 400, 560, 780) for y in (760, 980))
            + f'<rect x="0" y="1400" width="{W}" height="{H-1400}" fill="#f4f8fb" stroke="{OL}" stroke-width="5"/>'
            + f'<path d="M120,1400 V1100 M420,1400 V1100 M100,1100 H440" stroke="#7a6a5a" stroke-width="14"/>'
            + f'<path d="M210,1100 V1300 M330,1100 V1300" stroke="#9a8a7a" stroke-width="5"/><rect x="190" y="1300" width="160" height="22" fill="#7a5236" stroke="{OL}" stroke-width="4"/>')


def xmas_tree_hill():
    out = sky("#0b0e24", "#1e2a50") + stars(90, 1100, 22)
    out += f'<path d="M0,1500 Q540,1150 {W},1500 V{H} H0 Z" fill="#e8f0f8" stroke="{OL}" stroke-width="6"/>'
    out += f'<circle cx="540" cy="900" r="420" fill="#ffd86a" opacity="0.10"/>'
    out += f'<path d="M540,380 L760,820 L680,820 L860,1180 L220,1180 L400,820 L320,820 Z" fill="#2e6a4a" stroke="{OL}" stroke-width="8" stroke-linejoin="round"/>'
    out += f'<rect x="500" y="1180" width="80" height="120" fill="#6a4a36" stroke="{OL}" stroke-width="6"/>'
    r = random.Random(4)
    for _ in range(26):
        yy = r.uniform(520, 1150); half = (yy - 380) * 0.5
        xx = 540 + r.uniform(-half, half) * 0.8
        out += f'<circle cx="{xx:.0f}" cy="{yy:.0f}" r="13" fill="{r.choice(["#ffd86a", "#e5566b", "#7ac4e0", "#fff"])}" stroke="{OL}" stroke-width="3"/>'
    out += f'<path d="M540,330 l18,40 44,4 -34,30 10,44 -38,-22 -38,22 10,-44 -34,-30 44,-4 Z" fill="#ffd86a" stroke="{OL}" stroke-width="5"/>'
    return out


def classroom(empty_desk=True):
    out = wall("#e0d4b8", 1400) + f'<rect x="120" y="260" width="840" height="400" fill="#2e4a3a" stroke="{OL}" stroke-width="10"/>'
    out += f'<rect x="0" y="1400" width="{W}" height="{H-1400}" fill="#a8845e" stroke="{OL}" stroke-width="5"/>'
    for x in (80, 420, 760):
        out += f'<rect x="{x}" y="1260" width="250" height="40" fill="#c89a6a" stroke="{OL}" stroke-width="6"/><path d="M{x+20},1300 V1480 M{x+230},1300 V1480" stroke="{OL}" stroke-width="10"/>'
    return out


def house_fire():
    return (sky("#140c1e", "#4a1e2a") + house(240, 1000, 600, 460, "#c8b49a", "#6a3a3a", "#3a2a26")
            + "".join(f'<path d="M{x},{y} q-40,-90 0,-180 q20,60 50,20 q30,90 -20,160 Z" fill="#ff8a3d" stroke="{OL}" stroke-width="5"/>' for x, y in ((330, 980), (520, 900), (720, 980), (620, 1120)))
            + "".join(f'<path d="M{x},{y} q-20,-50 0,-100 q15,40 30,10 q15,50 -15,90 Z" fill="#ffe27a"/>' for x, y in ((345, 975), (535, 895), (735, 975)))
            + smoke(200, 400, 1.5, "#3a2a34", 0.8) + ground("#2e2830", 1460))


def handcuffs():
    return (f'<rect width="{W}" height="{H}" fill="#1a1a2a"/>'
            + "".join(f'<circle cx="{x}" cy="900" r="170" fill="none" stroke="#a8acb8" stroke-width="44"/><circle cx="{x}" cy="900" r="170" fill="none" stroke="{OL}" stroke-width="8"/>' for x in (330, 750))
            + f'<path d="M500,900 H580" stroke="#a8acb8" stroke-width="30"/>')


def bus_snow():
    return (sky("#8a9ab8", "#e0e6ee") + f'<rect x="0" y="1300" width="{W}" height="{H-1300}" fill="#f4f8fb" stroke="{OL}" stroke-width="5"/>'
            + f'<g transform="translate(540,1320)"><rect x="-430" y="-460" width="860" height="420" rx="40" fill="#d8a83a" stroke="{OL}" stroke-width="8"/>'
            + "".join(f'<rect x="{x}" y="-410" width="150" height="150" rx="10" fill="#ffe8a8" stroke="{OL}" stroke-width="6"/>' for x in (-380, -200, -20, 160))
            + f'<rect x="300" y="-410" width="100" height="350" fill="#7a5a2a" stroke="{OL}" stroke-width="6"/>'
            + f'<path d="M-440,-470 Q0,-520 440,-470 L430,-440 H-430 Z" fill="#f4f8fb" stroke="{OL}" stroke-width="5"/>'
            + f'<circle cx="-280" cy="-30" r="60" fill="#2a2230" stroke="{OL}" stroke-width="6"/><circle cx="280" cy="-30" r="60" fill="#2a2230" stroke="{OL}" stroke-width="6"/></g>'
            + tree_bare(110, 1320, 1.0, snow=True))


def breakfast():
    out = wall("#f3dcb4", 1250, "#ffffff") + window(640, 300, 300, 300)
    out += f'<rect x="0" y="1250" width="{W}" height="{H-1250}" fill="#b08560" stroke="{OL}" stroke-width="5"/>'
    out += f'<rect x="40" y="1380" width="1000" height="60" rx="14" fill="#f8f0e0" stroke="{OL}" stroke-width="6"/>'
    out += f'<ellipse cx="380" cy="1380" rx="120" ry="34" fill="#fff" stroke="{OL}" stroke-width="5"/><ellipse cx="380" cy="1370" rx="60" ry="18" fill="#f2c94c"/>'
    out += f'<ellipse cx="720" cy="1380" rx="120" ry="34" fill="#fff" stroke="{OL}" stroke-width="5"/><path d="M660,1366 q60,-30 120,0" fill="#e07a5a" stroke="{OL}" stroke-width="4"/>'
    return out


def car_night():
    return (sky("#0b0e24", "#1e2240") + stars(50, 700, 23)
            + f'<path d="M0,0 H{W} V420 Q540,340 0,420 Z" fill="#14121e"/>'
            + f'<rect x="0" y="1300" width="{W}" height="{H-1300}" fill="#1e1a26" stroke="{OL}" stroke-width="6"/>'
            + f'<path d="M0,1300 Q540,1200 {W},1300" fill="#2a2632" stroke="{OL}" stroke-width="6"/>'
            + f'<circle cx="540" cy="1420" r="150" fill="none" stroke="#3a3644" stroke-width="40"/>')


def candy_box(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s}) rotate(-10)"><rect x="-120" y="-80" width="240" height="160" rx="16" fill="#e5566b" stroke="{OL}" stroke-width="7"/>'
            f'<circle cx="-50" cy="0" r="30" fill="#ffd86a" stroke="{OL}" stroke-width="5"/><circle cx="40" cy="-10" r="30" fill="#7ac4e0" stroke="{OL}" stroke-width="5"/></g>')


def river_sink():
    return (f'<rect width="{W}" height="{H}" fill="#0a1a30"/>' + sky("#163452", "#050c18", 300, H)
            + f'<rect x="0" y="0" width="{W}" height="300" fill="#dcecf6" stroke="{OL}" stroke-width="6"/>'
            + f'<path d="M380,300 l60,-40 80,30 60,-30 60,40" fill="none" stroke="#9cc0d8" stroke-width="8"/>'
            + f'<g transform="translate(540,1050) rotate(18)"><path d="M-260,0 Q-240,-120 -120,-140 H120 Q240,-120 260,0 V80 H-260 Z" fill="#5a6a8a" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M-180,-20 Q-160,-110 -80,-120 H80 Q160,-110 180,-20 Z" fill="#2a3a5a" stroke="{OL}" stroke-width="6"/></g>')


def big_text(t, fs=200, c="#f8f4ec", y=960):
    return f'<rect width="{W}" height="{H}" fill="#050508"/><text x="540" y="{y}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{fs}" fill="{c}">{t}</text>'


def hospital_room(night=False):
    c = "#cfe6e2" if not night else "#2a3448"
    out = wall(c, 1400) + window(640, 320, 300, 340, night=night) + floor("#e8e0d0" if not night else "#3a3a4a", 1400)
    out += f'<rect x="40" y="1180" width="640" height="90" rx="16" fill="#fff" stroke="{OL}" stroke-width="6"/><rect x="40" y="1080" width="40" height="320" fill="#9aa6b8" stroke="{OL}" stroke-width="5"/>'
    out += f'<path d="M820,700 V1400 M780,1400 H860" stroke="#9aa6b8" stroke-width="10"/><rect x="780" y="700" width="80" height="110" rx="14" fill="#e8f4ff" stroke="{OL}" stroke-width="5"/>'
    return out


def wheelchair(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle cx="0" cy="0" r="150" fill="none" stroke="{OL}" stroke-width="14"/><circle cx="0" cy="0" r="150" fill="none" stroke="#9aa6b8" stroke-width="6"/>'
            + "".join(f'<path d="M0,0 L{150*math.cos(a):.0f},{150*math.sin(a):.0f}" stroke="#9aa6b8" stroke-width="4"/>' for a in [k * math.pi / 4 for k in range(8)])
            + f'<path d="M-120,-160 H120 V-40 M120,-160 V-380" fill="none" stroke="{OL}" stroke-width="14"/><circle cx="200" cy="90" r="40" fill="none" stroke="{OL}" stroke-width="10"/></g>')


def baby(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="40" rx="90" ry="70" fill="#f8e8f0" stroke="{OL}" stroke-width="6"/>'
            f'<circle cx="0" cy="-40" r="62" fill="#f5d0b4" stroke="{OL}" stroke-width="6"/>' + face(0, -40, 60, "happy") + '</g>')


def town_snow_empty():
    return (sky("#8a9ab8", "#e0e6ee") + house(40, 1000, 260, 240, "#e8d0b0", "#7a5a8a") + house(780, 980, 260, 260, "#d8e0e8", "#b5524a")
            + f'<rect x="0" y="1400" width="{W}" height="{H-1400}" fill="#f4f8fb" stroke="{OL}" stroke-width="5"/>')


def empty_silhouette(cx, feet, s):
    return (f'<g opacity="0.85"><circle cx="{cx}" cy="{feet-330*s}" r="{100*s}" fill="none" stroke="#5a6a8a" stroke-width="8" stroke-dasharray="20 16"/>'
            f'<rect x="{cx-65*s}" y="{feet-230*s}" width="{130*s}" height="{220*s}" rx="{40*s}" fill="none" stroke="#5a6a8a" stroke-width="8" stroke-dasharray="20 16"/></g>')


def badge_card(name="CANDIDATO NISHI?"):
    return ""


def rooftop():
    return (sky("#0e1226", "#2a3050") + buildings(1100, True, 0.4, seed=31)
            + f'<rect x="0" y="1100" width="{W}" height="{H-1100}" fill="#4a4e5e" stroke="{OL}" stroke-width="6"/>'
            + f'<rect x="0" y="1060" width="{W}" height="50" fill="#6a6e7e" stroke="{OL}" stroke-width="6"/>'
            + "".join(f'<path d="M{x},1060 V940" stroke="#8a8e9e" stroke-width="8"/>' for x in range(40, W, 110))
            + f'<path d="M0,960 H{W}" stroke="#8a8e9e" stroke-width="10"/>')


def roof_edge():
    return (sky("#0e1226", "#2a3050") + f'<rect x="0" y="0" width="{W}" height="{H}" fill="#1a1e30" opacity="0.5"/>'
            + f'<path d="M0,520 H700 L700,{H} H0 Z" fill="#4a4e5e" stroke="{OL}" stroke-width="6"/>'
            + f'<path d="M700,520 V{H}" stroke="{OL}" stroke-width="8"/>' + buildings(H + 400, True, 0.4, seed=33))


def rescue_top():
    return (f'<rect width="{W}" height="{H}" fill="#3a3e4a"/>'
            + "".join(f'<path d="M{x},0 V{H}" stroke="#4a4e5a" stroke-width="6"/>' for x in range(0, W, 120))
            + f'<rect x="200" y="620" width="680" height="560" rx="40" fill="#e0b040" stroke="{OL}" stroke-width="10"/>'
            + f'<rect x="250" y="670" width="580" height="460" rx="30" fill="none" stroke="#c0902a" stroke-width="8"/>')


def bridge():
    return (sky("#2a3050", "#8a9ab8") + f'<rect x="0" y="0" width="{W}" height="520" fill="#6a6e7e" stroke="{OL}" stroke-width="6"/>'
            + f'<path d="M0,520 Q540,760 {W},520" fill="#4a4e5e" stroke="{OL}" stroke-width="6"/>'
            + "".join(f'<rect x="{x}" y="520" width="90" height="900" fill="#6a6e7e" stroke="{OL}" stroke-width="6"/>' for x in (60, 930))
            + f'<rect x="0" y="1420" width="{W}" height="{H-1420}" fill="#e8eef4" stroke="{OL}" stroke-width="5"/>'
            )


def manga_book(x, y, s=1.0, title="DESTINO"):
    return (f'<g transform="translate({x},{y}) scale({s}) rotate(-6)"><rect x="-220" y="-300" width="440" height="600" rx="14" fill="#3a6aa8" stroke="{OL}" stroke-width="9"/>'
            f'<rect x="-180" y="-250" width="360" height="300" fill="#f3ead8" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M0,-200 l30,60 66,8 -48,46 12,66 -60,-32 -60,32 12,-66 -48,-46 66,-8 Z" fill="#ffd86a" stroke="{OL}" stroke-width="5"/>'
            f'<text x="0" y="170" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="64" fill="#fff">{title}</text></g>')


def rewind_clock():
    return (f'<rect width="{W}" height="{H}" fill="#0e1a3a"/>' + stars(60, H, 24) + clock(540, 860, 300, 10, 10)
            + f'<path d="M260,560 A400,400 0 0,0 230,1150" fill="none" stroke="#7ac4ff" stroke-width="24" stroke-linecap="round"/><path d="M230,1150 l-30,-70 M230,1150 l70,-30" stroke="#7ac4ff" stroke-width="24" stroke-linecap="round"/>')


def police_lights():
    return (street("night") + f'<circle cx="160" cy="1200" r="260" fill="#d23b3b" opacity="0.22"/><circle cx="920" cy="1200" r="260" fill="#3a6aff" opacity="0.22"/>')
