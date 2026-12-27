"""Cenários e objetos novos (27/12, tarde): palco de K-pop com plateia e torre à noite (Guerreiras do K-Pop — versão
nossa), palácio imperial, jardim do palácio e caverna (Diários de uma Apotecária — versão nossa), cidade mineira com
vulcão, cafezal e aeroporto parado (ImaginaSó). Objetos: microfone, pote de pó, lanterna, barreira dourada, coluna de
cinza, avião. Desenhos ORIGINAIS, em camadas (Cen)."""
import math, random
import bg36 as _b36
globals().update({k: v for k, v in vars(_b36).items() if not k.startswith('__')})
from bichos import OL, P_, E_, G_, forma, esc, cla

W, H = 1080, 1920


# ---------------- objetos ----------------
def microfone(x, y, s=1.0, c="#c08aff"):
    o = R_(-14, 0, 28, 230, "#2a2a34", 12, 6) + E_(0, -30, 62, 72, c, 8) + "".join(P_(f"M-50,{-30+k*20} H50", w=3, c="#ffffff") for k in range(-2, 3))
    o += f'<ellipse cx="-20" cy="-60" rx="14" ry="22" fill="#fff" opacity=".5"/>'
    return G_(o, x, y, s)


def pote_po(x, y, s=1.0, veneno=False):
    """pote de pó branco NOSSO: porcelana azul e branca, tampa dourada; com veneno = fumacinha verde e caveirinha simples"""
    o = forma("M-110,0 C-120,-90 -80,-110 0,-110 C80,-110 120,-90 110,0 C100,80 -100,80 -110,0 Z", "#f4f4f0",
              '<path d="M-100,-20 C-40,0 40,0 100,-20" stroke="#3a6ad8" stroke-width="10" fill="none"/><circle cx="0" cy="20" r="20" fill="#3a6ad8"/>', 8)
    o += R_(-80, -150, 160, 46, "#f2c94c", 16, 7)
    o += "".join(E_(-60 + k * 40, -170 - (k % 2) * 10, 16, 10, "#ffffff", 4) for k in range(4))
    if veneno:
        o += "".join(f'<path d="M{dx},-170 C{dx-30},-230 {dx+30},-270 {dx},-330" stroke="#5ad07a" stroke-width="14" fill="none" opacity=".7" stroke-linecap="round"/>' for dx in (-40, 20, 70))
        o += E_(0, -390, 40, 36, "#e8f4e0", 6) + E_(-14, -394, 8, 8, OL, 0) + E_(14, -394, 8, 8, OL, 0)
    return G_(o, x, y, s)


def lanterna(x, y, s=1.0, c="#e5383b"):
    o = P_("M0,-150 V-110", w=6) + forma("M-70,-20 C-80,-100 -40,-110 0,-110 C40,-110 80,-100 70,-20 C80,60 40,80 0,80 C-40,80 -80,60 -70,-20 Z", c,
                                          '<path d="M-30,-105 C-50,-40 -50,40 -30,78 M30,-105 C50,-40 50,40 30,78" stroke="#8a1a1a" stroke-width="5" fill="none"/>', 7)
    o += R_(-34, -122, 68, 20, "#f2c94c", 4, 5) + R_(-34, 74, 68, 20, "#f2c94c", 4, 5) + P_("M0,94 V140", w=5, c="#f2c94c")
    o += f'<circle cx="0" cy="-20" r="110" fill="#ffd27a" opacity=".18"/>'
    return G_(o, x, y, s)


def barreira(cx=540, cy=1300, r=620, c="#f2c94c", quebrada=False):
    """barreira mágica NOSSA: cúpula de ondas douradas (nada de símbolo oficial)"""
    o = "".join(f'<path d="M{cx-r+k*22},{cy} A{r-k*22},{(r-k*22)*0.8} 0 0 1 {cx+r-k*22},{cy}" stroke="{c}" stroke-width="{10-k*2}" fill="none" opacity="{.7-k*.15}" '
                + (f'stroke-dasharray="90 60"' if quebrada else "") + '/>' for k in range(4))
    o += f'<path d="M{cx-r},{cy} A{r},{r*0.8} 0 0 1 {cx+r},{cy} Z" fill="{c}" opacity=".08"/>'
    return o


def coluna_cinza(x, y, s=1.0):
    o = ""
    rnd = random.Random(7)
    for k in range(14):
        cy = -k * 70
        rx = 90 + k * 22
        o += E_(rnd.randint(-40, 40), cy, rx, 70 + k * 6, ["#5a5a62", "#6e6e78", "#4a4a52"][k % 3], 6)
    return G_(o, x, y, s)


def aviao(x, y, s=1.0, c="#f4f4f0"):
    o = forma("M-220,0 C-200,-30 160,-34 220,-10 C240,0 230,20 200,24 L-200,24 C-230,20 -236,8 -220,0 Z", c,
              "".join(E_(-120 + k * 44, -4, 10, 10, "#6ad0ff", 3) for k in range(7)), 7)
    o += forma("M-30,10 L-120,110 L-60,110 L60,10 Z", "#d8d8e0", "", 6) + forma("M-190,-10 L-230,-90 L-180,-90 L-130,-10 Z", "#e5383b", "", 6)
    return G_(o, x, y, s)


def lagrima_demonio(x, y, s=1.0, c="#b07aff"):
    """marcas da Rumi (nossas): faixas onduladas que brilham"""
    o = "".join(f'<path d="M{-60+k*40},-120 C{-90+k*40},-40 {-30+k*40},20 {-60+k*40},120" stroke="{c}" stroke-width="14" fill="none" stroke-linecap="round" opacity=".9"/>' for k in range(4))
    o += f'<circle cx="0" cy="0" r="160" fill="{c}" opacity=".15"/>'
    return G_(o, x, y, s)


# ---------------- cenários ----------------
def _plateia(y=1330, n=26, seed=5, cores=("#c08aff", "#6ad0ff", "#ff7ac8", "#f2c94c")):
    rnd = random.Random(seed)
    o = ""
    for k in range(n):
        x = -100 + k * 52 + rnd.randint(-10, 10)
        h = rnd.randint(0, 40)
        o += E_(x, y - 60 - h, 32, 36, "#1a1424", 0) + R_(x - 40, y - 30 - h, 80, 200, "#1a1424", 30, 0)
        if k % 2 == 0:
            c = cores[k % len(cores)]
            o += P_(f"M{x+20},{y-40-h} L{x+50},{y-150-h}", w=10, c="#2a2a34") + E_(x + 52, y - 160 - h, 14, 22, c, 0) + f'<circle cx="{x+52}" cy="{y-160-h}" r="34" fill="{c}" opacity=".3"/>'
    return o


def palco_kpop(perigo=False):
    """palco de show NOSSO: telão, holofotes coloridos, plateia com bastões de luz"""
    a = _gr("#1a0a2a", "#4a1a5a", -100, 1300) if not perigo else _gr("#2a0a0a", "#6a1a2a", -100, 1300)
    luz = "".join(f'<path d="M{x},-60 L{x-300},1300 H{x+300} Z" fill="{c}" opacity=".13"/>' for x, c in ((160, "#ff7ac8"), (540, "#f2c94c"), (920, "#6ad0ff")))
    telao = R_(170, 360, 740, 420, "#0e0a1a", 20, 8) + R_(200, 390, 680, 360, "#3a1a6a" if not perigo else "#6a0a1a", 10, 0)
    telao += "".join(f'<circle cx="{280+k*130}" cy="{570+(k%2)*40}" r="{40+(k%3)*12}" fill="{c}" opacity=".5"/>' for k, c in enumerate(["#ff7ac8", "#f2c94c", "#6ad0ff", "#c08aff", "#ff7ac8"]))
    palco = R_(-320, 1180, 1720, 200, "#2a2234", 0, 8) + "".join(R_(x, 1190, 100, 16, "#f2c94c" if (x // 200) % 2 else "#ff7ac8", 6, 0) for x in range(-200, 1300, 200))
    caixas = "".join(R_(x, 900, 160, 280, "#1a1a22", 10, 7) + E_(x + 80, 980, 50, 50, "#3a3a44", 6) + E_(x + 80, 1110, 36, 36, "#3a3a44", 6) for x in (20, 900))
    ch = R_(-320, 1360, 1720, 900, "#140e1e", 0, 0) + _plateia(1640, 26, 5)
    return Cen([(a + luz, .05, None), (telao, .35, None), (caixas + palco, .7, None), (ch, 1, None)], "")


def torre_noite(vermelho=False):
    """cidade à noite com uma torre de TV num morro (genérica, nossa)"""
    a = _gr("#0a0a2a", "#3a1a4a" if not vermelho else "#6a0a1a", -100, 1300) + estrelas(60, 9, 800) + lua(180, 240, 60)
    morro = forma("M-300,1200 C0,900 300,820 540,840 C800,820 1100,920 1400,1200 Z", "#1a2a2a", "", 6)
    torre = R_(510, 300, 60, 560, "#c8c8d0", 6, 7) + forma("M440,460 H640 L610,540 H470 Z", "#e8e8f0", "".join(E_(470 + k * 35, 500, 8, 8, "#f2c94c", 0) for k in range(5)), 7)
    torre += P_("M540,300 V180", w=8) + E_(540, 170, 14, 14, "#e5383b", 4) + f'<circle cx="540" cy="500" r="200" fill="#c08aff" opacity=".12"/>'
    fundo = _linha(31, ["#1a1a3a", "#24244a"], 1300, 120, 300, True)
    ch = R_(-320, 1300, 1720, 900, "#1a1a2a", 0, 0) + "".join(R_(x, 1480, 140, 16, "#f2c94c", 4, 0) for x in range(-200, 1300, 280))
    return Cen([(a, .05, None), (morro + torre, .25, None), (fundo, .6, None), (ch, 1, None)], "")


def _telhado(x, y, w, c="#2a6a5a"):
    return forma(f"M{x-40},{y} C{x+w*0.2},{y-30} {x+w*0.3},{y-90} {x+w/2},{y-110} C{x+w*0.7},{y-90} {x+w*0.8},{y-30} {x+w+40},{y} Z", c,
                 f'<path d="M{x-40},{y} H{x+w+40}" stroke="#f2c94c" stroke-width="10"/>', 7)


def palacio(t="day"):
    """palácio imperial NOSSO (inspiração geral em arquitetura antiga do leste da Ásia): colunas vermelhas, telhados verdes"""
    noite = t == "night"
    a = _gr("#0e1a3a", "#3a2a5a", -100, 1200) + estrelas(50, 4, 700) + lua(860, 220, 60) if noite else _gr("#7ac8f0", "#f4e0c0", -100, 1200) + nuvem(240, 260, 1) + nuvem(820, 200, .8)
    fundo = _telhado(-60, 760, 420, "#2a5a4a") + R_(-40, 760, 380, 300, "#a83a2a", 0, 6) + _telhado(700, 740, 440, "#2a5a4a") + R_(720, 740, 400, 320, "#a83a2a", 0, 6)
    sala = R_(150, 640, 780, 560, "#c0392b", 0, 8) + "".join(R_(190 + k * 150, 660, 46, 540, "#8a1a1a", 6, 6) for k in range(5))
    sala += "".join(R_(250 + k * 150, 760, 80, 220, "#f2c94c" if not noite else "#ffd27a", 8, 5) for k in range(4))
    sala += _telhado(130, 650, 820, "#2a7a5a") + _telhado(250, 500, 580, "#2a7a5a")
    sala += lanterna(120, 820, .8) + lanterna(960, 820, .8)
    ch = R_(-320, 1200, 1720, 900, "#d8c8a0", 0, 0) + "".join(P_(f"M{x},1200 L{x-120},1920", w=4, c="#b8a880") for x in range(-200, 1400, 160)) + R_(-320, 1200, 1720, 40, "#8a7a5a", 0, 0)
    return Cen([(a, .05, None), (fundo, .3, None), (sala, .65, None), (ch, 1, None)], "")


def jardim_palacio():
    a = _gr("#9ad6f0", "#f4ecd0", -100, 1200) + nuvem(300, 240, .9)
    muro = R_(-320, 820, 1720, 300, "#e8dcc0", 0, 7) + _telhado(-340, 820, 1760, "#2a5a4a")
    ponte = forma("M180,1220 C300,1000 780,1000 900,1220 Z", "#c0392b", '<path d="M220,1180 C340,1020 740,1020 860,1180" stroke="#8a1a1a" stroke-width="8" fill="none"/>', 8)
    lago = E_(540, 1290, 640, 110, "#5ab0d8", 6) + "".join(E_(x, 1290, 60, 14, "#f4f4f0", 0) for x in (240, 520, 820))
    flores = "".join(arvore(x, 1180, .8, "#ff9ac0", "#6a3a2a") for x in (60, 1020))
    ch = R_(-320, 1300, 1720, 900, "#6ab04c", 0, 0) + capim(1310, "#4a903c", 20, 6) + "".join(E_(x, 1500 + (x % 3) * 40, 40, 16, "#b8b0a0", 5) for x in range(-100, 1200, 220))
    return Cen([(a, .05, None), (muro + flores, .35, None), (lago + ponte, .7, None), (ch, 1, None)], "")


def caverna(luz=True):
    a = R_(-320, -100, 1720, 2100, "#141018", 0, 0) + (f'<circle cx="540" cy="300" r="400" fill="#5a4a7a" opacity=".25"/><path d="M420,-50 L340,1300 H740 L660,-50 Z" fill="#fff4c8" opacity=".08"/>' if luz else "")
    pedras = forma("M-320,-100 H1400 V500 C1200,700 1000,420 840,620 C700,420 380,420 240,620 C80,420 -120,700 -320,500 Z", "#2a2430", "", 7)
    pedras += "".join(forma(f"M{x-40},{-60} L{x},{220+(x%3)*60} L{x+40},-60 Z", "#3a3240", "", 6) for x in range(-100, 1250, 170))
    lados = forma("M-320,300 C-100,500 0,900 -40,1400 H-320 Z", "#2a2430", "", 7) + forma("M1400,300 C1180,500 1080,900 1120,1400 H1400 Z", "#2a2430", "", 7)
    ch = R_(-320, 1320, 1720, 900, "#2a2430", 0, 0) + "".join(E_(x, 1400 + (x % 4) * 30, 80, 30, "#3a3240", 6) for x in range(-100, 1250, 260))
    ch += "".join(E_(x, 1700, 50, 10, "#6ad0ff", 0) for x in (300, 760))
    return Cen([(a, .05, None), (pedras, .4, None), (lados, .75, None), (ch, 1, None)], "")


def vulcao_minas(fase=2, t="day"):
    """cidade mineira NOSSA (igreja, casas, morros) com um vulcão hipotético: fase 0 = calmo, 1 = fumaça, 2 = erupção"""
    if fase >= 2:
        a = _gr("#3a1a1a", "#c8501a", -100, 1300)
    elif fase == 1:
        a = _gr("#6a6a78", "#c8b8a0", -100, 1300)
    else:
        a = _gr("#7ac8f0", "#f4e8c8", -100, 1300) + nuvem(220, 240, .9)
    v = forma("M60,1000 L400,420 H680 L1020,1000 Z", "#5a4a3a" if fase else "#5a8a4a",
              '<path d="M400,420 H680 L620,520 H460 Z" fill="#3a2a22"/>', 8)
    if fase >= 1:
        v = coluna_cinza(540, 380, 1.1 if fase == 2 else .7) + v
    if fase >= 2:
        v += forma("M460,430 C440,560 420,700 360,860 L420,880 C470,720 500,600 520,450 Z", "#ff7a1a", "", 0)
        v += forma("M620,430 C650,560 700,700 760,880 L700,900 C650,720 610,600 580,450 Z", "#ffb03a", "", 0)
        v += "".join(f'<circle cx="{540+dx}" cy="{360+dy}" r="{r}" fill="#ffb03a"/>' for dx, dy, r in ((-120, -60, 18), (90, -110, 14), (160, -20, 12), (-60, -160, 10)))
    morros = forma("M-320,1100 C0,900 300,980 540,1020 C800,960 1100,900 1400,1100 V1300 H-320 Z", "#4a7a3a" if fase < 2 else "#3a3a2a", "", 6)
    casas = ""
    for k, (x, c) in enumerate(((-40, "#f4e8c8"), (140, "#f2c94c"), (320, "#9ad6ff"), (700, "#ff9aa8"), (880, "#f4e8c8"))):
        casas += R_(x, 1080, 160, 180, c, 0, 6) + forma(f"M{x-20},1080 L{x+80},1000 L{x+180},1080 Z", "#c0582a", "", 6) + R_(x + 56, 1160, 48, 100, "#6a3a2a", 4, 5)
    igreja = R_(470, 940, 140, 320, "#f4f4f0", 0, 7) + forma("M450,940 L540,820 L630,940 Z", "#c0582a", "", 6) + P_("M540,820 V760 M515,785 H565", w=8) + E_(540, 1010, 26, 30, "#3a6ad8", 5)
    ch = R_(-320, 1260, 1720, 900, "#8a7a6a" if fase < 2 else "#5a5258", 0, 0) + "".join(R_(x, 1300, 120, 60, "#7a6a5a", 4, 4) for x in range(-200, 1300, 150))
    if fase >= 1:
        ch += "".join(f'<circle cx="{(k*97)%1200}" cy="{1320+(k*53)%500}" r="{4+k%5}" fill="#9a9aa0" opacity=".7"/>' for k in range(60))
    return Cen([(a, .05, None), (v, .2, None), (morros + casas + igreja, .6, None), (ch, 1, None)], "")


def cafezal(cinza=False):
    a = _gr("#7ac8f0", "#f4e8c8", -100, 2020) if not cinza else _gr("#6a6a70", "#a8a098", -100, 2020)
    morros = forma("M-320,900 C0,700 400,760 640,820 C900,740 1200,720 1400,900 V1200 H-320 Z", "#4a8a3a" if not cinza else "#6a6a60", "", 6)
    fil = ""
    for r in range(4):
        y = 980 + r * 110
        for k in range(9):
            x = -80 + k * 150 + (r % 2) * 70
            c = "#2a7a3a" if not cinza else "#7a7a70"
            fil += E_(x, y, 70, 56, c, 6) + "".join(E_(x - 30 + j * 20, y - 10 + (j % 2) * 18, 8, 8, "#e5383b" if not cinza else "#9a8a80", 0) for j in range(4))
    ch = R_(-320, 1400, 1720, 900, "#8a5a3a" if not cinza else "#6a6260", 0, 0)
    if cinza:
        ch += "".join(f'<circle cx="{(k*131)%1200}" cy="{1000+(k*71)%800}" r="{4+k%4}" fill="#c8c8cc" opacity=".8"/>' for k in range(80))
    return Cen([(a, .05, None), (morros, .3, None), (fil, .7, None), (ch, 1, None)], "")


def aeroporto(parado=True):
    a = _gr("#6a6a78", "#b8aca0", -100, 1200) if parado else _gr("#7ac8f0", "#f4e8c8", -100, 1200)
    term = R_(-320, 700, 1720, 420, "#d8d8e0", 0, 8) + "".join(R_(-280 + k * 140, 760, 110, 240, "#5a8ab0", 4, 5) for k in range(13))
    painel = R_(250, 520, 580, 200, "#1a1a22", 12, 7) + "".join(R_(280, 550 + k * 50, 520, 36, "#e5383b" if parado else "#5ad07a", 4, 0) for k in range(3))
    painel += _txt(540, 586, "CANCELADO" if parado else "NO HORÁRIO", 30, "#fff", 0) + _txt(540, 636, "CANCELADO" if parado else "NO HORÁRIO", 30, "#fff", 0)
    pista = R_(-320, 1120, 1720, 900, "#4a4a52", 0, 0) + "".join(R_(x, 1460, 160, 22, "#f4f4f0", 4, 0) for x in range(-200, 1300, 280))
    if parado:
        pista += "".join(f'<circle cx="{(k*113)%1200}" cy="{1140+(k*61)%700}" r="{4+k%4}" fill="#9a9aa0" opacity=".8"/>' for k in range(60))
    return Cen([(a, .05, None), (term + painel, .5, None), (pista + aviao(540, 1250, 1.4), 1, None)], "")


def mapa_placa():
    """cartão: mapa simples da América do Sul NOSSO com a borda da placa (linha vermelha a oeste) e o Brasil no meio"""
    a = _gr("#1a3a6a", "#2a5a8a", -100, 2020)
    sa = forma("M420,420 C560,380 760,460 820,620 C900,760 860,900 760,1000 C700,1120 640,1300 560,1460 C520,1540 470,1560 460,1480 "
               "C440,1300 430,1140 360,1000 C300,880 300,700 330,600 C350,500 380,440 420,420 Z", "#5ab04c", "", 8)
    br = forma("M480,560 C600,520 760,560 800,660 C850,780 800,900 700,980 C640,1040 600,1100 560,1120 C520,1040 480,900 460,780 C440,680 440,600 480,560 Z", "#f2c94c", "", 6)
    borda = '<path d="M330,520 C260,800 300,1100 400,1500" stroke="#e5383b" stroke-width="16" fill="none" stroke-dasharray="40 24"/>'
    txt = _txt(540, 280, "PLACA SUL-AMERICANA", 60, "#fff", 8) + _txt(640, 840, "BRASIL", 54, "#1a1a22", 0) + _txt(250, 1640, "BORDA", 54, "#e5383b", 8)
    return Cen([(a, .05, None), (sa + br + borda, .6, None), (txt, 1, None)], "")
