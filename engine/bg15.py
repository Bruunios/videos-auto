"""Cenários de Death Note (originais)."""
import math, random
from bg14 import *
from chars import OL


def shinigami(x, y, s=1.0, eyes="#ffd23a"):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    # asas esfarrapadas
    for f in (-1, 1):
        g += (f'<path d="M{f*60},-300 Q{f*260},-460 {f*330},-300 L{f*290},-250 L{f*310},-180 L{f*250},-150 L{f*260},-70 L{f*170},-130 Q{f*100},-200 {f*60},-220 Z" '
              f'fill="#3a3048" stroke="#8a7aaa" stroke-width="7" stroke-linejoin="round"/>'
              f'<path d="M{f*80},-290 L{f*300},-300 M{f*80},-260 L{f*280},-180 M{f*80},-240 L{f*230},-110" stroke="#3e3450" stroke-width="5"/>')
    # manto
    g += (f'<path d="M-130,-260 Q-170,0 -150,180 L-100,140 L-60,200 L-10,150 L40,210 L90,150 L150,190 Q170,0 130,-260 Z" fill="#2a2436" stroke="#8a7aaa" stroke-width="8" stroke-linejoin="round"/>')
    # capuz
    g += (f'<path d="M-140,-250 Q-150,-470 0,-490 Q150,-470 140,-250 Q90,-200 0,-210 Q-90,-200 -140,-250 Z" fill="#3a3448" stroke="#8a7aaa" stroke-width="8"/>'
          f'<ellipse cx="0" cy="-330" rx="95" ry="105" fill="#0a080e"/>'
          f'<ellipse cx="-36" cy="-345" rx="22" ry="16" fill="{eyes}"/><ellipse cx="36" cy="-345" rx="22" ry="16" fill="{eyes}"/>'
          f'<ellipse cx="-36" cy="-345" rx="44" ry="34" fill="{eyes}" opacity="0.2"/><ellipse cx="36" cy="-345" rx="44" ry="34" fill="{eyes}" opacity="0.2"/>')
    # mãos ossudas
    for f in (-1, 1):
        g += f'<path d="M{f*120},-60 l{f*40},40 M{f*120},-60 l{f*50},14 M{f*120},-60 l{f*44},-14" stroke="#c8c0d0" stroke-width="12" stroke-linecap="round"/>'
    return g + "</g>"


def notebook(x, y, s=1.0, rot=0, glow=False):
    g = f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
    if glow:
        g += '<ellipse cx="0" cy="0" rx="300" ry="340" fill="#b8323a" opacity="0.18"/>'
    g += (f'<rect x="-190" y="-250" width="380" height="500" rx="16" fill="#141218" stroke="{OL}" stroke-width="8"/>'
          f'<rect x="-190" y="-250" width="34" height="500" fill="#24202c"/>'
          f'<text x="20" y="-90" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="66" fill="#e8e4ec">DEATH</text>'
          f'<text x="20" y="-20" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="66" fill="#e8e4ec">NOTE</text>')
    return g + "</g>"


def open_notebook(n_lines=4, last_partial=1.0, names=None):
    names = names or ["", "", "", ""]
    out = f'<rect width="{W}" height="{H}" fill="#1a1620"/>'
    out += (f'<rect x="90" y="420" width="900" height="1000" rx="18" fill="#141218" stroke="{OL}" stroke-width="8"/>'
            f'<rect x="120" y="450" width="410" height="940" fill="#efeadf" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="550" y="450" width="410" height="940" fill="#efeadf" stroke="{OL}" stroke-width="5"/>')
    for i in range(12):
        y = 540 + i * 70
        out += f'<path d="M140,{y} H510 M570,{y} H940" stroke="#c4bcae" stroke-width="3"/>'
    for i in range(n_lines):
        y = 528 + i * 140
        w = 300 if i < n_lines - 1 else 300 * last_partial
        r = random.Random(i + 3)
        d = f"M150,{y}"
        xx = 150
        while xx < 150 + w:
            xx += 22
            d += f" q8,{r.choice([-22, -16, 10])} 16,0"
        out += f'<path d="{d}" fill="none" stroke="#1e1a24" stroke-width="6" stroke-linecap="round"/>'
    return out


def pen(x, y, s=1.0, rot=35):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-20" y="-240" width="40" height="230" rx="12" fill="#2a2a34" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-20,-10 L0,40 L20,-10 Z" fill="#c8b45a" stroke="{OL}" stroke-width="5"/><rect x="-20" y="-200" width="40" height="30" fill="#c8b45a"/></g>')


def tv_news(person=True, dead=False):
    out = wall("#4a4038", 1400) + floor("#3a302a", 1400)
    out += (f'<rect x="140" y="560" width="800" height="560" rx="30" fill="#2a2a30" stroke="{OL}" stroke-width="9"/>'
            f'<rect x="180" y="600" width="720" height="480" rx="14" fill="{"#3a4a6a" if not dead else "#5a1a1a"}"/>'
            f'<rect x="180" y="990" width="720" height="90" fill="#b8323a"/><text x="540" y="1052" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="54" fill="#fff">AO VIVO</text>'
            f'<rect x="440" y="1120" width="200" height="40" fill="#2a2a30" stroke="{OL}" stroke-width="6"/><rect x="340" y="1160" width="400" height="240" fill="#6a4a36" stroke="{OL}" stroke-width="6"/>')
    if person:
        out += (f'<circle cx="540" cy="780" r="90" fill="#1e1a22"/><path d="M400,990 Q400,880 540,870 Q680,880 680,990 Z" fill="#1e1a22"/>')
    return out


def timer_card(t="40", c="#f8f4ec"):
    out = f'<rect width="{W}" height="{H}" fill="#120e14"/>'
    out += (f'<circle cx="540" cy="900" r="330" fill="none" stroke="#3a3040" stroke-width="40"/>'
            f'<path d="M540,570 A330,330 0 1 1 254,1065" fill="none" stroke="#b8323a" stroke-width="40" stroke-linecap="round"/>'
            f'<text x="540" y="960" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="240" fill="{c}">{t}</text>'
            f'<text x="540" y="1340" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="80" fill="#b8323a">SEGUNDOS</text>')
    return out


def kira_wall():
    out = city("night") if "city" in globals() else sky("#0e1220", "#2a3048")
    out += f'<rect x="0" y="600" width="{W}" height="800" fill="#5a5258" stroke="{OL}" stroke-width="7"/>'
    for yy in range(640, 1400, 70):
        for xx in range(-60 + (yy // 70 % 2) * 70, W, 140):
            out += f'<rect x="{xx}" y="{yy}" width="140" height="70" fill="none" stroke="#4a4248" stroke-width="3"/>'
    out += f'<text x="540" y="1080" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="300" fill="#b8323a" transform="rotate(-6 540 1000)" opacity="0.92">KIRA</text>'
    out += f'<rect y="1400" width="{W}" height="{H-1400}" fill="#3a3a44" stroke="{OL}" stroke-width="6"/>'
    return out


def letter_L():
    out = f'<rect width="{W}" height="{H}" fill="#f2f0ea"/>'
    out += f'<text x="540" y="1180" text-anchor="middle" font-family="DejaVu Serif" font-weight="700" font-size="640" fill="#141218">L</text>'
    return out


def chessboard(pieces=True):
    out = f'<rect width="{W}" height="{H}" fill="#1e1a22"/>'
    s = 112
    x0, y0 = 540 - 4 * s, 960 - 4 * s
    out += f'<rect x="{x0-20}" y="{y0-20}" width="{8*s+40}" height="{8*s+40}" fill="#6a4a36" stroke="{OL}" stroke-width="8"/>'
    for r in range(8):
        for c in range(8):
            out += f'<rect x="{x0+c*s}" y="{y0+r*s}" width="{s}" height="{s}" fill="{"#e8dcc4" if (r+c) % 2 == 0 else "#8a6a4a"}"/>'
    if pieces:
        for (c, r, col) in ((2, 5, "#f8f4ec"), (5, 2, "#1a1620")):
            cx, cy = x0 + c * s + s / 2, y0 + r * s + s / 2
            out += (f'<path d="M{cx-40},{cy+40} H{cx+40} L{cx+28},{cy+10} Q{cx+30},{cy-30} {cx},{cy-50} Q{cx-30},{cy-30} {cx-28},{cy+10} Z" fill="{col}" stroke="{OL}" stroke-width="6"/>'
                    f'<circle cx="{cx}" cy="{cy-60}" r="22" fill="{col}" stroke="{OL}" stroke-width="6"/>')
    return out


def hq_room():
    out = wall("#2a2e3a", 1400) + floor("#1e2028", 1400)
    for i, x in enumerate((90, 400, 710)):
        out += f'<rect x="{x}" y="380" width="280" height="200" fill="#1e3a4a" stroke="{OL}" stroke-width="6"/><path d="M{x+20},{520} l60,-50 l50,30 l70,-80 l60,40" fill="none" stroke="#5ac8e0" stroke-width="5"/>'
    out += f'<rect x="60" y="1180" width="960" height="40" fill="#4a4a54" stroke="{OL}" stroke-width="6"/>'
    return out


def warehouse():
    out = wall("#4a4a50", 1400) + floor("#3a3a40", 1400)
    out += f'<path d="M0,0 L540,-120 L{W},0" fill="none"/>'
    for x in range(0, W, 180):
        out += f'<path d="M{x},0 V1400" stroke="#3a3a40" stroke-width="20"/>'
    out += f'<rect x="300" y="300" width="480" height="240" fill="#6a7a8a" stroke="{OL}" stroke-width="7"/>'
    for xx in range(330, 780, 60):
        out += f'<path d="M{xx},300 V540" stroke="{OL}" stroke-width="5"/>'
    out += f'<path d="M540,540 L200,1400 H880 Z" fill="#f8f4ec" opacity="0.07"/>'
    return out


def stairs_dusk():
    out = sky("#c86a4a", "#f2b880")
    for i in range(9):
        y = 1500 - i * 70
        out += f'<rect x="{-40 + i*60}" y="{y}" width="{W}" height="70" fill="#6a5a5a" stroke="{OL}" stroke-width="5"/>'
    out += f'<rect y="1500" width="{W}" height="{H-1500}" fill="#4a3a3a"/>'
    return out


def eyes_card(col="#e8202a"):
    out = f'<rect width="{W}" height="{H}" fill="#0a0608"/>'
    for x in (330, 750):
        out += (f'<ellipse cx="{x}" cy="900" rx="170" ry="110" fill="#f8f4ec" stroke="{OL}" stroke-width="10"/>'
                f'<circle cx="{x}" cy="900" r="80" fill="{col}"/><circle cx="{x}" cy="900" r="36" fill="#1a0004"/><circle cx="{x-24}" cy="876" r="16" fill="#fff"/>')
    return out


def crowd_row(y=1500, s=1.0, n=6, seed=2):
    r = random.Random(seed)
    out = ""
    for i in range(n):
        x = 90 + i * (900 / (n - 1))
        out += f'<circle cx="{x}" cy="{y-260*s}" r="{70*s}" fill="#1e1a26"/><path d="M{x-90*s},{y} Q{x-90*s},{y-170*s} {x},{y-180*s} Q{x+90*s},{y-170*s} {x+90*s},{y} Z" fill="#1e1a26"/>'
    return out
