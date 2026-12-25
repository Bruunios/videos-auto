"""Cenários novos (25/12, tarde): multiverso do herói aranha (estátua com andaime à noite, sala do feiticeiro,
céu rachando com portais, sala de entrevista/escândalo), 11 dias sem dormir (quarto anos 60 com relógio,
fliperama, feira de ciências) e caçadores (floresta das formigas quimera, palácio das formigas, quarto do jogo de
tabuleiro). Desenhos ORIGINAIS nossos.
"""
import math, random
from bg31 import *

_OL = OL


def _star_field(n=50, seed=4, y1=1100):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.randint(0, W)}" cy="{r.randint(0, y1)}" r="{r.choice((2, 3, 4))}" fill="#fff" opacity="{r.uniform(0.4, 0.95):.2f}"/>' for _ in range(n))


# ---------------- herói aranha / multiverso ----------------
def estatua_andaime(rachado=False, seed=3):
    g = sky("#141a3a", "#3a3a6a", 0, 1300) + _star_field(60, seed)
    g += f'<circle cx="860" cy="260" r="80" fill="#f4f0dc" stroke="{_OL}" stroke-width="6"/>'
    if rachado:
        for k, (x, y) in enumerate(((200, 200), (520, 120), (760, 420))):
            g += f'<path d="M{x},{y} l40,60 l-30,40 l50,70 l-20,50" fill="none" stroke="#ffb84a" stroke-width="10"/>'
            g += f'<path d="M{x},{y} l40,60 l-30,40 l50,70 l-20,50" fill="none" stroke="#fff6d8" stroke-width="4"/>'
    # cidade ao longe
    g += buildings(1250, night=True, lit=0.6, seed=seed + 11)
    # água
    g += f'<rect x="0" y="1250" width="{W}" height="{H-1250}" fill="#1e2a4a"/>'
    for k in range(8):
        g += f'<path d="M{k*150-30},{1320+k%3*90} q40,-14 80,0 t80,0" fill="none" stroke="#6ad0ff" stroke-width="5" opacity="0.5"/>'
    # pedestal
    g += f'<path d="M330,1500 L750,1500 L700,1180 L380,1180 Z" fill="#8a8478" stroke="{_OL}" stroke-width="8"/>'
    g += f'<rect x="360" y="1150" width="360" height="40" fill="#9a9488" stroke="{_OL}" stroke-width="7"/>'
    # estátua genérica (manto, tocha levantada), verde-acinzentado
    sc = "#7aa89a"
    g += f'<path d="M440,1150 Q430,900 470,760 Q540,700 610,760 Q650,900 640,1150 Z" fill="{sc}" stroke="{_OL}" stroke-width="8"/>'
    g += f'<path d="M470,800 Q540,860 610,800" fill="none" stroke="#5a8a7a" stroke-width="8"/>'
    g += f'<circle cx="540" cy="700" r="56" fill="{sc}" stroke="{_OL}" stroke-width="8"/>'
    g += "".join(f'<path d="M{540+60*math.cos(a)},{700+60*math.sin(a)} L{540+92*math.cos(a)},{700+92*math.sin(a)}" stroke="{_OL}" stroke-width="8"/>'
                 for a in [math.pi * (1.05 + i * 0.18) for i in range(6)])
    g += f'<path d="M600,780 L690,500" stroke="{_OL}" stroke-width="40" stroke-linecap="round"/><path d="M600,780 L690,500" stroke="{sc}" stroke-width="28" stroke-linecap="round"/>'
    g += f'<path d="M672,500 L708,500 L700,450 L680,450 Z" fill="#c8a83a" stroke="{_OL}" stroke-width="6"/>'
    g += f'<path d="M690,452 Q660,400 690,350 Q720,400 690,452 Z" fill="#ffb84a" stroke="{_OL}" stroke-width="5"/>'
    # andaime
    for x in (360, 470, 610, 720):
        g += f'<path d="M{x},1180 L{x},640" stroke="#c8a040" stroke-width="12"/>'
    for y in (1080, 960, 840, 720):
        g += f'<path d="M350,{y} L730,{y}" stroke="#c8a040" stroke-width="10"/>'
        g += f'<path d="M360,{y} L470,{y-120} M610,{y} L720,{y-120}" stroke="#a88030" stroke-width="6"/>'
    # holofotes
    g += f'<path d="M100,1250 L300,300 L380,320 Z" fill="#fff6c8" opacity="0.12"/><path d="M980,1250 L780,300 L700,320 Z" fill="#fff6c8" opacity="0.12"/>'
    return g


def sala_feiticeiro(brilho=True):
    g = f'<rect width="{W}" height="{H}" fill="#2a1e2e"/>'
    # janela redonda com vitral geométrico próprio
    g += f'<circle cx="540" cy="560" r="260" fill="#3a5a8a" stroke="{_OL}" stroke-width="12"/>'
    for k in range(8):
        a = k * math.pi / 4
        g += f'<path d="M540,560 L{540+260*math.cos(a)},{560+260*math.sin(a)}" stroke="#c8a040" stroke-width="10"/>'
    g += f'<circle cx="540" cy="560" r="110" fill="#5a8ac8" stroke="#c8a040" stroke-width="10"/><circle cx="540" cy="560" r="40" fill="#f2c94c" stroke="{_OL}" stroke-width="6"/>'
    # estantes
    for x in (40, 860):
        g += f'<rect x="{x}" y="300" width="180" height="1100" fill="#4a2e22" stroke="{_OL}" stroke-width="8"/>'
        for y in range(360, 1380, 150):
            g += f'<rect x="{x}" y="{y+100}" width="180" height="14" fill="#2a1a14"/>'
            for j in range(6):
                c = ("#c8323a", "#2a6a5a", "#c8a040", "#5a3a8a", "#3a5a8a", "#a85a2a")[(j + y) % 6]
                g += f'<rect x="{x+10+j*28}" y="{y+18+(j%2)*10}" width="24" height="{82-(j%2)*10}" fill="{c}" stroke="{_OL}" stroke-width="3"/>'
    # piso e escada
    g += f'<rect x="0" y="1400" width="{W}" height="{H-1400}" fill="#3a2a2a"/>'
    for k in range(7):
        g += f'<path d="M{k*180-60},1400 L{k*180-260},{H}" stroke="#2a1e1e" stroke-width="6"/>'
    # velas
    for x, y in ((280, 1360), (800, 1360), (330, 1380), (750, 1380)):
        g += f'<rect x="{x-10}" y="{y-70}" width="20" height="70" fill="#f4ecd8" stroke="{_OL}" stroke-width="4"/>'
        g += f'<path d="M{x},{y-104} q-14,20 0,34 q14,-14 0,-34Z" fill="#ffb84a"/><circle cx="{x}" cy="{y-80}" r="40" fill="#ffb84a" opacity="0.15"/>'
    if brilho:
        g += magic_circle(540, 1500, 1.1, "#f29a3a")
    return g


def ceu_rachado(n=5, seed=6):
    g = sky("#1a0e2a", "#5a2a4a", 0, 1400) + _star_field(40, seed, 900)
    r = random.Random(seed)
    for k in range(n):
        x, y = r.randint(120, 960), r.randint(120, 820)
        pts = f"M{x},{y}"
        for j in range(6):
            x += r.randint(-60, 60); y += r.randint(30, 80); pts += f" L{x},{y}"
        g += f'<path d="{pts}" fill="none" stroke="#ff7ac8" stroke-width="22" opacity="0.35"/><path d="{pts}" fill="none" stroke="#ffe8f8" stroke-width="6"/>'
    for k in range(3):
        x, y = r.randint(160, 920), r.randint(200, 800)
        g += f'<ellipse cx="{x}" cy="{y}" rx="{70+k*10}" ry="{100+k*12}" fill="#2a0e3a" stroke="#f29a3a" stroke-width="14"/>'
        g += f'<ellipse cx="{x}" cy="{y}" rx="{50+k*10}" ry="{78+k*12}" fill="none" stroke="#ffe0a0" stroke-width="5"/>'
    g += buildings(1450, night=True, lit=0.4, seed=seed + 3)
    g += f'<rect x="0" y="1450" width="{W}" height="{H-1450}" fill="#1e1a24"/>'
    return g


def tela_noticia(manchete="É ELE!", sub="O HERÓI TEM ROSTO", cor="#e5383b"):
    g = f'<rect width="{W}" height="{H}" fill="#14141c"/>'
    g += f'<rect x="80" y="380" width="920" height="900" rx="40" fill="#2a2a3a" stroke="{_OL}" stroke-width="12"/>'
    g += f'<rect x="120" y="420" width="840" height="680" fill="#3a5a8a"/>'
    g += f'<clipPath id="tvclip"><rect x="120" y="420" width="840" height="680"/></clipPath><g clip-path="url(#tvclip)">' + buildings(1100, night=False, lit=0.0, seed=9) + '</g>'
    g += f'<rect x="120" y="980" width="840" height="120" fill="{cor}"/>'
    g += f'<text x="540" y="1065" font-family="Poppins" font-weight="800" font-size="78" fill="#fff" text-anchor="middle">{manchete}</text>'
    g += f'<rect x="120" y="1100" width="840" height="70" fill="#f8f4ec"/>'
    g += f'<text x="540" y="1150" font-family="Poppins" font-weight="700" font-size="44" fill="#14141c" text-anchor="middle">{sub}</text>'
    g += f'<circle cx="190" cy="470" r="18" fill="#e5383b"/><text x="220" y="486" font-family="Poppins" font-weight="800" font-size="40" fill="#fff">AO VIVO</text>'
    g += f'<rect x="0" y="1500" width="{W}" height="{H-1500}" fill="#1e1e28"/>'
    return g


# ---------------- 11 dias sem dormir ----------------
def quarto_anos60(night=True, dia_txt="DIA 1"):
    g = f'<rect width="{W}" height="1400" fill="{"#3a4a5a" if night else "#d8c8a0"}"/>'
    for k in range(12):
        g += f'<rect x="{k*90}" y="0" width="45" height="1400" fill="#ffffff" opacity="0.05"/>'
    # janela
    g += f'<rect x="620" y="260" width="360" height="420" fill="{"#141a3a" if night else "#9ad0f0"}" stroke="#8a5a3a" stroke-width="18"/>'
    g += f'<path d="M800,260 V680 M620,470 H980" stroke="#8a5a3a" stroke-width="12"/>'
    if night:
        g += f'<circle cx="900" cy="340" r="34" fill="#f4f0dc"/>'
    # relógio de parede
    g += f'<circle cx="270" cy="400" r="130" fill="#f4ecd8" stroke="{_OL}" stroke-width="12"/>'
    for k in range(12):
        a = k * math.pi / 6
        g += f'<path d="M{270+100*math.sin(a)},{400-100*math.cos(a)} L{270+115*math.sin(a)},{400-115*math.cos(a)}" stroke="{_OL}" stroke-width="7"/>'
    g += f'<path d="M270,400 L270,320 M270,400 L330,430" stroke="{_OL}" stroke-width="10" stroke-linecap="round"/>'
    # calendário
    g += f'<rect x="190" y="620" width="170" height="200" fill="#f8f4ec" stroke="{_OL}" stroke-width="7"/><rect x="190" y="620" width="170" height="54" fill="#e5383b"/>'
    g += f'<text x="275" y="660" font-family="Poppins" font-weight="800" font-size="34" fill="#fff" text-anchor="middle">1963</text>'
    g += f'<text x="275" y="770" font-family="Poppins" font-weight="800" font-size="56" fill="#221c22" text-anchor="middle">{dia_txt.split()[-1]}</text>'
    # flâmula, rádio, cama
    g += f'<path d="M440,560 L600,600 L440,640 Z" fill="#3a6aa8" stroke="{_OL}" stroke-width="5"/>'
    g += f'<rect x="0" y="1400" width="{W}" height="{H-1400}" fill="#7a5a3a"/>'
    for k in range(10):
        g += f'<path d="M0,{1440+k*52} H{W}" stroke="#6a4a2e" stroke-width="5"/>'
    g += f'<rect x="560" y="1180" width="520" height="260" rx="20" fill="#d84a3a" stroke="{_OL}" stroke-width="8"/><rect x="900" y="1120" width="180" height="100" rx="30" fill="#f8f4ec" stroke="{_OL}" stroke-width="7"/>'
    g += f'<rect x="80" y="1250" width="220" height="150" fill="#8a6a4a" stroke="{_OL}" stroke-width="7"/><rect x="120" y="1180" width="140" height="70" rx="12" fill="#c8a060" stroke="{_OL}" stroke-width="6"/>'
    g += f'<circle cx="160" cy="1215" r="20" fill="#5a3a2a"/><path d="M200,1200 H240 M200,1225 H240" stroke="#5a3a2a" stroke-width="6"/>'
    if night:
        g += f'<rect width="{W}" height="{H}" fill="#0a1030" opacity="0.25"/>'
    return g


def fliperama(seed=2):
    g = f'<rect width="{W}" height="{H}" fill="#1a1028"/>'
    g += f'<rect x="0" y="120" width="{W}" height="60" fill="#ff7ac8" opacity="0.8"/><rect x="0" y="200" width="{W}" height="16" fill="#6ad0ff" opacity="0.8"/>'
    g += f'<text x="540" y="168" font-family="Poppins" font-weight="800" font-size="52" fill="#1a1028" text-anchor="middle">FLIPERAMA</text>'
    cols = ("#e5383b", "#3a6aa8", "#5ad07a", "#f29a3a")
    for k, x in enumerate((40, 300, 560, 820)):
        c = cols[k]
        g += f'<path d="M{x},1500 L{x},560 Q{x+110},480 {x+220},560 L{x+220},1500 Z" fill="{c}" stroke="{_OL}" stroke-width="9"/>'
        g += f'<rect x="{x+30}" y="640" width="160" height="210" rx="12" fill="#0a0a14" stroke="{_OL}" stroke-width="6"/>'
        r = random.Random(seed + k)
        for j in range(6):
            g += f'<circle cx="{x+50+r.randint(0,120)}" cy="{660+r.randint(0,170)}" r="{r.choice((6,9,12))}" fill="{r.choice(("#f2c94c","#6ad0ff","#ff7ac8","#5ad07a"))}"/>'
        g += f'<path d="M{x+10},920 L{x+210},920 L{x+230},1000 L{x-10},1000 Z" fill="#2a2a34" stroke="{_OL}" stroke-width="6"/>'
        g += f'<circle cx="{x+60}" cy="960" r="16" fill="#f2c94c" stroke="{_OL}" stroke-width="4"/><circle cx="{x+150}" cy="960" r="16" fill="#e5383b" stroke="{_OL}" stroke-width="4"/>'
    g += f'<rect x="0" y="1500" width="{W}" height="{H-1500}" fill="#2a1e3a"/>'
    for k in range(12):
        for j in range(5):
            if (k + j) % 2 == 0:
                g += f'<rect x="{k*90}" y="{1500+j*84}" width="90" height="84" fill="#3a2a4e"/>'
    return g


def feira_ciencias():
    g = f'<rect width="{W}" height="1300" fill="#e8dcc0"/>'
    g += f'<rect x="0" y="80" width="{W}" height="90" fill="#3a6aa8"/>'
    g += f'<text x="540" y="146" font-family="Poppins" font-weight="800" font-size="54" fill="#fff" text-anchor="middle">FEIRA DE CIÊNCIAS</text>'
    for k, (x, c) in enumerate(((60, "#e5383b"), (400, "#5ad07a"), (740, "#f29a3a"))):
        g += f'<rect x="{x}" y="420" width="280" height="420" fill="#f8f4ec" stroke="{_OL}" stroke-width="7"/>'
        g += f'<path d="M{x},420 L{x-40},460 L{x-40},800 L{x},840 Z M{x+280},420 L{x+320},460 L{x+320},800 L{x+280},840 Z" fill="#e8e0cc" stroke="{_OL}" stroke-width="6"/>'
        g += f'<rect x="{x+30}" y="450" width="220" height="60" fill="{c}"/>'
        for j in range(4):
            g += f'<rect x="{x+40}" y="{550+j*60}" width="{200-j*30}" height="18" fill="#c8c0b0"/>'
    g += f'<rect x="0" y="900" width="{W}" height="400" fill="#8a5a3a" stroke="{_OL}" stroke-width="8"/>'
    g += f'<rect x="0" y="1300" width="{W}" height="{H-1300}" fill="#b8a888"/>'
    for k in range(9):
        g += f'<path d="M{k*140},1300 L{k*140-200},{H}" stroke="#a89878" stroke-width="5"/>'
    return g


# ---------------- caçadores / formigas ----------------
def floresta_quimera(night=True, seed=4):
    g = sky("#0e1a1a" if night else "#5a8a7a", "#2a4a3a" if night else "#b8d8b0", 0, 1500)
    if night:
        g += f'<circle cx="820" cy="300" r="90" fill="#e8f0c8" opacity="0.9"/>'
    # palácio-formigueiro ao longe
    g += f'<path d="M300,1100 Q340,620 540,520 Q740,620 780,1100 Z" fill="#5a4a3a" stroke="{_OL}" stroke-width="8"/>'
    for k in range(7):
        g += f'<ellipse cx="{420+k*40}" cy="{700+(k%3)*110}" rx="18" ry="26" fill="#1a1410"/>'
    r = random.Random(seed)
    for k in range(9):
        x = r.randint(-40, 1100); h = r.randint(700, 1100)
        g += f'<rect x="{x-24}" y="{1500-h}" width="48" height="{h}" fill="#2a2a1e" stroke="{_OL}" stroke-width="6"/>'
        g += f'<circle cx="{x}" cy="{1500-h}" r="{r.randint(110,170)}" fill="{r.choice(("#1e3a2a","#2a4a2e","#14302a"))}" stroke="{_OL}" stroke-width="6"/>'
    g += f'<rect x="0" y="1480" width="{W}" height="{H-1480}" fill="#1e2a1a"/>'
    for k in range(30):
        x = r.randint(0, W); g += f'<path d="M{x},{1500+r.randint(0,300)} l-10,-40 l10,20 l10,-30 l6,40Z" fill="#2a4a2a"/>'
    return g


def palacio_formigas(seed=2):
    g = f'<rect width="{W}" height="{H}" fill="#3a2e2a"/>'
    for x in (90, 330, 750, 990):
        g += f'<path d="M{x-60},1500 L{x-40},300 Q{x},240 {x+40},300 L{x+60},1500 Z" fill="#6a5a4a" stroke="{_OL}" stroke-width="8"/>'
        for y in range(380, 1500, 160):
            g += f'<path d="M{x-44},{y} Q{x},{y+30} {x+44},{y}" fill="none" stroke="#4a3e34" stroke-width="7"/>'
    g += f'<path d="M380,1500 L380,520 Q540,360 700,520 L700,1500 Z" fill="#1a1410" stroke="{_OL}" stroke-width="8"/>'
    g += f'<path d="M420,1500 L420,560 Q540,430 660,560 L660,1500 Z" fill="#2a4a3a" opacity="0.6"/>'
    g += f'<rect x="0" y="1500" width="{W}" height="{H-1500}" fill="#4a3a30"/>'
    for k in range(8):
        g += f'<path d="M{k*150},1500 L{k*150-260},{H}" stroke="#3a2e26" stroke-width="6"/>'
    return g


def quarto_tabuleiro():
    g = f'<rect width="{W}" height="1300" fill="#5a4a3a"/>'
    for k in range(6):
        g += f'<rect x="{k*190}" y="0" width="14" height="1300" fill="#4a3a2e"/>'
    g += f'<rect x="0" y="1300" width="{W}" height="{H-1300}" fill="#c8b088"/>'
    # tabuleiro de grade (jogo original)
    g += f'<path d="M260,1380 L820,1380 L900,1620 L180,1620 Z" fill="#d8b060" stroke="{_OL}" stroke-width="8"/>'
    for k in range(1, 9):
        t = k / 9
        g += f'<path d="M{260+560*t},1380 L{180+720*t},1620" stroke="{_OL}" stroke-width="3"/>'
        g += f'<path d="M{260-80*t},{1380+240*t} L{820+80*t},{1380+240*t}" stroke="{_OL}" stroke-width="3"/>'
    r = random.Random(5)
    for k in range(12):
        x, y = r.randint(300, 780), r.randint(1400, 1590)
        g += f'<path d="M{x-14},{y+12} L{x},{y-14} L{x+14},{y+12} Z" fill="{r.choice(("#f8f4ec","#2a2a34"))}" stroke="{_OL}" stroke-width="3"/>'
    g += f'<rect x="380" y="260" width="320" height="460" fill="#2a3a4a" stroke="#8a6a3a" stroke-width="16"/>'
    g += f'<circle cx="540" cy="420" r="50" fill="#e8f0c8" opacity="0.8"/>'
    return g
