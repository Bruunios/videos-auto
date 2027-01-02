"""Cenas em vetor do ImaginaSó de 02/01/2027 (E se você ficasse duas semanas sem internet no celular?), estilo das técnicas (bg49).
Cenários NOVOS: sala_noite (sala com sofá, TV, estante, gato, luz do abajur), mesa_perto (tampo de mesa em close, caneca e celular),
lab_pesquisa (laboratório com telas e gráficos), predio_cortado (prédio visto em corte, 4 andares, para a câmera descer), parque_lado (parque em 3 camadas).
A tela do celular é desenhada junto, dentro da cena (o texto nela existe na cena)."""
import math, random
import bg49 as T
from bg49 import *  # noqa
from bg50 import txt, FONT
from bichos import OL, P_, E_, G_, forma, esc, cla, cat
from bg33 import _gr, R_, nuvem, solz, arvore, moita, lua, estrelas
import bg48 as _b48

EU = "voce_celular_c"


# ------------------------------------------------------------------ celular
def celular(x, y, s=1., t=0., modo="feed", k=0., rot=0):
    """modo: feed (rede social rolando) | vazio (sem internet) | basico (só ligação e SMS) | tempo (tempo de tela, k 0..1 de 5h14 a 2h41) | volta (ícones voltando)"""
    o = R_(-150, -290, 300, 580, "#1e1e28", 34, 8) + R_(-132, -258, 264, 516, "#f4f6fa", 14, 0)
    if modo == "feed":
        d = (t * 260) % 240
        o += f'<clipPath id="cf"><rect x="-132" y="-258" width="264" height="516"/></clipPath><g clip-path="url(#cf)">'
        for q in range(-1, 4):
            y0 = -250 + q * 240 - d
            o += R_(-116, y0, 232, 150, ("#ffb0c8", "#8ad0f4", "#ffe08a", "#b8e8a0")[q % 4], 10, 4) + E_(-96, y0 + 176, 14, 14, "#e5484d", 0) + P_(f"M-70,{y0+176} h100", w=8, c="#c8c8d8")
            o += forma(f"M0,{y0+58} l26,16 l-26,16 Z", "#fff", "", 4)
        o += "</g>"
        o += "".join(G_(ic, 80, -200 + 70 * q, 1 - k if q < 3 else 1) for q, ic in enumerate((forma("M0,8 C-24,-14 -10,-30 0,-16 C10,-30 24,-14 0,8 Z", "#e5484d", "", 3), R_(-16, -12, 32, 24, "#e5484d", 6, 3), R_(-14, -16, 28, 32, "#3a8ad8", 4, 3))))
    elif modo == "vazio":
        o += R_(-132, -258, 264, 516, "#d8dce4", 14, 0) + G_(P_("M-60,0 Q0,-50 60,0 M-36,26 Q0,-4 36,26", w=12, c="#9aa0ae") + E_(0, 52, 10, 10, "#9aa0ae", 0) + P_("M-70,-60 L70,80", w=12, c="#e5484d"), 0, -20, 1.4)
        o += P_("M-60,150 h120", w=10, c="#b8bcc8")
    elif modo == "basico":
        o += R_(-132, -258, 264, 516, "#2a3a5a", 14, 0)
        for q in range(8):
            f = 1 - su((t - .1 - q * .12) / .2)
            if f > 0: o += G_(R_(-34, -34, 68, 68, ("#e5484d", "#ffd34a", "#8a5ad8", "#3a8ad8", "#ff8a4a", "#6cc24a", "#ff7ab0", "#2fa58a")[q], 16, 4), -70 + (q % 3) * 70, -180 + (q // 3) * 90, f)
        o += R_(-100, 120, 80, 80, "#4ac85a", 20, 5) + P_("M-78,140 q4,30 30,40 l8,-10 l-12,-10 l-8,6 q-10,-6 -12,-18 l8,-6 l-8,-12 Z", w=4, c="#fff") + R_(20, 120, 80, 80, "#3a8ad8", 20, 5) + forma("M34,140 H86 V176 H50 L40,186 V176 H34 Z", "#fff", "", 3)
    elif modo == "tempo":
        m = int(314 - 153 * k); h, mi = divmod(m, 60)
        o += txt("Tempo de tela", 0, -190, 30, "#3a3a44") + txt(f"{h}h{mi:02d}", 0, -100, 74, "#2a2a34") + txt("por dia", 0, -56, 26, "#8a8aa0")
        o += "".join(R_(-110 + q * 32, 180 - (140 - 60 * k * (q > 2)) * (.6 + .4 * math.sin(q * 1.7) ** 2), 22, (140 - 60 * k * (q > 2)) * (.6 + .4 * math.sin(q * 1.7) ** 2), "#3a8ad8" if q < 3 else "#6cc24a", 4, 3) for q in range(7))
    elif modo == "volta":
        o += R_(-132, -258, 264, 516, "#2a3a5a", 14, 0)
        for q in range(8):
            f = su((t - q * .1) / .2)
            if f > 0: o += G_(R_(-34, -34, 68, 68, ("#e5484d", "#ffd34a", "#8a5ad8", "#3a8ad8", "#ff8a4a", "#6cc24a", "#ff7ab0", "#2fa58a")[q], 16, 4), -70 + (q % 3) * 70, -180 + (q // 3) * 90, f)
    o += R_(-40, -276, 80, 14, "#0e0e14", 6, 0)
    return G_(o, x, y, s, rot)


def mao_cel(x, y, s=1., t=0., modo="feed", k=0., dedo=0., pele="#8a5a3a"):
    """mão segurando o celular, em primeiro plano"""
    o = P_("M20,420 L40,560", w=200) + P_("M20,420 L40,560", w=176, c="#ff8a3a")
    o += forma("M-160,140 C-180,300 -120,440 20,450 C150,450 190,320 170,160 Z", pele, "", 8)
    o += celular(0, 0, 1, t, modo, k)
    o += forma(f"M120,{60+dedo:.0f} C150,{40+dedo:.0f} 190,{70+dedo:.0f} 180,{130+dedo:.0f} L160,200 L120,190 Z", pele, "", 7)
    o += "".join(forma(f"M-150,{60+q*70} C-190,{50+q*70} -200,{100+q*70} -170,{120+q*70} L-130,{120+q*70} Z", pele, "", 7) for q in range(3))
    return G_(o, x, y, s)


# ------------------------------------------------------------------ sala à noite
_SN = None


def sala_noite():
    global _SN
    if _SN is None:
        o = _gr("#3a3458", "#2a2444", -300, 1300) + "".join(P_(f"M{x},-300 V1300", w=24, c="#342e50") for x in range(-300, 1400, 90))
        o += R_(-120, 240, 360, 480, "#1a1a3a", 8, 8) + estrelas(18, 4, 700).replace('cx="', 'data-x="') + lua(80, 380, 40) + P_("M60,240 V720 M-120,480 H240", w=10, c="#c8c0d8") + R_(-140, 700, 400, 30, "#8a7a9a", 4, 6)
        o += R_(760, 260, 420, 620, "#8a5a36", 6, 8) + "".join(R_(776, 280 + j * 150, 388, 20, "#6a4226", 2, 5) for j in range(4)) + "".join(_b48._livros(790 + (j % 2) * 180, 420 + (j // 2) * 150, 160, 100, j) for j in range(6))
        o += R_(820, 300, 60, 100, "#6cc24a", 10, 5) + G_(moita(0, 0, .5), 1100, 430)
        o += R_(-300, 1240, 1700, 40, "#1e1a30", 0, 6) + '<rect x="-300" y="1280" width="1700" height="1000" fill="#6a4a5a"/>' + "".join(P_(f"M-300,{1280+d} H1400", w=4, c="#5a3a4a") for d in (50, 130, 240, 400))
        o += E_(540, 1620, 520, 120, "#8a5a8a", 6) + E_(540, 1620, 420, 90, "#a06aa0", 0)
        # abajur e luz
        o += P_("M260,1250 V900", w=10) + forma("M180,900 L340,900 L300,800 L220,800 Z", "#ffd34a", "", 7) + '<path d="M200,900 L-100,1500 H660 L320,900 Z" fill="#ffe8a0" opacity=".13"/>'
        # sofá
        o += R_(150, 1000, 780, 300, "#3a8a9a", 40, 9) + R_(110, 1120, 860, 220, "#4aa0b0", 40, 9) + R_(90, 1080, 110, 280, "#3a8a9a", 30, 8) + R_(880, 1080, 110, 280, "#3a8a9a", 30, 8) + R_(230, 1060, 170, 130, "#ffd34a", 24, 6) + P_("M140,1340 v50 M940,1340 v50", w=14)
        _SN = o
    return _SN


def no_sofa(kind, expr, x, t, s=1.35, **k):
    return gente(kind, expr, x, 1380, s, t, 0, **k) + R_(x - 170 * s / 1.35, 1240, 340 * s / 1.35, 110, "#4aa0b0", 30, 8)


def gato(x, y, s=1., t=0., expr="normal", look=(0, 0)):
    return cat(x, y, s, tipo="preto", t=t, expr=expr, look=look)


# ------------------------------------------------------------------ mesa de perto
def mesa_perto(t, manha=0.):
    o = _gr("#4a3a5a" if not manha else "#f0d8b0", "#2a2238" if not manha else "#e8c090", -300, 800)
    o += '<rect x="-300" y="700" width="1700" height="1500" fill="#a8703a"/>' + "".join(P_(f"M-300,{700+d} C300,{690+d} 800,{720+d} 1400,{700+d}", w=5, c="#8a5a2a") for d in (120, 300, 520, 800))
    o += G_(forma("M-90,-120 H90 V110 Q0,150 -90,110 Z", "#f4ecd8", '<path d="M-90,-60 H90" stroke="#e5484d" stroke-width="14"/>', 8) + forma("M90,-60 C170,-60 170,60 90,50", "none", "", 14) + E_(0, -120, 90, 24, "#6a3a1e", 6), 850, 900, 1.3)
    return o


# ------------------------------------------------------------------ laboratório
_LAB = None


def lab_pesquisa():
    global _LAB
    if _LAB is None:
        o = _gr("#e6f0f4", "#cfdde6", -300, 1250) + "".join(P_(f"M-300,{y} H1400", w=3, c="#c0d0dc") for y in range(-200, 1250, 100))
        for i, x in enumerate((-160, 300, 760)):
            o += R_(x, 280, 380, 260, "#2a2e3a", 10, 8) + R_(x + 16, 296, 348, 228, "#0e2a3a", 4, 0)
            o += P_(f"M{x+40},{480} " + " ".join(f"L{x+40+q*40},{480-40*math.sin(q*.9+i)-q*12}" for q in range(8)), w=7, c=("#6cf0a0", "#ffd34a", "#6ad0ff")[i])
            o += R_(x + 160, 540, 60, 60, "#4a4e5a", 0, 6)
        o += R_(-300, 900, 1700, 40, "#e8eef2", 4, 7) + R_(-300, 940, 1700, 300, "#b8c8d4", 0, 7)
        for x, c in ((60, "#6ad0ff"), (140, "#ff7ab0"), (900, "#ffd34a"), (980, "#6cf0a0")):
            o += forma(f"M{x-20},760 V840 Q{x-50},880 {x},900 Q{x+50},880 {x+20},840 V760 Z", "#e8f8ff", f'<path d="M{x-36},860 Q{x},890 {x+36},860 Q{x+30},890 {x},896 Q{x-30},890 {x-36},860 Z" fill="{c}"/>', 5)
        o += R_(380, 700, 320, 200, "#fffaf0", 6, 6) + "".join(P_(f"M400,{740+q*34} h{260-q*30}", w=6, c="#8a8aa0") for q in range(5))
        o += '<rect x="-300" y="1240" width="1700" height="1000" fill="#d8e0e6"/>' + "".join(P_(f"M{540+k*70},1240 L{540+k*300},2200", w=4, c="#c0ccd4") for k in range(-12, 13))
        _LAB = o
    return _LAB


# ------------------------------------------------------------------ prédio em corte
def predio_cortado(t, saindo=0.):
    o = _gr("#ffb07a", "#ffe6b8", -2600, 0) + solz(860, -2200, 90) + nuvem(200, -2300, 1.2)
    o += R_(-40, -2000, 1160, 3400, "#c87a5a", 0, 10)
    quem = (("kenji", "#fff1c8"), ("bia", "#d8f0e0"), ("lia", "#f0dcf8"), ("dona_cida", "#dcecff"))
    for j, (k, cor) in enumerate(quem):
        y = -1900 + j * 700
        o += R_(20, y, 1040, 620, cor, 6, 8) + R_(60, y + 60, 200, 160, "#9cd0f0", 6, 6) + R_(780, y + 280, 240, 340, "#a8703a", 6, 7) + R_(820, y + 300, 160, 300, "#8a5a2a", 4, 5)
        o += _b48._livros(320, y + 240, 200, 70, j) + R_(300, y + 310, 240, 20, "#8a5a36", 3, 5)
        sai = su((t - .25 - j * .3) / .3)
        x = 560 + 330 * sai
        o += (anda(t, k, x, y + 600, .95, "happy", 9, j) if 0 < sai < 1 else gente(k, "happy" if sai >= 1 else "entediado", x, y + 600, .95, t, j, R=(12 + 60 * (sai == 0), 40)))
        if sai < .2: o += celular(x + 70, y + 330, .25, t, "vazio")
        o += R_(-40, y + 620, 1160, 80, "#a85a3a", 0, 8)
    o += R_(-300, 900, 1700, 20, "#d8cdb8", 0, 6) + '<rect x="-300" y="920" width="1700" height="1400" fill="#c8bca8"/>'
    o += arvore(120, 940, 1.2) + arvore(980, 960, 1.1, "#ff9ac0")
    fa = su((t - 2.2) / .5)
    o += gente("bia", "rindo" if t > 2.6 else "smile", 380, 1500, 1.35, t, 1, R=(12 + 90 * fa, 40)) + gente("kenji", "gargalhada" if t > 2.6 else "happy", 720, 1500, 1.35, t, 2, flip=True, L=(12 + 90 * fa * (t > 3), 40))
    return o


# ------------------------------------------------------------------ parque de lado
def parque_lado(t, v=0.):
    o = _gr("#6ac0f4", "#e8f8ff", -200, 1100) + solz(860, 300, 80) + nuvem(220 - 20 * t, 300, 1.1)
    d1, d2, d3 = (v * .25 * t) % 1400, (v * .55 * t) % 1400, (v * t) % 600
    fundo = T._predios(6, 1000, 260, 520, [cla(c, .35) for c in T.CASAS], -200, 1300)
    o += f'<g transform="translate({-d1:.0f},0)">{fundo}</g><g transform="translate({1400-d1:.0f},0)">{fundo}</g>'
    mid = '<path d="M-200,1020 H1300 V1300 H-200 Z" fill="#6cbf52"/>' + "".join(arvore(x, 1060, 1.0, ("#4aa852", "#ff9ac0", "#3f9a48")[i % 3]) for i, x in enumerate((-60, 300, 660, 1020)))
    o += f'<g transform="translate({-d2:.0f},0)">{mid}</g><g transform="translate({1400-d2:.0f},0)">{mid}</g>'
    o += '<path d="M-200,1250 H1400 V2200 H-200 Z" fill="#7ccc58"/><path d="M-200,1440 H1400 V1700 H-200 Z" fill="#e6d2a8" stroke="#1a1226" stroke-width="6"/>'
    o += "".join(P_(f"M{x-d3:.0f},1560 h60", w=6, c="#cdb890") for x in range(0, 1800, 150))
    return o


def corre_lado(t, kind, x, pes, s=1.3, expr="happy"):
    a, c = math.sin(t * 15), math.cos(t * 15)
    return character(kind, expr, x - 150 * s, pes - (445 + 20 * abs(c)) * s, s, pose=T._pose(L=(20 + 56 * a, 70), R=(20 - 56 * a, 70), legs=(40 * a - 4, -40 * a - 4), knees=(max(0, 64 * c), max(0, -64 * c)), tilt=6))


# ================================================================== CENAS
def c_abertura(t, fim=6.3):
    """uma cena só: a mão com o celular, o feed rolando, os ícones somem, a câmera abre e revela você no sofá"""
    o = sala_noite() + gato(870, 1330, 1.0, t, "normal" if t < 4 else "surpreso", look=(-4, 0))
    dedo = 20 * math.sin(t * 6) * (t < 3.3)
    tira = su((t - 3.4) / 1.6)
    o += no_sofa(EU, "encantado" if t < 3.3 else ("surprised" if t < 4.8 else "confuso"), 480, t, 1.35, R=(110, 80), look=(4, 4))
    cel = mao_cel(640, 900, .42, t, "feed" if t < 5.0 else "vazio", tira, dedo)
    o += cel
    return lente(t, [(0, 3.4, 640, 900), (1.2, 3.1, 650, 900), (3.3, 2.6, 640, 880), (4.6, 1.6, 600, 1000), (fim, 1.15, 560, 1080)], o)


def c_basico(t, fim=2.1):
    o = sala_noite() + no_sofa(EU, "desconfiado", 480, t, 1.35, R=(110, 80)) + mao_cel(640, 900, .42, t, "basico", 0, 30 * su((t - .1) / .3))
    return lente(t, [(0, 1.6, 600, 1000), (.4, 2.6, 640, 900), (fim, 2.8, 640, 880)], o)


def c_castigo(t, fim=3.2):
    """o celular vira uma prancheta na mão da cientista (objeto que se transforma)"""
    k = su((t - .3) / .6)
    o = lab_pesquisa() if k > .5 else sala_noite()
    if k > .5:
        o += gente("dra_ana", "pensativo" if t < 1.6 else "orgulhoso", 420, 1600, 1.4, t, 0, R=(110, 80), L=(12 + 100 * su((t - 1.8) / .3), 60))
        o += gente("cientista", "encantado", 860, 1600, 1.15, t, 1, flip=True, R=(12 + 90 * su((t - 2.2) / .3), 40))
        o += G_(R_(-100, -140, 200, 280, "#c8a06a", 10, 7) + R_(-80, -110, 160, 230, "#fffaf0", 4, 4) + "".join(P_(f"M-60,{-80+q*40} h{100-q*10}", w=6, c="#8a8aa0") for q in range(5)), 600, 1060, .5 + .4 * k)
    else:
        o += no_sofa(EU, "confuso", 480, t, 1.35, R=(110, 80)) + mao_cel(640, 900, .42, t, "vazio")
    bri = math.sin(math.pi * min(1, k * 1.0))
    o += f'<circle cx="600" cy="1000" r="{600*bri:.0f}" fill="#fff" opacity="{.7*bri:.2f}"/>'
    return lente(t, [(0, 2.6, 640, 900), (.6, 2.0, 600, 1000), (1.3, 1.0, 560, 1050), (fim, 1.1, 560, 1050)], o)


def c_quatrocentas(t, fim=3.9):
    o = str(_b48.rua_de_cima(True))
    r = random.Random(12)
    for i in range(110):
        x, y = r.uniform(-300, 1380), r.uniform(-200, 2100); a = r.uniform(0, 360)
        des = su((t - .6 - r.uniform(0, 2.2)) / .2)
        c = "#6ad0ff" if des < .5 else "#5a5a6a"
        o += G_(T._deci(0, 0, r.choice(T.CASAS), r.choice(("#1e1410", "#6a4232", "#c8904a")), a, t * .4, i), x, y, 1.8) + f'<rect x="{x-9}" y="{y-44}" width="18" height="26" rx="4" fill="{c}" stroke="{OL}" stroke-width="3"/>' + (f'<circle cx="{x}" cy="{y-31}" r="{30*(1-des):.0f}" fill="#6ad0ff" opacity=".25"/>' if des < 1 else "")
    return lente(t, [(0, 2.4, 540, 960), (fim, .95, 540, 960)], o)


def c_mao(t, fim=3.1):
    """detalhe: a mão anda sozinha na mesa até o celular"""
    o = mesa_perto(t) + celular(300, 1000, .8, t, "vazio", 0, -70)
    hx = 880 - 420 * su((t - .2) / 1.0) + 60 * su((t - 1.3) / .3) - 100 * su((t - 1.8) / .4)
    o += G_(forma("M0,0 C-80,-40 -200,-20 -240,40 C-200,90 -80,110 0,80 Z", "#8a5a3a", "".join(P_(f"M{-210+q*20},{20+q*14} l-70,{-30+q*20}", w=30) + P_(f"M{-210+q*20},{20+q*14} l-70,{-30+q*20}", w=18, c="#8a5a3a") for q in range(4)), 8) + P_("M0,40 H700", w=150) + P_("M0,40 H700", w=130, c="#ff8a3a"), hx, 1080 + 10 * math.sin(t * 20) * (t > 1.2))
    if t > 2.0: o += G_(forma("M0,-40 l30,20 h-60 Z", "#e5484d", "", 4), 300 + 60 * math.sin(t * 30), 700, 1.2)
    return lente(t, [(0, 1.1, 640, 1050), (fim, 1.35, 420, 1040)], o)


def c_desbloqueia(t, fim=3.8):
    """rosto iluminado -> a tela -> abre e revela o gato olhando"""
    o = sala_noite() + gato(850, 1330, 1.1, t, "normal" if t < 2.6 else "feliz", look=(-6, -2))
    o += no_sofa(EU, "encantado" if t < .8 else ("confuso" if t < 2.2 else "envergonhado"), 480, t, 1.35, R=(110, 80), look=(4, 4))
    o += mao_cel(640, 900, .42, t, "vazio" if t > .7 else "basico", 0, 20 * math.sin(t * 7) * (.7 < t < 2.2))
    o += f'<circle cx="480" cy="700" r="160" fill="#bfe8ff" opacity="{.18+.06*math.sin(t*5):.2f}"/>'
    return lente(t, [(0, 3.0, 470, 720), (.8, 3.0, 630, 880), (1.8, 2.8, 640, 880), (2.5, 1.2, 640, 1050), (fim, 1.25, 680, 1100)], o)


def relogio(x, y, s=1., t=0., vel=1.):
    o = E_(0, 0, 300, 300, "#f8f4ec", 12) + E_(0, 0, 270, 270, "#fffaf0", 0) + "".join(P_(f"M{240*math.sin(q*math.pi/6):.0f},{-240*math.cos(q*math.pi/6):.0f} L{270*math.sin(q*math.pi/6):.0f},{-270*math.cos(q*math.pi/6):.0f}", w=10) for q in range(12))
    a1 = t * 90 * vel; a2 = t * 8 * vel
    o += P_(f"M0,0 L{200*math.sin(math.radians(a1)):.0f},{-200*math.cos(math.radians(a1)):.0f}", w=14) + P_(f"M0,0 L{130*math.sin(math.radians(a2+60)):.0f},{-130*math.cos(math.radians(a2+60)):.0f}", w=20) + E_(0, 0, 20, 20, "#e5484d", 5)
    return G_(o, x, y, s)


def c_dia_maior(t, fim=3.0):
    """o relógio enorme desacelera e vira o sol nascendo na janela"""
    k = su((t - 1.2) / .8)
    o = _gr(cla("#2a3458", k * .6), "#ffc88a" if k > .5 else "#3a3458", -300, 1300)
    o += f'<circle cx="540" cy="{900+200*k:.0f}" r="{320+40*k:.0f}" fill="#ffe07a" opacity="{k:.2f}"/>'
    o += f'<g opacity="{1-k:.2f}">' + relogio(540, 900, 1.6 - .4 * k, t, 1 - .8 * su(t / 1.2)) + "</g>"
    o += R_(-300, 1240, 1700, 60, "#6a4a3a", 0, 8) + f'<path fill-rule="evenodd" d="M-300,-300 H1400 V2200 H-300 Z M120,300 H960 V1240 H120 Z" fill="#c8a07a" opacity="{k:.2f}"/>' + '<rect x="-300" y="1300" width="1700" height="900" fill="#8a5a3a"/>'
    o += gente(EU, "surprised" if t < 1.6 else "encantado", 540, 1720, 1.3, t, 0, L=(12 + 110 * k, 80), R=(12 + 110 * k, 80), look=(0, -6))
    return lente(t, [(0, 1.9, 540, 900), (1.2, 1.5, 540, 950), (fim, 1.0, 540, 1050)], o)


def c_tempo(t, fim=4.5):
    o = mesa_perto(t, 1) + celular(540, 980, 1.6, t, "tempo", su((t - 1.2) / 2.2))
    o += G_(forma("M0,0 C-80,-40 -200,-20 -240,40 C-200,90 -80,110 0,80 Z", "#8a5a3a", "", 8) + P_("M0,40 H700", w=150) + P_("M0,40 H700", w=130, c="#ff8a3a"), 960 - 90 * su((t - .4) / .3) + 90 * su((t - 1.0) / .3), 1500)
    return lente(t, [(0, 1.0, 540, 1000), (fim, 1.25, 540, 900)], o)


def c_predio(t, fim=4.7):
    o = predio_cortado(t)
    return lente(t, [(0, 1.0, 540, -1600), (2.0, 1.0, 540, 100), (2.4, 1.05, 540, 1100), (fim, 1.2, 550, 1150)], o)


def c_exercicio(t, fim=3.2):
    o = parque_lado(t, 800)
    o += corre_lado(t, EU, 480, 1640, 1.35, "happy" if t < 1.2 else "pensativo")
    o += corre_lado(t + .3, "jorge", 180 + 20 * math.sin(t), 1600, 1.15, "rindo")
    return lente(t, [(0, 1.05, 480, 1150), (fim, 1.15, 560, 1100)], o)


def c_desiste(t, fim=1.5):
    o = sala_noite() + gato(860, 1330, 1.1, t, "surpreso" if t > .6 else "normal", look=(-6, 0))
    pega = su(t / .4)
    o += no_sofa(EU, "envergonhado" if t > .5 else "suplicante", 480, t, 1.35, R=(110 * pega, 80 * pega))
    o += mao_cel(640 - 200 * (1 - pega), 900 + 300 * (1 - pega), .42, t, "feed")
    return lente(t, [(0, 1.3, 640, 1050), (fim, 1.45, 720, 1100)], o)


def c_calendario(t, fim=3.7):
    o = _gr("#f4ead8", "#e6d8bc", -300, 1300) + R_(-300, 1240, 1700, 30, "#8a6a4a", 0, 6) + '<rect x="-300" y="1270" width="1700" height="900" fill="#c89a62"/>'
    o += R_(140, 180, 800, 560, "#fffaf0", 10, 8) + R_(140, 180, 800, 90, "#e5484d", 10, 8) + txt("JANEIRO", 540, 245, 52, "#fff")
    for q in range(14):
        x, y = 190 + (q % 7) * 102, 310 + (q // 7) * 190
        o += R_(x, y, 90, 160, "#f4f0e8", 6, 4) + txt(str(q + 1), x + 45, y + 50, 38, "#3a3a44")
        k = su((t - .2 - q * .2) / .15)
        if k > 0: o += P_(f"M{x+10},{y+30} L{x+10+70*k:.0f},{y+30+110*k:.0f} M{x+80},{y+30} L{x+80-70*k:.0f},{y+30+110*k:.0f}", w=10, c="#e5484d")
    dia = min(13, int(max(0, t - .2) / .2))
    hx, hy = 190 + (dia % 7) * 102 + 80, 310 + (dia // 7) * 190 + 140
    o += G_(R_(-14, -150, 28, 130, "#e5484d", 5, 6) + forma("M-14,-20 H14 L0,16 Z", "#f4d9b0", "", 5), hx, hy, 1., 24) + T.braco(hx, hy + 20, "#ff8a3a", "#8a5a3a", -20)
    ks = ["leo", "pri", "caio", "malu", "gui", "nanda", "theo", "nina", "beto", "lia"]
    for i, k in enumerate(ks):
        des = su((t - .6 - (i * 0.37) % 2.4) / .3) if i % 2 == 0 or i == 9 else 0
        if i in (1, 5, 7, 9): des = 0
        x = 60 + i * 106
        o += gente(k, "surprised" if des > .5 else "determined", x, 1700 + 30 * des, .78, t, i, R=(12 + 100 * des, 100 * des))
        if des > .5: o += celular(x + 40, 1320, .16, t, "feed")
    return lente(t, [(0, 1.3, 540, 560), (1.6, 1.1, 540, 700), (fim, .95, 540, 1050)], o)


def c_lupa(t, fim=1.6):
    o = lab_pesquisa() + gente(EU, "confuso", 620, 1700, 1.5, t, 0, look=(-5, -2))
    lx = 300 + 300 * su(t / 1.2)
    o += G_(E_(0, 0, 130, 130, "none", 18).replace('fill="none"', 'fill="#d8f4ff" fill-opacity=".35"') + P_("M90,90 L220,220", w=40) + P_("M90,90 L220,220", w=26, c="#8a5a36"), lx, 900, 1.0)
    o += gente("dra_ana", "pensativo", 180, 1700, 1.3, t, 1, R=(110, 60))
    return lente(t, [(0, 1.6, 480, 1000), (fim, 1.25, 520, 1050)], o)


def c_noventa(t, fim=5.0):
    o = _gr("#8ad0f4", "#eafaff", -300, 1100) + solz(900, 260, 70) + '<path d="M-300,1100 H1400 V2200 H-300 Z" fill="#8ac86a"/>' + "".join(arvore(x, 1120, 1.1, ("#4aa852", "#ff9ac0")[i % 2]) for i, x in enumerate((-40, 360, 760, 1160)))
    ks = ["leo", "pri", "caio", "malu", "gui", "nanda", "theo", "nina", "beto", "lia"]
    for i, k in enumerate(ks):
        x = -100 + i * 150; bom = su((t - .2 - i * .18) / .25) if i != 6 else 0
        e = ("rindo", "aliviado", "encantado")[i % 3] if bom > .5 else "neutral"
        o += gente(k, e, x, 1620 - 40 * (i % 2), 1.0, t, i, R=(12 + 120 * bom * (i % 3 == 1), 120 * bom * (i % 3 == 1)), L=(12 + 120 * bom * (i % 3 == 1), 120 * bom * (i % 3 == 1)))
        if bom > .5:
            ic = (forma("M0,8 C-24,-14 -10,-30 0,-16 C10,-30 24,-14 0,8 Z", "#ff7ab0", "", 3), E_(0, 0, 20, 20, "#ffd34a", 4), G_(E_(0, 0, 22, 14, "#fff", 4) + E_(0, 0, 8, 8, OL, 0), 0, 0))[i % 3]
            o += G_(ic, x, 1620 - 40 * (i % 2) - 560 - 20 * math.sin(t * 3 + i), 1.6 * bom)
    return lente(t, [(0, 1.6, 100, 1250), (fim, 1.6, 1100, 1250)], o) if False else lente(t, [(0, 1.5, 120, 1250), (2.8, 1.5, 860, 1250), (fim, .95, 540, 1150)], o)


def c_espelho(t, fim=4.0):
    o = _gr("#f0e4d0", "#e0d0b8", -300, 1300) + R_(-300, 1240, 1700, 30, "#8a6a4a", 0, 6) + '<rect x="-300" y="1270" width="1700" height="900" fill="#a8764a"/>'
    o += R_(560, 240, 420, 1020, "#c8a070", 20, 10) + R_(590, 270, 360, 960, "#d8f0f8", 10, 4)
    k = su((t - 1.0) / .8)
    ref = f'<svg x="590" y="270" width="360" height="960" viewBox="590 270 360 960">' + f'<g opacity="{1-k:.2f}">' + gente(EU, "pensativo", 770, 1240, 1.2, t, 0, flip=True) + "</g>" + f'<g opacity="{k:.2f}">' + gente("voce_kid_c", "encantado", 770, 1240, 1.3, t, 0, flip=True) + "</g>" + "</svg>"
    o += ref + '<path d="M620,300 L720,300 L620,520 Z" fill="#fff" opacity=".35"/>'
    o += gente(EU, "pensativo" if t < 1.2 else "surprised" if t < 2.4 else "rindo", 330, 1700, 1.4, t, 0, look=(7, -2), R=(12 + 90 * su((t - 2.6) / .3), 60))
    o += G_(R_(-90, -60, 180, 120, "#3a8ad8", 6, 6) + P_("M0,-60 V60", w=6), 240, 1180, 1, -10)
    return lente(t, [(0, 1.0, 540, 1050), (1.2, 1.45, 760, 900), (2.6, 1.45, 760, 900), (fim, 1.05, 540, 1050)], o)


def c_volta(t, fim=1.7):
    o = mesa_perto(t, 1) + celular(540, 980, 1.5, t, "volta")
    for q in range(6):
        k = su((t - .5 - q * .15) / .3)
        if k > 0: o += G_(R_(-90, -30, 180, 60, "#fffaf0", 14, 5) + E_(-60, 0, 14, 14, "#e5484d", 0) + P_("M-34,0 h100", w=8, c="#c8c8d8"), 540 + 380 * math.cos(q * 1.1), 980 + 500 * math.sin(q * 1.1) * k, .8 * k)
    return lente(t, [(0, 1.4, 540, 980), (fim, 1.0, 540, 980)], o)


def c_gaveta(t, fim=2.2):
    o = _gr("#f4ead8", "#e6d8bc", -300, 1300) + '<rect x="-300" y="1270" width="1700" height="900" fill="#c89a62"/>' + R_(700, 300, 300, 400, "#8ad0f4", 8, 8) + P_("M850,300 V700 M700,500 H1000", w=10, c="#fff")
    o += R_(140, 1000, 600, 420, "#8a5a36", 10, 8) + R_(170, 1040, 540, 140, "#a8704a", 6, 6) + E_(440, 1110, 30, 14, "#ffd34a", 5)
    ab = su(t / .3) - su((t - 1.0) / .3)
    o += R_(170, 1040 + 120 * ab, 540, 140, "#b8804a", 6, 6)
    if t < 1.0: o += celular(440, 1000 + 160 * su((t - .4) / .4), .35, t, "volta", 0, 90)
    sai = su((t - 1.4) / .6)
    o += gente(EU, "smile" if t < 1.2 else "happy", 760 + 300 * sai, 1700, 1.35, t, 0, flip=True, R=(12 + 100 * (t < 1.0), 90)) if sai < .05 else anda(t, EU, 760 + 400 * sai, 1700, 1.35, "happy", 9, flip=False)
    return lente(t, [(0, 1.2, 480, 1150), (fim, 1.05, 620, 1100)], o)


def c_voce(t, fim=3.0):
    """pra você: uma mão segura o celular e na tela passa o começo do vídeo (volta ao início)"""
    o = '<rect x="-300" y="-300" width="1700" height="2600" fill="#2a2444"/>'
    tela = f'<svg x="-132" y="-258" width="264" height="516" viewBox="0 0 1080 1920" preserveAspectRatio="xMidYMid slice">{lente(t, [(0, 1.15, 560, 1080)], sala_noite() + no_sofa(EU, "encantado", 480, t, 1.35, R=(110, 80)) + mao_cel(640, 900, .42, t, "feed"))}</svg>'
    cel = R_(-150, -290, 300, 580, "#1e1e28", 34, 8) + tela + R_(-40, -276, 80, 14, "#0e0e14", 6, 0)
    pele = "#d9a27c"
    o += G_(forma("M-160,140 C-180,300 -120,440 20,450 C150,450 190,320 170,160 Z", pele, "", 8) + cel + "".join(forma(f"M-150,{60+q*70} C-190,{50+q*70} -200,{100+q*70} -170,{120+q*70} L-130,{120+q*70} Z", pele, "", 7) for q in range(3)) + forma("M120,60 C150,40 190,70 180,130 L160,200 L120,190 Z", pele, "", 7), 540, 960, 2.2)
    return lente(t, [(0, 1.0, 540, 1000), (fim, 1.5, 540, 900)], o)


def c_escolha(t, fim=3.6):
    o = sala_noite() + gato(870, 1330, 1.1, t, "feliz", look=(-4, 0))
    o += f'<path d="M-100,200 L180,200 L180,1250 L-100,1250 Z" fill="#ffe08a" opacity="{.2+.2*su((t-1.4)/.5):.2f}"/>'
    olha = su((t - .4) / .3) - su((t - 1.4) / .3)
    o += no_sofa(EU, "pensativo" if t < 2.2 else "convencido", 540, t, 1.35, R=(110, 80), look=(6 * olha - 6 * su((t - 1.5) / .3) * (t < 2.2), -3))
    o += mao_cel(700, 900, .42, t, "feed")
    return lente(t, [(0, 1.5, 620, 1000), (1.4, 1.4, 420, 1000), (fim, 1.0, 540, 1050)], o)
