"""Cenários e objetos novos (01/01/2027, manhã) — desenhos ORIGINAIS, em camadas (Cen).
Filme em Minutos (ilha dos vikings que caçam dragões — versão NOSSA, "descubra qual é"): vila viking na ilha (dia/noite,
com fogo), enseada na floresta, arena de treino com grade, ninho dentro do vulcão, céu acima das nuvens. Objetos: dragão
da noite NOSSO (azul-ardósia, olhos âmbar, rabo com uma aleta só / aleta nova vermelha + sela), dragão-montanha NOSSO
(ferrugem e cinza, chifres enormes), ovelha, lançador de rede (invenção), tocha.
Studio Anime Flash (reino onde todo mundo tem magia, menos ele — versão NOSSA): vila do interior com igreja, torre da
cerimônia com livros flutuando, rua de pedra de noite. Objetos: livro mágico (nosso: capa verde-água com folhas douradas /
capa preta surrada com folhas cinza), espada enorme (nossa: preta com fio prata e runas quebradas), faísca que falha.
ImaginaSó (tornado em Curitiba): céu de tempestade sobre Curitiba (prédios, estufa de vidro, araucárias), rua destruída
da cidadezinha, funil de tornado animado com destroços, placa de alerta."""
import math, random
import bg45 as _b45
globals().update({k: v for k, v in vars(_b45).items() if not k.startswith('__')})
from bichos import OL, P_, E_, G_, forma, esc
from bg33 import Cen, _gr, R_, nuvem, solz, lua, estrelas, arvore, moita, capim, predio

W, H = 1080, 1920
sin, cos, pi = math.sin, math.cos, math.pi


# ================================ FILMES ================================
def _casa_viking(x, y, w=260, h=170, c="#8a5a36", teto="#5a3a22", seed=1, fogo=False):
    o = R_(x, y - h, w, h, c, 6, 7) + "".join(P_(f"M{x+k},{y-h} V{y}", w=4, c=esc(c, .3)) for k in range(30, w, 40))
    o += forma(f"M{x-30},{y-h+10} L{x+w/2},{y-h-130} L{x+w+30},{y-h+10} Z", teto, f'<path d="M{x},{y-h-10} L{x+w/2},{y-h-110} L{x+w},{y-h-10}" stroke="{esc(teto,.3)}" stroke-width="8" fill="none"/>', 7)
    o += P_(f"M{x+w/2-40},{y-h-120} l-30,-50 M{x+w/2+40},{y-h-120} l30,-50", w=10, c="#c8a070")  # vigas cruzadas no topo
    o += R_(x + w / 2 - 34, y - 90, 68, 90, "#3a2616", 8, 6) + R_(x + 24, y - h + 40, 44, 40, "#ffd27a" if not fogo else "#ff8a1e", 6, 5)
    if fogo:
        o += "".join(forma(f"M{x+a},{y-h-20} C{x+a-40},{y-h-120} {x+a+10},{y-h-160} {x+a+20},{y-h-240} C{x+a+50},{y-h-160} {x+a+80},{y-h-110} {x+a+40},{y-h-20} Z", "#ff8a1e", f'<path d="M{x+a+10},{y-h-30} q10,-70 12,-110 q20,50 16,110 Z" fill="#ffd23a"/>', 5) for a in (20, 140))
    return o


def ilha_viking(t="day", fogo=False):
    """vila viking NOSSA numa ilha rochosa: mar gelado, penhascos, casas de madeira com tetos íngremes."""
    n = t == "night"
    a = (_gr("#141a3a", "#3a3a6a", -100, 1200) + estrelas(60, 9, 700) + lua(820, 260, 60)) if n else (_gr("#7ab0d8", "#dff0f8", -100, 1200) + solz(820, 280, 60, "#fff0c0"))
    if fogo:
        a += f'<rect x="-300" y="600" width="1680" height="700" fill="#ff6a2a" opacity=".22"/>'
    mar = R_(-320, 980, 1720, 400, "#2a5a7a" if not n else "#1a2a4a", 0, 0) + "".join(P_(f"M{x},{1020+(x*3)%120} q30,-14 60,0", w=5, c="#bfe2ff" if not n else "#5a7aa8") for x in range(-250, 1300, 130))
    mar += "".join(forma(f"M{x},1000 L{x+60},{820-h} L{x+150},{840-h} L{x+220},1000 Z", "#6a7a84" if not n else "#3a4456", "", 6) for x, h in ((-160, 40), (980, 0)))
    pen = forma("M-320,1120 C-200,960 60,900 300,940 C520,880 820,900 1000,960 C1160,1000 1300,1060 1400,1120 V1400 H-320 Z", "#7a8a7a" if not n else "#3a4a4a", "", 7)
    cas = _casa_viking(-60, 1140, 240, 150, seed=1, fogo=fogo) + _casa_viking(300, 1090, 280, 180, "#9a6a42", seed=2) + _casa_viking(700, 1130, 250, 160, "#7a4e30", seed=3, fogo=fogo)
    cas += "".join(R_(x - 8, 1040, 16, 120, "#5a3a22", 4, 4) + E_(x, 1030, 18, 28, "#ffb03a", 0) + f'<circle cx="{x}" cy="1030" r="70" fill="#ffb03a" opacity=".2"/>' for x in (250, 640, 1000))
    ch = R_(-320, 1240, 1720, 900, "#6a7a5a" if not n else "#34403a", 0, 0) + "".join(R_(x, 1300 + (x * 7) % 300, 120, 40, "#8a8a7a" if not n else "#4a4a4a", 18, 4) for x in range(-260, 1300, 230))
    ch += capim(1260, "#4a6a3a" if not n else "#2a3a2a", 30, 4)
    return Cen([(a, .05, None), (mar, .2, None), (pen + cas, .5, None), (ch, 1, None)], "")


def enseada(t="day"):
    """enseada NOSSA escondida na floresta: paredão de pedra, lago redondo, pinheiros."""
    n = t == "night"
    a = _gr("#2a4a5a", "#9ac8c0", -100, 1200) if not n else _gr("#101a2a", "#2a4a5a", -100, 1200) + estrelas(40, 3, 600)
    par = forma("M-320,1100 L-320,300 C-100,260 0,420 120,380 C300,320 420,500 560,460 C720,420 820,300 1000,340 C1140,370 1300,320 1400,300 V1100 Z", "#5a6a6a" if not n else "#2a3438", "".join(P_(f"M{x},400 l-30,500", w=5, c="#3a4a4a") for x in range(-200, 1300, 170)), 7)
    pin = "".join(G_(forma("M0,-300 L-90,-40 L-40,-40 L-110,120 L110,120 L40,-40 L90,-40 Z", "#2a6a4a" if not n else "#1a3a2a", "", 6) + R_(-14, 120, 28, 60, "#5a3a22", 0, 5), x, y, s) for x, y, s in ((-40, 1060, 1.2), (160, 1000, .9), (900, 1010, 1.0), (1080, 1070, 1.2)))
    lago = E_(540, 1260, 620, 110, "#3a8ab0" if not n else "#1a3a5a", 7) + "".join(P_(f"M{x},1260 q30,-10 60,0", w=5, c="#bfe8ff") for x in range(160, 900, 140))
    ch = R_(-320, 1340, 1720, 800, "#5a8a4a" if not n else "#2a4030", 0, 0) + capim(1340, "#3a6a3a", 30, 6) + "".join(moita(x, 1400, .8, "#4a8a4a") for x in (-60, 1120))
    return Cen([(a, .05, None), (par, .3, None), (pin, .6, None), (lago + ch, 1, None)], "")


def arena_grade(t="day"):
    """arena de treino NOSSA: fosso de pedra redondo coberto por uma grade de correntes, portões de madeira."""
    a = _gr("#6a8aa8", "#c8d8e0", -100, 1000)
    gr = "".join(P_(f"M{x},-100 Q540,{300} {1080-x},-100", w=10, c="#4a4a52") for x in range(-600, 1700, 180))
    gr += "".join(P_(f"M-300,{y} Q540,{y+140} 1380,{y}", w=10, c="#4a4a52") for y in range(-60, 520, 140))
    mu = R_(-320, 700, 1720, 560, "#8a8680", 0, 0) + "".join(R_(x + (60 if (y // 80) % 2 else 0), y, 120, 80, "#9a968e", 4, 4) for y in range(700, 1260, 80) for x in range(-320, 1400, 120))
    mu += "".join(forma(f"M{x},1250 V930 C{x},840 {x+260},840 {x+260},930 V1250 Z", "#5a3a22", "".join(P_(f"M{x+k},900 V1250", w=5, c="#3a2616") for k in (65, 130, 195)), 8) for x in (-60, 880))
    ch = R_(-320, 1250, 1720, 900, "#a89a7a", 0, 0) + "".join(E_(x, 1320 + (x * 11) % 400, 80, 20, "#8a7a5a", 0, e='opacity=".6"') for x in range(-200, 1300, 150))
    return Cen([(a, .05, None), (gr, .3, None), (mu, .6, None), (ch, 1, None)], "")


def ninho_vulcao():
    """dentro do vulcão NOSSO: paredes de rocha escura, lava embaixo, fumaça vermelha, dragõezinhos nas saliências."""
    a = _gr("#1a0e14", "#5a1e1a", -100, 1300, "#2a141a")
    fu = "".join(E_(x, y, 260, 120, "#5a2a2a", 0, e='opacity=".45"') for x, y in ((200, 300), (800, 420), (500, 160)))
    pa = forma("M-320,-100 H200 C120,300 260,600 140,1000 C80,1200 -100,1300 -320,1300 Z", "#2a1e22", "", 7) + forma("M1400,-100 H880 C960,300 820,600 940,1000 C1000,1200 1180,1300 1400,1300 Z", "#2a1e22", "", 7)
    pa += "".join(G_(forma("M0,0 C-30,-40 -10,-70 20,-60 C40,-90 80,-70 70,-40 L90,-30 L60,-10 Z", c, E_(44, -50, 8, 8, "#ffd23a", 0), 4), x, y, s) for x, y, s, c in ((120, 640, 1, "#5a8a9a"), (960, 520, 1, "#8a6a3a"), (880, 900, .8, "#6a5a9a"), (180, 980, .8, "#9a5a5a")))
    lava = R_(-320, 1260, 1720, 900, "#ff5a1e", 0, 0) + "".join(E_(x, 1300 + (x * 13) % 500, 120, 30, "#ffd23a", 0, e='opacity=".6"') for x in range(-200, 1300, 170))
    lava += f'<rect x="-320" y="1000" width="1720" height="300" fill="#ff8a1e" opacity=".25"/>'
    return Cen([(a + fu, .05, None), (pa, .5, None), (lava, 1, None)], "")


def ceu_nuvens(t="dusk"):
    """acima das nuvens, pôr do sol NOSSO: mar de nuvens rosadas."""
    a = _gr("#3a3a8a", "#ffb07a", -100, 1400, "#c87aa8") + solz(300, 1100, 120, "#ffd27a")
    nv = "".join(nuvem(x, y, s, "#ffe0e8", .95) for x, y, s in ((100, 1250, 2.2), (560, 1320, 2.6), (1000, 1240, 2.2), (300, 1600, 2.8), (850, 1650, 2.6), (560, 1900, 3.2)))
    return Cen([(a, .05, None), (nv, 1, None)], "")


def dragao_noite(x, y, s=1.0, t=0.0, voa=False, rabo_novo=False, sela=False, preso=False, expr="normal", flip=False):
    """dragão da noite NOSSO: corpo azul-ardósia, barriga cinza-azulada, olhos ÂMBAR enormes, orelhas-barbatanas,
    rabo com UMA aleta (rabo_novo=True: aleta nova VERMELHA de couro, a marca dele). Não é cópia de nenhum design."""
    c, c2, bar = "#3a4a66", "#2a3650", "#6a7a94"
    fl = sin(t * (9 if voa else 2.5))
    o = ""
    # asas
    ang = -20 * fl if voa else 10 + 4 * fl
    asa = forma("M0,0 C-120,-220 -340,-300 -460,-240 L-400,-160 L-440,-90 L-360,-40 L-380,30 Z", c2, '<path d="M0,0 L-400,-160 M0,0 L-360,-40 M0,0 L-440,-90" stroke="#1a2236" stroke-width="6" fill="none"/>', 8)
    o += G_(asa, -90, -200, 1, ang) + G_(asa, 90, -200, 1, -ang, True)
    # rabo
    o += P_("M120,-60 C300,-40 420,-140 520,-260", w=60, c=OL) + P_("M120,-60 C300,-40 420,-140 520,-260", w=46, c=c)
    o += forma("M500,-250 L600,-330 L560,-220 Z", c2, "", 6)
    o += forma("M500,-250 L420,-340 L470,-230 Z", "#d8342e" if rabo_novo else c2, '<path d="M440,-320 L480,-240" stroke="#8a1e1a" stroke-width="5"/>' if rabo_novo else "", 6)
    # corpo
    o += forma("M-150,-40 C-200,-200 -100,-300 20,-300 C160,-300 220,-180 170,-40 C130,20 -110,20 -150,-40 Z", c, '<path d="M-90,-60 C-100,-180 -20,-240 40,-240 C100,-220 130,-140 110,-60 Z" fill="' + bar + '" opacity=".6"/>', 9)
    o += "".join(forma(f"M{a},-40 l-10,70 h40 l-6,-70 Z", c, "", 7) for a in (-110, 90))
    if sela:
        o += forma("M-70,-290 C-50,-330 60,-330 80,-290 L70,-250 H-60 Z", "#8a4a22", '<path d="M-60,-270 H70" stroke="#c87a3a" stroke-width="6"/>', 6) + P_("M-60,-260 C-80,-160 -40,-100 0,-80", w=8, c="#5a3a1e")
    # cabeça
    hb = 8 * sin(t * 3)
    hd = forma("M-150,-60 C-170,-170 -80,-220 0,-220 C90,-220 170,-170 150,-60 C120,10 -120,10 -150,-60 Z", c, "", 9)
    hd += forma("M-120,-180 C-200,-240 -230,-320 -200,-350 C-170,-300 -120,-260 -80,-210 Z", c2, "", 7) + forma("M120,-180 C200,-240 230,-320 200,-350 C170,-300 120,-260 80,-210 Z", c2, "", 7)
    if expr == "bravo":
        hd += E_(-60, -120, 34, 26, "#ffb02a", 6) + E_(60, -120, 34, 26, "#ffb02a", 6) + R_(-66, -140, 10, 40, OL, 5, 0) + R_(54, -140, 10, 40, OL, 5, 0) + P_("M-100,-160 L-30,-140 M100,-160 L30,-140", w=9)
        hd += forma("M-90,-20 Q0,60 90,-20 Z", "#5a1a2a", "".join(f'<path d="M{dx},-16 l10,22 l10,-22 Z" fill="#fff"/>' for dx in (-60, -20, 20)), 6)
    else:
        hd += E_(-60, -120, 38, 40, "#ffb02a", 6) + E_(60, -120, 38, 40, "#ffb02a", 6) + E_(-60, -118, 18, 30, OL, 0) + E_(60, -118, 18, 30, OL, 0) + E_(-52, -134, 7, 9, "#fff", 0) + E_(68, -134, 7, 9, "#fff", 0)
        hd += P_("M-70,-20 Q0,20 70,-20", w=8) if expr != "triste" else P_("M-60,-10 Q0,-34 60,-10", w=8)
    o += G_(hd, 0, -300 + hb, 1)
    if preso:
        o += "".join(P_(f"M{a},-360 L{b},40", w=12, c="#8a6a4a", x='stroke-dasharray="26 10"') for a, b in ((-260, 160), (260, -160), (-300, 300), (300, -300)))
    return G_(o, x, y, s, 0, flip)


def dragao_montanha(x, y, s=1.0, t=0.0, ruge=False, cai=0.0):
    """dragão gigante NOSSO do ninho: cabeça do tamanho de um morro, couro ferrugem e cinza, chifres enormes, olhinhos
    amarelos pequenos. cai 0..1 = tomba de bico no chão."""
    c, c2 = "#8a4a32", "#5a3a34"
    b = 10 * sin(t * 1.6)
    o = forma("M-520,300 C-560,-100 -300,-360 0,-360 C300,-360 560,-100 520,300 Z", c, "".join(E_(a, bb, 60, 36, c2, 0, e='opacity=".6"') for a, bb in ((-300, -100), (-100, -220), (200, -160), (340, 40), (-360, 120), (60, 40))), 10)
    o += forma("M-300,-300 C-420,-520 -520,-600 -620,-600 C-520,-500 -460,-400 -420,-260 Z", "#d8c8a0", "", 8) + forma("M300,-300 C420,-520 520,-600 620,-600 C520,-500 460,-400 420,-260 Z", "#d8c8a0", "", 8)
    o += E_(-180, -120, 40, 30 if not ruge else 18, "#ffe04a", 7) + E_(180, -120, 40, 30 if not ruge else 18, "#ffe04a", 7) + E_(-180, -120, 10, 26, OL, 0) + E_(180, -120, 10, 26, OL, 0)
    o += P_("M-260,-180 L-110,-140 M260,-180 L110,-140", w=14)
    if ruge:
        o += forma("M-360,80 Q0,420 360,80 Z", "#5a1020", "".join(f'<path d="M{dx},84 l24,70 l24,-70 Z" fill="#f4ecd8"/>' for dx in range(-320, 330, 80)) + '<ellipse cx="0" cy="220" rx="160" ry="60" fill="#ff8a1e" opacity=".7"/>', 9)
    else:
        o += P_("M-340,80 Q0,200 340,80", w=12) + "".join(f'<path d="M{dx},96 l18,40 l18,-40 Z" fill="#f4ecd8" stroke="{OL}" stroke-width="4"/>' for dx in (-260, -120, 100, 240))
    return G_(o, x, y + b + 500 * cai, s, 25 * cai)


def ovelha(x, y, s=1.0, t=0.0, voa=False, flip=False):
    """ovelhinha NOSSA (lã creme, cara preta)."""
    bb = 14 * sin(t * (10 if voa else 4))
    o = "".join(E_(dx, dy, 50, 44, "#f4ecd8", 6) for dx, dy in ((-60, -60), (0, -90), (60, -60), (-30, -30), (40, -26)))
    o += "".join(R_(dx, -20, 16, 60, OL, 6, 0) for dx in (-50, 30))
    o += E_(110, -100, 40, 34, "#2a2226", 6) + E_(124, -108, 8, 10, "#fff", 0) + E_(80, -130, 24, 12, "#f4ecd8", 5)
    return G_(o, x, y + bb, s, -20 * sin(t * 5) if voa else 0, flip)


def lancador(x, y, s=1.0, t=0.0, dispara=False):
    """invenção NOSSA do garoto: catapulta de madeira com rede enrolada e engrenagens."""
    o = R_(-160, -40, 320, 60, "#8a5a36", 8, 7) + E_(-110, 40, 44, 44, "#5a3a22", 7) + E_(110, 40, 44, 44, "#5a3a22", 7)
    o += G_(E_(0, 0, 40, 40, "#b8b8c0", 6) + "".join(R_(-8, -56, 16, 20, "#b8b8c0", 3, 4) for _ in range(1)), -40, -80, 1, t * 200)
    o += G_(R_(-20, -220, 40, 220, "#a8784a", 8, 7) + E_(0, -230, 60, 40, "#c8b890", 6, e='stroke-dasharray="10 6"'), 60, -40, 1, -35 if dispara else -10)
    if dispara:
        o += G_(P_("M0,0 L80,-40 M0,0 L80,40 M40,-20 L40,20", w=6, c="#c8b890"), 220, -320, 1.4, t * 300)
    return G_(o, x, y, s)


# ================================ ANIME ================================
def vila_igreja(t="day"):
    """vila NOSSA do interior do reino: igrejinha de pedra com sino, campos de trigo, moinho, montanhas."""
    n = t == "night"
    a = (_gr("#1a1e3a", "#4a4a7a", -100, 1200) + estrelas(60, 11, 700) + lua(840, 240, 56)) if n else (_gr("#8ac8f0", "#fdf0d0", -100, 1200) + solz(200, 260, 60))
    mo = forma("M-320,1000 L40,640 L260,820 L520,560 L780,820 L1000,620 L1400,1000 Z", "#8a9ac8" if not n else "#2a3456", '<path d="M520,560 L470,620 L560,640 Z M40,640 L0,690 L80,700 Z" fill="#fff" opacity=".8"/>', 6)
    ca = R_(-320, 980, 1720, 300, "#e8c65a" if not n else "#5a5030", 0, 0) + "".join(P_(f"M{x},{990} v40", w=5, c="#c8a23a") for x in range(-300, 1400, 50))
    mo += G_(R_(-30, -260, 60, 260, "#d8c8a8", 0, 6) + "".join(G_(R_(-14, -220, 28, 220, "#f4ecd8", 4, 5), 0, -250, 1, a_) for a_ in (0, 90, 180, 270)), 960, 1000, .8)
    ig = R_(300, 800, 420, 440, "#d8cdb8", 0, 8) + forma("M270,810 L510,620 L750,810 Z", "#8a4a3a", "", 8) + R_(440, 440, 140, 260, "#d8cdb8", 0, 8)
    ig += forma("M420,450 L510,330 L600,450 Z", "#8a4a3a", "", 8) + E_(510, 540, 40, 40, "#c8a23a", 6) + R_(460, 1060, 100, 180, "#5a3a22", 50, 7) + P_("M510,300 V250 M490,270 H530", w=8)
    ig += "".join(R_(x, 900, 60, 100, "#8ab0d8" if not n else "#ffd27a", 30, 6) for x in (340, 620))
    ch = R_(-320, 1240, 1720, 900, "#9aa86a" if not n else "#3a4430", 0, 0) + forma("M420,1240 L620,1240 L900,2000 L160,2000 Z", "#c8b08a" if not n else "#5a5040", "", 0)
    ch += capim(1250, "#6a8a3a", 28, 7) + "".join(moita(x, 1320, .9, "#6a9a4a", "#ff8aa8") for x in (40, 1040))
    return Cen([(a, .05, None), (mo, .25, None), (ca, .4, None), (ig, .6, None), (ch, 1, None)], "")


def torre_cerimonia():
    """salão NOSSO da cerimônia: torre por dentro, colunas, janelas altas, livros flutuando em espiral."""
    a = _gr("#2a1e4a", "#6a4a8a", -100, 1300)
    co = "".join(R_(x, 0, 120, 1260, "#4a3a6a", 0, 6) + R_(x - 20, 0, 160, 50, "#5a4a7a", 0, 6) for x in (-60, 1020))
    co += "".join(forma(f"M{x},900 V300 C{x},180 {x+180},180 {x+180},300 V900 Z", "#8ac8ff", '', 7) + f'<rect x="{x}" y="200" width="180" height="700" fill="#fff" opacity=".1"/>' for x in (180, 450, 720))
    li = "".join(G_(R_(-40, -30, 80, 60, cc, 6, 5) + P_("M0,-30 V30", w=4), 540 + 380 * cos(k * .9), 1100 - k * 70, .9, k * 20) for k, cc in enumerate(("#e5383b", "#2a6ad8", "#2ad07a", "#ffd23a", "#b07aff", "#ff8a1e", "#2ad0b0", "#e5383b", "#6ad0ff", "#ff7ab0")))
    ch = R_(-320, 1240, 1720, 900, "#5a4a6a", 0, 0) + "".join(R_(x + (70 if (y // 100) % 2 else 0), y, 140, 100, "#6a5a7a", 4, 4) for y in range(1240, 2000, 100) for x in range(-320, 1400, 140))
    ch += E_(540, 1400, 380, 80, "#ffd23a", 0, e='opacity=".25"')
    return Cen([(a, .05, None), (co, .4, None), (li, .7, None), (ch, 1, None)], "")


def rua_pedra_noite():
    """rua NOSSA de pedra da vila de noite: casinhas com lampiões, lua, beco."""
    a = _gr("#101430", "#2a3460", -100, 1200) + estrelas(50, 13, 700) + lua(220, 260, 60)
    cas = "".join(R_(x, 1250 - h, w, h, c, 0, 7) + forma(f"M{x-20},{1260-h} L{x+w/2},{1150-h} L{x+w+20},{1260-h} Z", "#5a2e2a", "", 7) + R_(x + 30, 1290 - h, 50, 60, "#ffd27a", 6, 5) for x, w, h, c in ((-80, 280, 520, "#5a5a7a"), (230, 240, 420, "#6a5a6a"), (800, 300, 560, "#5a6a7a")))
    lam = "".join(R_(x - 6, 900, 12, 350, "#2a2a30", 0, 4) + E_(x, 890, 22, 30, "#ffe07a", 5) + f'<circle cx="{x}" cy="890" r="110" fill="#ffe07a" opacity=".15"/>' for x in (540, 760))
    ch = R_(-320, 1250, 1720, 900, "#3a3a4a", 0, 0) + "".join(R_(x + (40 if (y // 60) % 2 else 0), y, 80, 60, "#4a4a5a", 10, 4) for y in range(1260, 2000, 60) for x in range(-320, 1400, 80))
    return Cen([(a, .05, None), (cas, .5, None), (lam + ch, 1, None)], "")


def livro_magico(x, y, s=1.0, t=0.0, folhas=4, sujo=False, aberto=False):
    """livro mágico NOSSO. folhas=4: capa verde-água com 4 folhas douradas em leque (o do amigo);
    folhas=5, sujo=True: capa preta surrada, rasgada, com 5 folhas cinza (o dele). Flutua e brilha."""
    bb = 14 * sin(t * 3)
    cap, fo = ("#2a2226", "#8a8a94") if sujo else ("#1e8a8a", "#ffd23a")
    o = f'<circle cx="0" cy="0" r="230" fill="{fo}" opacity="{.12 + .06 * sin(t * 5):.2f}"/>'
    if aberto:
        o += forma("M0,-130 C-80,-150 -180,-140 -220,-120 V140 C-180,120 -80,110 0,130 Z", "#f4ecd8", "".join(P_(f"M-190,{k} C-120,{k-14} -60,{k-14} -20,{k}", w=4, c="#b8a888") for k in range(-80, 120, 40)), 7)
        o += forma("M0,-130 C80,-150 180,-140 220,-120 V140 C180,120 80,110 0,130 Z", "#f4ecd8", "".join(P_(f"M190,{k} C120,{k-14} 60,{k-14} 20,{k}", w=4, c="#b8a888") for k in range(-80, 120, 40)), 7)
    else:
        o += R_(-150, -190, 300, 380, cap, 18, 8) + R_(-150, -190, 40, 380, esc(cap, .3), 10, 0) + R_(130, -170, 24, 340, "#f4ecd8", 6, 5)
        for k in range(folhas):
            a = -90 + (k - (folhas - 1) / 2) * (300 / folhas)
            o += G_(forma("M0,0 C-30,-40 -26,-90 0,-110 C26,-90 30,-40 0,0 Z", fo, "", 5), 10, 10, 1, a + 90)
        o += E_(10, 10, 16, 16, fo, 5)
        if sujo:
            o += P_("M-140,-100 L-100,-60 L-130,-20 M120,120 L80,150 L110,180", w=6, c="#5a5a64") + "".join(E_(a, b_, 20, 12, "#4a3a2a", 0, e='opacity=".6"') for a, b_ in ((-60, 130), (80, -140), (-90, -40)))
    return G_(o, x, y + bb, s, 6 * sin(t * 2))


def espada_negra(x, y, s=1.0, rot=0, t=0.0):
    """espada enorme NOSSA que sai do livro sujo: lâmina preta larga com fio prata, runas quebradas vermelhas, cabo enrolado."""
    o = forma("M-60,-700 L60,-700 L70,-60 L-70,-60 Z", "#2a2a30", '<path d="M-60,-700 L-70,-60" stroke="#d8dce6" stroke-width="12"/><path d="M60,-700 L70,-60" stroke="#d8dce6" stroke-width="12"/>', 8)
    o += forma("M-60,-700 L0,-800 L60,-700 Z", "#2a2a30", "", 8) + "".join(P_(f"M-14,{k} l14,-18 l14,18", w=5, c="#e5383b") for k in range(-620, -120, 110))
    o += R_(-150, -70, 300, 50, "#4a4a52", 12, 7) + R_(-30, -20, 60, 220, "#6a3a2a", 10, 7) + "".join(P_(f"M-30,{k} L30,{k+24}", w=5, c="#3a2016") for k in range(0, 200, 36)) + E_(0, 220, 44, 34, "#4a4a52", 7)
    o += f'<path d="M-70,-700 L70,-700 L80,-60 L-80,-60 Z" fill="#fff" opacity="{.08 + .08 * sin(t * 8):.2f}"/>'
    return G_(o, x, y, s, rot)


def faisca_falha(x, y, s=1.0, t=0.0):
    """mão estendida soltando só uma fumacinha (a magia que não sai)."""
    o = forma("M-60,40 C-70,-10 -40,-40 0,-40 C40,-40 70,-10 60,40 Z", "#f0d2b8", '<path d="M-30,-40 V-70 M0,-40 V-80 M30,-40 V-70" stroke="#221c22" stroke-width="8" stroke-linecap="round"/>', 7)
    k = (t * 1.4) % 1
    o += E_(0, -120 - 120 * k, 30 + 30 * k, 24 + 20 * k, "#b8b8c0", 0, e=f'opacity="{.8 * (1 - k):.2f}"')
    return G_(o, x, y, s)


# ================================ CURIOSIDADES ================================
def _araucaria(x, y, s=1.0, c="#2a5a3a"):
    """araucária NOSSA: tronco reto e copa em forma de taça (galhos que sobem nas pontas)."""
    o = R_(-14, -460, 28, 460, "#6a4a32", 0, 5)
    o += "".join(P_(f"M0,{-380 + k * 30} C{d*80},{-380 + k * 30} {d*150},{-400 + k * 30} {d*200},{-470 + k * 20}", w=10, c="#5a3a22") for k in range(3) for d in (-1, 1))
    o += forma("M-250,-470 C-200,-420 -100,-400 0,-400 C100,-400 200,-420 250,-470 C220,-520 120,-540 0,-530 C-120,-540 -220,-520 -250,-470 Z", c, f'<path d="M-230,-480 C-120,-440 120,-440 230,-480" stroke="{esc(c,.3)}" stroke-width="10" fill="none"/>', 6)
    o += "".join(E_(d * 215, -490, 44, 26, c, 5) for d in (-1, 1))
    return G_(o, x, y, s)


def curitiba_tempestade(fase=0):
    """Curitiba NOSSA sob tempestade: prédios, estufa de vidro com cúpula, araucárias, céu escuro.
    fase 0 = céu fechando; 1 = tempestade (chuva, verde-acinzentado); 2 = depois (telhados arrancados)."""
    cor = ("#3a4a5a", "#8a9aa0") if fase == 0 else (("#1e2a2a", "#5a6a5a") if fase == 1 else ("#5a6a7a", "#c8ccd0"))
    a = _gr(cor[0], cor[1], -100, 1300)
    a += "".join(E_(x, y, 300, 110, "#2a3038" if fase < 2 else "#8a909a", 0, e='opacity=".75"') for x, y in ((100, 220), (500, 140), (900, 260), (300, 420), (760, 480)))
    pr = "".join(predio(x, w, h, c, 1180, False, 30 + x, sw=6) for x, w, h, c in ((-140, 200, 520, "#8a8a94"), (60, 160, 700, "#9aa0a8"), (720, 180, 640, "#8a94a0"), (900, 220, 480, "#a0a0a8")))
    es = forma("M260,1180 V980 C260,760 820,760 820,980 V1180 Z", "#bfe2e8", "".join(P_(f"M{x},1180 V{980 - 180 * math.sqrt(max(0, 1 - ((x-540)/280)**2)):.0f}", w=5, c="#f4f4f8") for x in range(300, 800, 70)) + P_("M260,1060 H820 M280,960 H800", w=5, c="#f4f4f8"), 8)
    es += forma("M470,790 C470,700 610,700 610,790 Z", "#bfe2e8", "", 7) + P_("M540,700 V640", w=8)
    if fase == 2:
        pr += "".join(forma(f"M{x},{y} l60,-30 l40,50 l-50,20 Z", "#8a4a32", "", 5) for x, y in ((100, 700), (760, 760), (980, 900)))
    ar = "".join(_araucaria(x, 1260, s, "#1e4a2e" if fase == 1 else "#2a5a3a") for x, s in ((-40, 1.0), (180, .8), (900, .9), (1100, 1.1)))
    ch = R_(-320, 1250, 1720, 900, "#5a6a5a" if fase == 1 else "#7a8a6a", 0, 0) + R_(-320, 1400, 1720, 200, "#4a4a52", 0, 0) + "".join(R_(x, 1490, 80, 14, "#f4f0e4", 0, 0) for x in range(-300, 1400, 180))
    fr = ""
    if fase == 1:
        fr = "".join(P_(f"M{x},-100 l-80,2100", w=4, c="#bfd8e0", x='opacity=".4"') for x in range(-200, 1500, 60))
    return Cen([(a, .05, None), (pr + es, .45, None), (ar, .7, None), (ch, 1, None)], fr)


def rua_destruida():
    """rua NOSSA de cidade pequena depois do tornado: casas sem teto, árvore caída, telhas no chão, céu limpando."""
    a = _gr("#7a8aa0", "#e0e4e8", -100, 1200)
    cas = ""
    for x, w, c in ((-120, 300, "#e8c49a"), (230, 260, "#a8c8d8"), (540, 300, "#f0b0a0"), (880, 280, "#c8d8a0")):
        cas += R_(x, 940, w, 300, c, 0, 7) + forma(f"M{x},{940} l{w*.3:.0f},-60 l{w*.2:.0f},40 l{w*.25:.0f},-30 l{w*.25:.0f},50 Z", c, "", 7)
        cas += R_(x + 40, 1020, 60, 60, "#3a3a44", 0, 5) + P_(f"M{x+40},1020 l60,60 M{x+100},1020 l-60,60", w=4, c="#8a8a94") + R_(x + w - 110, 1100, 70, 140, "#6a4a32", 0, 5)
    arv = G_(forma("M0,0 C-40,-30 -120,-40 -260,-30 L-260,10 C-120,20 -40,30 0,20 Z", "#8a5a36", "", 6) + E_(-300, -10, 120, 90, "#4a8a3a", 6), 700, 1330, 1, -8)
    ch = R_(-320, 1240, 1720, 900, "#8a8070", 0, 0) + "".join(G_(R_(-40, -14, 80, 28, "#b85a3a", 4, 4), x, y, 1, r_) for x, y, r_ in ((-100, 1320, 20), (140, 1400, -30), (400, 1290, 60), (620, 1460, 10), (980, 1350, -50), (280, 1560, 40), (860, 1600, -20)))
    ch += "".join(R_(x, y, 160, 14, "#a8845a", 3, 4) for x, y in ((40, 1500), (760, 1520), (500, 1620)))
    return Cen([(a, .05, None), (cas, .55, None), (arv + ch, 1, None)], "")


def tornado(x, y, s=1.0, t=0.0, destrocos=True, c="#5a6068"):
    """funil de tornado NOSSO girando (y = base no chão): cone escuro com faixas em espiral que correm, poeira na base,
    destroços orbitando."""
    hgt = 1250; topo = 380; base = 50
    pts_l, pts_r = [], []
    for k in range(21):
        f = k / 20; yy = -f * hgt; w = base + (topo - base) * f ** 1.6; dx = 40 * sin(t * 2.2 + f * 4) * (1 - f * .5)
        pts_l.append((dx - w, yy)); pts_r.append((dx + w, yy))
    d = "M" + " L".join(f"{a:.0f},{b:.0f}" for a, b in pts_l) + " L" + " L".join(f"{a:.0f},{b:.0f}" for a, b in reversed(pts_r)) + " Z"
    o = f'<path d="{d}" fill="{c}" stroke="{OL}" stroke-width="7" opacity=".95"/>'
    for k in range(1, 20):
        (a1, b1), (a2, _) = pts_l[k], pts_r[k]
        ph = (t * 1.5 + k * .37) % 1
        o += P_(f"M{a1:.0f},{b1:.0f} Q{(a1+a2)/2:.0f},{b1 + 26:.0f} {a2:.0f},{b1:.0f}", w=5, c=esc(c, .35) if k % 2 else "#8a9098", x=f'opacity="{.4 + .5 * ph:.2f}"')
    o += "".join(E_(a, 10, 170 + 40 * sin(t * 3 + a), 60, "#8a7a6a", 0, e='opacity=".55"') for a in (-160, 0, 160))
    if destrocos:
        for i in range(10):
            ang = t * (3 + i * .2) + i * .7; rr = 120 + i * 28; hh = -150 - i * 100
            px, py = rr * cos(ang), hh + 30 * sin(ang)
            if sin(ang) < -.3:
                continue
            kind = i % 3
            if kind == 0:
                o += G_(R_(-30, -12, 60, 24, "#b85a3a", 3, 4), px, py, 1, ang * 60)
            elif kind == 1:
                o += G_(R_(-40, -8, 80, 16, "#a8845a", 3, 4), px, py, 1, ang * 80)
            else:
                o += G_(E_(0, 0, 24, 18, "#4a8a3a", 4), px, py, 1)
    return G_(o, x, y, s)


def placa_alerta(x, y, s=1.0, t=0.0, txt="ALERTA"):
    """placa de alerta NOSSA (triângulo amarelo piscando)."""
    pis = .75 + .25 * (1 if (t * 3) % 1 < .5 else 0)
    o = forma("M0,-180 L170,120 L-170,120 Z", "#ffd23a", '<path d="M0,-80 V20" stroke="#221c22" stroke-width="26" stroke-linecap="round"/><circle cx="0" cy="70" r="16" fill="#221c22"/>', 10)
    o += f'<text x="0" y="200" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="60" fill="#ffd23a" stroke="{OL}" stroke-width="10" paint-order="stroke">{txt}</text>'
    return f'<g opacity="{pis:.2f}">' + G_(o, x, y, s) + '</g>'
