"""Cenários e objetos novos (01/01/2027, tarde) — desenhos ORIGINAIS, em camadas (Cen).
Filme em Minutos (menina que adota um bichinho do espaço — versão NOSSA, "descubra qual é"): ilha tropical com vulcão e
coqueiros (dia/pôr do sol), laboratório na nave espacial, abrigo de animais com gaiolas, mar fundo. Objetos: bichinho
azul NOSSO (bola de pelo azul-céu com barriga creme, UMA antena com bolinha amarela, orelhas redondas pequenas, rabinho),
nave pequena caindo com fogo, cientista do espaço NOSSO (grandalhão laranja, óculos de solda), agente de um olho só NOSSO
(magrelo lilás de um olho só), onda.
ImaginaSó (gafanhotos no Sul): lavoura de trigo (céu limpo / céu escurecido pela nuvem / lavoura comida), mapa da rota
(Paraguai → Argentina → Rio Grande do Sul), para-brisa coberto. Objetos: gafanhoto NOSSO, nuvem de gafanhotos animada,
avião agrícola.
Studio Anime Flash (o baixinho que quer voar no vôlei — versão NOSSA): ginásio com quadra e rede (dia/jogo), quadra
vazia do colégio antigo, sala com TV. Objetos: bola de vôlei NOSSA (amarela e azul), TV com jogo, placar."""
import math, random
import bg46 as _b46
globals().update({k: v for k, v in vars(_b46).items() if not k.startswith('__')})
from bichos import OL, P_, E_, G_, forma, esc
from bg33 import Cen, _gr, R_, nuvem, solz, lua, estrelas, arvore, moita, capim, predio

W, H = 1080, 1920
sin, cos, pi = math.sin, math.cos, math.pi


# ================================ FILMES ================================
def _coqueiro(x, y, s=1.0, rot=0):
    o = P_("M0,0 C20,-140 -10,-300 40,-460", w=34, c="#8a5a36") + P_("M0,0 C20,-140 -10,-300 40,-460", w=22, c="#b07a4a")
    o += "".join(P_(f"M0,{-k} h26", w=4, c="#6a4226") for k in range(40, 440, 50))
    for a in (-160, -120, -60, -20, 20, 80):
        r = a * pi / 180
        o += forma(f"M40,-460 Q{40+180*cos(r):.0f},{-520+120*sin(r):.0f} {40+260*cos(r):.0f},{-440+200*sin(r)+80:.0f} Q{40+150*cos(r):.0f},{-470+100*sin(r):.0f} 40,-460 Z", "#3aa04a", "", 6)
    o += E_(30, -440, 22, 22, "#7a4a22", 5) + E_(60, -430, 20, 20, "#6a3a1a", 5)
    return G_(o, x, y, s, rot)


def ilha_tropical(t="day"):
    """ilha tropical NOSSA: mar turquesa, vulcão verde ao fundo, coqueiros, areia clara, casinha de madeira."""
    d = t == "dusk"
    a = _gr("#ff9a5a", "#ffe0a0", -100, 1100) + solz(760, 820, 90, "#ffd27a") if d else _gr("#3ab0f0", "#c8f0ff", -100, 1100) + solz(820, 260, 70)
    a += nuvem(220, 300, 1.1, "#fff" if not d else "#ffd8c0") + nuvem(700, 420, .8, "#fff" if not d else "#ffd8c0")
    vu = forma("M-100,1000 L260,560 C300,520 380,520 420,560 L760,1000 Z", "#3a8a5a" if not d else "#5a6a4a", '<path d="M260,560 C300,600 380,600 420,560" stroke="#2a5a3a" stroke-width="8" fill="none"/>', 7)
    vu += forma("M560,1000 L820,700 L1180,1000 Z", "#4aa06a" if not d else "#6a7a5a", "", 7)
    mar = R_(-320, 960, 1720, 320, "#1ec8d0" if not d else "#e08a6a", 0, 0) + "".join(P_(f"M{x},{1000+(x*7)%200} q30,-14 60,0", w=5, c="#e8ffff") for x in range(-260, 1300, 120))
    ar = forma("M-320,1240 C0,1180 500,1200 1400,1230 V2020 H-320 Z", "#f4e0a8", "".join(E_(x, y, 10, 5, "#d8c080", 0) for x, y in ((100, 1500), (400, 1600), (800, 1450), (900, 1700), (250, 1750))), 0)
    casa = R_(760, 1040, 240, 180, "#c8844a", 8, 7) + forma("M730,1050 L880,960 L1030,1050 Z", "#8a5a2a", "", 7) + R_(840, 1120, 60, 100, "#5a3a22", 6, 6) + R_(780, 1080, 44, 40, "#ffd27a", 4, 5)
    co = _coqueiro(80, 1300, 1.0, -6) + _coqueiro(1010, 1320, .9, 8)
    return Cen([(a, .05, None), (vu, .25, None), (mar + casa, .55, None), (ar, 1, None)], co)


def lab_nave():
    """laboratório NOSSO dentro da nave espacial: janela redonda com estrelas, tubos de vidro verdes, painel de luzes."""
    a = _gr("#1a1e3a", "#3a2a5a", -100, 2000)
    jan = E_(540, 520, 300, 300, "#0a0e24", 14, c="#8a8aa8") + estrelas(30, 5, 700) + E_(700, 460, 60, 60, "#ff8a5a", 6)
    tub = ""
    for x, c in ((110, "#5ad07a"), (970, "#6ad0ff")):
        tub += R_(x - 80, 700, 160, 560, c, 70, 8, .55) + R_(x - 100, 660, 200, 50, "#8a8aa8", 10, 7) + R_(x - 100, 1250, 200, 60, "#8a8aa8", 10, 7)
        tub += "".join(E_(x + dx, y, 12, 12, "#fff", 0, e='opacity=".6"') for dx, y in ((-20, 900), (30, 1050), (0, 1150)))
    pn = R_(240, 1100, 600, 180, "#4a4a6a", 18, 8) + "".join(E_(300 + k * 70, 1160 + (k % 2) * 50, 18, 18, ("#ff5a5a", "#5aff8a", "#ffd23a")[k % 3], 5) for k in range(8))
    ch = R_(-320, 1300, 1720, 800, "#2a2a44", 0, 0) + "".join(P_(f"M{x},1300 L{x*1.6-300:.0f},2000", w=5, c="#4a4a6a") for x in range(-200, 1400, 160))
    return Cen([(a + jan, .1, None), (tub, .6, None), (pn + ch, 1, None)], "")


def abrigo_animais():
    """abrigo de animais NOSSO: parede azul-clara, gaiolas com plaquinhas, osso pintado, chão de ladrilho."""
    a = _gr("#a8d8f0", "#e8f4f8", -100, 1300) + R_(300, 300, 480, 120, "#f2c94c", 20, 8) + "".join(E_(380 + k * 110, 360, 26, 18, "#8a5a36", 0) for k in range(4))
    ga = ""
    for k, x in enumerate((-60, 280, 620, 960)):
        ga += R_(x - 130, 650, 260, 300, "#d8dce6", 12, 8) + "".join(P_(f"M{x-130+j},650 V950", w=6, c="#8a8aa0") for j in range(30, 260, 40))
        ga += R_(x - 80, 960, 160, 40, ("#ff7ab0", "#5ad07a", "#ffd23a", "#6ad0ff")[k], 6, 5)
    ch = R_(-320, 1240, 1720, 800, "#e8e0d0", 0, 0) + "".join(P_(f"M-320,{y} H1400", w=4, c="#c8bca8") for y in range(1300, 2000, 120))
    return Cen([(a, .1, None), (ga, .6, None), (ch, 1, None)], "")


def mar_fundo():
    """mar NOSSO por baixo da água: luz de cima, bolhas, algas."""
    a = _gr("#2aa8d8", "#0a3a6a", -100, 2000) + "".join(forma(f"M{x},-100 L{x+120},-100 L{x+260},1500 L{x+200},1500 Z", "#fff", "", 0).replace('fill="#fff"', 'fill="#fff" opacity=".08"') for x in (0, 380, 760))
    al = "".join(P_(f"M{x},2000 C{x+40},1700 {x-40},1500 {x+20},{1300 + (x % 3) * 60}", w=22, c="#2a8a5a") for x in (-40, 120, 880, 1040))
    bo = "".join(E_(x, y, r, r, "none", 4, c="#bfe8ff") for x, y, r in ((200, 900, 20), (240, 700, 12), (820, 1100, 24), (760, 800, 14), (520, 500, 10)))
    return Cen([(a, .1, None), (al, .7, None)], bo)


def bichinho_azul(x, y, s=1.0, t=0.0, expr="feliz", corre=False, flip=False, molhado=False):
    """bichinho do espaço NOSSO: bola de pelo azul-céu, barriga creme, 1 antena com bolinha amarela, orelhas redondas
    pequenas, olhos grandes pretos com brilho, dentinhos, rabinho. (pés em y=0)"""
    bb = abs(sin(t * (14 if corre else 5))) * (30 if corre else 8)
    pe = 20 * sin(t * 14) if corre else 0
    c, c2 = "#4ab0ff", "#2a80d8"
    o = P_(f"M90,-90 q70,-10 60,-70", w=20, c=c2)  # rabinho
    o += E_(-50 + pe, -14, 44, 22, c2, 7) + E_(50 - pe, -14, 44, 22, c2, 7)
    o += E_(0, -150, 150, 140, c, 8) + E_(0, -120, 90, 80, "#fff2d8", 0)
    o += E_(-120, -250, 40, 40, c, 7) + E_(-120, -250, 20, 20, "#ff9ac8", 0) + E_(120, -250, 40, 40, c, 7) + E_(120, -250, 20, 20, "#ff9ac8", 0)
    o += P_(f"M0,-286 C10,-340 {-20+10*sin(t*6):.0f},-370 {10*sin(t*6):.0f},-400", w=8) + E_(10 * sin(t * 6), -410, 22, 22, "#ffd23a", 6)
    pis = 1 if (t * 1.3) % 3 > .12 else .15
    for ex in (-55, 55):
        o += E_(ex, -190, 38, 44 * pis, "#141418", 0) + (E_(ex + 12, -204, 12, 12, "#fff", 0) if pis > .5 else "")
    if expr in ("bravo", "furioso"):
        o += P_("M-95,-250 L-25,-225 M95,-250 L25,-225", w=9)
    boca = {"feliz": "M-60,-120 Q0,-60 60,-120 Z", "bravo": "M-60,-110 Q0,-150 60,-110 Q0,-80 -60,-110 Z", "susto": "M-30,-110 Q0,-160 30,-110 Q0,-70 -30,-110 Z"}.get(expr, "M-60,-120 Q0,-60 60,-120 Z")
    o += forma(boca, "#8a1e3a", '<path d="M-30,-118 v14 h14 v-14 M16,-118 v14 h14 v-14" fill="#fff" stroke="#221c22" stroke-width="3"/>', 6)
    o += E_(-140, -120, 36, 28, c2, 7) + E_(140, -120, 36, 28, c2, 7)  # bracinhos
    if molhado:
        o += "".join(E_(dx, dy, 8, 14, "#bfe8ff", 3) for dx, dy in ((-160, -200), (150, -60), (0, -330)))
    return G_(o, x, y - bb, s, (8 * sin(t * 14)) if corre else 0, flip)


def nave_caindo(x, y, s=1.0, t=0.0, fogo=True):
    """navinha NOSSA (vermelha e branca, janela redonda) caindo com rastro de fogo."""
    o = ""
    if fogo:
        o += "".join(E_(-140 - k * 70, -90 - k * 50, 70 - k * 8 + 10 * sin(t * 20 + k), 44 - k * 4, ("#ffd23a", "#ff8a1e", "#e5383b", "#8a8a94")[k % 4], 0, e='opacity=".8"') for k in range(6))
    o += forma("M-120,0 C-120,-70 120,-90 160,0 C120,60 -100,60 -120,0 Z", "#f4f0e8", '<path d="M-110,10 C-40,40 100,40 150,10" stroke="#e5383b" stroke-width="16" fill="none"/>', 8)
    o += E_(30, -20, 40, 30, "#6ad0ff", 7)
    return G_(o, x, y, s, 30 + 6 * sin(t * 18))


def cientista_alien(x, y, s=1.0, t=0.0, expr="feliz", flip=False):
    """cientista do espaço NOSSO: grandalhão laranja de jaleco verde, 2 olhos com ÓCULOS DE SOLDA na testa (marca). pés em 0."""
    bb = 8 * sin(t * 4)
    o = R_(-70, -80, 50, 80, "#c8641e", 14, 7) + R_(20, -80, 50, 80, "#c8641e", 14, 7)
    o += forma("M-170,-80 C-200,-300 -120,-420 0,-420 C120,-420 200,-300 170,-80 Z", "#5ad07a", '<path d="M0,-400 V-90" stroke="#221c22" stroke-width="5"/>', 8)
    o += E_(0, -520, 150, 130, "#ff8a3a", 8) + R_(-130, -640, 260, 50, "#3a3a44", 20, 7) + E_(-60, -615, 34, 20, "#6ad0ff", 5) + E_(60, -615, 34, 20, "#6ad0ff", 5)
    o += "".join(E_(ex, -530, 28, 30, "#fff", 6) + E_(ex + 4, -526, 12, 14, "#141418", 0) for ex in (-55, 55))
    o += P_("M-60,-450 Q0,-410 60,-450" if expr == "feliz" else "M-60,-440 Q0,-470 60,-440", w=8)
    o += G_(E_(0, 0, 44, 70, "#ff8a3a", 7), -200, -260, 1, -20 + 15 * sin(t * 5)) + G_(E_(0, 0, 44, 70, "#ff8a3a", 7), 200, -260, 1, 20 - 15 * sin(t * 5))
    return G_(o, x, y + bb, s, 0, flip)


def agente_olho(x, y, s=1.0, t=0.0, expr="feliz", flip=False, peruca=False):
    """agente NOSSO de UM OLHO SÓ: magrelo lilás, pescoço comprido, antenas curtas, colete azul (pés em 0).
    peruca=True: disfarce de turista com peruca loira e camisa florida."""
    bb = 10 * sin(t * 5)
    o = P_("M-30,0 V-220 M30,0 V-220", w=16, c="#8a5ac8") + E_(-40, -6, 36, 16, "#6a3aa8", 6) + E_(40, -6, 36, 16, "#6a3aa8", 6)
    camisa = "#ff7ab0" if peruca else "#3a6ac8"
    o += forma("M-80,-220 C-90,-360 90,-360 80,-220 Z", camisa, ("".join(E_(dx, dy, 14, 14, "#ffd23a", 0) for dx, dy in ((-40, -280), (30, -250), (10, -320))) if peruca else ""), 7)
    o += P_("M0,-340 V-480", w=30, c="#8a5ac8") + P_("M0,-340 V-480", w=16, c="#a87ae0")
    o += E_(0, -560, 110, 100, "#a87ae0", 8)
    o += E_(0, -570, 50, 52, "#fff", 6) + E_(4 * sin(t * 2), -566, 22, 24, "#141418", 0) + E_(14, -584, 8, 8, "#fff", 0)
    o += P_("M-50,-500 Q0,-470 50,-500" if expr == "feliz" else "M-40,-495 Q0,-520 40,-495", w=7)
    if peruca:
        o += forma("M-120,-580 C-130,-700 130,-700 120,-580 C100,-640 -100,-640 -120,-580 Z", "#f2c94c", "", 6)
    else:
        o += P_("M-50,-650 l-20,-50 M50,-650 l20,-50", w=8) + E_(-70, -706, 12, 12, "#5ad07a", 5) + E_(70, -706, 12, 12, "#5ad07a", 5)
    o += G_(P_("M0,0 L0,130", w=14, c="#8a5ac8"), -90, -320, 1, 30 + 20 * sin(t * 6)) + G_(P_("M0,0 L0,130", w=14, c="#8a5ac8"), 90, -320, 1, -30 - 20 * sin(t * 6))
    return G_(o, x, y + bb, s, 0, flip)


def onda(x, y, s=1.0, t=0.0):
    o = forma(f"M-400,120 C-300,{-60+20*sin(t*4):.0f} -100,-200 80,-160 C220,-130 240,-40 160,-20 C260,20 380,60 400,120 Z", "#1ec8d0", '<path d="M80,-160 C200,-130 230,-50 160,-20" stroke="#fff" stroke-width="18" fill="none"/>', 8)
    return G_(o, x, y, s)


# ================================ IMAGINASÓ ================================
def lavoura_sul(fase=0):
    """lavoura NOSSA de trigo no Sul com coxilhas, galpão vermelho e cerca. fase 0 = céu limpo; 1 = céu escurecido pela
    nuvem de gafanhotos; 2 = lavoura comida (só talos)."""
    if fase == 1:
        a = _gr("#4a3a2a", "#a8905a", -100, 1100) + "".join(E_(x, y, 340, 120, "#2a2218", 0, e='opacity=".6"') for x, y in ((100, 200), (600, 300), (1000, 180), (400, 500)))
    else:
        a = _gr("#5ab0f0", "#e8f4ff", -100, 1100) + solz(820, 240, 60) + nuvem(260, 300, 1.0)
    co = forma("M-320,1000 C0,860 300,880 540,940 C800,860 1100,880 1400,980 V1200 H-320 Z", "#6aa04a" if fase < 2 else "#8a8a5a", "", 6)
    gal = R_(720, 820, 260, 180, "#c8381e", 6, 7) + forma("M700,830 L850,740 L1000,830 Z", "#8a2a1a", "", 7) + R_(810, 900, 80, 100, "#f4f0e8", 4, 6)
    cerca = "".join(R_(x, 1000, 14, 90, "#8a5a36", 2, 4) for x in range(-300, 1400, 110)) + P_("M-320,1030 H1400 M-320,1065 H1400", w=6, c="#8a5a36")
    tr = R_(-320, 1090, 1720, 1000, "#e8c44a" if fase < 2 else "#a8946a", 0, 0)
    if fase < 2:
        tr += "".join(P_(f"M{x},{y} v-70", w=5, c="#b08a22") + E_(x, y - 80, 9, 22, "#f2d45a", 4) for x in range(-300, 1400, 44) for y in (1180, 1300, 1440))
    else:
        tr += "".join(P_(f"M{x},{y} v-40", w=5, c="#7a6a4a") for x in range(-300, 1400, 44) for y in (1180, 1300, 1440))
    return Cen([(a, .05, None), (co + gal, .4, None), (cerca, .7, None), (tr, 1, None)], "")


def mapa_rota(k=1.0):
    """mapa NOSSO simplificado (só contornos nossos): PARAGUAI → ARGENTINA → RIO GRANDE DO SUL, seta que anda (k 0–1)."""
    o = _gr("#bfe2f0", "#e8f4f8", -100, 2000)
    o += forma("M520,200 C700,180 900,260 980,420 C1000,600 900,760 760,820 C700,900 720,1100 640,1200 C560,1100 520,900 470,760 C420,600 400,380 520,200 Z", "#a8d88a", "", 7)
    o += forma("M150,300 C300,280 400,320 440,420 C460,520 380,600 260,600 C160,580 100,460 150,300 Z", "#f2c94c", "", 7)
    o += forma("M120,620 C260,600 400,640 440,760 C480,980 400,1300 300,1600 C200,1700 120,1600 100,1400 C60,1100 60,800 120,620 Z", "#8ac8f0", "", 7)
    o += forma("M470,1000 C560,980 660,1020 700,1120 C700,1260 620,1360 520,1380 C460,1300 440,1150 470,1000 Z", "#5ad07a", "", 7)
    for tx, x, y, c in (("PARAGUAI", 290, 460, "#8a6a1a"), ("ARGENTINA", 250, 1000, "#1e5a8a"), ("RS", 580, 1200, "#1e5a2a"), ("BRASIL", 740, 560, "#2a6a2a")):
        o += f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="56" fill="{c}">{tx}</text>'
    pts = [(290, 520), (260, 760), (330, 980), (440, 1120)]
    n = max(1, int(1 + k * (len(pts) - 1)))
    d = "M" + " L".join(f"{px},{py}" for px, py in pts[:n + 1])
    o += P_(d, w=22, c="#e5383b", x='stroke-dasharray="40 24"')
    return o


def gafanhoto(x, y, s=1.0, t=0.0, flip=False, come=False):
    """gafanhoto NOSSO: verde-oliva e amarelo, olhos grandes, pernas de trás dobradas, asas rosadas vibrando."""
    o = P_("M40,20 L120,-60 L170,40", w=14, c="#5a7a22") + P_("M-20,30 L-10,70 M10,30 L30,70", w=8, c="#5a7a22")
    o += G_(forma("M-60,-20 C0,-80 120,-60 160,-10 C80,0 0,0 -60,-20 Z", "#ffaac8", "", 5), 0, 0, 1, -8 + 10 * sin(t * 40))
    o += forma("M-120,0 C-120,-50 100,-60 170,0 C110,40 -100,50 -120,0 Z", "#8aa82a", '<path d="M-60,10 h180" stroke="#5a7a22" stroke-width="5"/>', 7)
    o += E_(-140, -10, 50, 44, "#a8c83a", 7) + E_(-160, -24, 20, 22, "#ffd23a", 5) + E_(-164, -24, 9, 11, "#141418", 0)
    o += P_(f"M-170,-44 C-200,-110 -240,-120 -260,{-100+10*sin(t*8):.0f} M-150,-50 C-160,-120 -200,-140 -220,{-130+10*sin(t*8):.0f}", w=5)
    if come:
        o += forma(f"M-190,{10+6*sin(t*20):.0f} l-30,10 l30,10 Z", "#8a3a22", "", 4)
    return G_(o, x, y + 6 * sin(t * 30), s, 0, flip)


def nuvem_gafanhotos(x, y, s=1.0, t=0.0, n=140, seed=3, dens=1.0):
    """nuvem NOSSA de milhares de gafanhotos: pontinhos e silhuetas mexendo, mancha escura."""
    rnd = random.Random(seed)
    o = E_(0, 0, 540, 280, "#2a2218", 0, e='opacity=".55"') + E_(0, 0, 420, 200, "#1a1408", 0, e='opacity=".45"')
    for k in range(int(n * dens)):
        bx, by = rnd.uniform(-520, 520), rnd.uniform(-260, 260)
        if (bx / 520) ** 2 + (by / 260) ** 2 > 1.1:
            continue
        ph = rnd.uniform(0, 6)
        px, py = bx + 30 * sin(t * 3 + ph), by + 18 * cos(t * 4 + ph)
        if k % 3 == 0:
            o += G_(P_("M-14,0 H14", w=7, c="#3a3a1a") + P_(f"M-4,0 l-10,{-10+8*sin(t*40+ph):.0f} M4,0 l10,{-10+8*sin(t*40+ph):.0f}", w=4, c="#5a4a2a"), px, py, 1.6)
        else:
            o += E_(px, py, 10, 5, "#1e1a0a", 0)
    return G_(o, x, y, s)


def para_brisa(cobertura=1.0, t=0.0):
    """visão de dentro do carro NOSSO: painel, volante, para-brisa com insetos grudados (cobertura 0–1), estrada lá fora."""
    o = '<g transform="translate(-540,-960)">' + _gr("#8a7a5a", "#d8c8a0", -100, 1100) + R_(-320, 1000, 1720, 400, "#6a6a6a", 0, 0) + P_("M540,1000 L540,1400", w=16, c="#f4f0e4", x='stroke-dasharray="60 40"')
    rnd = random.Random(8)
    for k in range(int(160 * cobertura)):
        gx, gy = rnd.uniform(0, 1080), rnd.uniform(300, 1350)
        o += G_(E_(0, 0, 16, 7, "#4a5a1a", 3) + P_("M-6,0 l-12,-12 M6,0 l12,-12", w=3), gx, gy, 1, rnd.uniform(0, 180))
    o += forma("M-320,1350 C100,1250 980,1250 1400,1350 V2100 H-320 Z", "#2a2a30", "", 8)
    o += E_(540, 1560, 280, 280, "none", 34, c="#141418") + E_(540, 1560, 60, 60, "#3a3a44", 8)
    o += P_(f"M{300+200*sin(t*5):.0f},1340 L540,{420} ", w=14, c="#141418")
    return o + "</g>"


def aviao_agricola(x, y, s=1.0, t=0.0, spray=True, flip=False):
    """aviãozinho agrícola NOSSO (amarelo com faixa azul), hélice girando, nuvem de veneno branca."""
    o = ""
    if spray:
        o += "".join(E_(-160 - k * 80, 40 + k * 20, 60 + k * 12, 30 + k * 6, "#f4f8ff", 0, e=f'opacity="{.55 - k * .08:.2f}"') for k in range(6))
    o += forma("M-180,0 C-180,-40 160,-50 220,0 C160,40 -160,40 -180,0 Z", "#ffd23a", '<path d="M-170,6 H200" stroke="#2a6ac8" stroke-width="14"/>', 7)
    o += forma("M-40,-10 L60,-10 L40,-160 L-10,-160 Z", "#ffc21a", "", 6) + forma("M-40,10 L60,10 L40,120 L-10,120 Z", "#e8a81a", "", 6)
    o += forma("M-180,0 L-240,-80 L-200,-80 L-140,-10 Z", "#ffc21a", "", 6) + E_(120, -30, 40, 24, "#6ad0ff", 5)
    o += E_(230, 0, 10, 90 * abs(sin(t * 30)) + 10, "#5a5a64", 4)
    return G_(o, x, y + 10 * sin(t * 3), s, 0, flip)


# ================================ ANIME ================================
def ginasio(t="treino", vazio=False):
    """ginásio NOSSO de vôlei: parede de madeira com janelas altas, arquibancada, quadra laranja com linhas, rede no meio.
    t='jogo' = arquibancada cheia e faixas; vazio=True = luzes baixas, ninguém."""
    a = _gr("#d8b88a", "#f0dcc0", -100, 1000) if not vazio else _gr("#5a4a3a", "#8a7a6a", -100, 1000)
    a += "".join(R_(x, 200, 160, 220, "#bfe2f0" if not vazio else "#6a7a8a", 10, 7) + P_(f"M{x+80},200 V420 M{x},310 H{x+160}", w=5) for x in (-60, 260, 580, 900))
    a += "".join(P_(f"M-320,{y} H1400", w=4, c="#b89868") for y in range(460, 900, 60))
    ar = R_(-320, 700, 1720, 260, "#8a5a3a", 0, 7) + "".join(P_(f"M-320,{y} H1400", w=6, c="#6a3a22") for y in (760, 830, 900))
    if t == "jogo" and not vazio:
        rnd = random.Random(4)
        ar += "".join(E_(x, y, 24, 28, rnd.choice(("#ff7ab0", "#ffd23a", "#6ad0ff", "#5ad07a", "#f4f0e8")), 4) for x in range(-300, 1400, 56) for y in (740, 810, 880))
        ar += R_(80, 600, 380, 80, "#e5383b", 8, 6) + R_(620, 600, 380, 80, "#2a6ac8", 8, 6)
    q = R_(-320, 960, 1720, 1100, "#e88a3a" if not vazio else "#a8643a", 0, 0) + R_(-320, 960, 1720, 60, "#2a8a5a", 0, 0)
    q += P_("M-100,1100 L1180,1100 M-260,1700 L1340,1700 M540,1020 V2000", w=10, c="#f8f4ec")
    return Cen([(a, .1, None), (ar, .45, None), (q, 1, None)], "")


def _rede():
    rede = P_("M-40,1520 V780 M1120,1520 V780", w=20, c="#5a5a64") + R_(-40, 780, 1160, 44, "#f8f4ec", 0, 6)
    rede += "".join(P_(f"M{x},824 V1090", w=3, c="#221c22", x='opacity=".8"') for x in range(-20, 1120, 44)) + "".join(P_(f"M-40,{y} H1120", w=3, c="#221c22", x='opacity=".8"') for y in range(846, 1100, 44))
    return rede + R_(-40, 1090, 1160, 22, "#f8f4ec", 0, 5)


def ginasio_com_rede(t="treino"):
    g = ginasio(t)
    return g + _rede()


def sala_tv():
    """sala NOSSA de criança: tapete, sofá amarelo, TV antiga grande com um jogo de vôlei passando (o jogador baixinho
    pulando alto na tela)."""
    a = _gr("#f0c8a0", "#f8e4d0", -100, 1300) + "".join(P_(f"M{x},-100 V1300", w=20, c="#e8b890", x='opacity=".5"') for x in range(-300, 1400, 120))
    tv = R_(200, 380, 680, 520, "#5a3a2a", 30, 10) + R_(250, 420, 580, 420, "#2a8a5a", 14, 8)
    tv += R_(250, 640, 580, 14, "#f8f4ec", 0, 0) + "".join(P_(f"M{x},600 V656", w=3, c="#f8f4ec") for x in range(260, 830, 30))
    tv += E_(440, 860, 16, 16, "#ffd23a", 4) + E_(640, 860, 16, 16, "#e5383b", 4) + P_("M420,900 L380,1000 M660,900 L700,1000", w=12, c="#5a3a2a")
    ch = R_(-320, 1100, 1720, 900, "#c8844a", 0, 0) + E_(540, 1500, 520, 160, "#5ad0b0", 8)
    return Cen([(a, .1, None), (tv, .6, None), (ch, 1, None)], "")


def jogador_tv(t=0.0):
    """silhueta NOSSA do jogador baixinho na tela da TV, pulando alto (para sobrepor a sala_tv)."""
    j = 120 * abs(sin(t * 3))
    o = '<g transform="translate(-540,-960)">' + G_(E_(0, -120, 30, 30, "#141418", 0) + R_(-24, -90, 48, 80, "#e5383b", 10, 0) + P_("M-20,-10 L-40,40 M20,-10 L40,40 M-24,-80 L-60,-140 M24,-80 L60,-140", w=12, c="#141418"), 540, 620 - j, 1.1)
    o += E_(600, 470 - j * .6, 18, 18, "#ffd23a", 4)
    return o + "</g>"


def bola_volei(x, y, s=1.0, t=0.0, rot_vel=300, rastro=False):
    """bola de vôlei NOSSA: amarela, azul e branca, com gomos curvos."""
    o = ""
    if rastro:
        o += "".join(E_(-60 * k, 30 * k, 60 - k * 8, 60 - k * 8, "#fff", 0, e=f'opacity="{.4 - k * .08:.2f}"') for k in range(1, 5))
    b = E_(0, 0, 70, 70, "#f8f4ec", 7) + forma("M-66,-20 C-20,-10 20,-50 30,-64 C60,-50 70,-20 66,10 C30,-10 -10,20 -60,30 C-70,10 -70,-10 -66,-20 Z", "#ffd23a", "", 5)
    b += forma("M-50,46 C-10,20 30,20 60,34 C40,60 0,72 -40,60 Z", "#2a6ac8", "", 5)
    o += G_(b, 0, 0, 1, t * rot_vel)
    return G_(o, x, y, s)


def placar(a=0, b=25, ca="#e5383b", cb="#2a6ac8"):
    """placar NOSSO de ginásio (svg solto, centro 0,0)."""
    o = R_(-300, -110, 600, 220, "#141418", 20, 8)
    o += f'<text x="-150" y="50" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="140" fill="{ca}">{a}</text>'
    o += f'<text x="150" y="50" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="140" fill="{cb}">{b}</text>'
    o += P_("M0,-70 V70", w=8, c="#5a5a64")
    return o
