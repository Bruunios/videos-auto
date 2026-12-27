"""Cenários e objetos novos (27/12, manhã): túnel assombrado e prédio dos discos voadores (Dandadan — versão nossa),
set de TV e bar noturno com aquário (Cliff Booth — versão nossa), orla em tempestade e furacão visto do satélite
(ImaginaSó). Gato da sorte, talismã, alienígena, aquário, margarita e bilhete. Desenhos ORIGINAIS, em camadas (Cen)."""
import math, random
import bg35 as _b35
globals().update({k: v for k, v in vars(_b35).items() if not k.startswith('__')})
from bichos import OL, P_, E_, G_, forma, esc, cla

W, H = 1080, 1920


# ---------------- objetos ----------------
def gato_sorte(x, y, s=1.0, bravo=False, brilho=False):
    """gato da sorte NOSSO: branco, pata erguida, coleira azul com guizo dourado, manchas laranja"""
    o = ""
    if brilho:
        o += "".join(f'<circle cx="0" cy="-40" r="{r}" fill="#ffe07a" opacity="{op}"/>' for r, op in ((260, .12), (200, .16), (150, .2)))
    o += forma("M-120,150 C-140,40 -120,-30 -90,-40 H90 C120,-30 140,40 120,150 Z", "#f8f4ec", '<path d="M40,-40 H90 C120,-30 140,40 120,150 H60 C80,60 70,0 40,-40 Z" fill="#e0dcd4"/>', 8)
    o += forma("M-110,-40 C-130,-150 -80,-210 0,-210 C80,-210 130,-150 110,-40 C60,-10 -60,-10 -110,-40 Z", "#f8f4ec", '<path d="M30,-205 C100,-190 130,-120 110,-40 C90,-30 70,-25 50,-22 C80,-90 70,-160 30,-205 Z" fill="#e0dcd4"/>', 8)
    o += forma("M-100,-170 L-90,-260 L-30,-205 Z", "#f8f4ec", '<path d="M-88,-235 L-82,-190 L-50,-205 Z" fill="#ff9aa8"/>', 7)
    o += forma("M100,-170 L90,-260 L30,-205 Z", "#f29a3a", '<path d="M88,-235 L82,-190 L50,-205 Z" fill="#ff9aa8"/>', 7)
    o += E_(-60, -150, 34, 22, "#f29a3a", 0)
    if bravo:
        o += P_("M-70,-130 L-25,-110 M70,-130 L25,-110", w=9) + E_(-42, -95, 10, 14, OL, 0) + E_(42, -95, 10, 14, OL, 0) + P_("M-30,-50 Q0,-70 30,-50", w=7)
    else:
        o += P_("M-62,-100 Q-42,-118 -22,-100 M22,-100 Q42,-118 62,-100", w=8) + P_("M-20,-60 Q-10,-48 0,-60 Q10,-48 20,-60", w=6)
    o += P_("M-60,-70 H-120 M-60,-60 L-115,-45 M60,-70 H120 M60,-60 L115,-45", w=4)
    o += R_(-100, -40, 200, 30, "#3a7ad8", 14, 6) + E_(0, -6, 26, 26, "#f2c94c", 6) + P_("M-12,-6 H12", w=4)
    o += forma("M70,-10 C80,-90 100,-150 120,-170 C150,-180 170,-150 150,-130 C130,-100 120,-60 110,0 Z", "#f8f4ec", "", 7)
    o += R_(-80, 60, 160, 70, "#e5383b", 12, 6) + _txt(0, 108, "SORTE", 36, "#f2c94c", 0)
    return G_(o, x, y, s)


def talisma(x, y, s=1.0, queimando=False, rot=0):
    o = forma("M-70,-170 H70 V170 H-70 Z", "#f4e8c0", '<path d="M30,-170 H70 V170 H30 Z" fill="#e0d0a0"/>', 7)
    o += P_("M-40,-120 H40 M0,-140 V140 M-40,-40 Q0,-80 40,-40 M-40,40 Q0,80 40,40 M-30,110 L30,130", w=8, c="#c0392b")
    o += E_(0, 0, 26, 26, "none", 7)
    if queimando:
        o += forma("M-70,170 C-60,110 -30,140 -20,90 C0,130 20,100 30,70 C40,110 60,120 70,170 Z", "#ff9a3a", '<path d="M-40,170 C-30,130 0,150 10,120 C20,150 40,150 40,170 Z" fill="#ffe07a"/>', 5)
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{o}</g>'


def alien(x, y, s=1.0, c="#7ad06a", bravo=False):
    """alienígena NOSSO: cabeça de gota, antena com bolinha, olho único grande, macacão roxo"""
    o = forma("M-70,40 C-80,160 -60,220 0,220 C60,220 80,160 70,40 Z", "#6a4ac8", '<path d="M20,40 H70 C80,160 60,220 0,220 C40,180 40,100 20,40 Z" fill="#4a2a9a"/>', 7)
    o += forma("M0,-170 C90,-170 120,-60 100,0 C80,60 -80,60 -100,0 C-120,-60 -90,-170 0,-170 Z", c, '<path d="M40,-160 C110,-130 120,-40 100,0 C90,30 60,45 30,50 C80,-10 80,-100 40,-160 Z" fill="#4aa04a"/>', 8)
    o += P_("M0,-170 C10,-220 40,-240 50,-260", w=7) + E_(52, -262, 18, 18, "#f2c94c", 6)
    o += E_(0, -70, 52, 46, "#f8f4ec", 7) + E_(0, -66, 24, 26, "#e5383b" if bravo else OL, 0) + E_(8, -76, 8, 8, "#fff", 0)
    o += P_("M-30,0 Q0,20 30,0" if not bravo else "M-30,10 Q0,-10 30,10", w=7)
    return G_(o, x, y, s)


def disco_voador(x, y, s=1.0, raio=True):
    o = ""
    if raio:
        o += '<path d="M-90,40 L-260,900 H260 L90,40 Z" fill="#c8ff9a" opacity=".28"/>'
    o += forma("M-260,20 C-200,-40 200,-40 260,20 C200,80 -200,80 -260,20 Z", "#a8b4c8", '<path d="M-260,20 C-200,80 200,80 260,20 C200,50 -200,50 -260,20 Z" fill="#7a8498"/>', 8)
    o += forma("M-110,-10 C-100,-110 100,-110 110,-10 Z", "#9af0ff", '<path d="M-60,-70 C-30,-90 10,-90 30,-80" stroke="#fff" stroke-width="10" fill="none"/>', 7)
    o += "".join(E_(xx, 30, 16, 12, c, 5) for xx, c in ((-180, "#f2c94c"), (-90, "#e5566b"), (0, "#5ad07a"), (90, "#f2c94c"), (180, "#e5566b")))
    return G_(o, x, y, s)


def aquario(x, y, s=1.0, quebrado=False):
    o = R_(-200, -150, 400, 300, "#6ad0ff" if not quebrado else "#bfe8ff", 10, 8)
    if not quebrado:
        o += "".join(E_(a, b, 34, 18, c, 5) + forma(f"M{a+30},{b} L{a+60},{b-18} L{a+60},{b+18} Z", c, "", 5) for a, b, c in ((-90, -40, "#f29a3a"), (40, 40, "#e5566b"), (60, -80, "#f2c94c")))
        o += "".join(f'<circle cx="{a}" cy="{b}" r="9" fill="none" stroke="#fff" stroke-width="4"/>' for a, b in ((-140, -100), (-130, -60), (120, 0), (130, -50)))
    else:
        o += P_("M-200,-150 L-40,10 L-120,150 M-40,10 L80,-150 M-40,10 L200,90 M-40,10 L30,150", w=7, c="#f8f4ec")
        o += "".join(f'<path d="M{a},150 q30,60 70,90" stroke="#6ad0ff" stroke-width="22" fill="none" stroke-linecap="round"/>' for a in (-180, -60, 80))
    o += R_(-220, 150, 440, 40, "#5a3a22", 6, 7)
    return G_(o, x, y, s)


def margarita(x, y, s=1.0):
    o = forma("M-110,-120 H110 L10,20 V120 H60 V140 H-60 V120 H-10 V20 Z", "#f2f0a0", '<path d="M-110,-120 H110 L80,-90 H-80 Z" fill="#fff8c0"/>', 7)
    o += E_(80, -130, 34, 34, "#f2d23a", 7) + P_("M60,-150 L100,-110", w=5) + E_(-60, -128, 22, 10, "#f8f4ec", 0)
    return G_(o, x, y, s)


def bilhete(x, y, s=1.0, texto="NÃO PÕE NO BANCO", rot=-6):
    o = R_(-230, -150, 460, 300, "#fff6c8", 6, 7) + "".join(P_(f"M-200,{yy} H200", w=3, c="#c8d8f0") for yy in (-80, -20, 40, 100))
    partes = texto.split(" ")
    l1, l2 = " ".join(partes[:2]), " ".join(partes[2:])
    o += _txt(0, -30, l1, 56, "#c0392b", 0) + _txt(0, 50, l2, 56, "#c0392b", 0) + P_("M-60,110 Q0,130 60,105", w=5, c="#c0392b")
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{o}</g>'


def maleta_dinheiro(x, y, s=1.0):
    o = R_(-200, -110, 400, 240, "#3a2a22", 18, 8) + R_(-60, -150, 120, 50, "none", 16, 8)
    o += "".join(R_(-170 + k * 70, -90, 60, 200, "#5ad07a", 4, 5) + _txt(-140 + k * 70, 20, "$", 50, "#2a7a3a", 0) for k in range(5))
    return G_(o, x, y, s)


def furacao(x, y, s=1.0, giro=0):
    """furacão visto de cima: espiral de nuvem com olho"""
    o = '<circle cx="0" cy="0" r="330" fill="#ffffff" opacity=".10"/>'
    for k in range(4):
        a = giro + k * 90
        o += f'<g transform="rotate({a})"><path d="M0,-40 C120,-60 240,40 230,200 C220,280 160,320 90,330 C170,260 180,140 110,60 C60,10 20,-20 0,-40 Z" fill="#f4f8ff" stroke="{OL}" stroke-width="6" opacity=".95"/></g>'
    o += '<circle cx="0" cy="0" r="120" fill="#eef4ff" stroke="#1e2a3a" stroke-width="6"/>'
    o += '<circle cx="0" cy="0" r="46" fill="#1a3a6a" stroke="#1e2a3a" stroke-width="6"/>'
    return G_(o, x, y, s)


def telhado_voando(x, y, s=1.0, rot=-20):
    o = forma("M-220,40 L0,-90 L220,40 Z", "#c8502a", "".join(f'<path d="M{-200+k*50},{30-(k if k<5 else 9-k)*10} l40,0" stroke="#8a2a1a" stroke-width="6"/>' for k in range(9)), 8)
    o += R_(-180, 40, 360, 26, "#8a5a36", 4, 7)
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{o}</g>'


# ---------------- cenários ----------------
def tunel_assombrado():
    a = _gr("#120e22", "#2a1e4a", -100, 1300) + estrelas(40, 13, 500) + lua(860, 260, 60)
    mato = forma("M-300,1300 C-100,800 200,700 300,820 C400,640 700,640 820,820 C940,700 1200,780 1400,1300 Z", "#1e3a2a", '<path d="M-300,1300 C200,1100 800,1150 1400,1300 Z" fill="#14281e"/>', 6)
    arco = forma("M80,1320 V820 C80,460 1000,460 1000,820 V1320 Z", "#6a6a7a", "".join(R_(80 + k * 115, 700 + ((k % 2) * 40), 110, 60, "#5a5a6a", 4, 4) for k in range(8)), 8)
    boca = forma("M220,1320 V860 C220,600 860,600 860,860 V1320 Z", "#06040c", '<ellipse cx="540" cy="1100" rx="200" ry="260" fill="#3a2a6a" opacity=".35"/>', 7)
    placa = R_(380, 560, 320, 90, "#e8dcc0", 8, 6) + _txt(540, 622, "TÚNEL", 54, "#8a2a2a", 0)
    nevoa = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="40" fill="#c8bcf0" opacity=".18"/>' for x, y, rx in ((200, 1360, 300), (700, 1400, 360), (1000, 1340, 220)))
    ch = R_(-320, 1300, 1720, 900, "#2a2a34", 0, 0) + "".join(R_(x, 1480, 160, 18, "#e8dc8a", 4, 0) for x in range(-200, 1300, 300)) + nevoa
    return Cen([(a, .05, None), (mato, .3, None), (arco + boca + placa, .7, None), (ch, 1, None)], "")


def predio_ovni(ovni=True):
    a = _gr("#0e1a3a", "#3a2a6a", -100, 1300) + estrelas(70, 21, 900)
    if ovni:
        a += disco_voador(540, 300, .9)
    fundo = _linha(17, ["#2a2a4a", "#34345a"], 1150, 200, 420, True)
    pr = R_(160, 560, 760, 760, "#7a7a8a", 0, 8) + "".join(R_(220 + (k % 5) * 140, 620 + (k // 5) * 150, 90, 90, "#1a1a2a" if (k * 7) % 3 else "#3a3a24", 4, 6) for k in range(20))
    pr += "".join(P_(f"M{220 + (k % 5) * 140},{620 + (k // 5) * 150} l90,90", w=5, c="#5a5a6a") for k in range(0, 20, 3))
    pr += R_(380, 480, 320, 90, "#c8c0b0", 6, 6) + _txt(540, 540, "HOSPITAL", 48, "#5a5a6a", 0)
    ch = R_(-320, 1320, 1720, 900, "#2a3a2a", 0, 0) + capim(1330, "#3a5a3a", 18, 4)
    return Cen([(a, .05, None), (fundo, .3, None), (pr, .7, None), (ch, 1, None)], "")


def set_tv(gravando=True):
    a = _gr("#1a1a24", "#3a3a4a", -100, 1300)
    luzes = "".join(f'<path d="M{x},-50 L{x-200},1300 H{x+200} Z" fill="#fff4c8" opacity=".08"/>' + R_(x - 60, -40, 120, 90, "#2a2a30", 10, 6) for x in (200, 540, 880))
    cen = R_(80, 500, 920, 760, "#e8c8a0", 0, 8) + R_(140, 560, 300, 360, "#9ad6ff", 6, 7) + P_("M290,560 V920 M140,740 H440", w=6)
    cen += R_(560, 700, 360, 200, "#c0392b", 30, 7) + R_(560, 860, 360, 60, "#8a2a1e", 20, 7)
    cen += (R_(700, 380, 300, 90, "#e5383b", 12, 6) + _txt(850, 440, "GRAVANDO", 44, "#fff", 0)) if gravando else ""
    cam = forma("M60,1150 h220 v140 h-220 Z", "#2a2a30", '<circle cx="320" cy="1220" r="50" fill="#4a4a5a" stroke="#1e1e24" stroke-width="7"/>', 7) + P_("M170,1290 L100,1500 M170,1290 L240,1500 M170,1290 V1500", w=10)
    ch = R_(-320, 1300, 1720, 900, "#4a4038", 0, 0) + "".join(P_(f"M{x},1300 L{x-80},1920", w=4, c="#3a3028") for x in range(-200, 1400, 200))
    return Cen([(a + luzes, .05, None), (cen, .5, None), (cam + ch, 1, None)], "")


def bar_noturno(fogo=False, aquario_ok=True):
    """bar NOSSO depois do expediente: balcão de madeira, garrafas, letreiro de néon BAR, aquário na parede"""
    a = _gr("#2a1a1a", "#5a2a2a", -100, 1300) if not fogo else _gr("#5a1a0a", "#c8501a", -100, 1300)
    par = R_(-320, 300, 1720, 1000, "#6a3a2a", 0, 0) + "".join(P_(f"M{x},300 V1300", w=4, c="#5a2a1e") for x in range(-200, 1400, 120))
    neon = R_(660, 700, 300, 140, "#1a0e14", 16, 6) + _txt(810, 798, "BAR", 90, "#ff7ac8", 0)
    est = R_(560, 380, 460, 20, "#3a2214", 4, 6) + R_(560, 560, 460, 20, "#3a2214", 4, 6)
    est += "".join(R_(580 + k * 52, 300 + (k % 2) * 10, 30, 80 - (k % 2) * 10, c, 8, 5) for k, c in enumerate(["#5ad07a", "#f2c94c", "#e5566b", "#6ad0ff", "#f29a3a", "#c08aff", "#5ad07a", "#f2c94c"]))
    est += "".join(R_(580 + k * 52, 480 + (k % 2) * 10, 30, 80 - (k % 2) * 10, c, 8, 5) for k, c in enumerate(["#e5566b", "#6ad0ff", "#f29a3a", "#5ad07a", "#f2c94c", "#c08aff", "#e5566b", "#6ad0ff"]))
    aq = aquario(270, 760, .9, quebrado=not aquario_ok)
    bal = R_(-320, 1020, 1720, 70, "#8a5a36", 8, 8) + R_(-320, 1090, 1720, 260, "#6a3a22", 0, 8) + "".join(R_(x, 1120, 200, 200, "#5a2e1a", 8, 5) for x in range(-260, 1300, 260))
    ch = R_(-320, 1350, 1720, 900, "#3a2a22", 0, 0) + "".join(R_(x, 1350 + (x // 10 % 2) * 0, 120, 900, "#4a3428" if (x // 120) % 2 else "#3a2a22", 0, 0) for x in range(-320, 1400, 120))
    if fogo:
        ch += "".join(forma(f"M{x-90},1360 C{x-80},1240 {x-20},1280 {x},1160 C{x+30},1260 {x+70},1240 {x+90},1360 Z", "#ff8a2a", f'<path d="M{x-50},1360 C{x-40},1290 {x},1300 {x+10},1250 C{x+30},1300 {x+50},1300 {x+50},1360 Z" fill="#ffe07a"/>', 5) for x in (60, 420, 860))
    return Cen([(a, .05, None), (par + neon + est + aq, .55, None), (bal + ch, 1, None)], "")


def orla_tempestade(forca=1.0):
    """orla carioca NOSSA em tempestade: céu escuro, mar alto, calçadão de ondas, coqueiros dobrados"""
    a = _gr("#1a2230", "#4a5a6a", -100, 1200) + "".join(nuvem(x, y, s, "#5a6474") for x, y, s in ((200, 260, 1.3), (700, 200, 1.5), (1000, 380, 1.1)))
    a += P_("M700,250 L640,480 L700,470 L620,720", w=10, c="#fff6a0") if forca > .5 else ""
    morro = forma("M-300,980 C-100,640 160,600 320,820 C440,680 620,700 760,860 C900,700 1140,720 1400,940 V1300 H-300 Z", "#2a4a3a", "", 6)
    pr = "".join(predio(x, w, h, c, 1240, True, 30 + i) for i, (x, w, h, c) in enumerate([(-120, 200, 600, "#8a8478"), (100, 180, 480, "#9a9488"), (300, 220, 660, "#7a8088"), (540, 190, 520, "#948c84"), (750, 230, 620, "#88849a"), (1000, 180, 500, "#9a9488")]))
    k = 40 * forca
    coq = "".join(f'<g transform="translate({x},1300)"><path d="M0,0 C{k*.6},-120 {k},-260 {k*1.6},-360" stroke="#6a4a2a" stroke-width="20" fill="none" stroke-linecap="round"/>' +
                  "".join(f'<path d="M{k*1.6},-360 q{60+k*2},{-30+j*30} {140+k*2},{20+j*40}" stroke="#2a6a3a" stroke-width="16" fill="none" stroke-linecap="round"/>' for j in range(4)) + '</g>' for x in (120, 880))
    calc = R_(-320, 1260, 1720, 140, "#f4f0e8", 0, 0) + "".join(f'<path d="M{x},1300 q40,-40 80,0 t80,0" stroke="#1e1e24" stroke-width="16" fill="none"/>' for x in range(-320, 1400, 160)) + \
        "".join(f'<path d="M{x},1360 q40,-40 80,0 t80,0" stroke="#1e1e24" stroke-width="16" fill="none"/>' for x in range(-240, 1400, 160))
    mar = _gr("#2a4a6a", "#0e1e3a", 1400, 2100) + "".join(f'<path d="M{x},{1420 + (x // 7) % 60} q60,{-60 - 80 * forca} 130,0" stroke="#e8f4ff" stroke-width="14" fill="none" stroke-linecap="round"/>' for x in range(-300, 1400, 170))
    if forca > .8:
        mar += forma(f"M-300,1500 C0,{1400 - 260 * forca} 300,{1380 - 300 * forca} 600,1400 C700,1300 800,1350 900,1460 C1100,1380 1300,1420 1400,1500 V2100 H-300 Z", "#3a6a9a", '<path d="M-300,1520 C200,1460 700,1480 1400,1540" stroke="#e8f4ff" stroke-width="14" fill="none"/>', 6)
    return Cen([(a, .05, None), (morro, .25, None), (pr + coq, .6, None), (calc + mar, 1, None)], "")


def satelite_sul(giro=0, perto=False):
    """vista do espaço: litoral do Sul do Brasil (verde), oceano e o furacão chegando"""
    a = _gr("#0a1a3a", "#1a4a7a", -100, 2100)
    terra = forma("M-300,-100 H520 C480,200 560,420 470,640 C420,780 460,1000 360,1200 C300,1400 220,1600 120,2100 H-300 Z", "#3a8a4a",
                  '<path d="M-300,400 C0,500 200,450 380,600" stroke="#2a6a3a" stroke-width="12" fill="none"/><path d="M-300,1100 C0,1100 150,1150 300,1250" stroke="#2a6a3a" stroke-width="12" fill="none"/>', 7)
    nomes = _txt(200, 560, "SC", 70, "#f8f4ec", 6) + _txt(140, 1320, "RS", 70, "#f8f4ec", 6) + _txt(820, 300, "OCEANO", 50, "#9ad6ff", 0)
    f = furacao(780 if not perto else 600, 1000 if not perto else 900, .9 if not perto else 1.3, giro)
    return Cen([(a, .05, None), (terra + nomes, .5, None), (f, 1, None)], "")


def mascara_dentes(x, y, s=1.0):
    """máscara NOSSA do modo turbo: meia-máscara escura com dentes brancos e risco vermelho"""
    o = forma("M-150,-60 C-120,-110 120,-110 150,-60 C170,20 120,110 0,120 C-120,110 -170,20 -150,-60 Z", "#2a2440", '<path d="M60,-100 C130,-80 170,0 120,80 C150,0 130,-60 60,-100 Z" fill="#1a1428"/>', 8)
    o += "".join(forma(f"M{-110+k*37},-10 l18,44 l18,-44 Z", "#f8f4ec", "", 4) for k in range(6))
    o += "".join(forma(f"M{-100+k*37},70 l18,-40 l18,40 Z", "#f8f4ec", "", 4) for k in range(6))
    o += P_("M-140,-40 L-80,-70 M140,-40 L80,-70", w=8, c="#e5383b")
    return G_(o, x, y, s)
