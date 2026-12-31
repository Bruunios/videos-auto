"""Cenários e objetos novos (31/12, tarde) — desenhos ORIGINAIS, em camadas (Cen).
Filme em Minutos (gigante que junta seis pedras — versão NOSSA, "descubra qual é"): penhasco no planeta de céu laranja,
campo de batalha na floresta, cabana do nascer do sol, espaço com nave quebrada. Objetos: luva com pedras (nossa: prata
com detalhes verde-água), as seis pedras em órbita, machado do trovão, poeira (gente virando pó), raio dos dedos.
ImaginaSó (raios na virada): praia de Copacabana em tempestade à meia-noite com multidão de branco, Cristo na tempestade.
Objetos: raio animado, termômetro, nuvem de tempestade.
Studio Anime Flash (jogo onde quem morre morre de verdade — versão NOSSA): castelo flutuante de 100 andares, praça do
primeiro andar, sala do chefe, quarto de hospital. Objetos: capacete de realidade virtual, barra de vida, janela do sistema,
botão de sair, espada, manto gigante sem rosto no céu."""
import math, random
import bg44 as _b44
globals().update({k: v for k, v in vars(_b44).items() if not k.startswith('__')})
from bichos import OL, P_, E_, G_, forma, esc

W, H = 1080, 1920
_T = lambda x, y, t, fs=40, c="#2b2833", a="middle", w=800: f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Poppins" font-weight="{w}" font-size="{fs}" fill="{c}">{t}</text>'
sin, cos, pi = math.sin, math.cos, math.pi
PEDRAS = ["#3a7aff", "#ff3a3a", "#ffd23a", "#ff8a1e", "#2ad07a", "#b05aff"]  # espaço, realidade, mente, alma, tempo, poder


# ================================ FILMES ================================
def pedra(x, y, s=1.0, c="#3a7aff", t=0.0):
    pul = 1 + .08 * sin(t * 6 + x)
    o = "".join(f'<circle cx="0" cy="0" r="{r*pul:.0f}" fill="{c}" opacity="{a}"/>' for r, a in ((110, .12), (78, .2), (56, .3)))
    o += forma("M0,-52 L40,-16 L30,44 L-30,44 L-40,-16 Z", c, '<path d="M0,-52 L0,44 M-40,-16 L30,44 M40,-16 L-30,44" stroke="#fff" stroke-width="3" opacity=".4" fill="none"/>', 6)
    o += '<path d="M-18,-26 L-6,-38" stroke="#fff" stroke-width="7" stroke-linecap="round" opacity=".85"/>'
    return G_(o, x, y, s)


def seis_pedras(x, y, s=1.0, t=0.0, n=6, r=260):
    """as seis pedras girando em círculo (n acesas)."""
    o = f'<circle cx="0" cy="0" r="{r}" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="14 18" opacity=".35"/>'
    for i in range(6):
        a = t * .9 + i * 2 * pi / 6
        o += pedra(r * cos(a), r * sin(a), .9, PEDRAS[i] if i < n else "#5a5a66", t) if i < n else G_(E_(0, 0, 30, 30, "#3a3a44", 5, e='opacity=".6"'), r * cos(a), r * sin(a))
    return G_(o, x, y, s)


def luva(x, y, s=1.0, t=0.0, n=6, estalo=False):
    """luva NOSSA: prata com placas verde-água, n pedras encaixadas; estalo=True: dedos juntos + clarão."""
    g = 6 * sin(t * 3)
    o = forma("M-150,260 L-160,40 C-170,-40 -120,-80 -80,-70 L80,-70 C130,-80 170,-30 160,60 L150,260 Z", "#c8ccd8", '<path d="M-150,200 H150" stroke="#2ad0b0" stroke-width="18"/>', 8)
    dedos = [(-120, -70), (-50, -90), (20, -90), (90, -70)]
    for i, (dx, dy) in enumerate(dedos):
        h = 120 if estalo and i in (1, 2) else 200
        o += forma(f"M{dx-30},{dy} L{dx-30},{dy-h} C{dx-30},{dy-h-40} {dx+30},{dy-h-40} {dx+30},{dy-h} L{dx+30},{dy} Z", "#d8dce6", f'<path d="M{dx-30},{dy-h//2} H{dx+30}" stroke="#8a90a0" stroke-width="5"/>', 7)
    o += forma("M150,60 C230,20 270,-40 250,-90 C230,-120 190,-100 180,-60 L150,0 Z", "#d8dce6", "", 7)
    pos = [(-120, -230), (-50, -250), (20, -250), (90, -230), (215, -60), (0, 60)]
    for i in range(min(n, 6)):
        px, py = pos[i]
        if estalo and i in (1, 2): py += 80
        o += pedra(px, py, .42 if i < 5 else .75, PEDRAS[i], t)
    if estalo:
        o += "".join(f'<circle cx="-15" cy="-180" r="{r}" fill="#fff" opacity="{a}"/>' for r, a in ((260, .15), (160, .3), (80, .6)))
    return G_(o, x, y + g, s)


def machado(x, y, s=1.0, rot=0, t=0.0):
    """machado NOSSO com raio: cabo de madeira clara, lâmina dupla prateada com runas verde-água."""
    o = R_(-16, -40, 32, 420, "#c89a5a", 10, 6) + R_(-22, 300, 44, 40, "#7a5a3a", 8, 6)
    o += forma("M0,-60 C-80,-140 -200,-120 -230,-20 C-200,40 -80,40 0,0 Z", "#d8dce6", '<path d="M-60,-60 L-140,-40 M-60,-20 L-140,-10" stroke="#2ad0b0" stroke-width="7"/>', 7)
    o += forma("M0,-60 C50,-110 120,-110 140,-50 C120,0 50,0 0,0 Z", "#c8ccd8", "", 7)
    fl = .5 + .5 * abs(sin(t * 17))
    o += P_("M-240,-160 L-200,-100 L-240,-90 L-190,-10", w=9, c="#bfe8ff", x=f'opacity="{fl:.2f}"')
    return G_(o, x, y, s, rot)


def poeira(x, y, s=1.0, t=0.0, c="#8a7a6a", seed=2):
    """silhueta virando pó: pedacinhos subindo e sumindo para a direita."""
    r = random.Random(seed); o = ""
    k = min(1.0, t * .7)
    o += G_(forma("M-60,0 L-70,-200 C-70,-260 -40,-280 0,-280 C40,-280 70,-260 70,-200 L60,0 Z", c, "", 0) + E_(0, -330, 55, 60, c, 0), 0, 0, 1) if k < .9 else ""
    o = f'<g opacity="{max(0, 1-k):.2f}">{o}</g>'
    for i in range(70):
        sx, sy = r.uniform(-70, 70), r.uniform(-390, 0)
        d = k * r.uniform(150, 520)
        o += f'<rect x="{sx + d:.0f}" y="{sy - d*.6:.0f}" width="{r.choice((10,14,18))}" height="{r.choice((10,14))}" fill="{c}" opacity="{max(0, 1 - k*r.uniform(.6,1.3)):.2f}" transform="rotate({d:.0f} {sx+d:.0f} {sy-d*.6:.0f})"/>'
    return G_(o, x, y, s)


def penhasco():
    """planeta NOSSO de céu laranja e verde-água: pico de pedra, penhasco, névoa embaixo."""
    a = _gr("#1e3a4a", "#f2a05a", -100, 1300, "#c8706a") + estrelas(30, 5, 600) + solz(820, 520, 60, "#ffe0a0")
    fu = "".join(forma(f"M{x},1300 L{x+90},{700-h} L{x+200},1300 Z", "#3a3a4a", "", 0) for x, h in ((-120, 0), (150, 140), (700, 60), (920, 180)))
    pico = forma("M380,1300 L470,420 L520,380 L580,430 L660,1300 Z", "#4a4250", '<path d="M520,380 L540,1300" stroke="#000" stroke-width="10" opacity=".15"/>', 7)
    nev = "".join(E_(x, y, 380, 60, "#fff", 0, e='opacity=".18"') for x, y in ((200, 1350), (800, 1420), (500, 1480)))
    borda = forma("M-320,1400 L560,1380 L640,1460 L620,2100 H-320 Z", "#5a5060", '<path d="M560,1380 L640,1460" stroke="#000" stroke-width="10" opacity=".2"/>', 7)
    vaz = R_(640, 1460, 800, 700, "#2a2a3a", 0, 0) + "".join(E_(900, 1500 + k * 100, 260, 40, "#fff", 0, e='opacity=".1"') for k in range(5))
    return Cen([(a, .05, None), (fu, .25, None), (pico + nev, .55, None), (vaz + borda, 1, None)], "")


def campo_batalha():
    """campo aberto NOSSO na beira da floresta, com uma redoma azul ao fundo e poeira de batalha."""
    a = _gr("#6a8ab0", "#e8d8b0", -100, 1300)
    fl = "".join(E_(x, 1100, 140, 200, "#2a5a3a", 6) for x in range(-100, 1250, 170))
    dom = '<path d="M80,1120 A460,360 0 0 1 1000,1120" fill="#6ad0ff" opacity=".25" stroke="#bfe8ff" stroke-width="8"/>'
    ch = R_(-320, 1200, 1720, 900, "#8a9a4a", 0, 0) + "".join(E_(x, 1260 + (x * 7) % 200, 70, 22, "#c8b88a", 0, e='opacity=".55"') for x in range(-200, 1300, 140))
    return Cen([(a, .05, None), (fl + dom, .4, None), (ch, 1, None)], "")


def cabana_nascer():
    """cabana simples NOSSA num morro verde, sol nascendo grande no horizonte, plantação."""
    a = _gr("#f2a05a", "#ffe8b0", -100, 1200, "#ffc87a") + solz(700, 1020, 150, "#ffd27a")
    mo = forma("M-320,1180 C0,1040 300,1020 560,1120 C800,1040 1100,1060 1400,1160 V1400 H-320 Z", "#6a9a5a", "", 6)
    cab = G_(R_(-150, -200, 300, 200, "#a8784a", 6, 7) + forma("M-190,-190 L0,-330 L190,-190 Z", "#7a4a2a", "", 7) + R_(-40, -110, 80, 110, "#4a2e1e", 6, 6) + R_(70, -160, 60, 50, "#ffe08a", 6, 5), 300, 1320, 1.0)
    pl = R_(-320, 1300, 1720, 800, "#8aaa4a", 0, 0) + "".join(P_(f"M{x},1360 V1900", w=8, c="#6a8a3a") for x in range(-260, 1340, 90))
    return Cen([(a, .05, None), (mo, .4, None), (pl + cab, 1, None)], "")


# ================================ CURIOSIDADES ================================
def raio(x, y, s=1.0, t=0.0, seed=1, h=900, c="#fff6a0"):
    """raio que pisca (aparece e some algumas vezes); y = ponto de cima."""
    r = random.Random(seed); pts = [(0, 0)]; cy = 0
    while cy < h:
        cy += r.uniform(70, 140); pts.append((r.uniform(-90, 90), cy))
    d = "M" + " L".join(f"{px:.0f},{py:.0f}" for px, py in pts)
    ram = ""
    for i in (2, 4):
        if i < len(pts):
            bx, by = pts[i]; ram += P_(f"M{bx:.0f},{by:.0f} L{bx+r.uniform(60,140):.0f},{by+90:.0f} L{bx+r.uniform(90,200):.0f},{by+200:.0f}", w=7, c=c)
    fl = 1.0 if (t * 9) % 3 < 2.2 else .25
    o = P_(d, w=34, c="#fff", x='opacity=".25"') + P_(d, w=14, c=c) + P_(d, w=5, c="#fff") + ram
    o += f'<circle cx="{pts[-1][0]:.0f}" cy="{pts[-1][1]:.0f}" r="110" fill="#fff6a0" opacity=".35"/>'
    return f'<g opacity="{fl}">' + G_(o, x, y, s) + '</g>'


def nuvem_tempestade(x, y, s=1.0, t=0.0):
    b = 10 * sin(t * 2)
    o = "".join(E_(dx, dy, rx, ry, "#3a4256", 6) for dx, dy, rx, ry in ((-180, 20, 150, 90), (0, -30, 190, 120), (190, 20, 160, 90), (0, 60, 300, 70)))
    o += "".join(P_(f"M{dx},{110} l-20,60", w=6, c="#8ab0e0") for dx in range(-240, 260, 60))
    return G_(o, x + b, y, s)


def termometro(x, y, s=1.0, k=1.0, c="#e5383b"):
    o = R_(-40, -420, 80, 440, "#f8f4ec", 40, 7) + E_(0, 40, 75, 75, c, 7)
    o += R_(-18, int(-400 + 400 * (1 - k)), 36, int(420 * k), c, 18, 0)
    o += "".join(P_(f"M40,{-380 + i*70} h30", w=5) for i in range(6))
    return G_(o, x, y, s)


def copacabana_tempestade(raios=True):
    """Copacabana NOSSA à meia-noite em tempestade: prédios, morro, mar escuro, calçadão de ondas, multidão de branco."""
    a = _gr("#0a0e1e", "#2a3050", -100, 1100) + "".join(E_(x, y, rx, 80, "#2a3046", 0) for x, y, rx in ((100, 200, 300), (600, 160, 380), (1000, 260, 280)))
    if raios:
        a += P_("M820,120 L770,330 L830,320 L760,560", w=10, c="#fff6a0") + '<rect x="-300" y="-100" width="1680" height="1200" fill="#bfd0ff" opacity=".06"/>'
    morro = forma("M-300,980 C-100,700 120,640 300,820 L420,980 Z", "#1a2a2a", "", 6) + forma("M760,980 C860,760 1000,700 1400,880 V980 Z", "#1a2a2a", "", 6)
    pr = "".join(predio(x, w, h, c, 1040, True, 50 + i) for i, (x, w, h, c) in enumerate([(-60, 170, 360, "#3a3a52"), (120, 150, 440, "#44445e"), (290, 190, 320, "#3a3a52"), (500, 160, 400, "#44445e"), (680, 200, 350, "#3a3a52"), (900, 170, 420, "#44445e")]))
    mar = R_(-320, 1040, 1720, 240, "#1a2440", 0, 0) + _ondas(1050, 1260, "#6a7ab0", 15, 18, .6)
    are = R_(-320, 1260, 1720, 800, "#b8a888", 0, 0)
    cal = "".join(P_(f"M{x},1600 q40,-40 80,0 t80,0", w=10, c="#2b2833") for x in range(-300, 1400, 160))
    gente = ""
    rr = random.Random(7)
    for i in range(36):
        gx, gy = rr.uniform(-60, 1140), rr.uniform(1300, 1420); sc = .5 + (gy - 1300) / 400
        gente += G_(E_(0, -110, 22, 24, "#e8c8a8", 4) + forma("M-30,0 L-26,-86 C-20,-96 20,-96 26,-86 L30,0 Z", "#f4f0e8", "", 4), gx, gy, sc)
    return Cen([(a, .05, None), (morro, .2, None), (pr, .35, None), (mar, .6, "mar"), (are + gente + cal, 1, None)], "")


# ================================ ANIME ================================
def castelo_flutuante(t="day"):
    """castelo NOSSO de cem andares flutuando no céu: discos empilhados que afinam pra cima, nuvens embaixo."""
    n = t == "night"
    a = _gr("#1e2450", "#6a5aa8", -100, 2020) + estrelas(70) if n else _gr("#6ab0ff", "#e8f4ff", -100, 2020) + solz(880, 260, 60)
    cas = ""
    for i in range(10):
        w = 760 - i * 62; y = 1300 - i * 105
        cas += E_(540, y, w / 2, 38, "#8a8aa0" if i % 2 else "#9a9ab0", 6) + R_(540 - w / 2, y - 80, w, 80, "#7a7a90" if i % 2 else "#8a8aa4", 0, 6)
        cas += "".join(R_(540 - w / 2 + 30 + k * 70, y - 60, 22, 34, "#ffe08a" if n else "#3a3a5a", 6, 3) for k in range(int((w - 60) / 70)))
    cas += forma("M540,120 L500,250 H580 Z", "#7a7a90", "", 6)
    cas += "".join(P_(f"M{x},1340 q10,90 -10,200", w=8, c="#6a6a80") for x in (260, 400, 680, 820))
    nuv = "".join(nuvem(x, y, s, "#ffffff" if not n else "#8a8ab0", .9) for x, y, s in ((120, 1500, 1.6), (560, 1600, 2.0), (960, 1480, 1.5), (300, 1750, 1.8), (850, 1760, 1.7)))
    return Cen([(a, .05, None), (cas, .45, None), (nuv, 1, None)], "")


def praca_inicial():
    """praça NOSSA do primeiro andar: chão de pedra, relógio-torre, portões, céu vermelho do aviso."""
    a = _gr("#5a1e2a", "#e5683a", -100, 1200)
    a += "".join(R_(x, y, 120, 70, "#ff3a3a", 4, 4, .35) for x, y in ((80, 200), (300, 120), (560, 220), (800, 140), (420, 400), (900, 380), (150, 520)))
    tor = R_(440, 420, 200, 820, "#8a7a6a", 0, 7) + E_(540, 560, 70, 70, "#f4f0e4", 7) + P_("M540,560 L540,510 M540,560 L580,580", w=7) + forma("M420,420 L540,300 L660,420 Z", "#5a3a3a", "", 7)
    cas = "".join(predio(x, w, h, "#9a8a7a", 1240, False, 70 + x) for x, w, h in ((-100, 260, 420), (150, 220, 300), (700, 220, 340), (920, 260, 440)))
    ch = R_(-320, 1240, 1720, 900, "#a8a090", 0, 0) + "".join(R_(x + (50 if (y // 90) % 2 else 0), y, 100, 90, "#b8b0a0", 4, 3) for y in range(1250, 2000, 90) for x in range(-300, 1400, 100))
    return Cen([(a, .05, None), (cas + tor, .5, None), (ch, 1, None)], "")


def sala_chefe():
    """arena NOSSA do chefe: salão de pedra escura, tochas verde-água, porta gigante."""
    a = _gr("#141420", "#2a2a3a")
    pa = "".join(R_(x, 0, 160, 1300, "#2a2a3e", 0, 6) for x in range(-120, 1200, 260))
    to = "".join(E_(x, 520, 30, 50, "#2ad0b0", 0, e='opacity=".9"') + f'<circle cx="{x}" cy="520" r="120" fill="#2ad0b0" opacity=".12"/>' + R_(x - 14, 560, 28, 80, "#5a4a3a", 4, 5) for x in (40, 300, 560, 820, 1080))
    po = forma("M340,1240 V700 C340,560 740,560 740,700 V1240 Z", "#3a2a2a", '<path d="M540,620 V1240" stroke="#000" stroke-width="10" opacity=".4"/>', 8)
    ch = R_(-320, 1240, 1720, 900, "#2e2e3a", 0, 0) + "".join(P_(f"M{x},1240 L{540 + (x-540)*2.2:.0f},2000", w=4, c="#4a4a5a") for x in range(-200, 1300, 160))
    return Cen([(a, .05, None), (pa + po, .5, None), (to + ch, 1, None)], "")


def quarto_hospital():
    """quarto de hospital NOSSO: janela com céu de inverno, cama branca, monitor, cortina verde-água."""
    a = R_(-320, -100, 1720, 1440, "#dfe8ea", 0, 0)
    ja = R_(620, 300, 360, 420, "#bfe2ff", 10, 8) + P_("M800,300 V720 M620,510 H980", w=8) + nuvem(760, 420, .6)
    co = forma("M100,200 C140,500 60,800 120,1240 H-320 V200 Z", "#7ad8c8", '<path d="M0,200 C30,600 -20,900 20,1240" stroke="#5ab8a8" stroke-width="8" fill="none"/>', 6)
    mon = G_(R_(-110, -90, 220, 160, "#2a2e3a", 14, 7) + P_("M-90,0 H-40 L-20,-50 L10,50 L30,0 H90", w=6, c="#5aff9a") + R_(-10, 70, 20, 160, "#8a90a0", 0, 5), 900, 900)
    ch = R_(-320, 1240, 1720, 900, "#c8d0d4", 0, 0) + _linha(3, ["#bcc4c8", "#d4dce0"], 1300, 180, 240)
    cama = R_(160, 1080, 680, 120, "#f8f8f8", 20, 7) + R_(160, 1180, 680, 40, "#8a90a0", 10, 6) + R_(180, 1040, 200, 70, "#ffffff", 30, 6)
    return Cen([(a + ja + co, .3, None), (mon, .7, None), (ch + cama, 1, None)], "")


def capacete(x, y, s=1.0, t=0.0, liga=True):
    """capacete NOSSO de realidade virtual: casco grafite, viseira verde-água que acende."""
    gl = .55 + .45 * abs(sin(t * 3)) if liga else .1
    o = forma("M-230,60 C-250,-200 -120,-290 0,-290 C120,-290 250,-200 230,60 L200,120 H-200 Z", "#3a3e4a", '<path d="M-180,-160 C-100,-240 100,-240 180,-160" stroke="#5a5e6a" stroke-width="14" fill="none"/>', 8)
    o += forma("M-210,-40 C-120,-90 120,-90 210,-40 L200,60 C120,30 -120,30 -200,60 Z", "#2ad0b0", f'<rect x="-300" y="-100" width="600" height="200" fill="#fff" opacity="{gl*.35:.2f}"/>', 7)
    o += f'<circle cx="0" cy="-10" r="300" fill="#2ad0b0" opacity="{gl*.12:.2f}"/>'
    o += R_(-60, 110, 120, 30, "#2a2e3a", 6, 5) + E_(150, -200, 14, 14, "#5aff9a" if liga else "#555", 0)
    return G_(o, x, y, s)


def barra_vida(x, y, s=1.0, k=1.0, nome="", c=None):
    """barra de vida estilo jogo: verde > amarelo > vermelho conforme k."""
    cor = c or ("#5ad07a" if k > .5 else "#ffd23a" if k > .2 else "#e5383b")
    o = R_(-300, -40, 600, 80, "#2a2a34", 20, 7) + (R_(-288, -28, int(576 * max(k, 0)), 56, cor, 14, 0) if k > 0 else "")
    o += R_(-288, -28, 576, 20, "#fff", 10, 0, .18)
    if nome: o += _T(-300, -60, nome, 40, "#f8f4ec", "start")
    return G_(o, x, y, s)


def janela_sistema(x, y, s=1.0, linhas=("AVISO",), c="#2ad0b0", t=0.0):
    """janela de mensagem do jogo: painel translúcido com borda que brilha."""
    h = 130 + 95 * len(linhas)
    gl = .6 + .4 * abs(sin(t * 4))
    o = R_(-400, -h / 2, 800, h, "#0e1a2a", 24, 0, .88) + f'<rect x="-400" y="{-h/2}" width="800" height="{h}" rx="24" fill="none" stroke="{c}" stroke-width="10" opacity="{gl:.2f}"/>'
    o += R_(-400, -h / 2, 800, 50, c, 24, 0, .4)
    o += "".join(_T(0, -h / 2 + 150 + i * 95, l, 96 if i == 0 else 80, "#f8f4ec") for i, l in enumerate(linhas))
    return G_(o, x, y, s)


def botao_sair(x, y, s=1.0, k=1.0):
    """botão SAIR que some (k = opacidade)."""
    o = R_(-220, -70, 440, 140, "#e5383b", 30, 8) + _T(0, 22, "SAIR", 72, "#fff")
    return f'<g opacity="{max(0, min(1, k)):.2f}">' + G_(o, x, y, s) + '</g>'


def espada(x, y, s=1.0, rot=0, c="#d8dce6", t=0.0):
    o = forma("M-14,-520 L0,-580 L14,-520 L14,0 L-14,0 Z", c, '<path d="M0,-560 V0" stroke="#fff" stroke-width="4" opacity=".6"/>', 6)
    o += R_(-80, 0, 160, 26, "#3a3e4a", 10, 6) + R_(-14, 26, 28, 120, "#2a2e3a", 8, 6) + E_(0, 160, 22, 22, "#2ad0b0", 5)
    return G_(o, x, y, s, rot + 4 * sin(t * 5))


def manto_gigante(x, y, s=1.0, t=0.0):
    """figura gigante NOSSA no céu: manto vermelho-vinho com capuz, SEM rosto (vazio escuro), mãos brancas."""
    b = 12 * sin(t * 1.5)
    o = forma("M-260,500 C-300,200 -220,-160 -120,-300 C-80,-380 80,-380 120,-300 C220,-160 300,200 260,500 C140,460 -140,460 -260,500 Z", "#7a1e2a", '<path d="M-60,-200 C-80,100 -60,300 -40,480 M60,-200 C80,100 60,300 40,480" stroke="#5a121c" stroke-width="12" fill="none"/>', 8)
    o += E_(0, -250, 90, 100, "#140a10", 6)
    o += E_(-250, 160, 50, 40, "#f4f0e8", 6) + E_(250, 160, 50, 40, "#f4f0e8", 6)
    return G_(o, x, y + b, s)
