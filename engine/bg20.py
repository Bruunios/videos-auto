"""Cenários: Duna Parte Dois (deserto, verme, sietch, trono, arena), Spy x Family (escola chique, ondas de pensamento,
bomba), E se o Papai Noel existisse (trenó, telhado com chaminé, biscoitos, presente, velocímetro). Desenhos originais."""
import math, random
from bg19 import *
from chars import OL


# ---------- DESERTO ----------
def desert(t="day", worm=False, seed=5):
    tops = {"day": ("#f2b866", "#f8dca0"), "dusk": ("#6a2a4a", "#f08a4a"), "night": ("#0e1022", "#2a2a4e")}
    a, b = tops.get(t, tops["day"])
    out = sky(a, b)
    if t == "night":
        out += stars(70, 1000, seed) + moon(260, 330, 70) + moon(820, 250, 38)
    elif t == "dusk":
        out += sun(700, 900, 150, "#ffcf7a")
    else:
        out += sun(820, 300, 90, "#fff2c4")
    cols = {"day": ["#e8a85a", "#d8924a", "#c47c3a"], "dusk": ["#c8643a", "#a8502e", "#8a3e26"],
            "night": ["#4a3a4a", "#3a2e3c", "#2c2430"]}[t if t in ("day", "dusk", "night") else "day"]
    r = random.Random(seed)
    for k, (y0, col) in enumerate(zip((1100, 1280, 1450), cols)):
        pts = [f"M0,{H}", f"L0,{y0}"]
        x = 0
        while x < W + 200:
            dx = r.randint(260, 420)
            pts.append(f"Q{x + dx/2},{y0 - r.randint(60, 180)} {x + dx},{y0 + r.randint(-30, 40)}")
            x += dx
        pts.append(f"L{W},{H} Z")
        out += f'<path d="{" ".join(pts)}" fill="{col}" stroke="{OL}" stroke-width="5"/>'
        for i in range(6):
            xx = r.randint(0, W)
            out += f'<path d="M{xx},{y0 + 80 + i*20} q60,-18 120,0" stroke="{OL}" stroke-width="3" fill="none" opacity="0.25"/>'
    if worm:
        out += sandworm(820, 1300, 0.55, False)
    return out


def sandworm(cx, cy, s=1.0, mouth=True):
    """verme gigante saindo da areia (cy = nível da areia)"""
    g = f'<g transform="translate({cx},{cy}) scale({s})">'
    g += f'<path d="M-260,0 Q-280,-700 0,-900 Q280,-700 260,0 Z" fill="#a8845a" stroke="{OL}" stroke-width="10"/>'
    for k in range(1, 8):
        y = -k * 110
        w = 255 - k * 18
        g += f'<path d="M{-w},{y} Q0,{y+40} {w},{y}" stroke="{OL}" stroke-width="7" fill="none" opacity="0.6"/>'
    if mouth:
        g += f'<ellipse cx="0" cy="-860" rx="210" ry="120" fill="#3a1a14" stroke="{OL}" stroke-width="10"/>'
        for k in range(14):
            a = k * 2 * math.pi / 14
            x, y = math.cos(a) * 180, -860 + math.sin(a) * 100
            g += f'<path d="M{x:.0f},{y:.0f} L{x*0.75:.0f},{-860 + math.sin(a)*70:.0f}" stroke="#f0e6c8" stroke-width="14" stroke-linecap="round"/>'
        g += f'<ellipse cx="0" cy="-860" rx="90" ry="50" fill="#f6c86a" opacity="0.55"/>'
    else:
        g += f'<ellipse cx="0" cy="-880" rx="150" ry="60" fill="#8a6a44" stroke="{OL}" stroke-width="8"/>'
    g += f'<path d="M-330,10 Q-200,-60 0,-30 Q200,-60 330,10 Z" fill="#d8a060" stroke="{OL}" stroke-width="6"/>'
    g += f'<circle cx="-300" cy="-80" r="24" fill="#d8a060" opacity="0.8"/><circle cx="310" cy="-120" r="30" fill="#d8a060" opacity="0.8"/>'
    return g + '</g>'


def worm_rider(cx, cy, s=1.0):
    """verme deitado correndo pela areia com uma pessoinha em cima (silhueta)"""
    g = f'<g transform="translate({cx},{cy}) scale({s})">'
    g += f'<path d="M-520,40 Q-300,-160 0,-120 Q300,-90 520,-10 Q300,40 0,40 Q-300,60 -520,40 Z" fill="#a8845a" stroke="{OL}" stroke-width="9"/>'
    for x in range(-420, 500, 90):
        g += f'<path d="M{x},-110 q10,70 0,140" stroke="{OL}" stroke-width="6" opacity="0.5" fill="none"/>'
    g += (f'<g transform="translate(-60,-150)"><circle cx="0" cy="-70" r="26" fill="#3a2e24" stroke="{OL}" stroke-width="5"/>'
          f'<path d="M0,-44 L0,10 M0,-30 L-40,-70 M0,-30 L44,-60 M0,10 L-22,40 M0,10 L24,40" stroke="#3a2e24" stroke-width="16" stroke-linecap="round"/>'
          f'<path d="M44,-60 L120,-10" stroke="#5a4630" stroke-width="7"/></g>')
    g += f'<path d="M-600,60 Q-300,0 0,50 Q300,10 620,60 L620,120 L-600,120 Z" fill="#e0a85e" stroke="{OL}" stroke-width="6"/>'
    for i in range(7):
        g += f'<circle cx="{-560 + i*40}" cy="{30 - i*12}" r="{18 + i*3}" fill="#e8c088" opacity="0.7"/>'
    return g + '</g>'


def sietch():
    out = f'<rect width="{W}" height="{H}" fill="#5a3422"/>'
    out += f'<path d="M0,0 H{W} V420 Q540,180 0,420 Z" fill="#3a2016" stroke="{OL}" stroke-width="8"/>'
    out += f'<ellipse cx="540" cy="900" rx="520" ry="560" fill="#7a4a2e" opacity="0.6"/>'
    for (x, y) in [(160, 800), (920, 760), (300, 1150), (800, 1180)]:
        out += f'<ellipse cx="{x}" cy="{y}" rx="70" ry="110" fill="#2a160e" stroke="{OL}" stroke-width="6"/>'
        out += f'<ellipse cx="{x}" cy="{y+20}" rx="40" ry="60" fill="#f2a84a" opacity="0.35"/>'
    out += f'<rect y="1450" width="{W}" height="{H-1450}" fill="#4a2a1a" stroke="{OL}" stroke-width="6"/>'
    for x in (120, 960):
        out += f'<path d="M{x},1450 l-14,-60 h28 Z" fill="#f2a84a"/><circle cx="{x}" cy="1370" r="22" fill="#ffd27a" opacity="0.8"/>'
    return out


def throne_room(red=False):
    out = f'<rect width="{W}" height="{H}" fill="{"#3a1420" if red else "#2a2440"}"/>'
    for x in (80, 300, 780, 1000):
        out += f'<rect x="{x-50}" y="100" width="100" height="1360" fill="#c8b080" stroke="{OL}" stroke-width="7"/>'
        out += f'<rect x="{x-66}" y="100" width="132" height="50" fill="#a89060" stroke="{OL}" stroke-width="6"/>'
    out += f'<path d="M540,120 L460,260 H620 Z" fill="#e8c860" stroke="{OL}" stroke-width="6"/>'
    out += f'<rect x="400" y="700" width="280" height="420" rx="30" fill="#8a2a3a" stroke="{OL}" stroke-width="8"/>'
    out += f'<path d="M380,700 Q540,540 700,700 Z" fill="#e8c860" stroke="{OL}" stroke-width="8"/>'
    out += f'<rect y="1450" width="{W}" height="{H-1450}" fill="#1e1a2e" stroke="{OL}" stroke-width="6"/>'
    out += f'<path d="M420,1450 L320,{H} H760 L660,1450 Z" fill="#8a2a3a"/>'
    return out


def arena(lit=False):
    out = f'<rect width="{W}" height="{H}" fill="#e8e6e2"/>' if lit else f'<rect width="{W}" height="{H}" fill="#1a1a1e"/>'
    c = "#2a2a2e" if lit else "#3a3a40"
    out += f'<path d="M0,500 Q540,300 {W},500 V1100 H0 Z" fill="{c}" stroke="{OL}" stroke-width="7"/>'
    for row in range(4):
        for k in range(14):
            x = 40 + k * 76 + (row % 2) * 30
            y = 560 + row * 120
            out += f'<circle cx="{x}" cy="{y}" r="22" fill="{"#5a5a60" if lit else "#18181c"}"/><rect x="{x-20}" y="{y+18}" width="40" height="40" rx="10" fill="{"#5a5a60" if lit else "#18181c"}"/>'
    out += f'<rect y="1100" width="{W}" height="{H-1100}" fill="{"#c8c4bc" if lit else "#2a2a30"}" stroke="{OL}" stroke-width="7"/>'
    out += f'<ellipse cx="540" cy="1500" rx="460" ry="150" fill="none" stroke="{OL}" stroke-width="6" opacity="0.4"/>'
    return out


def water_vial(x, y, s=1.0, glow=True):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    if glow:
        g += '<circle cx="0" cy="0" r="170" fill="#6ad0ff" opacity="0.22"/><circle cx="0" cy="0" r="110" fill="#6ad0ff" opacity="0.25"/>'
    g += f'<path d="M-30,-130 H30 V-70 Q90,-30 90,40 Q90,130 0,130 Q-90,130 -90,40 Q-90,-30 -30,-70 Z" fill="#e8f4fa" fill-opacity="0.5" stroke="{OL}" stroke-width="7"/>'
    g += f'<path d="M-84,30 Q0,10 84,30 Q84,124 0,124 Q-84,124 -84,30 Z" fill="#3aa8e8"/>'
    g += f'<rect x="-40" y="-160" width="80" height="34" rx="8" fill="#8a6a44" stroke="{OL}" stroke-width="6"/>'
    return g + '</g>'


def visions():
    """futuro: guerra santa — céu vermelho, multidão em silhueta, bandeiras"""
    out = sky("#3a0a10", "#c83a2a") + sun(540, 760, 220, "#ffb060")
    r = random.Random(9)
    for row in range(3):
        y = 1250 + row * 130
        for k in range(16):
            x = k * 72 + r.randint(-20, 20)
            out += f'<circle cx="{x}" cy="{y-70}" r="26" fill="#1a0a0c"/><rect x="{x-26}" y="{y-46}" width="52" height="120" rx="20" fill="#1a0a0c"/>'
    for x in (180, 520, 880):
        out += f'<path d="M{x},1180 V700" stroke="#1a0a0c" stroke-width="10"/><path d="M{x},700 l140,40 -140,40 Z" fill="#1a0a0c"/>'
    return out


# ---------- SPY x FAMILY ----------
def eden_school():
    out = sky("#8ac8f0", "#d8eefa") + cloud(220, 260, 1.0) + cloud(820, 200, 0.8)
    out += ground("#7ab85a", 1450)
    out += f'<rect x="140" y="640" width="800" height="810" fill="#f2ead8" stroke="{OL}" stroke-width="9"/>'
    out += f'<path d="M100,650 L540,330 L980,650 Z" fill="#3a5a8a" stroke="{OL}" stroke-width="9"/>'
    out += f'<circle cx="540" cy="540" r="70" fill="#f8f4ec" stroke="{OL}" stroke-width="7"/><path d="M540,540 V490 M540,540 L575,560" stroke="{OL}" stroke-width="7"/>'
    for x in (230, 400, 680, 850):
        out += f'<rect x="{x-28}" y="720" width="56" height="700" fill="#e2d8c0" stroke="{OL}" stroke-width="6"/>'
    for x in (300, 780):
        out += f'<rect x="{x-50}" y="800" width="100" height="140" fill="#9ad0f0" stroke="{OL}" stroke-width="6"/>'
    out += f'<path d="M470,1450 V1160 Q540,1080 610,1160 V1450 Z" fill="#7a4a2a" stroke="{OL}" stroke-width="7"/>'
    out += f'<text x="540" y="700" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="54" fill="#3a5a8a">ACADEMIA</text>'
    return out


def mind_waves(x, y, s=1.0, c="#ff7ac8"):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    for k, r in enumerate((60, 110, 160)):
        g += f'<path d="M{-r},0 A{r},{r} 0 0 1 {r},0" fill="none" stroke="{c}" stroke-width="{16 - k*3}" stroke-linecap="round" opacity="{0.95 - k*0.25:.2f}"/>'
    return g + '</g>'


def bomb(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle cx="0" cy="0" r="110" fill="#2a2a32" stroke="{OL}" stroke-width="8"/>'
            f'<circle cx="-36" cy="-36" r="24" fill="#5a5a66"/><rect x="-30" y="-140" width="60" height="40" rx="8" fill="#4a4a56" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M0,-140 Q30,-200 80,-190" stroke="#8a6a44" stroke-width="10" fill="none"/>'
            f'<circle cx="86" cy="-192" r="22" fill="#ffcf3a"/><circle cx="86" cy="-192" r="12" fill="#ff6a2a"/></g>')


def spy_room():
    out = f'<rect width="{W}" height="{H}" fill="#1e2430"/>'
    for y in range(140, 1400, 200):
        out += f'<path d="M0,{y} H{W}" stroke="#262e3c" stroke-width="5"/>'
    out += f'<rect x="200" y="380" width="680" height="480" fill="#f2ead0" stroke="{OL}" stroke-width="8"/>'
    out += f'<rect x="250" y="430" width="200" height="160" fill="#c8b890" stroke="{OL}" stroke-width="5"/>'
    out += f'<rect x="630" y="440" width="200" height="140" fill="#c8b890" stroke="{OL}" stroke-width="5"/>'
    out += f'<path d="M350,590 L730,510 M450,520 L560,760 M730,580 L560,760" stroke="#d23b3b" stroke-width="6"/>'
    out += f'<rect x="460" y="680" width="180" height="140" fill="#c8b890" stroke="{OL}" stroke-width="5"/>'
    out += f'<text x="540" y="930" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="60" fill="#f2c94c">ULTRASSECRETO</text>'
    out += f'<rect y="1450" width="{W}" height="{H-1450}" fill="#141820" stroke="{OL}" stroke-width="6"/>'
    out += f'<path d="M760,120 L600,1450 H1080 V120 Z" fill="#fff6c0" opacity="0.06"/>'
    return out


def orphanage():
    out = sky("#a8b8c8", "#dce4ec") + ground("#8a9a7a", 1450)
    out += house(240, 800, 600, 650, "#d8c8b0", "#7a5a4a", "#5a3a2a")
    out += f'<text x="540" y="760" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="58" fill="{OL}">ORFANATO</text>'
    return out


def peanut(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-40,-90 Q-80,-60 -40,-10 Q-80,40 -40,90 Q0,120 40,90 Q80,40 40,-10 Q80,-60 40,-90 Q0,-120 -40,-90 Z" '
            f'fill="#d8a868" stroke="{OL}" stroke-width="7"/><path d="M-30,-60 q30,10 60,0 M-30,40 q30,10 60,0" stroke="{OL}" stroke-width="4" fill="none" opacity="0.5"/></g>')


# ---------- PAPAI NOEL ----------
def sleigh(x, y, s=1.0, fire=False, reindeer=3):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    if fire:
        for k in range(5):
            g += f'<path d="M{160 + k*40},{-40 + k*8} q90,-40 {200 + k*30},{20 - k*10}" stroke="#ff8a2a" stroke-width="{38 - k*5}" stroke-linecap="round" fill="none" opacity="0.8"/>'
    # renas na frente (à esquerda)
    for i in range(reindeer):
        rx = -260 - i * 190
        g += (f'<ellipse cx="{rx}" cy="-30" rx="70" ry="38" fill="#a8744a" stroke="{OL}" stroke-width="6"/>'
              f'<circle cx="{rx-70}" cy="-80" r="30" fill="#a8744a" stroke="{OL}" stroke-width="6"/>'
              f'<path d="M{rx-80},-108 l-20,-40 m10,20 l-24,-6 M{rx-60},-108 l10,-40 m-6,18 l20,-10" stroke="#5a3a22" stroke-width="7" stroke-linecap="round"/>'
              f'<path d="M{rx-40},0 l-30,40 M{rx+40},0 l30,40" stroke="{OL}" stroke-width="10" stroke-linecap="round"/>'
              + (f'<circle cx="{rx-100}" cy="-76" r="12" fill="#ff3a3a"/>' if i == reindeer - 1 else ""))
        if fire:
            g += f'<path d="M{rx-40},-70 q20,-60 50,-10 q20,-60 40,10" fill="#ffb03a" opacity="0.9"/>'
    g += f'<path d="M{-260 + 70},-30 L-100,-20" stroke="#5a3a22" stroke-width="6"/>'
    g += f'<path d="M-120,-80 Q-130,40 0,40 H200 Q260,40 250,-20 L230,-110 H-80 Z" fill="#c8323a" stroke="{OL}" stroke-width="8"/>'
    g += f'<path d="M-140,70 H230 Q280,70 270,30" stroke="#e8c14a" stroke-width="12" fill="none" stroke-linecap="round"/>'
    g += f'<path d="M-40,-110 Q60,-220 170,-110 Z" fill="#8a5a2e" stroke="{OL}" stroke-width="7"/>'
    g += (f'<circle cx="40" cy="-190" r="34" fill="#f2c6a8" stroke="{OL}" stroke-width="5"/>'
          f'<path d="M6,-200 Q40,-260 80,-200 Z" fill="#d23b3b" stroke="{OL}" stroke-width="5"/>'
          f'<path d="M10,-180 Q40,-120 70,-180" fill="#f8f4ec" stroke="{OL}" stroke-width="4"/>')
    return g + '</g>'


def roof_night(chimney_smoke=True):
    out = sky("#0a0e24", "#26305a") + stars(60, 900, 12) + moon(820, 260, 60)
    out += f'<path d="M-40,1250 L540,880 L1120,1250 V{H} H-40 Z" fill="#6a2a2a" stroke="{OL}" stroke-width="9"/>'
    for k in range(8):
        y = 980 + k * 90
        out += f'<path d="M0,{y + 200} L540,{y - 100 + 40} L1080,{y + 200}" stroke="#4a1a1a" stroke-width="5" fill="none" opacity="0.6"/>'
    out += f'<path d="M-40,1250 L540,880 L1120,1250" stroke="#f8f4ec" stroke-width="30" fill="none" stroke-linejoin="round"/>'
    out += f'<rect x="680" y="760" width="170" height="320" fill="#a8483a" stroke="{OL}" stroke-width="8"/>'
    out += f'<rect x="660" y="730" width="210" height="50" fill="#8a3a2e" stroke="{OL}" stroke-width="7"/>'
    for y in (830, 900, 970):
        out += f'<path d="M680,{y} H850" stroke="{OL}" stroke-width="4" opacity="0.5"/>'
    if chimney_smoke:
        out += smoke(765, 640, 0.6, '#9a9ab0', 0.5)
    out += f'<rect y="1650" width="{W}" height="{H-1650}" fill="#2a1a1e"/>'
    return out


def cookies(x, y, s=1.0, n=3):
    g = f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="40" rx="220" ry="60" fill="#f8f4ec" stroke="{OL}" stroke-width="7"/>'
    for i in range(n):
        cx = -110 + i * 110
        g += f'<circle cx="{cx}" cy="0" r="62" fill="#d8a05a" stroke="{OL}" stroke-width="6"/>'
        for (dx, dy) in [(-20, -14), (18, -22), (8, 18), (-26, 22), (28, 8)]:
            g += f'<circle cx="{cx+dx}" cy="{dy}" r="8" fill="#5a3420"/>'
    g += f'<path d="M150,-160 h70 v170 q0,30 -35,30 q-35,0 -35,-30 Z" fill="#f8f8ff" stroke="{OL}" stroke-width="6"/>'
    return g + '</g>'


def gift(x, y, s=1.0, c="#3a9a5a", rib="#f2c94c"):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-100" y="-80" width="200" height="160" fill="{c}" stroke="{OL}" stroke-width="7"/>'
            f'<rect x="-114" y="-110" width="228" height="44" fill="{c}" stroke="{OL}" stroke-width="7"/>'
            f'<rect x="-16" y="-110" width="32" height="190" fill="{rib}" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M0,-110 Q-70,-190 -60,-120 Z M0,-110 Q70,-190 60,-120 Z" fill="{rib}" stroke="{OL}" stroke-width="5"/></g>')


def gauge(x, y, s=1.0, val=0.95, txt="km/h"):
    a = math.pi * (1 - val)
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += f'<path d="M-260,0 A260,260 0 0 1 260,0 Z" fill="#1e2232" stroke="{OL}" stroke-width="9"/>'
    for k in range(11):
        b = math.pi * (1 - k / 10)
        col = "#ff4a3a" if k >= 8 else "#f8f4ec"
        g += f'<path d="M{math.cos(b)*220:.0f},{-math.sin(b)*220:.0f} L{math.cos(b)*250:.0f},{-math.sin(b)*250:.0f}" stroke="{col}" stroke-width="10"/>'
    g += f'<path d="M0,0 L{math.cos(a)*210:.0f},{-math.sin(a)*210:.0f}" stroke="#ff4a3a" stroke-width="16" stroke-linecap="round"/>'
    g += f'<circle cx="0" cy="0" r="26" fill="#f8f4ec" stroke="{OL}" stroke-width="6"/>'
    g += f'<text x="0" y="-80" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="44" fill="#f8f4ec">{txt}</text>'
    return g + '</g>'


def living_xmas():
    """sala com lareira e árvore à noite"""
    out = f'<rect width="{W}" height="{H}" fill="#3a2a3a"/>'
    out += f'<rect y="1450" width="{W}" height="{H-1450}" fill="#5a3a2a" stroke="{OL}" stroke-width="6"/>'
    out += f'<rect x="120" y="900" width="460" height="550" fill="#a8483a" stroke="{OL}" stroke-width="8"/>'
    out += f'<rect x="90" y="860" width="520" height="60" fill="#8a3a2e" stroke="{OL}" stroke-width="7"/>'
    out += f'<rect x="220" y="1100" width="260" height="350" fill="#1a0e0e" stroke="{OL}" stroke-width="7"/>'
    out += f'<path d="M260,1450 q30,-120 60,-40 q20,-130 60,-10 q30,-90 60,50 Z" fill="#ff9a3a"/>'
    out += f'<ellipse cx="350" cy="1300" rx="160" ry="120" fill="#ffb03a" opacity="0.18"/>'
    out += f'<path d="M820,620 L640,1380 H1000 Z" fill="#2f7a4a" stroke="{OL}" stroke-width="8"/>'
    out += f'<path d="M820,520 l20,44 48,4 -36,30 12,46 -44,-26 -44,26 12,-46 -36,-30 48,-4 Z" fill="#f2c94c" stroke="{OL}" stroke-width="5"/>'
    for (bx, by, c) in [(760, 900, "#e5383b"), (880, 1000, "#f2c94c"), (720, 1150, "#5ab0f0"), (900, 1250, "#e5383b"), (800, 1300, "#f2c94c")]:
        out += f'<circle cx="{bx}" cy="{by}" r="22" fill="{c}" stroke="{OL}" stroke-width="5"/>'
    out += f'<rect x="805" y="1380" width="30" height="70" fill="#6a4a2a"/>'
    return out


def wave_santas(n=5):
    """física quântica: vários Papais Noéis translúcidos espalhados"""
    out = ""
    r = random.Random(4)
    for i in range(n):
        x, y = r.randint(140, 940), r.randint(420, 1250)
        o = 0.25 + 0.12 * (i % 3)
        out += (f'<g opacity="{o:.2f}" transform="translate({x},{y})"><circle cx="0" cy="0" r="60" fill="#f2c6a8"/>'
                f'<path d="M-60,-10 Q0,-120 60,-10 Z" fill="#d23b3b"/><path d="M-50,10 Q0,110 50,10" fill="#f8f4ec"/>'
                f'<rect x="-70" y="60" width="140" height="160" rx="40" fill="#d23b3b"/></g>')
    for k in range(4):
        y = 380 + k * 300
        out += f'<path d="M0,{y} q135,-60 270,0 t270,0 t270,0 t270,0" stroke="#7ad8ff" stroke-width="6" fill="none" opacity="0.5"/>'
    return out


# desenhos novos (25/12/2026): substituem as versões acima, mesma assinatura
from comidas import cookies
