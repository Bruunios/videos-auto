"""Cenas em vetor do ImaginaSó de 02/01/2027 (tarde): o mundo sem carros, do tombo da vó até o hospital. Estilo das técnicas (bg49).
Cenários NOVOS: cozinha_vo (cozinha da vó com azulejo, fogão, armário, relógio, calendário, janela), rua_sobrados (fila de sobrados com portas
que abrem, janelas, varal, vasos, bicicleta), estrada_lado (estrada de terra em 3 camadas, placa de km), hospital_noite (fachada vista de fora,
janela iluminada), corredor_hospital (recepção em perspectiva, bancos, balcão, quadro de avisos).
Cenas: n_cozinha, n_maca, n_km, n_grito, n_porta, n_carteiro_corre, n_portas, n_vizinhos, n_mapa, n_madrugada, n_dorme, n_carro, n_porta_final."""
import math, random
import bg49 as T
from bg49 import *  # noqa
from bichos import OL, P_, E_, G_, forma, esc, cla, car_p
from bg33 import _gr, R_, nuvem, solz, arvore, moita, lua, estrelas
from chars import character

ESCURO = "#2a2733"


def escuro(k, c=ESCURO):
    return f'<rect x="-400" y="-400" width="1900" height="2800" fill="{c}" opacity="{max(0, min(1, k)):.2f}"/>' if k > 0 else ""


# ------------------------------------------------------------------ objetos
def xicara(x, y, s=1., rot=0, quebra=0.):
    if quebra <= 0:
        o = forma("M-60,-50 H60 L48,40 Q0,62 -48,40 Z", "#f2f2f8", '<path d="M-60,-30 H60 V-10 H-60 Z" fill="#7fb4f5"/>', 6) + P_("M58,-30 q44,6 30,44 q-10,22 -38,16", w=12) + P_("M58,-30 q44,6 30,44 q-10,22 -38,16", w=5, c="#f2f2f8")
        o += E_(0, -50, 60, 12, "#8a5a36", 5)
        return G_(o, x, y, s, rot)
    o = ""
    for q, (dx, dy, r) in enumerate(((-70, -20, -40), (40, -40, 30), (80, 10, 70), (-20, 20, 110), (10, -60, -80))):
        k = su(quebra); o += G_(forma("M-24,-18 L20,-22 L26,14 L-18,20 Z", "#f2f2f8" if q % 2 else "#7fb4f5", "", 5), dx * (.3 + 1.6 * k), dy * (.3 + 1.2 * k) + 30 * k, 1, r * k)
    o += E_(0, 40, 90 * su(quebra), 18 * su(quebra), "#8a5a36", 0, OL, 'opacity=".7"')
    return G_(o, x, y, s)


def relogio_parede(x, y, s=1., t=0., vel=1.):
    a = t * 360 * vel * .2; b = t * 30 * vel * .2
    o = E_(0, 0, 90, 90, "#fffaf0", 9) + E_(0, 0, 74, 74, "#ffe9a0", 0) + "".join(P_(f"M{62*math.cos(q*math.pi/6):.0f},{62*math.sin(q*math.pi/6):.0f} l{-10*math.cos(q*math.pi/6):.0f},{-10*math.sin(q*math.pi/6):.0f}", w=6) for q in range(12))
    o += G_(P_("M0,6 V-58", w=8), 0, 0, 1, a) + G_(P_("M0,6 V-38", w=11, c="#e5484d"), 0, 0, 1, b) + E_(0, 0, 10, 10, OL, 0)
    return G_(o, x, y, s)


def maca(x, y, s=1., t=0., gira=0., vo="smile", ph=0.):
    """maca com rodinhas e a vó deitada (vista de lado)"""
    o = R_(-260, -70, 520, 50, "#e9e4f2", 14, 7) + R_(-250, -110, 500, 48, "#ffd9e6", 18, 6)
    o += "".join(P_(f"M{a},-20 L{a+b},60", w=10) for a, b in ((-200, -20), (200, 20)))
    for cx in (-220, 220):
        o += G_(E_(0, 0, 34, 34, "#454a63", 7) + E_(0, 0, 12, 12, "#c8c4d8", 4) + P_("M-26,0 H26 M0,-26 V26", w=4, c="#8a86a0"), cx, 76, 1, gira)
    o += P_("M-258,-50 L-340,-160", w=16) + P_("M-258,-50 L-340,-160", w=8, c="#c8c4d8")
    # a vó deitada (personagem girado)
    o += G_(T.gente("vo_nena", vo, 0, 0, .62, t, ph, L=(60, 60), R=(60, 60)), 190, -100, 1, -90)
    o += forma("M-40,-118 C30,-150 140,-140 250,-110 L250,-60 H-40 Z", "#a98af0", "".join(P_(f"M{-130+q*60},-130 l20,70", w=5, c="#8a6ad8") for q in range(7)), 7)
    return G_(o, x, y, s)


def placa_km(x, y, s=1., km="2", txt2=None):
    o = R_(-14, -10, 28, 260, "#8a5a36", 5, 6) + forma("M-110,-200 H110 V-30 H-110 Z", "#f2f2f8", '<path d="M-110,-200 H110 V-160 H-110 Z" fill="#3a9a5a"/>', 8)
    o += f'<text x="0" y="-168" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="30" fill="#fff">KM</text><text x="0" y="-56" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="100" fill="#2b2833">{km}</text>'
    return G_(o, x, y, s)


def placa_seta(x, y, s=1., linha1="HOSPITAL", linha2="38 km", k=1.):
    o = R_(-12, -20, 24, 300, "#5a5f7a", 5, 6) + forma("M-190,-150 H150 L200,-90 L150,-30 H-190 Z", "#3a8ad8", '<path d="M-190,-150 H200 V-130 H-190 Z" fill="#5aa8f0"/>', 8)
    o += f'<text x="-10" y="-100" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="40" fill="#fff">{linha1}</text><text x="-10" y="-46" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="44" fill="#ffe07a">{linha2}</text>'
    o += E_(-140, -176, 22, 22, "#fff", 5) + P_("M-140,-188 V-164 M-152,-176 H-128", w=7, c="#e5484d")
    return G_(o, x, y, s * k)


def muleta(x, y, s=1., rot=0):
    o = P_("M0,0 V-330", w=20) + P_("M0,0 V-330", w=10, c="#c8c4d8") + R_(-44, -350, 88, 26, "#5a5f7a", 12, 6) + R_(-30, -200, 60, 18, "#5a5f7a", 8, 5) + E_(0, 4, 18, 10, OL, 0)
    return G_(o, x, y, s, rot)


def chinelo(x, y, s=1., c="#3a8ad8", rot=0):
    o = forma("M-120,10 C-130,-40 -80,-60 0,-58 C90,-56 130,-30 124,6 C118,34 -110,40 -120,10 Z", "#f2f2f8", '<path d="M-130,0 Q0,20 130,-4 V40 H-130 Z" fill="' + c + '"/>', 7)
    o += P_("M-30,-50 Q0,-10 30,-50", w=16) + P_("M-30,-50 Q0,-10 30,-50", w=8, c=c)
    return G_(o, x, y, s, rot)


def gorro(x, y, s=1., rot=0, c="#7a5ad8"):
    """gorro de dormir listrado, por cima da cabeça"""
    o = forma("M-110,0 C-100,-120 60,-200 150,-150 C110,-120 60,-60 110,0 Z", c, "".join(P_(f"M{-100+q*40},-10 l60,-110", w=14, c="#fff3d8") for q in range(6)), 7) + E_(160, -150, 30, 30, "#fff3d8", 6) + R_(-124, -20, 250, 42, "#fff3d8", 20, 6)
    return G_(o, x, y, s, rot)


def zzz(x, y, t, s=1.):
    o = ""
    for q in range(3):
        k = (t * .8 + q / 3) % 1
        o += f'<g opacity="{(1-k)*.95:.2f}" transform="translate({x+40*k+30*math.sin(k*6):.0f},{y-220*k:.0f}) scale({(.5+.8*k)*s:.2f})">' + P_("M-20,-20 H20 L-20,20 H20", w=14) + P_("M-20,-20 H20 L-20,20 H20", w=7, c="#bfe9fa") + "</g>"
    return o


# ------------------------------------------------------------------ cenários novos
_CZ = None


def cozinha_vo():
    """cozinha da vó, de frente: azulejo, armário, fogão, pia, janela com vaso, relógio, calendário, prateleira"""
    global _CZ
    if _CZ is None:
        o = _gr("#ffe8c2", "#ffd7a2", -400, 1300)
        for j in range(-6, 16):                                                      # azulejo
            for i in range(-4, 14):
                if j > 4: o += R_(i * 110 + (j % 2) * 55, j * 90, 110, 90, "#f2f7fa" if (i + j) % 2 else "#d8eef6", 0, 3)
        o += R_(-400, 440, 1900, 20, "#e5484d", 0, 5)
        o += R_(80, 80, 360, 290, "#8ad0ee", 8, 9) + P_("M260,80 V370 M80,225 H440", w=8) + R_(60, 360, 400, 30, "#f2f2f8", 6, 7)   # janela
        o += nuvem(200, 150, .45) + arvore(380, 330, .55)
        o += G_(R_(-40, -70, 80, 70, "#d8703a", 6, 6) + moita(0, -70, .5, "#4aa04a", "#ff7ab0"), 150, 360) + G_(R_(-30, -50, 60, 50, "#7fb4f5", 6, 6) + moita(0, -50, .36), 360, 360)
        o += R_(540, 40, 560, 300, "#c98d54", 8, 9) + R_(560, 60, 250, 260, "#d9a06a", 6, 6) + R_(830, 60, 250, 260, "#d9a06a", 6, 6) + E_(790, 200, 10, 10, "#8a5a36", 4) + E_(850, 200, 10, 10, "#8a5a36", 4)   # armário
        o += R_(-40, 560, 380, 24, "#8a5a36", 4, 6) + "".join(G_(R_(-26, -70, 52, 70, c, 8, 5) + R_(-20, -90, 40, 24, "#f2f2f8", 6, 4), -10 + q * 70, 560) for q, c in enumerate(("#e5484d", "#ffd34a", "#78d0b4", "#a98af0", "#ff9ac0")))   # potes
        o += R_(180, 620, 200, 250, "#fffaf0", 6, 7) + R_(180, 620, 200, 56, "#e5484d", 6, 7) + f'<text x="280" y="662" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="32" fill="#fff">JAN</text>' + "".join(E_(206 + (q % 5) * 37, 700 + (q // 5) * 40, 8, 8, "#c8c4d8", 0) for q in range(20)) + E_(243, 740, 16, 16, "none", 5, "#e5484d")
        o += R_(-400, 960, 1900, 50, "#b8743f", 0, 8) + R_(-400, 1010, 1900, 380, "#d99a5a", 0, 8)    # bancada
        o += R_(560, 1020, 430, 360, "#f2f2f8", 10, 8) + R_(590, 1130, 370, 220, "#2b2833", 14, 7) + R_(610, 1150, 330, 180, "#4a4658", 10, 0) + "".join(E_(620 + q * 100, 1070, 28, 18, "#5a5f7a", 5) for q in range(4))   # fogão
        o += G_(forma("M-90,-70 H90 V30 Q0,60 -90,30 Z", "#c8c4d8", '<path d="M-90,-50 H90 V-30 H-90 Z" fill="#a8a4bc"/>', 7) + P_("M-90,-40 h-50 M90,-40 h50", w=14), 800, 950)
        o += "".join(f'<path d="M{770+q*26},{870-((q*37)%20)} q-14,-40 6,-80" stroke="#fff" stroke-width="9" fill="none" opacity=".55"/>' for q in range(3))
        o += R_(-400, 1390, 1900, 900, "#a8703a", 0, 8) + "".join(P_(f"M-400,{1440+q*80} H1500", w=5, c="#8a5a2a") for q in range(8)) + "".join(P_(f"M{-300+q*240+(j%2)*120},{1390+j*80} v80", w=5, c="#8a5a2a") for q in range(8) for j in range(9))
        o += E_(300, 1620, 220, 40, "#e5484d", 6) + E_(300, 1620, 160, 26, "#ff8a8a", 0)   # tapete
        o += G_(R_(-60, -160, 120, 160, "#8a5a36", 8, 7) + R_(-70, -180, 140, 30, "#a8703a", 6, 6), 980, 1400)   # banquinho
        _CZ = o
    return _CZ


def sobrado(x, y, c, porta=0., janela=0., seed=0, dentro=""):
    """sobrado de 2 andares (pés em y). porta 0..1 abre; janela 0..1 abre a de cima"""
    r = random.Random(seed); w = 300
    o = R_(x, y - 760, w, 760, c, 6, 8) + f'<rect x="{x+w*.72}" y="{y-760}" width="{w*.28}" height="760" fill="{esc(c,.1)}"/>' + forma(f"M{x-30},{y-750} L{x+w/2},{y-900} L{x+w+30},{y-750} Z", esc(c, .35), "".join(P_(f"M{x-40+q*44},{y-760} l20,-40", w=4, c=esc(c, .5)) for q in range(9)), 8)
    o += "".join(P_(f"M{x+20},{y-700+q*60} h{w-40}", w=3, c=esc(c, .12)) for q in range(12))
    # janela de cima (com quem espia)
    jx, jy = x + 60, y - 660
    o += R_(jx, jy, 180, 170, "#2b2440" if janela > .05 else "#bfe9fa", 6, 7)
    if janela > .05: o += dentro
    for sd in (0, 1):
        ang = 80 * su(janela) * (1 if sd else -1)
        o += G_(R_(0 if sd else -90, 0, 90, 170, "#fff3d8", 4, 6) + P_(f"M{45 if sd else -45},0 V170", w=4), jx + (180 if sd else 0), jy, 1) if janela <= .05 else G_(R_(0, 0, 90 * (1 - su(janela) * .7), 170, "#fff3d8", 4, 6), jx + (180 if sd else 0), jy, 1, 0, not sd)
    o += R_(jx - 14, jy + 166, 208, 24, "#a8663a", 5, 6) + "".join(E_(jx + 10 + q * 40, jy + 160, 20, 16, r.choice(("#e5484d", "#ffd34a", "#ff9ac0", "#fff")), 4) for q in range(5))
    # porta
    px, py = x + 90, y - 330
    o += R_(px - 16, py - 20, 152, 350, esc(c, .3), 6, 7) + R_(px, py, 120, 330, "#fff3b0" if porta > .02 else "#3a2a5a", 4, 6)
    if porta > .02: o += f'<path d="M{px},{py+330} L{px+120},{py+330} L{px+260},{y+120} L{px-140},{y+120} Z" fill="#fff3b0" opacity="{.45*su(porta):.2f}"/>'
    pw = 120 * (1 - .82 * su(porta))
    o += R_(px, py, pw, 330, r.choice(("#e5484d", "#3a8ad8", "#ffb43a", "#3a9a5a", "#8a5ad8")), 4, 7) + (E_(px + pw - 18, py + 175, 9, 9, "#ffe07a", 4) if pw > 40 else "")
    o += R_(px + 10, y - 20, 100, 20, "#8a86a0", 3, 5)
    return o


def rua_sobrados(t, portas=(), janelas=(), dentro=None, noite=0.):
    """fila de 5 sobrados, calçada e rua sem carro (pés em y≈1440). portas/janelas: listas de 0..1"""
    cores = ("#ff9a86", "#7fb4f5", "#f7cb6a", "#a98af0", "#78d0b4", "#f2a0c0")
    o = _gr("#55b6f4", "#e6f7ff", -300, 800) + nuvem(200 - 10 * t, 100, 1.1) + nuvem(900 - 14 * t, 220, .8)
    o += T._predios(9, 700, 260, 480, [cla(c, .4) for c in cores], -600, 2400)
    for i in range(6):
        x = -480 + i * 340
        o += sobrado(x, 1440, cores[i], portas[i] if i < len(portas) else 0., janelas[i] if i < len(janelas) else 0., i, (dentro[i] if dentro and i < len(dentro) else ""))
    o += P_("M-500,700 Q60,760 700,690 T1900,720", w=4) + "".join(G_(R_(-18, 0, 36, 46, c, 4, 4), x, 720 + 10 * math.sin(x / 80)) for x, c in ((60, "#e5484d"), (140, "#ffd34a"), (220, "#fff"), (880, "#7fb4f5"), (960, "#ff9ac0")))   # varal
    o += R_(-600, 1440, 2600, 110, "#e6dccb", 0, 7) + "".join(P_(f"M{x},1444 l-24,104", w=5, c="#c8b898") for x in range(-600, 2000, 160))
    o += R_(-600, 1550, 2600, 700, "#8b8798", 0, 7) + "".join(f'<circle cx="{(k*197)%2400-600}" cy="{1580+(k*131)%600}" r="{5+k%4}" fill="#a39fb8"/>' for k in range(70))
    o += G_(moita(0, 0, .9, "#4aa04a", "#ffd34a"), -160, 1440) + G_(moita(0, 0, .8), 1220, 1440) + arvore(530, 1450, 1.2) + T.poste(1560, 1460, 1.1, noite > .5)
    o += G_(R_(-90, -50, 180, 40, "#e5484d", 10, 6) + "".join(G_(E_(0, 0, 50, 50, "none", 9) + P_("M-30,0 H30", w=5), a, 0) for a in (-110, 110)), 1620, 1390, .8)   # bicicleta encostada
    if noite > 0: o += f'<rect x="-600" y="-400" width="2600" height="2800" fill="#1a2350" opacity="{.55*noite:.2f}"/>'
    return o


def estrada_lado(t, v=0., tarde=0.):
    """estrada de terra em 3 camadas (fundo, meio, chão), correndo para a esquerda com velocidade v"""
    o = _gr(("#ff9a6a" if tarde else "#55b6f4"), ("#ffe2a0" if tarde else "#e6f7ff"), -200, 1100) + solz(820, 360, 90, "#ffd070" if tarde else "#ffe07a")
    d1, d2, d3 = (v * .15 * t) % 1400, (v * .45 * t) % 1400, (v * t) % 700
    fundo = "".join(forma(f"M{x-400},1060 C{x-200},{820-h} {x+200},{820-h} {x+400},1060 Z", c, "", 7) for x, h, c in ((100, 60, "#8ab8d8"), (600, 140, "#7aa8cc"), (1100, 40, "#8ab8d8")))
    o += f'<g transform="translate({-d1:.0f},0)">{fundo}</g><g transform="translate({1400-d1:.0f},0)">{fundo}</g>'
    mid = '<path d="M-100,1040 H1400 V1320 H-100 Z" fill="#7cc458"/>' + "".join(arvore(x, 1120, .95 + .2 * (i % 2), ("#4aa852", "#3f9a48", "#5cb45a")[i % 3]) for i, x in enumerate((40, 360, 720, 1080)))
    mid += "".join(R_(x, 1180, 14, 110, "#8a5a36", 3, 5) for x in range(0, 1400, 100)) + P_("M-100,1200 H1400 M-100,1240 H1400", w=5, c="#8a5a36")
    o += f'<g transform="translate({-d2:.0f},0)">{mid}</g><g transform="translate({1400-d2:.0f},0)">{mid}</g>'
    o += '<path d="M-100,1300 H1400 V2200 H-100 Z" fill="#d8b07a" stroke="#1a1226" stroke-width="7"/><path d="M-100,1300 H1400 V1350 H-100 Z" fill="#c89a62"/>'
    o += "".join(E_(x - d3, 1400 + (x * 7) % 200, 16 + x % 9, 8, "#b8905a", 0) for x in range(0, 2100, 90))
    o += "".join(G_(moita(0, 0, .6), x - d3, 1310) for x in range(150, 2100, 700))
    if tarde: o += f'<rect x="-200" y="-200" width="1500" height="2500" fill="#ff7a3a" opacity=".12"/>'
    return o


_HN = None


def hospital_noite(t, lua_k=1.):
    global _HN
    if _HN is None:
        o = "<g/>"
        o = R_(80, 360, 920, 1100, "#e6e2f2", 8, 9) + R_(80, 360, 920, 70, "#c8c4d8", 8, 8) + forma("M430,200 H650 V360 H430 Z", "#f2f2f8", "", 8)
        o += R_(500, 240, 80, 24, "#e5484d", 4, 0) + R_(528, 212, 24, 80, "#e5484d", 4, 0)
        for j in range(4):
            for i in range(4):
                X, Y = 140 + i * 215, 470 + j * 200
                if (i, j) == (1, 2): continue
                o += R_(X, Y, 150, 130, "#ffe9a0" if (i * 3 + j) % 4 == 0 else "#3a4a7a", 6, 6) + P_(f"M{X+75},{Y} V{Y+130}", w=4)
        o += R_(380, 1240, 320, 220, "#8ad0ee", 6, 8) + P_("M540,1240 V1460", w=6) + R_(340, 1200, 400, 50, "#3a8ad8", 8, 7)
        o += R_(-300, 1460, 1700, 700, "#5a5f7a", 0, 7) + "".join(R_(x, 1700, 160, 26, "#8b8798", 4, 0) for x in range(-200, 1300, 300))
        _HN = o
    o = _gr("#0f1640", "#3a2a6a", -300, 1500) + estrelas(1, 1) if False else _gr("#0f1640", "#3a2a6a", -300, 1500)
    r = random.Random(7)
    o += "".join(f'<circle cx="{r.randint(-100,1180)}" cy="{r.randint(-100,600)}" r="{r.choice((3,4,5))}" fill="#fff" opacity="{.5+.5*math.sin(t*3+q):.2f}"/>' for q in range(40))
    return o + _HN


def quarto_janela(t, acorda=0.):
    """o quarto do hospital visto pela janela (de fora para dentro)"""
    o = R_(0, 0, 150, 130, "#ffe9a0", 0, 0) + R_(0, 90, 150, 40, "#ffd070", 0, 0)
    o += R_(10, 70, 130, 40, "#fff", 8, 3) + R_(10, 60, 40, 24, "#fff", 8, 3)
    return o


_CH = None


def corredor_hospital():
    """recepção/corredor do hospital em perspectiva (ponto de fuga no centro), chão quadriculado e bancos"""
    global _CH
    if _CH is None:
        vx, vy = 540, 820
        o = f'<rect x="-300" y="-300" width="1700" height="2600" fill="#d8ecf2"/>'
        o += f'<path d="M-300,-300 L{vx-160},{vy-180} H{vx+160} L1400,-300 Z" fill="#f2f8fa" stroke="{OL}" stroke-width="7"/>'
        o += "".join(f'<path d="M{vx-160+q*80},{vy-180} L{-300+q*425},-300" stroke="#c8dce4" stroke-width="5"/>' for q in range(5))
        o += "".join(R_(vx - 40 + 0, vy - 240 + 0, 0, 0, "#fff", 0, 0) for _ in range(1))
        for k, lz in enumerate((.25, .5, .75)):
            y = -300 + (vy - 180 + 300) * lz; w = 240 * (1 - lz) + 60
            o += R_(vx - w / 2, y - 8, w, 16, "#ffffe8", 8, 4) + f'<path d="M{vx-w/2},{y} L{vx-w},{y+140} H{vx+w} L{vx+w/2},{y} Z" fill="#ffffe0" opacity=".25"/>'
        o += f'<path d="M-300,2200 L{vx-160},{vy+180} H{vx+160} L1400,2200 Z" fill="#b8d8c8" stroke="{OL}" stroke-width="7"/>'
        for q in range(-8, 9):
            o += f'<path d="M{vx+q*40},{vy+180} L{540+q*260},2200" stroke="#9ac4b0" stroke-width="5"/>'
        for q in range(1, 9):
            f = (q / 9) ** 1.8; y = vy + 180 + (2200 - vy - 180) * f; hw = 160 + (1700 - 160) * f
            o += f'<path d="M{vx-hw},{y:.0f} H{vx+hw}" stroke="#9ac4b0" stroke-width="5"/>'
        for sd in (-1, 1):
            o += f'<path d="M{vx+sd*160},{vy-180} L{540+sd*1400},-300 V2200 L{vx+sd*160},{vy+180} Z" fill="#a8d0e0" stroke="{OL}" stroke-width="7"/>'
            for q, lz in enumerate((.18, .45)):
                X = lambda d: vx + sd * (160 + 1240 * d); Y0 = lambda d: vy - 180 - 480 * d; Y1 = lambda d: vy + 180 + 1380 * d
                a, b = lz, lz + .14
                o += f'<path d="M{X(a):.0f},{Y0(a)+ (Y1(a)-Y0(a))*.2:.0f} L{X(b):.0f},{Y0(b)+(Y1(b)-Y0(b))*.2:.0f} L{X(b):.0f},{Y0(b)+(Y1(b)-Y0(b))*.75:.0f} L{X(a):.0f},{Y0(a)+(Y1(a)-Y0(a))*.75:.0f} Z" fill="{("#e5c48a","#f2f2f8")[q]}" stroke="{OL}" stroke-width="6"/>'
        o += R_(vx - 150, vy - 170, 300, 340, "#8ad0ee", 6, 7) + P_(f"M{vx},{vy-170} V{vy+170}", w=5) + R_(vx - 110, vy - 240, 220, 50, "#e5484d", 8, 6)
        o += f'<text x="{vx}" y="{vy-203}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="30" fill="#fff">RECEPÇÃO</text>'
        o += R_(700, 760, 300, 160, "#f2f2f8", 6, 7) + "".join(R_(720 + q * 70, 780 + (q % 2) * 40, 50, 60, ("#ffd34a", "#7fb4f5", "#ff9ac0", "#78d0b4")[q], 2, 4) for q in range(4))   # quadro de avisos
        o += G_(R_(-160, -60, 320, 120, "#3a8ad8", 10, 8) + R_(-170, -80, 340, 30, "#5aa8f0", 8, 6), 290, 1130, .9)   # balcão
        o += G_(R_(-24, -120, 48, 120, "#8a5a36", 6, 6) + moita(0, -120, .8, "#4aa04a"), 900, 1250)
        _CH = o
    return _CH


# ================================================================== CENAS
def n_cozinha(t, fim=3.3):
    """detalhe enorme: a xícara cai e quebra; a câmera abre e mostra a vó no chão e o Nico chegando"""
    o = cozinha_vo() + relogio_parede(900, 560, .9, t)
    cai = su((t - .15) / .35)
    o += xicara(420 + 60 * cai, 960 + 560 * cai, 1.2, 160 * cai, (t - .5) / .4 if t > .5 else 0)
    vo = G_(T.gente("vo_nena", "surprised" if t < .9 else "tonto", 0, 0, 1.25, t, 1, L=(12 + 110 * (1 - cai), 80), R=(80, 40)), 0, 0, 1, -62 * su((t - .1) / .45))
    o += G_(vo, 300, 1560)
    nx = entre(t, [(0.9, 1400), (1.6, 800)])[0]
    o += (T.anda(t, "nico", nx, 1580, 1.35, "apavorado", 13, amp=30) if t < 1.6 else T.gente("nico", "apavorado" if t < 2.4 else "determined", 800, 1580, 1.35, t, 0, R=(12 + 120 * su((t - 1.7) / .25), 50), L=(12 + 60 * su((t - 2.3) / .3), 80), flip=True))
    return lente(t, [(0, 3.2, 470, 1180), (.55, 2.6, 480, 1360), (1.1, 1.0, 560, 1060), (fim, 1.08, 560, 1080)], o)


def _lado_maca(t, quem, v, expr, tarde=1):
    o = estrada_lado(t, v, tarde)
    a, c = math.sin(t * 14), math.cos(t * 14); s = 1.25; x = 700 + 14 * math.sin(t * 2)
    o += maca(x - 420, 1440, .95, t, -t * v * .9, "smile" if quem == "theo" else "tonto")
    o += P_(f"M{x-130},{1200} L{x-220},{1300}", w=14)
    o += character(quem, expr, x - 150 * s, 1560 - (445 + 18 * abs(c)) * s, s, pose=T._pose(L=(60 + 30 * a, 80), R=(60 - 30 * a, 80), legs=(38 * a - 6, -38 * a - 6), knees=(max(0, 60 * c), max(0, -60 * c)), tilt=14), flip=True)
    for q in range(5):
        k = (t * 2.1 + q / 5) % 1; o += f'<circle cx="{x-80-300*k:.0f}" cy="{1560-50*k:.0f}" r="{10+24*k:.0f}" fill="#f2e2c0" opacity="{.75*(1-k):.2f}"/>'
    return o


def n_maca(t, fim=3.2):
    """acompanhar de lado: o Nico puxa a maca, a estrada corre em 3 camadas"""
    o = _lado_maca(t, "nico", 360, "determined" if t < 2.2 else "cansado" if False else "determined")
    return lente(t, [(0, 1.7, 420, 1300), (.8, 1.0, 540, 1080), (fim, 1.08, 560, 1120)], o)


def n_km(t, fim=4.3):
    """detalhe: as pernas tremem; a câmera abre e revela a placa: 38 km"""
    o = estrada_lado(t, 0, 1) + placa_km(160, 1330, 1.1, "2")
    o += maca(300, 1440, .95, t, 0, "tonto")
    tr = 9 * math.sin(t * 40) * (t > .3)
    o += character("nico", "tired" if t < 2.2 else "suplicante", 760 - 150 * 1.3, 1560 - 445 * 1.3 + abs(tr), 1.3, pose=T._pose(L=(70, 90), R=(70, 90), legs=(tr, -tr), knees=(30 + tr, 30 - tr), tilt=10), flip=True, blink=1.4 < t < 1.5)
    for q in range(3):
        k = (t * 1.4 + q / 3) % 1
        o += f'<path d="M{640+q*60},{820+200*k:.0f} q-10,20 0,34 q10,-14 0,-34 Z" fill="#8ad0ee" stroke="{OL}" stroke-width="4" opacity="{1-k:.2f}"/>'
    ap = su((t - 2.0) / .5)
    o += placa_seta(980, 1340, 1.0, "HOSPITAL", "38 km", .2 + .8 * ap) if ap > 0 else ""
    return lente(t, [(0, 2.6, 740, 1400), (1.0, 2.3, 760, 1350), (1.8, 1.4, 700, 1100), (2.8, 1.0, 620, 1020), (fim, 1.05, 700, 1060)], o)


def n_grito(t, fim=2.3):
    """rosto gritando -> a câmera abre: a rua inteira em silêncio, as portas fechadas"""
    o = rua_sobrados(t, janelas=[0] * 6)
    bo = su((t - .1) / .2)
    o += maca(260, 1550, .9, t, 0, "tonto")
    o += T.gente("nico", "gritando" if t < 1.5 else "suplicante", 640, 1580, 1.3, t, 0, fala=1 if t < 1.3 else 0, L=(40 + 100 * bo, 80), R=(40 + 100 * bo, 80))
    for q in range(4):
        k = (t * 1.6 + q / 4) % 1
        if t < 1.4: o += f'<path d="M{640-120-300*k:.0f},{880-60*k} q{-40*k:.0f},{90+80*k:.0f} 0,{180+160*k:.0f} M{640+120+300*k:.0f},{880-60*k} q{40*k:.0f},{90+80*k:.0f} 0,{180+160*k:.0f}" stroke="#fff" stroke-width="12" fill="none" opacity="{1-k:.2f}"/>'
    for q in range(5):                                                                # os pássaros voam do fio
        k = su((t - .3 - q * .05) / .8)
        o += T.passaro(80 + q * 200 + 300 * k, 690 - 500 * k, .4, t, 1 if k > 0 else 0)
    return lente(t, [(0, 2.7, 640, 1010), (.35, 2.4, 640, 1000), (1.1, 1.0, 540, 960), (fim, .96, 540, 980)], o)


def n_porta(t, fim=2.0):
    """uma porta abre, a luz cai na calçada e quem sai é o carteiro"""
    ab = su((t - .2) / .4)
    o = rua_sobrados(t, portas=[0, 0, ab, 0, 0, 0])
    x = 280 + 40 * su((t - .7) / .5)
    o += T.gente("theo", "surprised" if t < 1.2 else "determined", x, 1470, 1.0, t, 1, R=(12 + 100 * su((t - 1.2) / .3), 60), L=(30, 40)) if t > .45 else ""
    o += G_(forma("M10,40 H170 V150 Q90,176 10,150 Z", "#f2b03a", '<path d="M0,40 H180 L90,110 Z" fill="#d8902a"/>', 7), x + 40, 1120, .6) if t > .45 else ""
    o += T.gente("nico", "suplicante" if t < 1.0 else "surprised", 820, 1590, 1.2, t, 0, flip=True, R=(12 + 110 * su((t - 1.3) / .25), 40))
    return lente(t, [(0, 2.3, 280, 1250), (.9, 1.9, 300, 1240), (1.45, 1.15, 520, 1180), (fim, 1.15, 540, 1180)], o)


def n_carteiro_corre(t, fim=1.9):
    """o carteiro pega a maca e dispara (acompanhar de lado, mais rápido)"""
    o = _lado_maca(t, "theo", 900, "convencido", 1)
    o += T.anda(t, "nico", 170 - 60 * t, 1600, 1.0, "surprised", 14, amp=30)
    for q in range(4): o += P_(f"M{300-q*50},{980+q*120} h{-100-30*((q+int(t*12))%3)}", w=10, c="#ffffff")
    return lente(t, [(0, 1.2, 560, 1120), (fim, 1.05, 600, 1080)], o)


VIZ = [("dona_cida", "surprised"), ("jorge", "determined"), ("seu_tonho", "aliviado"), ("malu", "happy"), ("marcao", "determined"), ("yumi", "encantado")]


def n_portas(t, fim=3.6):
    """outra porta, e outra: a câmera passa pela rua e as portas abrem uma a uma; no fim a rua inteira"""
    ps = [su((t - .15 - i * .42) / .3) for i in range(6)]
    js = [su((t - .4 - i * .42) / .3) for i in range(6)]
    dentro = [T.gente(k, "surprised", -480 + i * 340 + 150, 1440 - 660 + 240, .45, t, i) for i, (k, e) in enumerate(VIZ)]
    o = rua_sobrados(t, portas=ps, janelas=js, dentro=dentro)
    for i, (k, e) in enumerate(VIZ):
        sai = su((t - .45 - i * .42) / .4)
        if sai > 0:
            x0 = -480 + i * 340 + 150; x = x0 + (540 - x0) * .35 * su((t - 2.7) / .8)
            o += (T.anda(t, k, x, 1440 + 120 * sai, .95, e, 10, i) if sai < 1 else T.gente(k, e, x, 1560, .95 + .0, t, i, R=(12 + 100 * su((t - 2.9) / .3), 60)))
    cx = entre(t, [(0, -200), (2.5, 1500)])[0]
    return lente(t, [(0, 1.45, -200, 1100), (2.5, 1.45, 1500, 1100), (fim, .62, 540, 1000)] if False else [(0, 1.45, -200, 1100), (1.4, 1.45, 640, 1100), (2.5, 1.45, 1400, 1100), (fim, .62, 560, 960)], o)


def n_vizinhos(t, fim=3.4):
    """pijama, chinelo, muleta: a câmera passa de um vizinho ao outro"""
    o = rua_sobrados(t * .2, portas=[1] * 6, janelas=[1] * 6)
    o += f'<rect x="-600" y="-400" width="2600" height="2800" fill="#1a2350" opacity=".12"/>'
    # 1: de pijama (gorro) ; 2: de chinelo ; 3: de muleta
    o += T.gente("seu_ze", "surprised" if t < .5 else "determined", 200, 1600, 1.25, t, 1, R=(12 + 90 * su((t - .2) / .3), 40))
    o += gorro(200 + 10, 1600 - 445 * 1.25 + 10, 1.0, -10, "#7a5ad8")
    o += "".join(f'<path d="M{110+q*40},{1100} V{1560}" stroke="#fff" stroke-width="10" opacity=".55"/>' for q in range(5))
    o += T.gente("malu", "happy", 720, 1600, 1.25, t, 2, L=(12, -4), R=(12 + 100 * su((t - 1.3) / .3), 60))
    o += chinelo(660, 1610, .6, "#3a8ad8", -6) + chinelo(790, 1610, .6, "#3a8ad8", 6)
    mx = 1240; o += T.gente("vovo_lu", "orgulhoso" if t > 2.6 else "determined", mx, 1600, 1.25, t, 3, R=(80, 80), L=(12, -4))
    o += muleta(mx + 150, 1610, 1.15, -6)
    return lente(t, [(0, 1.7, 200, 1100), (.9, 2.4, 720, 1520), (1.5, 2.4, 725, 1520), (2.0, 1.7, 740, 1200), (2.6, 1.5, 1240, 1180), (fim, 1.2, 1100, 1120)], o)


def n_mapa(t, fim=2.9):
    """vista de cima: a maca passa de mão em mão até o hospital, e o caminho vai sendo riscado"""
    pts = [(342, 1522), (342, 862), (702, 862), (702, 102), (1062, 102), (1062, -660)]
    seg = [math.dist(a, b) for a, b in zip(pts, pts[1:])]; tot = sum(seg)
    d = su((t - .1) / (fim - .3)) * tot; dd0 = d
    for a, b, l in zip(pts, pts[1:], seg):
        if d <= l or (a, b) == (pts[-2], pts[-1]):
            k = min(1, d / l); x, y = a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k; break
        d -= l
    path = "M" + " L".join(f"{a},{b}" for a, b in pts)
    o = T._cidade() + T._formigas(t, 60, 6)
    o += f'<path d="{path}" stroke="{OL}" stroke-width="30" fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="{dd0:.0f} 9999"/><path d="{path}" stroke="#ffd34a" stroke-width="18" fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="{dd0:.0f} 9999"/>'
    r = random.Random(3)                                                              # vizinhos parados ao longo do caminho, cada um espera a vez
    acc = 0
    for (a, b), l in zip(zip(pts, pts[1:]), seg):
        for q in range(1, 4):
            f = q / 4; px, py = a[0] + (b[0] - a[0]) * f + 40, a[1] + (b[1] - a[1]) * f + 40
            o += T._deci(px, py, r.choice(T.CASAS), r.choice(("#6a4232", "#f0ecf4", "#b8562e")), 0, 0, 0)
        acc += l
    o += G_(R_(-60, -40, 120, 80, "#fffaf0", 10, 6) + R_(-50, -30, 100, 30, "#a98af0", 8, 4), x, y, .9, 0) + T._deci(x, y + 60, "#3a8ad8", "#6a4232", -90, t, 0) + T._deci(x, y - 60, "#e5484d", "#f0ecf4", -90, t, 1)
    o += G_(R_(-130, -110, 260, 200, "#f2f2f8", 10, 8) + R_(-26, -90, 52, 150, "#e5484d", 4, 0) + R_(-80, -40, 160, 52, "#e5484d", 4, 0), 1062, -760, 1.2)
    o += f'<rect x="-900" y="-1200" width="3000" height="4000" fill="#1a2350" opacity="{.5*su((t-1.2)/1.6):.2f}"/>'
    return lente(t, [(0, 2.0, 342, 1400), (.9, 1.4, 520, 900), (1.9, 1.2, 800, 200), (fim, 1.3, 1040, -520)], o)


def n_madrugada(t, fim=2.6):
    """a lua sobe atrás do hospital; a câmera entra pela janela acesa e a vó sorri na cama"""
    o = hospital_noite(t)
    o += lua(860, 200 - 60 * su(t / 1.5), 70) if "lua" in globals() else ""
    # janela acesa (de fora para dentro)
    X, Y = 355, 870
    o += R_(X, Y, 150, 130, "#ffe9a0", 6, 6)
    den = R_(0, 0, 150, 130, "#fff2c0", 0, 0) + R_(0, 100, 150, 30, "#e6c890", 0, 0) + R_(14, 74, 120, 34, "#fff", 8, 3) + R_(14, 64, 44, 24, "#fff", 8, 3)
    den += f'<svg x="0" y="0" width="150" height="130" viewBox="0 0 150 130">' + G_(T.gente("vo_nena", "dormindo" if t < 1.4 else "smile", 0, 0, .14, t, 1), 40, 118, 1, -80) + T.gente("nico", "aliviado" if t > 1.5 else "tired", 112, 124, .12, t, 0, R=(12 + 100 * su((t - 1.5) / .3), 60)) + "</svg>"
    o += f'<g transform="translate({X},{Y})">{den}</g>' + P_(f"M{X+75},{Y} V{Y+130}", w=3) + R_(X, Y, 150, 130, "none", 6, 6)
    return lente(t, [(0, 1.0, 540, 900), (.8, 1.1, 480, 920), (1.8, 5.5, 430, 935), (fim, 6.1, 430, 935)], o)


def n_dorme(t, fim=2.2):
    """corredor do hospital em perspectiva: o carteiro dorme no banco, de tênis tirado"""
    o = corredor_hospital()
    o += G_(T.banco(0, 0), 540, 1500, 3.2)
    o += G_(T.gente("theo", "dormindo", 0, 0, 1.15, t * .4, 1, L=(70, 60), R=(70, 60)), 470, 1480, 1, -12 + 2 * math.sin(t * 2))
    o += T.tenis(760, 1580, .8, "#e5484d", 1, 8) + T.tenis(900, 1590, .8, "#e5484d", 1, -14)
    o += G_(forma("M10,40 H170 V150 Q90,176 10,150 Z", "#f2b03a", '<path d="M0,40 H180 L90,110 Z" fill="#d8902a"/>', 7), 160, 1420, .7)
    o += zzz(560, 860, t, 1.1)
    return lente(t, [(0, .95, 540, 900), (fim, 1.3, 520, 1180)], o)


def n_carro(t, fim=3.7):
    """no seu mundo: a maca vira carro (pop) e o carro corre; o relógio dá meia volta. Mas as portas da rua ficam fechadas"""
    o = rua_sobrados(t * .2, portas=[0] * 6, janelas=[0] * 6)
    vira = su((t - .35) / .3)
    if vira < .5: o += maca(540, 1560, 1.0 * (1 - vira * 1.6), t, 0, "smile")
    else:
        x = 540 + 1400 * su((t - 1.1) / 1.2) ** 2
        o += G_(car_p(0, 0, 1, "#e5484d", "hatch", giro=t * 600), x, 1560, 1.3 * min(1, (vira - .5) * 2 + .3))
        for q in range(3):
            k = (t * 2 + q / 3) % 1
            if t > 1.1: o += f'<circle cx="{x-300-180*k:.0f}" cy="{1560-20*k:.0f}" r="{16+30*k:.0f}" fill="#cfcad8" opacity="{.7*(1-k):.2f}"/>'
    for q in range(10):
        k = su((t - .5) / .25)
        if 0 < k < 1: a = q * .63; o += f'<circle cx="{540+180*k*math.cos(a):.0f}" cy="{1440+140*k*math.sin(a):.0f}" r="{16*(1-k):.1f}" fill="#ffd34a" stroke="{OL}" stroke-width="3"/>'
    o += relogio_parede(900, 300, .9, t * 6 if t > 1.2 else 0, 1.5)
    # dentro das janelas fechadas, a luz azul da TV
    o += "".join(f'<rect x="{-480+i*340+60}" y="{1440-660}" width="180" height="170" fill="#6ab0ff" opacity="{.25+.15*math.sin(t*9+i):.2f}"/>' for i in range(6))
    return lente(t, [(0, 1.3, 540, 1300), (1.0, 1.0, 540, 1100), (2.2, .9, 560, 1000), (fim, 1.15, 540, 900)], o)


def n_porta_final(t, fim=1.7):
    """a câmera vai até uma porta fechada, encosta na fechadura e a tela escurece (emenda com o começo)"""
    o = rua_sobrados(0, portas=[0] * 6, janelas=[0] * 6)
    o += "".join(f'<rect x="{-480+i*340+60}" y="{1440-660}" width="180" height="170" fill="#6ab0ff" opacity=".3"/>' for i in range(6))
    o = lente(t, [(0, 1.2, 540, 1150), (fim * .55, 2.4, 330, 1270), (fim, 7.5, 390, 1270)], o)
    return o + escuro((t - fim + .45) / .4)
