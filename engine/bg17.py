"""Cenários de Interestelar (originais)."""
import math, random
from bg16 import *
from chars import OL


def starfield(n=90, seed=3, top="#05060f", bot="#141a34"):
    out = sky(top, bot)
    r = random.Random(seed)
    for _ in range(n):
        x, y, s = r.randint(0, W), r.randint(0, H), r.choice([2, 3, 3, 4, 6])
        out += f'<circle cx="{x}" cy="{y}" r="{s}" fill="#f8f4ec" opacity="{r.uniform(0.4, 1):.2f}"/>'
    return out


def corn_farm(dust=False):
    out = sky("#d8b878", "#efe0b8") if dust else sky("#9ad0f0", "#f0e8c8")
    out += f'<rect x="640" y="900" width="300" height="260" fill="#e8dcc4" stroke="{OL}" stroke-width="7"/><path d="M610,900 L790,760 L970,900 Z" fill="#8a4a3a" stroke="{OL}" stroke-width="7"/>'
    out += f'<rect x="740" y="1030" width="80" height="130" fill="#6a4a36" stroke="{OL}" stroke-width="5"/><rect x="670" y="960" width="60" height="60" fill="#9ab8c8" stroke="{OL}" stroke-width="5"/>'
    out += f'<rect y="1150" width="{W}" height="{H-1150}" fill="#b89a5a" stroke="{OL}" stroke-width="6"/>'
    for row, y in enumerate((1180, 1260, 1340)):
        for x in range(-20 + row * 30, W, 70):
            out += f'<path d="M{x},{y+120} V{y} M{x},{y+40} l-30,-30 M{x},{y+70} l30,-30" stroke="{"#8a8a3a" if dust else "#5a8a3a"}" stroke-width="10" stroke-linecap="round"/>'
    if dust:
        out += f'<rect width="{W}" height="{H}" fill="#c8a060" opacity="0.35"/>'
    return out


def dust_storm():
    out = sky("#a8784a", "#d8b07a")
    for i, y in enumerate((300, 600, 900, 1200)):
        out += f'<path d="M-100,{y} Q300,{y-150} 600,{y} T1300,{y} V{y+400} H-100 Z" fill="#8a5a36" opacity="{0.35 + 0.12*i:.2f}"/>'
    out += f'<rect y="1400" width="{W}" height="{H-1400}" fill="#7a5232"/>'
    return out


def bookshelf_room(falling=False, dust_lines=False):
    out = wall("#c8a880", 1400) + floor("#8a6a4a", 1400)
    out += f'<rect x="140" y="320" width="560" height="1080" fill="#7a5236" stroke="{OL}" stroke-width="8"/>'
    r = random.Random(4)
    for shelf in range(4):
        y = 360 + shelf * 260
        out += f'<rect x="160" y="{y+220}" width="520" height="24" fill="#5a3a26" stroke="{OL}" stroke-width="4"/>'
        x = 180
        while x < 650:
            w = r.randint(28, 44); h = r.randint(150, 210)
            out += f'<rect x="{x}" y="{y+220-h}" width="{w}" height="{h}" fill="{r.choice(["#b8323a","#3b6fc4","#f2c94c","#5aa078","#7a5aa0","#e0703a"])}" stroke="{OL}" stroke-width="3"/>'
            x += w + 3
    if falling:
        for i, (x, y, rot) in enumerate(((760, 1250, 30), (860, 1330, -20), (720, 1360, 70))):
            out += f'<rect x="{x-30}" y="{y-80}" width="60" height="160" fill="{["#b8323a","#3b6fc4","#f2c94c"][i]}" stroke="{OL}" stroke-width="4" transform="rotate({rot} {x} {y})"/>'
    if dust_lines:
        for i in range(10):
            y = 1440 + i * 44
            wdt = [120, 300, 80, 200, 260, 90, 330, 150, 60, 240][i]
            out += f'<rect x="{120 + (i*97) % 500}" y="{y}" width="{wdt}" height="16" rx="8" fill="#c8a870" opacity="0.9"/>'
    return out


def binary_card():
    out = f'<rect width="{W}" height="{H}" fill="#8a6a4a"/>'
    r = random.Random(7)
    rows = ["1 0 1 1 0 0 1", "0 1 1 0 1 0 0", "1 1 0 1 0 1 1", "0 0 1 0 1 1 0"]
    for i, t in enumerate(rows):
        out += f'<text x="540" y="{760 + i*150}" text-anchor="middle" font-family="DejaVu Sans Mono" font-weight="700" font-size="110" fill="#e8d8b0">{t}</text>'
    out += f'<text x="540" y="1460" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="80" fill="#f8f4ec" stroke="{OL}" stroke-width="10" paint-order="stroke">COORDENADAS</text>'
    return out


def rocket(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-80,0 V-520 Q-80,-700 0,-780 Q80,-700 80,-520 V0 Z" fill="#f2f0ea" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M-80,-120 L-170,40 L-80,0 Z M80,-120 L170,40 L80,0 Z" fill="#b8323a" stroke="{OL}" stroke-width="7"/>'
            f'<circle cx="0" cy="-480" r="44" fill="#5ab8e0" stroke="{OL}" stroke-width="7"/>'
            f'<rect x="-80" y="-300" width="160" height="30" fill="#3a6a9a"/></g>')


def nasa_base():
    out = wall("#3a4050", 1400) + floor("#2a2e38", 1400)
    out += f'<path d="M0,0 H{W} V200 Q540,80 0,200 Z" fill="#2a2e38"/>'
    for x in range(60, W, 200):
        out += f'<rect x="{x}" y="230" width="120" height="30" rx="10" fill="#f8f0c8" opacity="0.85"/>'
    out += rocket(540, 1400, 1.25)
    out += f'<rect x="100" y="1000" width="160" height="400" fill="#4a5060" stroke="{OL}" stroke-width="6"/><rect x="820" y="1000" width="160" height="400" fill="#4a5060" stroke="{OL}" stroke-width="6"/>'
    return out


def saturn(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<ellipse cx="0" cy="0" rx="330" ry="80" fill="none" stroke="#c8b07a" stroke-width="30" transform="rotate(-14)"/>'
            f'<circle cx="0" cy="0" r="180" fill="#e2c48a" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M-170,-50 Q0,-70 170,-50 M-178,20 Q0,0 178,20 M-160,80 Q0,64 160,80" fill="none" stroke="#c8a46a" stroke-width="14"/>'
            f'<path d="M-330,40 A330,80 0 0 0 330,-40" fill="none" stroke="#d8c08a" stroke-width="30" transform="rotate(-14)"/></g>')


def wormhole(x, y, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    for i, (r, c, o) in enumerate(((260, "#7ab8ff", 0.15), (200, "#a8d0ff", 0.25), (150, "#d8eaff", 0.35))):
        g += f'<circle cx="0" cy="0" r="{r}" fill="{c}" opacity="{o}"/>'
    g += f'<circle cx="0" cy="0" r="120" fill="#0a1030" stroke="#d8eaff" stroke-width="10"/>'
    for i in range(10):
        a = i * 36
        g += f'<circle cx="{math.cos(math.radians(a))*60:.0f}" cy="{math.sin(math.radians(a))*60:.0f}" r="5" fill="#f8f4ec"/>'
    return g + "</g>"


def ship(x, y, s=1.0, rot=0):
    g = f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
    g += f'<path d="M-180,0 L-120,-50 H140 L220,0 L140,50 H-120 Z" fill="#e8e8ec" stroke="{OL}" stroke-width="7"/>'
    g += f'<path d="M-60,-50 L-20,-140 H60 L40,-50 Z M-60,50 L-20,140 H60 L40,50 Z" fill="#c8ccd4" stroke="{OL}" stroke-width="6"/>'
    g += f'<rect x="60" y="-20" width="80" height="40" rx="12" fill="#5ab8e0" stroke="{OL}" stroke-width="5"/>'
    g += f'<path d="M-180,-24 L-260,-34 L-260,34 L-180,24 Z" fill="#7ab8ff" opacity="0.6"/>'
    return g + "</g>"


def space_saturn():
    return starfield() + saturn(380, 780, 1.1) + wormhole(820, 1300, 0.9)


def black_hole(x=540, y=860, s=1.0):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += f'<ellipse cx="0" cy="0" rx="470" ry="110" fill="#f2b85a" opacity="0.35"/>'
    g += f'<ellipse cx="0" cy="0" rx="420" ry="80" fill="none" stroke="#ffd88a" stroke-width="40" opacity="0.9"/>'
    g += f'<circle cx="0" cy="0" r="240" fill="#ffd88a" opacity="0.25"/>'
    g += f'<path d="M-240,0 A240,240 0 0 1 240,0" fill="none" stroke="#ffe8b8" stroke-width="26"/>'
    g += f'<circle cx="0" cy="0" r="200" fill="#000"/>'
    g += f'<path d="M-420,10 Q0,90 420,10" fill="none" stroke="#ffd88a" stroke-width="34"/>'
    return g + "</g>"


def water_planet(wave=False):
    out = sky("#7a9aaa", "#c8d8dc")
    out += black_hole(820, 260, 0.45)[0:0]
    out += f'<rect y="1200" width="{W}" height="{H-1200}" fill="#5a8aa0" stroke="{OL}" stroke-width="6"/>'
    for y in range(1260, H, 80):
        out += f'<path d="M{80 + y % 160},{y} h200 M{620 - y % 160},{y+30} h200" stroke="#8ab8c8" stroke-width="6" stroke-linecap="round"/>'
    if wave:
        out += (f'<path d="M-50,1220 Q200,1200 380,900 Q520,300 760,180 Q980,140 1130,360 V1220 Z" fill="#3a6a88" stroke="{OL}" stroke-width="9"/>'
                f'<path d="M700,220 Q860,160 1000,250" fill="none" stroke="#e8f4f8" stroke-width="24" stroke-linecap="round"/>')
    return out


def ship_cockpit():
    out = starfield(60)
    out += f'<path d="M0,0 H{W} V420 Q540,300 0,420 Z" fill="#2a2e38" stroke="{OL}" stroke-width="7"/>'
    out += f'<rect y="1250" width="{W}" height="{H-1250}" fill="#2a2e38" stroke="{OL}" stroke-width="7"/>'
    for x in range(80, W, 180):
        out += f'<rect x="{x}" y="1300" width="120" height="70" rx="10" fill="#1e3a4a" stroke="{OL}" stroke-width="4"/><circle cx="{x+30}" cy="1335" r="10" fill="#5ac87a"/>'
    return out


def message_screen(person="adult"):
    out = f'<rect width="{W}" height="{H}" fill="#14181e"/>'
    out += f'<rect x="120" y="440" width="840" height="640" rx="30" fill="#2a2e38" stroke="{OL}" stroke-width="9"/><rect x="160" y="480" width="760" height="520" rx="14" fill="#3a4a5a"/>'
    out += f'<text x="540" y="1060" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="44" fill="#5ac87a">MENSAGENS: 23 ANOS</text>'
    out += f'<rect x="200" y="510" width="120" height="44" rx="8" fill="#b8323a"/><text x="260" y="544" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="28" fill="#fff">REC</text>'
    return out


def tesseract():
    out = f'<rect width="{W}" height="{H}" fill="#1a1410"/>'
    for i in range(14):
        x = i * 90 - 60
        out += f'<path d="M{x},0 V{H}" stroke="#8a6a3a" stroke-width="{6 if i%2 else 14}" opacity="0.7"/>'
    for j in range(22):
        y = j * 90
        out += f'<path d="M0,{y} H{W}" stroke="#6a4a2a" stroke-width="{4 if j%2 else 10}" opacity="0.6"/>'
    out += f'<rect x="330" y="560" width="420" height="600" fill="#2a1e14" stroke="#f2c94c" stroke-width="10"/>'
    out += f'<rect x="360" y="590" width="360" height="540" fill="#c8a880" opacity="0.4"/>'
    return out


def watch(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-40" y="-200" width="80" height="400" rx="20" fill="#6a4a36" stroke="{OL}" stroke-width="6"/>'
            f'<circle cx="0" cy="0" r="110" fill="#e8e4d8" stroke="{OL}" stroke-width="10"/>'
            f'<path d="M0,0 V-80 M0,0 L50,30" stroke="{OL}" stroke-width="10" stroke-linecap="round"/><circle cx="0" cy="0" r="10" fill="{OL}"/></g>')


def station():
    out = starfield(50, top="#0e1a2a", bot="#3a5a7a")
    out += f'<path d="M-100,1500 Q540,700 1180,1500 V{H} H-100 Z" fill="#7aa05a" stroke="{OL}" stroke-width="7"/>'
    for i, x in enumerate((140, 360, 620, 860)):
        out += f'<rect x="{x}" y="{1250 - i%2*40}" width="140" height="200" fill="#e8dcc4" stroke="{OL}" stroke-width="5"/><path d="M{x-20},{1250 - i%2*40} L{x+70},{1170 - i%2*40} L{x+160},{1250 - i%2*40} Z" fill="#8a4a3a" stroke="{OL}" stroke-width="5"/>'
    out += f'<rect y="1500" width="{W}" height="{H-1500}" fill="#6a8a4a"/>'
    return out


def hospital_bed_scene():
    out = hospital_room()
    return out
