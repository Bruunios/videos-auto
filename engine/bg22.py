"""Cenários: Duna: Parte Três (nave da Guilda com escudo, anel Atreides, lenço azul), Frieren (floresta de fantasia,
chuva de meteoros, estátua do herói, anel de flor, círculo mágico, balança, terra das almas), E se os dinossauros não
tivessem sido extintos? (asteroide, tiranossauro, galinha, mamífero pequeno, dinossauroide, mundo pré-histórico).
Desenhos originais."""
import math, random
from bg21 import *


# ---------- Duna: Parte Três ----------
def guild_ship(x, y, s=1.0, shield=True, broken=False):
    out = f'<g transform="translate({x},{y}) scale({s})">'
    if shield and not broken:
        out += f'<ellipse cx="0" cy="-20" rx="420" ry="260" fill="#6ad0ff" opacity="0.18" stroke="#6ad0ff" stroke-width="8"/>'
    if broken:
        out += "".join(f'<path d="M{a},{-200+b} l40,30 l-20,40" stroke="#6ad0ff" stroke-width="6" fill="none" opacity="0.7"/>'
                       for a, b in ((-300, 0), (-120, -60), (100, -40), (280, 20)))
    out += (f'<ellipse cx="0" cy="0" rx="330" ry="110" fill="#5a5a6a" stroke="{OL}" stroke-width="9"/>'
            f'<ellipse cx="0" cy="-40" rx="170" ry="80" fill="#7a7a8e" stroke="{OL}" stroke-width="8"/>'
            f'<rect x="-250" y="40" width="500" height="40" rx="18" fill="#3a3a48" stroke="{OL}" stroke-width="7"/>'
            + "".join(f'<circle cx="{cx}" cy="10" r="16" fill="#f2c94c" stroke="{OL}" stroke-width="5"/>' for cx in (-200, -100, 0, 100, 200))
            + '</g>')
    return out


def atreides_ring(x, y, s=1.0, glow=True):
    out = f'<g transform="translate({x},{y}) scale({s})">'
    if glow:
        out += '<circle cx="0" cy="0" r="230" fill="#f2c94c" opacity="0.18"/>'
    out += (f'<circle cx="0" cy="40" r="150" fill="none" stroke="#e8b040" stroke-width="44"/>'
            f'<circle cx="0" cy="40" r="150" fill="none" stroke="{OL}" stroke-width="6"/>'
            f'<circle cx="0" cy="40" r="128" fill="none" stroke="{OL}" stroke-width="5"/>'
            f'<ellipse cx="0" cy="-120" rx="90" ry="70" fill="#2a6a4a" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M-50,-110 Q0,-170 50,-110 Q20,-120 0,-95 Q-20,-120 -50,-110 Z" fill="#f2c94c" stroke="{OL}" stroke-width="4"/>'
            '</g>')
    return out


def blue_scarf(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-260,-60 Q0,-120 260,-60 L240,20 Q0,-30 -240,20 Z" fill="#3a6ad8" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M180,0 Q220,140 160,260 L110,250 Q150,140 120,10 Z" fill="#2e58b8" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M-200,-40 Q0,-90 200,-40" stroke="#8ab0ff" stroke-width="6" fill="none" opacity="0.7"/></g>')


def stone_flash():
    return (f'<rect width="{W}" height="{H}" fill="#fff6e0"/>'
            + "".join(f'<path d="M540,900 L{540+1400*math.cos(a/57.3):.0f},{900+1400*math.sin(a/57.3):.0f}" stroke="#ffb03a" '
                      f'stroke-width="{30 if i % 2 else 12}" opacity="0.55"/>' for i, a in enumerate(range(0, 360, 15)))
            + '<circle cx="540" cy="900" r="260" fill="#ffffff"/>')


def two_faces(c1="#efc6a2", c2="#c4c8d2"):
    """rosto partido ao meio: metade Paul, metade dançarino facial"""
    return (f'<rect width="{W}" height="{H}" fill="#1a1426"/>'
            f'<path d="M540,420 A330,380 0 0,0 540,1180 Z" fill="{c1}" stroke="{OL}" stroke-width="10"/>'
            f'<path d="M540,420 A330,380 0 0,1 540,1180 Z" fill="{c2}" stroke="{OL}" stroke-width="10"/>'
            f'<path d="M540,420 Q330,380 250,700 Q300,520 540,500 Z" fill="#4a2a16" stroke="{OL}" stroke-width="7"/>'
            f'<circle cx="420" cy="760" r="34" fill="{OL}"/><circle cx="660" cy="760" r="34" fill="#5a3a6a"/>'
            f'<circle cx="660" cy="760" r="14" fill="#f2f2f2"/>'
            f'<path d="M430,960 Q540,1000 650,960" stroke="{OL}" stroke-width="10" fill="none"/>'
            f'<path d="M540,400 L540,1200" stroke="#ff7ac8" stroke-width="8" stroke-dasharray="30,20"/>')


# ---------- Frieren ----------
def fantasy_forest(night=False, seed=4):
    out = sky("#0e1630", "#2a3a6a") if night else sky("#8ad0f0", "#e6f4f0")
    if night:
        out += stars(60, 900, seed) + moon(820, 300, 60)
    r = random.Random(seed)
    for x0, col in ((-100, "#7a8ab0" if not night else "#2a3050"), (400, "#8a9ac0" if not night else "#323a5e")):
        out += f'<path d="M{x0},1200 L{x0+380},520 L{x0+760},1200 Z" fill="{col}" stroke="{OL}" stroke-width="6"/>'
        out += f'<path d="M{x0+300},660 L{x0+380},520 L{x0+460},660 L{x0+410},630 L{x0+380},680 L{x0+350},630 Z" fill="#f4f4f8" stroke="{OL}" stroke-width="4"/>'
    out += ground("#5a9a4a" if not night else "#24402e", 1250)
    out += f'<path d="M420,{H} Q520,1500 540,1250 Q560,1500 700,{H} Z" fill="#d8c08a" stroke="{OL}" stroke-width="5"/>'
    for i in range(9):
        x = r.choice([r.randint(-40, 330), r.randint(760, 1120)])
        out += tree(x, 1300 + r.randint(0, 260), r.uniform(0.9, 1.5), "#3f7a3a" if not night else "#1e3a2a")
    return out


def meteor_shower(n=14, seed=7):
    out = sky("#060a1e", "#1e2a5a") + stars(90, 1300, seed)
    r = random.Random(seed)
    for _ in range(n):
        x, y, L = r.randint(0, W + 200), r.randint(0, 1000), r.randint(160, 360)
        out += (f'<path d="M{x},{y} l{-L},{L*0.6:.0f}" stroke="#bfe6ff" stroke-width="7" stroke-linecap="round" opacity="0.85"/>'
                f'<circle cx="{x}" cy="{y}" r="9" fill="#ffffff"/>')
    out += ground("#1e2a3a", 1350) + f'<path d="M0,1350 Q300,1290 600,1340 T{W},1330" fill="none" stroke="{OL}" stroke-width="6"/>'
    return out


def hero_statue(x, y, s=1.0, hair="#9a9a9e"):
    """estátua de pedra do herói (x = centro, y = base do pedestal)"""
    st = "#a8a8ac"
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-170" y="-170" width="340" height="170" fill="#8a8a90" stroke="{OL}" stroke-width="8"/>'
            f'<rect x="-200" y="-200" width="400" height="40" fill="#9a9aa0" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M-60,-200 L-50,-430 L50,-430 L60,-200 Z" fill="{st}" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M-90,-560 L90,-560 L70,-420 L-70,-420 Z" fill="{st}" stroke="{OL}" stroke-width="7"/>'
            f'<circle cx="0" cy="-630" r="70" fill="{st}" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M-70,-650 Q0,-730 70,-650 Q40,-690 0,-680 Q-40,-690 -70,-650 Z" fill="{hair}" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M90,-540 L170,-660" stroke="{OL}" stroke-width="30" stroke-linecap="round"/>'
            f'<path d="M90,-540 L170,-660" stroke="{st}" stroke-width="20" stroke-linecap="round"/>'
            f'<path d="M170,-660 L210,-900" stroke="{OL}" stroke-width="26"/><path d="M170,-660 L210,-900" stroke="#c8c8d0" stroke-width="16"/>'
            f'<path d="M140,-680 L200,-650" stroke="{OL}" stroke-width="18"/>'
            f'<text x="0" y="-60" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="46" fill="#4a4a50">HERÓI</text></g>')


def lotus_ring(x, y, s=1.0, glow=True):
    out = f'<g transform="translate({x},{y}) scale({s})">'
    if glow:
        out += '<circle cx="0" cy="0" r="240" fill="#ff9ac8" opacity="0.18"/>'
    out += (f'<circle cx="0" cy="60" r="140" fill="none" stroke="#d8d8e4" stroke-width="36"/>'
            f'<circle cx="0" cy="60" r="140" fill="none" stroke="{OL}" stroke-width="5"/>'
            f'<circle cx="0" cy="60" r="122" fill="none" stroke="{OL}" stroke-width="4"/>')
    for a in range(0, 360, 60):
        out += (f'<ellipse cx="{50*math.cos(a/57.3):.0f}" cy="{-90+50*math.sin(a/57.3):.0f}" rx="46" ry="26" '
                f'transform="rotate({a} {50*math.cos(a/57.3):.0f} {-90+50*math.sin(a/57.3):.0f})" fill="#ff9ac8" stroke="{OL}" stroke-width="5"/>')
    out += f'<circle cx="0" cy="-90" r="26" fill="#f2c94c" stroke="{OL}" stroke-width="5"/></g>'
    return out


def magic_circle(x, y, s=1.0, c="#6ad0ff"):
    out = f'<g transform="translate({x},{y}) scale({s})" opacity="0.9">'
    out += f'<circle r="300" fill="{c}" opacity="0.12"/><circle r="300" fill="none" stroke="{c}" stroke-width="10"/>'
    out += f'<circle r="230" fill="none" stroke="{c}" stroke-width="6"/>'
    pts = " ".join(f"{230*math.cos((a*144-90)/57.3):.0f},{230*math.sin((a*144-90)/57.3):.0f}" for a in range(5))
    out += f'<polygon points="{pts}" fill="none" stroke="{c}" stroke-width="7"/>'
    for a in range(0, 360, 30):
        out += f'<circle cx="{265*math.cos(a/57.3):.0f}" cy="{265*math.sin(a/57.3):.0f}" r="10" fill="{c}"/>'
    return out + '</g>'


def staff(x, y, s=1.0, rot=0, c="#6ad0ff"):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<rect x="-14" y="-200" width="28" height="560" rx="12" fill="#8a5a32" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M0,-200 Q-90,-260 -50,-340 Q0,-300 0,-240 Q0,-300 50,-340 Q90,-260 0,-200 Z" fill="#d8d8e4" stroke="{OL}" stroke-width="6"/>'
            f'<circle cx="0" cy="-270" r="34" fill="{c}" stroke="{OL}" stroke-width="6"/>'
            f'<circle cx="-10" cy="-280" r="10" fill="#fff" opacity="0.8"/></g>')


def scale_balance(x, y, s=1.0, tilt=0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-14" y="-300" width="28" height="420" fill="#c8a040" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="-120" y="110" width="240" height="40" rx="10" fill="#c8a040" stroke="{OL}" stroke-width="6"/>'
            f'<g transform="rotate({tilt} 0 -300)"><rect x="-300" y="-312" width="600" height="24" rx="10" fill="#e8c060" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M-280,-300 L-360,-120 M-280,-300 L-200,-120 M280,-300 L200,-120 M280,-300 L360,-120" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-380,-120 Q-280,-50 -180,-120 Z" fill="#e8c060" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M180,-120 Q280,-50 380,-120 Z" fill="#e8c060" stroke="{OL}" stroke-width="6"/></g>'
            f'<circle cx="0" cy="-300" r="22" fill="#e5383b" stroke="{OL}" stroke-width="6"/></g>')


def soul_land():
    out = sky("#f8d88a", "#fff4dc")
    out += '<circle cx="540" cy="700" r="380" fill="#ffffff" opacity="0.5"/>'
    for (x, y, s) in ((150, 1150, 1.4), (500, 1250, 1.8), (880, 1150, 1.4), (300, 1450, 1.6), (800, 1450, 1.6), (540, 1650, 2.0)):
        out += cloud(x, y, s, "#fff8ea", 0.95)
    out += "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#ffffff" opacity="0.9"/>' for x, y in
                   ((200, 500), (330, 380), (760, 420), (900, 600), (620, 300), (450, 560)))
    return out


def funeral():
    out = sky("#7a8494", "#b8c0c8") + ground("#5a6a4a", 1350)
    out += tombstone(540, 1300, 1.6, False)
    for x in (380, 450, 630, 700):
        out += f'<circle cx="{x}" cy="1380" r="26" fill="#f2f2f2" stroke="{OL}" stroke-width="5"/><circle cx="{x}" cy="1380" r="9" fill="#f2c94c"/>'
    return out


def exam_hall():
    return columns(300, 1450, "#e8e0d0") + floor("#b8a88a", 1450) + magic_circle(540, 900, 0.9, "#c88ae8")


# ---------- Dinossauros ----------
def prehistoric(t="day", seed=3):
    tops = {"day": ("#f2b866", "#f8e8b0"), "dark": ("#1a1414", "#4a2a20"), "fire": ("#3a0e0e", "#e8582a")}
    a, b = tops.get(t, tops["day"])
    out = sky(a, b)
    out += (f'<path d="M620,1150 L800,700 L860,720 L1040,1150 Z" fill="{"#6a4a3a" if t == "day" else "#2a1a16"}" stroke="{OL}" stroke-width="7"/>'
            f'<path d="M800,700 L830,640 L860,720 Z" fill="#e8582a" stroke="{OL}" stroke-width="5"/>')
    if t == "day":
        out += smoke(830, 560, 0.9, "#8a7a7a", 0.7) + sun(220, 300, 80)
    else:
        out += smoke(830, 560, 1.4, "#3a2e2e", 0.85) + smoke(300, 400, 1.6, "#2a2222", 0.8)
    out += ground("#5a8a3a" if t == "day" else "#2e3a22", 1300)
    r = random.Random(seed)
    for i in range(6):
        x = r.choice([r.randint(-40, 260), r.randint(820, 1100)])
        out += palm(x, 1350 + r.randint(0, 250), r.uniform(1.0, 1.6), "#3f7a34" if t == "day" else "#24361e")
    return out


def asteroid(x, y, s=1.0, fire=True):
    out = f'<g transform="translate({x},{y}) scale({s})">'
    if fire:
        out += (f'<path d="M-60,-60 L-520,-520 L-360,-560 L-20,-110 Z" fill="#ffb03a" opacity="0.8"/>'
                f'<path d="M-40,-40 L-420,-460 L-300,-480 L-10,-90 Z" fill="#fff0a0" opacity="0.8"/>')
    out += (f'<path d="M-110,-40 Q-120,-120 -30,-130 Q60,-150 110,-70 Q150,20 90,100 Q0,150 -80,100 Q-150,40 -110,-40 Z" '
            f'fill="#6a5a52" stroke="{OL}" stroke-width="9"/>'
            f'<circle cx="-30" cy="-40" r="26" fill="#4a3e38" stroke="{OL}" stroke-width="5"/>'
            f'<circle cx="50" cy="40" r="18" fill="#4a3e38" stroke="{OL}" stroke-width="5"/>'
            f'<circle cx="-60" cy="60" r="12" fill="#4a3e38" stroke="{OL}" stroke-width="4"/></g>')
    return out


def earth_impact(hit=False):
    out = starfield(90, 5)
    out += (f'<circle cx="540" cy="1100" r="430" fill="#3a7ac8" stroke="{OL}" stroke-width="10"/>'
            f'<path d="M300,900 Q380,820 460,880 Q520,960 470,1040 Q420,1100 360,1060 Q290,1000 300,900 Z" fill="#5aa05a" stroke="{OL}" stroke-width="6"/>'
            f'<path d="M560,1000 Q640,960 720,1020 Q760,1120 690,1200 Q600,1240 580,1150 Z" fill="#5aa05a" stroke="{OL}" stroke-width="6"/>')
    if hit:
        out += (f'<circle cx="470" cy="1000" r="150" fill="#ffb03a" opacity="0.6"/><circle cx="470" cy="1000" r="80" fill="#fff0a0"/>')
    else:
        out += f'<circle cx="470" cy="1000" r="18" fill="#e5383b" stroke="{OL}" stroke-width="5"/>'
    return out


def trex(x, y, s=1.0, flip=False, c="#5a9a4a", roar=True):
    """tiranossauro estilizado (x = centro, y = pés)"""
    f = -1 if flip else 1
    jaw = "M150,-560 L330,-520 L300,-490 L160,-500 Z" if not roar else "M150,-540 L320,-470 L290,-440 L150,-490 Z"
    return (f'<g transform="translate({x},{y}) scale({s*f},{s})">'
            f'<path d="M-380,-420 Q-200,-470 -60,-480 L-120,-400 Q-260,-380 -380,-420 Z" fill="{c}" stroke="{OL}" stroke-width="8"/>'
            f'<ellipse cx="0" cy="-400" rx="170" ry="130" fill="{c}" stroke="{OL}" stroke-width="9"/>'
            f'<path d="M-40,-300 L-70,-60 L-10,-60 L30,-290 Z" fill="{c}" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M60,-300 L60,0 L130,0 L120,-290 Z" fill="{c}" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M-90,-10 L-110,0 L0,0 L-10,-10 Z" fill="{c}" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M100,-480 Q120,-560 140,-600 L330,-590 Q360,-560 330,-530 L160,-520 Q150,-470 120,-420 Z" fill="{c}" stroke="{OL}" stroke-width="9"/>'
            f'<path d="{jaw}" fill="{c}" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M200,-525 l10,18 l10,-18 l10,18 l10,-18 l10,18 l10,-18" stroke="#fff" stroke-width="5" fill="none"/>'
            f'<circle cx="230" cy="-570" r="14" fill="#fff" stroke="{OL}" stroke-width="4"/><circle cx="234" cy="-570" r="6" fill="{OL}"/>'
            f'<path d="M130,-400 L180,-360 L170,-340" stroke="{OL}" stroke-width="10" fill="none" stroke-linecap="round"/></g>')


def chicken(x, y, s=1.0, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x},{y}) scale({s*f},{s})">'
            f'<path d="M-20,-20 L-30,60 M30,-20 L40,60" stroke="#e8a030" stroke-width="12" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="-110" rx="130" ry="100" fill="#fbf6ee" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M-120,-150 Q-190,-230 -150,-110 Z" fill="#fbf6ee" stroke="{OL}" stroke-width="7"/>'
            f'<circle cx="90" cy="-220" r="62" fill="#fbf6ee" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M60,-280 Q75,-310 90,-282 Q105,-310 120,-280 Z" fill="#e5383b" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M148,-225 L190,-212 L148,-198 Z" fill="#f2b030" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M135,-190 q12,30 -6,40 q-14,-18 6,-40 Z" fill="#e5383b" stroke="{OL}" stroke-width="4"/>'
            f'<circle cx="110" cy="-230" r="9" fill="{OL}"/>'
            f'<path d="M-50,-110 Q0,-60 50,-110" stroke="#d8d0c4" stroke-width="8" fill="none"/></g>')


def mouse_mammal(x, y, s=1.0, flip=False):
    f = -1 if flip else 1
    return (f'<g transform="translate({x},{y}) scale({s*f},{s})">'
            f'<path d="M-120,-30 Q-220,-40 -260,-110" stroke="#c89a9a" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="-60" rx="130" ry="70" fill="#9a8a7a" stroke="{OL}" stroke-width="8"/>'
            f'<circle cx="120" cy="-80" r="55" fill="#9a8a7a" stroke="{OL}" stroke-width="8"/>'
            f'<circle cx="100" cy="-140" r="32" fill="#c8a8a0" stroke="{OL}" stroke-width="6"/>'
            f'<circle cx="140" cy="-85" r="9" fill="{OL}"/><circle cx="175" cy="-70" r="10" fill="#e5566b"/>'
            f'<path d="M-40,0 L-40,10 M60,0 L60,10" stroke="{OL}" stroke-width="10"/></g>')


def dinosauroid(x, y, s=1.0, c="#6ab86a"):
    """dinossauro inteligente imaginado: em pé, cabeça grande, olhos grandes"""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-50,-300 L-70,0 L-20,0 L0,-260 L20,0 L70,0 L50,-300 Z" fill="{c}" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M-90,-560 L90,-560 L70,-290 L-70,-290 Z" fill="{c}" stroke="{OL}" stroke-width="8"/>'
            f'<path d="M-90,-540 L-170,-380 L-150,-370 M90,-540 L170,-380 L150,-370" stroke="{OL}" stroke-width="26" stroke-linecap="round" fill="none"/>'
            f'<path d="M-90,-540 L-170,-380 M90,-540 L170,-380" stroke="{c}" stroke-width="16" stroke-linecap="round" fill="none"/>'
            f'<ellipse cx="0" cy="-680" rx="120" ry="130" fill="{c}" stroke="{OL}" stroke-width="9"/>'
            f'<ellipse cx="-45" cy="-690" rx="36" ry="46" fill="#ffe27a" stroke="{OL}" stroke-width="5"/>'
            f'<ellipse cx="45" cy="-690" rx="36" ry="46" fill="#ffe27a" stroke="{OL}" stroke-width="5"/>'
            f'<rect x="-52" y="-715" width="12" height="50" rx="6" fill="{OL}"/><rect x="38" y="-715" width="12" height="50" rx="6" fill="{OL}"/>'
            f'<path d="M-40,-610 Q0,-590 40,-610" stroke="{OL}" stroke-width="7" fill="none"/>'
            f'<path d="M-60,-450 Q0,-430 60,-450" stroke="#4a8a4a" stroke-width="6" fill="none"/></g>')


def dino_city():
    out = sky("#7ac0e8", "#e0f2fa")
    out += buildings(1350, False, 0.0, 9)
    out += ground("#8a9a8a", 1350)
    return out


# desenhos novos (25/12/2026): substituem as versões acima, mesma assinatura
from bichos import mouse_mammal, chicken, trex
