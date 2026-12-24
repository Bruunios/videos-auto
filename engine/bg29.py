"""Cenários novos (24/12, manhã): aviação (caça, céu de voo, porta-aviões, cânion com alvo, cockpit, base inimiga na
neve, míssil), planeta parado (Terra sem giro, cidade varrida pelo vento) e torneio de luta (ringue no deserto de
pedra, raio de energia, aura, planetinha). Desenhos ORIGINAIS nossos, reutilizáveis.
"""
import math, random
from bg28 import *
from bg28 import _T
from bg21 import _earth

_OL = OL


# ---------------- aviação ----------------
def jato(x, y, s=1.0, rot=0, c="#9aa4b0", c2="#6a7480", flame=True, swing=False):
    """Caça visto de lado, apontando para a direita (x, y = centro)."""
    wing = (f'<path d="M-40,10 L60,10 L-10,90 L-80,90 Z" fill="{c2}" stroke="{_OL}" stroke-width="7" stroke-linejoin="round"/>' if not swing else
            f'<path d="M-30,10 L40,10 L-120,70 L-150,62 Z" fill="{c2}" stroke="{_OL}" stroke-width="7" stroke-linejoin="round"/>')
    fl = (f'<path d="M-190,-6 L-280,4 L-190,16 Z" fill="#ffb347" stroke="{_OL}" stroke-width="5"/>'
          f'<path d="M-190,-1 L-240,5 L-190,11 Z" fill="#fff2b0"/>') if flame else ""
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{fl}'
            f'<path d="M-150,-40 L-110,-40 L-60,-4 L-170,-4 Z" fill="{c2}" stroke="{_OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-190,-10 Q-120,-26 40,-24 Q140,-20 200,4 Q140,24 40,26 L-190,20 Z" fill="{c}" stroke="{_OL}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M40,-24 Q80,-58 130,-14 Z" fill="#6ad0ff" stroke="{_OL}" stroke-width="6"/>'
            f'<path d="M60,-30 Q80,-44 100,-26" fill="none" stroke="#fff" stroke-width="5" opacity="0.7"/>'
            f'{wing}<path d="M-100,0 H20" stroke="{c2}" stroke-width="6" opacity="0.7"/>'
            f'<circle cx="-40" cy="2" r="10" fill="#e5383b" stroke="{_OL}" stroke-width="4"/></g>')


def missil(x, y, rot=0, s=1.0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            f'<path d="M-130,-4 L-200,2 L-130,10 Z" fill="#ffb347"/>'
            f'<rect x="-130" y="-12" width="200" height="26" rx="12" fill="#e8e4dc" stroke="{_OL}" stroke-width="6"/>'
            f'<path d="M70,-12 Q120,1 70,14 Z" fill="#e5383b" stroke="{_OL}" stroke-width="6"/>'
            f'<path d="M-130,-12 L-150,-34 L-100,-12 M-130,14 L-150,36 L-100,14" fill="#8a929a" stroke="{_OL}" stroke-width="5"/></g>')


def ceu_voo(t="day", jets=(), streaks=True, seed=4):
    rnd = random.Random(seed)
    top, bot = {"day": ("#3a8ad8", "#cfeaf8"), "dusk": ("#3a2a6a", "#f29a5a"), "night": ("#0a1030", "#2a3a6a")}[t]
    g = sky(top, bot, 0, H)
    if t == "dusk":
        g += sun(820, 1300, 160)
    if t == "night":
        g += stars(60, 1400)
    for k in range(7):
        g += cloud(rnd.randint(-80, 1100), rnd.randint(200, 1700), rnd.uniform(0.8, 1.8), op=0.75 if t == "day" else 0.35)
    if streaks:
        for k in range(14):
            yy = rnd.randint(150, 1800)
            g += f'<path d="M{rnd.randint(-100, 900)},{yy} h{rnd.randint(160, 420)}" stroke="#fff" stroke-width="{rnd.randint(4, 9)}" opacity="0.45" stroke-linecap="round"/>'
    for j in jets:
        g += jato(*j)
    return g


def porta_avioes(t="day"):
    g = sky("#5aa8e8" if t == "day" else "#f29a5a", "#e8f4fa" if t == "day" else "#f8d8a8", 0, 900)
    g += cloud(200, 260, 1.2) + cloud(820, 420, 0.9)
    g += f'<rect x="0" y="880" width="{W}" height="{H-880}" fill="#2a6aa8"/>'
    for k in range(10):
        g += f'<path d="M{k*130-40},{930+k*18} q40,-14 80,0" stroke="#cfeaf8" stroke-width="6" fill="none" opacity="0.6"/>'
    g += f'<path d="M-40,1180 L1120,1060 L1120,1500 L-40,1640 Z" fill="#5a6068" stroke="{_OL}" stroke-width="10"/>'
    g += f'<path d="M-40,1260 L1120,1130" stroke="#f2c94c" stroke-width="10" stroke-dasharray="60 40"/>'
    g += f'<path d="M-40,1420 L1120,1290" stroke="#f8f4ec" stroke-width="8" stroke-dasharray="40 30"/>'
    g += f'<rect x="780" y="760" width="200" height="330" fill="#7a8088" stroke="{_OL}" stroke-width="9"/>' \
         f'<rect x="800" y="790" width="160" height="50" fill="#6ad0ff" stroke="{_OL}" stroke-width="6"/>' \
         f'<path d="M880,760 V640 M850,680 H910" stroke="{_OL}" stroke-width="10"/>'
    g += f'<path d="M-40,1640 L1120,1500 L1120,{H} L-40,{H} Z" fill="#3a3e44"/>'
    g += jato(330, 1180, 0.9, -6, flame=False)
    return g


def canion(alvo=True, fogo=False, t="day"):
    g = sky("#e8a85a" if t == "day" else "#2a1a3a", "#f8e0b0" if t == "day" else "#6a3a4a", 0, 1500)
    g += f'<path d="M0,0 L0,{H} L330,{H} L380,1500 L300,1100 L360,700 L260,300 L300,0 Z" fill="#a8582a" stroke="{_OL}" stroke-width="10"/>'
    g += f'<path d="M{W},0 L{W},{H} L760,{H} L700,1500 L790,1100 L720,700 L820,300 L780,0 Z" fill="#8a4422" stroke="{_OL}" stroke-width="10"/>'
    for y in range(200, 1900, 160):
        g += f'<path d="M0,{y} L{260+(y%320)//4},{y+30}" stroke="#7a3a1a" stroke-width="8" opacity="0.6"/>' \
             f'<path d="M{W},{y+60} L{790-(y%320)//5},{y+90}" stroke="#6a3014" stroke-width="8" opacity="0.6"/>'
    g += f'<path d="M380,1500 L700,1500 L760,{H} L330,{H} Z" fill="#c8844a"/>'
    g += f'<path d="M460,{H} Q540,1600 520,1500" stroke="#3a8ad8" stroke-width="40" fill="none" opacity="0.8"/>'
    if alvo:
        g += f'<rect x="440" y="1360" width="200" height="130" fill="#5a5e68" stroke="{_OL}" stroke-width="8"/>' \
             f'<rect x="490" y="1410" width="100" height="80" fill="#1a1a24" stroke="{_OL}" stroke-width="6"/>' \
             f'<circle cx="540" cy="1320" r="34" fill="none" stroke="#e5383b" stroke-width="10"/><path d="M540,1270 V1370 M490,1320 H590" stroke="#e5383b" stroke-width="6"/>'
    if fogo:
        g += explosion(540, 1380, 2.0)
    return g


def cockpit_jato(alerta=False, t="day"):
    g = ceu_voo(t, streaks=True, seed=11)
    g += f'<path d="M0,1250 Q540,1080 {W},1250 L{W},{H} L0,{H} Z" fill="#2a2e36" stroke="{_OL}" stroke-width="12"/>'
    g += f'<path d="M60,0 Q120,600 0,1300 M1020,0 Q960,600 1080,1300" stroke="#3a3e46" stroke-width="40" fill="none"/>'
    for k, (x, y) in enumerate(((240, 1420), (540, 1380), (840, 1420))):
        col = "#e5383b" if (alerta and k == 1) else "#5ad07a"
        g += f'<rect x="{x-110}" y="{y}" width="220" height="170" rx="16" fill="#0e1a14" stroke="{_OL}" stroke-width="8"/>' \
             f'<path d="M{x-80},{y+120} L{x-30},{y+60} L{x+20},{y+100} L{x+80},{y+40}" stroke="{col}" stroke-width="7" fill="none"/>'
    g += f'<circle cx="540" cy="700" r="90" fill="none" stroke="#5ad07a" stroke-width="6" opacity="0.8"/>' \
         f'<path d="M540,580 V640 M540,760 V820 M420,700 H480 M600,700 H660" stroke="#5ad07a" stroke-width="6" opacity="0.8"/>'
    if alerta:
        g += f'<rect x="340" y="1660" width="400" height="90" rx="14" fill="#e5383b" stroke="{_OL}" stroke-width="7"/>' + _T(540, 1725, "MÍSSIL", 62)
    return g


def base_inimiga(jato_velho=True):
    g = sky("#9aa8b8", "#e8eef4", 0, 1100)
    g += f'<path d="M0,1000 L200,760 L380,980 L560,700 L760,960 L920,780 L{W},960 L{W},1100 L0,1100 Z" fill="#e8eef4" stroke="{_OL}" stroke-width="8"/>'
    g += f'<rect x="0" y="1100" width="{W}" height="{H-1100}" fill="#f4f8fa"/>'
    g += f'<path d="M80,1100 Q80,800 400,800 Q720,800 720,1100 Z" fill="#6a7060" stroke="{_OL}" stroke-width="10"/>' \
         f'<path d="M160,1100 Q160,880 400,880 Q640,880 640,1100 Z" fill="#1e2228"/>'
    if jato_velho:
        g += jato(420, 1020, 0.85, 0, c="#8a8e7a", c2="#6a6e5a", flame=False, swing=True)
    g += f'<path d="M860,1100 V820 M840,840 H880" stroke="{_OL}" stroke-width="12"/>' \
         f'<rect x="800" y="760" width="120" height="70" fill="#a8b0b8" stroke="{_OL}" stroke-width="7"/>'
    for k in range(30):
        g += f'<circle cx="{(k*137)%W}" cy="{(k*311)%1900}" r="{4+(k%3)*2}" fill="#fff" opacity="0.8"/>'
    return g


# ---------------- planeta parado ----------------
def terra_parada(cx=540, cy=860, r=380, estado="parada"):
    """estado: 'normal' (Terra comum), 'parada' (oceanos nos polos, continente no meio), 'dia_noite' (metade sol)."""
    g = starfield(80, 21)
    if estado in ("normal", "dia_noite"):
        g += _earth(cx, cy, r, seed=3)
    if estado == "dia_noite":
        g += f'<clipPath id="dn{cx}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
        g += f'<path clip-path="url(#dn{cx})" d="M{cx-r*0.2},{cy-r} Q{cx+r*0.35},{cy} {cx-r*0.2},{cy+r} L{cx+r},{cy+r} L{cx+r},{cy-r} Z" fill="#05081c" opacity="0.8"/>'
        g += sun(cx - r - 60, cy - r + 40, 90)
    elif estado == "parada":
        g += f'<clipPath id="tp{cx}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
        g += f'<g clip-path="url(#tp{cx})"><rect x="{cx-r}" y="{cy-r}" width="{2*r}" height="{2*r}" fill="#3a7ac8"/>'
        if estado == "parada":
            g += f'<path d="M{cx-r},{cy-r*0.45} Q{cx-r*0.4},{cy-r*0.6} {cx},{cy-r*0.42} Q{cx+r*0.5},{cy-r*0.3} {cx+r},{cy-r*0.5} L{cx+r},{cy+r*0.48} Q{cx+r*0.4},{cy+r*0.6} {cx},{cy+r*0.4} Q{cx-r*0.5},{cy+r*0.3} {cx-r},{cy+r*0.5} Z" fill="#c8a45a" stroke="{_OL}" stroke-width="6"/>'
            g += f'<path d="M{cx-r},{cy} Q{cx-r*0.3},{cy-r*0.15} {cx+r*0.2},{cy+r*0.1} T{cx+r},{cy}" stroke="#8a6a2a" stroke-width="14" fill="none" opacity="0.6"/>'
            for k in range(6):
                g += f'<circle cx="{cx-r*0.7+k*r*0.28}" cy="{cy+((k%2)*2-1)*r*0.18}" r="{r*0.06}" fill="#5aa05a" opacity="0.8"/>'
        else:
            g += f'<path d="M{cx-r*0.3},{cy-r} Q{cx+r*0.3},{cy} {cx-r*0.3},{cy+r} L{cx+r},{cy+r} L{cx+r},{cy-r} Z" fill="#0a0e24" opacity="0.75"/>'
        g += '</g>'
        g += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{_OL}" stroke-width="10"/>'
    return g


def cidade_vento(forte=True, seed=6):
    rnd = random.Random(seed)
    g = sky("#5a6a8a", "#c8d0d8", 0, 1300) + buildings(1300, night=False, lit=0.2, seed=4)
    g += f'<rect x="0" y="1300" width="{W}" height="{H-1300}" fill="#5a5e66"/>' \
         f'<path d="M0,1500 H{W}" stroke="#f2c94c" stroke-width="10" stroke-dasharray="70 50"/>'
    n = 26 if forte else 10
    for k in range(n):
        y = rnd.randint(150, 1800); x = rnd.randint(-200, 1000)
        g += f'<path d="M{x},{y} q120,-30 {rnd.randint(260, 600)},0" stroke="#f8f4ec" stroke-width="{rnd.randint(5, 12)}" fill="none" opacity="0.55" stroke-linecap="round"/>'
    for k in range(6 if forte else 2):
        x, y, rr = rnd.randint(100, 980), rnd.randint(400, 1300), rnd.randint(-40, 40)
        col = rnd.choice(["#e5383b", "#f2c94c", "#6ad0ff", "#5ad07a"])
        g += f'<g transform="translate({x},{y}) rotate({rr})"><rect x="-60" y="-26" width="120" height="44" rx="12" fill="{col}" stroke="{_OL}" stroke-width="6"/>' \
             f'<circle cx="-34" cy="22" r="14" fill="{_OL}"/><circle cx="34" cy="22" r="14" fill="{_OL}"/></g>'
    return g


# ---------------- torneio de luta ----------------
def ringue_torneio(destruido=False, t="day"):
    g = sky("#7ab8e8" if t == "day" else "#3a1a4a", "#f0e8d0" if t == "day" else "#c86a4a", 0, 1150)
    g += f'<path d="M0,1150 L120,820 L260,1150 Z M760,1150 L900,760 L1060,1150 Z M320,1150 L430,960 L520,1150 Z" fill="#b8865a" stroke="{_OL}" stroke-width="8"/>'
    g += f'<rect x="0" y="1150" width="{W}" height="{H-1150}" fill="#d8b47a"/>'
    g += f'<path d="M100,1260 L980,1260 L1060,1560 L20,1560 Z" fill="#e8e4d8" stroke="{_OL}" stroke-width="10"/>'
    for k in range(1, 6):
        x0 = 100 + k * 147; x1 = 20 + k * 173
        g += f'<path d="M{x0},1260 L{x1},1560" stroke="#b8b4a8" stroke-width="5"/>'
    g += f'<path d="M60,1410 H1020" stroke="#b8b4a8" stroke-width="5"/>'
    g += f'<path d="M20,1560 L1060,1560 L1060,1620 L20,1620 Z" fill="#c8c4b8" stroke="{_OL}" stroke-width="8"/>'
    for x in (100, 980):
        g += f'<rect x="{x-14}" y="1180" width="28" height="80" fill="#e8e4d8" stroke="{_OL}" stroke-width="6"/>'
    if destruido:
        g += f'<path d="M300,1300 L420,1420 L380,1520 M700,1280 L640,1400 L760,1500" stroke="{_OL}" stroke-width="8" fill="none"/>'
        g += f'<circle cx="540" cy="1420" r="120" fill="#8a6a4a" opacity="0.5"/>'
    return g


def raio_energia(x0, y0, x1, y1, c="#6ad0ff", w=90):
    return (f'<path d="M{x0},{y0} L{x1},{y1}" stroke="{c}" stroke-width="{w*1.8}" opacity="0.35" stroke-linecap="round"/>'
            f'<path d="M{x0},{y0} L{x1},{y1}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M{x0},{y0} L{x1},{y1}" stroke="#fff" stroke-width="{w*0.4}" stroke-linecap="round"/>'
            f'<circle cx="{x0}" cy="{y0}" r="{w*1.1}" fill="#fff" opacity="0.9"/><circle cx="{x0}" cy="{y0}" r="{w*1.5}" fill="{c}" opacity="0.4"/>')


def aura(cx=540, feet=1490, h=900, c="#f2c94c", op=0.55):
    top = feet - h
    return (f'<path d="M{cx-220},{feet} Q{cx-330},{top+300} {cx-120},{top+80} L{cx-60},{top-80} L{cx},{top+20} L{cx+60},{top-110} '
            f'L{cx+120},{top+80} Q{cx+330},{top+300} {cx+220},{feet} Z" fill="{c}" opacity="{op}"/>'
            f'<path d="M{cx-150},{feet} Q{cx-220},{top+340} {cx-60},{top+160} L{cx},{top+80} L{cx+60},{top+160} Q{cx+220},{top+340} {cx+150},{feet} Z" fill="#fff" opacity="{op*0.6}"/>')


def planetinha():
    g = starfield(90, 33, "#14102a", "#3a2a5a")
    g += f'<circle cx="540" cy="1500" r="420" fill="#7ac85a" stroke="{_OL}" stroke-width="12"/>' \
         f'<path d="M180,1300 Q540,1180 900,1300" stroke="#5aa04a" stroke-width="30" fill="none"/>'
    g += f'<path d="M640,1120 h160 v-120 l-80,-70 l-80,70 Z" fill="#f2e8d0" stroke="{_OL}" stroke-width="8"/>' \
         f'<rect x="700" y="1040" width="40" height="80" fill="#a8743a" stroke="{_OL}" stroke-width="6"/>'
    g += tree(300, 1150, 0.8) + f'<path d="M420,1080 Q460,900 520,1080" stroke="#e8c84a" stroke-width="12" fill="none"/>'
    return g
