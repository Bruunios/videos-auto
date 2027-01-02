"""Cenas em vetor do Studio Anime Flash de 02/01/2027 (tarde): o labirinto do dragão (versão NOSSA). Estilo das técnicas (bg49).
Cenários NOVOS: salao_masmorra (salão de pedra com tochas, arcos, correntes, barris, cogumelos, ossos, musgo), andares (labirinto em corte, 4 andares),
acampamento (fogueira no chão de pedra, panela, mochilas). Objetos: dragão (verde-escuro, barriga laranja: NOSSO), cogumelo que anda, panela, ossos,
círculo mágico, livro antigo, alma, bolsa vazia, pedaço de carne."""
import math, random
import bg49 as T
from bg49 import *  # noqa
from bichos import OL, P_, E_, G_, forma, esc, cla
from bg33 import _gr, R_, nuvem, moita
from comidas import pizza
from chars import character

IR, IA, MA, AN = "irmao_cav_c", "irma_maga_c", "maga_elfa_c", "anao_coz_c"
ESC = "#15121e"


def escuro(k, c=ESC):
    return f'<rect x="-900" y="-900" width="2900" height="3800" fill="{c}" opacity="{max(0, min(1, k)):.2f}"/>' if k > 0 else ""


def tocha(x, y, t, s=1., ph=0.):
    f = 1 + .12 * math.sin(t * 17 + ph) + .08 * math.sin(t * 29 + ph)
    o = f'<circle cx="0" cy="-120" r="{220*f:.0f}" fill="#ffb040" opacity=".13"/>' + R_(-14, -100, 28, 140, "#6a4a2a", 5, 6) + R_(-24, -110, 48, 24, "#5a5f7a", 5, 6)
    o += G_(forma("M0,-250 C40,-190 44,-150 30,-120 C20,-104 -20,-104 -30,-120 C-44,-150 -30,-200 0,-250 Z", "#ff8a2a", '<path d="M0,-200 C20,-160 18,-130 0,-118 C-18,-130 -16,-160 0,-200 Z" fill="#ffe07a"/>', 5), 0, 0, 1, 0)
    return G_(f'<g transform="scale(1,{f:.3f})" style="transform-origin:0 -110px">{o}</g>', x, y, s)


_SM = None


def salao_masmorra():
    """salão de pedra (chão em y≈1480): 3 camadas, tochas acesas por cima (chamar tochas à parte)"""
    global _SM
    if _SM is None:
        r = random.Random(11)
        o = _gr("#2a2440", "#4a3a5a", -900, 1500)
        for j in range(-10, 18):                                                    # tijolos do fundo
            for i in range(-6, 14):
                c = r.choice(("#5a4e6e", "#524666", "#62587a", "#4e4462"))
                o += R_(i * 150 + (j % 2) * 75, j * 80, 150, 80, c, 4, 4)
        for x in (-180, 380, 940):                                                   # arcos
            o += forma(f"M{x-170},1480 V520 C{x-170},260 {x+170},260 {x+170},520 V1480 Z", "#1a1628", "".join(R_(x - 190 + q * 40, 250, 40, 30, "#6a5e82", 3, 4) for q in range(10)), 9)
            o += f'<path d="M{x-120},1480 V560 C{x-120},360 {x+120},360 {x+120},560 V1480 Z" fill="#2e2644"/>'
            o += "".join(E_(x + r.randint(-80, 80), r.randint(600, 1300), 6, 6, "#ffe07a", 0, OL, f'opacity="{r.uniform(.2,.5):.2f}"') for _ in range(4))
        o += "".join(P_(f"M{x},-100 " + " ".join(f"l{(-1)**q*8},34" for q in range(14)), w=7, c="#8a86a0") for x in (140, 700))   # correntes
        o += "".join(G_(forma("M-70,-40 Q0,-70 70,-40 V80 Q0,110 -70,80 Z", "#8a5a36", P_("M-70,-10 Q0,20 70,-10 M-70,40 Q0,70 70,40", w=6, c="#5a3a20"), 7), x, 1400, s) for x, s in ((-60, 1.0), (60, .8), (1140, 1.0)))   # barris
        o += R_(-900, 1480, 2900, 900, "#3a3250", 0, 8) + "".join(R_(i * 170 + (j % 2) * 85 - 900, 1480 + j * 70, 170, 70, r.choice(("#463c5e", "#40385a", "#4c4266")), 3, 4) for j in range(12) for i in range(18))
        for x in range(-600, 1800, 130): o += G_(moita(0, 0, .35, "#3a7a4a"), x + r.randint(-40, 40), 1480 + r.randint(-6, 4))   # musgo
        for q in range(7):                                                            # cogumelos que brilham
            x, y = r.randint(-500, 1600), 1480 + r.randint(10, 80)
            o += f'<circle cx="{x}" cy="{y-30}" r="50" fill="#7af0c8" opacity=".12"/>' + R_(x - 7, y - 30, 14, 34, "#e8e0d0", 5, 4) + forma(f"M{x-30},{y-28} C{x-30},{y-64} {x+30},{y-64} {x+30},{y-28} Z", "#5ad8b0", "", 5)
        for q in range(5):                                                            # ossos espalhados
            x, y = r.randint(-500, 1600), 1520 + r.randint(0, 90)
            o += G_(P_("M-40,0 H40", w=18) + P_("M-40,0 H40", w=10, c="#f2ead8") + "".join(E_(a, b, 10, 10, "#f2ead8", 5) for a in (-44, 44) for b in (-8, 8)), x, y, .8, r.randint(-40, 40))
        _SM = o
    return _SM


def tochas(t):
    return tocha(120, 800, t, 1.2) + tocha(660, 800, t, 1.2, 2) + tocha(1220, 800, t, 1.2, 4)


def dragao(x, y, s=1., t=0., olho=1., boca=0., caido=0., c="#2e6a4a"):
    """dragão deitado de lado (NOSSO: verde-escuro, barriga laranja), (x, y) = chão sob a barriga"""
    b = 6 * math.sin(t * 1.6)
    barriga = cla("#e0803a", .05)
    o = forma("M-620,-40 C-900,-60 -1100,60 -1300,10 C-1120,-10 -980,-140 -760,-180 Z", c, "", 9)      # cauda
    o += forma(f"M-140,-300 C-300,-620 -620,-660 -760,-520 C-560,-520 -420,-440 -360,-300 Z", esc(c, .25), "".join(P_(f"M-300,-300 L{-420-q*90},{-560+q*20}", w=6, c=esc(c, .45)) for q in range(4)), 8)   # asa
    o += forma(f"M-760,-20 C-780,-260 -520,-{400+b:.0f} -140,-{420+b:.0f} C200,-{430+b:.0f} 420,-300 460,-120 C480,-40 420,0 380,0 H-700 Z", c,
               f'<path d="M-740,-20 C-700,-120 -300,-160 80,-150 C300,-150 420,-100 440,-20 V40 H-740 Z" fill="{barriga}"/>' + "".join(P_(f"M{-620+q*110},-140 q10,60 0,120", w=6, c=esc(barriga, .25)) for q in range(10)) + "".join(forma(f"M{-600+q*130},-{380+b:.0f} l40,-70 l40,70 Z", "#e8d8a8", "", 5) for q in range(6)), 9)
    o += forma("M260,-260 C380,-420 560,-460 700,-400 C800,-360 860,-300 860,-240 C860,-180 760,-150 640,-160 C520,-170 420,-150 360,-110 Z", c,
               f'<path d="M640,-160 C720,-170 820,-190 860,-240 V-130 H600 Z" fill="{barriga}"/>', 9)                                                   # pescoço e cabeça
    o += forma("M600,-420 L560,-560 L660,-440 Z", "#e8d8a8", "", 6) + forma("M700,-410 L720,-540 L760,-400 Z", "#e8d8a8", "", 6)          # chifres
    bo = 80 * su(boca)
    o += forma(f"M640,-190 C720,-190 820,-200 870,-230 C860,{-160+bo:.0f} 760,{-120+bo:.0f} 650,{-150+bo*.6:.0f} Z", "#6a1a2a", "".join(forma(f"M{680+q*40},-196 l14,30 l14,-30 Z", "#fff", "", 3) for q in range(4)), 7) if bo > 2 else ""
    ab = max(.08, olho)
    o += E_(720, -320, 44, 40 * ab, "#ffd34a", 6) + (E_(726, -320, 10, 34 * ab, OL, 0) if ab > .2 else "") + P_("M670,-360 Q720,-380 770,-350", w=9)
    o += E_(846, -262, 10, 7, OL, 0)
    o += forma("M-300,-30 C-300,60 -200,80 -160,20 Z", esc(c, .15), "", 7) + forma("M200,-20 C200,70 300,80 330,10 Z", esc(c, .15), "", 7)         # patas
    return G_(o, x, y, s, -8 * caido)


def olho_dragao(t, abre=1., reflexo=""):
    o = f'<rect x="-300" y="-300" width="1700" height="2600" fill="#1e4a34"/>' + "".join(forma(f"M{-300+q*140},{-300+(q%3)*30} l70,-50 l70,50 l-70,50 Z", "#2e6a4a", "", 6) for q in range(14))
    r = random.Random(5)
    for j in range(16):
        for i in range(10):
            o += forma(f"M{i*130-120+(j%2)*65},{j*140-200} q65,-60 130,0 q-65,70 -130,0 Z", r.choice(("#2e6a4a", "#2a6044", "#34764f")), "", 5)
    a = max(.02, abre)
    o += E_(540, 960, 470, 470 * a, "#0e2a1e", 0) + E_(540, 960, 420, 420 * a, "#ffd34a", 10)
    o += f'<ellipse cx="540" cy="960" rx="{300*a:.0f}" ry="{300*a:.0f}" fill="#ffb02a" opacity=".6"/>'
    if a > .2: o += E_(540, 960, 70, 380 * a, ESC, 0) + f'<g opacity=".85">{reflexo}</g>' + E_(440, 780, 60, 40, "#fff", 0, OL, 'opacity=".75"')
    o += f'<path d="M60,{960-470*a-30:.0f} Q540,{960-560*a-80:.0f} 1020,{960-470*a-30:.0f}" stroke="{OL}" stroke-width="26" fill="none"/>'
    return o


def andares(t):
    """o labirinto em corte: 4 andares, cada um com a sua cara (ruína, caverna, cidade enterrada, castelo)"""
    o = _gr("#4a3a5a", "#1a1628", -2400, 2000)
    cores = ("#6a5a7a", "#5a4a3a", "#4a5a6a", "#3a2a4a")
    for j in range(4):
        y0 = -2300 + j * 1000
        o += R_(-300, y0, 1700, 940, cores[j], 0, 9)
        if j == 0:
            o += "".join(R_(x, y0 + 320, 120, 560, "#8a7a9a", 6, 7) + R_(x - 20, y0 + 300, 160, 40, "#a89ab8", 6, 6) for x in (60, 480, 900))
        elif j == 1:
            o += "".join(forma(f"M{x-60},{y0} L{x},{y0+260} L{x+60},{y0} Z", "#7a6a52", "", 6) for x in range(-100, 1300, 180)) + "".join(f'<circle cx="{x}" cy="{y0+800}" r="40" fill="#7af0c8" opacity=".25"/>' for x in (200, 700, 1000))
        elif j == 2:
            o += "".join(R_(x, y0 + 380, 180, 500, "#6a7a8a", 4, 7) + forma(f"M{x-20},{y0+380} L{x+90},{y0+260} L{x+200},{y0+380} Z", "#5a6a7a", "", 6) + R_(x + 60, y0 + 520, 60, 80, "#ffe07a", 4, 5) for x in (20, 420, 820))
        else:
            o += R_(300, y0 + 200, 480, 700, "#5a4a6a", 6, 8) + "".join(R_(300 + q * 96, y0 + 150, 60, 70, "#5a4a6a", 4, 6) for q in range(5)) + forma(f"M470,{y0+900} V{y0+560} C470,{y0+460} 610,{y0+460} 610,{y0+560} V{y0+900} Z", ESC, "", 7)
        o += R_(-300, y0 + 880, 1700, 120, "#2a2238", 0, 8) + "".join(R_(x, y0 + 900, 90, 20, "#3e3450", 3, 0) for x in range(-300, 1400, 180))
        for q in range(3):                                                           # almas que flutuam
            k = (t * .5 + q / 3 + j * .2) % 1
            o += f'<g opacity="{.7*math.sin(math.pi*k):.2f}">' + alma(150 + q * 380 + 40 * math.sin(t * 2 + q), y0 + 760 - 400 * k, .7, t) + "</g>"
    return o


def alma(x, y, s=1., t=0., k=1.):
    w = 8 * math.sin(t * 5)
    o = f'<circle cx="0" cy="0" r="80" fill="#bfefff" opacity=".25"/>' + forma(f"M0,-70 C50,-70 64,-20 56,20 C50,60 {30+w:.0f},90 {10+w:.0f},130 C0,100 -20,90 -40,110 C-50,60 -62,30 -56,-10 C-50,-50 -30,-70 0,-70 Z", "#e8faff", "", 5)
    o += E_(-18, -14, 8, 11, OL, 0) + E_(18, -14, 8, 11, OL, 0)
    return f'<g opacity="{k:.2f}">' + G_(o, x, y, s) + "</g>"


def ossos_monte(x, y, s=1., k=1.):
    o = ""
    pec = ((-90, 0, 0), (60, 10, 30), (-20, -30, -60), (120, -20, 80), (-140, -40, 20), (10, 20, 10))
    for i, (dx, dy, r) in enumerate(pec):
        if i / len(pec) >= k: break
        o += G_(P_("M-50,0 H50", w=20) + P_("M-50,0 H50", w=12, c="#f2ead8") + "".join(E_(a, b, 12, 12, "#f2ead8", 5) for a in (-54, 54) for b in (-9, 9)), dx, dy, 1, r)
    if k > .9: o += G_(forma("M-50,20 C-60,-50 60,-50 50,20 L30,50 H-30 Z", "#f2ead8", E_(-20, 4, 12, 14, OL, 0) + E_(20, 4, 12, 14, OL, 0), 6), 0, -70, .9)
    return G_(o, x, y, s)


def circulo_magico(cx, cy, r, k, t, c="#b0f0ff"):
    L = 2 * math.pi * r
    o = f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke="{c}" stroke-width="14" fill="none" stroke-dasharray="{L*k:.0f} 9999" transform="rotate(-90 {cx} {cy})"/>'
    if k > .4: o += f'<circle cx="{cx}" cy="{cy}" r="{r*.78:.0f}" stroke="{c}" stroke-width="8" fill="none" opacity="{su((k-.4)/.3):.2f}"/>'
    if k > .7:
        for q in range(6):
            a = q * math.pi / 3 + t * .5
            o += f'<path d="M{cx+r*.78*math.cos(a):.0f},{cy+r*.78*math.sin(a):.0f} L{cx+r*.78*math.cos(a+2.094):.0f},{cy+r*.78*math.sin(a+2.094):.0f}" stroke="{c}" stroke-width="6" opacity="{su((k-.7)/.3):.2f}"/>'
    return f'<g filter="url(#gl)">{o}</g>' + '<filter id="gl"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'


def livro(x, y, s=1., aberto=0., brilho=0.):
    if aberto < .5:
        o = R_(-130, -170, 260, 340, "#5a2a4a", 14, 8) + R_(-110, -150, 220, 300, "#6a3a5a", 10, 5) + forma("M0,-90 L50,0 L0,90 L-50,0 Z", "#e0c060", E_(0, 0, 18, 18, "#5a2a4a", 4), 6)
    else:
        o = forma("M0,-150 C-80,-170 -200,-160 -260,-130 V150 C-200,120 -80,120 0,150 Z", "#f2e6c8", "".join(P_(f"M-220,{-100+q*40} H-40", w=5, c="#a89070") for q in range(6)), 7)
        o += forma("M0,-150 C80,-170 200,-160 260,-130 V150 C200,120 80,120 0,150 Z", "#f2e6c8", forma("M130,-70 L180,10 L130,90 L80,10 Z", "#b0f0ff", "", 5), 7)
    if brilho > 0: o = f'<circle cx="0" cy="0" r="{260+30*brilho:.0f}" fill="#b0f0ff" opacity="{.3*brilho:.2f}"/>' + o
    return G_(o, x, y, s)


def cogumelo(x, y, s=1., t=0., anda_=1.):
    a = math.sin(t * 9) * anda_
    o = P_(f"M-20,40 L{-30-20*a:.0f},110 M20,40 L{30+20*a:.0f},110", w=14) + P_(f"M-20,40 L{-30-20*a:.0f},110 M20,40 L{30+20*a:.0f},110", w=7, c="#f2e6d0")
    o += R_(-46, -40, 92, 100, "#f2e6d0", 30, 7) + forma("M-120,-30 C-120,-150 120,-150 120,-30 C60,-10 -60,-10 -120,-30 Z", "#d8503a", "".join(E_(a_, b, 16, 12, "#fff3d8", 4) for a_, b in ((-60, -70), (20, -100), (70, -50))), 8)
    o += E_(-16, 10, 7, 9, OL, 0) + E_(16, 10, 7, 9, OL, 0) + P_("M-10,32 q10,10 20,0", w=5)
    return G_(o, x, y, s, 6 * a)


def panela(x, y, s=1., t=0., cheia=1., c="#8a86a0"):
    o = forma("M-150,-80 H150 L130,60 Q0,100 -130,60 Z", c, '<path d="M-150,-60 H150 V-40 H-150 Z" fill="' + esc(c, .2) + '"/>', 8) + P_("M-150,-60 h-50 M150,-60 h50", w=16)
    if cheia: o += E_(0, -80, 150, 26, "#e0903a", 7) + "".join(E_(-80 + q * 50, -86 + (q % 2) * 6, 16, 10, ("#f2e6d0", "#d8503a", "#6ab84a")[q % 3], 4) for q in range(4))
    o += "".join(f'<path d="M{-60+q*60},{-120-((t*60+q*30)%60):.0f} q-20,-40 6,-80" stroke="#fff" stroke-width="10" fill="none" opacity=".5"/>' for q in range(3))
    return G_(o, x, y, s)


def fogueira(x, y, s=1., t=0.):
    f = 1 + .1 * math.sin(t * 15)
    o = f'<circle cx="0" cy="-60" r="{260*f:.0f}" fill="#ffb040" opacity=".16"/>' + "".join(G_(R_(-90, -14, 180, 28, "#6a4a2a", 12, 6), 0, 0, 1, a) for a in (-20, 20))
    o += G_(forma("M0,-200 C70,-130 80,-60 50,-20 H-50 C-80,-60 -60,-140 0,-200 Z", "#ff8a2a", '<path d="M0,-130 C30,-90 30,-50 10,-24 H-10 C-30,-50 -26,-90 0,-130 Z" fill="#ffe07a"/>', 6), 0, 0, f)
    return G_(o, x, y, s)


def bolsa(x, y, s=1., aberta=0.):
    o = forma("M-100,-40 C-130,40 -100,130 0,130 C100,130 130,40 100,-40 Z", "#a8703a", P_("M-100,-10 Q0,20 100,-10", w=6, c="#7a4a22"), 8)
    o += forma(f"M-100,-40 C-60,{-40-60*aberta:.0f} 60,{-40-60*aberta:.0f} 100,-40 C60,-20 -60,-20 -100,-40 Z", "#2a1e14" if aberta > .3 else "#a8703a", "", 7)
    o += P_("M-40,-60 Q0,-100 40,-60", w=8)
    return G_(o, x, y, s)


def carne(x, y, s=1., brilho=0.):
    o = forma("M-110,-40 C-120,-100 40,-120 100,-70 C150,-30 120,60 30,70 C-60,80 -110,30 -110,-40 Z", "#c8505a", P_("M-70,-40 Q0,-70 60,-40 M-60,10 Q10,-20 70,10", w=7, c="#f2c0b0"), 8)
    if brilho: o = f'<circle r="{160+20*math.sin(brilho*9):.0f}" fill="#b0f0ff" opacity=".35"/>' + o
    return G_(o, x, y, s)


def cajado(x, y, s=1., rot=0, luz=0.):
    o = P_("M0,0 V-420", w=18) + P_("M0,0 V-420", w=9, c="#8a5a36") + forma("M0,-420 C-40,-460 -30,-520 10,-530 C50,-500 40,-450 0,-420 Z", "#b0f0ff", "", 6)
    if luz: o = f'<circle cx="0" cy="-470" r="{90*luz:.0f}" fill="#b0f0ff" opacity=".4"/>' + o
    return G_(o, x, y, s, rot)


def poeira(t, k, n=40, seed=3, cx=540, cy=1400):
    r = random.Random(seed); o = ""
    for _ in range(n):
        a, d, z = r.uniform(0, math.pi * 2), r.uniform(200, 900), r.uniform(.6, 1.4)
        o += f'<circle cx="{cx+d*k*math.cos(a):.0f}" cy="{cy+d*k*math.sin(a)*.6-100*k:.0f}" r="{(60+90*k)*z:.0f}" fill="#8a7a9a" opacity="{max(0,.85-.5*k):.2f}"/>'
    return o


G = T.gente


def gp(kind, expr, x, pes, s, t, ph=0, **k):
    return G(kind, expr, x, pes, s, t, ph, **k)


# ================================================================== CENAS
def a_olho(t, fim=2.3):
    """detalhe enorme: o olho do dragão abre, e no reflexo aparece o grupo pequeno"""
    ab = .3 + .7 * su((t - .15) / .5)
    ref = "".join(character(k, "apavorado", x - 150 * .35, 1180 - 445 * .35, .35) for k, x in ((IR, 470), (MA, 560), (AN, 640)))
    o = olho_dragao(t, ab, ref)
    return lente(t, [(0, 1.35, 540, 980), (fim, 1.0, 540, 960)], o)


def a_andares(t, fim=3.5):
    """a câmera desce pelos andares do labirinto; as almas sobem"""
    o = andares(t)
    return lente(t, [(0, 1.0, 540, -1900), (fim * .8, 1.0, 540, 1050), (fim, 1.05, 540, 1100)], o)


def a_sombra(t, fim=2.7):
    """sombra na parede: o dragão engole a irmã; a sombra se desfaz e sobra a barriga do dragão"""
    o = salao_masmorra() + tochas(t)
    k = su((t - .3) / .8); d = su((t - 1.5) / .8)
    sh = G_(dragao(0, 0, .7, t, 1, .3 + .7 * (1 - k)), 800 - 200 * k, 1200, 1) + G_(character(IA, "apavorado", -150 * .9, -445 * .9, .9), 1200 - 380 * k, 1200 + 40 * k, 1 - .5 * k)
    o += f'<g opacity="{.75*(1-d):.2f}" filter="url(#sb)">{T.SOMB}{sh}</g>'
    r = random.Random(4)
    if d > 0:
        o += "".join(f'<circle cx="{r.uniform(300,1200)+120*d:.0f}" cy="{r.uniform(700,1250)-260*d:.0f}" r="{12*(1-d):.1f}" fill="#6c2957" opacity="{.7*(1-d):.2f}"/>' for _ in range(60))
    o += gp(IR, "apavorado" if t < 1.6 else "furioso", 330, 1560, 1.35, t, 0, R=(12 + 110 * su((t - .5) / .3), 70))
    return lente(t, [(0, 1.15, 760, 1050), (fim, 1.0, 600, 1000)], o)


def a_sacrificio(t, fim=1.8):
    """a irmã ergue o cajado; a luz leva o grupo embora; atrás, a boca do dragão"""
    o = salao_masmorra() + tochas(t) + dragao(150, 1480, .75, t, 1, su(t / .6))
    o += circulo_magico(420, 1500, 300, su(t / .5), t)
    o += gp(IA, "determined", 300, 1520, 1.3, t, 1, R=(140, 110), L=(12, -4))
    o += cajado(430, 1470, 1.0, 14, su(t / .4))
    for i, k in enumerate((IR, MA, AN)):
        op = 1 - su((t - .6 - i * .15) / .5)
        o += f'<g opacity="{op:.2f}">' + gp(k, "apavorado", 120 + i * 160, 1560 - 200 * (1 - op), .9, t, i) + "</g>"
    return lente(t, [(0, 1.0, 540, 1000), (fim, 1.15, 480, 1080)], o)


def a_bolsa(t, fim=3.5):
    """a mão abre a bolsa: vazia (sai só uma traça); a mão larga a bolsa e pega o garfo"""
    o = salao_masmorra() + tochas(t)
    o += R_(-300, 1100, 1700, 900, "#000", 0, 0, .25)
    ab = su((t - .3) / .4)
    o += bolsa(540, 1150, 2.2, ab)
    k = su((t - .8) / 1.0)
    if k > 0: o += G_(forma("M-30,0 C-60,-40 -20,-60 0,-20 C20,-60 60,-40 30,0 C20,20 -20,20 -30,0 Z", "#d8d0c0", "", 4), 540 + 200 * k + 30 * math.sin(t * 8), 1000 - 500 * k, 1.5)
    g = su((t - 2.0) / .5)
    o += G_(P_("M0,0 V-300", w=22) + P_("M0,0 V-300", w=12, c="#c8c4d8") + "".join(P_(f"M{q},-300 V-380", w=10) for q in (-24, 0, 24)), 820, 1400 + 300 * (1 - g), 1.3, -10) if g > 0 else ""
    hx, hy = entre(t, [(0, 700, 1250), (.5, 560, 1050), (1.8, 560, 1050), (2.3, 820, 1200), (fim, 830, 1180)])
    o += T.braco(hx, hy, "#3a7a8a", "#e8c0a0", -10)
    return lente(t, [(0, 1.5, 560, 1100), (1.7, 1.3, 560, 1000), (fim, 1.2, 680, 1120)], o)


def a_grupo(t, fim=4.0):
    """acompanhar de lado: o grupo anda pelo corredor; o anão com a panela, a maga com nojo de tudo"""
    o = salao_masmorra()
    d = (t * 240) % 1700
    o = f'<g transform="translate({-d:.0f},0)">{o}</g><g transform="translate({1700-d:.0f},0)">{salao_masmorra()}</g>'
    o += tocha(900 - (t * 240) % 1100, 800, t, 1.2)
    o += T.anda(t, AN, 300, 1560, 1.05, "orgulhoso", 9, 0)
    o += panela(300, 1100, .55, t, 0, "#5a5f7a")
    o += T.anda(t, IR, 560, 1560, 1.25, "happy", 9, 1)
    o += T.anda(t, MA, 820, 1560, 1.2, "nojo" if t > 1.6 else "desconfiado", 9, 2)
    o += cajado(900, 1500, .9, 8)
    return lente(t, [(0, 1.5, 300, 1150), (1.5, 1.5, 320, 1150), (2.2, 1.55, 800, 1130), (fim, 1.1, 580, 1080)], o)


def a_cogumelo(t, fim=3.2):
    """o cogumelo anda... e vira ensopado na panela; a maga come chorando"""
    o = salao_masmorra() + tocha(160, 800, t, 1.2) + fogueira(540, 1470, 1.1, t)
    vira = su((t - 1.0) / .35)
    o += panela(540, 1290, 1.0, t, 1 if vira > .5 else 0)
    if 0 < vira < 1: o += "".join(f'<circle cx="{540+200*vira*math.cos(q):.0f}" cy="{1250+120*vira*math.sin(q):.0f}" r="{16*(1-vira):.1f}" fill="#ffd34a" stroke="{OL}" stroke-width="3"/>' for q in range(10))
    o += gp(AN, "orgulhoso", 170, 1560, 1.05, t, 0, R=(90, 60))
    if vira < .5: o += cogumelo(80 + 420 * su(t / 1.0), 1380, 1.3 * (1 - vira), t)
    ch = t > 1.8
    o += gp(MA, "nojo" if not ch else "suplicante", 830, 1560, 1.25, t, 2, flip=True, R=(12 + 110 * su((t - 1.8) / .3), 80))
    if ch:
        o += G_(E_(0, 0, 60, 20, "#c8c4d8", 6) + E_(0, -6, 50, 12, "#e0903a", 0), 740, 1050, 1) + "".join(f'<path d="M{790+q*80},{1000+((t*300+q*80)%200):.0f} q-6,14 0,24 q6,-10 0,-24 Z" fill="#8ad0ee" stroke="{OL}" stroke-width="3"/>' for q in range(2))
    return lente(t, [(0, 1.3, 320, 1200), (1.0, 1.2, 500, 1200), (2.0, 1.5, 800, 1100), (fim, 1.5, 800, 1100)], o)


def a_acham(t, fim=1.8):
    """a câmera sobe por cima do grupo e revela o dragão dormindo no salão"""
    o = salao_masmorra() + tochas(t) + dragao(260, 1480, .8, t, .1)
    o += "".join(gp(k, "apavorado", x, 1600, .9, t, i, flip=True) for i, (k, x) in enumerate(((IR, 760), (MA, 880), (AN, 990))))
    return lente(t, [(0, 1.8, 880, 1350), (fim, .9, 560, 1000)], o)


def a_luta(t, fim=2.6):
    """a luta quase mata todos: sombras na parede, o dragão cai e a poeira cobre a tela (emenda pela poeira)"""
    o = salao_masmorra() + tochas(t)
    cai = su((t - 1.0) / .5)
    o += dragao(260, 1480 + 80 * cai, .8, t, 1 - cai, .6 * (1 - cai), cai)
    o += gp(IR, "furioso", 900, 1560, 1.25, t, 0, flip=True, R=(150, 120), L=(140, 90))
    o += G_(P_("M0,0 L0,-300", w=22) + P_("M0,0 L0,-300", w=12, c="#d8e0f0"), 800, 1100, 1.2, -30 - 40 * su(t / .8))
    o = lente(t, [(0, 1.2, 760, 1100), (1.0, 1.0, 560, 1000), (fim, 1.2, 500, 1150)], o)
    k = su((t - 1.4) / 1.0)
    return o + (poeira(t, k) + escuro((t - fim + .35) / .3, "#8a7a9a") if k > 0 else "")


def a_barriga(t, fim=3.4):
    """rosto do irmão -> ele olha para baixo -> os ossos -> abre e revela o grupo em volta"""
    o = salao_masmorra() + tochas(t) + dragao(980, 1500, 1.0, 0, 0, 0, 1)
    o += R_(300, 1500, 480, 90, "#e8e0d0", 10, 6)
    o += ossos_monte(540, 1540, .9)
    o += gp(MA, "apavorado", 900, 1600, 1.1, t, 2, flip=True) + gp(AN, "tired", 130, 1600, 1.0, t, 1)
    o += gp(IR, "surprised" if t < 1.3 else "suplicante", 420, 1480, 1.35, t, 0, R=(12 + 90 * su((t - 1.5) / .3), 80), look=(0, 8 * su((t - .5) / .4)))
    return lente(t, [(0, 3.0, 420, 860), (.5, 2.8, 420, 880), (1.2, 2.2, 540, 1420), (2.3, 2.1, 540, 1440), (fim, 1.0, 540, 1100)], o)


def a_alma(t, fim=2.5):
    """a alma da irmã paira sobre os ossos e vai apagando"""
    o = salao_masmorra() + R_(-900, -900, 2900, 3800, ESC, 0, 0, .45) + tocha(120, 800, t, 1.2)
    o += R_(300, 1500, 480, 90, "#e8e0d0", 10, 6) + ossos_monte(540, 1540, .9)
    k = 1 - .8 * su((t - .6) / 1.6) + .15 * max(0, math.sin(t * 13)) * (t > 1.2)
    o += alma(540, 1120 - 60 * su(t / 2), 1.6, t, k)
    return lente(t, [(0, 1.6, 540, 1250), (fim, 1.9, 540, 1200)], o)


def a_segredo(t, fim=3.5):
    """rosto da maga -> o livro antigo aparece nas mãos dela, se abre e brilha"""
    o = salao_masmorra() + tochas(t) + R_(-900, -900, 2900, 3800, ESC, 0, 0, .3)
    ab = su((t - 1.4) / .4)
    o += gp(MA, "envergonhado" if t < 1.2 else "determined", 540, 1560, 1.45, t, 2, R=(110, 60), L=(110, 60))
    o += livro(540, 1290, .75, ab, su((t - 1.6) / .6))
    o += gp(IR, "surprised", 140, 1620, 1.0, t, 0) + gp(AN, "desconfiado", 950, 1620, .95, t, 1, flip=True)
    return lente(t, [(0, 2.7, 540, 800), (1.1, 2.2, 540, 900), (2.0, 1.3, 540, 1000), (fim, 1.05, 540, 1060)], o)


def a_circulo(t, fim=2.1):
    """vista de cima: o círculo é riscado no chão em volta dos ossos"""
    r = random.Random(8)
    o = f'<rect x="-300" y="-300" width="1700" height="2600" fill="#3a3250"/>' + "".join(R_(i * 170 + (j % 2) * 85 - 300, j * 110 - 300, 170, 110, r.choice(("#463c5e", "#40385a", "#4c4266")), 3, 4) for j in range(24) for i in range(10))
    o += ossos_monte(540, 960, 1.1)
    k = su((t - .1) / 1.5)
    o += circulo_magico(540, 960, 380, k, t, "#e5484d") if True else ""
    a = -math.pi / 2 + 2 * math.pi * k
    o += G_(E_(0, 0, 60, 60, "#f6e0d0", 6) + P_("M0,0 L50,-40", w=14), 540 + 380 * math.cos(a), 960 + 380 * math.sin(a), 1.0)
    o += "".join(G_(E_(0, 0, 70, 70, c, 6) + E_(0, 0, 50, 50, h, 5), x, y, 1) for x, y, c, h in ((140, 380, "#3a7a8a", "#4a2e1e"), (940, 420, "#6a5a3a", "#d9a27c"), (900, 1560, "#e07a2a", "#c8b8e8")))
    return lente(t, [(0, 1.0, 540, 960), (fim, 1.2, 540, 960)], o)


def a_junta(t, fim=2.0):
    """a mão junta os ossos um por um dentro do círculo"""
    o = f'<rect x="-300" y="-300" width="1700" height="2600" fill="#3a3250"/>' + circulo_magico(540, 1100, 520, 1, t, "#e5484d")
    k = su(t / (fim - .2))
    o += ossos_monte(540, 1150, 1.6, k)
    hx, hy = entre(t, [(0, 900, 1500), (.4, 640, 1180), (.7, 900, 1400), (1.1, 560, 1120), (1.4, 900, 1400), (1.8, 600, 1080)])
    o += T.braco(hx, hy, "#e07a2a", "#f6e0d0", -20)
    return lente(t, [(0, 1.3, 560, 1150), (fim, 1.15, 560, 1150)], o)


def a_carne(t, fim=2.0):
    """a carne do dragão flutua para dentro do círculo e brilha"""
    o = salao_masmorra() + R_(-900, -900, 2900, 3800, ESC, 0, 0, .35) + dragao(1150, 1480, .9, 0, 0, 0, 1)
    o += circulo_magico(460, 1500, 320, 1, t, "#e5484d") + ossos_monte(460, 1500, .8)
    k = su((t - .1) / 1.2)
    o += carne(900 - 440 * k, 1200 + 180 * k - 200 * math.sin(math.pi * k), 1.0 - .2 * k, t if k > .8 else 0)
    o += gp(MA, "determined", 200, 1600, 1.15, t, 2, R=(150, 110), L=(150, 110))
    return lente(t, [(0, 1.1, 700, 1250), (fim, 1.3, 480, 1320)], o)


def a_desmaia(t, fim=2.6):
    """a magia suga a maga: a luz sobe, ela cai; as tochas apagam e fica tudo escuro"""
    o = salao_masmorra()
    ap = su((t - 1.3) / .5)
    if ap < 1: o += f'<g opacity="{1-ap:.2f}">{tochas(t)}</g>'
    o += circulo_magico(600, 1500, 330, 1, t, "#b0f0ff") + ossos_monte(600, 1500, .8)
    o += f'<path d="M600,1500 L420,-200 H780 Z" fill="#b0f0ff" opacity="{.35*(1-ap):.2f}"/>'
    cai = su((t - .7) / .5)
    o += G_(gp(MA, "tonto" if t > .6 else "determined", 0, 0, 1.2, t, 2, R=(150, 110), L=(150, 110)), 220, 1560, 1, -80 * cai)
    return lente(t, [(0, 1.1, 500, 1200), (fim, 1.2, 540, 1250)], o) + escuro((t - 1.6) / .8)


def a_acorda(t, fim=2.5):
    """no escuro, um olho abre (detalhe enorme); a câmera abre e mostra a irmã viva e o irmão abraçando"""
    o = salao_masmorra() + tochas(t) + R_(-900, -900, 2900, 3800, ESC, 0, 0, .25)
    ab = su((t - .2) / .4)
    o += gp(IA, "surprised" if t < 1.2 else "smile", 560, 1560, 1.35, t, 1, L=(12 + 60 * su((t - 1.3) / .3), 40))
    abr = su((t - 1.2) / .4)
    o += gp(IR, "rindo" if t > 1.6 else "surprised", 760 - 100 * abr, 1560, 1.3, t, 0, flip=True, R=(12 + 120 * abr, 100 * abr), L=(12 + 120 * abr, 100 * abr))
    o = lente(t, [(0, 6.0, 555, 900), (.7, 5.2, 555, 905), (1.3, 1.4, 580, 1120), (fim, 1.2, 600, 1100)], o)
    return o + escuro(1 - ab) if False else o + (f'<rect x="-100" y="-100" width="1300" height="{max(0,1040*(1-ab)):.0f}" fill="{ESC}"/><rect x="-100" y="{960+ 100 + 960*ab:.0f}" width="1300" height="2000" fill="{ESC}"/>' if ab < 1 else "")


def a_feita(t, fim=2.5):
    """a sombra dela na parede tem, por um instante, a forma do dragão, e se desfaz"""
    o = salao_masmorra() + tocha(1000, 800, t, 1.2) + T.SOMB
    k = su((t - .3) / .5) - su((t - 1.6) / .6)
    o += f'<g opacity="{.7*k:.2f}" filter="url(#sb)">' + G_(dragao(0, 0, .55, t, 1, .2), 480, 1240, 1) + "</g>"
    o += f'<g opacity="{.7*(1-k):.2f}" filter="url(#sb)">' + G_(character(IA, "smile", -150 * 1.3, -445 * 1.3, 1.3), 400, 1300, 1) + "</g>"
    o += gp(IA, "pensativo" if t < 1.6 else "smile", 620, 1560, 1.35, t, 1)
    return lente(t, [(0, 1.0, 540, 1000), (fim, 1.1, 480, 1050)], o)


def a_banquete(t, fim=3.7):
    """o anão cozinha o resto do dragão: ensopado e pizza; todos comemoram em volta da fogueira"""
    o = salao_masmorra() + tochas(t) + dragao(1150, 1480, .8, 0, 0, 0, 1)
    o += fogueira(540, 1470, 1.1, t) + panela(540, 1290, 1.0, t, 1)
    pz = su((t - 1.3) / .4)
    if pz > 0: o += G_(pizza(0, 0, 1.0), 820, 1390 - 60 * math.sin(math.pi * pz), .6 + .4 * pz)
    o += gp(AN, "orgulhoso", 300, 1560, 1.05, t, 0, R=(140, 100))
    o += gp(MA, "rindo" if t > 2.2 else "pensativo", 760, 1560, 1.15, t, 2, flip=True, R=(12 + 100 * su((t - 2.2) / .3), 80))
    o += gp(IA, "rindo", 950, 1580, 1.15, t, 1, flip=True, L=(12 + 110 * su((t - 2.5) / .3), 100))
    o += gp(IR, "gargalhada" if t > 2 else "happy", 120, 1600, 1.2, t, 3, R=(12 + 140 * su((t - 2.0) / .3), 120))
    return lente(t, [(0, 1.5, 420, 1150), (1.2, 1.3, 760, 1250), (fim, 1.0, 540, 1050)], o)


def a_sobe(t, fim=3.0):
    """a câmera sobe pelos andares de volta (loop com o começo)"""
    o = andares(t)
    return lente(t, [(0, 1.05, 540, 1100), (fim, 1.0, 540, -1700)], o)


def a_pergunta(t, fim=2.6):
    """o grupo em volta da fogueira e, na parede, uma placa de madeira com a pergunta"""
    o = salao_masmorra() + tochas(t) + fogueira(540, 1470, 1.1, t)
    o += "".join(gp(k, e, x, 1580, s, t, i, flip=f) for i, (k, e, x, s, f) in enumerate(((AN, "rindo", 200, 1.0, False), (IR, "happy", 380, 1.15, False), (IA, "smile", 720, 1.1, True), (MA, "rindo", 900, 1.1, True))))
    k = su((t - .2) / .4)
    o += G_(R_(-330, -110, 660, 220, "#a8703a", 14, 9) + R_(-310, -90, 620, 180, "#c98d54", 10, 0) + '<text x="0" y="34" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="68" fill="#2b1e12">QUAL É O ANIME?</text>', 540, 560, .3 + .7 * k, -3)
    return lente(t, [(0, 1.0, 540, 900), (fim, 1.05, 540, 880)], o)
