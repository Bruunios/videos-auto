"""Cenas em vetor do Studio Anime Flash de 02/01/2027 (a menina que a escola evita), no estilo das técnicas (bg49).
Cenários NOVOS: sala_fundo (sala de aula vista do fundo, janelas com cerejeiras), sala_cima (sala vista de cima),
banheiro_escola (azulejo, espelhos, pias, cabines), bairro_cerejeiras (vista de cima com o caminho), banheiro_cortado (banheiro | corredor).
Todas as funções a_* recebem t em segundos e devolvem a tela inteira (use com T.TELA)."""
import math, random
import bg49 as T
from bg49 import *  # noqa
from bichos import OL, P_, E_, G_, forma, esc, cla
from bg33 import _gr, R_, nuvem, solz, arvore, moita
import bg48 as _b48

FONT = 'font-family="Poppins" font-weight="700"'


def txt(s, x, y, fs=40, c="#2b2833", anc="middle", rot=0, o=1):
    return f'<text x="{x}" y="{y}" text-anchor="{anc}" {FONT} font-size="{fs}" fill="{c}" opacity="{o:.2f}" transform="rotate({rot} {x} {y})">{s}</text>'


def petala(x, y, s=1., rot=0, c="#ffb8cf"):
    return G_(forma("M0,-22 C16,-22 22,-6 14,8 L0,22 L-14,8 C-22,-6 -16,-22 0,-22 Z", c, '<path d="M0,-14 V12" stroke="#ff8ab0" stroke-width="3"/>', 3), x, y, s, rot)


def petalas(t, n=26, seed=3, x0=-100, x1=1180, y0=-200, y1=2000, v=140, s=1.):
    r = random.Random(seed); o = ""
    for i in range(n):
        x = r.uniform(x0, x1); ph = r.uniform(0, 6); sp = r.uniform(.6, 1.3)
        y = y0 + (r.uniform(0, y1 - y0) + v * sp * t) % (y1 - y0)
        o += petala(x + 40 * math.sin(t * 1.6 + ph), y, s * r.uniform(.6, 1.2), (t * 90 * sp + ph * 60) % 360)
    return o


def cerejeira(x, y, s=1.):
    o = forma("M-30,0 C-26,-120 -44,-220 -20,-330 L20,-330 C30,-220 22,-120 34,0 Z", "#7a4a34", '<path d="M-6,-60 q-10,-60 4,-140" stroke="#5e3626" stroke-width="6" fill="none"/>', 7)
    o += P_("M0,-300 C-80,-360 -160,-380 -220,-440", w=22, c="#7a4a34") + P_("M0,-300 C80,-360 150,-390 210,-460", w=22, c="#7a4a34")
    for a, b, rr in ((-200, -480, 130), (-60, -560, 150), (110, -540, 140), (230, -460, 120), (-150, -380, 110), (140, -400, 110), (10, -430, 120)):
        o += E_(a, b, rr, rr * .86, "#ffc4d8", 7) + E_(a - rr * .3, b - rr * .3, rr * .4, rr * .3, "#ffe0ea", 0)
        o += "".join(E_(a + rr * .6 * math.cos(q), b + rr * .5 * math.sin(q), 9, 9, "#ff8ab0", 0) for q in (0.5, 1.9, 3.3, 4.6))
    return G_(o, x, y, s)


# ------------------------------------------------------------------ sala vista do fundo
_SALA = None


def sala_fundo():
    global _SALA
    if _SALA is None:
        o = _gr("#f4ead8", "#e8dcc4", -200, 1200)
        o += "".join(P_(f"M-300,{y} H1400", w=3, c="#e0d2b8") for y in range(-100, 1150, 90))
        # janelas à esquerda com cerejeiras lá fora
        for i, x in enumerate((-260, 60)):
            o += R_(x, 160, 280, 520, "#8ad0f4", 8, 8) + f'<g clip-path="none">' + cerejeira(x + 140, 760, .55) + "</g>" + P_(f"M{x+140},160 V680 M{x},420 H{x+280}", w=10, c="#f8f4ec") + R_(x - 14, 680, 308, 30, "#d8c8a8", 4, 6)
            o += f'<path d="M{x+20},700 L{x+260},700 L{x+420},1180 L{x-120},1180 Z" fill="#fff6d0" opacity=".28"/>'
        # lousa
        o += R_(380, 190, 660, 360, "#2f5a48", 10, 9) + R_(366, 540, 688, 26, "#c8a070", 6, 6) + "".join(R_(420 + q * 40, 528, 26, 10, c, 3, 0) for q, c in enumerate(("#fff", "#ffd34a", "#ff9ac0")))
        o += P_("M430,260 q60,-20 120,0 t120,0", w=6, c="#e8f0e8") + P_("M430,330 h240 M430,380 h180 M720,300 l60,60 m0,-60 l-60,60", w=6, c="#d8e8d8") + E_(880, 420, 60, 40, "none", 0) + P_("M830,440 q50,-90 100,0", w=6, c="#ffe07a")
        o += E_(1000, 120, 46, 46, "#fff", 7) + P_("M1000,120 V92 M1000,120 L1020,130", w=6)
        o += R_(1060, 260, 120, 300, "#c98d54", 6, 7) + "".join(R_(1072 + (q % 2) * 50, 276 + (q // 2) * 66, 42, 54, c, 3, 4) for q, c in enumerate(("#fff", "#ffe9a0", "#ff9ac0", "#bfe9fa", "#fff", "#ffd34a", "#d8f0e0", "#fff")))
        # piso em perspectiva
        o += f'<path d="M-300,1120 H1400 V2200 H-300 Z" fill="#c89a62"/>' + "".join(P_(f"M{540+k*60},1120 L{540+k*260},2200", w=4, c="#a87a46") for k in range(-12, 13)) + "".join(P_(f"M-300,{1120+d} H1400", w=3, c="#b4864e") for d in (60, 150, 270, 430, 640))
        o += R_(-300, 1100, 1700, 30, "#8a6a4a", 0, 6)
        _SALA = o
    return _SALA


def carteira(x, y, s=1., vazia=False):
    """carteira vista de frente (cobre a parte de baixo de quem está atrás). (x, y) = meio do tampo"""
    o = R_(-130, -14, 260, 30, "#d8a868", 6, 6) + R_(-118, 16, 236, 90, "#b8864e", 4, 6) + P_("M-108,106 V250 M108,106 V250", w=12) + P_("M-108,106 V250 M108,106 V250", w=6, c="#8a8aa0")
    if not vazia: o += R_(-70, -30, 80, 16, "#f8f4ec", 3, 4) + R_(30, -26, 60, 12, "#3a8ad8", 3, 4)
    return G_(o, x, y, s)


def aluno(kind, expr, x, y, s, t, ph=0, **k):
    """aluno 'sentado': mostra só até o tampo (a carteira fica na frente)"""
    return gente(kind, expr, x, y + 300 * s, s, t, ph, **k) + carteira(x, y + 60 * s, s * 1.05)


# ------------------------------------------------------------------ sala vista de cima
def _carteira_cima(x, y, r=0):
    return G_(R_(-48, -34, 96, 60, "#d8a868", 5, 5) + R_(-30, 34, 60, 30, "#8a8aa0", 5, 4), x, y, 1, r)


def sala_cima(t, cheia=0., seed=4):
    """a menina no meio; cheia=0: as carteiras em volta vazias e a turma espremida nas bordas; cheia=1: todo mundo perto"""
    r = random.Random(seed)
    o = f'<rect x="-600" y="-400" width="2300" height="2800" fill="#c89a62"/>' + "".join(P_(f"M{x},-400 V2400", w=5, c="#b4864e") for x in range(-600, 1700, 70))
    o += R_(-600, -400, 2300, 150, "#e8dcc4", 0, 7) + R_(200, -330, 680, 60, "#2f5a48", 6, 6)
    for x in (-600, 1560): o += R_(x, -400, 140, 2800, "#e8dcc4", 0, 7)
    o += "".join(f'<path d="M1420,{y} L1100,{y+160} L1100,{y+420} L1420,{y+340} Z" fill="#fff6d0" opacity=".25"/>' for y in (100, 700, 1300))
    cols = [-260, 30, 320, 610, 900, 1190]; rows = [120, 420, 720, 1020, 1320, 1620]
    cores = ["#2a3454", "#2a3454", "#3a4462"]; cab = ["#3a2a20", "#6a4232", "#141014", "#8a5a34", "#c8904a", "#1e1410"]
    gc, gr_ = 2, 3
    for i, x in enumerate(cols):
        for j, y in enumerate(rows):
            o += _carteira_cima(x, y)
            d = max(abs(i - gc), abs(j - gr_))
            if (i, j) == (gc, gr_):
                continue
            longe = d >= 2
            if longe or cheia > .5:
                ph = r.uniform(0, 6)
                if longe and cheia < .5:                     # espremidos nas bordas, olhando pra ela
                    dx = -70 if i < gc else (70 if i > gc else 0); dy = -60 if j < gr_ else 60
                else: dx = dy = 0
                a = math.degrees(math.atan2(rows[gr_] - y, cols[gc] - x)) + 90
                o += G_(T._deci(0, 0, r.choice(cores), r.choice(cab), a, t * .3, ph), x + dx + 4 * math.sin(t * 3 + ph), y + dy + 60, 2.6)
    # a menina: de cima, com o cabelo comprido espalhado
    x, y = cols[gc], rows[gr_] + 60
    o += f'<g transform="translate({x},{y}) scale(3.4)"><ellipse cx="4" cy="10" rx="20" ry="16" fill="#1a1226" opacity=".22"/><ellipse rx="13" ry="19" fill="#2a3454" stroke="{OL}" stroke-width="2.6"/><path d="M-12,-14 C-20,10 -14,30 0,34 C14,30 20,10 12,-14 Z" fill="#141018" stroke="{OL}" stroke-width="2.4"/><circle cy="-6" r="10" fill="#141018" stroke="{OL}" stroke-width="2.4"/></g>'
    return o


# ------------------------------------------------------------------ olho enorme
def olho(t, abre=1., firme=0., fios=1.):
    o = f'<rect x="-100" y="-100" width="1300" height="2200" fill="#f6e6da"/>' + E_(540, 980, 700, 380, "#f0d6c6", 0)
    a = 200 * abre
    o += f'<path d="M120,980 Q540,{980-a*1.5-40*firme:.0f} 960,980 Q540,{980+a*1.2:.0f} 120,980 Z" fill="#fff" stroke="{OL}" stroke-width="16"/>'
    if abre > .15:
        o += f'<clipPath id="ol"><path d="M120,980 Q540,{980-a*1.5-40*firme:.0f} 960,980 Q540,{980+a*1.2:.0f} 120,980 Z"/></clipPath><g clip-path="url(#ol)">' + E_(560 + 14 * math.sin(t * 1.3), 990, 190, 190, "#3a2a44", 8) + E_(560, 990, 110, 110, "#141018", 0) + E_(500, 930, 46, 40, "#fff", 0) + E_(610, 1050, 18, 16, "#fff", 0) + "</g>"
    o += P_(f"M100,{990-a*1.2:.0f} Q540,{900-a*1.7-50*firme:.0f} 980,{960-a*1.1:.0f}", w=26)
    o += "".join(P_(f"M{200+q*90},{980-a*1.05-q*2:.0f} l{-16+q*4},-44", w=10) for q in range(9))
    sob = 520 - 120 * firme
    o += P_(f"M180,{sob} Q540,{sob-120-60*firme:.0f} 900,{sob+40}", w=40, c="#3a2a20")
    # fios de cabelo por cima, que se abrem
    for q in range(11):
        x = -60 + q * 120; ab = (1 - fios) * (-520 if x < 540 else 520) * (1 - abs(x - 540) / 1400)
        o += P_(f"M{x+ab*.2:.0f},-120 C{x+30*math.sin(t*1.4+q)+ab*.6:.0f},600 {x-40+ab:.0f},1300 {x+20+ab*1.2:.0f},2100", w=74, c="#141018")
        o += P_(f"M{x+ab*.2+14:.0f},-120 C{x+44+ab*.6:.0f},600 {x-26+ab:.0f},1300 {x+34+ab*1.2:.0f},2100", w=8, c="#3a3450")
    return o


# ------------------------------------------------------------------ banheiro
_BAN = None


def banheiro_fundo():
    global _BAN
    if _BAN is None:
        o = f'<rect x="-300" y="-200" width="1700" height="1400" fill="#d8ecec"/>'
        o += "".join(P_(f"M-300,{y} H1400", w=3, c="#b4d2d4") for y in range(-200, 1200, 70)) + "".join(P_(f"M{x},-200 V1200", w=3, c="#b4d2d4") for x in range(-300, 1400, 70))
        o += R_(-300, 700, 1700, 40, "#7ab8c0", 0, 5)
        for x in (-160, 200, 560):
            o += R_(x, 250, 280, 330, "#b8d8e8", 8, 8) + R_(x + 16, 266, 248, 298, "#dff4ff", 4, 0) + P_(f"M{x+40},290 l60,-10 M{x+40},330 l140,-24", w=8, c="#ffffff") + R_(x - 20, 600, 320, 60, "#f4f4f4", 20, 7) + E_(x + 140, 620, 70, 18, "#c8d8e0", 4) + P_(f"M{x+140},560 v40 h20", w=9, c="#a8b0c0")
        o += R_(70, 600, 40, 60, "#ff9ac0", 10, 5) + R_(440, 606, 30, 54, "#8ad0ee", 10, 5)
        # cabines à direita, portas em fila
        for k in range(3):
            x = 900 + k * 180
            o += R_(x, 120, 170, 1040, "#e89a8a" if k != 1 else "#d8887a", 6, 8) + E_(x + 140, 640, 10, 10, "#f8f4ec", 4) + R_(x + 30, 160, 110, 50, "#f0aa9a", 4, 4)
        o += R_(980, 340, 120, 160, "#fffaf0", 4, 5) + txt("LIMPEZA", 1040, 380, 24, "#e5484d") + P_("M1000,410 h80 M1000,440 h60 M1000,470 h70", w=4, c="#8a8aa0")
        o += f'<path d="M-300,1160 H1400 V2200 H-300 Z" fill="#c8d4dc"/>' + "".join(P_(f"M{540+k*70},1160 L{540+k*300},2200", w=4, c="#aab8c4") for k in range(-12, 13)) + "".join(P_(f"M-300,{1160+d} H1400", w=4, c="#aab8c4") for d in (70, 170, 300, 480, 700))
        o += R_(-300, 1140, 1700, 30, "#7ab8c0", 0, 6) + E_(120, 1400, 120, 24, "#a8c8d8", 0, ) + R_(680, 1060, 80, 110, "#5a8ad0", 8, 6) + R_(690, 1040, 60, 24, "#3a6ab0", 6, 5)
        _BAN = o
    return _BAN


def porta_ban(x, y, ab=0.):
    """porta de entrada do banheiro (ab 0 fechada, 1 aberta para dentro)"""
    w = 300 * (1 - .8 * ab)
    return R_(x - 20, y - 20, 340, 1100, "#7a5a3a", 6, 8) + R_(x, y, 300, 1080, "#2a2230", 0, 0) + R_(x, y, w, 1080, "#f2c4a0", 6, 8) + E_(x + w - 40, y + 560, 16, 16, "#c8a040", 5)


# ------------------------------------------------------------------ bairro de cima, com cerejeiras
_BAI = None


def bairro_cima():
    global _BAI
    if _BAI is None:
        r = random.Random(9)
        o = f'<rect x="-700" y="-900" width="2500" height="3700" fill="#9ad47a"/>'
        o += f'<path d="M-700,900 H1800 V1020 H-700 Z M380,-900 H500 V2800 H380 Z" fill="#e6dcc8" stroke="{OL}" stroke-width="6"/>'
        o += f'<path d="M-700,1700 H1800 V1800 H-700 Z" fill="#e6dcc8" stroke="{OL}" stroke-width="6"/>'
        tel = ["#d8583e", "#e08a4a", "#b84a6a", "#4a8ab0", "#8a6ab8"]
        for x in range(-640, 1700, 220):
            for y in (-820, -560, -300, 80, 330, 580, 1120, 1380, 1880, 2140):
                if 330 < x < 560: continue
                c = r.choice(tel); w, h = r.randint(130, 170), r.randint(140, 180)
                o += f'<g transform="translate({x},{y})"><rect x="12" y="14" width="{w}" height="{h}" fill="#1a1226" opacity=".2"/>' + R_(0, 0, w, h, c, 4, 5) + f'<path d="M0,0 L{w/2},{h/2} L{w},0 Z" fill="{cla(c,.2)}"/>' + P_(f"M0,0 L{w/2},{h/2} L{w},0 M0,{h} L{w/2},{h/2} L{w},{h}", w=3) + "</g>"
        # escola (prédio grande em U) no alto
        o += R_(560, -820, 900, 520, "#f0e4c8", 8, 8) + R_(620, -760, 780, 400, "#d8c8a4", 4, 5) + R_(840, -560, 340, 240, "#8ad0a0", 4, 5) + E_(1010, -440, 60, 60, "#ffffff", 5) + txt("ESCOLA", 1010, -650, 64, "#8a3a2a")
        for x, y in ((320, 700), (560, 650), (320, 1150), (560, 1250), (320, 1550), (560, 1500), (320, 300), (560, 250), (320, -100), (560, -150)):
            o += E_(x, y + 10, 90, 70, "#1a1226", 0, ) .replace('fill="#1a1226"', 'fill="#1a1226" opacity=".18"') + E_(x, y, 86, 74, "#ffc4d8", 6) + E_(x - 24, y - 20, 34, 24, "#ffe0ea", 0) + "".join(E_(x + 50 * math.cos(q), y + 40 * math.sin(q), 8, 8, "#ff8ab0", 0) for q in (0.4, 1.8, 3.1, 4.5))
        _BAI = o
    return _BAI


# ================================================================== CENAS
def a_olho(t, fim=2.4):
    o = olho(t, .35 + .65 * su((t - .2) / .6), 0, 1 - .9 * su((t - .9) / .9))
    return lente(t, [(0, 1.25, 540, 980), (fim, 1.0, 540, 980)], o)


def a_sala_abre(t, fim=2.4):
    o = sala_cima(t, 0)
    return lente(t, [(0, 4.2, 320, 1000), (.9, 1.6, 320, 880), (fim, .95, 380, 880)], o)


def a_turma_medo(t, fim=2.7):
    o = sala_fundo()
    vira = su((t - .55) / .25)
    # a turma, espremida à esquerda
    for i, (k, x, y, s) in enumerate((("leo", 130, 1000, .9), ("pri", 360, 1020, .9), ("caio", 100, 1250, 1.15), ("malu", 380, 1270, 1.15))):
        pulo = vira * (30 + 10 * i) * (1 if t < 1.4 else .6)
        o += aluno(k, "smile" if t < .6 else ("apavorado" if i % 2 else "surprised"), x - pulo * .8, y - pulo * .6, s, t, i, L=(12 + 100 * vira, 40), R=(12 + 110 * vira * (i % 2), 30))
    # o lápis que voa
    if t > .6:
        k = min(1, (t - .6) / .7); o += G_(R_(-60, -8, 120, 16, "#ffd34a", 4, 4) + forma("M60,-8 L84,0 L60,8 Z", "#f4d9b0", "", 3), 360 + 300 * k, 1180 - 380 * k + 500 * k * k, 1, 720 * k)
    o += aluno("menina_sombra_c", "neutral" if t < .5 else "confuso", 780, 1120, 1.18, t, 2, look=(-7 * vira, 2))
    o += carteira(560, 1440, 1.0, True) + carteira(980, 1440, 1.0, True)
    return lente(t, [(0, 1.5, 800, 1050), (.55, 1.15, 640, 1100), (fim, 1.0, 540, 1050)], o)


def _fantasma_sombra(k, t):
    """sombra de fantasma de cabelo comprido, braços pra frente; k=0..1 tamanho"""
    b = 10 * math.sin(t * 3)
    return (f'<path d="M-120,-520 C-140,-640 140,-640 120,-520 L170,-120 C120,-100 60,-140 0,-110 C-60,-140 -120,-100 -170,-120 Z" fill="#3a2248" opacity=".7"/>'
            f'<path d="M-100,-380 C-260,{-400+b} -360,{-360+b} -420,{-380+b} M100,-380 C260,{-400-b} 360,{-360-b} 420,{-380-b}" stroke="#3a2248" stroke-width="60" stroke-linecap="round" fill="none" opacity=".7"/>'
            f'<path d="M-120,-560 C-160,-300 -180,-100 -200,0 L200,0 C180,-100 160,-300 120,-560 Z" fill="#3a2248" opacity=".55"/>')


def a_sombra(t, fim=3.2):
    o = _gr("#f4ead8", "#e6d8bc", -200, 1300) + f'<path d="M-100,-100 L700,-100 L1100,1300 L-100,1300 Z" fill="#fff6d0" opacity=".35"/>' + R_(-300, 1240, 1700, 30, "#8a6a4a", 0, 6) + f'<rect x="-300" y="1270" width="1700" height="900" fill="#c89a62"/>' + "".join(P_(f"M{540+k*60},1270 L{540+k*260},2200", w=4, c="#a87a46") for k in range(-12, 13))
    o += R_(880, 300, 200, 260, "#c98d54", 6, 7) + R_(900, 320, 160, 220, "#fff", 4, 4) + txt("AVISOS", 980, 360, 28, "#8a3a2a") + P_("M920,400 h120 M920,440 h90 M920,480 h110", w=5, c="#8a8aa0")
    g = su((t - .3) / 1.0)
    o += T.SOMB + f'<g filter="url(#sb)" opacity="{.35+.5*g:.2f}">' + gente("menina_sombra_c", "creepy", 640 + 40 * g, 1250 + 30 * g, 1.3 + 1.3 * g, t, 0, R=(12 + 120 * g, 70 * g), L=(12 + 120 * g, 70 * g), tilt=-6 * g) + "</g>"
    o += gente("menina_sombra_c", "neutral" if t < 1.6 else "sad", 430, 1560, 1.35, t, 0, look=(-4, 4))
    for i, (k, x) in enumerate((("theo", 60), ("nina", 1010))):
        v = su((t - 1.2 - i * .2) / .3)
        o += gente(k, "smile" if v < .5 else "gritando", x, 1640, 1.0, t, i + 2, flip=i == 1, R=(12 + 118 * v, 50 * v), L=(12 + 100 * v * (i == 1), 60 * v))
    return lente(t, [(0, 1.05, 520, 1250), (1.3, 1.0, 560, 960), (fim, 1.12, 560, 1000)], o)


def a_sombra_some(t, fim=1.8):
    """a sombra de fantasma se desfaz em pontinhos e vira a sombra de duas pessoas de mão dada"""
    o = _gr("#f4ead8", "#e6d8bc", -200, 1300) + R_(-300, 1240, 1700, 30, "#8a6a4a", 0, 6) + f'<rect x="-300" y="1270" width="1700" height="900" fill="#c89a62"/>'
    r = random.Random(7); k = su(t / .8)
    if k < 1: o += T.SOMB + f'<g filter="url(#sb)" opacity="{.85*(1-k):.2f}">' + gente("menina_sombra_c", "creepy", 680, 1280, 2.6, t, 0, R=(132, 70), L=(132, 70), tilt=-6) + "</g>"
    for _ in range(60):
        a, b = r.uniform(-300, 300), r.uniform(-900, 0)
        if 0 < k < 1: o += f'<circle cx="{650+a+80*k:.0f}" cy="{1250+b-160*k:.0f}" r="{10*(1-k):.1f}" fill="#3a2248" opacity="{.6*(1-k):.2f}"/>'
    m = su((t - .7) / .5)
    for dx in (-110, 110):
        o += f'<g opacity="{.55*m:.2f}" transform="translate({650+dx},1250) scale(1.3)"><circle cy="-420" r="60" fill="#3a2248"/><path d="M-60,-350 H60 L80,0 H-80 Z" fill="#3a2248"/></g>'
    o += f'<path d="M570,{1250-390*1.3+140} H730" stroke="#3a2248" stroke-width="40" opacity="{.55*m:.2f}"/>'
    o += gente("menina_sombra_c", "envergonhado" if t < .9 else "suplicante", 420, 1560, 1.35, t, 0, R=(12 + 80 * m, 30 * m), look=(4, -3))
    return lente(t, [(0, 1.12, 560, 1000), (fim, 1.0, 540, 980)], o)


def a_mapa(t, fim=2.8):
    o = bairro_cima()
    pts = [(440, 1660), (440, 960), (440, 300), (440, -200), (700, -200), (900, -300)]
    seg = [math.dist(a, b) for a, b in zip(pts, pts[1:])]; tot = sum(seg)
    d = su((t - .6) / (fim - .9)) * tot
    dd = "M" + " L".join(f"{a},{b}" for a, b in pts)
    o += f'<path d="{dd}" stroke="{OL}" stroke-width="30" fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="{d:.0f} 9999"/><path d="{dd}" stroke="#ff8ab0" stroke-width="16" fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="{d:.0f} 9999"/>'
    # o garoto perdido andando pro lado errado e voltando
    gx = 440 - 260 * su(t / .6) + 260 * su((t - .6) / .4)
    o += T._deci(gx, 960 - 30 * t, "#2a3454", "#6a3a1e", -90 if t < .6 else 0, t, 0)
    o += T._deci(460, 1000, "#2a3454", "#141018", -90, 0, 1)
    if t < .8: o += G_(txt("?", 0, 0, 90, "#e5484d"), gx + 40, 880, 1 + .2 * math.sin(t * 9))
    return lente(t, [(0, 2.2, 440, 980), (.8, 1.6, 460, 760), (fim, 1.0, 560, 400)], o) + petalas(t, 10, 5, v=90, s=1.2)


def a_cerejeira(t, fim=2.1):
    o = _gr("#8ad0f4", "#e6f7ff", -200, 1300) + nuvem(200, 300, 1.1) + R_(620, 420, 640, 700, "#f0e4c8", 8, 8) + "".join(R_(660 + (q % 4) * 140, 480 + (q // 4) * 150, 100, 90, "#bfe9fa", 4, 5) for q in range(12)) + R_(580, 380, 720, 60, "#8a3a2a", 6, 7)
    o += f'<path d="M-300,1180 H1400 V2200 H-300 Z" fill="#8ac86a"/><path d="M380,1180 L700,1180 L1100,2200 L-100,2200 Z" fill="#e6dcc8" stroke="{OL}" stroke-width="6"/>' + cerejeira(170, 1250, 1.3)
    p = su((t - .15) / .3)
    o += gente("garoto_sol_c", "confuso" if t < .5 else ("surprised" if t < 1.0 else "happy"), 760, 1600, 1.35, t, 1, flip=True, look=(-6, 0), R=(12 + 90 * su((t - 1.2) / .3), 40))
    o += gente("menina_sombra_c", "envergonhado" if t < 1.2 else "smile", 380, 1600, 1.35, t, 0, L=(12 + 118 * p, 70 * p), look=(6, -4))
    o += petalas(t, 30, 2, v=160)
    # a pétala que cresce e cobre a tela (emenda por forma)
    k = (t - (fim - .55)) / .55
    if k > 0:
        q = min(1, k) ** 2.2; o += petala(560, 1000 - 200 * (1 - q), .5 + 60 * q, 30 * (1 - q), "#ffb8cf")
    return lente(t, [(0, 1.0, 540, 1100), (fim - .6, 1.15, 560, 1120), (fim, 1.3, 560, 1040)], o) if k <= 0 else (lente(t, [(0, 1.0, 540, 1100), (fim - .6, 1.15, 560, 1120)], o))


def a_corredor(t, fim=4.0):
    o = str(_b48.corredor_escola()) + petalas(t, 6, 8, v=60, s=.8)
    vx = 540
    for i, (k, x0, e) in enumerate((("leo", 180, "rindo"), ("caio", 900, "happy"), ("pri", 60, "smile"), ("gui", 1020, "rindo"))):
        h5 = su((t - .5 - i * .35) / .2) - su((t - .9 - i * .35) / .2)
        o += anda(t, k, x0 + (40 if i % 2 else -40) * math.sin(t), 1560, 1.05, e, 7 + i, i) if t < 2.2 else gente(k, "surprised", x0, 1560, 1.05, t, i, R=(12 + 100 * h5, 60))
    para = su((t - 2.0) / .4)
    if t < 2.2:
        o += anda(t, "garoto_sol_c", vx - 180 + 110 * su(t / 2.2), 1600, 1.4, "happy", 8)
    else:
        o += gente("garoto_sol_c", "happy", 470, 1600, 1.4, t, 0, R=(12 + 118 * su((t - 2.3) / .25), 80 + 30 * math.sin(t * 14) * (t > 2.5)), look=(7, 0))
    mx = 1060 - 160 * para
    o += gente("menina_sombra_c", "neutral" if t < 2.6 else ("surprised" if t < 3.2 else "envergonhado"), mx, 1580, 1.3, t, 3, flip=True, look=(-6, 0))
    return lente(t, [(0, 1.15, 500, 1150), (2.0, 1.15, 620, 1150), (2.6, 1.3, 760, 1150), (fim, 1.35, 800, 1130)], o)


def lancheira(x, y, s=1., c="#e5484d"):
    return G_(R_(-90, -50, 180, 100, c, 14, 6) + R_(-90, -70, 180, 40, esc(c, .2), 12, 6) + P_("M-90,-30 H90", w=6, c="#fff") + R_(-14, -86, 28, 30, "#f8f4ec", 6, 4), x, y, s)


def a_almoco(t, fim=2.6):
    o = sala_fundo() + f'<rect x="-300" y="-900" width="1700" height="900" fill="#efe4cc"/>' + R_(400, -700, 280, 40, "#fffaf0", 10, 6) + f'<path d="M420,-660 L340,-80 H740 L660,-660 Z" fill="#fff6d0" opacity=".3"/>'
    o += aluno("menina_sombra_c", "neutral" if t < 1.2 else "surprised", 540, 1130, 1.25, t, 0)
    for i, (x0, c) in enumerate(((-300, "#ffd34a"), (1380, "#7ad0ff"))):
        k = su((t - .7 - i * .4) / .45); hx = x0 + ((430 if i == 0 else 660) - x0) * k
        o += lancheira(hx, 1190, .9, c)
        if k < 1:
            sd = -1 if i == 0 else 1; pe = "#e8bc96" if i == 0 else "#f2d0b6"
            o += P_(f"M{hx+sd*900:.0f},1260 L{hx+sd*70:.0f},1200", w=96) + P_(f"M{hx+sd*900:.0f},1260 L{hx+sd*70:.0f},1200", w=80, c="#2a3454") + E_(hx + sd * 60, 1195, 46, 40, pe, 7)
    vis = su((t - 1.6) / .4)
    if vis > 0:
        o += f'<g opacity="{vis:.2f}">' + aluno("amiga_brava_c", "smile", 180, 1160, 1.15, t, 1) + aluno("amiga_vaidosa_c", "happy", 900, 1160, 1.15, t, 2, flip=True) + "</g>"
    return lente(t, [(0, 1.3, 540, -560), (.7, 1.5, 540, 700), (1.4, 1.6, 540, 1150), (fim, 1.3, 540, 1120)], o)


def espelhinho(x, y, s=1., t=0.):
    return G_(E_(0, 0, 60, 60, "#c8a0e8", 6) + E_(0, 0, 44, 44, "#e8f8ff", 4) + P_("M-20,-14 l24,-10", w=6, c="#fff"), x, y, s, 10 * math.sin(t * 2))


def a_duas(t, fim=1.8):
    o = sala_fundo() + aluno("menina_sombra_c", "surprised", 540, 1130, 1.25, t, 0) + lancheira(430, 1190, .9, "#ffd34a") + lancheira(660, 1190, .9, "#7ad0ff")
    o += aluno("amiga_brava_c", "convencido", 180, 1160, 1.15, t, 1, R=(12 + 118 * su((t - .1) / .2), -20)) + aluno("amiga_vaidosa_c", "piscadinha" if t > 1.0 else "smile", 900, 1160, 1.15, t, 2, flip=True, R=(12 + 90 * su((t - .9) / .2), 60))
    o += espelhinho(760, 940, 1.2, t)
    return lente(t, [(0, 3.0, 230, 1040), (.75, 3.0, 230, 1040), (1.05, 2.6, 840, 990), (1.35, 2.6, 840, 990), (fim, 1.35, 540, 1080)], o)


def a_risos(t, fim=2.4):
    o = sala_fundo()
    ri = t > .35
    o += aluno("menina_sombra_c", "rindo" if ri else "smile", 540, 1130, 1.25, t, 0, L=(12 + 80 * su((t - .3) / .2), 50)) + lancheira(430, 1190, .9, "#ffd34a") + lancheira(660, 1190, .9, "#7ad0ff")
    o += aluno("amiga_brava_c", "gargalhada", 180, 1160, 1.15, t, 1, R=(40 + 30 * math.sin(t * 12), 60)) + aluno("amiga_vaidosa_c", "rindo", 900, 1160, 1.15, t, 2, flip=True)
    for q in range(6):
        k = su((t - .4 - q * .25) / .3)
        if k > 0: o += G_(E_(0, 0, 22, 22, "#ffd34a", 5) + "".join(E_(26 * math.cos(a), 26 * math.sin(a), 16, 16, ("#ff9ac0", "#fff", "#7ad0ff")[q % 3], 4) for a in (0, 1.26, 2.5, 3.8, 5.0)), 300 + q * 100, 1080 - 30 * (q % 2), k)
    return lente(t, [(0, 1.35, 540, 1080), (fim, 1.6, 540, 1040)], o)


def a_boato(t, fim=1.6):
    """mão escreve o bilhete e dobra num aviãozinho (objeto que se transforma)"""
    o = f'<rect x="-100" y="-100" width="1300" height="2200" fill="#5a3e2e"/>' + "".join(P_(f"M-100,{y} H1200", w=4, c="#4a3224") for y in range(0, 2000, 80)) + E_(540, 940, 700, 700, "#000", 0).replace('fill="#000"', 'fill="#000" opacity=".25"')
    k = su((t - .9) / .5)
    if k < 1:
        sx = 1 - .85 * k
        nota = R_(-260, -320, 520, 640, "#fffaf0", 6, 7) + "".join(P_(f"M-200,{-240+q*70} h{min(400, max(0, (t*900 - q*140))):.0f}", w=10, c="#3a2a44") for q in range(6))
        o += f'<g opacity="{1-k:.2f}" transform="translate(540,960) scale({sx:.3f},1)">{nota}</g>'
    if k > 0:
        o += G_(forma("M-200,0 L200,-40 L-120,60 Z", "#fffaf0", '<path d="M-120,60 L-60,10 L200,-40" stroke="#c8c0b0" stroke-width="5" fill="none"/>', 6), 540 + 500 * su((t - 1.3) / .3), 960 - 200 * su((t - 1.3) / .3), .4 + .8 * k, -10)
    hx = 540 + 160 * math.sin(t * 9) * (t < .9); hy = 800 + (t * 90 % 70)
    o += G_(R_(-14, -150, 28, 130, "#3a2a44", 5, 6) + forma("M-14,-20 H14 L0,16 Z", "#f4d9b0", "", 5), hx - 80, hy, 1., 24) + braco(hx - 80, hy + 20, "#6a3a4a", "#f0d0b8", -30)
    return lente(t, [(0, 1.3, 540, 900), (fim, 1.0, 540, 960)], o)


def aviao(x, y, s=1., r=0):
    return G_(forma("M-200,0 L200,-40 L-120,60 Z", "#fffaf0", '<path d="M-120,60 L-60,10 L200,-40" stroke="#c8c0b0" stroke-width="5" fill="none"/>', 6), x, y, s, r)


def a_aviao(t, fim=2.7):
    """acompanha o aviãozinho de lado, o corredor corre atrás e as cabeças viram quando ele passa"""
    v = 700; d = v * t
    o = str(_b48.corredor_escola())
    turma = [("leo", 200), ("pri", 520), ("caio", 840), ("malu", 1160), ("theo", 1480), ("nina", 1800), ("beto", 2120), ("lia", 2440)]
    g = ""
    for i, (k, x) in enumerate(turma):
        X = x - d * .9
        if -300 < X < 1400:
            vira = X < 560
            g += gente(k, "surprised" if vira else "smile", X, 1620, 1.15, t, i, flip=not vira, look=((-7 if vira else 4), -4), R=(12 + 100 * vira * (i % 2), 80))
    o += g + aviao(560, 900 + 40 * math.sin(t * 5), .8, -8 + 6 * math.sin(t * 5)) + "".join(P_(f"M{380-q*60},{900+q*20} h-{60+q*20}", w=6, c="#ffffff") for q in range(3))
    return lente(t, [(0, 1.1, 540, 1050), (fim, 1.05, 540, 1020)], o)


def a_escola_olha(t, fim=2.6):
    o = str(_b48.corredor_escola())
    r = random.Random(3)
    fila = [("leo", 90, .7), ("pri", 260, .72), ("caio", 800, .7), ("malu", 980, .72), ("gui", 160, 1.0), ("nanda", 920, 1.0), ("theo", 60, 1.3), ("nina", 1030, 1.3)]
    for i, (k, x, s) in enumerate(fila):
        vira = su((t - .2 - i * .12) / .2)
        y = {.7: 1240, .72: 1250, 1.0: 1420, 1.3: 1640}[s]
        o += gente(k, "smile" if vira < .5 else ("desconfiado" if i % 2 else "nojo"), x, y, s, t, i, flip=x > 540, look=((6 if x < 540 else -6) * vira, 0), L=(12 + 70 * vira * (i % 3 == 0), 80))
        if vira > .5 and i % 2 == 0: o += G_(txt("psst", 0, 0, 34, "#8a3a5a"), x + (60 if x < 540 else -60), y - 560 * s, .8 + .2 * math.sin(t * 8 + i))
    enc = su((t - 1.2) / .5)
    o += gente("menina_sombra_c", "surprised" if t < 1.2 else "envergonhado", 540, 1500, 1.15 - .12 * enc, t, 9, L=(12 + 90 * enc, 90), R=(12 + 90 * enc, 90), look=(0, 5 * enc))
    return lente(t, [(0, 1.0, 540, 1000), (fim, 1.22, 540, 1100)], o)


def a_afasta(t, fim=2.8):
    o = _gr("#e8dcc8", "#d8c8ac", -200, 1300) + f'<path d="M-100,-100 H1200 L900,1300 H200 Z" fill="#fff" opacity=".12"/>' + R_(-300, 1240, 1700, 30, "#8a6a4a", 0, 6) + f'<rect x="-300" y="1270" width="1700" height="900" fill="#b8a488"/>'
    o += "".join(R_(x, 380, 150, 860, "#7aa8c8", 6, 7) + R_(x + 20, 420, 110, 60, "#5a88a8", 4, 4) for x in (-180, 880, 1040))
    som = 1 - su((t - 1.2) / .9)
    for i, dx in enumerate((-260, 0, 260)):
        op = .5 if i == 1 else .5 * som
        o += f'<g opacity="{op:.2f}" transform="translate({540+dx},1240) scale(1.25)"><circle cy="-420" r="60" fill="#4a3458"/><path d="M-60,-350 H60 L90,0 H-90 Z" fill="#4a3458"/></g>'
    x = 380 + 240 * su(t / fim)
    o += anda(t, "menina_sombra_c", x, 1620, 1.35, "envergonhado", 5, amp=12)
    return lente(t, [(0, 1.05, 520, 1120), (fim, 1.15, 600, 1060)], o)


def a_banheiro(t, fim=3.7):
    o = banheiro_fundo()
    ap = su((t - 2.1) / .25); ap2 = su((t - 2.9) / .25)
    o += gente("pri", "desconfiado", 200, 1660, 1.3, t, 1, R=(12 + 110 * ap, 30))
    o += gente("nanda", "furioso", 880, 1660, 1.3, t, 2, flip=True, R=(12 + 110 * ap2, 30))
    o += gente("malu", "convencido", 540, 1380, .95, t, 3)
    o += gente("menina_sombra_c", "surprised" if t < 1.5 else "envergonhado", 540, 1760, 1.5, t, 0, look=(0, 6), L=(12 + 60 * su((t - 1) / .3), 90), R=(12 + 60 * su((t - 1) / .3), 90))
    return lente(t, [(0, 1.0, 540, 1000), (1.9, 1.2, 540, 1150), (2.5, 1.35, 360, 1150), (fim, 1.4, 700, 1150)], o)


def a_olho2(t, fim=3.1):
    o = olho(t, .3 + .7 * su((t - .9) / .5), su((t - 1.3) / .5), 1 - su((t - .2) / .9))
    return lente(t, [(0, 1.0, 540, 980), (fim, 1.25, 540, 980)], o)


def a_fala(t, fim=4.6):
    o = banheiro_fundo()
    rec = su((t - .5) / .4); rec2 = su((t - 2.2) / .4)
    o += gente("pri", "surprised" if t > .6 else "desconfiado", 200 - 60 * rec - 40 * rec2, 1660, 1.3, t, 1, L=(12 + 70 * rec, 80))
    o += gente("nanda", "surprised" if t > .7 else "furioso", 880 + 60 * rec + 40 * rec2, 1660, 1.3, t, 2, flip=True)
    o += gente("malu", "envergonhado" if t > 2.2 else "surprised", 540, 1380, .95, t, 3)
    fala = max(0, math.sin(t * 15)) * (t < 4.3)
    o += gente("menina_sombra_c", "determined" if t < 1.0 else ("happy" if 1.0 < t < 2.0 else "suplicante"), 540, 1760, 1.5, t, 0, fala, R=(12 + 80 * su((t - 1.0) / .3) - 60 * su((t - 2.0) / .3), 40), L=(12 + 80 * su((t - 1.0) / .3) - 60 * su((t - 2.0) / .3), 40))
    return lente(t, [(0, 1.5, 540, 1150), (1.0, 1.25, 540, 1150), (fim, 1.0, 540, 1050)], o)


def a_fora(t, fim=2.4):
    """a câmera atravessa a parede do banheiro e mostra as duas do lado de fora, ouvindo"""
    o = banheiro_fundo() + gente("menina_sombra_c", "suplicante", 420, 1700, 1.4, t, 0)
    o += f'<rect x="1100" y="-300" width="1400" height="2500" fill="#e8dcc8"/>' + R_(1060, -300, 60, 2500, "#a89a88", 0, 8) + "".join(P_(f"M1080,{y} h20", w=5, c="#7a6a5a") for y in range(-200, 2000, 60))
    o += f'<rect x="1100" y="1290" width="1400" height="900" fill="#b8a488"/>' + R_(1100, 1270, 1400, 24, "#8a6a4a", 0, 6) + R_(2050, 360, 220, 920, "#7aa8c8", 6, 7)
    cho = su((t - 1.3) / .4)
    o += gente("amiga_brava_c", "surprised" if t < 1.3 else "cry", 1330, 1660, 1.35, t, 1, R=(12 + 118 * (1 - cho) * su((t - .2) / .2), 110), L=(12 + 100 * cho, 90), look=(-6, 0))
    o += gente("amiga_vaidosa_c", "surprised", 1640, 1640, 1.3, t, 2, R=(12 + 100 * su((t - .3) / .2), 100), look=(-7, 0))
    for q in range(4):
        k = (t - 1.5 - q * .2) / .6
        if 0 < k < 1: o += E_(1305 + 20 * (q % 2), 1660 - 1.35 * 380 + 340 * k, 9, 13, "#8ad8ff", 3)
    return lente(t, [(0, 1.1, 480, 1100), (.9, 1.1, 1300, 1100), (fim, 1.2, 1460, 1060)], o)


def a_porta(t, fim=3.3):
    o = banheiro_fundo() + porta_ban(-60, 420, su((t) / .2))
    sai = su((t - 1.0) / .8)
    for i, (k, x, s) in enumerate((("pri", 360, 1.3), ("nanda", 800, 1.3), ("malu", 560, .95))):
        X = x + (1500 - x) * sai * (1 + .2 * i)
        o += anda(t, k, X, 1660 if s > 1 else 1380, s, "apavorado", 12, i) if sai > 0 else gente(k, "surprised", x, 1660 if s > 1 else 1380, s, t, i)
    e = su(t / .4)
    o += gente("amiga_brava_c", "furioso" if t < 1.8 else "cry", -80 + 330 * e, 1700, 1.45, t, 1, R=(12 + 118 * su((t - .5) / .25) * (t < 1.8), 50))
    if t > 1.9:
        for q in range(6):
            k = ((t - 1.9) * 1.6 + q / 6) % 1; o += E_(225 + (q % 2) * 50 - 25, 1700 - 1.45 * 370 + 300 * k, 9, 13, "#8ad8ff", 3)
    o += gente("menina_sombra_c", "surprised", 800, 1720, 1.4, t, 0, flip=True)
    return lente(t, [(0, 1.0, 380, 1050), (1.2, 1.0, 600, 1050), (fim, 1.25, 500, 1100)], o)


def a_abraco(t, fim=2.0):
    o = banheiro_fundo() + porta_ban(-60, 420, 1)
    j = su(t / .5)
    o += gente("amiga_vaidosa_c", "suplicante", 800 - 90 * j, 1700, 1.4, t, 2, flip=True, L=(12 + 110 * j, 100), R=(12 + 110 * j, 100))
    o += gente("menina_sombra_c", "cry" if t < 1.0 else "aliviado", 540, 1720, 1.45, t, 0, L=(12 + 110 * j, 100), R=(12 + 110 * j, 100))
    o += gente("amiga_brava_c", "cry", 290 + 90 * j, 1700, 1.45, t, 1, L=(12 + 110 * j, 100), R=(12 + 110 * j, 100))
    for q in range(10):
        k = (t * .9 + q / 10) % 1
        o += E_(200 + q * 75, 900 + 500 * k, 8, 12, "#8ad8ff", 3) if q % 3 == 0 else ""
    o += petalas(t, 8, 11, 0, 1080, 200, 1600, 80, .9)
    return lente(t, [(0, 1.35, 540, 1080), (fim, 1.1, 540, 1050)], o)


def a_garoto(t, fim=2.6):
    o = banheiro_fundo() + porta_ban(-60, 420, 1)
    o += gente("garoto_sol_c", "happy" if t < 1.3 else "orgulhoso", 180, 1640, 1.3, t, 4, look=(6, 0), R=(12 + 118 * su((t - .9) / .25), 40 + 40 * math.sin(t * 10) * (t > 1.2)))
    o += gente("amiga_brava_c", "aliviado", 470, 1700, 1.3, t, 1) + gente("amiga_vaidosa_c", "smile", 940, 1700, 1.3, t, 2, flip=True)
    o += gente("menina_sombra_c", "surprised" if t < .6 else "happy", 700, 1720, 1.4, t, 0, R=(12 + 90 * su((t - .2) / .3), 60), look=(-6, -2))
    px, py, rr = entre(t, [(0, 100, 600, 0), (1.5, 480, 1080, 240), (2.2, 820, 1120, 400)])
    o += petala(px, py, 2.2, rr)
    return lente(t, [(0, 1.0, 540, 1100), (1.2, 1.2, 500, 1130), (fim, 1.55, 780, 1130)], o)


def a_final(t, fim=2.7):
    o = sala_cima(t, 1.0)
    return lente(t, [(0, 3.2, 320, 1000), (fim, 1.0, 380, 880)], o) + petalas(t, 14, 6, v=70, s=1.3)


# ------------------------------------------------------------------ versão de frente (conserto do teste dos 100: a de cima ficou confusa)
def _sala_frente(t, cheia=0.):
    o = sala_fundo()
    lados = [("leo", 110, 1000, .9), ("pri", 210, 1010, .9), ("caio", 870, 1000, .9), ("nina", 970, 1010, .9), ("malu", 110, 1260, 1.15), ("gui", 970, 1260, 1.15)]
    for i, (k, x, y, s) in enumerate(lados):
        afasta = (1 - cheia) * (-40 if x < 540 else 40)
        o += aluno(k, ("desconfiado", "surprised", "apavorado")[i % 3] if cheia < .5 else ("happy", "rindo", "smile")[i % 3], x + afasta, y, s, t, i, look=((7 if x < 540 else -7), 0), tilt=-8 * (1 - cheia) * (1 if x < 540 else -1))
    if cheia < .5:
        o += carteira(330, 1110, .9, True) + carteira(750, 1110, .9, True) + carteira(330, 1360, 1.1, True) + carteira(750, 1360, 1.1, True)
    else:
        o += aluno("amiga_brava_c", "happy", 300, 1060, .95, t, 7) + aluno("amiga_vaidosa_c", "rindo", 780, 1060, .95, t, 8, flip=True)
        o += aluno("garoto_sol_c", "smile", 330, 1300, 1.1, t, 9) + aluno("theo", "happy", 750, 1300, 1.1, t, 10)
    return o


def a_sala_abre(t, fim=2.4):
    o = _sala_frente(t, 0)
    o += aluno("menina_sombra_c", "sad" if t > 1.0 else "neutral", 540, 1060, 1.0, t, 0, look=(0, 3))
    return lente(t, [(0, 2.6, 540, 990), (.8, 2.0, 540, 1050), (fim, 1.0, 540, 1100)], o)


def a_final(t, fim=2.7):
    o = _sala_frente(t, 1)
    o += aluno("menina_sombra_c", "happy", 540, 1060, 1.0, t, 0)
    return lente(t, [(0, 2.2, 540, 1000), (fim, 1.0, 540, 1100)], o) + petalas(t, 14, 6, v=70, s=1.3)
