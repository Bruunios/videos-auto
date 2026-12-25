"""Cenários genéricos novos (24/12) para variar os vídeos + cartões de FORMATO (lista, ranking, linha do tempo,
versus, mapa de calor do tempo). Desenhos ORIGINAIS nossos, reutilizáveis em qualquer canal.

Cenários: praca, supermercado, metro, estadio, palco_show, montanha_neve, castelo, fundo_mar, escritorio,
quarto_gamer, festa, sala_aula_futuro, rua_chuva_neon, praia_noite, fazenda_dia, deserto_noite, laboratorio,
cozinha_retro, onibus_espacial, floresta_magica.
Cartões: lista_card, ranking_card, timeline_card, versus_card, antes_depois_card, mito_verdade_card, contador_card.
"""
import math, random
from bg27 import *
from bg21 import _earth

_OL = OL


def _T(x, y, t, fs=60, c="#f8f4ec", anchor="middle", w=700):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Poppins" font-weight="{w}" font-size="{fs}" fill="{c}" '
            f'stroke="{_OL}" stroke-width="{max(4, fs//10)}" paint-order="stroke">{t}</text>')


# ---------------- cenários ----------------
def praca(t="day"):
    night = t == "night"
    g = sky("#1a2244" if night else "#8ad0f0", "#3a3a6a" if night else "#e8f6fa", 0, 1250)
    g += (moon(840, 260) + stars(40, 900)) if night else (sun(860, 260, 80) + cloud(240, 300, 1.1) + cloud(700, 480, 0.8))
    g += buildings(1150, night=night, lit=0.6, seed=9)
    g += f'<rect x="0" y="1150" width="{W}" height="{H-1150}" fill="{"#2a4a2a" if night else "#6aa84a"}"/>'
    g += f'<path d="M380,{H} L470,1150 L610,1150 L700,{H} Z" fill="{"#6a6258" if night else "#e8d8b0"}" stroke="{_OL}" stroke-width="6"/>'
    for x, s in ((130, 1.2), (950, 1.3), (300, 0.8), (800, 0.85)):
        g += tree(x, 1240 if s > 1 else 1190, s)
    g += f'<rect x="120" y="1420" width="260" height="22" rx="8" fill="#a8743a" stroke="{_OL}" stroke-width="6"/>' \
         f'<rect x="120" y="1370" width="260" height="20" rx="8" fill="#a8743a" stroke="{_OL}" stroke-width="6"/>' \
         f'<path d="M140,1442 V1500 M360,1442 V1500" stroke="{_OL}" stroke-width="10"/>'
    g += f'<path d="M880,1500 V1120" stroke="{_OL}" stroke-width="16"/><circle cx="880" cy="1100" r="34" fill="{"#fff2b0" if night else "#e8e4d8"}" stroke="{_OL}" stroke-width="7"/>'
    if night:
        g += f'<circle cx="880" cy="1100" r="140" fill="#fff2b0" opacity="0.15"/>'
    return g


def supermercado():
    g = wall("#f0ece0", 1400) + floor("#d8d4cc", 1400)
    g += f'<rect x="0" y="120" width="{W}" height="90" fill="#e5383b"/>' + _T(540, 190, "MERCADO", 62)
    for k, y in enumerate((380, 640, 900, 1160)):
        g += f'<rect x="40" y="{y}" width="1000" height="26" fill="#8a8e98" stroke="{_OL}" stroke-width="6"/>'
        rnd = random.Random(k + 3)
        x = 60
        while x < 1000:
            w = rnd.randint(50, 90); h = rnd.randint(110, 200)
            col = rnd.choice(["#e5566b", "#f2c94c", "#5ad07a", "#6ad0ff", "#f29a3a", "#c88ae8", "#f8f4ec"])
            if rnd.random() < 0.5:
                g += f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="8" fill="{col}" stroke="{_OL}" stroke-width="5"/>' \
                     f'<rect x="{x+6}" y="{y-h*0.6}" width="{w-12}" height="{h*0.3:.0f}" fill="#fff" opacity="0.7"/>'
            else:
                g += f'<path d="M{x+w*0.3},{y-h} h{w*0.4} v20 q{w*0.3},10 {w*0.3},40 V{y} H{x} V{y-h+60} q0,-30 {w*0.3},-40 Z" fill="{col}" stroke="{_OL}" stroke-width="5"/>'
            x += w + 14
    g += f'<path d="M640,1560 h300 l-30,140 h-240 Z" fill="none" stroke="#5a5e68" stroke-width="12"/>' \
         f'<path d="M660,1600 h270 M680,1650 h230" stroke="#5a5e68" stroke-width="8"/><circle cx="700" cy="1740" r="22" fill="{_OL}"/><circle cx="890" cy="1740" r="22" fill="{_OL}"/>'
    return g


def metro(moving=True):
    g = f'<rect width="{W}" height="{H}" fill="#cfd6dc"/>'
    for x in (90, 560):
        g += f'<rect x="{x}" y="300" width="430" height="420" rx="40" fill="#1a2440" stroke="{_OL}" stroke-width="12"/>'
        if moving:
            for k in range(5):
                g += f'<path d="M{x+30},{360+k*70} h{rnd_len(k)}" stroke="#6ad0ff" stroke-width="8" opacity="0.5" stroke-linecap="round"/>'
    g += f'<rect x="0" y="760" width="{W}" height="40" fill="#e5383b"/>'
    g += f'<path d="M0,250 H{W}" stroke="#8a929a" stroke-width="16"/>'
    for x in range(120, W, 220):
        g += f'<path d="M{x},250 V330" stroke="#8a929a" stroke-width="8"/><path d="M{x-24},330 a24,24 0 1,0 48,0" fill="none" stroke="#f2c94c" stroke-width="10"/>'
    g += f'<rect x="0" y="1280" width="{W}" height="120" fill="#3a6ab8" stroke="{_OL}" stroke-width="8"/>'
    g += floor("#9aa0a8", 1400)
    g += f'<path d="M540,820 V1280" stroke="#d8dce0" stroke-width="20"/>'
    return g


def rnd_len(k):
    return [300, 220, 360, 180, 280][k % 5]


def estadio(night=True):
    g = sky("#0e1430" if night else "#6ab0e8", "#2a3460" if night else "#d8ecf8", 0, 900)
    for x in (120, 960):
        g += f'<path d="M{x},120 V700" stroke="#5a5e68" stroke-width="14"/><rect x="{x-80}" y="80" width="160" height="70" rx="10" fill="#f8f4ec" stroke="{_OL}" stroke-width="6"/>'
        if night:
            g += f'<path d="M{x-80},150 L{x-300},900 L{x+300},900 L{x+80},150 Z" fill="#fff6c8" opacity="0.08"/>'
    rnd = random.Random(4)
    g += f'<path d="M0,620 Q540,520 1080,620 V1000 H0 Z" fill="#3a3a5a"/>'
    for _ in range(260):
        x, y = rnd.randint(0, W), rnd.randint(600, 980)
        g += f'<circle cx="{x}" cy="{y}" r="9" fill="{rnd.choice(["#e5566b", "#f2c94c", "#f8f4ec", "#5ad07a", "#6ad0ff"])}"/>'
    g += f'<rect x="0" y="1000" width="{W}" height="{H-1000}" fill="#3a9a4a"/>'
    for k in range(6):
        g += f'<rect x="0" y="{1000+k*160}" width="{W}" height="80" fill="#44a854"/>'
    g += f'<path d="M0,1300 H{W}" stroke="#f8f4ec" stroke-width="10"/><ellipse cx="540" cy="1300" rx="220" ry="80" fill="none" stroke="#f8f4ec" stroke-width="10"/>'
    return g


def palco_show(cor="#9a4ad8"):
    g = f'<rect width="{W}" height="{H}" fill="#0a0814"/>'
    for k, (x, c) in enumerate(((180, cor), (540, "#f2c94c"), (900, "#6ad0ff"))):
        g += f'<path d="M{x},0 L{x-260},1300 L{x+260},1300 Z" fill="{c}" opacity="0.16"/><circle cx="{x}" cy="40" r="40" fill="{c}"/>'
    g += f'<rect x="0" y="1200" width="{W}" height="160" fill="#2a2234" stroke="{_OL}" stroke-width="10"/>'
    for x in (140, 940):
        g += f'<rect x="{x-90}" y="900" width="180" height="300" rx="14" fill="#1e1a24" stroke="{_OL}" stroke-width="8"/><circle cx="{x}" cy="980" r="50" fill="#3a3444" stroke="{_OL}" stroke-width="6"/><circle cx="{x}" cy="1110" r="60" fill="#3a3444" stroke="{_OL}" stroke-width="6"/>'
    rnd = random.Random(8)
    for _ in range(40):
        x = rnd.randint(-20, W + 20); y = rnd.randint(1450, 1900)
        g += f'<circle cx="{x}" cy="{y}" r="{rnd.randint(40, 60)}" fill="#14101e"/>'
        if rnd.random() < 0.3:
            g += f'<path d="M{x},{y-40} l-10,-90" stroke="#14101e" stroke-width="22" stroke-linecap="round"/>'
    return g


def montanha_neve():
    g = sky("#6ab0e8", "#e8f4fa", 0, 1300) + sun(220, 240, 70) + cloud(800, 320, 1.0)
    g += f'<path d="M-100,1300 L300,500 L520,900 L760,380 L1180,1300 Z" fill="#7a8aa8" stroke="{_OL}" stroke-width="10" stroke-linejoin="round"/>'
    g += f'<path d="M300,500 L230,640 L290,610 L330,660 L370,580 Z M760,380 L680,540 L740,510 L790,570 L840,500 Z" fill="#f8f8fc" stroke="{_OL}" stroke-width="6" stroke-linejoin="round"/>'
    g += f'<rect x="0" y="1300" width="{W}" height="{H-1300}" fill="#f4f6fa"/>'
    g += f'<path d="M0,1300 Q300,1240 600,1300 T1080,1290" fill="none" stroke="#c8d4e4" stroke-width="10"/>'
    for x in (120, 960, 860):
        g += f'<path d="M{x},1360 l-60,120 h120 Z M{x},1280 l-50,110 h100 Z" fill="#3a6a4a" stroke="{_OL}" stroke-width="5"/>' \
             f'<path d="M{x},1280 l-20,44 h40 Z" fill="#fff"/>'
    return g


def castelo(night=False):
    g = sky("#1a1440" if night else "#8ac8f0", "#5a3a7a" if night else "#f0e8f8", 0, 1300)
    g += (moon(860, 240) + stars(50, 800)) if night else cloud(260, 320, 1.2)
    base = "#8a7a9a" if night else "#c8bcd8"
    g += f'<rect x="200" y="620" width="680" height="700" fill="{base}" stroke="{_OL}" stroke-width="10"/>'
    for x in (140, 820):
        g += f'<rect x="{x}" y="440" width="120" height="880" fill="{base}" stroke="{_OL}" stroke-width="10"/>' \
             f'<path d="M{x-20},440 L{x+60},260 L{x+140},440 Z" fill="#b8323a" stroke="{_OL}" stroke-width="8" stroke-linejoin="round"/>'
    for x in range(220, 880, 70):
        g += f'<rect x="{x}" y="580" width="40" height="40" fill="{base}" stroke="{_OL}" stroke-width="6"/>'
    g += f'<path d="M440,1320 V1060 Q540,960 640,1060 V1320 Z" fill="#3a2a2a" stroke="{_OL}" stroke-width="8"/>'
    for x, y in ((300, 760), (720, 760), (540, 760), (180, 620), (860, 620)):
        g += f'<path d="M{x-24},{y+70} V{y+20} Q{x},{y-10} {x+24},{y+20} V{y+70} Z" fill="{"#f2c94c" if night else "#3a4a6a"}" stroke="{_OL}" stroke-width="5"/>'
    g += f'<rect x="0" y="1320" width="{W}" height="{H-1320}" fill="{"#2a3a2a" if night else "#6aa84a"}"/>'
    return g


def fundo_mar():
    g = sky("#1a6a9a", "#08243a", 0, H)
    for k in range(6):
        g += f'<path d="M{100+k*170},0 L{40+k*170},900" stroke="#bfe8ff" stroke-width="40" opacity="0.06"/>'
    g += f'<path d="M0,1500 Q200,1420 420,1480 T820,1460 T1080,1480 V{H} H0 Z" fill="#d8c08a"/>'
    rnd = random.Random(5)
    for x in (120, 300, 860, 980):
        h = rnd.randint(250, 420)
        g += f'<path d="M{x},1500 q-30,-{h/2} 0,-{h} q30,{h/2} 0,{h}" fill="none" stroke="#3a9a5a" stroke-width="18" stroke-linecap="round"/>'
    for x, c in ((560, "#e5566b"), (720, "#f29a3a"), (430, "#c88ae8")):
        g += f'<path d="M{x},1500 v-90 m0,30 l-50,-60 m50,40 l50,-70" stroke="{c}" stroke-width="22" stroke-linecap="round" fill="none"/>'
    for _ in range(14):
        g += f'<circle cx="{rnd.randint(0, W)}" cy="{rnd.randint(200, 1400)}" r="{rnd.randint(6, 16)}" fill="none" stroke="#bfe8ff" stroke-width="4" opacity="0.6"/>'
    return g


def escritorio():
    g = wall("#e8e4dc", 1400) + floor("#8a8e98", 1400)
    g += window(780, 520, 380, 420) + window(300, 520, 380, 420)
    for x in (110, 610):
        g += f'<rect x="{x}" y="1120" width="360" height="30" fill="#c8a06a" stroke="{_OL}" stroke-width="6"/>' \
             f'<path d="M{x+20},1150 V1400 M{x+340},1150 V1400" stroke="{_OL}" stroke-width="10"/>' \
             f'<rect x="{x+90}" y="950" width="180" height="130" rx="10" fill="#1a1e2e" stroke="{_OL}" stroke-width="7"/>' \
             f'<rect x="{x+104}" y="964" width="152" height="100" fill="#3a7ac8"/><path d="M{x+180},1080 V1120" stroke="{_OL}" stroke-width="10"/>'
    g += plant(980, 1400, 1.0) + clock(540, 300, 80, 9, 0)
    return g


def quarto_gamer():
    g = f'<rect width="{W}" height="{H}" fill="#1a1430"/>'
    g += f'<path d="M0,300 H{W}" stroke="#9a4ad8" stroke-width="10" opacity="0.8"/><path d="M0,1350 H{W}" stroke="#2ec8c8" stroke-width="10" opacity="0.8"/>'
    for x, c in ((180, "#9a4ad8"), (900, "#2ec8c8")):
        g += f'<rect x="{x-70}" y="380" width="140" height="200" rx="10" fill="#2a2244" stroke="{c}" stroke-width="6"/>'
    g += f'<rect x="200" y="820" width="680" height="380" rx="20" fill="#05060f" stroke="{_OL}" stroke-width="12"/>'
    g += f'<rect x="224" y="844" width="632" height="332" fill="#2a4a8a"/><path d="M260,1100 l80,-90 60,50 100,-120 80,80 100,-60" fill="none" stroke="#5aff9a" stroke-width="10"/>'
    g += f'<rect x="120" y="1240" width="840" height="40" fill="#3a3046" stroke="{_OL}" stroke-width="7"/>'
    g += f'<rect x="420" y="1250" width="240" height="24" rx="8" fill="#e5566b"/>'
    g += floor("#241e34", 1400)
    return g


def festa():
    g = f'<rect width="{W}" height="{H}" fill="#2a1a3a"/>'
    rnd = random.Random(12)
    for k in range(3):
        y = 220 + k * 90
        g += f'<path d="M0,{y} Q540,{y+120} 1080,{y}" fill="none" stroke="#f8f4ec" stroke-width="4"/>'
        for i in range(12):
            x = 40 + i * 90; yy = y + 120 * 4 * (x / W) * (1 - x / W) * 0.5 + 10
            g += f'<path d="M{x-24},{yy} h48 l-24,50 Z" fill="{["#e5566b", "#f2c94c", "#5ad07a", "#6ad0ff"][i % 4]}" stroke="{_OL}" stroke-width="3"/>'
    for x, c in ((160, "#e5566b"), (920, "#6ad0ff"), (280, "#f2c94c")):
        g += f'<ellipse cx="{x}" cy="{720 + rnd.randint(-60, 60)}" rx="60" ry="74" fill="{c}" stroke="{_OL}" stroke-width="6"/><path d="M{x},800 q-14,80 10,160" fill="none" stroke="#f8f4ec" stroke-width="3"/>'
    g += f'<rect x="300" y="1150" width="480" height="40" fill="#f8f4ec" stroke="{_OL}" stroke-width="6"/>' \
         f'<rect x="440" y="1040" width="200" height="110" rx="12" fill="#f0a8c8" stroke="{_OL}" stroke-width="6"/>' \
         f'<path d="M540,1040 V990" stroke="#f2c94c" stroke-width="8"/><path d="M540,990 q-10,-20 0,-36 q10,16 0,36" fill="#f29a3a"/>'
    g += floor("#3a2a4a", 1400)
    return g


def sala_aula_futuro():
    g = wall("#dfe8f0", 1400) + floor("#b8c4d0", 1400)
    g += f'<rect x="140" y="320" width="800" height="460" rx="24" fill="#0a1a30" stroke="{_OL}" stroke-width="12"/>'
    g += f'<circle cx="540" cy="550" r="150" fill="none" stroke="#6ad0ff" stroke-width="8"/><ellipse cx="540" cy="550" rx="150" ry="50" fill="none" stroke="#6ad0ff" stroke-width="5"/>'
    for x in (160, 560):
        g += f'<rect x="{x}" y="1180" width="360" height="26" rx="10" fill="#f8f4ec" stroke="{_OL}" stroke-width="6"/><path d="M{x+180},1206 V1400" stroke="{_OL}" stroke-width="12"/>'
    return g


def rua_chuva_neon():
    g = sky("#0a0a1a", "#2a1440", 0, 1300)
    g += buildings(1300, night=True, lit=0.75, seed=21)
    for x, y, t, c in ((240, 560, "LOJA", "#ff7ac8"), (800, 640, "24H", "#6ad0ff"), (520, 440, "CAFÉ", "#f2c94c")):
        g += f'<rect x="{x-110}" y="{y-60}" width="220" height="100" rx="14" fill="#14101e" stroke="{c}" stroke-width="8"/>' + _T(x, y + 14, t, 60, c)
    g += f'<rect x="0" y="1300" width="{W}" height="{H-1300}" fill="#1a1828"/>'
    for x, c in ((240, "#ff7ac8"), (800, "#6ad0ff"), (520, "#f2c94c")):
        g += f'<rect x="{x-90}" y="1320" width="180" height="360" fill="{c}" opacity="0.12"/>'
    return g


def praia_noite():
    g = sky("#0e1430", "#3a2a5a", 0, 1150) + moon(800, 300, 70) + stars(60, 1000)
    g += f'<rect x="0" y="1150" width="{W}" height="350" fill="#1a3a6a"/>'
    g += f'<path d="M760,1150 L700,1500 L900,1500 L840,1150 Z" fill="#f8f4ec" opacity="0.18"/>'
    g += f'<path d="M0,1500 Q300,1460 540,1500 T1080,1490 V{H} H0 Z" fill="#c8b48a"/>'
    g += palm(150, 1560, 1.1)
    return g


def fazenda_dia():
    g = sky("#8ad0f0", "#f0f8e8", 0, 1150) + sun(200, 260, 80) + cloud(760, 340, 1.0)
    g += f'<path d="M0,1100 Q270,1000 540,1080 T1080,1060 V1250 H0 Z" fill="#7ab84a"/>'
    g += f'<rect x="620" y="760" width="320" height="340" fill="#c8443a" stroke="{_OL}" stroke-width="10"/>' \
         f'<path d="M600,770 L780,600 L960,770 Z" fill="#8a2a24" stroke="{_OL}" stroke-width="10" stroke-linejoin="round"/>' \
         f'<rect x="720" y="920" width="120" height="180" fill="#f8f4ec" stroke="{_OL}" stroke-width="8"/><path d="M720,920 L840,1100 M840,920 L720,1100" stroke="#c8443a" stroke-width="10"/>'
    g += f'<rect x="0" y="1250" width="{W}" height="{H-1250}" fill="#6aa83a"/>' + fence(1300)
    return g


def deserto_noite():
    g = sky("#0a0a24", "#3a2a5a", 0, 1250) + moon(260, 300, 60) + stars(90, 1100)
    g += f'<path d="M0,1200 Q300,1080 600,1180 T1080,1150 V{H} H0 Z" fill="#6a4a5a"/>'
    g += f'<path d="M0,1400 Q400,1300 800,1400 T1300,1380 V{H} H0 Z" fill="#8a5a5a"/>'
    for x in (820, 180):
        g += f'<path d="M{x},1420 V1200 M{x},1300 h-50 v-60 M{x},1270 h50 v-70" fill="none" stroke="{_OL}" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/>' \
             f'<path d="M{x},1420 V1200 M{x},1300 h-50 v-60 M{x},1270 h50 v-70" fill="none" stroke="#3a6a4a" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>'
    return g


def laboratorio():
    g = wall("#e8f0f0", 1400) + floor("#b8c8c8", 1400)
    g += f'<rect x="60" y="1100" width="960" height="40" fill="#f8f4ec" stroke="{_OL}" stroke-width="7"/><rect x="60" y="1140" width="960" height="260" fill="#c8d4d4" stroke="{_OL}" stroke-width="7"/>'
    for x, c, h in ((200, "#5ad07a", 160), (330, "#e5566b", 120), (760, "#6ad0ff", 180), (880, "#f2c94c", 110)):
        g += f'<path d="M{x-24},{1100-h} h48 v{h*0.4} l40,{h*0.6-10} q4,10 -10,10 h-108 q-14,0 -10,-10 l40,-{h*0.6-10} Z" fill="#f8fcff" stroke="{_OL}" stroke-width="6" opacity="0.95"/>' \
             f'<path d="M{x-56},{1090} l26,-{h*0.35} h60 l26,{h*0.35} Z" fill="{c}" opacity="0.85"/>'
    g += f'<rect x="420" y="300" width="300" height="400" rx="14" fill="#1a2440" stroke="{_OL}" stroke-width="10"/>' \
         f'<path d="M450,520 q40,-80 80,0 t80,0 t70,0" fill="none" stroke="#5aff9a" stroke-width="8"/>'
    return g


def cozinha_retro():
    g = wall("#f8e8c8", 1400) + floor("#e8e4dc", 1400)
    for k in range(9):
        for j in range(4):
            if (k + j) % 2 == 0:
                g += f'<rect x="{k*120}" y="{1400+j*130}" width="120" height="130" fill="#2a2a34"/>'
    g += f'<rect x="60" y="1060" width="960" height="340" fill="#6ad0c8" stroke="{_OL}" stroke-width="8"/><rect x="60" y="1040" width="960" height="30" fill="#f8f4ec" stroke="{_OL}" stroke-width="6"/>'
    for x in (100, 420, 740):
        g += f'<rect x="{x}" y="1100" width="260" height="260" rx="10" fill="#5ac0b8" stroke="{_OL}" stroke-width="6"/><circle cx="{x+230}" cy="1230" r="10" fill="{_OL}"/>'
    g += f'<rect x="680" y="360" width="300" height="520" rx="40" fill="#e5566b" stroke="{_OL}" stroke-width="10"/><path d="M700,560 H960" stroke="{_OL}" stroke-width="8"/>'
    g += window(300, 560, 320, 340)
    return g


def onibus_espacial():
    g = f'<rect width="{W}" height="{H}" fill="#2a3040"/>'
    g += f'<path d="M140,200 H940 Q1000,200 1000,260 V1560 Q1000,1620 940,1620 H140 Q80,1620 80,1560 V260 Q80,200 140,200 Z" fill="#d8dce4" stroke="{_OL}" stroke-width="12"/>'
    for y in (360, 760, 1160):
        g += f'<circle cx="200" cy="{y}" r="90" fill="#05060f" stroke="{_OL}" stroke-width="10"/><circle cx="880" cy="{y}" r="90" fill="#05060f" stroke="{_OL}" stroke-width="10"/>'
        for x in (180, 210, 860, 900):
            g += f'<circle cx="{x}" cy="{y + (x % 37) - 18}" r="4" fill="#fff"/>'
    g += f'<rect x="360" y="260" width="360" height="1300" fill="#c8ccd4"/>'
    return g


def floresta_magica():
    g = sky("#1a1440", "#2a4a5a", 0, H)
    rnd = random.Random(6)
    for k in range(9):
        x = rnd.randint(0, W); s = rnd.uniform(1.0, 1.8)
        g += f'<path d="M{x-40*s},1500 V{700-k*20} M{x+40*s},1500 V{700-k*20}" stroke="#14202a" stroke-width="{60*s:.0f}"/>'
        g += f'<ellipse cx="{x}" cy="{620-k*20}" rx="{180*s:.0f}" ry="{150*s:.0f}" fill="#1e3a3a" opacity="0.9"/>'
    for _ in range(26):
        x, y = rnd.randint(0, W), rnd.randint(400, 1500)
        g += f'<circle cx="{x}" cy="{y}" r="{rnd.randint(4, 9)}" fill="#c8ff8a"/><circle cx="{x}" cy="{y}" r="22" fill="#c8ff8a" opacity="0.15"/>'
    g += f'<rect x="0" y="1500" width="{W}" height="{H-1500}" fill="#1a2a24"/>'
    for x, c in ((260, "#e5566b"), (760, "#9a4ad8")):
        g += f'<path d="M{x},1540 V1460" stroke="#e8e4dc" stroke-width="22"/><path d="M{x-70},1470 Q{x},1360 {x+70},1470 Z" fill="{c}" stroke="{_OL}" stroke-width="6"/>' \
             f'<circle cx="{x-24}" cy="{1440}" r="10" fill="#fff"/><circle cx="{x+20}" cy="{1420}" r="8" fill="#fff"/>'
    return g


# ---------------- cartões de FORMATO (variam a estrutura do vídeo) ----------------
def lista_card(titulo, itens, ativo=0, cor="#f2c94c", bgc="#141826"):
    """lista numerada ('3 coisas que...'): itens até 'ativo' acesos, o resto apagado"""
    g = f'<rect width="{W}" height="{H}" fill="{bgc}"/>' + _T(540, 360, titulo, 80, cor)
    for k, it in enumerate(itens):
        y = 560 + k * 230
        on = k <= ativo
        g += f'<rect x="90" y="{y}" width="900" height="180" rx="30" fill="{"#f8f4ec" if on else "#2a3046"}" stroke="{_OL}" stroke-width="10"/>'
        g += f'<circle cx="190" cy="{y+90}" r="62" fill="{cor if on else "#3a4060"}" stroke="{_OL}" stroke-width="8"/>' + _T(190, y + 116, str(k + 1), 80)
        g += _T(290, y + 112, it if on else "???", 64, "#1a1a24" if on else "#6a7090", "start")
    return g


def ranking_card(titulo, itens, revelado=0, cor="#f2c94c"):
    """top N em contagem regressiva: itens de baixo para cima; revelado = quantos já apareceram"""
    n = len(itens)
    g = f'<rect width="{W}" height="{H}" fill="#1a0e24"/>' + _T(540, 330, titulo, 84, cor)
    for k in range(n):
        pos = n - k
        y = 480 + k * 210
        on = k < revelado
        g += f'<rect x="80" y="{y}" width="920" height="170" rx="24" fill="{"#2a1a3a" if not on else "#f8f4ec"}" stroke="{cor if pos == 1 else _OL}" stroke-width="10"/>'
        g += _T(180, y + 118, f"#{pos}", 90, cor if pos == 1 else "#f8f4ec")
        g += _T(300, y + 108, itens[k] if on else "???", 62, "#1a1a24" if on else "#5a4a6a", "start")
    return g


def timeline_card(marcos, ativo=0, cor="#6ad0ff"):
    """linha do tempo vertical: [(ano, texto), ...]"""
    g = f'<rect width="{W}" height="{H}" fill="#101828"/>'
    y0, y1 = 360, 1360
    X = 330
    g += f'<path d="M{X},{y0} V{y1}" stroke="#3a4a6a" stroke-width="16" stroke-linecap="round"/>'
    n = len(marcos)
    for k, (ano, txt) in enumerate(marcos):
        y = y0 + (y1 - y0) * k / max(1, n - 1)
        on = k <= ativo
        if on and k > 0:
            yp = y0 + (y1 - y0) * (k - 1) / max(1, n - 1)
            g += f'<path d="M{X},{yp} V{y}" stroke="{cor}" stroke-width="16"/>'
        g += f'<circle cx="{X}" cy="{y}" r="{46 if k == ativo else 34}" fill="{cor if on else "#2a3450"}" stroke="{_OL}" stroke-width="8"/>'
        g += _T(X - 70, y + 20, ano, 54, cor if on else "#4a5878", "end")
        g += _T(X + 80, y + 20, txt if on else "", 58, "#f8f4ec", "start")
    return g


def versus_card(esq, dir_, c1="#e5566b", c2="#6ad0ff", sub1="", sub2=""):
    g = f'<rect width="{W}" height="{H}" fill="{c1}"/><path d="M640,0 H{W} V{H} H440 Z" fill="{c2}"/>'
    g += f'<path d="M640,0 L440,{H}" stroke="{_OL}" stroke-width="16"/>'
    g += f'<circle cx="540" cy="960" r="120" fill="#f2c94c" stroke="{_OL}" stroke-width="12"/>' + _T(540, 1000, "VS", 110, "#1a1a24")
    g += _T(280, 420, esq, 84) + _T(800, 1300, dir_, 84)
    if sub1:
        g += _T(280, 510, sub1, 48)
    if sub2:
        g += _T(800, 1390, sub2, 48)
    return g


def antes_depois_card(antes="ANTES", depois="DEPOIS", c1="#8a8e98", c2="#5ad07a"):
    g = f'<rect width="{W}" height="960" fill="{c1}"/><rect y="960" width="{W}" height="960" fill="{c2}"/>'
    g += f'<path d="M0,960 H{W}" stroke="{_OL}" stroke-width="14"/>'
    g += f'<rect x="60" y="80" width="360" height="110" rx="20" fill="#1a1a24"/>' + _T(240, 158, antes, 64)
    g += f'<rect x="60" y="1040" width="360" height="110" rx="20" fill="#1a1a24"/>' + _T(240, 1118, depois, 64)
    return g


def mito_verdade_card(frase, verdade=True):
    c = "#5ad07a" if verdade else "#e5383b"
    g = f'<rect width="{W}" height="{H}" fill="#141826"/>'
    g += f'<rect x="80" y="520" width="920" height="420" rx="40" fill="#f8f4ec" stroke="{_OL}" stroke-width="12"/>'
    words, lines, cur = frase.split(), [], ""
    for w in words:
        if len(cur + " " + w) > 20:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    for k, ln in enumerate(lines[:4]):
        g += _T(540, 640 + k * 84, ln, 66, "#1a1a24")
    g += stamp("VERDADE" if verdade else "MITO", c, 540, 1180, 150, -10)
    return g


def contador_card(valor, unidade="", cor="#f2c94c", bgc="#141826", sub=""):
    g = f'<rect width="{W}" height="{H}" fill="{bgc}"/>'
    g += f'<circle cx="540" cy="900" r="360" fill="none" stroke="#2a3046" stroke-width="40"/>'
    g += f'<path d="M540,540 A360,360 0 1,1 180,900" fill="none" stroke="{cor}" stroke-width="40" stroke-linecap="round"/>'
    g += _T(540, 960, valor, 220, cor) + _T(540, 1080, unidade, 80)
    if sub:
        g += _T(540, 1400, sub, 64)
    return g


# desenhos novos (25/12/2026): substituem as versões acima, mesma assinatura
from bg33 import praca, fundo_mar, montanha_neve, cozinha_retro
