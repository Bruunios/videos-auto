"""Biblioteca de cenários e props vetoriais (canvas 1080x1920)."""
import random
from chars import OL

W, H = 1080, 1920
_gid = [0]


def gid():
    _gid[0] += 1
    return f"g{_gid[0]}"


def sky(top, bottom, y0=0, y1=H):
    i = gid()
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
            f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs>'
            f'<rect x="0" y="{y0}" width="{W}" height="{y1-y0}" fill="url(#{i})"/>')


def ground(color, y=1450, dark=None):
    dark = dark or color
    return (f'<path d="M0,{y} Q{W*0.3},{y-30} {W*0.6},{y} T{W},{y-10} V{H} H0 Z" fill="{color}" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M0,{y+120} Q{W*0.5},{y+90} {W},{y+130} V{H} H0 Z" fill="{dark}" opacity="0.35"/>')


def grass_tufts(y=1470, color="#4f8a3a", n=14, seed=1):
    r = random.Random(seed)
    out = ""
    for _ in range(n):
        x = r.uniform(20, W - 20)
        yy = y + r.uniform(0, 380)
        out += f'<path d="M{x},{yy} l6,-22 l6,22 l6,-16 l6,16" fill="none" stroke="{color}" stroke-width="5" stroke-linecap="round"/>'
    return out


def sun(x, y, r=70, color="#ffe9a8"):
    return (f'<circle cx="{x}" cy="{y}" r="{r*2.2}" fill="{color}" opacity="0.18"/>'
            f'<circle cx="{x}" cy="{y}" r="{r*1.5}" fill="{color}" opacity="0.25"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')


def moon(x, y, r=60):
    return (f'<circle cx="{x}" cy="{y}" r="{r*2.4}" fill="#cfd8ff" opacity="0.10"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f4f1dc" stroke="{OL}" stroke-width="5"/>'
            f'<circle cx="{x-18}" cy="{y-10}" r="12" fill="#e2dcc0"/><circle cx="{x+20}" cy="{y+18}" r="8" fill="#e2dcc0"/>')


def stars(n=40, y1=900, seed=3):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(0,W):.0f}" cy="{r.uniform(0,y1):.0f}" r="{r.uniform(2,4.5):.1f}" fill="#fff8d0" opacity="{r.uniform(.4,.9):.2f}"/>' for _ in range(n))


def cloud(x, y, s=1.0, color="#ffffff", op=0.9):
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{op}">'
            f'<path d="M0,40 Q0,0 40,4 Q60,-30 100,-6 Q140,-24 160,14 Q200,16 196,46 Z" fill="{color}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/></g>')


def smoke(x, y, s=1.0, color="#6b5a6e", op=0.85):
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{op}">'
            f'<circle cx="0" cy="0" r="70" fill="{color}"/><circle cx="70" cy="-30" r="85" fill="{color}"/>'
            f'<circle cx="150" cy="10" r="70" fill="{color}"/><circle cx="60" cy="40" r="70" fill="{color}"/></g>')


def explosion(x, y, s=1.0):
    pts = []
    import math
    for k in range(16):
        a = k / 16 * 2 * math.pi
        rr = 120 if k % 2 == 0 else 70
        pts.append(f"{x + rr*s*math.cos(a):.0f},{y + rr*s*math.sin(a):.0f}")
    pts2 = []
    for k in range(16):
        a = k / 16 * 2 * math.pi + 0.2
        rr = 70 if k % 2 == 0 else 40
        pts2.append(f"{x + rr*s*math.cos(a):.0f},{y + rr*s*math.sin(a):.0f}")
    return (f'<circle cx="{x}" cy="{y}" r="{200*s}" fill="#ffb347" opacity="0.18"/>'
            f'<polygon points="{" ".join(pts)}" fill="#ff8a3d" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<polygon points="{" ".join(pts2)}" fill="#ffe27a"/>')


def house(x, y, w=220, h=200, wall="#f0d9b5", roof="#b5524a", door="#7a4a2a"):
    return (f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{wall}" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{x-20},{y} L{x+w/2},{y-w*0.45} L{x+w+20},{y} Z" fill="{roof}" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/>'
            f'<rect x="{x+w*0.4}" y="{y+h*0.5}" width="{w*0.22}" height="{h*0.5}" fill="{door}" stroke="{OL}" stroke-width="4"/>'
            f'<rect x="{x+w*0.1}" y="{y+h*0.2}" width="{w*0.22}" height="{h*0.22}" fill="#ffe8a8" stroke="{OL}" stroke-width="4"/>'
            f'<rect x="{x+w*0.68}" y="{y+h*0.2}" width="{w*0.22}" height="{h*0.22}" fill="#ffe8a8" stroke="{OL}" stroke-width="4"/></g>')


def church(x, y):
    return (f'<rect x="{x}" y="{y}" width="200" height="260" fill="#f5ecd8" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="{x+60}" y="{y-200}" width="80" height="200" fill="#f5ecd8" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{x+50},{y-200} L{x+100},{y-310} L{x+150},{y-200} Z" fill="#7a5a8a" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{x+100},{y-370} V{y-310} M{x+82},{y-350} H{x+118}" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M{x+70},{y+260} V{y+150} Q{x+100},{y+110} {x+130},{y+150} V{y+260}" fill="#7a4a2a" stroke="{OL}" stroke-width="4"/>')


def tree(x, y, s=1.0, leaf="#5f9a46", trunk="#7a5236"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-22,0 L-14,-160 L14,-160 L22,0 Z" fill="{trunk}" stroke="{OL}" stroke-width="5"/>'
            f'<circle cx="-60" cy="-200" r="80" fill="{leaf}" stroke="{OL}" stroke-width="5"/>'
            f'<circle cx="60" cy="-210" r="80" fill="{leaf}" stroke="{OL}" stroke-width="5"/>'
            f'<circle cx="0" cy="-280" r="95" fill="{leaf}" stroke="{OL}" stroke-width="5"/>'
            f'<circle cx="0" cy="-200" r="70" fill="{leaf}"/></g>')


def fence(y, color="#f3ead8"):
    out = ""
    for x in range(-10, W + 40, 70):
        out += f'<path d="M{x},{y} V{y-120} l25,-25 l25,25 V{y} Z" fill="{color}" stroke="{OL}" stroke-width="4"/>'
    out += f'<rect x="0" y="{y-95}" width="{W}" height="18" fill="{color}" stroke="{OL}" stroke-width="4"/>'
    return out


def wall(color, y1=1400, stripe=None):
    out = f'<rect x="0" y="0" width="{W}" height="{y1}" fill="{color}"/>'
    if stripe:
        for x in range(0, W, 90):
            out += f'<rect x="{x}" y="0" width="45" height="{y1}" fill="{stripe}" opacity="0.25"/>'
    return out


def floor(color, y=1400, plank="#00000018"):
    out = f'<rect x="0" y="{y}" width="{W}" height="{H-y}" fill="{color}" stroke="{OL}" stroke-width="5"/>'
    for yy in range(y + 70, H, 90):
        out += f'<path d="M0,{yy} H{W}" stroke="#000" stroke-opacity="0.12" stroke-width="4"/>'
    return out


def window(x, y, w=260, h=300, sky_c="#bfe2f2", night=False):
    sc = "#2b2f5e" if night else sky_c
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{sc}" stroke="{OL}" stroke-width="6"/>'
            + (moon(x + w * 0.7, y + h * 0.3, 26) if night else cloud(x + 30, y + 90, 0.5))
            + f'<path d="M{x+w/2},{y} V{y+h} M{x},{y+h/2} H{x+w}" stroke="#f3ead8" stroke-width="12"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x-20}" y="{y+h}" width="{w+40}" height="22" fill="#e8dcc4" stroke="{OL}" stroke-width="5"/>')


def frame(x, y, w, h, inner):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#8a5a36" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x+18}" y="{y+18}" width="{w-36}" height="{h-36}" fill="#f8f0dc" stroke="{OL}" stroke-width="4"/>' + inner)


def tablets(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-90,60 V-30 Q-90,-80 -45,-80 Q0,-80 0,-30 V60 Z" fill="#d8d2c4" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M0,60 V-30 Q0,-80 45,-80 Q90,-80 90,-30 V60 Z" fill="#d8d2c4" stroke="{OL}" stroke-width="5"/>'
            + "".join(f'<path d="M-70,{-30+k*18} H-20 M20,{-30+k*18} H70" stroke="#8a8478" stroke-width="5"/>' for k in range(5))
            + '</g>')


def tombstone(x, y, s=1.0, cross=False):
    if cross:
        return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-14,0 V-150 H14 V0 Z M-50,-110 H50 V-84 H-50 Z" fill="#e8e4ee" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/></g>')
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-60,0 V-110 Q-60,-160 0,-160 Q60,-160 60,-110 V0 Z" fill="#c9c4d4" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-30,-100 H30 M-30,-75 H30" stroke="#9a94a8" stroke-width="6"/></g>')


def bars(x0=0, x1=W, y0=0, y1=H, step=120):
    out = ""
    for x in range(x0 + 40, x1, step):
        out += f'<rect x="{x}" y="{y0}" width="26" height="{y1-y0}" fill="#6a6e7c" stroke="{OL}" stroke-width="5"/>'
    out += f'<rect x="{x0}" y="{y0+180}" width="{x1-x0}" height="30" fill="#6a6e7c" stroke="{OL}" stroke-width="5"/>'
    return out


def bunk(x, y):
    return (f'<rect x="{x}" y="{y-420}" width="20" height="440" fill="#5b5f6e" stroke="{OL}" stroke-width="4"/>'
            f'<rect x="{x+420}" y="{y-420}" width="20" height="440" fill="#5b5f6e" stroke="{OL}" stroke-width="4"/>'
            f'<rect x="{x}" y="{y-380}" width="440" height="60" rx="10" fill="#9aa6b8" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="{x}" y="{y-120}" width="440" height="60" rx="10" fill="#9aa6b8" stroke="{OL}" stroke-width="5"/>')


def poster(x, y, w, h, title, sub="", color="#b8323a"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f6ead0" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x+16}" y="{y+16}" width="{w-32}" height="{h*0.18}" fill="{color}"/>'
            f'<path d="M{x+w/2},{y+h*0.32} l22,48 52,6 -38,36 10,52 -46,-26 -46,26 10,-52 -38,-36 52,-6 Z" fill="#3b5ba8" stroke="{OL}" stroke-width="4"/>'
            f'<text x="{x+w/2}" y="{y+h*0.82}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{w*0.15:.0f}" fill="{OL}">{title}</text>'
            f'<text x="{x+w/2}" y="{y+h*0.93}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{w*0.07:.0f}" fill="{color}">{sub}</text>')


def flag_stripes(x, y, w, h):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" stroke="{OL}" stroke-width="5"/>'
    sh = h / 7
    for k in range(0, 7, 2):
        out += f'<rect x="{x}" y="{y+k*sh}" width="{w}" height="{sh}" fill="#c0392b"/>'
    out += f'<rect x="{x}" y="{y}" width="{w*0.42}" height="{sh*4}" fill="#2c4a8a"/>'
    for i in range(3):
        for j in range(4):
            out += f'<circle cx="{x+20+j*w*0.42/4.4}" cy="{y+18+i*sh*4/3.2}" r="5" fill="#fff"/>'
    out += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{OL}" stroke-width="5"/>'
    return out


def columns(y0=300, y1=1450, color="#f4efe4"):
    out = f'<rect x="0" y="{y0-80}" width="{W}" height="80" fill="{color}" stroke="{OL}" stroke-width="5"/>'
    out += f'<path d="M0,{y0-80} L{W/2},{y0-260} L{W},{y0-80} Z" fill="{color}" stroke="{OL}" stroke-width="5"/>'
    for x in range(40, W, 250):
        out += (f'<rect x="{x}" y="{y0}" width="110" height="{y1-y0}" fill="{color}" stroke="{OL}" stroke-width="5"/>'
                + "".join(f'<path d="M{x+22+k*22},{y0+10} V{y1-10}" stroke="#d8d0c0" stroke-width="5"/>' for k in range(4))
                + f'<rect x="{x-14}" y="{y0-24}" width="138" height="28" fill="{color}" stroke="{OL}" stroke-width="5"/>')
    return out


def sea(y=1200, color="#3d6f9e", dark="#2c5478"):
    out = f'<rect x="0" y="{y}" width="{W}" height="{H-y}" fill="{color}" stroke="{OL}" stroke-width="5"/>'
    r = random.Random(5)
    for _ in range(22):
        x = r.uniform(0, W); yy = r.uniform(y + 40, H - 40)
        out += f'<path d="M{x},{yy} q20,-14 40,0 t40,0" fill="none" stroke="#bcd8ee" stroke-width="5" stroke-linecap="round" opacity="0.6"/>'
    return out


def ship(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-300,0 L300,0 L240,90 L-240,90 Z" fill="#5b6270" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="-160" y="-110" width="220" height="110" fill="#7a8190" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="-120" y="-200" width="70" height="90" fill="#6a7180" stroke="{OL}" stroke-width="6"/>'
            + "".join(f'<circle cx="{-130+i*50}" cy="-55" r="12" fill="#ffe8a8" stroke="{OL}" stroke-width="4"/>' for i in range(4))
            + f'<path d="M120,-0 V-150 M120,-150 L200,-120 L120,-95" fill="#c0392b" stroke="{OL}" stroke-width="5"/></g>')


def cliff(x0, x1, top, color="#8a6a5a", dark="#6e5246", net=True):
    out = (f'<path d="M{x0},{H} L{x0+30},{top+200} L{x0-10},{top+80} L{x0+40},{top} L{x1},{top-20} L{x1},{H} Z" '
           f'fill="{color}" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>')
    r = random.Random(7)
    for _ in range(14):
        xx = r.uniform(x0 + 60, x1 - 40); yy = r.uniform(top + 60, H - 100)
        out += f'<path d="M{xx},{yy} l40,10 l-10,30" fill="none" stroke="{dark}" stroke-width="6" stroke-linecap="round"/>'
    if net:
        nx = x0 + 10
        for k in range(7):
            out += f'<path d="M{nx-120+k*40},{top+10} L{nx-160+k*40},{H}" stroke="#d8c08a" stroke-width="6"/>'
        for yy in range(top + 60, H, 70):
            out += f'<path d="M{nx-130 - (yy-top)*0.04},{yy} H{nx+120 - (yy-top)*0.04}" stroke="#d8c08a" stroke-width="5"/>'
    return out


def rope(x, y0, y1):
    return f'<path d="M{x},{y0} V{y1}" stroke="#d8b878" stroke-width="10"/><path d="M{x},{y0} V{y1}" stroke="{OL}" stroke-width="2" stroke-dasharray="10 14" opacity="0.4"/>'


def stretcher(x, y, w=420):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="36" rx="10" fill="#c9b48a" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M{x-40},{y+18} H{x+w+40}" stroke="#7a5a36" stroke-width="12" stroke-linecap="round"/>')


def brick(x, y, s=1.0, rot=-15):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-70" y="-35" width="140" height="70" rx="6" fill="#b5524a" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-40,-20 h20 M10,10 h30 M-55,15 h15" stroke="#8a3a34" stroke-width="6" stroke-linecap="round"/></g>')


def bottle(x, y, s=1.0, rot=10):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M-12,-90 H12 V-50 Q36,-36 36,0 V70 H-36 V0 Q-36,-36 -12,-50 Z" fill="#7a5a2a" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="-36" y="0" width="72" height="34" fill="#f0e2c0" stroke="{OL}" stroke-width="4"/></g>')


def rifle(x, y, s=1.0, rot=-20):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<path d="M-200,-10 H120 V10 H-200 Z" fill="#4a4a52" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M40,-14 H160 L200,40 H120 L90,10 H40 Z" fill="#8a5a36" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/></g>')


def book(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-55" y="-70" width="110" height="140" rx="8" fill="#3a2a26" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M0,-38 V30 M-20,-16 H20" stroke="#e8c14a" stroke-width="8"/></g>')


def medal(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-90,-260 L-20,-40 L20,-40 L90,-260 Z" fill="#4a86d9" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-40,-260 L0,-120 L40,-260" fill="none" stroke="#fff" stroke-width="8" opacity="0.7"/>'
            + "".join(f'<circle cx="{-30+i*30}" cy="-80" r="6" fill="#fff"/>' for i in range(3))
            + f'<path d="M0,-40 L28,30 L104,34 L44,80 L66,154 L0,112 L-66,154 L-44,80 L-104,34 L-28,30 Z" fill="#f2c94c" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<circle cx="0" cy="62" r="34" fill="#e2b13a" stroke="{OL}" stroke-width="5"/><circle cx="-10" cy="50" r="9" fill="#fff6c8"/></g>')


def letter(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-260" y="-170" width="520" height="340" rx="12" fill="#f8f0dc" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M-260,-170 L0,40 L260,-170" fill="none" stroke="{OL}" stroke-width="6"/>'
            f'<circle cx="0" cy="40" r="50" fill="#b8323a" stroke="{OL}" stroke-width="6"/><path d="M-20,40 H20 M0,20 V60" stroke="#f2c94c" stroke-width="8"/></g>')


def newspaper(x, y, s=1.0, rot=-6):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><rect x="-330" y="-430" width="660" height="860" fill="#f1ead8" stroke="{OL}" stroke-width="7"/>'
            f'<text x="0" y="-330" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="56" fill="{OL}">THE DAILY NEWS</text>'
            f'<path d="M-290,-300 H290" stroke="{OL}" stroke-width="5"/>'
            f'<text x="0" y="-150" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="170" fill="#b8323a">GUERRA!</text>'
            f'<rect x="-290" y="-100" width="300" height="240" fill="#cfc6b0" stroke="{OL}" stroke-width="4"/>'
            + "".join(f'<path d="M40,{-90+k*36} H290 M-290,{170+k*36} H290" stroke="#9a9280" stroke-width="10"/>' for k in range(7))
            + '</g>')


def speech(x, y, text, w=480, h=200, fs=90, color="#fff"):
    return (f'<path d="M{x-w/2},{y-h/2} H{x+w/2} V{y+h/2} H{x-40} L{x-110},{y+h/2+70} L{x-100},{y+h/2} H{x-w/2} Z" fill="{color}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<text x="{x}" y="{y+fs*0.35}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{fs}" fill="#b8323a">{text}</text>')


def bignum(text, y=900, fs=520, color="#f2c94c"):
    return (f'<text x="{W/2}" y="{y}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{fs}" fill="{color}" stroke="{OL}" stroke-width="16" paint-order="stroke">{text}</text>')


def heart(x, y, s=1.0, color="#e5566b"):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M0,30 C-60,-20 -40,-70 0,-40 C40,-70 60,-20 0,30 Z" fill="{color}" stroke="{OL}" stroke-width="5"/></g>')


def redcross_card(cx, cy, r=260):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r+60}" fill="#fff" opacity="0.25"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{OL}" stroke-width="10"/>'
            f'<path d="M{cx-r*0.2},{cy-r*0.65} H{cx+r*0.2} V{cy-r*0.2} H{cx+r*0.65} V{cy+r*0.2} H{cx+r*0.2} V{cy+r*0.65} H{cx-r*0.2} V{cy+r*0.2} H{cx-r*0.65} V{cy-r*0.2} H{cx-r*0.2} Z" fill="#d23b3b" stroke="{OL}" stroke-width="8" stroke-linejoin="round"/>')


def hands_rope():
    sk = "#f2c6a0"
    return (rope(540, 0, H)
            + f'<g><rect x="380" y="560" width="320" height="130" rx="60" fill="{sk}" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M430,580 V670 M490,575 V675 M550,575 V675 M610,580 V670" stroke="#c99a78" stroke-width="6"/>'
            f'<path d="M150,660 L380,620 L380,690 L150,760 Z" fill="#6f7f45" stroke="{OL}" stroke-width="8"/>'
            f'<rect x="380" y="900" width="320" height="130" rx="60" fill="{sk}" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M430,920 V1010 M490,915 V1015 M550,915 V1015 M610,920 V1010" stroke="#c99a78" stroke-width="6"/>'
            f'<path d="M930,960 L700,920 L700,990 L930,1060 Z" fill="#6f7f45" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M420,640 q10,8 0,16 M600,980 q10,8 0,16 M470,960 q8,6 0,12" fill="none" stroke="#c0392b" stroke-width="6" stroke-linecap="round"/></g>')


def clock(cx, cy, r=220, h=4, m=0):
    import math
    ah = math.radians(h * 30 + m * 0.5 - 90); am = math.radians(m * 6 - 90)
    return (f'<circle cx="{cx}" cy="{cy}" r="{r+30}" fill="#e57a6a" stroke="{OL}" stroke-width="8"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fbf6ea" stroke="{OL}" stroke-width="6"/>'
            + "".join(f'<path d="M{cx+math.cos(k*math.pi/6)*r*0.82:.0f},{cy+math.sin(k*math.pi/6)*r*0.82:.0f} L{cx+math.cos(k*math.pi/6)*r*0.92:.0f},{cy+math.sin(k*math.pi/6)*r*0.92:.0f}" stroke="{OL}" stroke-width="8"/>' for k in range(12))
            + f'<path d="M{cx},{cy} L{cx+math.cos(ah)*r*0.5:.0f},{cy+math.sin(ah)*r*0.5:.0f}" stroke="{OL}" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M{cx},{cy} L{cx+math.cos(am)*r*0.75:.0f},{cy+math.sin(am)*r*0.75:.0f}" stroke="{OL}" stroke-width="9" stroke-linecap="round"/>'
            f'<circle cx="{cx}" cy="{cy}" r="14" fill="{OL}"/>')
