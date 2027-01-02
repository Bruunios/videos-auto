"""Cenas em vetor do Filme em Minutos de 02/01/2027 (tarde): os brinquedos no lixão (versão NOSSA, "descubra qual é"). Estilo das técnicas (bg49).
Brinquedos NOSSOS, desenhados aqui (nada do design oficial): cowboy de pano (chapéu cinza-azulado, camisa verde xadrez, lenço vermelho = marca),
astronauta (roupa branca e laranja, capacete redondo, ESTRELA no peito = marca), vaqueira (chapéu amarelo, trança castanha, camisa roxa),
urso rosa (gravata-borboleta amarela = marca, cheiro de morango), 3 bonequinhos verdes (uma antena, dois olhos).
Cenários NOVOS: lixao (montanha de lixo em camadas, guindaste, gaivotas), forno (fosso de fogo visto de cima da esteira), quarto_dono (batente com as marcas
de altura, caixas), creche_janela (creche vista de fora, pela janela), rua_quintal (gramado da casa da menina, fim de tarde)."""
import math, random
import bg49 as T
from bg49 import *  # noqa
from bichos import OL, P_, E_, G_, forma, esc, cla, car_p
from bg33 import _gr, R_, nuvem, solz, arvore, moita
from chars import character

ESC = "#1a1420"
FOGO = "#ff7a2a"


def escuro(k, c=ESC):
    return f'<rect x="-900" y="-900" width="2900" height="3800" fill="{c}" opacity="{max(0, min(1, k)):.2f}"/>' if k > 0 else ""


# ------------------------------------------------------------------ brinquedos
def _rosto(expr, t, ph=0., pele="#f2d2b0", y=0):
    pisca = ((t + ph) % 3.1) < .12
    o = ""
    fecha = expr in ("fecha", "dorme") or pisca
    for sx in (-1, 1):
        if fecha: o += P_(f"M{sx*34-16},{y} q16,10 32,0", w=7)
        else:
            r = 20 if expr in ("medo", "grito", "surpreso") else 16
            o += E_(sx * 34, y, r * .8, r, "#fff", 5) + E_(sx * 34 + 2, y + 2, 8, 10, OL, 0) + E_(sx * 34 + 5, y - 3, 3, 3, "#fff", 0)
    if expr in ("bravo", "mau"): o += P_(f"M-56,{y-34} L-18,{y-22} M56,{y-34} L18,{y-22}", w=8)
    elif expr in ("medo", "grito", "triste"): o += P_(f"M-54,{y-24} L-18,{y-36} M54,{y-24} L18,{y-36}", w=7)
    else: o += P_(f"M-54,{y-32} q18,-10 36,0 M54,{y-32} q-18,-10 -36,0", w=6)
    m = {"feliz": f"M-30,{y+34} q30,30 60,0", "ri": f"M-34,{y+30} q34,44 68,0 Z", "grito": f"M-22,{y+30} q22,60 44,0 q-22,-14 -44,0 Z",
         "medo": f"M-24,{y+44} q24,-16 48,0", "triste": f"M-24,{y+46} q24,-20 48,0", "mau": f"M-34,{y+30} q40,26 70,-10", "bravo": f"M-24,{y+40} h48",
         "surpreso": f"M-12,{y+36} q12,26 24,0 q-12,-12 -24,0 Z", "fecha": f"M-20,{y+38} q20,8 40,0", "dorme": f"M-14,{y+40} q14,6 28,0"}.get(expr, f"M-30,{y+34} q30,26 60,0")
    o += P_(m, f="#7a2a30" if m.endswith("Z") else "none", w=7)
    return o


def _braco(x, y, ang, comp, cor, mao="#f2d2b0"):
    a = math.radians(ang); ex, ey = x + comp * math.sin(a), y + comp * math.cos(a)
    return P_(f"M{x},{y} L{ex:.0f},{ey:.0f}", w=34) + P_(f"M{x},{y} L{ex:.0f},{ey:.0f}", w=22, c=cor) + E_(ex, ey, 18, 18, mao, 6)


def cowboy(x, y, s=1., t=0., expr="feliz", L=20, R=-20, ph=0., anda_=0.):
    b = 4 * math.sin(t * 3 + ph); a = math.sin(t * 10) * anda_
    o = "".join(G_(P_("M0,0 V150", w=38) + P_("M0,0 V150", w=26, c="#3a5aa8") + forma("M-24,140 H40 Q52,170 20,176 H-24 Z", "#6a3a1e", "", 6), dx, -190, 1, 14 * a * sd) for dx, sd in ((-24, 1), (24, -1)))
    o += _braco(-60, -330 + b, 340 - L, 130, "#3a9a6a") + _braco(60, -330 + b, 20 - R, 130, "#3a9a6a")
    o += forma(f"M-66,{-350+b} H66 L60,-180 H-60 Z", "#3a9a6a", "".join(P_(f"M{-60+q*30},{-350+b} V-180", w=5, c="#2e7a52") for q in range(5)) + "".join(P_(f"M-66,{-330+q*40+b} H66", w=5, c="#2e7a52") for q in range(4)), 7)
    o += R_(-62, -200, 124, 22, "#6a3a1e", 4, 6) + E_(0, -190, 16, 12, "#e0c060", 4)
    o += forma(f"M-50,{-360+b} L0,{-320+b} L50,{-360+b} L0,{-300+b} Z", "#e5383b", "", 6)               # lenço = marca
    o += E_(0, -440 + b, 74, 84, "#f2d2b0", 7) + G_(_rosto(expr, t, ph), 0, -440 + b)
    o += forma(f"M-130,{-500+b} Q0,{-470+b} 130,{-500+b} Q120,{-470+b} 90,{-470+b} H-90 Q-120,{-470+b} -130,{-500+b} Z", "#5a6a8a", "", 7) + forma(f"M-64,{-500+b} C-64,{-600+b} 64,{-600+b} 64,{-500+b} Z", "#5a6a8a", P_(f"M-64,{-520+b} H64", w=10, c="#3a4a6a"), 7)
    return G_(o, x, y, s)


def astro(x, y, s=1., t=0., expr="feliz", L=20, R=-20, ph=1.):
    b = 4 * math.sin(t * 3 + ph)
    o = "".join(G_(P_("M0,0 V130", w=50) + P_("M0,0 V130", w=38, c="#f2f2f8") + R_(-28, 110, 56, 40, "#ff8a2a", 8, 6), dx, -160) for dx in (-30, 30))
    o += _braco(-80, -300 + b, 340 - L, 120, "#f2f2f8", "#ff8a2a") + _braco(80, -300 + b, 20 - R, 120, "#f2f2f8", "#ff8a2a")
    o += forma(f"M-84,{-330+b} H84 Q96,-240 70,-160 H-70 Q-96,-240 -84,{-330+b} Z", "#f2f2f8", f'<path d="M-84,{-270+b} H84 V{-230+b} H-84 Z" fill="#ff8a2a"/>' + R_(-40, -300 + b, 80, 60, "#5a5f7a", 8, 5), 7)
    o += forma(f"M0,{-316+b} l10,22 h24 l-20,14 l8,24 l-22,-14 l-22,14 l8,-24 l-20,-14 h24 Z", "#ffd34a", "", 4)        # estrela = marca
    o += E_(0, -420 + b, 70, 76, "#f2d2b0", 7) + G_(_rosto(expr, t, ph), 0, -420 + b)
    o += f'<ellipse cx="0" cy="{-420+b}" rx="104" ry="108" fill="#bfe9fa" opacity=".28" stroke="{OL}" stroke-width="7"/>' + P_(f"M-60,{-480+b} q20,-30 50,-36", w=8, c="#fff")
    return G_(o, x, y, s)


def vaqueira(x, y, s=1., t=0., expr="feliz", L=20, R=-20, ph=2.):
    b = 4 * math.sin(t * 3 + ph)
    o = "".join(G_(P_("M0,0 V150", w=32) + P_("M0,0 V150", w=20, c="#f2e6d0") + forma("M-18,130 H30 Q44,164 14,170 H-18 Z", "#8a4a2a", "", 6), dx, -190) for dx in (-20, 20))
    o += _braco(-52, -330 + b, 340 - L, 130, "#8a5ad8") + _braco(52, -330 + b, 20 - R, 130, "#8a5ad8")
    o += forma(f"M-56,{-350+b} H56 L50,-180 H-50 Z", "#8a5ad8", "".join(E_(-30 + q * 30, -280 + (q % 2) * 40, 8, 8, "#fff3d8", 0) for q in range(3)), 7)
    o += P_(f"M60,{-440+b} q60,80 20,180", w=30) + P_(f"M60,{-440+b} q60,80 20,180", w=18, c="#6a3a1e") + E_(80, -260 + b, 14, 10, "#ffd34a", 4)
    o += E_(0, -440 + b, 70, 80, "#f2d2b0", 7) + G_(_rosto(expr, t, ph), 0, -440 + b)
    o += forma(f"M-120,{-496+b} Q0,{-470+b} 120,{-496+b} Q110,{-466+b} 80,{-466+b} H-80 Q-110,{-466+b} -120,{-496+b} Z", "#f2c24a", "", 7) + forma(f"M-58,{-496+b} C-58,{-590+b} 58,{-590+b} 58,{-496+b} Z", "#f2c24a", P_(f"M-58,{-514+b} H58", w=9, c="#d89a2a"), 7)
    return G_(o, x, y, s)


def urso(x, y, s=1., t=0., expr="feliz", L=20, R=-20, ph=3., preso=0.):
    b = 4 * math.sin(t * 2.6 + ph); c = "#f29ac0"
    o = "".join(E_(dx, -50, 56, 60, c, 7) + E_(dx, -30, 30, 26, "#ffd0e0", 0) for dx in (-60, 60))
    o += _braco(-100, -250 + b, 340 - L, 100, c, c) + _braco(100, -250 + b, 20 - R, 100, c, c)
    o += E_(0, -180 + b, 120, 130, c, 7) + E_(0, -160 + b, 74, 84, "#ffd0e0", 0)
    o += E_(-86, -430 + b, 40, 40, c, 7) + E_(86, -430 + b, 40, 40, c, 7) + E_(0, -350 + b, 110, 100, c, 7) + E_(0, -320 + b, 50, 36, "#ffd0e0", 0) + E_(0, -334 + b, 16, 12, "#6a2a3a", 0)
    o += G_(_rosto(expr, t, ph), 0, -380 + b, .8) + forma(f"M-40,{-262+b} L0,{-246+b} L40,{-262+b} V{-222+b} L0,{-238+b} L-40,{-222+b} Z", "#ffd34a", "", 5)  # gravata = marca
    return G_(o, x, y, s)


def morango_cheiro(x, y, t, s=1.):
    o = ""
    for q in range(3):
        k = (t * .6 + q / 3) % 1
        o += f'<g opacity="{.9*math.sin(math.pi*k):.2f}" transform="translate({x+30*math.sin(k*7+q):.0f},{y-200*k:.0f}) scale({s*(.6+.5*k):.2f})">' + forma("M0,-30 C30,-30 40,0 20,30 Q0,50 -20,30 C-40,0 -30,-30 0,-30 Z", "#e5383b", "".join(E_(a, b, 3, 4, "#ffe07a", 0) for a, b in ((-10, -6), (10, 0), (0, 14))), 4) + forma("M-20,-30 L0,-44 L20,-30 Z", "#4aa83a", "", 4) + "</g>"
    return o


def alien(x, y, s=1., t=0., expr="ooh", ph=0., pula=0.):
    j = abs(math.sin(t * 8 + ph)) * 30 * pula
    o = forma("M-60,0 C-70,-80 -50,-150 0,-150 C50,-150 70,-80 60,0 Z", "#7ad84a", '<path d="M-60,-20 H60 V0 H-60 Z" fill="#5ab83a"/>', 6)
    o += P_("M0,-150 V-200", w=7) + E_(0, -206, 12, 12, "#ffd34a", 5)
    for sx in (-1, 1): o += E_(sx * 22, -100, 16, 20, "#fff", 5) + E_(sx * 22, -96, 8, 10, OL, 0)
    o += (E_(0, -60, 14, 12, OL, 0) if expr == "ooh" else P_("M-20,-66 q20,20 40,0", w=6))
    return G_(o, x, y - j, s)


def mao_humana(x, y, s=1., rot=0, pele="#e8b894", manga="#3a6ab8"):
    o = P_("M0,0 L0,600", w=150) + P_("M0,0 L0,600", w=132, c=manga) + E_(0, -20, 70, 64, pele, 8) + "".join(P_(f"M{-42+q*28},-60 v-60", w=40) + P_(f"M{-42+q*28},-60 v-60", w=26, c=pele) for q in range(4))
    return G_(o, x, y, s, rot)


def garra(x, y, s=1., ab=1., t=0.):
    o = P_("M0,-2000 V-40", w=26) + P_("M0,-2000 V-40", w=14, c="#c8c4d8") + R_(-80, -70, 160, 80, "#e5c02a", 12, 8)
    for sd in (-1, 0, 1):
        a = sd * (18 + 22 * ab) if sd else 0
        o += G_(P_("M0,0 L0,160 L-30,220", w=30) + P_("M0,0 L0,160 L-30,220", w=18, c="#e5c02a"), sd * 50, 0, 1, a + (8 if sd == 0 else 0))
    return G_(o, x, y, s)


# ------------------------------------------------------------------ cenários
_LX = None


def lixao_fundo():
    """montanha de lixo em 3 camadas (chão y≈1500), guindaste e gaivotas são somados na cena"""
    global _LX
    if _LX is None:
        r = random.Random(21)
        o = _gr("#8a9ab8", "#e8d8b8", -2400, 1200)
        for camada, (yb, cor, n) in enumerate(((900, "#7a7890", 14), (1200, "#8a7a6a", 18), (1500, "#6a5a4a", 22))):
            pts = " ".join(f"L{x},{yb - r.randint(120, 380)}" for x in range(-400, 1600, 140))
            o += f'<path d="M-400,{yb} {pts} L1600,{yb} V2400 H-400 Z" fill="{cor}" stroke="{OL}" stroke-width="7"/>'
            for _ in range(n):
                X, Y = r.randint(-300, 1400), yb - r.randint(0, 200)
                k = r.choice(("saco", "caixa", "lata", "pneu", "garrafa"))
                if k == "saco": o += forma(f"M{X-40},{Y} C{X-50},{Y-60} {X+50},{Y-60} {X+40},{Y} Z", r.choice(("#2a2a34", "#3a3a4a", "#4a5a3a")), "", 5)
                elif k == "caixa": o += R_(X - 40, Y - 60, 80, 60, "#c8985a", 4, 5) + P_(f"M{X-40},{Y-40} H{X+40}", w=4, c="#a87a3a")
                elif k == "lata": o += R_(X - 16, Y - 40, 32, 40, r.choice(("#e5484d", "#3a8ad8", "#c8c4d8")), 4, 5)
                elif k == "pneu": o += E_(X, Y - 30, 40, 30, "#2a2a34", 6) + E_(X, Y - 30, 16, 12, "#6a6a7a", 4)
                else: o += R_(X - 10, Y - 50, 20, 50, "#7ad0b4", 6, 4)
        _LX = o
    return _LX


def gaivotas(t, n=5):
    return "".join(f'<path d="M{(q*260+t*90)%1500-200:.0f},{300+q*70+20*math.sin(t*3+q):.0f} q30,-{20+10*math.sin(t*9+q):.0f} 60,0 q30,-{20+10*math.sin(t*9+q):.0f} 60,0" stroke="{OL}" stroke-width="7" fill="none"/>' for q in range(n))


def esteira(y, t, v=120, x0=-300, x1=1400, h=70):
    d = (t * v) % 80
    o = R_(x0, y, x1 - x0, h, "#3a3a44", 16, 8) + "".join(R_(x - d, y + 6, 60, h - 12, "#5a5a68", 6, 4) for x in range(x0, x1 + 80, 80))
    o += "".join(E_(x, y + h, 26, 26, "#8a86a0", 6) for x in range(x0 + 40, x1, 200))
    return o


def brilho_fogo(t, k=1.):
    f = 1 + .06 * math.sin(t * 13)
    return f'<rect x="-900" y="-900" width="2900" height="3800" fill="{FOGO}" opacity="{.22*k*f:.2f}"/>'


def chamas(y, t, n=14, s=1.):
    o = ""
    for q in range(n):
        x = -100 + q * 100; h = (160 + 80 * math.sin(t * 9 + q * 1.7)) * s
        o += forma(f"M{x-70},{y} C{x-60},{y-h*.6} {x-10},{y-h*.8} {x+10},{y-h} C{x+30},{y-h*.7} {x+70},{y-h*.5} {x+70},{y} Z", "#ff8a2a", f'<path d="M{x-30},{y} C{x-20},{y-h*.4} {x},{y-h*.5} {x+10},{y-h*.6} C{x+20},{y-h*.4} {x+30},{y-h*.3} {x+30},{y} Z" fill="#ffe07a"/>', 5)
    return o


def forno(t):
    """fosso de fogo visto do alto da esteira"""
    o = f'<rect x="-900" y="-900" width="2900" height="3800" fill="#2a1a1a"/>'
    o += f'<path d="M-300,600 L180,1300 H900 L1400,600 Z" fill="#4a2a22" stroke="{OL}" stroke-width="8"/>'
    o += f'<ellipse cx="540" cy="1500" rx="520" ry="200" fill="#ff5a1a"/>' + chamas(1560, t, 14, 1.4) + f'<circle cx="540" cy="1500" r="700" fill="#ffb040" opacity="{.18+.05*math.sin(t*11):.2f}"/>'
    return o


def quarto_dono():
    o = _gr("#bfe0f0", "#e8f4fa", -300, 1500) + R_(-300, 1480, 1700, 900, "#c89a6a", 0, 8) + "".join(P_(f"M-300,{1540+q*70} H1400", w=5, c="#a87a4a") for q in range(8))
    o += R_(560, 200, 420, 1300, "#fff3e0", 6, 9) + R_(600, 240, 340, 1240, "#d8b890", 4, 7) + E_(900, 900, 16, 16, "#e0c060", 5)   # porta com batente
    o += R_(80, 260, 340, 360, "#8ad0ee", 8, 8) + P_("M250,260 V620 M80,440 H420", w=7) + R_(60, 610, 380, 26, "#fff", 6, 6)
    o += R_(100, 760, 320, 200, "#5a8ad8", 8, 7) + '<text x="260" y="880" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="64" fill="#fff">GOL!</text>'   # pôster
    for q, (x, y, w, h) in enumerate(((80, 1240, 280, 240), (120, 1040, 220, 200), (390, 1300, 220, 180))):
        o += R_(x, y, w, h, "#c8985a", 4, 7) + P_(f"M{x},{y+30} H{x+w}", w=5, c="#a87a3a")
    o += '<text x="220" y="1380" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="40" fill="#5a3a1e">FACULDADE</text>'
    return o


def creche_fora(t):
    o = _gr("#6ac0f4", "#eafaff", -300, 1200) + solz(880, 260, 80) + nuvem(200 + 10 * t, 300, 1.1)
    o += R_(-100, 380, 1280, 1120, "#ffd070", 8, 9) + "".join(R_(-100, 380 + q * 60, 1280, 30, "#ffc050", 0, 0) for q in range(18)) + forma("M-160,400 L540,120 L1240,400 Z", "#e5484d", "".join(P_(f"M{-100+q*80},400 l30,-60", w=5, c="#c8303a") for q in range(18)), 9)
    o += R_(140, 560, 800, 620, "#fff8e8", 10, 9) + "".join(P_(f"M{140+q*200},560 V1180", w=7) for q in range(1, 4)) + P_("M140,870 H940", w=7)
    o += "".join(E_(80 + q * 180, 460, 40, 40, ("#e5484d", "#3a8ad8", "#ffd34a", "#3a9a5a", "#8a5ad8", "#ff9ac0")[q], 6) for q in range(6))
    o += R_(-300, 1480, 1700, 900, "#7ccc58", 0, 8) + G_(moita(0, 0, 1.0, "#4aa04a", "#ff7ab0"), 80, 1480) + G_(moita(0, 0, .9), 1000, 1480)
    o += R_(-300, 1180, 1700, 300, "#e6dccb", 0, 0)
    return o


def quintal_tarde(t):
    o = _gr("#ff9a6a", "#ffe2a0", -300, 1200) + solz(820, 420, 110, "#ffd070")
    o += T._predios(31, 1100, 200, 420, ["#f0a088", "#e8b08a", "#d8a0a8"], -300, 1400)
    o += R_(560, 560, 560, 560, "#ffe0b0", 8, 9) + forma("M520,580 L840,360 L1160,580 Z", "#a85a4a", "", 9) + R_(780, 840, 140, 280, "#8a5a36", 6, 7) + R_(620, 680, 120, 120, "#8ad0ee", 6, 7)
    o += R_(-300, 1100, 1700, 1300, "#7ccc58", 0, 8) + "".join(G_(moita(0, 0, .5), x, 1110) for x in (40, 300, 1040)) + arvore(120, 1120, 1.5)
    o += R_(-300, 1090, 1700, 20, "#fff", 0, 0) + "".join(R_(x, 1000, 20, 100, "#fff", 4, 5) for x in range(-280, 1400, 70))
    return o + f'<rect x="-300" y="-300" width="1700" height="2600" fill="#ff8a3a" opacity=".12"/>'


# ================================================================== CENAS
def f_olho(t, fim=2.5):
    """rosto do cowboy com o fogo refletido no olho -> a câmera abre: os brinquedos deslizam na esteira para o fogo"""
    o = forno(t) + brilho_fogo(t)
    o += f'<g transform="translate(0,-300)">' + esteira(1100, t, 60) + "</g>"
    o += vaqueira(300, 800, .75, t, "medo") + cowboy(540, 800, .8, t, "medo", 30, -30) + astro(780, 800, .75, t, "medo") + alien(950, 800, .6, t, "ooh")
    return lente(t, [(0, 4.2, 540, 450), (.6, 3.4, 540, 470), (1.6, 1.15, 540, 900), (fim, 1.05, 540, 920)], o)


def f_desce(t, fim=3.2):
    """a câmera desce pela montanha do lixão até o fosso de fogo"""
    o = f'<g transform="translate(0,-1500)">{lixao_fundo()}{gaivotas(t)}</g>'
    o += f'<g transform="translate(0,700)">{forno(t)}</g>'
    o += G_(cowboy(0, 0, .5, t, "medo") + vaqueira(110, 0, .45, t, "medo") + astro(-120, 0, .45, t, "medo"), 540, 200 + 300 * su(t / fim), 1)
    return lente(t, [(0, 1.0, 540, -900), (fim * .85, 1.0, 540, 1300), (fim, 1.05, 540, 1350)], o) + brilho_fogo(t, su((t - 1.5) / 1.))


def f_humano(t, fim=3.1):
    """a bota enorme de um trabalhador passa; os brinquedos gritam e ninguém ouve"""
    o = lixao_fundo() + gaivotas(t)
    bx = entre(t, [(0, 1500), (fim, -600)])[0]
    o += cowboy(300, 1520, .55, t, "grito", 160, -40) + vaqueira(430, 1520, .5, t, "grito", 160, -160) + astro(560, 1520, .5, t, "grito", 40, -160)
    for q in range(3):
        k = (t * 2 + q / 3) % 1; o += f'<path d="M{330+q*120},{1180-60*k:.0f} q{-20-10*k:.0f},-20 0,-40" stroke="#fff" stroke-width="8" fill="none" opacity="{1-k:.2f}"/>'
    o += G_(P_("M0,-1400 V-300", w=260) + P_("M0,-1400 V-300", w=240, c="#e07a2a") + forma("M-150,-320 H180 C300,-300 340,-160 320,0 H-160 Z", "#4a3a2a", P_("M-150,-60 H320", w=10, c="#2a1e14"), 9), bx, 1560, 1.0)
    o += G_(R_(-200, -200, 400, 160, "#3a3a44", 60, 8) + E_(-160, -120, 60, 70, "#e5484d", 6), bx + 40, 300, 1)   # fones do trabalhador lá em cima
    return lente(t, [(0, 1.5, 440, 1250), (fim, 1.1, 480, 1150)], o)


def f_dono(t, fim=3.9):
    """a mão risca no batente a altura do dono, marca por marca; depois larga o saco preto na calçada (o engano)"""
    o = quarto_dono()
    for q in range(5):
        k = su((t - .2 - q * .25) / .2)
        if k > 0: o += P_(f"M600,{1380-q*170} h{50*k:.0f}", w=9, c="#2b2833")
    hy = 1380 - 170 * min(4, max(0, (t - .2) / .25))
    o += mao_humana(700, hy + 40, .55, -70) if t < 1.8 else ""
    k = su((t - 1.9) / 1.0)
    if k > 0:
        o += R_(-300, -300, 1700, 2600, "#000", 0, 0, .0)
        o += G_(forma("M-160,0 C-200,-120 -120,-260 0,-270 C120,-260 200,-120 160,0 Z", "#2a2a34", P_("M-40,-260 q40,-40 80,0", w=8), 8), 540, 1000 + 480 * k ** 2, 1.2)
    return lente(t, [(0, 1.5, 700, 1100), (1.2, 1.5, 700, 700), (1.9, 1.0, 540, 960), (fim, 1.1, 540, 1150)], o)


def f_creche(t, fim=4.0):
    """pela janela da creche: os brinquedos chegam; o urso rosa vem receber, com o cheirinho de morango"""
    o = creche_fora(t)
    den = R_(0, 0, 800, 620, "#fff0d0", 0, 0) + R_(0, 480, 800, 140, "#ffb0c0", 0, 0) + "".join(E_(60 + q * 130, 120, 24, 24, c, 5) for q, c in enumerate(("#e5484d", "#3a8ad8", "#ffd34a", "#3a9a5a", "#8a5ad8", "#ff9ac0")))
    ch = su((t - .3) / .8)
    den += cowboy(120 + 120 * ch, 560, .4, t, "feliz") + vaqueira(220 + 110 * ch, 560, .36, t, "feliz") + astro(20 + 110 * ch, 560, .36, t, "feliz")
    u = su((t - 1.4) / .6)
    den += urso(800 - 260 * u, 580, .55, t, "feliz", 20, -20 - 120 * su((t - 2.2) / .3)) + morango_cheiro(800 - 260 * u, 300, t, .7)
    o += f'<svg x="140" y="560" width="800" height="620" viewBox="0 0 800 620">{den}</svg>' + "".join(P_(f"M{140+q*200},560 V1180", w=7) for q in range(1, 4)) + P_("M140,870 H940", w=7)
    return lente(t, [(0, .95, 540, 900), (1.3, 1.2, 540, 870), (fim, 1.7, 700, 900)], o)


def f_ditador(t, fim=2.8):
    """o urso sorri, mas a sombra dele na parede cresce e vira um ditador"""
    o = _gr("#fff0d0", "#ffd8b0", -300, 1500) + R_(-300, 1480, 1700, 900, "#ffb0c0", 0, 8) + T.SOMB
    o += "".join(E_(80 + q * 200, 300, 40, 40, c, 6) for q, c in enumerate(("#e5484d", "#3a8ad8", "#ffd34a", "#3a9a5a", "#8a5ad8", "#ff9ac0")))
    k = su((t - 1.0) / .8)
    o += f'<g opacity=".8" filter="url(#sb)">' + G_(urso(0, 0, 1, t, "mau", 60, -60), 600, 1480, 1.0 + 1.6 * k) + "</g>"
    o += urso(420, 1560, 1.0, t, "feliz" if t < 1.4 else "mau", 20, -20)
    o += cowboy(880, 1580, .7, t, "medo" if t > 1.4 else "feliz") + alien(1000, 1590, .5, t)
    return lente(t, [(0, 1.5, 420, 1200), (1.0, 1.2, 480, 1150), (fim, .95, 560, 1000)], o)


def f_aliens(t, fim=4.6):
    """os três bonequinhos verdes olham para cima: uma garra de brinquedo, e eles só dizem 'oooh'"""
    o = _gr("#fff0d0", "#ffd8b0", -300, 1500) + R_(-300, 1480, 1700, 900, "#ffb0c0", 0, 8)
    o += R_(260, 200, 560, 1280, "#3a8ad8", 20, 9) + R_(300, 260, 480, 700, "#bfe9fa", 10, 7) + "".join(E_(360 + q * 90, 900, 30, 30, c, 5) for q, c in enumerate(("#e5484d", "#ffd34a", "#3a9a5a", "#ff9ac0", "#8a5ad8"))) + R_(300, 1020, 480, 200, "#2a5ab8", 10, 7) + E_(460, 1100, 30, 30, "#e5484d", 6)
    o += garra(540, 420 + 30 * math.sin(t * 2), .8, .5 + .5 * math.sin(t * 3))
    for q in range(3):
        o += alien(380 + q * 160, 1560, .9, t, "ooh", q * .7, .4 if t > 1.5 else 0)
    for q in range(4):
        k = (t * .7 + q / 4) % 1
        o += G_(forma("M0,-24 L6,-6 L24,0 L6,6 L0,24 L-6,6 L-24,0 L-6,-6 Z", "#fff6c8", "", 4), 380 + q * 110, 1200 - 300 * k, math.sin(math.pi * k))
    return lente(t, [(0, 1.6, 540, 1380), (1.5, 1.5, 540, 1300), (3.0, 1.35, 540, 700), (fim, 1.0, 540, 960)], o)


def f_mapa(t, fim=2.5):
    """vista de cima: o caminho da creche até a casa do dono é riscado no mapa"""
    pts = [(300, 1500), (300, 1100), (780, 1100), (780, 600), (460, 600), (460, 260)]
    seg = [math.dist(a, b) for a, b in zip(pts, pts[1:])]; tot = sum(seg); d = su(t / (fim - .2)) * tot
    path = "M" + " L".join(f"{a},{b}" for a, b in pts)
    o = T._cidade() + f'<path d="{path}" stroke="{OL}" stroke-width="30" fill="none" stroke-linejoin="round" stroke-dasharray="{d:.0f} 9999"/><path d="{path}" stroke="#e5383b" stroke-width="18" fill="none" stroke-linejoin="round" stroke-dasharray="{d:.0f} 9999"/>'
    o += G_(R_(-70, -50, 140, 100, "#ffd070", 10, 7) + forma("M-86,-46 L0,-110 L86,-46 Z", "#e5484d", "", 7), 300, 1560, 1.1)
    o += G_(R_(-60, -50, 120, 100, "#7fb4f5", 10, 7) + forma("M-76,-46 L0,-104 L76,-46 Z", "#5a6a8a", "", 7), 460, 200, 1.1)
    return lente(t, [(0, 1.5, 300, 1400), (fim, 1.15, 540, 880)], o)


def f_cacamba(t, fim=3.6):
    """o urso aponta; os brinquedos caem na caçamba; a tampa fecha e a tela escurece (emenda pelo escuro)"""
    o = _gr("#5a6a8a", "#8a9ab8", -300, 1300) + R_(-300, 1480, 1700, 900, "#5a5f7a", 0, 8)
    o += forma("M160,1000 H920 L880,1500 H200 Z", "#3a9a5a", "".join(P_(f"M{200+q*120},1000 V1500", w=6, c="#2e7a48") for q in range(7)), 9)
    o += urso(1000, 1560, .8, t, "mau", 20, -20 - 140 * su((t - .2) / .3))
    for i, f in enumerate((cowboy, vaqueira, astro)):
        k = su((t - .5 - i * .2) / .5)
        o += f(300 + i * 220, 900 + 600 * k ** 2, .55, t, "grito", 160, -160) if k < 1 else ""
    tampa = su((t - 1.9) / .5)
    o += G_(R_(-380, -30, 760, 50, "#2e7a48", 10, 8), 540, 1000, 1, -100 + 100 * tampa)
    return lente(t, [(0, 1.0, 560, 1100), (1.8, 1.0, 560, 1100), (fim, 2.2, 540, 1040)], o) + escuro((t - 2.5) / .6)


def f_caminhao(t, fim=3.0):
    """caminhão de lado, com a cidade correndo; a caçamba vira e tudo cai na esteira"""
    if t < 1.5:
        v = 700; o = _gr("#8a9ab8", "#e8d8b8", -300, 1200)
        p = T._predios(41, 1200, 280, 520, ["#8a8aa0", "#9a8a8a", "#7a8a9a"], 0, 1800)
        d = (v * .4 * t) % 1800; o += f'<g transform="translate({-d:.0f},0)">{p}</g><g transform="translate({1800-d:.0f},0)">{p}</g>'
        o += R_(-300, 1380, 1700, 900, "#5a5f7a", 0, 8) + "".join(R_(x - (v * t) % 300, 1600, 150, 24, "#8b8798", 4, 0) for x in range(0, 1700, 300))
        o += G_(R_(-420, -380, 560, 340, "#3a9a5a", 12, 9) + R_(160, -300, 260, 260, "#e5c02a", 16, 9) + R_(220, -270, 150, 110, "#bfe9fa", 8, 6) + "".join(G_(E_(0, 0, 70, 70, "#2a2a34", 8) + E_(0, 0, 26, 26, "#8a86a0", 5), a, -30, 1, t * 900) for a in (-280, 0, 300)), 560, 1440 + 6 * math.sin(t * 20))
        return lente(t, [(0, 1.0, 540, 1100), (1.5, 1.1, 560, 1150)], o)
    o = lixao_fundo() + esteira(1300, t, 160)
    k = t - 1.5
    o += cowboy(200 + 160 * k, 1300, .45, t, "medo") + vaqueira(60 + 160 * k, 1300, .42, t, "medo") + astro(340 + 160 * k, 1300, .42, t, "medo") + urso(500 + 160 * k, 1300, .42, t, "medo")
    return lente(t, [(0, 1.3, 400, 1200), (fim, 1.15, 560, 1150)], o)


def f_escapa(t, fim=2.7):
    """o urso escapa pela escadinha e olha para trás; os outros ficam na esteira"""
    o = lixao_fundo() + brilho_fogo(t, .4) + esteira(1300, t, 100)
    o += R_(880, 700, 20, 620, "#c8c4d8", 5, 6) + R_(980, 700, 20, 620, "#c8c4d8", 5, 6) + "".join(R_(880, 760 + q * 110, 120, 16, "#c8c4d8", 4, 5) for q in range(5))
    sb = su((t - .3) / 1.2)
    o += urso(940, 1300 - 520 * sb, .45, t, "mau" if t > 1.6 else "medo", 160, -160)
    o += cowboy(300 + 40 * t, 1300, .45, t, "bravo", 120, -30) + vaqueira(160 + 40 * t, 1300, .42, t, "medo") + astro(440 + 40 * t, 1300, .42, t, "surpreso")
    return lente(t, [(0, 1.3, 500, 1150), (1.3, 1.5, 900, 900), (fim, 1.2, 700, 1000)], o)


def f_forno(t, fim=2.3):
    """a câmera passa pela beirada e olha para baixo: o forno gigante"""
    o = forno(t)
    o += f'<g transform="translate(0,-700)">' + esteira(1100, t, 60) + cowboy(440, 1100, .45, t, "medo") + vaqueira(560, 1100, .42, t, "medo") + "</g>"
    return lente(t, [(0, 1.4, 540, 380), (fim, 1.0, 540, 1100)], o)


def f_maos(t, fim=2.9):
    """close: a vaqueira grita e estica a mão até a mão do astronauta"""
    k = su((t - .6) / .6)
    o = forno(t) + f'<g transform="translate(0,-500)">' + esteira(1300, t, 40) + cowboy(320, 1300, .6, t, "medo") + vaqueira(540, 1300, .56, t, "grito" if t < 1.2 else "medo", 20, -20 - 70 * k) + astro(760, 1300, .56, t, "medo", 20 + 70 * k, -20) + "</g>" + brilho_fogo(t, 1.3)
    return lente(t, [(0, 3.2, 540, 560), (1.0, 3.0, 600, 600), (fim, 2.6, 650, 640)], o)


def _fila(t, n_maos=0., olhos="medo"):
    o = forno(t)
    o += f'<g transform="translate(0,-500)">' + esteira(1300, t, 40)
    quem = (urso, cowboy, vaqueira, astro) if False else (alien, cowboy, vaqueira, astro, alien)
    xs = (120, 320, 540, 760, 960)
    for i, (f, x) in enumerate(zip((cowboy, vaqueira, astro, cowboy, astro), xs)):
        pass
    o += cowboy(320, 1300, .6, t, olhos, 100 * (n_maos > .2), -100 * (n_maos > .5)) + vaqueira(540, 1300, .56, t, olhos, 100 * (n_maos > .5), -100 * (n_maos > .7)) + astro(760, 1300, .56, t, olhos, 100 * (n_maos > .7), -100 * (n_maos > .9))
    o += alien(140, 1300, .5, t, "ooh") + alien(960, 1300, .5, t, "ooh", 1) if False else ""
    o += "</g>"
    return o


def f_todos(t, fim=2.6):
    """um por um, todos dão as mãos; a luz do fogo sobe"""
    k = su(t / (fim - .3))
    o = _fila(t, k) + brilho_fogo(t, 1 + k * .6)
    return lente(t, [(0, 2.4, 540, 600), (fim, 1.9, 540, 620)], o)


def f_fecham(t, fim=2.4):
    """ninguém corre mais: fecham os olhos, juntos; a câmera recua devagar"""
    o = _fila(t, 1, "medo" if t < .8 else "fecha") + brilho_fogo(t, 1.7)
    return lente(t, [(0, 2.9, 540, 560), (fim, 1.9, 540, 640)], o)


def f_garra(t, fim=3.2):
    """uma luz vem de cima, e a garra enorme desce (revelação)"""
    o = _fila(t, 1, "fecha" if t < 1.2 else "surpreso") + brilho_fogo(t, 1.4)
    l = su((t - .2) / .6)
    o += f'<path d="M380,-400 L120,1100 H960 L700,-400 Z" fill="#fff6c8" opacity="{.4*l:.2f}"/>'
    gy = entre(t, [(1.0, -600), (2.4, 560)])[0]
    o += garra(540, gy, 1.5, 1.)
    return lente(t, [(0, 1.9, 540, 640), (1.0, 1.0, 540, 600), (fim, .9, 540, 700)], o)


def f_salvos(t, fim=3.7):
    """a garra sobe com todos pendurados; na cabine, os bonequinhos verdes comemoram"""
    o = forno(t) + brilho_fogo(t, .8)
    y = entre(t, [(0, 900), (2.0, 200)])[0]
    o += garra(540, y - 150, 1.2, .25) + cowboy(460, y + 240, .45, t, "ri", 170, 20) + vaqueira(590, y + 240, .42, t, "ri", 30, -170) + astro(700, y + 300, .4, t, "ri", 170, -40)
    o += R_(-300, 1350, 700, 700, "#e5c02a", 20, 9) + R_(-220, 1400, 520, 240, "#bfe9fa", 10, 7)
    o += "".join(alien(-100 + q * 140, 1620, .75, t, "ri", q, 1) for q in range(3))
    return lente(t, [(0, 1.1, 540, 900), (1.8, 1.0, 540, 700), (fim, 1.2, 200, 1350)], o)


def f_urso_preso(t, fim=3.1):
    """acompanhar de lado: o caminhão de lixo passa com o urso amarrado na grade da frente, na chuva"""
    v = 500; o = _gr("#5a6a8a", "#8a9ab8", -300, 1300)
    p = T._predios(43, 1200, 280, 520, ["#6a6a80", "#7a6a70", "#5a6a7a"], 0, 1800)
    d = (v * .4 * t) % 1800; o += f'<g transform="translate({-d:.0f},0)">{p}</g><g transform="translate({1800-d:.0f},0)">{p}</g>'
    o += R_(-300, 1380, 1700, 900, "#4a4f6a", 0, 8)
    tx = 420 + 30 * math.sin(t * 1.5)
    o += G_(R_(-520, -420, 640, 380, "#3a9a5a", 12, 9) + R_(120, -330, 300, 290, "#e5c02a", 16, 9) + R_(200, -300, 160, 110, "#bfe9fa", 8, 6) + R_(400, -200, 40, 160, "#8a86a0", 6, 7) + "".join(P_(f"M400,{-190+q*36} h40", w=5) for q in range(5)) + "".join(G_(E_(0, 0, 70, 70, "#2a2a34", 8) + E_(0, 0, 26, 26, "#8a86a0", 5), a, -30, 1, t * 700) for a in (-380, -60, 280)), tx, 1440 + 5 * math.sin(t * 18))
    o += urso(tx + 470, 1340, .38, t, "triste", 90, -90) + P_(f"M{tx+400},{1250} L{tx+540},{1250}", w=10, c="#c8a050")
    o += "".join(f'<path d="M{(q*97+t*200)%1400-100:.0f},{(q*173+t*1400)%2000-100:.0f} l-14,40" stroke="#bfe9fa" stroke-width="5" opacity=".6"/>' for q in range(60))
    return lente(t, [(0, 1.0, 560, 1100), (1.2, 1.6, 880, 1250), (fim, 1.6, 880, 1250)], o)


def f_bilhete(t, fim=2.8):
    """a mão do cowboy escreve o bilhete com o endereço"""
    o = _gr("#fff0d0", "#f2d8b0", -300, 1600) + R_(-300, 1100, 1700, 1200, "#a8703a", 0, 8) + "".join(P_(f"M-300,{1160+q*70} H1400", w=5, c="#8a5a2a") for q in range(12))
    o += G_(R_(-300, -200, 600, 400, "#fffaf0", 6, 8) + "".join(P_(f"M-260,{-120+q*70} H260", w=4, c="#c8d8e8") for q in range(6)), 540, 1100, 1, -4)
    k = su((t - .2) / 1.8)
    linha = "Rua dos Ipês, 48"
    n = int(len(linha) * k)
    o += f'<text x="290" y="1110" font-family="Poppins" font-weight="700" font-size="52" fill="#2b2833" transform="rotate(-4 540 1100)">{linha[:n]}</text>'
    px = 300 + 480 * k
    o += G_(R_(-14, -150, 28, 130, "#3a8ad8", 5, 6) + forma("M-14,-20 H14 L0,16 Z", "#f4d9b0", "", 5), px, 1110, 1.1, 24) + G_(E_(0, 0, 60, 54, "#f2d2b0", 7), px + 40, 1140, 1) + P_(f"M{px+60},1160 L{px+300},1500", w=70) + P_(f"M{px+60},1160 L{px+300},1500", w=52, c="#3a9a6a")
    return lente(t, [(0, 1.5, 480, 1080), (fim, 1.2, 540, 1100)], o)


def f_entrega(t, fim=3.9):
    """no quintal, fim de tarde: o dono entrega a caixa para a menina e brinca com os brinquedos uma última vez"""
    o = quintal_tarde(t)
    o += T.gente("theo", "smile" if t < 2 else "rindo", 330, 1560, 1.25, t, 0, R=(12 + 100 * su((t - .2) / .4), 60))
    o += T.gente("menina_caixa_c", "encantado", 720, 1580, 1.0, t, 1, flip=True, L=(12 + 100 * su((t - .8) / .3), 60), R=(12 + 100 * su((t - .8) / .3), 60))
    o += R_(430, 1180, 200, 150, "#c8985a", 6, 7)
    up = su((t - 1.8) / .6)
    o += astro(520, 1250 - 200 * up + 20 * math.sin(t * 6), .3, t, "ri", 170, -170) + cowboy(620, 1250 - 120 * up, .3, t, "ri") + vaqueira(420, 1250, .28, t, "ri")
    return lente(t, [(0, 1.5, 520, 1200), (1.6, 1.3, 540, 1150), (fim, 1.0, 540, 1050)], o)


def f_pergunta(t, fim=3.1):
    """os brinquedos na caixa no gramado; na lateral da caixa, a pergunta"""
    o = quintal_tarde(t)
    k = su((t - .1) / .4)
    o += R_(200, 1150, 680, 380, "#c8985a", 10, 9) + forma("M200,1150 L120,1020 H800 L880,1150 Z", "#d8a86a", "", 8)
    o += cowboy(380, 1150, .42, t, "feliz", 60, -20) + vaqueira(540, 1150, .4, t, "ri", 20, -80) + astro(700, 1150, .4, t, "feliz", 60, -60) + alien(280, 1160, .35, t, "ri", 0, .6)
    o += G_('<text x="0" y="0" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="66" fill="#2b1e12">QUAL É O FILME?</text>', 540, 1380, .4 + .6 * k)
    return lente(t, [(0, 1.2, 540, 1200), (fim, 1.05, 540, 1150)], o)
