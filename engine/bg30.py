"""Cenários novos (24/12, tarde): Terra com anel (céu com anel de dia e de noite, Terra com anel vista do espaço,
mapa de crateras no Equador, asteroide se despedaçando), monstros gigantes (kaiju gigante, cidade atacada, rua da
limpeza com carcaça, base da Força de Defesa, bomba de monstros voadores no céu, bichinho alado, cela de contenção)
e tribunal/estrada (cervo na estrada, estrada de noite na chuva com faróis, porta da casa). Desenhos ORIGINAIS nossos.
"""
import math, random
from bg29 import *
from bg28 import _T
from bg21 import _earth

_OL = OL


# ---------------- Terra com anel ----------------
def _anel(cx, cy, rx, ry, rot, bands=(("#f4ead8", 46, 0.85), ("#d8c8a8", 26, 0.7), ("#f8f4ec", 14, 0.9)), part="all"):
    """anel elíptico em faixas. part: 'all', 'back' (metade de cima) ou 'front' (metade de baixo)."""
    g = f'<g transform="translate({cx},{cy}) rotate({rot})">'
    if part == "back":
        d = f"M{-rx},0 A{rx},{ry} 0 0 1 {rx},0"
    elif part == "front":
        d = f"M{rx},0 A{rx},{ry} 0 0 1 {-rx},0"
    else:
        d = None
    off = 0
    for c, w, op in bands:
        r1, r2 = rx - off, ry - off * ry / rx
        if d is None:
            g += f'<ellipse cx="0" cy="0" rx="{r1}" ry="{r2}" fill="none" stroke="{c}" stroke-width="{w}" opacity="{op}"/>'
        else:
            dd = (f"M{-r1},0 A{r1},{r2} 0 0 1 {r1},0" if part == "back" else f"M{r1},0 A{r1},{r2} 0 0 1 {-r1},0")
            g += f'<path d="{dd}" fill="none" stroke="{c}" stroke-width="{w}" opacity="{op}"/>'
        off += w * 0.9
    return g + '</g>'


def ceu_anel(t="day", meteoros=False, cidade=True, sombra=False, seed=5):
    """céu da cidade com um anel gigante atravessando de um lado a outro (t: day, dusk, night)."""
    rnd = random.Random(seed)
    top, bot = {"day": ("#3a8ad8", "#d8eef8"), "dusk": ("#3a2a6a", "#f2a86a"), "night": ("#060a22", "#1e2a5a")}[t]
    g = sky(top, bot, 0, H)
    if t == "night":
        g += stars(90, 1300)
    if t == "dusk":
        g += sun(860, 1250, 150)
    # o arco: faixa larga e inclinada atravessando o céu (com divisões, como Saturno)
    P0, P1, P2 = (-300, 1250), (540, -250), (1380, 820)
    def arc(dy, c, w, op):
        return (f'<path d="M{P0[0]},{P0[1]+dy} Q{P1[0]},{P1[1]+dy} {P2[0]},{P2[1]+dy}" fill="none" stroke="{c}" '
                f'stroke-width="{w}" opacity="{op}" stroke-linecap="round"/>')
    nite = t == "night"
    g += arc(0, "#ffffff", 300, 0.16 if not nite else 0.12)
    g += arc(-70, "#b89a6a" if not nite else "#8a7ab8", 110, 0.85)
    g += arc(10, "#f0e0bc" if not nite else "#d8d0ff", 90, 0.92)
    g += arc(70, "#cdb48a" if not nite else "#a89ae0", 50, 0.85)
    g += arc(108, "#fff8e8", 22, 0.95)
    g += arc(-20, _OL, 6, 0.35)
    # brilho dos grãos
    for k in range(55):
        u = k / 55
        x = (1 - u) ** 2 * P0[0] + 2 * (1 - u) * u * P1[0] + u * u * P2[0]
        y = (1 - u) ** 2 * P0[1] + 2 * (1 - u) * u * P1[1] + u * u * P2[1]
        g += f'<circle cx="{x + rnd.randint(-30, 30):.0f}" cy="{y + rnd.randint(-80, 90):.0f}" r="{rnd.randint(3, 8)}" fill="#fff" opacity="0.85"/>'
    if t == "day":
        g += cloud(160, 1150, 1.1, op=0.8) + cloud(860, 980, 0.9, op=0.7)
    if meteoros:
        for k in range(9):
            x, y = rnd.randint(100, 1000), rnd.randint(150, 1000)
            g += (f'<path d="M{x},{y} l-150,-90" stroke="#ffd27a" stroke-width="12" stroke-linecap="round" opacity="0.8"/>'
                  f'<circle cx="{x}" cy="{y}" r="16" fill="#fff2b0" stroke="#f29a3a" stroke-width="6"/>')
    if sombra:
        g += f'<path d="M0,1100 L{W},900 L{W},{H} L0,{H} Z" fill="#0a1430" opacity="0.45"/>'
    if cidade:
        g += buildings(1560, night=(t == "night"), lit=0.7 if t == "night" else 0.2, seed=9)
        g += f'<rect x="0" y="1560" width="{W}" height="{H-1480}" fill="{"#2a2e3a" if t == "night" else "#6a6e78"}"/>'
        g += f'<path d="M0,1720 H{W}" stroke="#f2c94c" stroke-width="10" stroke-dasharray="70 50"/>'
    return g


def terra_anel(cx=540, cy=900, r=300, rot=-16, glow=False):
    """a Terra vista do espaço com um anel tipo Saturno."""
    g = starfield(90, 33)
    g += _anel(cx, cy, r * 2.0, r * 0.55, rot, part="back")
    if glow:
        g += f'<circle cx="{cx}" cy="{cy}" r="{r+40}" fill="#6ad0ff" opacity="0.18"/>'
    g += _earth(cx, cy, r, seed=3)
    g += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{_OL}" stroke-width="10"/>'
    g += _anel(cx, cy, r * 2.0, r * 0.55, rot, part="front")
    return g


def mapa_crateras(n=21, cor="#e5383b"):
    """Terra com a faixa do Equador e as crateras todas perto dela."""
    rnd = random.Random(21)
    cx, cy, r = 540, 900, 380
    g = starfield(60, 12) + _earth(cx, cy, r, seed=5)
    g += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{_OL}" stroke-width="10"/>'
    g += f'<clipPath id="mq"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>'
    g += f'<g clip-path="url(#mq)"><rect x="{cx-r}" y="{cy-110}" width="{2*r}" height="220" fill="#f2c94c" opacity="0.28"/>'
    g += f'<path d="M{cx-r},{cy} H{cx+r}" stroke="#f2c94c" stroke-width="8" stroke-dasharray="30 18"/></g>'
    for k in range(n):
        x = cx + rnd.uniform(-0.85, 0.85) * r
        y = cy + rnd.uniform(-90, 90)
        g += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="14" fill="{cor}" stroke="{_OL}" stroke-width="5"/>'
    g += _T(540, 1420, "EQUADOR", 80, "#f2c94c")
    return g


def asteroide_quebrando(fase=1):
    """fase 0: asteroide inteiro chegando; 1: rachando; 2: pedaços espalhados em arco."""
    rnd = random.Random(7)
    g = starfield(90, 8)
    g += _earth(260, 1500, 520, seed=2) + f'<circle cx="260" cy="1500" r="520" fill="none" stroke="{_OL}" stroke-width="10"/>'
    if fase == 0:
        g += (f'<path d="M760,560 l260,-200" stroke="#f29a3a" stroke-width="30" opacity="0.4" stroke-linecap="round"/>'
              f'<path d="M700,520 q60,-90 150,-30 q70,60 0,140 q-90,60 -150,-20 q-40,-40 0,-90 Z" fill="#8a7a6a" stroke="{_OL}" stroke-width="10"/>'
              f'<circle cx="760" cy="560" r="16" fill="#6a5a4a"/><circle cx="800" cy="600" r="10" fill="#6a5a4a"/>')
    elif fase == 1:
        g += (f'<path d="M700,520 q60,-90 150,-30 q70,60 0,140 q-90,60 -150,-20 q-40,-40 0,-90 Z" fill="#8a7a6a" stroke="{_OL}" stroke-width="10"/>'
              f'<path d="M720,470 L780,560 L740,620 M800,520 L840,600" stroke="#ffd27a" stroke-width="9" fill="none"/>')
    else:
        for k in range(46):
            u = k / 46
            ang = math.radians(-160 + u * 140)
            x = 260 + 820 * math.cos(ang) + rnd.randint(-30, 30)
            y = 1500 + 820 * math.sin(ang) * 0.9 + rnd.randint(-30, 30)
            s = rnd.randint(10, 30)
            g += f'<path d="M{x-s},{y} l{s*0.6},{-s} l{s*1.2},{s*0.3} l{-s*0.3},{s} Z" fill="#8a7a6a" stroke="{_OL}" stroke-width="4"/>'
    return g


# ---------------- monstros gigantes ----------------
def kaiju_gigante(x, y, s=1.0, c="#3a5a4a", c2="#2a4236", eye="#f2c94c", rugindo=False):
    """monstro gigante original (x, y = pés). ~900 px de altura em s=1."""
    boca = (f'<path d="M-70,-760 Q0,-700 70,-760 Q40,-660 0,-650 Q-40,-660 -70,-760 Z" fill="#8a1a1a" stroke="{_OL}" stroke-width="8"/>'
            f'<path d="M-50,-752 l12,22 l12,-22 l12,22 l12,-22 l12,22 l12,-22" fill="#fff" stroke="{_OL}" stroke-width="3"/>' if rugindo else
            f'<path d="M-60,-730 Q0,-700 60,-730" stroke="{_OL}" stroke-width="10" fill="none"/>')
    spikes = "".join(f'<path d="M{-30 + k*10},{-860 + k*120} l-90,-40 l60,90 Z" fill="{c2}" stroke="{_OL}" stroke-width="7"/>' for k in range(6))
    return (f'<g transform="translate({x},{y}) scale({s})">{spikes}'
            f'<path d="M-260,0 Q-300,-300 -200,-520 Q-160,-700 -110,-820 Q0,-900 110,-820 Q170,-700 200,-520 Q300,-300 260,0 Z" fill="{c}" stroke="{_OL}" stroke-width="12"/>'
            f'<path d="M-140,-60 Q-160,-300 -90,-480 Q0,-540 90,-480 Q160,-300 140,-60 Z" fill="{c2}" opacity="0.6"/>'
            + "".join(f'<path d="M-100,{-120 - k*70} Q0,{-150 - k*70} 100,{-120 - k*70}" stroke="{_OL}" stroke-width="6" fill="none" opacity="0.5"/>' for k in range(5)) +
            f'<path d="M-200,-500 Q-380,-420 -420,-260 l-40,-30 m40,30 l-10,-50 m10,50 l30,-40" stroke="{_OL}" stroke-width="12" fill="none"/>'
            f'<path d="M-200,-500 Q-380,-420 -420,-260" stroke="{c}" stroke-width="56" fill="none" stroke-linecap="round"/>'
            f'<path d="M200,-500 Q380,-420 420,-260" stroke="{c}" stroke-width="56" fill="none" stroke-linecap="round"/>'
            f'<path d="M-200,-500 Q-380,-420 -420,-260" stroke="{_OL}" stroke-width="66" fill="none" stroke-linecap="round" opacity="0.25"/>'
            f'<ellipse cx="-55" cy="-790" rx="30" ry="18" fill="{eye}" stroke="{_OL}" stroke-width="6"/>'
            f'<ellipse cx="55" cy="-790" rx="30" ry="18" fill="{eye}" stroke="{_OL}" stroke-width="6"/>'
            f'<circle cx="-50" cy="-790" r="8" fill="{_OL}"/><circle cx="50" cy="-790" r="8" fill="{_OL}"/>{boca}</g>')


def kaiju_voador(x, y, s=1.0, c="#4a2a5a"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M0,0 Q-60,-70 -150,-40 Q-90,-20 -60,20 Z M0,0 Q60,-70 150,-40 Q90,-20 60,20 Z" fill="{c}" stroke="{_OL}" stroke-width="6"/>'
            f'<ellipse cx="0" cy="5" rx="34" ry="44" fill="{c}" stroke="{_OL}" stroke-width="6"/>'
            f'<circle cx="-12" cy="-8" r="7" fill="#ff5a3a"/><circle cx="12" cy="-8" r="7" fill="#ff5a3a"/></g>')


def bichinho_asas(x, y, s=1.0):
    """o bichinho estranho com asas (pequeno, olhos grandes)."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-10,0 Q-90,-90 -150,-20 Q-80,-10 -30,30 Z M10,0 Q90,-90 150,-20 Q80,-10 30,30 Z" fill="#9ad8c8" stroke="{_OL}" stroke-width="6" opacity="0.95"/>'
            f'<ellipse cx="0" cy="10" rx="48" ry="56" fill="#5aa88a" stroke="{_OL}" stroke-width="7"/>'
            f'<circle cx="-18" cy="-6" r="16" fill="#fff" stroke="{_OL}" stroke-width="4"/><circle cx="18" cy="-6" r="16" fill="#fff" stroke="{_OL}" stroke-width="4"/>'
            f'<circle cx="-15" cy="-4" r="7" fill="{_OL}"/><circle cx="21" cy="-4" r="7" fill="{_OL}"/>'
            f'<path d="M-14,26 Q0,36 14,26" stroke="{_OL}" stroke-width="5" fill="none"/>'
            f'<path d="M-10,-58 l-14,-30 M10,-58 l14,-30" stroke="{_OL}" stroke-width="6"/></g>')


def cidade_kaiju(night=True, fogo=True, seed=3):
    rnd = random.Random(seed)
    g = sky("#1a0e22" if night else "#8a7a8a", "#c85a3a" if night else "#e8c8a8", 0, H)
    g += kaiju_gigante(560, 1500, 1.25, rugindo=True)
    g += buildings(1500, night=night, lit=0.4, seed=11)
    g += f'<rect x="0" y="1500" width="{W}" height="{H-1500}" fill="#2a2228"/>'
    if fogo:
        for k in range(6):
            x = rnd.randint(60, 1020)
            g += (f'<path d="M{x-40},1500 Q{x-50},1420 {x},1360 Q{x+50},1420 {x+40},1500 Z" fill="#f29a3a" opacity="0.85"/>'
                  f'<path d="M{x-20},1500 Q{x-20},1450 {x},1410 Q{x+20},1450 {x+20},1500 Z" fill="#ffe27a"/>'
                  f'<circle cx="{x+rnd.randint(-40,40)}" cy="{rnd.randint(1100,1300)}" r="{rnd.randint(50,90)}" fill="#3a2a2a" opacity="0.5"/>')
    return g


def rua_limpeza(seed=4):
    """rua depois da batalha: carcaça gigante caída e o material da equipe de limpeza."""
    g = sky("#8ab8d8", "#e8f0f4", 0, 1200) + buildings(1200, night=False, lit=0.1, seed=seed)
    g += f'<rect x="0" y="1200" width="{W}" height="{H-1200}" fill="#7a7e86"/>'
    g += (f'<path d="M-100,1450 Q100,1050 520,1100 Q900,1140 1180,1380 L1180,1520 L-100,1520 Z" fill="#4a6a5a" stroke="{_OL}" stroke-width="12"/>'
          f'<path d="M100,1250 Q300,1150 520,1180" stroke="{_OL}" stroke-width="8" fill="none" opacity="0.4"/>'
          f'<circle cx="980" cy="1300" r="40" fill="#f2c94c" stroke="{_OL}" stroke-width="7"/><path d="M960,1300 h40" stroke="{_OL}" stroke-width="7"/>')
    for x in (120, 820):
        g += (f'<path d="M{x},1560 h120 l-14,140 h-92 Z" fill="#f2c94c" stroke="{_OL}" stroke-width="7"/>'
              f'<path d="M{x+60},1560 V1380" stroke="#8a5a3a" stroke-width="14"/><rect x="{x+20}" y="1350" width="80" height="40" rx="8" fill="#6ad0ff" stroke="{_OL}" stroke-width="6"/>')
    for k in range(5):
        g += f'<path d="M{200+k*170},1750 l60,-40 l60,40 Z" fill="#f29a3a" stroke="{_OL}" stroke-width="6"/>'
    return g


def base_defesa(ataque=False, t="day"):
    """base militar da Força de Defesa (original, sem símbolos reais)."""
    top, bot = ("#5a8ab8", "#dce8f0") if not ataque else ("#2a0a14", "#c8442a")
    g = sky(top, bot, 0, 1250)
    g += f'<rect x="0" y="1250" width="{W}" height="{H-1250}" fill="#5a5e5a"/>'
    g += (f'<path d="M60,1250 Q60,900 380,900 Q700,900 700,1250 Z" fill="#6a7a6a" stroke="{_OL}" stroke-width="10"/>'
          f'<path d="M150,1250 Q150,990 380,990 Q610,990 610,1250 Z" fill="#2a2e2a"/>'
          f'<rect x="760" y="820" width="260" height="430" fill="#8a948a" stroke="{_OL}" stroke-width="10"/>'
          + "".join(f'<rect x="{790+(k%3)*80}" y="{860+(k//3)*90}" width="50" height="50" fill="{"#ffd27a" if ataque else "#bfe2f2"}" stroke="{_OL}" stroke-width="5"/>' for k in range(9)) +
          f'<circle cx="890" cy="780" r="60" fill="#e8e4dc" stroke="{_OL}" stroke-width="8"/>'
          f'<path d="M890,735 l18,36 h40 l-32,24 l12,38 l-38,-24 l-38,24 l12,-38 l-32,-24 h40 Z" fill="#3a6ab8" stroke="{_OL}" stroke-width="4"/>'
          f'<path d="M0,1400 H{W}" stroke="#f2c94c" stroke-width="12" stroke-dasharray="90 60"/>')
    for x in (40, 1040):
        g += f'<rect x="{x-14}" y="1100" width="28" height="150" fill="#3a3e3a"/><circle cx="{x}" cy="1090" r="26" fill="{"#ff3a3a" if ataque else "#8a8e8a"}" stroke="{_OL}" stroke-width="6"/>'
    if ataque:
        for k, (x, y, s) in enumerate([(200, 420, 0.8), (520, 300, 1.0), (860, 460, 0.7), (680, 600, 0.6), (330, 650, 0.6)]):
            g += kaiju_voador(x, y, s)
        g += f'<rect x="0" y="0" width="{W}" height="{H}" fill="#ff2a2a" opacity="0.08"/>'
    return g


def bomba_kaijus(cx=540, cy=560, r=300, brilho=1.0):
    """um enxame de monstros voadores virando uma bola gigante no céu."""
    rnd = random.Random(12)
    g = sky("#1a0814", "#a8342a", 0, H)
    g += f'<circle cx="{cx}" cy="{cy}" r="{r*1.5}" fill="#ff7a3a" opacity="{0.18*brilho}"/>'
    g += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ff9a4a" stroke="{_OL}" stroke-width="12"/>'
    g += f'<circle cx="{cx}" cy="{cy}" r="{r*0.7}" fill="#ffd27a" opacity="0.9"/>'
    for k in range(26):
        a = rnd.uniform(0, 2 * math.pi); d = rnd.uniform(0.2, 0.95) * r
        g += kaiju_voador(cx + d * math.cos(a), cy + d * math.sin(a), rnd.uniform(0.25, 0.45), c="#5a1a2a")
    for k in range(10):
        a = rnd.uniform(0, 2 * math.pi)
        g += kaiju_voador(cx + r * 1.25 * math.cos(a), cy + r * 1.25 * math.sin(a), 0.4)
    g += buildings(1600, night=True, lit=0.5, seed=13) + f'<rect x="0" y="1600" width="{W}" height="{H-1600}" fill="#1e1a1e"/>'
    return g


def cela_contencao():
    g = f'<rect width="{W}" height="{H}" fill="#1a1e26"/>'
    g += f'<rect x="80" y="300" width="920" height="1300" fill="#2a303a" stroke="{_OL}" stroke-width="10"/>'
    for k in range(9):
        g += f'<rect x="{110+k*105}" y="300" width="26" height="1300" fill="#8a929a" stroke="{_OL}" stroke-width="5"/>'
    g += f'<rect x="0" y="1600" width="{W}" height="{H-1600}" fill="#3a3e46"/>'
    for x in (160, 920):
        g += f'<circle cx="{x}" cy="230" r="40" fill="#ff3a3a" stroke="{_OL}" stroke-width="7"/><circle cx="{x}" cy="230" r="90" fill="#ff3a3a" opacity="0.18"/>'
    g += _T(540, 200, "CONTENÇÃO", 70, "#ff6a5a")
    return g


# ---------------- tribunal / estrada ----------------
def cervo(x, y, s=1.0, c="#a8743a"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<ellipse cx="0" cy="0" rx="130" ry="60" fill="{c}" stroke="{_OL}" stroke-width="8"/>'
            f'<path d="M-90,40 v120 M-50,40 v120 M60,40 v120 M100,40 v120" stroke="{c}" stroke-width="22"/>'
            f'<path d="M-90,40 v120 M-50,40 v120 M60,40 v120 M100,40 v120" stroke="{_OL}" stroke-width="30" opacity="0.25"/>'
            f'<path d="M100,-30 L150,-120 L200,-110 L170,-30 Z" fill="{c}" stroke="{_OL}" stroke-width="8"/>'
            f'<path d="M160,-120 l-20,-70 m10,30 l-30,-20 M185,-118 l20,-70 m-10,30 l30,-20" stroke="#5a3a1a" stroke-width="10" fill="none"/>'
            f'<circle cx="178" cy="-90" r="7" fill="{_OL}"/></g>')


def estrada_chuva(farol=True, ponte=True):
    """estrada de noite, chuva forte, ponte, faróis de um carro."""
    g = sky("#060812", "#1a2030", 0, 1100)
    g += f'<rect x="0" y="1100" width="{W}" height="{H-1100}" fill="#14161c"/>'
    g += f'<path d="M380,1100 L700,1100 L1080,{H} L0,{H} Z" fill="#2a2c34"/>'
    g += f'<path d="M540,1120 L540,1200 M540,1300 L540,1450 M540,1560 L540,1800" stroke="#f2c94c" stroke-width="12"/>'
    if ponte:
        g += (f'<path d="M0,1080 Q540,960 1080,1080" stroke="#5a5e6a" stroke-width="26" fill="none"/>'
              + "".join(f'<path d="M{k*120},{1080 - 120*math.sin(math.pi*k*120/1080)*0.9:.0f} V1100" stroke="#5a5e6a" stroke-width="10"/>' for k in range(10)))
    if farol:
        g += (f'<path d="M420,1900 L60,1100 L340,1100 Z" fill="#fff6c8" opacity="0.16"/>'
              f'<path d="M660,1900 L1020,1100 L740,1100 Z" fill="#fff6c8" opacity="0.16"/>')
    for k in range(90):
        x = (k * 97) % W; y = (k * 233) % H
        g += f'<path d="M{x},{y} l-14,50" stroke="#9ab0d0" stroke-width="3" opacity="0.5"/>'
    return g


def porta_casa(aberta=False, night=False):
    g = f'<rect width="{W}" height="{H}" fill="{"#2a2a3a" if night else "#e8d8c0"}"/>'
    g += f'<rect x="0" y="1550" width="{W}" height="{H-1550}" fill="#8a6a4a"/>'
    g += f'<rect x="320" y="420" width="440" height="1130" fill="#5a3a2a" stroke="{_OL}" stroke-width="12"/>'
    if aberta:
        g += f'<rect x="340" y="440" width="400" height="1110" fill="#f4e8c8"/><path d="M340,440 L250,500 L250,1520 L340,1550 Z" fill="#7a4a32" stroke="{_OL}" stroke-width="9"/>'
    else:
        g += f'<rect x="370" y="480" width="340" height="420" fill="#6a4a36" stroke="{_OL}" stroke-width="7"/>' \
             f'<rect x="370" y="980" width="340" height="500" fill="#6a4a36" stroke="{_OL}" stroke-width="7"/>' \
             f'<circle cx="700" cy="1000" r="22" fill="#f2c94c" stroke="{_OL}" stroke-width="6"/>'
    g += f'<path d="M820,700 h160 v220 h-160 Z" fill="#bfe2f2" stroke="{_OL}" stroke-width="8"/>'
    g += f'<path d="M100,700 h160 v220 h-160 Z" fill="#bfe2f2" stroke="{_OL}" stroke-width="8"/>'
    return g


def tribunal_juri(cheio=True, foco_jurado=False):
    """tribunal neutro (sem bandeira): parede de madeira, balança da justiça, bancada do juiz e a bancada do júri."""
    g = f'<rect width="{W}" height="{H}" fill="#7a4e32"/>'
    for k in range(12):
        g += f'<rect x="{k*90}" y="0" width="44" height="1250" fill="#6a4228" opacity="0.6"/>'
    g += (f'<circle cx="540" cy="330" r="130" fill="#f2c94c" stroke="{_OL}" stroke-width="10"/>'
          f'<path d="M540,240 V420 M450,290 H630 M470,290 l-40,80 h80 Z M610,290 l-40,80 h80 Z" stroke="{_OL}" stroke-width="9" fill="#e8c46a" stroke-linejoin="round"/>'
          f'<rect x="250" y="560" width="580" height="260" fill="#5a3420" stroke="{_OL}" stroke-width="10"/>'
          f'<rect x="250" y="540" width="580" height="40" fill="#8a5a3a" stroke="{_OL}" stroke-width="8"/>'
          f'<rect x="0" y="1250" width="{W}" height="{H-1250}" fill="#4a3022"/>')
    # bancada do júri (duas fileiras de 6 cadeiras)
    for row in range(2):
        y = 1000 + row * 170
        for k in range(6):
            x = 90 + k * 160
            g += f'<rect x="{x}" y="{y}" width="120" height="150" rx="16" fill="#8a2a2a" stroke="{_OL}" stroke-width="6"/>'
            if cheio:
                g += (f'<circle cx="{x+60}" cy="{y+30}" r="34" fill="#3a2a2a" stroke="{_OL}" stroke-width="5" opacity="0.85"/>'
                      f'<path d="M{x+15},{y+130} Q{x+60},{y+60} {x+105},{y+130} Z" fill="#3a2a2a" opacity="0.85"/>')
        g += f'<rect x="60" y="{y+120}" width="960" height="60" fill="#6a4228" stroke="{_OL}" stroke-width="8"/>'
    if foco_jurado:
        g += f'<circle cx="470" cy="1060" r="120" fill="#f2c94c" opacity="0.25"/>'
    return g


def meteoros_grandes(n=6, seed=9, y0=420, y1=1150):
    """sobreposição transparente: meteoros grandes em chamas caindo na diagonal."""
    rnd = random.Random(seed)
    g = ""
    for k in range(n):
        x, y, s = rnd.randint(140, 980), rnd.randint(y0, y1), rnd.uniform(0.8, 1.5)
        g += (f'<g transform="translate({x},{y}) scale({s})">'
              f'<path d="M0,0 L-260,-170 L-230,-200 Z" fill="#ffb347" opacity="0.55"/>'
              f'<path d="M0,0 L-170,-110 L-150,-130 Z" fill="#fff2b0" opacity="0.8"/>'
              f'<circle cx="0" cy="0" r="34" fill="#8a6a5a" stroke="{_OL}" stroke-width="7"/>'
              f'<circle cx="-8" cy="-6" r="8" fill="#5a4a3a"/><circle cx="12" cy="10" r="6" fill="#5a4a3a"/></g>')
    return g
