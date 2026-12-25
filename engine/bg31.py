"""Cenários novos (25/12, manhã): neve no Brasil (Copacabana com neve, cafezal com geada, chuveiro no frio,
telhado com caixa d'água congelada, floresta tropical com neve, estrada com neve), Natal roubado (caverna do
rabugento na montanha, vila natalina torta, beira do penhasco com trenó, árvore de Natal pelada) e vila ninja
(vila ninja original, caverna desabando, esconderijo subterrâneo, campo de guerra ninja, lua vermelha do sonho
sem fim, raposa gigante de nove caudas). Desenhos ORIGINAIS nossos.
"""
import math, random
from bg30 import *
from bg28 import _T

_OL = OL


def _flocos(n=60, seed=7, y0=0, y1=H, op=0.85):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.randint(0, W)}" cy="{r.randint(y0, y1)}" r="{r.choice((4, 6, 8, 10))}" fill="#ffffff" opacity="{op}"/>' for _ in range(n))


def _neve_topo(x, y, w, h=26):
    return f'<path d="M{x-6},{y+4} q{w*0.25},{-h} {w*0.5},{-h*0.6} q{w*0.25},{h*0.2} {w*0.5+12},{h*0.6} Z" fill="#f8faff" stroke="{_OL}" stroke-width="5"/>'


def _palmeira_neve(x, y, s=1.0):
    g = palm(x, y, s, leaf="#4a7a5a")
    for dx, dy in ((-70, -330), (40, -350), (90, -300), (-20, -370)):
        g += f'<ellipse cx="{x+dx*s}" cy="{y+dy*s}" rx="{46*s}" ry="{14*s}" fill="#f8faff" stroke="{_OL}" stroke-width="4"/>'
    return g


# ---------------- neve no Brasil ----------------
def copacabana_neve(neve=True, t="day"):
    night = t == "night"
    g = sky("#9aaec4" if not night else "#1e2840", "#e8eef4" if not night else "#4a5470", 0, 1100)
    # morros genéricos ao fundo (silhueta própria, sem marco reconhecível)
    g += f'<path d="M-20,1000 Q90,720 200,860 Q300,600 420,820 Q520,980 640,940 L640,1060 L-20,1060 Z" fill="#5a7a6a" stroke="{_OL}" stroke-width="6"/>'
    g += f'<path d="M760,1040 Q840,640 930,560 Q1010,640 1100,900 L1100,1060 Z" fill="#4a6a5a" stroke="{_OL}" stroke-width="6"/>'
    if neve:
        g += f'<path d="M150,800 Q200,860 250,830 Q300,640 330,700 Q380,760 400,800 Z" fill="#f8faff" opacity="0.95"/>'
        g += f'<path d="M880,600 Q930,560 980,610 Q960,660 930,640 Q900,680 880,600 Z" fill="#f8faff"/>'
    # prédios da orla
    g += buildings(1080, night=night, lit=0.5, seed=21)
    if neve:
        for k in range(9):
            g += _neve_topo(k * 125 - 10, 1080 - 210 - (k * 37 % 90), 120, 22)
    # mar
    g += f'<rect x="0" y="1060" width="{W}" height="140" fill="{"#5a8aa8" if not neve else "#7a98aa"}"/>'
    for k in range(6):
        g += f'<path d="M{k*190-40},{1120+k%2*30} q50,-18 100,0 t100,0" fill="none" stroke="#f8faff" stroke-width="6" opacity="0.7"/>'
    # areia (branca de neve)
    g += f'<rect x="0" y="1200" width="{W}" height="230" fill="{"#f4f6fa" if neve else "#f0d9a0"}"/>'
    # calçadão em ondas (padrão próprio em faixas)
    g += f'<rect x="0" y="1430" width="{W}" height="{H-1430}" fill="#f2efe6"/>'
    for k in range(9):
        y = 1460 + k * 56
        g += f'<path d="M-20,{y} ' + " ".join(f"q45,{-26 if j%2==0 else 26} 90,0" for j in range(14)) + '" fill="none" stroke="#2a2a30" stroke-width="16"/>'
    if neve:
        g += f'<rect x="0" y="1430" width="{W}" height="{H-1430}" fill="#ffffff" opacity="0.55"/>'
    g += _palmeira_neve(140, 1460, 1.15) if neve else palm(140, 1460, 1.15)
    g += _palmeira_neve(960, 1440, 1.0) if neve else palm(960, 1440, 1.0)
    # guarda-sol com neve
    g += f'<path d="M600,1400 V1240" stroke="{_OL}" stroke-width="10"/><path d="M470,1250 Q600,1130 730,1250 Z" fill="#e5383b" stroke="{_OL}" stroke-width="6"/>'
    g += f'<path d="M500,1220 Q600,1150 700,1220" fill="none" stroke="#ffffff" stroke-width="14"/>' if neve else ""
    if neve:
        g += f'<ellipse cx="340" cy="1380" rx="70" ry="22" fill="#ffffff" stroke="{_OL}" stroke-width="5"/>' \
             f'<circle cx="340" cy="1320" r="46" fill="#ffffff" stroke="{_OL}" stroke-width="5"/><circle cx="340" cy="1250" r="32" fill="#ffffff" stroke="{_OL}" stroke-width="5"/>' \
             f'<path d="M340,1252 l30,6 l-30,6 Z" fill="#f29a3a"/><circle cx="330" cy="1242" r="5" fill="{_OL}"/><circle cx="352" cy="1242" r="5" fill="{_OL}"/>' \
             f'<path d="M300,1280 h80" stroke="#5ad07a" stroke-width="14"/>'
        g += _flocos(70, 11)
    return g


def cafezal_geada(geada=True):
    g = sky("#b8c8d8" if geada else "#8ad0f0", "#eef2f6" if geada else "#e8f6fa", 0, 900)
    g += f'<path d="M-20,900 Q270,760 540,860 Q800,760 1100,880 L1100,1000 L-20,1000 Z" fill="{"#c8d4cc" if geada else "#6aa84a"}" stroke="{_OL}" stroke-width="6"/>'
    g += f'<rect x="0" y="960" width="{W}" height="{H-960}" fill="{"#a89a88" if geada else "#a8643a"}"/>'
    rnd = random.Random(4)
    for row in range(6):
        y = 1000 + row * 160
        s = 0.55 + row * 0.18
        for k in range(int(7 - row * 0.6) + 1):
            x = (k + (row % 2) * 0.5) * (1080 / max(1, int(7 - row * 0.6))) - 40
            g += f'<ellipse cx="{x}" cy="{y}" rx="{80*s}" ry="{70*s}" fill="{"#5a7a6a" if geada else "#2e7a3a"}" stroke="{_OL}" stroke-width="{4+row}"/>'
            for _ in range(5):
                bx, by = x + rnd.randint(-50, 50) * s, y + rnd.randint(-40, 30) * s
                g += f'<circle cx="{bx:.0f}" cy="{by:.0f}" r="{7*s:.0f}" fill="#d23b3b"/>'
            if geada:
                g += f'<path d="M{x-70*s},{y-30*s} Q{x},{y-90*s} {x+70*s},{y-30*s} Q{x},{y-50*s} {x-70*s},{y-30*s} Z" fill="#f4f8ff" opacity="0.95"/>' \
                     f'<ellipse cx="{x}" cy="{y}" rx="{80*s}" ry="{70*s}" fill="#e8f0ff" opacity="0.35"/>'
    if geada:
        g += _flocos(30, 5, 0, 900, 0.6)
    return g


def banheiro_frio(vapor=False, gelo=True):
    g = wall("#bcd4dc", 1500) + floor("#8aa0a8", 1500)
    for y in range(0, 1500, 120):
        g += f'<path d="M0,{y} H{W}" stroke="#a4bcc4" stroke-width="5"/>'
    for x in range(0, W, 120):
        g += f'<path d="M{x},0 V1500" stroke="#a4bcc4" stroke-width="5"/>'
    # chuveiro elétrico
    g += f'<path d="M760,120 V300 H620" fill="none" stroke="#8a8e98" stroke-width="22"/>'
    g += f'<rect x="470" y="270" width="200" height="120" rx="30" fill="#f4f4f0" stroke="{_OL}" stroke-width="7"/>' \
         f'<circle cx="570" cy="330" r="22" fill="#e5383b" stroke="{_OL}" stroke-width="5"/><path d="M570,316 V344" stroke="#fff" stroke-width="6"/>'
    g += f'<path d="M660,250 Q760,190 800,90" fill="none" stroke="#2a2a30" stroke-width="10"/>'
    if vapor:
        for k in range(3):
            g += smoke(480 + k * 60, 520 + k * 40, 0.7, "#ffffff", 0.6)
        for k in range(14):
            g += f'<path d="M{500+k*10},400 V{560+k%3*40}" stroke="#6ad0ff" stroke-width="5" opacity="0.8"/>'
    if gelo:
        for k in range(8):
            g += f'<path d="M{480+k*24},390 l10,{50+k%3*30} l10,{-50-k%3*30} Z" fill="#e8f8ff" stroke="{_OL}" stroke-width="4"/>'
        g += f'<rect x="0" y="0" width="{W}" height="{H}" fill="#dff2ff" opacity="0.18"/>'
    # janela com neve
    g += f'<rect x="90" y="180" width="260" height="300" rx="12" fill="#e8eef4" stroke="{_OL}" stroke-width="8"/>' + _flocos(10, 3, 200, 460).replace('fill="#ffffff"', 'fill="#9aaec4"')
    g += f'<path d="M220,180 V480 M90,330 H350" stroke="{_OL}" stroke-width="7"/>'
    return g


def telhado_caixa(estourou=False):
    g = sky("#9aaec4", "#e8eef4", 0, 1100) + _flocos(40, 9, 0, 1100)
    g += f'<path d="M-20,1150 L540,800 L1100,1150 L1100,{H} L-20,{H} Z" fill="#c8643a" stroke="{_OL}" stroke-width="8"/>'
    for k in range(12):
        y = 860 + k * 90
        g += f'<path d="M-20,{y+260} L540,{y-70} L1100,{y+260}" fill="none" stroke="#a8502a" stroke-width="6"/>'
    g += f'<path d="M-20,1150 L540,800 L1100,1150 L1100,1180 L540,840 L-20,1180 Z" fill="#f8faff" stroke="{_OL}" stroke-width="5"/>'
    # caixa d'água azul genérica
    g += f'<path d="M330,700 h420 l-30,330 h-360 Z" fill="#3a6ab8" stroke="{_OL}" stroke-width="8"/>' \
         f'<ellipse cx="540" cy="700" rx="215" ry="40" fill="#4a7ac8" stroke="{_OL}" stroke-width="8"/>' \
         f'<ellipse cx="540" cy="690" rx="200" ry="30" fill="#f8faff"/>'
    for k in range(9):
        g += f'<path d="M{380+k*42},1030 l9,{40+k%3*28} l9,{-40-k%3*28} Z" fill="#e8f8ff" stroke="{_OL}" stroke-width="4"/>'
    g += f'<path d="M740,980 H900 V1250" fill="none" stroke="#e8e4dc" stroke-width="30"/><path d="M740,980 H900 V1250" fill="none" stroke="{_OL}" stroke-width="4"/>'
    if estourou:
        g += f'<path d="M880,1120 l20,-20 l16,26 l18,-14 l-6,30 Z" fill="{_OL}"/>'
        for a in range(-60, 61, 20):
            r = math.radians(a)
            g += f'<path d="M900,1110 l{math.cos(r)*160:.0f},{math.sin(r)*120-60:.0f}" stroke="#bfe8ff" stroke-width="14" stroke-linecap="round"/>'
        g += f'<path d="M780,1090 l60,-40 l40,60 l50,-30" fill="none" stroke="#ffe066" stroke-width="10"/>'
    return g


def floresta_tropical_neve():
    g = sky("#a8b8c8", "#e8eef4", 0, 1000)
    g += jungle(False, True)
    g += f'<rect x="0" y="0" width="{W}" height="{H}" fill="#e8f2ff" opacity="0.35"/>'
    rnd = random.Random(12)
    for _ in range(26):
        x, y = rnd.randint(0, W), rnd.randint(500, 1700)
        g += f'<ellipse cx="{x}" cy="{y}" rx="{rnd.randint(40, 90)}" ry="{rnd.randint(12, 22)}" fill="#f8faff" stroke="{_OL}" stroke-width="4"/>'
    g += f'<rect x="0" y="1650" width="{W}" height="{H-1650}" fill="#f4f8ff" stroke="{_OL}" stroke-width="6"/>'
    g += _flocos(60, 13)
    return g


def estrada_neve(carros=True):
    g = sky("#9aaec4", "#e8eef4", 0, 1000) + _flocos(50, 17, 0, 1000)
    g += f'<path d="M-20,1000 Q300,880 540,960 Q800,880 1100,1000 L1100,{H} L-20,{H} Z" fill="#f4f8ff" stroke="{_OL}" stroke-width="6"/>'
    g += f'<path d="M420,1000 L660,1000 L1000,{H} L80,{H} Z" fill="#8a8e98" stroke="{_OL}" stroke-width="6"/>'
    g += f'<path d="M420,1000 L660,1000 L1000,{H} L80,{H} Z" fill="#ffffff" opacity="0.55"/>'
    for k in range(5):
        y = 1060 + k * 180
        g += f'<path d="M540,{y} V{y+90}" stroke="#f2c94c" stroke-width="{10+k*4}" opacity="0.7"/>'
    if carros:
        for (x, y, s, c, rot) in ((360, 1350, 1.0, "#e5383b", -14), (720, 1560, 1.25, "#3a6ab8", 18), (520, 1150, 0.6, "#f2c94c", 0)):
            g += f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">' \
                 f'<rect x="-130" y="-70" width="260" height="90" rx="26" fill="{c}" stroke="{_OL}" stroke-width="7"/>' \
                 f'<path d="M-80,-70 L-50,-130 H60 L95,-70 Z" fill="#bfe2f2" stroke="{_OL}" stroke-width="7"/>' \
                 f'<path d="M-90,-125 Q0,-160 100,-125 L90,-110 L-80,-110 Z" fill="#ffffff" stroke="{_OL}" stroke-width="4"/>' \
                 f'<circle cx="-75" cy="22" r="32" fill="#2a2a30"/><circle cx="80" cy="22" r="32" fill="#2a2a30"/></g>'
    return g


# ---------------- Natal roubado ----------------
def caverna_rabugento(t="night"):
    g = f'<rect width="{W}" height="{H}" fill="#2a2432"/>'
    g += f'<path d="M0,0 H{W} V400 Q980,300 900,420 Q760,260 600,360 Q420,220 280,380 Q140,300 0,420 Z" fill="#1a161e"/>'
    # boca da caverna com a vila lá embaixo (luzinhas)
    g += f'<path d="M620,520 Q820,380 1000,520 L1000,980 L620,980 Z" fill="#1e2848" stroke="{_OL}" stroke-width="8"/>'
    rnd = random.Random(3)
    for _ in range(30):
        g += f'<circle cx="{rnd.randint(640, 990)}" cy="{rnd.randint(820, 970)}" r="{rnd.choice((4, 6, 8))}" fill="{rnd.choice(("#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff"))}"/>'
    g += _flocos(14, 5, 540, 900)
    # paredes de pedra
    for k in range(10):
        x, y = rnd.randint(0, W), rnd.randint(500, 1400)
        g += f'<ellipse cx="{x}" cy="{y}" rx="{rnd.randint(60, 140)}" ry="{rnd.randint(30, 70)}" fill="#3a3244" opacity="0.7"/>'
    g += floor("#3a3040", 1480)
    # bancada de invenções, poltrona e lareira apagada
    g += f'<rect x="60" y="1220" width="420" height="40" fill="#6a4a3a" stroke="{_OL}" stroke-width="7"/><path d="M90,1260 V1480 M450,1260 V1480" stroke="{_OL}" stroke-width="14"/>'
    g += f'<path d="M120,1220 l40,-120 l40,120 Z" fill="#8a8e98" stroke="{_OL}" stroke-width="5"/><circle cx="300" cy="1170" r="50" fill="#5a6a7a" stroke="{_OL}" stroke-width="6"/>' \
         f'<path d="M300,1170 l30,-30 M380,1220 v-90 h50" stroke="#f2c94c" stroke-width="8" fill="none"/>'
    g += f'<path d="M640,1480 V1160 Q640,1100 700,1100 H900 Q960,1100 960,1160 V1480 Z" fill="#7a3a5a" stroke="{_OL}" stroke-width="8"/>' \
         f'<rect x="610" y="1300" width="380" height="90" rx="30" fill="#8a4a6a" stroke="{_OL}" stroke-width="8"/>'
    g += f'<path d="M40,980 H560" stroke="#2a2a30" stroke-width="6"/>' + "".join(
        f'<path d="M{80+k*60},980 v{30+k%3*20}" stroke="#4a4a52" stroke-width="5"/><circle cx="{80+k*60}" cy="{1010+k%3*20}" r="9" fill="#4a4a52"/>' for k in range(8))
    return g


def vila_natal(night=False, vazia=False, seed=8):
    g = sky("#1e2848" if night else "#bcd8f0", "#4a5470" if night else "#f4f8ff", 0, 1200)
    g += (moon(840, 240) + stars(40, 900)) if night else cloud(260, 300, 1.0) + cloud(780, 420, 0.8)
    rnd = random.Random(seed)
    g += f'<rect x="0" y="1180" width="{W}" height="{H-1180}" fill="#f4f8ff" stroke="{_OL}" stroke-width="6"/>'
    cores = ["#e5566b", "#6ad0ff", "#f2c94c", "#c88ae8", "#5ad07a", "#f29a3a"]
    for k in range(6):
        x = 40 + k * 175 + rnd.randint(-20, 20)
        w, h = rnd.randint(150, 190), rnd.randint(260, 420)
        lean = rnd.choice((-18, -10, 10, 18))
        base = 1220 + (k % 2) * 30
        c = cores[k % len(cores)]
        g += f'<path d="M{x},{base} L{x+lean*0.3},{base-h} L{x+w+lean*0.3},{base-h} L{x+w},{base} Z" fill="{c}" stroke="{_OL}" stroke-width="7"/>'
        g += f'<path d="M{x-14+lean*0.3},{base-h+8} L{x+w/2+lean},{base-h-120} L{x+w+14+lean*0.3},{base-h+8} Z" fill="#f8faff" stroke="{_OL}" stroke-width="7"/>'
        for j in range(2):
            wy = base - h + 70 + j * 120
            lit = night and not vazia
            g += f'<rect x="{x+30}" y="{wy}" width="{w-60}" height="70" rx="30" fill="{"#ffe9a8" if lit else "#bcd8f0"}" stroke="{_OL}" stroke-width="5"/>'
        if not vazia:
            g += "".join(f'<circle cx="{x+12+i*(w-24)/7:.0f}" cy="{base-h+14+(i%2)*10}" r="9" fill="{cores[(i+k)%6]}" stroke="{_OL}" stroke-width="3"/>' for i in range(8))
            g += f'<circle cx="{x+w/2}" cy="{base-60}" r="34" fill="none" stroke="#2e7a3a" stroke-width="16"/><circle cx="{x+w/2}" cy="{base-94}" r="10" fill="#e5383b"/>'
    # árvore torta da praça
    if not vazia:
        g += f'<path d="M540,1700 L400,1700 L520,1500 L430,1500 L540,1300 L470,1300 L560,1120 L650,1300 L590,1300 L680,1500 L600,1500 L700,1700 Z" fill="#2e7a3a" stroke="{_OL}" stroke-width="7"/>' \
             f'<path d="M560,1120 l14,-34 l14,34 l-28,-20 h28 Z" fill="#f2c94c" stroke="{_OL}" stroke-width="4"/>'
        g += "".join(f'<circle cx="{rnd.randint(450, 660)}" cy="{rnd.randint(1200, 1680)}" r="13" fill="{rnd.choice(cores)}" stroke="{_OL}" stroke-width="3"/>' for _ in range(16))
        for k in range(4):
            g += gift(380 + k * 110, 1760, 0.8, cores[k], "#f8f4ec")
    else:
        g += f'<path d="M560,1700 V1180" stroke="#7a5236" stroke-width="22"/><path d="M500,1700 h120" stroke="{_OL}" stroke-width="10"/>'
    g += _flocos(30, seed + 2, 0, 1700, 0.7)
    return g


def penhasco_treno(caindo=True):
    g = sky("#1e2848", "#5a6a8a", 0, H) + stars(50, 1100) + moon(220, 260, 70)
    g += f'<path d="M-20,{H} L-20,1150 Q200,1080 420,1150 L560,1210 L620,{H} Z" fill="#f4f8ff" stroke="{_OL}" stroke-width="8"/>'
    g += f'<path d="M560,1210 L700,{H}" stroke="#9aaec4" stroke-width="16"/>'
    g += f'<path d="M620,{H} L1100,{H} L1100,1700 Q900,1660 700,1720 Z" fill="#2a3450" opacity="0.8"/>'
    # vila lá embaixo
    rnd = random.Random(2)
    for _ in range(40):
        g += f'<circle cx="{rnd.randint(640, 1080)}" cy="{rnd.randint(1600, 1900)}" r="5" fill="{rnd.choice(("#f2c94c", "#e5383b", "#5ad07a"))}"/>'
    # trenó cheio de presentes na beirada
    ang = -18 if caindo else 0
    g += f'<g transform="translate(560,1150) rotate({ang})">' \
         f'<path d="M-260,0 Q-280,-150 -160,-160 H120 Q200,-160 200,-60 L180,0 Z" fill="#b8323a" stroke="{_OL}" stroke-width="8"/>' \
         f'<path d="M-300,40 H230 Q280,40 280,-10" fill="none" stroke="#c8a03a" stroke-width="16"/>'
    cols = ["#5ad07a", "#6ad0ff", "#f2c94c", "#c88ae8", "#e5566b"]
    for k in range(7):
        x, y = -230 + k * 60, -170 - (k % 3) * 70
        g += f'<rect x="{x}" y="{y-90}" width="{90}" height="90" fill="{cols[k%5]}" stroke="{_OL}" stroke-width="5"/><path d="M{x+45},{y-90} V{y}" stroke="#f8f4ec" stroke-width="10"/>'
    g += '</g>'
    g += _flocos(30, 4, 0, 1400)
    return g


def arvore_pelada():
    g = wall("#3a2a3a", 1450) + floor("#5a4030", 1450)
    g += window(700, 300, 280, 340, night=True)
    g += f'<path d="M420,1450 V820" stroke="#7a5236" stroke-width="26"/>'
    for k, y in enumerate((900, 1000, 1100, 1200)):
        g += f'<path d="M420,{y} l{-140+k*20},-60 M420,{y} l{140-k*20},-60" stroke="#7a5236" stroke-width="12"/>'
    g += f'<path d="M300,1450 h240 l-20,-70 h-200 Z" fill="#b8323a" stroke="{_OL}" stroke-width="7"/>'
    g += f'<path d="M80,1300 h140 v150 h-140 Z" fill="none" stroke="#8a8e98" stroke-width="6" stroke-dasharray="16 12"/>'
    g += _T(150, 1250, "?", 120, "#f2c94c")
    return g


# ---------------- vila ninja ----------------
def vila_ninja(t="day", fogo=False, seed=5):
    night = t == "night"
    g = sky("#2a1a2a" if fogo else ("#1e2848" if night else "#9ad0f0"), "#8a3a2a" if fogo else ("#4a5470" if night else "#f4f0e0"), 0, 1150)
    if not fogo:
        g += (moon(820, 260) + stars(30, 800)) if night else cloud(240, 320, 1.1) + cloud(760, 440, 0.8)
    # paredão de pedra com cachoeira (original, sem rostos)
    g += f'<path d="M-20,1000 L-20,620 Q120,540 260,600 Q420,520 560,610 L560,1000 Z" fill="#8a7a6a" stroke="{_OL}" stroke-width="7"/>'
    g += f'<path d="M300,600 Q320,800 300,1000 H360 Q380,800 360,600 Z" fill="#bfe8ff" stroke="{_OL}" stroke-width="5"/>'
    g += f'<rect x="0" y="990" width="{W}" height="520" fill="#6a9a4a" stroke="{_OL}" stroke-width="6"/>'
    rnd = random.Random(seed)
    for row in range(3):
        y = 1050 + row * 150
        for k in range(6 - row):
            x = k * (1080 / (6 - row)) + rnd.randint(-20, 20) + row * 40
            w, h = 170 + row * 30, 130 + row * 30
            roof = rnd.choice(("#b8323a", "#3a8a6a", "#c8703a"))
            g += f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="#e8d4b0" stroke="{_OL}" stroke-width="6"/>' \
                 f'<path d="M{x-24},{y-h+6} Q{x+w/2},{y-h-70} {x+w+24},{y-h+6} Z" fill="{roof}" stroke="{_OL}" stroke-width="6"/>' \
                 f'<rect x="{x+w*0.35}" y="{y-h*0.55}" width="{w*0.3}" height="{h*0.55}" fill="#7a4a2a" stroke="{_OL}" stroke-width="4"/>'
    # torre redonda central (genérica)
    g += f'<rect x="700" y="640" width="260" height="380" fill="#d8643a" stroke="{_OL}" stroke-width="7"/>' \
         f'<path d="M670,650 Q830,540 990,650 Z" fill="#b8323a" stroke="{_OL}" stroke-width="7"/>' \
         f'<circle cx="830" cy="760" r="56" fill="#f8f4ec" stroke="{_OL}" stroke-width="6"/>' \
         f'<path d="M800,760 q30,-40 60,0 q-30,40 -60,0" fill="none" stroke="#b8323a" stroke-width="8"/>'
    g += f'<rect x="0" y="1500" width="{W}" height="{H-1500}" fill="#c8a878" stroke="{_OL}" stroke-width="6"/>'
    if fogo:
        for x in (160, 520, 880):
            g += smoke(x, 900, 1.3, "#3a2a2a", 0.8)
        g += f'<rect width="{W}" height="{H}" fill="#e5383b" opacity="0.18"/>'
    return g


def caverna_desaba(fase=1):
    g = f'<rect width="{W}" height="{H}" fill="#3a3238"/>'
    g += f'<path d="M0,0 H{W} V520 Q900,620 760,540 Q600,680 420,560 Q240,660 0,540 Z" fill="#241e24"/>'
    rnd = random.Random(8)
    for _ in range(12):
        x, y = rnd.randint(0, W), rnd.randint(600, 1500)
        g += f'<ellipse cx="{x}" cy="{y}" rx="{rnd.randint(60, 150)}" ry="{rnd.randint(30, 70)}" fill="#4a4048" opacity="0.8"/>'
    g += floor("#4a4044", 1500)
    for k in range(5 + fase * 4):
        x = rnd.randint(40, 1040); y = rnd.randint(120, 1300) if fase > 1 else rnd.randint(100, 700)
        s = rnd.uniform(0.5, 1.3)
        g += f'<path d="M{x},{y} l{70*s:.0f},{-30*s:.0f} l{60*s:.0f},{50*s:.0f} l{-20*s:.0f},{70*s:.0f} l{-90*s:.0f},{10*s:.0f} Z" fill="#7a6a6a" stroke="{_OL}" stroke-width="6"/>'
        g += f'<path d="M{x+60*s:.0f},{y-60*s:.0f} v-60 M{x+20*s:.0f},{y-70*s:.0f} v-40" stroke="#c8b8a8" stroke-width="5" opacity="0.6"/>'
    if fase > 1:
        g += f'<path d="M560,1500 l240,-260 l200,120 l60,180 Z" fill="#6a5a5a" stroke="{_OL}" stroke-width="9"/>'
        g += smoke(300, 1300, 1.2, "#8a7a7a", 0.7) + smoke(800, 1100, 1.0, "#8a7a7a", 0.6)
    return g


def esconderijo_raiz():
    g = f'<rect width="{W}" height="{H}" fill="#1e1a22"/>'
    for k in range(9):
        x = 60 + k * 120
        g += f'<path d="M{x},0 Q{x+40},{300+k*40} {x-20},{700+k%3*120} Q{x+30},{900} {x+10},1100" fill="none" stroke="#5a4a3a" stroke-width="{18-k%3*4}"/>'
    g += f'<ellipse cx="540" cy="760" rx="300" ry="160" fill="#5ad07a" opacity="0.12"/>'
    g += floor("#2e2a30", 1480)
    # trono de raízes do velho
    g += f'<path d="M700,1480 V1060 Q700,980 780,980 H960 Q1040,980 1040,1060 V1480 Z" fill="#4a3a2a" stroke="{_OL}" stroke-width="8"/>'
    g += f'<path d="M720,1060 Q760,1020 800,1080 Q840,1010 880,1070 Q920,1010 960,1080" fill="none" stroke="#6a5a3a" stroke-width="12"/>'
    for x in (150, 360):
        g += f'<rect x="{x-22}" y="1240" width="44" height="240" fill="#6a5a5a" stroke="{_OL}" stroke-width="5"/>' \
             f'<path d="M{x},1240 q-26,-50 0,-90 q26,40 0,90" fill="#f29a3a" stroke="{_OL}" stroke-width="4"/>'
    return g


def campo_guerra_ninja(seed=3):
    g = sky("#4a3a3a", "#c8a07a", 0, 1150)
    g += f'<circle cx="760" cy="420" r="120" fill="#f2c94c" opacity="0.5"/>'
    g += f'<path d="M-20,1100 L160,760 L300,1000 L480,700 L700,1040 L880,780 L1100,1060 V1150 H-20 Z" fill="#6a4a3a" stroke="{_OL}" stroke-width="7"/>'
    g += f'<rect x="0" y="1120" width="{W}" height="{H-1120}" fill="#a8845a" stroke="{_OL}" stroke-width="6"/>'
    rnd = random.Random(seed)
    for _ in range(10):
        x, y = rnd.randint(0, W), rnd.randint(1180, 1850)
        g += f'<ellipse cx="{x}" cy="{y}" rx="{rnd.randint(60, 140)}" ry="{rnd.randint(16, 30)}" fill="#7a5a3a" stroke="{_OL}" stroke-width="5"/>'
    for x in (180, 540, 900):
        g += smoke(x, 1000, 1.1, "#5a4a4a", 0.7)
    # bandeirinhas neutras (sem símbolos reais)
    for k, x in enumerate((90, 330, 760, 990)):
        g += f'<path d="M{x},1400 V1120" stroke="{_OL}" stroke-width="10"/><path d="M{x},1120 l110,30 l-110,30 Z" fill="{("#3a6ab8", "#e5383b", "#5ad07a", "#f2c94c")[k]}" stroke="{_OL}" stroke-width="5"/>'
    return g


def lua_sonho(cx=540, cy=640, r=300):
    g = f'<rect width="{W}" height="{H}" fill="#14101e"/>' + stars(60, H)
    g += f'<circle cx="{cx}" cy="{cy}" r="{r+80}" fill="#e5383b" opacity="0.18"/>'
    g += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#c8323a" stroke="{_OL}" stroke-width="10"/>'
    for k in range(3):
        rr = r * (0.75 - k * 0.22)
        g += f'<circle cx="{cx}" cy="{cy}" r="{rr:.0f}" fill="none" stroke="#2a1018" stroke-width="12"/>'
    for a in range(0, 360, 120):
        rad = math.radians(a)
        x, y = cx + math.cos(rad) * r * 0.53, cy + math.sin(rad) * r * 0.53
        g += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="22" fill="#2a1018"/>'
    g += f'<circle cx="{cx}" cy="{cy}" r="34" fill="#2a1018"/>'
    # gente dormindo de pé, embaixo, com fios de luz
    for k in range(9):
        x = 80 + k * 115
        g += f'<path d="M{x},1820 V1560" stroke="#3a3048" stroke-width="44" stroke-linecap="round"/><circle cx="{x}" cy="1520" r="34" fill="#3a3048"/>' \
             f'<path d="M{x},1490 Q{(x+cx)/2},{1100} {cx},{cy+r}" fill="none" stroke="#e5383b" stroke-width="3" opacity="0.6"/>'
    return g


def raposa_gigante(x=540, y=900, s=1.0, c="#c8323a", c2="#7a1a2a", rugindo=True):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    for k in range(9):
        a = -160 + k * 17
        rad = math.radians(a)
        ex, ey = math.cos(rad) * 520, math.sin(rad) * 420 - 80
        g += f'<path d="M0,120 Q{ex*0.4:.0f},{ey*0.2-40:.0f} {ex:.0f},{ey:.0f} Q{ex*0.6+40:.0f},{ey*0.5+60:.0f} 40,180 Z" fill="{c}" stroke="{_OL}" stroke-width="8"/>'
    g += f'<ellipse cx="0" cy="260" rx="260" ry="220" fill="{c}" stroke="{_OL}" stroke-width="9"/>'
    g += f'<path d="M-200,-60 L-150,-300 L-60,-120 Z M200,-60 L150,-300 L60,-120 Z" fill="{c}" stroke="{_OL}" stroke-width="8"/>'
    g += f'<path d="M-180,-80 Q0,-200 180,-80 Q230,80 0,190 Q-230,80 -180,-80 Z" fill="{c}" stroke="{_OL}" stroke-width="9"/>'
    g += f'<path d="M-130,-30 l90,30 l-90,10 Z M130,-30 l-90,30 l90,10 Z" fill="#f2c94c" stroke="{_OL}" stroke-width="5"/>'
    g += f'<path d="M-30,-10 v26 M30,-10 v26" stroke="{_OL}" stroke-width="7"/>'
    if rugindo:
        g += f'<path d="M-90,90 Q0,200 90,90 Q0,130 -90,90 Z" fill="{c2}" stroke="{_OL}" stroke-width="6"/>' \
             f'<path d="M-70,96 l14,26 l14,-24 l14,26 l14,-26 l14,26 l14,-26 l14,26 l14,-26" fill="#f8f4ec" stroke="{_OL}" stroke-width="3"/>'
    g += '</g>'
    return g
