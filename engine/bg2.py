"""Cenários e props do vídeo 'E se o Sol desaparecesse?'"""
import math, random
from bg import *
from chars import OL


def face(cx, cy, r, expr="smile"):
    e = r * 0.32
    out = ""
    for s in (-1, 1):
        x = cx + s * e
        if expr in ("happy", "closed"):
            out += f'<path d="M{x-r*0.12},{cy-r*0.05} Q{x},{cy-r*0.22} {x+r*0.12},{cy-r*0.05}" fill="none" stroke="{OL}" stroke-width="{r*0.06:.0f}" stroke-linecap="round"/>'
        else:
            out += (f'<ellipse cx="{x}" cy="{cy-r*0.1}" rx="{r*0.13}" ry="{r*0.16}" fill="#fff" stroke="{OL}" stroke-width="{r*0.04:.0f}"/>'
                    f'<circle cx="{x}" cy="{cy-r*0.07}" r="{r*0.08}" fill="{OL}"/><circle cx="{x-r*0.03}" cy="{cy-r*0.12}" r="{r*0.03}" fill="#fff"/>')
    out += f'<ellipse cx="{cx-r*0.48}" cy="{cy+r*0.12}" rx="{r*0.12}" ry="{r*0.07}" fill="#f07a6a" opacity="0.6"/><ellipse cx="{cx+r*0.48}" cy="{cy+r*0.12}" rx="{r*0.12}" ry="{r*0.07}" fill="#f07a6a" opacity="0.6"/>'
    if expr in ("smile", "happy"):
        out += f'<path d="M{cx-r*0.18},{cy+r*0.15} Q{cx},{cy+r*0.38} {cx+r*0.18},{cy+r*0.15} Z" fill="#a8323a" stroke="{OL}" stroke-width="{r*0.04:.0f}"/>'
    elif expr == "sad":
        out += f'<path d="M{cx-r*0.15},{cy+r*0.3} Q{cx},{cy+r*0.15} {cx+r*0.15},{cy+r*0.3}" fill="none" stroke="{OL}" stroke-width="{r*0.05:.0f}" stroke-linecap="round"/>'
    elif expr == "surprised":
        out += f'<ellipse cx="{cx}" cy="{cy+r*0.25}" rx="{r*0.08}" ry="{r*0.11}" fill="#a8323a" stroke="{OL}" stroke-width="{r*0.04:.0f}"/>'
    else:
        out += f'<path d="M{cx-r*0.12},{cy+r*0.22} H{cx+r*0.12}" stroke="{OL}" stroke-width="{r*0.05:.0f}" stroke-linecap="round"/>'
    return out


def sun_char(cx, cy, r=220, expr="smile", rays=True):
    out = f'<circle cx="{cx}" cy="{cy}" r="{r*2.0}" fill="#ffd36a" opacity="0.15"/><circle cx="{cx}" cy="{cy}" r="{r*1.5}" fill="#ffd36a" opacity="0.2"/>'
    if rays:
        for k in range(12):
            a = k / 12 * 2 * math.pi
            x1, y1 = cx + math.cos(a) * r * 1.12, cy + math.sin(a) * r * 1.12
            x2, y2 = cx + math.cos(a) * r * 1.45, cy + math.sin(a) * r * 1.45
            out += f'<path d="M{x1:.0f},{y1:.0f} L{x2:.0f},{y2:.0f}" stroke="#f7a83a" stroke-width="{r*0.12:.0f}" stroke-linecap="round"/>'
    out += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffc93c" stroke="{OL}" stroke-width="{max(5, r*0.04):.0f}"/>'
    out += f'<circle cx="{cx-r*0.35}" cy="{cy-r*0.4}" r="{r*0.18}" fill="#ffe08a"/>'
    return out + face(cx, cy, r, expr)


def earth_char(cx, cy, r=200, expr="smile", frozen=False):
    sea_c = "#9cc6e0" if frozen else "#4a90d0"
    land = "#e8f2f8" if frozen else "#6ab04c"
    i = gid()
    return (f'<defs><clipPath id="{i}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{sea_c}"/>'
            f'<g clip-path="url(#{i})"><path d="M{cx-r},{cy-r*0.3} q{r*0.4},{-r*0.5} {r*0.8},{-r*0.2} q{r*0.2},{r*0.4} {-r*0.1},{r*0.6} q{-r*0.4},{r*0.1} {-r*0.7},{-r*0.4} Z" fill="{land}" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{cx+r*0.3},{cy+r*0.2} q{r*0.5},{-r*0.3} {r*0.8},{r*0.1} q{-r*0.1},{r*0.5} {-r*0.5},{r*0.6} q{-r*0.4},{-r*0.2} {-r*0.3},{-r*0.7} Z" fill="{land}" stroke="{OL}" stroke-width="5"/>'
            f'<ellipse cx="{cx}" cy="{cy-r*0.92}" rx="{r*0.6}" ry="{r*0.18}" fill="#f4f8fb"/><ellipse cx="{cx}" cy="{cy+r*0.94}" rx="{r*0.6}" ry="{r*0.16}" fill="#f4f8fb"/></g>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{OL}" stroke-width="6"/>' + face(cx, cy + r * 0.05, r * 0.8, expr))


def moon_dark(cx, cy, r=160):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#3a3a4a" stroke="{OL}" stroke-width="6"/>'
            f'<circle cx="{cx-r*0.3}" cy="{cy-r*0.2}" r="{r*0.18}" fill="#30303e"/><circle cx="{cx+r*0.35}" cy="{cy+r*0.3}" r="{r*0.12}" fill="#30303e"/>')


def moon_lit(cx, cy, r=160):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r*1.8}" fill="#e8ecff" opacity="0.12"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="#f4f1dc" stroke="{OL}" stroke-width="6"/>'
            f'<circle cx="{cx-r*0.3}" cy="{cy-r*0.2}" r="{r*0.18}" fill="#e2dcc0"/><circle cx="{cx+r*0.35}" cy="{cy+r*0.3}" r="{r*0.12}" fill="#e2dcc0"/>')


def space(n=140, seed=2):
    return sky("#0b0e24", "#1c1f44") + stars(n, H, seed)


def buildings(y=1450, night=False, lit=0.6, seed=4, snow=False):
    r = random.Random(seed)
    out = ""
    x = -20
    cols = ["#c9a0dc", "#9ab8d8", "#e8b48c", "#a8c8a0", "#d8a0a0"] if not night else ["#3a3a5e", "#2e3456", "#41405e", "#353a5a"]
    while x < W:
        w = r.uniform(150, 230); h = r.uniform(450, 900)
        c = r.choice(cols)
        out += f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{c}" stroke="{OL}" stroke-width="5"/>'
        if snow:
            out += f'<rect x="{x-6}" y="{y-h-16}" width="{w+12}" height="26" rx="12" fill="#f4f8fb" stroke="{OL}" stroke-width="4"/>'
        for yy in range(int(y - h + 40), int(y - 60), 90):
            for xx in range(int(x + 22), int(x + w - 40), 60):
                on = r.random() < lit
                wc = ("#ffd86a" if on else "#20223a") if night else "#e8f4fa"
                out += f'<rect x="{xx}" y="{yy}" width="34" height="46" fill="{wc}" stroke="{OL}" stroke-width="3"/>'
        x += w + r.uniform(0, 20)
    return out


def city(t="day", snow=False):
    if t == "day":
        s = sky("#7ec4ec", "#cfeaf6") + sun_char(820, 330, 110) + cloud(80, 260, 1.0) + cloud(560, 420, 0.8)
        g = "#8a8a96"
    elif t == "night":
        s = sky("#0b0e24", "#22264e") + stars(70, 900)
        g = "#3a3a4a"
    else:  # frozen
        s = sky("#0b0e24", "#26305a") + stars(60, 900)
        g = "#e8f0f6"
    out = s + buildings(1450, t != "day", 0.85 if t == "night" else 0.05, snow=snow)
    out += f'<rect x="0" y="1450" width="{W}" height="{H-1450}" fill="{g}" stroke="{OL}" stroke-width="5"/>'
    if not snow:
        out += "".join(f'<rect x="{x}" y="1640" width="90" height="16" fill="#f3ead8" opacity="0.7"/>' for x in range(30, W, 180))
    else:
        out += f'<path d="M0,1450 Q270,1400 540,1440 T{W},1430 V{H} H0 Z" fill="#f4f8fb" stroke="{OL}" stroke-width="5"/>'
    return out


def kitchen(dark=False):
    c = "#f3dcb4" if not dark else "#1e2038"
    out = wall(c, 1300, None if dark else "#ffffff") + window(640, 300, 300, 320, night=dark)
    out += f'<rect x="0" y="1300" width="{W}" height="{H-1300}" fill="{"#b08560" if not dark else "#2a2438"}" stroke="{OL}" stroke-width="5"/>'
    out += f'<rect x="60" y="1180" width="960" height="40" rx="10" fill="{"#e46a5a" if not dark else "#3a3050"}" stroke="{OL}" stroke-width="6"/>'
    out += f'<path d="M140,1220 V1500 M940,1220 V1500" stroke="{OL}" stroke-width="16"/>'
    return out


def coffee(x, y, s=1.0, steam=True):
    out = f'<g transform="translate({x},{y}) scale({s})"><path d="M-80,-90 H80 L66,40 Q60,70 30,70 H-30 Q-60,70 -66,40 Z" fill="#fff" stroke="{OL}" stroke-width="7"/>'
    out += f'<path d="M80,-60 Q140,-60 130,-10 Q120,30 70,20" fill="none" stroke="{OL}" stroke-width="10"/><ellipse cx="0" cy="-90" rx="80" ry="16" fill="#6a3a22" stroke="{OL}" stroke-width="6"/>'
    if steam:
        out += "".join(f'<path d="M{dx},-120 q20,-30 0,-60 q-20,-30 0,-60" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity="0.7"/>' for dx in (-30, 10, 50))
    return out + "</g>"


def school():
    return (sky("#7ec4ec", "#cfeaf6") + sun_char(170, 300, 90) + cloud(560, 260, 0.9)
            + f'<rect x="140" y="720" width="800" height="730" fill="#e8c890" stroke="{OL}" stroke-width="6"/>'
            + f'<path d="M100,720 L540,480 L980,720 Z" fill="#c0504d" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            + f'<circle cx="540" cy="620" r="60" fill="#fbf6ea" stroke="{OL}" stroke-width="5"/><path d="M540,620 V580 M540,620 L568,632" stroke="{OL}" stroke-width="6"/>'
            + "".join(f'<rect x="{x}" y="{y}" width="120" height="120" fill="#cfeaf6" stroke="{OL}" stroke-width="5"/>' for x in (200, 760) for y in (800, 1020))
            + f'<rect x="460" y="1150" width="160" height="300" fill="#7a4a2a" stroke="{OL}" stroke-width="5"/>'
            + ground("#7fb35a", 1450, "#5f9a46"))


def switch_card(on=False):
    bgc = "#f3e3c8" if on else "#141626"
    return (f'<rect width="{W}" height="{H}" fill="{bgc}"/>'
            f'<rect x="290" y="520" width="500" height="760" rx="50" fill="#f8f4ec" stroke="{OL}" stroke-width="12"/>'
            f'<rect x="440" y="680" width="200" height="440" rx="30" fill="#e2dccc" stroke="{OL}" stroke-width="9"/>'
            + (f'<rect x="460" y="700" width="160" height="200" rx="20" fill="#fff" stroke="{OL}" stroke-width="8"/>' if on
               else f'<rect x="460" y="900" width="160" height="200" rx="20" fill="#fff" stroke="{OL}" stroke-width="8"/>')
            + f'<path d="M640,520 Q760,300 900,250" fill="none" stroke="{OL}" stroke-width="0"/>')


def finger():
    sk = "#f2c6a0"
    return (f'<path d="M900,240 L620,760 Q600,800 560,790 Q520,770 540,730 L780,180 Z" fill="{sk}" stroke="{OL}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M560,760 q14,-30 40,-20" fill="none" stroke="#c99a78" stroke-width="6"/>')


def timer_card(text="8:20"):
    return (f'<rect width="{W}" height="{H}" fill="#1c1f44"/>' + stars(60, H, 9)
            + f'<circle cx="540" cy="820" r="330" fill="#e57a6a" stroke="{OL}" stroke-width="12"/><circle cx="540" cy="820" r="280" fill="#fbf6ea" stroke="{OL}" stroke-width="8"/>'
            + f'<rect x="500" y="440" width="80" height="60" rx="12" fill="#e57a6a" stroke="{OL}" stroke-width="8"/>'
            + f'<text x="540" y="890" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="190" fill="{OL}">{text}</text>')


def thermometer(x, y, level=0.15, label="-20°C", s=1.0):
    h = 700
    fill_h = h * level
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-60" y="{-h}" width="120" height="{h+40}" rx="60" fill="#f8f4ec" stroke="{OL}" stroke-width="10"/>'
            f'<rect x="-28" y="{-fill_h}" width="56" height="{fill_h+40}" fill="#4a90d0"/>'
            f'<circle cx="0" cy="80" r="100" fill="#4a90d0" stroke="{OL}" stroke-width="10"/>'
            + "".join(f'<path d="M30,{-h+80+k*90} H60" stroke="{OL}" stroke-width="7"/>' for k in range(7))
            + f'<text x="130" y="{-fill_h+30}" font-family="Poppins" font-weight="700" font-size="120" fill="#cfe8ff" stroke="{OL}" stroke-width="10" paint-order="stroke">{label}</text></g>')


def plant(x, y, s=1.0, dead=False):
    leaf = "#8a7a4a" if dead else "#6ab04c"
    stem = "#7a6a40" if dead else "#4a8a3a"
    head = f'<circle cx="0" cy="-330" r="60" fill="{"#7a6a5a" if dead else "#f2c94c"}" stroke="{OL}" stroke-width="6"/><circle cx="0" cy="-330" r="26" fill="#7a4a2a"/>'
    rot = 'rotate(35 0 -200)' if dead else ''
    return (f'<g transform="translate({x},{y}) scale({s})"><g transform="{rot}">'
            f'<path d="M0,0 Q-10,-150 0,-280" fill="none" stroke="{stem}" stroke-width="16"/>'
            f'<path d="M0,-120 Q-90,-170 -120,-110 Q-60,-80 0,-120 Z" fill="{leaf}" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M0,-180 Q90,-230 120,-170 Q60,-140 0,-180 Z" fill="{leaf}" stroke="{OL}" stroke-width="5"/>' + head + '</g>'
            f'<path d="M-90,0 H90 L70,110 H-70 Z" fill="#c0703a" stroke="{OL}" stroke-width="6"/></g>')


def tree_bare(x, y, s=1.0, snow=False):
    out = (f'<g transform="translate({x},{y}) scale({s})"><path d="M-24,0 L-14,-220 L14,-220 L24,0 Z" fill="#6a4a36" stroke="{OL}" stroke-width="5"/>'
           f'<path d="M0,-200 L-110,-340 M0,-240 L90,-380 M-60,-280 L-90,-400 M50,-310 L130,-330 M0,-220 L10,-420" stroke="#6a4a36" stroke-width="16" stroke-linecap="round"/>')
    if snow:
        out += f'<path d="M-130,-345 l40,-8 M70,-385 l40,-8 M-10,-425 l40,-6" stroke="#f4f8fb" stroke-width="14" stroke-linecap="round"/>'
    return out + "</g>"


def leaf(x, y, rot=0, c="#c8862a"):
    return f'<path d="M{x},{y} q40,-40 80,0 q-40,40 -80,0 Z" fill="{c}" stroke="{OL}" stroke-width="4" transform="rotate({rot} {x+40} {y})"/>'


def rabbit(x, y, s=1.0, sad=False):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="90" ry="70" fill="#e8e0d4" stroke="{OL}" stroke-width="6"/>'
            f'<ellipse cx="-30" cy="-150" rx="22" ry="70" fill="#e8e0d4" stroke="{OL}" stroke-width="6"/><ellipse cx="30" cy="-150" rx="22" ry="70" fill="#e8e0d4" stroke="{OL}" stroke-width="6"/>'
            f'<circle cx="0" cy="-70" r="62" fill="#e8e0d4" stroke="{OL}" stroke-width="6"/>' + face(0, -70, 62, "sad" if sad else "smile") + '</g>')


def fox(x, y, s=1.0, sad=False):
    return (f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="0" rx="100" ry="70" fill="#e07a3a" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M90,10 Q200,-40 170,-110 Q120,-40 80,-20 Z" fill="#e07a3a" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-60,-110 L-40,-190 L-10,-120 Z M60,-110 L40,-190 L10,-120 Z" fill="#e07a3a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<circle cx="0" cy="-80" r="66" fill="#e07a3a" stroke="{OL}" stroke-width="6"/><path d="M-40,-50 Q0,-10 40,-50 Q0,-30 -40,-50 Z" fill="#fff"/>' + face(0, -80, 66, "sad" if sad else "smile") + '</g>')


def fish(x, y, s=1.0, c="#f2a23a", flip=False):
    sx = -s if flip else s
    return (f'<g transform="translate({x},{y}) scale({sx},{s})"><path d="M-80,0 Q0,-60 70,0 Q0,60 -80,0 Z" fill="{c}" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-80,0 L-130,-40 L-120,0 L-130,40 Z" fill="{c}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<circle cx="35" cy="-8" r="10" fill="#fff" stroke="{OL}" stroke-width="3"/><circle cx="37" cy="-7" r="5" fill="{OL}"/></g>')


def shrimp(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-60,0 Q-50,-60 20,-50 Q70,-30 50,20 Q30,40 0,30" fill="none" stroke="#f07a6a" stroke-width="34" stroke-linecap="round"/>'
            f'<path d="M-60,0 Q-50,-60 20,-50 Q70,-30 50,20 Q30,40 0,30" fill="none" stroke="{OL}" stroke-width="4" stroke-dasharray="3 22"/>'
            f'<path d="M60,-30 q60,-50 90,-30 M50,-40 q50,-70 80,-70" fill="none" stroke="{OL}" stroke-width="4"/><circle cx="40" cy="-40" r="6" fill="{OL}"/></g>')


def ocean_section():
    return (f'<rect width="{W}" height="{H}" fill="#0e2a4a"/>'
            + sky("#1e5a8a", "#071a30", 260, H)
            + f'<rect x="0" y="0" width="{W}" height="260" fill="#0b0e24"/>' + stars(30, 200, 11)
            + f'<path d="M0,180 H{W} V340 Q800,380 540,330 T0,350 Z" fill="#dcecf6" stroke="{OL}" stroke-width="6"/>'
            + f'<path d="M0,1700 Q200,1640 380,1690 L440,1560 L520,1560 L580,1690 Q800,1640 {W},1700 V{H} H0 Z" fill="#3a2e3e" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')


def vent_glow():
    return (f'<circle cx="480" cy="1520" r="260" fill="#ff8a3d" opacity="0.18"/>'
            + "".join(f'<circle cx="{480+dx}" cy="{1480-dy}" r="{r}" fill="#8a7a8e" opacity="0.5"/>' for dx, dy, r in ((0, 40, 50), (-20, 120, 60), (20, 210, 70), (0, 310, 80))))


def volcano_bunker():
    return (sky("#0b0e24", "#2a1e3e") + stars(50, 600, 12)
            + f'<path d="M80,760 L420,320 H660 L1000,760 Z" fill="#4a3a44" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            + f'<path d="M430,330 Q540,250 650,330 Z" fill="#ff8a3d" stroke="{OL}" stroke-width="5"/>'
            + smoke(390, 170, 1.0, "#5a4a5e", 0.7)
            + f'<rect x="0" y="760" width="{W}" height="{H-760}" fill="#5a4636" stroke="{OL}" stroke-width="6"/>'
            + f'<path d="M0,760 Q270,720 540,760 T{W},750 V780 H0 Z" fill="#f4f8fb" stroke="{OL}" stroke-width="5"/>'
            + f'<path d="M540,330 Q520,700 560,1000 Q600,1300 540,1700" fill="none" stroke="#ff8a3d" stroke-width="22" opacity="0.6"/>'
            + f'<rect x="80" y="1100" width="920" height="480" rx="40" fill="#f3dcb4" stroke="{OL}" stroke-width="8"/>'
            + "".join(f'<circle cx="{x}" cy="1150" r="18" fill="#ffe08a" stroke="{OL}" stroke-width="4"/>' for x in range(200, 1000, 160)))


def greenhouse():
    out = wall("#2a2e44", 1500) + f'<rect x="0" y="1500" width="{W}" height="{H-1500}" fill="#3a3046" stroke="{OL}" stroke-width="5"/>'
    for x in (200, 540, 880):
        out += (f'<path d="M{x},0 V180" stroke="{OL}" stroke-width="6"/><path d="M{x-90},180 H{x+90} L{x+60},240 H{x-60} Z" fill="#c8c0d8" stroke="{OL}" stroke-width="5"/>'
                f'<path d="M{x-60},240 L{x-200},1300 H{x+200} L{x+60},240 Z" fill="#fff4b0" opacity="0.18"/>')
    for row, y in enumerate((1300, 1560)):
        out += f'<rect x="40" y="{y}" width="1000" height="70" rx="10" fill="#7a5236" stroke="{OL}" stroke-width="5"/>'
        for x in range(110, 1000, 150):
            out += (f'<path d="M{x},{y} Q{x-6},{y-60} {x},{y-110}" fill="none" stroke="#4a8a3a" stroke-width="10"/>'
                    f'<path d="M{x},{y-50} q-50,-30 -70,10 q40,20 70,-10 Z M{x},{y-80} q50,-30 70,10 q-40,20 -70,-10 Z" fill="#6ab04c" stroke="{OL}" stroke-width="4"/>')
    return out


def iceland_map():
    return (f'<rect width="{W}" height="{H}" fill="#14203a"/>' + stars(40, H, 13)
            + f'<path d="M180,860 Q220,700 380,720 Q450,620 560,690 Q700,600 820,720 Q920,760 880,880 Q960,1000 820,1060 Q700,1150 540,1100 Q380,1160 280,1060 Q140,1000 180,860 Z" fill="#e8f2f8" stroke="{OL}" stroke-width="8"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="#ffd86a" stroke="{OL}" stroke-width="4"/><circle cx="{x}" cy="{y}" r="44" fill="#ffd86a" opacity="0.25"/>' for x, y in ((360, 900), (560, 860), (720, 950), (480, 1030)))
            + f'<path d="M600,800 L640,740 L680,800 Z" fill="#ff8a3d" stroke="{OL}" stroke-width="4"/>'
            + f'<text x="540" y="1300" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="120" fill="#e8f2f8">ISLÂNDIA</text>')


def candle_room():
    return (wall("#2a2236", 1400) + f'<circle cx="540" cy="1000" r="560" fill="#ffb060" opacity="0.18"/>'
            + f'<rect x="0" y="1400" width="{W}" height="{H-1400}" fill="#3a2a2e" stroke="{OL}" stroke-width="5"/>'
            + f'<rect x="460" y="1240" width="160" height="40" rx="8" fill="#7a5236" stroke="{OL}" stroke-width="5"/>'
            + f'<rect x="510" y="1140" width="60" height="100" fill="#f8f0dc" stroke="{OL}" stroke-width="5"/><path d="M540,1140 q-26,-40 0,-80 q26,40 0,80 Z" fill="#ffc93c" stroke="{OL}" stroke-width="4"/>')


def thought(cx, cy, inner, r=230):
    return (f'<circle cx="{cx-140}" cy="{cy+r+90}" r="22" fill="#fff" stroke="{OL}" stroke-width="5"/><circle cx="{cx-90}" cy="{cy+r+30}" r="36" fill="#fff" stroke="{OL}" stroke-width="5"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{r*1.3}" ry="{r}" fill="#fff" stroke="{OL}" stroke-width="7"/>' + inner)


def curtain_room(closed=True, sunny=True):
    out = wall("#e8d0a8", 1400, "#ffffff") + floor("#b08560", 1400)
    out += f'<rect x="240" y="300" width="600" height="700" fill="{"#8fd0f0" if sunny else "#2b2f5e"}" stroke="{OL}" stroke-width="8"/>'
    if sunny:
        out += sun_char(540, 560, 120)
    out += f'<rect x="200" y="260" width="680" height="30" rx="14" fill="#7a5236" stroke="{OL}" stroke-width="6"/>'
    if closed:
        out += f'<path d="M230,290 H540 V1040 Q400,1060 230,1040 Z" fill="#c0504d" stroke="{OL}" stroke-width="6"/><path d="M540,290 H850 V1040 Q680,1060 540,1040 Z" fill="#c0504d" stroke="{OL}" stroke-width="6"/>'
    else:
        out += f'<path d="M230,290 H330 Q300,700 330,1040 H230 Z" fill="#c0504d" stroke="{OL}" stroke-width="6"/><path d="M750,290 H850 V1040 H750 Q780,700 750,290 Z" fill="#c0504d" stroke="{OL}" stroke-width="6"/>'
        out += f'<path d="M240,1000 L-100,{H} H1180 L840,1000 Z" fill="#fff2b0" opacity="0.25"/>'
    return out


def shadow_people():
    return f'<ellipse cx="380" cy="1520" rx="240" ry="40" fill="#2a2230" opacity="0.35"/>'


# desenhos novos (25/12/2026): substituem as versões acima, mesma assinatura
from bichos import fox, rabbit, fish, shrimp
from comidas import coffee
from bg33 import city, kitchen
