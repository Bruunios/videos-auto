"""Cenários do vídeo do Onoda (originais)."""
import math, random
from bg12 import *
from chars import OL


def palm(x, y, s=1.0, leaf="#3f7a34"):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += f'<path d="M-14,0 Q-30,-200 10,-420 L34,-416 Q0,-200 14,0 Z" fill="#8a6440" stroke="{OL}" stroke-width="6"/>'
    for a in (-160, -120, -60, -20, 200, 90):
        r = math.radians(a)
        ex, ey = 20 + math.cos(r) * 220, -420 + math.sin(r) * 120 + 60
        g += f'<path d="M20,-420 Q{(20+ex)/2},{-500 if abs(a) < 100 else -470} {ex:.0f},{ey:.0f} Q{(20+ex)/2},{-440} 20,-410 Z" fill="{leaf}" stroke="{OL}" stroke-width="5"/>'
    g += f'<circle cx="10" cy="-405" r="16" fill="#7a5a30" stroke="{OL}" stroke-width="4"/><circle cx="34" cy="-400" r="16" fill="#7a5a30" stroke="{OL}" stroke-width="4"/>'
    return g + "</g>"


def bush(x, y, s=1.0, c="#3a7030"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<circle cx="-70" cy="-40" r="70" fill="{c}" stroke="{OL}" stroke-width="6"/><circle cx="60" cy="-50" r="80" fill="{c}" stroke="{OL}" stroke-width="6"/>'
            f'<circle cx="0" cy="-90" r="85" fill="{c}" stroke="{OL}" stroke-width="6"/><rect x="-140" y="-40" width="280" height="40" fill="{c}"/></g>')


def jungle(night=False, dense=True):
    out = sky("#0e1a20", "#1e3a34") if night else sky("#8ac8b0", "#d8eed8")
    for i, x in enumerate((60, 330, 640, 940)):
        out += palm(x, 1420, 1.6 - 0.15 * (i % 2), "#2e5a2a" if night else "#3f7a34")
    out += f'<rect x="0" y="1380" width="{W}" height="{H-1380}" fill="{"#1e2e1e" if night else "#5a8a3a"}" stroke="{OL}" stroke-width="6"/>'
    if dense:
        for x in (-30, 260, 560, 860, 1110):
            out += bush(x, 1420, 1.1, "#24461f" if night else "#3a7030")
    if night:
        out += f'<rect width="{W}" height="{H}" fill="#0a1020" opacity="0.35"/>'
    return out


def island_map():
    out = f'<rect width="{W}" height="{H}" fill="#4a9ac8"/>'
    for y in range(120, H, 160):
        out += f'<path d="M0,{y} q60,-20 120,0 t120,0 t120,0 t120,0 t120,0 t120,0 t120,0 t120,0 t120,0" fill="none" stroke="#7ab8e0" stroke-width="5"/>'
    out += (f'<path d="M380,520 Q520,430 600,560 Q700,620 660,760 Q760,880 700,1000 Q620,1100 520,1040 Q400,1100 360,960 Q300,840 380,760 Q300,640 380,520 Z" fill="#7ab85a" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M720,1180 Q820,1150 860,1250 Q840,1340 760,1330 Q690,1280 720,1180 Z" fill="#7ab85a" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M250,1200 Q330,1170 360,1240 Q330,1300 260,1280 Z" fill="#7ab85a" stroke="{OL}" stroke-width="7"/>')
    out += (f'<circle cx="520" cy="800" r="34" fill="#e5566b" stroke="{OL}" stroke-width="6"/>'
            f'<text x="540" y="360" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="110" fill="#f8f4ec" stroke="{OL}" stroke-width="12" paint-order="stroke">FILIPINAS</text>')
    return out


def leaflet(x, y, rot=0, s=1.0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-80" y="-105" width="160" height="210" fill="#f8f4ec" stroke="{OL}" stroke-width="5"/>'
            f'<text x="0" y="-40" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="30" fill="#d23b3b">A GUERRA</text>'
            f'<text x="0" y="0" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="30" fill="#d23b3b">ACABOU</text>'
            + "".join(f'<rect x="-56" y="{30+i*20}" width="112" height="8" rx="4" fill="#bcb4a4"/>' for i in range(3)) + "</g>")


def letter(x, y, rot=0, s=1.0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-150" y="-100" width="300" height="200" fill="#f2e6c8" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-150,-100 L0,20 L150,-100" fill="none" stroke="{OL}" stroke-width="6"/><circle cx="0" cy="20" r="26" fill="#d23b3b" stroke="{OL}" stroke-width="4"/></g>')


def plane(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-160,0 Q-150,-30 120,-26 Q170,-20 170,0 Q170,20 120,24 Q-150,30 -160,0 Z" fill="#b8bcc4" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-20,-10 L-80,-120 L-40,-120 L50,-10 Z M-20,10 L-80,120 L-40,120 L50,10 Z" fill="#9aa0aa" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-150,-4 L-180,-70 L-150,-70 L-110,-6 Z" fill="#9aa0aa" stroke="{OL}" stroke-width="5"/>'
            + "".join(f'<circle cx="{40+i*30}" cy="-6" r="8" fill="#5ab8e0" stroke="{OL}" stroke-width="3"/>' for i in range(3)) + "</g>")


def counter_card(text, sub="", c="#f2c94c", bgc="#1a2418"):
    return (f'<rect width="{W}" height="{H}" fill="{bgc}"/>'
            f'<text x="540" y="1000" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="300" fill="{c}" stroke="{OL}" stroke-width="16" paint-order="stroke">{text}</text>'
            f'<text x="540" y="1150" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="90" fill="#f8f4ec">{sub}</text>')


def food(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-200,0 Q-160,-90 -80,-110 Q-130,-60 -140,10 Z" fill="#f2d24a" stroke="{OL}" stroke-width="6"/>'
            f'<circle cx="20" cy="-40" r="70" fill="#7a5230" stroke="{OL}" stroke-width="6"/><circle cx="0" cy="-60" r="10" fill="#3a2614"/><circle cx="34" cy="-64" r="10" fill="#3a2614"/>'
            f'<path d="M110,0 Q110,-80 200,-80 Q290,-80 290,0 Z" fill="#f8f4ec" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M100,0 H300 Q290,50 200,50 Q110,50 100,0 Z" fill="#7a5a8a" stroke="{OL}" stroke-width="6"/></g>')


def sword(x, y, rot=0, s=1.0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<path d="M-30,-20 Q160,-60 380,-30 Q170,-30 -30,10 Z" fill="#dfe4ea" stroke="{OL}" stroke-width="6"/>'
            f'<ellipse cx="-40" cy="-4" rx="14" ry="44" fill="#c9a23a" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="-200" y="-18" width="150" height="34" rx="12" fill="#3a2a2a" stroke="{OL}" stroke-width="6"/>'
            + "".join(f'<path d="M{-185+i*30},-16 l14,30" stroke="#c8b89a" stroke-width="5"/>' for i in range(5)) + "</g>")


def tokyo_70s():
    out = sky("#a8cce0", "#e8f0f0")
    r = random.Random(4)
    x = 0
    while x < W:
        w = r.randint(140, 220); h = r.randint(500, 1000)
        c = r.choice(["#8a96a8", "#a8a0a0", "#7a8698", "#b0a898"])
        out += f'<rect x="{x}" y="{1400-h}" width="{w}" height="{h}" fill="{c}" stroke="{OL}" stroke-width="6"/>'
        for yy in range(1400 - h + 40, 1360, 70):
            for xx in range(x + 20, x + w - 30, 46):
                out += f'<rect x="{xx}" y="{yy}" width="26" height="36" fill="#d8ecf4" stroke="{OL}" stroke-width="2"/>'
        x += w + 10
    out += f'<rect x="0" y="1400" width="{W}" height="{H-1400}" fill="#4a4a54" stroke="{OL}" stroke-width="6"/>'
    out += "".join(f'<rect x="{x}" y="1640" width="80" height="14" fill="#e8e0c8"/>' for x in range(20, W, 160))
    return out


def car_p(x, y, s=1.0, c="#d9534f"):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-170,0 V-50 Q-160,-70 -110,-74 L-70,-130 H80 L120,-74 Q170,-70 175,-40 V0 Z" fill="{c}" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M-56,-120 H0 V-78 H-90 Z M16,-120 H72 L104,-78 H16 Z" fill="#bfe2f2" stroke="{OL}" stroke-width="5"/>'
            f'<circle cx="-100" cy="0" r="36" fill="#2a2a30" stroke="{OL}" stroke-width="6"/><circle cx="110" cy="0" r="36" fill="#2a2a30" stroke="{OL}" stroke-width="6"/></g>')


def tv(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-40,-200 L0,-150 L40,-200" fill="none" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="-170" y="-150" width="340" height="250" rx="30" fill="#8a5a36" stroke="{OL}" stroke-width="7"/>'
            f'<rect x="-140" y="-124" width="230" height="196" rx="30" fill="#9ab8c8" stroke="{OL}" stroke-width="6"/>'
            f'<circle cx="130" cy="-80" r="16" fill="#e8c14a" stroke="{OL}" stroke-width="4"/><circle cx="130" cy="-30" r="16" fill="#e8c14a" stroke="{OL}" stroke-width="4"/>'
            f'<path d="M-120,100 L-140,150 M120,100 L140,150" stroke="{OL}" stroke-width="10"/></g>')


def cow(x, y, s=1.0, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x},{y}) scale({s*f},{s})">'
            f'<rect x="-110" y="-30" width="22" height="90" fill="#f8f4ec" stroke="{OL}" stroke-width="5"/><rect x="70" y="-30" width="22" height="90" fill="#f8f4ec" stroke="{OL}" stroke-width="5"/>'
            f'<ellipse cx="0" cy="-60" rx="150" ry="80" fill="#f8f4ec" stroke="{OL}" stroke-width="6"/>'
            f'<ellipse cx="-40" cy="-80" rx="44" ry="30" fill="#2a2a30"/><ellipse cx="60" cy="-40" rx="34" ry="24" fill="#2a2a30"/>'
            f'<ellipse cx="160" cy="-110" rx="56" ry="50" fill="#f8f4ec" stroke="{OL}" stroke-width="6"/><ellipse cx="190" cy="-90" rx="30" ry="22" fill="#f2b8b0" stroke="{OL}" stroke-width="4"/>'
            f'<circle cx="150" cy="-124" r="7" fill="{OL}"/><path d="M130,-150 l-16,-26 M190,-150 l14,-26" stroke="{OL}" stroke-width="7" stroke-linecap="round"/></g>')


def farm():
    out = sky("#9ad0f0", "#f0e8c8") + sun(860, 300, 80) if "sun" in globals() else sky("#9ad0f0", "#f0e8c8")
    out += f'<path d="M0,1200 Q300,1100 600,1180 T{W},1150 V1500 H0 Z" fill="#8ab858" stroke="{OL}" stroke-width="6"/>'
    out += f'<rect x="0" y="1380" width="{W}" height="{H-1380}" fill="#a8c860" stroke="{OL}" stroke-width="6"/>'
    for x in range(20, W, 150):
        out += f'<rect x="{x}" y="1280" width="20" height="130" fill="#a87a4a" stroke="{OL}" stroke-width="4"/>'
    out += f'<path d="M0,1310 H{W} M0,1360 H{W}" stroke="#a87a4a" stroke-width="12"/>'
    out += tree(140, 1220, 1.0)
    return out


def flag_br(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-180" y="-120" width="360" height="240" fill="#2a9a4a" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M0,-96 L150,0 L0,96 L-150,0 Z" fill="#f2d24a" stroke="{OL}" stroke-width="5"/>'
            f'<circle cx="0" cy="0" r="58" fill="#2a4a9a" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-56,-10 Q0,-30 56,10" fill="none" stroke="#f8f4ec" stroke-width="10"/></g>')


# desenhos novos (25/12/2026): substituem as versões acima, mesma assinatura
from bichos import cow, car_p
from comidas import food
