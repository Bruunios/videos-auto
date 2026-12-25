"""Cenários: Thunderbolts (cofre, cápsula, sombras), Attack on Titan (muralha, gigantes, porão, mar), E se a Lua sumisse (praia à noite, tartarugas, inclinação). Desenhos originais."""
import math, random
from bg18 import *
from chars import OL


# ---------- cofre / laboratório ----------
def vault(open_=False, red=False):
    out = f'<rect width="{W}" height="{H}" fill="#2a2e38"/>'
    for y in range(0, 1450, 160):
        out += f'<path d="M0,{y} H{W}" stroke="#22262e" stroke-width="6"/>'
    for x in range(0, W, 180):
        out += f'<path d="M{x},0 V1450" stroke="#262a33" stroke-width="5"/>'
    out += f'<rect y="1450" width="{W}" height="{H-1450}" fill="#1c1f26" stroke="{OL}" stroke-width="6"/>'
    cx, cy, r = 540, 860, 380
    if open_:
        out += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#0e1014" stroke="{OL}" stroke-width="10"/>'
        out += (f'<g transform="translate({cx+r+40},{cy}) scale(0.32,1)"><circle cx="0" cy="0" r="{r}" fill="#8a909c" stroke="{OL}" stroke-width="26"/>'
                f'<circle cx="0" cy="0" r="{r*0.8}" fill="#9aa0ac" stroke="{OL}" stroke-width="18"/></g>')
        out += f'<path d="M{cx-200},{cy+380} L{cx-420},{H} H{cx+420} L{cx+200},{cy+380} Z" fill="#fff2b0" opacity="0.10"/>'
    else:
        out += (f'<circle cx="{cx}" cy="{cy}" r="{r+40}" fill="#4a505c" stroke="{OL}" stroke-width="10"/>'
                f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#8a909c" stroke="{OL}" stroke-width="10"/>'
                f'<circle cx="{cx}" cy="{cy}" r="{r*0.78}" fill="#9aa0ac" stroke="{OL}" stroke-width="7"/>')
        for k in range(6):
            a = k * math.pi / 3
            out += f'<path d="M{cx},{cy} L{cx+math.cos(a)*230:.0f},{cy+math.sin(a)*230:.0f}" stroke="{OL}" stroke-width="26" stroke-linecap="round"/>'
            out += f'<path d="M{cx},{cy} L{cx+math.cos(a)*230:.0f},{cy+math.sin(a)*230:.0f}" stroke="#c8ccd4" stroke-width="12" stroke-linecap="round"/>'
            out += f'<circle cx="{cx+math.cos(a+0.5)*(r+20):.0f}" cy="{cy+math.sin(a+0.5)*(r+20):.0f}" r="16" fill="#6a707c" stroke="{OL}" stroke-width="5"/>'
        out += f'<circle cx="{cx}" cy="{cy}" r="70" fill="#6a707c" stroke="{OL}" stroke-width="8"/>'
    out += f'<circle cx="160" cy="200" r="34" fill="{"#e5383b" if red else "#5ad07a"}" stroke="{OL}" stroke-width="6"/>'
    if red:
        out += f'<rect width="{W}" height="{H}" fill="#e5383b" opacity="0.12"/>'
    return out


def capsule_lab(glow=False):
    out = f'<rect width="{W}" height="{H}" fill="#1e2a30"/>'
    out += f'<rect y="1450" width="{W}" height="{H-1450}" fill="#162024" stroke="{OL}" stroke-width="6"/>'
    for x in (120, 960):
        out += f'<rect x="{x-50}" y="300" width="100" height="1150" fill="#24343a" stroke="{OL}" stroke-width="6"/>'
    c = "#bff4ff" if glow else "#7ab8c8"
    out += (f'<ellipse cx="540" cy="1450" rx="250" ry="50" fill="#3a4a50" stroke="{OL}" stroke-width="8"/>'
            f'<rect x="330" y="420" width="420" height="1030" rx="200" fill="{c}" opacity="0.35" stroke="{OL}" stroke-width="10"/>'
            f'<path d="M400,520 Q380,900 410,1350" stroke="#ffffff" stroke-width="16" opacity="0.5" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="540" cy="420" rx="230" ry="50" fill="#3a4a50" stroke="{OL}" stroke-width="8"/>')
    for i in range(7):
        out += f'<circle cx="{420+i*40}" cy="{1300-i*120}" r="{8+i%3*4}" fill="#e8fbff" opacity="0.6"/>'
    if glow:
        out += f'<circle cx="540" cy="900" r="520" fill="#fff2b0" opacity="0.18"/>'
    return out


def stained_wall(n=4, night=True):
    """parede da cidade com manchas pretas em forma de gente (sombras)"""
    out = f'<rect width="{W}" height="{H}" fill="{"#3a3440" if night else "#c8b8a0"}"/>'
    for y in range(80, 1450, 110):
        off = 0 if (y // 110) % 2 else 90
        for x in range(-90 + off, W, 180):
            out += f'<rect x="{x}" y="{y}" width="176" height="104" fill="none" stroke="#2a2430" stroke-width="5" opacity="0.6"/>'
    out += f'<rect y="1450" width="{W}" height="{H-1450}" fill="#24202a" stroke="{OL}" stroke-width="6"/>'
    r = random.Random(5)
    xs = [180, 420, 660, 900][:n]
    for x in xs:
        h = r.uniform(0.9, 1.1)
        out += (f'<g transform="translate({x},1450) scale({h})" opacity="0.92"><ellipse cx="0" cy="-640" rx="62" ry="72" fill="#0a080c"/>'
                f'<path d="M-90,-560 Q0,-600 90,-560 L110,-260 L60,-250 L50,0 L-50,0 L-60,-250 L-110,-260 Z" fill="#0a080c"/>'
                f'<path d="M-95,-540 L-170,-330 M95,-540 L170,-330" stroke="#0a080c" stroke-width="40" stroke-linecap="round"/></g>')
    return out


def void_city():
    out = sky("#05040a", "#1a1426") + buildings(1450, night=True, lit=0.15, seed=9)
    out += f'<rect y="1450" width="{W}" height="{H-1450}" fill="#0e0c14"/>'
    out += f'<circle cx="540" cy="700" r="420" fill="#000000" opacity="0.75"/><circle cx="540" cy="700" r="300" fill="#000000"/>'
    for k in range(12):
        a = k * math.pi / 6
        out += f'<path d="M{540+math.cos(a)*300:.0f},{700+math.sin(a)*300:.0f} Q{540+math.cos(a+0.3)*520:.0f},{700+math.sin(a+0.3)*520:.0f} {540+math.cos(a)*700:.0f},{700+math.sin(a)*700:.0f}" stroke="#000" stroke-width="40" fill="none" opacity="0.7" stroke-linecap="round"/>'
    return out


def mind_room():
    """mente do Bob: sala escura com portas e lembranças (quadros) flutuando"""
    out = sky("#120e1e", "#2a2040")
    out += f'<rect y="1450" width="{W}" height="{H-1450}" fill="#1a1428"/>'
    r = random.Random(11)
    for i in range(7):
        x, y, rot = r.uniform(80, 900), r.uniform(200, 1200), r.uniform(-15, 15)
        out += (f'<g transform="rotate({rot:.0f} {x+70:.0f} {y+50:.0f})"><rect x="{x:.0f}" y="{y:.0f}" width="150" height="110" fill="#d8d0e0" stroke="{OL}" stroke-width="6" opacity="0.55"/>'
                f'<rect x="{x+14:.0f}" y="{y+14:.0f}" width="122" height="70" fill="#4a3a5a" opacity="0.7"/></g>')
    for x in (200, 880):
        out += f'<rect x="{x-80}" y="1100" width="160" height="350" fill="#0a0810" stroke="#6a5a8a" stroke-width="6"/>'
    return out


# ---------- Attack on Titan (desenho original) ----------
def titan_head(x, y, s=1.0, skin="#e4a888", grin=True):
    """cabeça gigante careca, olhos arregalados, sorriso fixo (sem sangue)"""
    g = (f'<g transform="translate({x},{y}) scale({s})">'
         f'<ellipse cx="0" cy="0" rx="230" ry="260" fill="{skin}" stroke="{OL}" stroke-width="12"/>'
         f'<ellipse cx="-230" cy="20" rx="34" ry="60" fill="{skin}" stroke="{OL}" stroke-width="10"/><ellipse cx="230" cy="20" rx="34" ry="60" fill="{skin}" stroke="{OL}" stroke-width="10"/>'
         f'<ellipse cx="-85" cy="-30" rx="58" ry="64" fill="#fffbe8" stroke="{OL}" stroke-width="9"/><ellipse cx="85" cy="-30" rx="58" ry="64" fill="#fffbe8" stroke="{OL}" stroke-width="9"/>'
         f'<circle cx="-80" cy="-24" r="16" fill="{OL}"/><circle cx="90" cy="-24" r="16" fill="{OL}"/>'
         f'<path d="M-150,-110 Q-90,-130 -30,-105 M30,-105 Q90,-130 150,-110" stroke="{OL}" stroke-width="10" fill="none" stroke-linecap="round"/>'
         f'<path d="M-10,30 Q0,80 20,80" stroke="{OL}" stroke-width="8" fill="none"/>')
    if grin:
        g += (f'<path d="M-150,120 Q0,200 150,120 Q0,170 -150,120 Z" fill="#fffbe8" stroke="{OL}" stroke-width="9"/>'
              + "".join(f'<path d="M{k},{128 + abs(k)*-0.1:.0f} V{170 - abs(k)*0.25:.0f}" stroke="{OL}" stroke-width="5"/>' for k in range(-120, 130, 40)))
    else:
        g += f'<path d="M-100,140 Q0,120 100,140" stroke="{OL}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    return g + "</g>"


def titan_wall(giant=0, broken=False, dusk=False):
    """muralha gigante de pedra com cidade na frente; giant=1 cabeça espiando, 2 cabeça gigante (colossal)"""
    out = sky("#f2a86a", "#f8d8a8") if dusk else sky("#8ac8e8", "#e0f0f8")
    out += cloud(160, 300, 0.8) + cloud(820, 420, 0.6)
    if giant == 1:
        out += titan_head(700, 560, 0.9)
    elif giant == 2:
        out += titan_head(540, 520, 1.5, skin="#c8604a", grin=True)
    out += f'<rect y="700" width="{W}" height="760" fill="#a8a090" stroke="{OL}" stroke-width="10"/>'
    for y in range(700, 1460, 90):
        off = 0 if (y // 90) % 2 else 80
        for x in range(-80 + off, W, 160):
            out += f'<rect x="{x}" y="{y}" width="160" height="90" fill="none" stroke="#8a8274" stroke-width="5"/>'
    if broken:
        out += f'<path d="M380,1460 L360,1100 L430,1020 L520,1080 L600,990 L690,1090 L700,1460 Z" fill="#2a2420" stroke="{OL}" stroke-width="8"/>'
        out += "".join(f'<rect x="{300+i*70}" y="{1380 - (i%3)*30}" width="{60+i%2*20}" height="50" fill="#a8a090" stroke="{OL}" stroke-width="5" transform="rotate({(i*23)%40-20} {330+i*70} {1400})"/>' for i in range(8))
    else:
        out += f'<path d="M420,1460 V1120 Q540,1020 660,1120 V1460 Z" fill="#6a5a48" stroke="{OL}" stroke-width="9"/>'
    for i, x in enumerate((20, 230, 760, 950)):
        c = ["#e8d0b0", "#d8c0a0", "#e0c8a8", "#d0b898"][i]
        out += (f'<rect x="{x}" y="1300" width="150" height="180" fill="{c}" stroke="{OL}" stroke-width="6"/>'
                f'<path d="M{x-16},1300 L{x+75},1220 L{x+166},1300 Z" fill="#9a5a3a" stroke="{OL}" stroke-width="6"/>')
    out += f'<rect y="1470" width="{W}" height="{H-1470}" fill="#9a8a6a" stroke="{OL}" stroke-width="6"/>'
    return out


def titan_body(x, y, s=1.0, skin="#e4a888", grin=True):
    """corpo inteiro do gigante (silhueta simples, sem detalhes anatômicos)"""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-170,0 Q-200,-380 -120,-560 L120,-560 Q200,-380 170,0 L80,0 L60,-260 L-60,-260 L-80,0 Z" fill="{skin}" stroke="{OL}" stroke-width="12"/>'
            f'<path d="M-130,-520 Q-260,-400 -240,-200 M130,-520 Q260,-400 240,-200" stroke="{OL}" stroke-width="64" fill="none" stroke-linecap="round"/>'
            f'<path d="M-130,-520 Q-260,-400 -240,-200 M130,-520 Q260,-400 240,-200" stroke="{skin}" stroke-width="46" fill="none" stroke-linecap="round"/></g>'
            + titan_head(x, y - 700 * s, 0.75 * s, skin, grin))


def titan_field(n=3, red=False):
    out = sky("#c8503a", "#f2a86a") if red else sky("#9ac8e0", "#e8f0f0")
    out += f'<rect y="1350" width="{W}" height="{H-1350}" fill="#7a8a5a" stroke="{OL}" stroke-width="6"/>'
    for i in range(n):
        x = 180 + i * (720 / max(1, n - 1)) if n > 1 else 540
        s = 0.9 - (i % 2) * 0.25
        out += titan_body(x, 1380 - (i % 2) * 60, s, ["#e4a888", "#d8987a", "#c88a6a"][i % 3], i % 2 == 0)
    if red:
        out += f'<rect y="1250" width="{W}" height="200" fill="#c8a080" opacity="0.6"/>' + smoke(200, 1280, 1.4, "#b8907a") + smoke(820, 1260, 1.6, "#b8907a")
    return out


def basement():
    out = f'<rect width="{W}" height="{H}" fill="#2a2018"/>'
    for y in range(0, 1450, 120):
        out += f'<path d="M0,{y} H{W}" stroke="#221a12" stroke-width="5"/>'
    out += f'<rect y="1450" width="{W}" height="{H-1450}" fill="#1e160e" stroke="{OL}" stroke-width="6"/>'
    out += "".join(f'<rect x="{760+i*0}" y="{600+i*120}" width="{320}" height="40" fill="#5a4030" stroke="{OL}" stroke-width="6"/>' for i in range(7))
    out += (f'<rect x="160" y="1150" width="500" height="40" fill="#6a4a30" stroke="{OL}" stroke-width="7"/>'
            f'<rect x="200" y="1190" width="30" height="260" fill="#5a3a22"/><rect x="590" y="1190" width="30" height="260" fill="#5a3a22"/>'
            f'<path d="M300,400 V700" stroke="{OL}" stroke-width="5"/><path d="M250,700 H350 L330,760 H270 Z" fill="#f2c94c" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M300,760 L80,1450 H520 Z" fill="#fff2b0" opacity="0.10"/>')
    return out


def world_map_island(lit=False):
    """mar com uma ilha pequena e um continente enorme do outro lado"""
    out = sky("#7ab8d8", "#d8eef8") + f'<rect y="700" width="{W}" height="{H-700}" fill="#3d6f9e"/>'
    out += "".join(f'<path d="M{x},{y} q20,-12 40,0" stroke="#8ab8d8" stroke-width="5" fill="none"/>' for x, y in ((120, 900), (500, 1000), (820, 860), (300, 1200), (700, 1300), (160, 1500), (900, 1600)))
    out += f'<path d="M560,700 Q700,560 1080,600 V700 Z" fill="#6a8a5a" stroke="{OL}" stroke-width="7"/>'
    for i in range(6):
        out += f'<rect x="{700+i*55}" y="{560 - (i%3)*40}" width="40" height="{80+(i%3)*40}" fill="#8a8274" stroke="{OL}" stroke-width="4"/>'
    out += f'<ellipse cx="300" cy="1500" rx="240" ry="90" fill="#8a9a6a" stroke="{OL}" stroke-width="8"/>'
    out += f'<path d="M180,1480 H420" stroke="#a8a090" stroke-width="22"/>'
    return out


# ---------- Lua ----------
def night_beach(moon=True, dark=False, sea_y=1150, shore=1500):
    out = sky("#05060f", "#141a34") if dark else sky("#0b1030", "#2a3a6a")
    out += stars(70, 1000, 8)
    if moon:
        out += moon_lit(760, 380, 130)
    out += f'<rect y="{sea_y}" width="{W}" height="{shore-sea_y}" fill="{"#0e1a2e" if dark else "#1e3a64"}"/>'
    if moon and not dark:
        out += f'<path d="M700,{sea_y} L820,{sea_y} L900,{shore} L620,{shore} Z" fill="#e8ecff" opacity="0.18"/>'
    out += "".join(f'<path d="M{x},{y} q20,-10 40,0" stroke="#4a6a9a" stroke-width="4" fill="none"/>' for x, y in ((100, sea_y + 80), (480, sea_y + 160), (820, sea_y + 60), (300, sea_y + 260)))
    out += f'<path d="M0,{shore} Q540,{shore-60} 1080,{shore} V{H} H0 Z" fill="{"#3a3428" if dark else "#c8b088"}" stroke="{OL}" stroke-width="6"/>'
    return out


def turtle(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<ellipse cx="-70" cy="-30" rx="40" ry="16" fill="#6ab07a" stroke="{OL}" stroke-width="6" transform="rotate(-30 -70 -30)"/>'
            f'<ellipse cx="70" cy="-30" rx="40" ry="16" fill="#6ab07a" stroke="{OL}" stroke-width="6" transform="rotate(30 70 -30)"/>'
            f'<ellipse cx="-60" cy="40" rx="30" ry="14" fill="#6ab07a" stroke="{OL}" stroke-width="6" transform="rotate(30 -60 40)"/>'
            f'<ellipse cx="60" cy="40" rx="30" ry="14" fill="#6ab07a" stroke="{OL}" stroke-width="6" transform="rotate(-30 60 40)"/>'
            f'<circle cx="0" cy="-80" r="30" fill="#7ac08a" stroke="{OL}" stroke-width="6"/><circle cx="-10" cy="-88" r="6" fill="{OL}"/><circle cx="12" cy="-88" r="6" fill="{OL}"/>'
            f'<ellipse cx="0" cy="0" rx="70" ry="80" fill="#5a8a4a" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M0,-60 L30,-20 L20,30 L-20,30 L-30,-20 Z" fill="none" stroke="#3e6a34" stroke-width="5"/></g>')


def moth(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M0,0 Q-90,-80 -120,-10 Q-80,40 0,10 Z M0,0 Q90,-80 120,-10 Q80,40 0,10 Z" fill="#c8b8a0" stroke="{OL}" stroke-width="6"/>'
            f'<ellipse cx="0" cy="10" rx="14" ry="40" fill="#8a7a60" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-6,-26 Q-30,-70 -46,-70 M6,-26 Q30,-70 46,-70" stroke="{OL}" stroke-width="4" fill="none"/></g>')


def tide_card(level=1.0, ghost=None):
    """corte de praia com a linha da maré; ghost = nível antigo tracejado"""
    out = sky("#9ad0f0", "#e0f2fa")
    y = 1300 - 420 * level
    out += f'<path d="M0,1500 L1080,{900} V{H} H0 Z" fill="#e0c890" stroke="{OL}" stroke-width="7"/>'
    out += f'<rect y="{y:.0f}" width="{W}" height="{H-y:.0f}" fill="#3d7ab8" opacity="0.85"/>'
    out += f'<path d="M0,{y:.0f} H{W}" stroke="#e8f4fa" stroke-width="10"/>'
    if ghost is not None:
        gy = 1300 - 420 * ghost
        out += f'<path d="M0,{gy:.0f} H{W}" stroke="#ffffff" stroke-width="8" stroke-dasharray="30 20"/>'
    return out


def earth_tilt(ang=23.5, wobble=False, moon=True):
    out = space(120, 6)
    out += f'<g transform="rotate({ang} 540 900)"><path d="M540,420 V1380" stroke="#f2c94c" stroke-width="12" stroke-dasharray="40 24"/></g>'
    out += f'<g transform="rotate({ang} 540 900)">' + earth_char(540, 900, 300, "surprised" if wobble else "smile") + '</g>'
    if wobble:
        out += f'<path d="M300,520 Q540,400 780,520" stroke="#ff6a5a" stroke-width="12" fill="none" marker-end=""/><path d="M760,500 l30,24 l-38,8" fill="#ff6a5a"/>'
    if moon:
        out += moon_lit(880, 1420, 80)
    return out


def season_split():
    out = f'<rect width="540" height="{H}" fill="#f2a86a"/><rect x="540" width="540" height="{H}" fill="#a8c8e8"/>'
    out += sun(270, 500, 120, "#ffe27a") + f'<path d="M540,0 V{H}" stroke="{OL}" stroke-width="10"/>'
    out += "".join(f'<circle cx="{620+ (i*97)%400}" cy="{300+ (i*211)%1100}" r="10" fill="#ffffff"/>' for i in range(24))
    return out


# desenhos novos (25/12/2026): substituem as versões acima, mesma assinatura
from bichos import turtle
