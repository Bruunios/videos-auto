"""Cenários: Vingadores: Doutor Destino (Terras colidindo, canhão, máscara de bronze, machado, cápsula, Mundo Bélico,
estátuas), Demon Slayer: Castelo Infinito (castelo de portas flutuantes, katana colorida, borboleta, gelo),
E se a Terra fosse reta? (usa earth_tilt/season_split do bg anterior). Desenhos originais."""
import math, random
from bg20 import *
from chars import OL


# ---------- MULTIVERSO ----------
def _earth(cx, cy, r, seed=1, tint="#3a7ac8", land="#5aa05a"):
    rr = random.Random(seed)
    out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{tint}" stroke="{OL}" stroke-width="7"/>'
    for _ in range(5):
        x, y = cx + rr.uniform(-0.55, 0.55) * r, cy + rr.uniform(-0.55, 0.55) * r
        out += (f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r*rr.uniform(0.18,0.34):.0f}" ry="{r*rr.uniform(0.12,0.24):.0f}" '
                f'transform="rotate({rr.randint(-40,40)} {x:.0f} {y:.0f})" fill="{land}" stroke="{OL}" stroke-width="4"/>')
    out += f'<circle cx="{cx - r*0.35}" cy="{cy - r*0.35}" r="{r*0.25}" fill="#ffffff" opacity="0.18"/>'
    return out


def three_earths(gap=1.0, crack=False):
    """três Terras; gap 1 = afastadas, 0 = se tocando"""
    out = starfield(110, 7, "#07061a", "#2a1240")
    d = 300 * gap + 250
    pos = [(540, 960 - d), (540 - d * 0.87, 960 + d * 0.5), (540 + d * 0.87, 960 + d * 0.5)]
    cols = [("#3a7ac8", "#5aa05a"), ("#c8643a", "#e8b04a"), ("#5a3aa8", "#3ac8a0")]
    for i, ((x, y), (t, l)) in enumerate(zip(pos, cols)):
        out += _earth(x, y, 240, i + 2, t, l)
    if crack:
        out += f'<circle cx="540" cy="960" r="150" fill="#fff2a8" opacity="0.85"/>' + explosion(540, 960, 1.2)
    return out


def cannon(x, y, s=1.0, glow=False):
    g = f'<circle cx="300" cy="-150" r="70" fill="#8af0ff" opacity="0.7"/>' if glow else ""
    return (f'<g transform="translate({x},{y}) scale({s})">{g}'
            f'<rect x="-160" y="20" width="320" height="120" rx="20" fill="#4a4e5a" stroke="{OL}" stroke-width="7"/>'
            f'<g transform="rotate(-28)"><rect x="-40" y="-80" width="380" height="130" rx="30" fill="#6a7080" stroke="{OL}" stroke-width="7"/>'
            f'<rect x="300" y="-95" width="60" height="160" rx="16" fill="#3a3e48" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M20,-50 h240" stroke="#9aa0b0" stroke-width="10"/></g>'
            f'<circle cx="-90" cy="140" r="50" fill="#2a2e38" stroke="{OL}" stroke-width="7"/>'
            f'<circle cx="90" cy="140" r="50" fill="#2a2e38" stroke="{OL}" stroke-width="7"/></g>')


def bronze_mask(x, y, s=1.0, cracked=False):
    c = ('<path d="M10,-150 l-30,70 l40,40 l-25,60" stroke="#221c22" stroke-width="8" fill="none"/>' if cracked else "")
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-140,-170 Q0,-230 140,-170 L130,110 Q0,200 -130,110 Z" fill="#b8863e" stroke="{OL}" stroke-width="9"/>'
            f'<path d="M-140,-170 Q0,-230 140,-170 L135,-60 Q0,-90 -135,-60 Z" fill="#d8a85a" opacity="0.5"/>'
            f'<rect x="-100" y="-60" width="70" height="22" rx="8" fill="#14101a"/><rect x="30" y="-60" width="70" height="22" rx="8" fill="#14101a"/>'
            f'<rect x="-12" y="-40" width="24" height="90" fill="#8a6028"/>'
            f'<path d="M-60,80 h120" stroke="#14101a" stroke-width="12" stroke-linecap="round"/>'
            + "".join(f'<circle cx="{sx*115}" cy="{yy}" r="9" fill="#6a4a20"/>' for sx in (-1, 1) for yy in (-120, 0, 80))
            + c + '</g>')


def axe(x, y, rot=0, s=1.0, broken=False):
    head = ('<path d="M150,-20 L240,-110 Q300,-40 260,40 Z" fill="#c8ccd6" stroke="#221c22" stroke-width="7"/>' if broken else
            '<path d="M150,-20 L250,-130 Q340,0 250,130 L150,20 Z" fill="#c8ccd6" stroke="#221c22" stroke-width="7"/>')
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<rect x="-220" y="-16" width="420" height="32" rx="12" fill="#7a5232" stroke="{OL}" stroke-width="7"/>'
            f'{head}<path d="M-200,0 h60" stroke="#c8a040" stroke-width="12"/></g>')


def capsule(x, y, s=1.0, fire=True, open_=False):
    f = (f'<path d="M-60,-120 Q0,-520 60,-120 Z" fill="#ff8a3a" opacity="0.85"/>'
         f'<path d="M-30,-120 Q0,-380 30,-120 Z" fill="#ffe08a"/>') if fire else ""
    d = '<path d="M-70,0 Q0,-90 70,0" fill="#8af0ff" stroke="#221c22" stroke-width="6"/>' if open_ else \
        '<ellipse cx="0" cy="10" rx="50" ry="36" fill="#6ad0ff" stroke="#221c22" stroke-width="6"/>'
    return (f'<g transform="translate({x},{y}) scale({s})">{f}'
            f'<path d="M-100,-100 Q0,-180 100,-100 L120,120 Q0,170 -120,120 Z" fill="#c8ccd6" stroke="{OL}" stroke-width="8"/>'
            f'{d}<path d="M-110,60 h220" stroke="#e5383b" stroke-width="12"/></g>')


def battleworld():
    out = sky("#3a0e1e", "#c8643a")
    out += f'<circle cx="780" cy="420" r="130" fill="#ffcf7a" opacity="0.9"/>'
    r = random.Random(9)
    cols = ["#5a7a3a", "#a8643a", "#4a5a7a", "#8a3a4a", "#c8a04a", "#3a6a6a"]
    for i in range(7):
        y0 = 1050 + i * 120
        out += (f'<path d="M0,{y0} L{r.randint(300,500)},{y0 - r.randint(20,80)} L{W},{y0 + r.randint(-30,30)} L{W},{H} L0,{H} Z" '
                f'fill="{cols[i % len(cols)]}" stroke="{OL}" stroke-width="5"/>')
    # castelo do imperador
    out += f'<path d="M380,1080 v-380 l40,-60 l40,60 v-120 l80,-110 l80,110 v120 l40,-60 l40,60 v380 Z" fill="#2a1a2a" stroke="{OL}" stroke-width="7"/>'
    out += f'<rect x="510" y="900" width="60" height="180" rx="30" fill="#ffcf7a" opacity="0.7"/>'
    return out


def statues(n=5, night=True):
    out = basement() if night else paper_bg("#4a4650")
    for i in range(n):
        x = 130 + i * (820 / max(1, n - 1))
        out += (f'<g transform="translate({x:.0f},1180)"><ellipse cx="0" cy="300" rx="110" ry="26" fill="#000" opacity="0.35"/>'
                f'<rect x="-90" y="240" width="180" height="60" fill="#7a7880" stroke="{OL}" stroke-width="6"/>'
                f'<path d="M-60,240 L-70,60 Q0,10 70,60 L60,240 Z" fill="#a8a6ae" stroke="{OL}" stroke-width="6"/>'
                f'<circle cx="0" cy="0" r="52" fill="#b8b6be" stroke="{OL}" stroke-width="6"/>'
                f'<path d="M-30,-10 h20 M10,-10 h20" stroke="#6a6870" stroke-width="6"/></g>')
    return out


# ---------- CASTELO INFINITO ----------
def inf_castle(red=False, seed=3):
    a, b = ("#2a0a14", "#6a1a2a") if red else ("#120a1e", "#3a1a3a")
    out = sky(a, b)
    r = random.Random(seed)
    for _ in range(9):
        x, y, w, h = r.randint(-100, 1000), r.randint(-100, 1800), r.randint(160, 300), r.randint(200, 340)
        rot = r.choice([0, 90, 180, -90, 15, -15])
        out += (f'<g transform="rotate({rot} {x + w/2} {y + h/2})" opacity="0.55">'
                f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#b8a07a" stroke="{OL}" stroke-width="6"/>'
                + "".join(f'<path d="M{x + w*k/3},{y} v{h}" stroke="#7a5232" stroke-width="5"/>' for k in (1, 2))
                + "".join(f'<path d="M{x},{y + h*k/4} h{w}" stroke="#7a5232" stroke-width="4"/>' for k in (1, 2, 3))
                + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffcf7a" opacity="{r.uniform(0.05,0.3):.2f}"/></g>')
    for k in range(3):  # pisos de madeira flutuando
        y = 1250 + k * 230
        out += f'<path d="M{-50 + k*120},{y} L{700 + k*80},{y - 40} L{760 + k*80},{y + 30} L{-50 + k*120},{y + 70} Z" fill="#7a4a2a" stroke="{OL}" stroke-width="6"/>'
    for x in (150, 540, 930):  # lanternas
        out += (f'<path d="M{x},0 v120" stroke="{OL}" stroke-width="4"/><ellipse cx="{x}" cy="170" rx="45" ry="60" fill="#e5383b" stroke="{OL}" stroke-width="5"/>'
                f'<ellipse cx="{x}" cy="170" rx="70" ry="80" fill="#ff8a3a" opacity="0.25"/>')
    return out


def nichirin(x, y, rot=0, s=1.0, c="#5ac8e0", glow=False):
    g = f'<path d="M-30,0 L400,-6" stroke="{c}" stroke-width="40" opacity="0.35" stroke-linecap="round"/>' if glow else ""
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{g}'
            f'<path d="M-20,-14 Q200,-34 420,-12 Q200,-4 -20,12 Z" fill="{c}" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M0,-6 Q200,-22 400,-12" stroke="#f8f4ec" stroke-width="4" fill="none" opacity="0.7"/>'
            f'<rect x="-44" y="-40" width="24" height="80" rx="8" fill="#c8a040" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="-200" y="-15" width="156" height="30" rx="10" fill="#2a2230" stroke="{OL}" stroke-width="6"/>'
            + "".join(f'<path d="M{-190+i*28},-13 l12,26" stroke="#e8dcc0" stroke-width="4"/>' for i in range(5)) + '</g>')


def butterfly(x, y, s=1.0, c="#c88ae8"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M0,0 C-90,-110 -170,-20 -10,10 C-140,40 -90,140 0,20 Z" fill="{c}" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M0,0 C90,-110 170,-20 10,10 C140,40 90,140 0,20 Z" fill="{c}" stroke="{OL}" stroke-width="5"/>'
            f'<circle cx="-60" cy="-30" r="14" fill="#f8f4ec" opacity="0.8"/><circle cx="60" cy="-30" r="14" fill="#f8f4ec" opacity="0.8"/>'
            f'<rect x="-6" y="-30" width="12" height="70" rx="6" fill="{OL}"/></g>')


def ice(x, y, s=1.0):
    out = f'<g transform="translate({x},{y}) scale({s})">'
    for a in range(0, 360, 60):
        out += (f'<g transform="rotate({a})"><path d="M0,0 L-24,-160 L0,-220 L24,-160 Z" fill="#bfe8f8" stroke="{OL}" stroke-width="5"/>'
                f'<path d="M0,-90 l-40,-40 M0,-90 l40,-40" stroke="#f8fcff" stroke-width="6"/></g>')
    return out + f'<circle r="30" fill="#e8f8ff" stroke="{OL}" stroke-width="5"/></g>'


def ash_burst(x, y, s=1.0, c="#3a2a30"):
    r = random.Random(11)
    return "".join(f'<circle cx="{x + r.uniform(-260,260)*s:.0f}" cy="{y + r.uniform(-300,200)*s:.0f}" r="{r.uniform(6,22)*s:.0f}" '
                   f'fill="{c}" opacity="{r.uniform(0.4,0.9):.2f}"/>' for _ in range(60))


# desenhos novos (25/12/2026): substituem as versões acima, mesma assinatura
from bichos import butterfly
