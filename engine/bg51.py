"""Cenas em vetor do Filme em Minutos de 02/01/2027 (a arena com a parede invisível), estilo das técnicas (bg49).
Cenários NOVOS: arena_cima (o vale visto de cima, com a cúpula invisível), vale_lado (vale de flores em 3 camadas, para acompanhar de lado),
borda (beirada da arena, o abismo e a parede invisível), praca_sorteio (praça do sorteio, com palanque e fila de jovens), casa_noite (casa do bairro à noite).
Tudo original: nada de símbolo, roupa, arma ou objeto oficial do filme."""
import math, random
import bg49 as T
from bg49 import *  # noqa
from bg50 import txt, FONT
from bichos import OL, P_, E_, G_, forma, esc, cla
from bg33 import _gr, R_, nuvem, solz, arvore, moita, lua, estrelas


def flor(x, y, s=1., c="#ff7ab0", t=0., ph=0.):
    b = 4 * math.sin(t * 2 + ph)
    o = P_(f"M0,0 Q{b},-30 0,-60", w=8, c="#3f8a3a") + "".join(E_(16 * math.cos(a), -60 + 16 * math.sin(a), 13, 13, c, 4) for a in (0, 1.26, 2.5, 3.8, 5.0)) + E_(0, -60, 9, 9, "#ffd34a", 3)
    return G_(o, x, y, s)


def machado(x, y, s=1., r=0, brilho=0.):
    o = P_("M0,120 V-120", w=30) + P_("M0,120 V-120", w=18, c="#8a5a36") + P_("M-4,80 v30 M-4,20 v30", w=4, c="#5e3a22")
    o += forma("M0,-130 C60,-160 110,-120 120,-60 C90,-70 50,-70 0,-60 Z", "#c8ccd8", '<path d="M118,-62 C110,-110 80,-140 40,-146" stroke="#f4f6ff" stroke-width="8" fill="none"/>', 7)
    if brilho: o += f'<path d="M110,-120 l18,-30 l6,34 l30,6 l-32,10 l-8,30 l-8,-30 l-30,-8 Z" fill="#fff" opacity="{brilho:.2f}"/>'
    return G_(o, x, y, s, r)


def pedra(x, y, s=1., r=0):
    return G_(forma("M-30,-10 C-24,-34 20,-36 32,-12 C40,14 10,30 -14,26 C-34,22 -36,6 -30,-10 Z", "#9a948c", '<path d="M-14,-18 q14,-8 26,2" stroke="#c8c2b8" stroke-width="5" fill="none"/>', 5), x, y, s, r)


def cupula_brilho(t, x0, x1, y0, y1, k, cx=None, cy=None):
    """ondas hexagonais na parede invisível (k = força 0..1)"""
    if k <= 0: return ""
    cx = cx if cx is not None else (x0 + x1) / 2; cy = cy if cy is not None else (y0 + y1) / 2
    o = ""
    for i in range(int(x0), int(x1), 70):
        for j in range(int(y0), int(y1), 80):
            xx = i + (35 if (j // 80) % 2 else 0); d = math.hypot(xx - cx, j - cy)
            a = k * max(0, 1 - d / 700) * (.5 + .5 * math.sin(d / 40 - t * 14))
            if a > .04: o += f'<path d="M{xx},{j-40} l35,20 v40 l-35,20 l-35,-20 v-40 Z" fill="#9af0ff" fill-opacity="{a*.45:.2f}" stroke="#d8fbff" stroke-width="7" stroke-opacity="{min(1,a*1.4):.2f}"/>'
    return o


# ------------------------------------------------------------------ vale de cima
_AC = None


def arena_cima():
    global _AC
    if _AC is None:
        r = random.Random(11)
        o = '<rect x="-900" y="-900" width="2900" height="3800" fill="#6cbf52"/>'
        o += "".join(E_(r.uniform(-900, 2000), r.uniform(-900, 2900), r.uniform(80, 200), r.uniform(60, 160), r.choice(("#5aae44", "#7ccc5a", "#62b64a")), 0) for _ in range(70))
        o += f'<path d="M-900,300 C-300,500 100,100 540,380 C980,660 1400,300 2000,520" stroke="{OL}" stroke-width="120" fill="none"/><path d="M-900,300 C-300,500 100,100 540,380 C980,660 1400,300 2000,520" stroke="#5ac8f0" stroke-width="96" fill="none"/><path d="M-900,290 C-300,490 100,90 540,370 C980,650 1400,290 2000,510" stroke="#bfeaff" stroke-width="14" fill="none" stroke-dasharray="60 80"/>'
        for _ in range(140):
            x, y = r.uniform(-900, 2000), r.uniform(-900, 2900); c = r.choice(("#ff7ab0", "#ffd34a", "#fff", "#b07aff", "#ff8a4a"))
            o += "".join(E_(x + 14 * math.cos(a), y + 14 * math.sin(a), 9, 9, c, 3) for a in (0, 2.1, 4.2)) + E_(x, y, 6, 6, "#ffd34a", 0)
        for _ in range(38):
            x, y = r.uniform(-900, 2000), r.uniform(-900, 2900)
            o += E_(x + 16, y + 20, 110, 96, "#1a1226", 0).replace('fill="#1a1226"', 'fill="#1a1226" opacity=".2"') + E_(x, y, 100, 90, r.choice(("#3f9a48", "#2f8a40", "#4aa852")), 6) + E_(x - 30, y - 30, 40, 30, "#7ad068", 0)
        # cornucópia central (dourada, nossa: um chifre de metal aberto)
        o += E_(540, 1060, 240, 190, "#d8cca8", 7) + G_(forma("M-150,60 C-160,-60 -40,-120 120,-70 C170,-50 180,20 140,60 Z", "#e0b040", '<path d="M-100,40 C-90,-40 0,-80 110,-50" stroke="#fff0a8" stroke-width="10" fill="none"/>', 8), 540, 1060)
        _AC = o
    return _AC


# ------------------------------------------------------------------ vale de lado (3 camadas)
def vale_lado(t, v=0., noite=0.):
    o = _gr("#5ab8f4", "#e6f7ff", -200, 1100) + solz(850, 300, 80) + nuvem(200 - 20 * t, 280, 1.2) + nuvem(760 - 30 * t, 480, .8)
    d1, d2, d3 = (v * .2 * t) % 1400, (v * .5 * t) % 1400, (v * t) % 700
    mont = f'<path d="M-200,900 L100,520 L320,760 L560,460 L820,780 L1060,540 L1300,900 Z" fill="#8ab4d8" stroke="{OL}" stroke-width="6"/><path d="M560,460 L500,540 L580,560 L620,520 Z M100,520 L60,580 L140,590 Z" fill="#f4f8ff"/>'
    o += f'<g transform="translate({-d1:.0f},0)">{mont}</g><g transform="translate({1400-d1:.0f},0)">{mont}</g>'
    r = random.Random(4); mid = '<path d="M-200,1000 C100,900 400,980 700,930 C1000,880 1200,960 1300,940 V1300 H-200 Z" fill="#5fae42" stroke="#1a1226" stroke-width="6"/>'
    mid += "".join(arvore(x, 1010, .9, r.choice(("#4aa852", "#ff9ac0", "#3f9a48"))) for x in (-80, 260, 620, 980))
    o += f'<g transform="translate({-d2:.0f},0)">{mid}</g><g transform="translate({1400-d2:.0f},0)">{mid}</g>'
    o += '<path d="M-200,1150 H1400 V2200 H-200 Z" fill="#7ccc58"/>' + '<path d="M-200,1290 C200,1250 700,1330 1400,1270 L1400,1360 C700,1420 200,1340 -200,1380 Z" fill="#5ac8f0" stroke="#1a1226" stroke-width="6"/>'
    fl = "".join(flor(x, 1500 + (x * 37) % 160, 1.3, ("#ff7ab0", "#ffd34a", "#fff", "#b07aff")[(x // 70) % 4], t, x) for x in range(0, 1500, 70))
    o += f'<g transform="translate({-d3*2:.0f},0)">{fl}</g><g transform="translate({1400-d3*2:.0f},0)">{fl}</g>'
    if noite: o += f'<rect x="-300" y="-300" width="1700" height="2600" fill="#1e1840" opacity="{.6*noite:.2f}"/>'
    return o


def borboleta(x, y, s=1., t=0., c="#ff8a4a"):
    b = abs(math.sin(t * 14))
    return G_(forma(f"M0,0 C{-60*b},-50 {-70*b},20 0,10 Z", c, "", 4) + forma(f"M0,0 C{60*b},-50 {70*b},20 0,10 Z", cla(c, .2), "", 4) + P_("M0,-10 V16", w=6), x, y, s)


def passaro(x, y, s=1., t=0., c="#e8e0f8"):
    b = math.sin(t * 16)
    return G_(forma(f"M-70,{-30*b} Q-30,-6 0,0 Q30,-6 70,{-30*b} Q30,16 0,12 Q-30,16 -70,{-30*b} Z", c, "", 5) + E_(0, 4, 14, 10, esc(c, .2), 4), x, y, s)


# ------------------------------------------------------------------ praça do sorteio
_PR = None


def praca_sorteio():
    global _PR
    if _PR is None:
        o = _gr("#9aa8b8", "#dfe4e8", -200, 900) + nuvem(220, 260, 1.2, "#eef0f4") + nuvem(820, 200, .9, "#eef0f4")
        for x, w, h, c in ((-200, 280, 520, "#8a7a6a"), (90, 240, 460, "#7a6a5c"), (760, 260, 500, "#8a7a6a"), (1030, 260, 560, "#6a5a4e")):
            o += R_(x, 900 - h, w, h + 40, c, 4, 7) + "".join(R_(x + 30 + (q % 2) * (w - 110), 900 - h + 40 + (q // 2) * 110, 60, 70, "#c8c0a8", 3, 5) for q in range(int(h // 110) * 2))
        o += R_(300, 520, 480, 380, "#a89a86", 6, 8) + R_(280, 480, 520, 60, "#5a4a40", 6, 8) + R_(490, 700, 100, 200, "#4a3a30", 6, 6) + txt("JUSTIÇA", 540, 590, 42, "#e8e0d0")
        o += '<path d="M-300,900 H1400 V2200 H-300 Z" fill="#a8a090"/>' + "".join(P_(f"M-300,{900+d} H1400", w=4, c="#8a8274") for d in (40, 100, 180, 290, 430, 620, 860)) + "".join(P_(f"M{540+k*70},900 L{540+k*320},2200", w=4, c="#8a8274") for k in range(-10, 11))
        o += R_(300, 880, 480, 120, "#7a3a2a", 6, 8) + R_(280, 860, 520, 30, "#5a2a20", 4, 6) + R_(330, 1000, 420, 30, "#4a2a20", 0, 0)
        for x in (340, 740): o += R_(x - 6, 620, 12, 260, "#3a3a44", 3, 4) + forma(f"M{x},620 h90 v70 h-90 Z", "#8a1e2a", "", 5)
        _PR = o
    return _PR


def vidro_nomes(x, y, s=1., t=0.):
    o = forma("M-110,-140 C-150,-20 -140,110 -80,140 H80 C140,110 150,-20 110,-140 Z", "#d8f0ff", "", 7).replace('fill="#d8f0ff"', 'fill="#d8f0ff" fill-opacity=".55"')
    o += "".join(R_(-80 + (q * 37) % 150, -20 + (q * 53) % 140, 44, 30, "#fffaf0", 3, 4) for q in range(14))
    return G_(o, x, y, s)


# ------------------------------------------------------------------ beirada da arena
def borda(t, k_muro=0., cx=None, cy=None):
    o = _gr("#6ab0f0", "#e0f4ff", -200, 1300) + nuvem(300, 360, 1.3) + nuvem(880, 540, 1)
    o += f'<path d="M-200,900 L120,720 L300,860 L540,700 L800,880 L1060,760 L1300,900 V1400 H-200 Z" fill="#a8c8e0" stroke="{OL}" stroke-width="5"/>'
    o += '<path d="M-200,1160 C100,1120 400,1180 760,1150 L800,2200 H-200 Z" fill="#7ccc58" stroke="#1a1226" stroke-width="7"/>'
    o += '<path d="M760,1150 L800,2200 H1400 V1150 Z" fill="#2a2a44"/>' + "".join(P_(f"M{770+q*8},{1200+q*120} l{20+q*6},40", w=5, c="#4a4a66") for q in range(8))
    o += "".join(flor(x, 1240 + (x * 29) % 200, 1.1, ("#ff7ab0", "#ffd34a", "#fff")[(x // 60) % 3], t, x) for x in range(-160, 720, 64))
    o += cupula_brilho(t, 740, 1300, 200, 2100, k_muro, cx, cy)
    return o


# ------------------------------------------------------------------ casa à noite
def casa_noite(t, fogo=1.):
    o = _gr("#1a1a3a", "#4a3a6a", -200, 1300) + estrelas(60, 3, 900) + lua(860, 260, 60)
    o += R_(140, 620, 800, 760, "#7a6a5a", 6, 8) + forma("M100,640 L540,320 L980,640 Z", "#5a3a30", "".join(P_(f"M{200+q*80},{600-q*20+abs(q-4)*20} h60", w=4, c="#3a2220") for q in range(9)), 8)
    o += T._predios(3, 1380, 300, 560, ["#3a3458", "#2e2a4a"], -400, 140) + T._predios(5, 1380, 280, 520, ["#3a3458", "#2e2a4a"], 940, 1500)
    f = .7 + .3 * math.sin(t * 17) * math.sin(t * 7)
    for x, y in ((220, 760), (660, 760), (220, 1040)):
        o += R_(x, y, 200, 180, "#2a1a1a", 4, 7) + f'<rect x="{x+6}" y="{y+6}" width="188" height="168" fill="#ff8a2a" opacity="{fogo*f:.2f}"/>' + f'<rect x="{x+6}" y="{y+90}" width="188" height="84" fill="#ffd34a" opacity="{fogo*f*.6:.2f}"/>' + P_(f"M{x+100},{y} V{y+180} M{x},{y+90} H{x+200}", w=8, c="#3a2a20")
    o += R_(500, 1040, 150, 340, "#4a2a1a", 4, 7)
    for q in range(7):
        k = (t * .35 + q / 7) % 1
        o += E_(320 + 300 * (q % 3) / 2 + 60 * math.sin(k * 6 + q), 700 - 700 * k, 60 + 140 * k, 50 + 110 * k, "#3a3448", 0).replace('fill="#3a3448"', f'fill="#3a3448" opacity="{fogo*.7*(1-k):.2f}"')
    o += f'<path d="M-300,1380 H1400 V2200 H-300 Z" fill="#3a3448"/>' + f'<path d="M140,1380 L940,1380 L1200,2200 L-120,2200 Z" fill="#ff8a2a" opacity="{.18*fogo*f:.2f}"/>'
    return o


# ================================================================== CENAS
def f_machado(t, fim=2.3):
    o = borda(t, 0) + gente("rival_machado_c", "furioso", 540, 1700, 1.4, t, 1, R=(40, 40)) + machado(700, 1150, 1.3, -20, .0)
    o += machado(560, 960, 2.2, 30 + 6 * math.sin(t * 2), max(0, math.sin(t * 5)))
    return lente(t, [(0, 3.6, 700, 820), (.9, 3.0, 660, 860), (fim, 1.1, 560, 1100)], o)


def f_arena_cima(t, fim=3.1):
    o = arena_cima()
    r = random.Random(2); pts = ""
    vivos = 2 + int(46 * (1 - su(t / 1.6)))
    for i in range(48):
        x, y = r.uniform(-400, 1500), r.uniform(-200, 2300)
        if i < 2: x, y = (420, 860) if i == 0 else (760, 1320)
        if i < vivos: pts += G_(T._deci(0, 0, ("#5a6a44" if i == 0 else "#7a1e2a") if i < 2 else r.choice(("#3a8ad8", "#e5484d", "#ffd34a", "#8a5ad8")), "#8a5a2a" if i == 0 else "#141014", r.uniform(0, 360), t * (i < 2), i), x, y, 2.4)
    o += pts + f'<ellipse cx="540" cy="1060" rx="{1300-60*math.sin(t*3):.0f}" ry="{1500}" fill="none" stroke="#d8fbff" stroke-width="12" stroke-opacity="{.25+.2*math.sin(t*4):.2f}"/>'
    return lente(t, [(0, .55, 540, 1060), (1.6, .62, 560, 1060), (fim, 1.5, 590, 1090)], o)


def f_garoto(t, fim=2.6):
    o = vale_lado(t, 0) + gente("tributo_c", "neutral" if t < 1.1 else "determined", 540, 1700, 1.55, t, 0, L=(12 + 60 * su(t / .4), 60), R=(12 + 60 * su(t / .4), 60), look=(0, 5 * (t < 1)))
    return lente(t, [(0, 3.2, 520, 1350), (.9, 3.2, 520, 1350), (1.5, 2.4, 540, 1020), (fim, 1.35, 540, 1200)], o)


def f_rival(t, fim=1.5):
    o = vale_lado(t, 0) + gente("rival_machado_c", "convencido", 540, 1700, 1.55, t, 1, R=(60, 40), L=(60, 40))
    o += machado(360, 1180, 1.1, -30 + 10 * math.sin(t * 3)) + machado(720, 1180, 1.1, 30 - 10 * math.sin(t * 3), max(0, math.sin(t * 6)) * .8)
    return lente(t, [(0, 2.6, 540, 1150), (fim, 1.35, 540, 1200)], o)


def f_fila(t, fim=4.2):
    o = praca_sorteio()
    r = random.Random(8); ks = ["leo", "pri", "caio", "malu", "gui", "nanda", "theo", "nina", "beto", "lia", "dani", "ravi"]
    for i in range(48):
        fila, col = i // 12, i % 12
        nasc = .25 + .04 * i if i < 24 else 1.7 + .05 * (i - 24)
        k = su((t - nasc) / .2)
        if k > 0:
            s = .42 + .09 * fila; x = 60 + col * 88 + (fila % 2) * 40; y = 1060 + fila * 120
            o += f'<g transform="translate({x},{y}) scale({k:.2f}) translate({-x},{-y})">' + gente(ks[(i * 5) % 12], "neutral" if i % 3 else "sad", x, y + 0, s, t, i) + "</g>"
    return lente(t, [(0, 1.5, 540, 1200), (1.6, 1.25, 540, 1200), (fim, .95, 540, 1100)], o)


def f_sorteio(t, fim=1.4):
    o = praca_sorteio() + vidro_nomes(540, 760, 1.6, t)
    hy = entre(t, [(0, 380), (.45, 700), (.9, 420)])[0]
    papel = t > .5
    o += T.braco(560 + 30 * math.sin(t * 3), hy, "#3a3a44", "#efd6c4", 180) if False else ""
    o += P_(f"M560,-300 L560,{hy-60:.0f}", w=96) + P_(f"M560,-300 L560,{hy-60:.0f}", w=80, c="#3a3a44") + E_(560, hy, 48, 44, "#efd6c4", 7)
    if papel: o += G_(R_(-70, -30, 140, 60, "#fffaf0", 4, 5) + P_("M-44,0 h88", w=7, c="#3a2a44"), 560, hy + 40, 1.2, -8)
    return lente(t, [(0, 1.25, 540, 760), (fim, 1.4, 550, 700)], o)


def f_fuga(t, fim=2.4):
    o = praca_sorteio()
    o += "".join(gente(k, "apavorado" if t > .6 else "sad", x, 1500, .8, t, i) for i, (k, x) in enumerate((("leo", 120), ("pri", 260), ("malu", 860), ("gui", 990))))
    if t < .8: o += anda(t, "caio", 560 + 500 * su(t / .8), 1560, 1.0, "apavorado", 14, amp=36)
    esc_ = su((t - .75) / .12) - su((t - 1.0) / .3)
    o += gente("tributo_c", "surprised" if t < 1.3 else "determined", 420 + 100 * su((t - 1.4) / .5), 1720, 1.35, t, 0, L=(12 + 90 * su((t - 1.5) / .3), 40))
    o += f'<rect x="-300" y="-300" width="1700" height="2600" fill="#1a1020" opacity="{.8*esc_:.2f}"/>'
    k = (t - (fim - .35)) / .35                                   # emenda pelo escuro
    if k > 0: o += f'<rect x="-300" y="-300" width="1700" height="2600" fill="#0a0a14" opacity="{min(1,k):.2f}"/>'
    return lente(t, [(0, 1.0, 540, 1200), (fim, 1.2, 480, 1300)], o)


def f_paraiso(t, fim=4.2):
    o = vale_lado(t, 420)
    o += "".join(borboleta(200 + 180 * q + 60 * math.sin(t * 2 + q), 700 + 120 * math.sin(t * 1.3 + q * 2), 1.0, t + q, ("#ff8a4a", "#b07aff", "#ffd34a", "#6ad0ff")[q % 4]) for q in range(4))
    o += anda(t, "tributo_c", 480, 1700, 1.45, "encantado" if t < 2.8 else "desconfiado", 9)
    return lente(t, [(0, 1.0, 540, 1000), (fim, 1.15, 520, 1150)] , o) + f'<rect x="-50" y="-50" width="1200" height="2100" fill="#0a0a14" opacity="{1-su(t/.35):.2f}"/>'


def f_veneno(t, fim=2.7):
    o = vale_lado(t, 0)
    k1 = su((t - .25) / .5); k2 = su((t - 1.5) / .5)
    # a mão que pega água e a água que vira veneno
    o += forma("M-120,-10 C-130,60 -60,110 0,110 C60,110 130,60 120,-10 Z", "#5ac8f0", "", 7).replace('fill="#5ac8f0"', f'fill="{"#5ac8f0" if k1 < .5 else "#8a3ab8"}"')
    o = o.replace('<path d="M-120', '<path transform="translate(540,1080) scale(2.2)" d="M-120', 1)
    for q in range(6):
        if k1 > .3: o += E_(460 + q * 32, 1060 - 80 * ((t * 2 + q / 6) % 1), 14, 14, "#c87ae8", 4)
    o += E_(540, 1060, 240, 60, "#8a3ab8" if k1 > .5 else "#8ae0ff", 0).replace('fill=', 'opacity=".5" fill=')
    # a flor que murcha e vira espinho
    fc = "#ff7ab0" if k2 < .5 else "#4a2a5a"
    o += G_(P_(f"M0,0 Q{-30*k2},-80 {-60*k2},-160", w=16, c="#3f8a3a" if k2 < .5 else "#3a2a3a") + "".join(E_(-60 * k2 + 40 * math.cos(a), -160 + 40 * math.sin(a), 30 * (1 - .5 * k2), 30 * (1 - .5 * k2), fc, 5) for a in (0, 1.26, 2.5, 3.8, 5.0)) + "".join(P_(f"M{-30*k2*q/3},{-50*q} l{18*k2},-14", w=6) for q in range(1, 4)), 780, 1500, 1.8)
    o += gente("tributo_c", "surprised" if t > .8 else "smile", 260, 1700, 1.3, t, 0, R=(12 + 100 * (t < .8), 60), look=(6, 4))
    return lente(t, [(0, 1.5, 480, 1150), (1.3, 1.5, 480, 1150), (1.7, 1.6, 720, 1250), (fim, 1.1, 540, 1200)], o)


def f_passaros(t, fim=3.2):
    o = vale_lado(t, 0, su((t - .6) / .8))
    for q in range(14):
        x = -300 + (t * 700 + q * 160) % 1900; y = 500 + 110 * math.sin(q * 1.7) + 30 * math.sin(t * 3 + q)
        o += passaro(x, y, .7 + .1 * (q % 3), t + q)
        o += E_(x, 1520 + 40 * math.sin(q), 70, 18, "#1a1226", 0).replace('fill="#1a1226"', 'fill="#1a1226" opacity=".25"')
    ajo = su((t - 1.2) / .5)
    o += gente("amiga_arena_c", "dormindo", 640, 1700 + 60 * ajo, 1.3, t, 2, tilt=-70 * ajo) if ajo < .02 else f'<g transform="rotate({-82*ajo:.0f} 640 1700)">' + gente("amiga_arena_c", "dormindo", 640, 1700, 1.3, t, 2) + "</g>"
    o += gente("tributo_c", "apavorado" if t < 1.7 else "cry", 380, 1700, 1.35, t, 0, R=(12 + 110 * ajo, 100), L=(12 + 110 * ajo, 100))
    return lente(t, [(0, 1.0, 540, 900), (fim, 1.3, 500, 1300)], o)


def gerador(x, y, s=1., t=0.):
    o = R_(-120, -160, 240, 280, "#5a6070", 10, 8) + R_(-90, -130, 180, 90, "#2a2e3a", 6, 5) + "".join(R_(-74 + q * 44, -112, 28, 50, "#9af0ff" if (int(t * 6) + q) % 3 else "#4ac0e0", 3, 3) for q in range(4))
    o += "".join(P_(f"M{-100+q*40},40 v60", w=8, c="#3a3e4a") for q in range(6)) + f'<circle cx="0" cy="-10" r="{16+4*math.sin(t*9):.0f}" fill="#9af0ff" opacity=".7"/>'
    return G_(o, x, y, s)


def f_segredo(t, fim=2.6):
    o = '<rect x="-300" y="-300" width="1700" height="2600" fill="#3a4a3a"/>' + "".join(E_(x, y, 160, 120, "#2f8a40", 6) for x, y in ((-60, 300), (300, 200), (700, 260), (1100, 320), (80, 700), (980, 760)))
    o += R_(-300, 1000, 1700, 1300, "#4a5a40", 0, 6) + forma("M160,1000 C200,760 880,760 920,1000 Z", "#6a6a70", "", 8)
    o += gerador(540, 1100, 1.6, t) + f'<circle cx="540" cy="1090" r="{300+20*math.sin(t*5):.0f}" fill="#9af0ff" opacity=".08"/>'
    o += gente("amiga_arena_c", "surprised", 260, 1620, 1.15, t, 2, R=(12 + 100 * su((t - .9) / .3), 50))
    o += gente("tributo_c", "desconfiado" if t < 1 else "surprised", 820, 1640, 1.2, t, 0, flip=True)
    return lente(t, [(0, 1.0, 540, 400), (1.0, 1.25, 540, 1050), (fim, 1.5, 540, 1100)], o)


def f_muro(t, fim=2.6):
    k = su((t - .6) / .3) * (1 - .6 * su((t - 1.8) / .6))
    o = borda(t, k, 760, 1150) + gente("tributo_c", "surprised" if t > .7 else "pensativo", 520, 1700, 1.35, t, 0, R=(12 + 118 * su((t - .2) / .4), 70), look=(7, 0))
    return lente(t, [(0, 1.0, 540, 1100), (1.2, 1.3, 700, 1150), (fim, 1.2, 640, 1150)], o)


def f_pedra(t, fim=2.1):
    o = borda(t, su((t - .55) / .1) * (1 - su((t - 1.2) / .5)), 770, 1040)
    px, py = entre(t, [(0, 600, 1240), (.6, 770, 1040), (1.2, 560, 1220), (1.35, 600, 1240)])
    o += pedra(px, py, 1.2, t * 600)
    o += gente("tributo_c", "smile" if t < .6 else ("surprised" if t < 1.5 else "orgulhoso"), 480, 1700, 1.35, t, 0, R=(12 + 118 * su(t / .2) - 50 * su((t - .3) / .2) + 60 * su((t - 1.1) / .2), 70), look=(7, -3))
    return lente(t, [(0, 1.3, 620, 1200), (fim, 1.3, 620, 1200)], o)


def f_corre(t, fim=2.5):
    o = vale_lado(t, 1100)
    a, c = math.sin(t * 19), math.cos(t * 19)
    for k, x, e, ph in (("tributo_c", 640, "apavorado", 0), ("rival_machado_c", 220 + 40 * math.sin(t * 2), "furioso", 1.4)):
        a, c = math.sin(t * 19 + ph), math.cos(t * 19 + ph); s = 1.3
        o += character(k, e, x - 150 * s, 1700 - (445 + 26 * abs(c)) * s, s, pose=T._pose(L=(20 + 62 * a, 70), R=(20 - 62 * a, 70), legs=(48 * a - 6, -48 * a - 6), knees=(max(0, 74 * c), max(0, -74 * c)), tilt=9))
        if k == "rival_machado_c": o += machado(x + 100, 1060 - 26 * abs(c), .9, 40 + 20 * a)
    o += "".join(P_(f"M{100-q*40},{900+q*160} h-{120+40*((q+int(t*12))%3)}", w=10, c="#ffffff") for q in range(4))
    return lente(t, [(0, 1.1, 480, 1250), (fim, 1.0, 500, 1150)], o)


def f_borda(t, fim=2.7):
    o = borda(t, .25 + .15 * math.sin(t * 3))
    up = su((t - .1) / .4)
    o += gente("rival_machado_c", "furioso", 240, 1720, 1.4, t, 1, R=(12 + 150 * up, 150 * up - 20))
    o += machado(240 + 130, 1720 - 1.4 * 560 - 120 * up, 1.0, -30 * up)
    o += gente("tributo_c", "apavorado" if t < 1.3 else "determined", 700, 1700, 1.35, t, 0, flip=True)
    return lente(t, [(0, 1.5, 300, 1050), (1.3, 1.4, 360, 1100), (1.7, 1.5, 700, 1150), (fim, 1.1, 520, 1150)], o)


def f_voa(t, fim=2.0):
    o = borda(t, .3)
    abaixa = su((t - 1.05) / .2)
    o += gente("tributo_c", "apavorado", 760, 1700 + 260 * abaixa, 1.35, t, 0, flip=True, L=(12 + 140 * abaixa, 140), R=(12 + 140 * abaixa, 140))
    mx = 200 + 560 * su(t / 1.9); my = 1000 - 80 * math.sin(math.pi * su(t / 1.9))
    o += machado(mx, my, 1.1 + .5 * su(t / 1.9), t * 900)
    o += "".join(P_(f"M{mx-80-q*60},{my+q*10} h-60", w=6, c="#fff") for q in range(3))
    return lente(t, [(0, 1.6, 360, 1050), (fim, 1.35, 680, 1150)], o)


def f_volta(t, fim=3.7):
    bate = .35
    k = su((t - bate) / .08) * (1 - su((t - 1.6) / .8))
    o = borda(t, k, 790, 1000)
    mx, my, rr = entre(t, [(0, 650, 1000, 0), (bate, 790, 1000, 340), (bate + .9, 300, 1000, 900)])
    o += gente("tributo_c", "apavorado" if t < 1.6 else "tonto", 760, 1960 - 260 * su((t - 1.4) / .5), 1.35, t, 0, flip=True, L=(140 - 128 * su((t - 1.4) / .5), 140), R=(140 - 128 * su((t - 1.4) / .5), 140))
    if t < bate + .9: o += machado(mx, my, 1.5, rr * (1 if t < bate else -2))
    o += f'<rect x="-300" y="-300" width="1700" height="2600" fill="#0a0a14" opacity="{su((t-bate-.75)/.25)*(1-su((t-1.5)/.5))*.95:.2f}"/>'
    return lente(t, [(0, 1.35, 700, 1100), (bate + .2, 1.2, 540, 1050), (1.2, 1.0, 540, 1050), (fim, 1.3, 640, 1250)], o)


def telao(t, x, y, s=1.):
    o = R_(-300, -200, 600, 380, "#1a1a24", 10, 8) + R_(-280, -180, 560, 340, "#2a4a6a", 4, 4)
    o += f'<svg x="-280" y="-180" width="560" height="340" viewBox="0 0 560 340">' + gente("tributo_c", "tonto", 280, 560, .9, t, 0) + "</svg>"
    return G_(o, x, y, s)


def f_presidente(t, fim=3.3):
    o = _gr("#e8e4f0", "#c8c0d8", -200, 1300) + "".join(R_(x, 200, 120, 1100, "#f4f0f8", 0, 6) + R_(x - 20, 180, 160, 40, "#e0d8e8", 4, 6) for x in (-100, 1060)) + R_(-300, 1300, 1700, 900, "#b8a8c8", 0, 6)
    o += telao(t, 540, 620, 1.2) + R_(160, 1240, 760, 60, "#6a4a6a", 8, 7) + "".join(E_(240 + q * 100, 1250, 30, 20, "#ffb0c8" if q % 2 else "#fff", 5) for q in range(7))
    mao = su((t - 1.2) / .4)
    o += gente("presidente_c", "neutral" if t < 1.0 else "evil", 540, 1700, 1.4, t, 0, R=(12 + 100 * mao, 70), look=(0, -4 * (t < 1)))
    if mao > 0: o += G_(R_(-60, -40, 120, 80, "#fffaf0", 4, 5), 700, 1060, 1 - .7 * mao, 60 * mao)
    return lente(t, [(0, 1.5, 540, 620), (.9, 1.2, 540, 700), (fim, 1.15, 560, 1050)], o)


def f_casa(t, fim=3.0):
    o = casa_noite(t, su(t / .4))
    x = -100 + 480 * su(t / 1.2)
    o += anda(t, "tributo_c", x, 1700, 1.3, "apavorado", 13, amp=30) if t < 1.2 else gente("tributo_c", "cry", 380, 1700, 1.3, t, 0, L=(12 + 80 * su((t - 1.3) / .3), 100), R=(12 + 80 * su((t - 1.3) / .3), 100))
    return lente(t, [(0, 1.0, 540, 900), (fim, 1.2, 480, 1150)], o)


def pote(x, y, s=1., t=0., k=0.):
    o = forma("M-90,-100 H90 V110 Q0,140 -90,110 Z", "#d8f0ff", "", 7).replace('fill="#d8f0ff"', 'fill="#d8f0ff" fill-opacity=".6"') + R_(-100, -130, 200, 40, "#a8643a", 8, 6)
    o += "".join(E_(-60 + (q * 41) % 120, 90 - (q * 23) % 180, 20, 20, (("#ff7ab0", "#ffd34a", "#6cc24a", "#6ad0ff")[q % 4] if k < .5 else "#4a2a5a"), 4) for q in range(12))
    return G_(o, x, y, s)


def f_docinhos(t, fim=3.1):
    o = '<rect x="-300" y="-300" width="1700" height="2600" fill="#f0e4c8"/>' + "".join(P_(f"M-300,{y} H1400", w=4, c="#e0d0b0") for y in range(-300, 1300, 80)) + R_(-300, 1280, 1700, 900, "#8ac86a", 0, 6)
    o += R_(700, 300, 300, 400, "#8ad0f4", 8, 8) + P_("M850,300 V700 M700,500 H1000", w=10, c="#fff")
    k = su((t - 1.2) / .5)
    o += pote(540, 1180, 1.2, t, k)
    hy = entre(t, [(0, 1700), (.5, 1150), (1.0, 1400)])[0]
    o += gente("namorada_c", "happy" if t < 1.2 else ("tonto" if t < 2.2 else "dormindo"), 300, 1700 + 40 * su((t - 2.2) / .5), 1.35, t, 1, R=(12 + 100 * su(t / .4) - 80 * su((t - .9) / .3), 60), tilt=-10 * su((t - 2.2) / .5))
    o += gente("tributo_c", "happy" if t < 1.8 else "apavorado", 800, 1700, 1.35, t, 0, flip=True, L=(12 + 118 * su((t - 2.1) / .3), 80))
    return lente(t, [(0, 1.6, 480, 1150), (1.3, 1.7, 540, 1150), (fim, 1.15, 540, 1200)], o)


def f_anos(t, fim=4.9):
    o = '<rect x="-300" y="-300" width="1700" height="2600" fill="#3a2e3a"/>' + f'<path d="M540,-100 L260,1700 H820 Z" fill="#ffe8a0" opacity=".12"/>' + R_(-300, 1500, 1700, 800, "#2a2028", 0, 6)
    k = su((t - .3) / .9)
    # a multidão e a menina de braço erguido, à direita (revela quando a câmera anda)
    m = su((t - 2.0) / .6)
    o += f'<rect x="700" y="-300" width="1400" height="1800" fill="#ff9a4a" opacity="{.18+.2*m:.2f}"/>' + R_(700, 1500, 1400, 800, "#4a3028", 0, 6)
    for i in range(12):
        x = 760 + i * 95; up = su((t - 2.6 - (i % 5) * .1) / .3)
        o += gente(("leo", "pri", "caio", "malu", "gui", "nanda", "theo")[i % 7], "gritando" if up > .5 else "surprised", x, 1440, .6, t, i, R=(12 + 150 * up, 150 * up), L=(12 + 150 * up * (i % 2), 150 * up))
    up = su((t - 2.5) / .3)
    o += R_(1020, 1560, 260, 80, "#8a6a4a", 8, 7) + gente("nina", "determined", 1150, 1570, 1.1, t, 9, R=(12 + 160 * up, 160 * up), flip=True)
    o += f'<g opacity="{1-k:.2f}">' + gente("tributo_c", "sad", 540, 1700, 1.4, t, 0) + "</g>" + f'<g opacity="{k:.2f}">' + gente("mentor_c", "entediado", 540, 1700, 1.4, t, 0, R=(40, 90)) + "</g>" + G_(forma("M-24,-90 H24 V-40 Q44,-20 44,20 V110 H-44 V20 Q-44,-20 -24,-40 Z", "#6a8a4a", "", 6), 700, 1250, 1.0 * k, 20)
    return lente(t, [(0, 1.3, 540, 1150), (2.0, 1.25, 560, 1150), (2.9, .85, 840, 1150), (fim, .8, 860, 1130)], o)


def f_final(t, fim=4.5):
    o = borda(t, su((t - .5) / .1) * (1 - su((t - 1.3) / .6)) + .15, 770, 1040)
    px, py = entre(t, [(0, 600, 1240), (.5, 770, 1040), (1.1, 560, 1220), (1.25, 600, 1240)])
    o += pedra(px, py, 1.2, t * 600) + gente("tributo_c", "orgulhoso" if t > 1.3 else "smile", 480, 1700, 1.35, t, 0, R=(12 + 118 * su(t / .2) - 50 * su((t - .3) / .2), 70), look=(7, -3))
    return lente(t, [(0, 1.3, 620, 1200), (1.8, 1.2, 620, 1150), (fim, .8, 600, 1000)], o)
