"""Cenários e objetos novos (28/12, manhã) — desenhos ORIGINAIS, em camadas (Cen).
Filme em Minutos (Harry Potter e a Pedra Filosofal — versão NOSSA, nada do design oficial): quartinho embaixo da
escada, salão mágico de velas flutuantes, campo de voo com torres, sala da planta, xadrez gigante, sala do espelho.
Objetos: varinha, vassoura, pedra brilhante, carta com selo nosso, cão de três cabeças, rosto na nuca, peça de xadrez.
Studio Anime Flash (Slime — versão NOSSA): gosma verde-limão com olhinhos, dragão esmeralda preso, goblin, lobo,
vila dos goblins, cidade dos monstros, campo do exército. ImaginaSó (café): padaria, xícara, saca de café."""
import math, random
import bg37 as _b37
globals().update({k: v for k, v in vars(_b37).items() if not k.startswith('__')})
from bichos import OL, P_, E_, G_, forma, esc, cla

W, H = 1080, 1920


# ======================= objetos: Harry (versão nossa) =======================
def varinha(x, y, s=1.0, rot=-30, brilho=True):
    o = P_("M0,0 L0,-260", w=22) + P_("M0,0 L0,-260", w=14, c="#8a5a36") + R_(-12, -40, 24, 50, "#5a3a22", 8, 5)
    if brilho:
        o += "".join(f'<circle cx="0" cy="-270" r="{r}" fill="#fff6b8" opacity="{a}"/>' for r, a in ((60, .18), (36, .35), (16, .95)))
        o += "".join(P_(f"M{dx},{-270+dy} l{dx//3},{dy//3}", w=6, c="#ffe07a") for dx, dy in ((40, 0), (-40, 0), (0, 40), (0, -40), (28, 28), (-28, -28)))
    return G_(o, x, y, s, rot)


def vassoura(x, y, s=1.0, rot=-10):
    o = P_("M-260,0 L180,0", w=26) + P_("M-260,0 L180,0", w=16, c="#a8743a")
    o += forma("M170,-30 C260,-70 330,-60 380,-80 L380,80 C330,60 260,70 170,30 Z", "#e2c27a",
               "".join(f'<path d="M190,{k} L370,{k*2.2}" stroke="#a8843a" stroke-width="4"/>' for k in (-20, -8, 4, 16)), 7)
    o += R_(150, -34, 34, 68, "#5a3a22", 6, 5)
    return G_(o, x, y, s, rot)


def pedra_brilho(x, y, s=1.0):
    o = "".join(f'<circle cx="0" cy="0" r="{r}" fill="#ff5a5a" opacity="{a}"/>' for r, a in ((170, .12), (120, .2), (90, .3)))
    o += forma("M0,-90 L70,-30 L50,70 L-50,70 L-70,-30 Z", "#e5383b", '<path d="M0,-90 L0,70 M-70,-30 L50,70 M70,-30 L-50,70" stroke="#ff9a9a" stroke-width="5" fill="none"/>', 8)
    o += '<path d="M-30,-50 L-10,-70" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".8"/>'
    return G_(o, x, y, s)


def carta(x, y, s=1.0, rot=-8):
    o = R_(-190, -120, 380, 240, "#f4e8c8", 12, 8) + P_("M-190,-120 L0,30 L190,-120", w=7)
    o += E_(0, 30, 44, 44, "#3a8a6a", 6) + '<path d="M-16,30 L0,10 L16,30 L0,50 Z" fill="#f2c94c"/>'
    o += "".join(P_(f"M-150,{60+k*22} H{-40-k*20}", w=5, c="#8a7a5a") for k in range(2))
    return G_(o, x, y, s, rot)


def cao_tres(x, y, s=1.0, bravo=True):
    """cão gigante de três cabeças NOSSO: pelo cinza-azulado, coleira dourada"""
    c = "#7a8aa8"
    o = E_(0, 120, 300, 170, c, 8) + "".join(R_(dx, 200, 70, 170, c, 30, 8) for dx in (-240, -110, 50, 180))
    for k, (hx, hy, rot) in enumerate(((-230, -90, -18), (0, -150, 0), (230, -90, 18))):
        h = E_(0, 0, 120, 110, c, 8) + forma("M-110,-40 L-150,-150 L-50,-90 Z", esc(c, .2), "", 7) + forma("M110,-40 L150,-150 L50,-90 Z", esc(c, .2), "", 7)
        h += E_(0, 50, 80, 50, cla(c, .25), 7) + E_(0, 18, 26, 18, OL, 0)
        ey = -20
        h += E_(-44, ey, 18, 18 if not bravo else 12, "#fff", 5) + E_(44, ey, 18, 18 if not bravo else 12, "#fff", 5) + E_(-42, ey, 8, 8, OL, 0) + E_(42, ey, 8, 8, OL, 0)
        if bravo:
            h += P_("M-70,-50 L-20,-34 M70,-50 L20,-34", w=9) + P_("M-60,70 Q0,110 60,70", f="#7a1a2a", w=7)
            h += "".join(f'<path d="M{dx},74 l10,22 l10,-22 Z" fill="#fff" stroke="{OL}" stroke-width="3"/>' for dx in (-44, -10, 24))
        h += P_("M-90,100 Q0,140 90,100", w=16, c="#f2c94c")
        o += G_(h, hx, hy, 1, rot)
    return G_(o, x, y, s)


def rosto_nuca(x, y, s=1.0):
    """o rosto escondido na nuca — NOSSO: pálido lilás, olhos fendidos vermelhos, sem nariz"""
    o = "".join(f'<circle cx="0" cy="0" r="{r}" fill="#b07aff" opacity="{a}"/>' for r, a in ((200, .12), (150, .2)))
    o += E_(0, 0, 120, 140, "#d8d0e8", 8) + E_(0, 40, 90, 80, "#c8c0dc", 0)
    o += forma("M-70,-30 L-20,-10 L-70,0 Z", "#e5383b", "", 5) + forma("M70,-30 L20,-10 L70,0 Z", "#e5383b", "", 5)
    o += P_("M-8,20 L-4,40 M8,20 L4,40", w=5) + P_("M-50,80 Q0,60 50,80", w=8)
    return G_(o, x, y, s)


def peca_xadrez(x, y, s=1.0, c="#f4f0e4", tipo="peao"):
    if tipo == "cavalo":
        o = forma("M-80,0 L-60,-60 C-90,-120 -60,-220 20,-250 L40,-290 L60,-240 C110,-200 120,-130 60,-110 L80,-60 L80,0 Z", c,
                  f'<circle cx="20" cy="-200" r="10" fill="{OL}"/>', 8)
    elif tipo == "rei":
        o = forma("M-80,0 L-50,-80 C-90,-120 -60,-200 0,-200 C60,-200 90,-120 50,-80 L80,0 Z", c, "", 8) + P_("M0,-200 V-270 M-30,-240 H30", w=14)
    else:
        o = forma("M-80,0 L-50,-70 C-70,-90 -60,-120 -30,-130 C-60,-170 -40,-220 0,-220 C40,-220 60,-170 30,-130 C60,-120 70,-90 50,-70 L80,0 Z", c, "", 8)
    o = R_(-100, -10, 200, 40, esc(c, .25), 10, 7) + o
    return G_(o, x, y, s)


# ======================= objetos: Slime (versão nossa) =======================
def slime(x, y, s=1.0, expr="feliz", t=0.0, coroa=False, aura=False, olhos_fechados=False):
    """o slime NOSSO: gosma verde-limão translúcida com brilho e olhinhos de traço (nada do design oficial)"""
    c = "#9ae04a"
    w = 1 + .05 * math.sin(t * 6)
    hgt = 1 - .05 * math.sin(t * 6)
    o = ""
    if aura:
        o += "".join(f'<ellipse cx="0" cy="-120" rx="{r}" ry="{r*.85}" fill="#c08aff" opacity="{a}"/>' for r, a in ((330, .12), (250, .2), (190, .26)))
        o += "".join(P_(f"M{dx},-20 C{dx-20},-140 {dx+20},-200 {dx},-300", w=10, c="#e0c8ff") for dx in (-150, 150))
    body = forma("M-170,0 C-190,-60 -150,-150 -60,-200 C-20,-224 20,-224 60,-200 C150,-150 190,-60 170,0 C120,20 -120,20 -170,0 Z", c,
                 f'<path d="M-170,0 C-120,22 120,22 170,0 C140,-30 -140,-30 -170,0 Z" fill="{esc(c,.22)}"/>', 8)
    body += '<ellipse cx="-70" cy="-150" rx="34" ry="20" fill="#fff" opacity=".7" transform="rotate(-30 -70 -150)"/><circle cx="-24" cy="-176" r="9" fill="#fff" opacity=".7"/>'
    if olhos_fechados or expr == "feliz":
        body += P_("M-74,-96 Q-54,-120 -34,-96", w=9) + P_("M34,-96 Q54,-120 74,-96", w=9)
    elif expr == "bravo":
        body += P_("M-80,-120 L-30,-104 M80,-120 L30,-104", w=9) + E_(-54, -90, 12, 14, OL, 0) + E_(54, -90, 12, 14, OL, 0)
    elif expr == "espanto":
        body += E_(-54, -98, 20, 26, "#fff", 6) + E_(54, -98, 20, 26, "#fff", 6) + E_(-54, -96, 8, 10, OL, 0) + E_(54, -96, 8, 10, OL, 0) + E_(0, -50, 18, 22, "#3a5a1a", 5)
    else:
        body += E_(-54, -96, 12, 16, OL, 0) + E_(54, -96, 12, 16, OL, 0)
    if expr in ("feliz", "normal"):
        body += P_("M-26,-60 Q0,-40 26,-60", w=7)
    body += f'<ellipse cx="-100" cy="-66" rx="20" ry="12" fill="#ff8aa8" opacity=".5"/><ellipse cx="100" cy="-66" rx="20" ry="12" fill="#ff8aa8" opacity=".5"/>'
    o += f'<g transform="scale({w:.3f},{hgt:.3f})">{body}</g>'
    if coroa:
        o += forma("M-80,-196 L-90,-270 L-40,-226 L0,-290 L40,-226 L90,-270 L80,-196 Z", "#f2c94c", '<circle cx="0" cy="-236" r="12" fill="#c08aff"/>', 7)
    return G_(o, x, y, s)


def dragao(x, y, s=1.0, t=0.0, preso=True, rugindo=False):
    """dragão NOSSO: escamas esmeralda, chifres dourados, barriga creme; preso = círculo de selo dourado e correntes"""
    c, c2 = "#2a9a6a", "#1a6a4a"
    sway = 6 * math.sin(t * 2)
    o = ""
    o += forma("M-420,-200 C-520,-420 -300,-520 -160,-380 L-120,-260 Z", c2, "", 8) + forma("M420,-200 C520,-420 300,-520 160,-380 L120,-260 Z", c2, "", 8)
    o += forma("M-200,0 C-260,-200 -160,-360 0,-370 C160,-360 260,-200 200,0 Z", c, '<path d="M-110,-20 C-130,-180 -60,-300 0,-300 C60,-300 130,-180 110,-20 Z" fill="#f4e8c8"/>', 9)
    head = forma("M-140,-60 C-160,-170 -80,-220 0,-220 C80,-220 160,-170 140,-60 C120,10 -120,10 -140,-60 Z", c, "", 9)
    head += forma("M-90,-190 L-150,-320 L-40,-210 Z", "#f2c94c", "", 7) + forma("M90,-190 L150,-320 L40,-210 Z", "#f2c94c", "", 7)
    head += E_(-60, -120, 30, 22 if not rugindo else 14, "#ffe07a", 6) + E_(60, -120, 30, 22 if not rugindo else 14, "#ffe07a", 6) + R_(-66, -136, 12, 32, OL, 6, 0) + R_(54, -136, 12, 32, OL, 6, 0)
    head += E_(-30, -40, 10, 8, OL, 0) + E_(30, -40, 10, 8, OL, 0)
    if rugindo:
        head += forma("M-90,-10 Q0,80 90,-10 Z", "#7a1a2a", "".join(f'<path d="M{dx},-8 l12,26 l12,-26 Z" fill="#fff"/>' for dx in (-70, -30, 10, 50)), 7)
    else:
        head += P_("M-80,-10 Q0,30 80,-10", w=8)
    o += G_(head, 0, -340, 1, sway)
    if preso:
        o = f'<circle cx="0" cy="-200" r="470" fill="none" stroke="#f2c94c" stroke-width="16" opacity=".85"/><circle cx="0" cy="-200" r="430" fill="#f2c94c" opacity=".08"/>' + o
        o += "".join(P_(f"M{a},{b} L{a2},{b2}", w=14, c="#b8b8c0") for a, b, a2, b2 in ((-470, -200, -150, -150), (470, -200, 150, -150), (-300, 160, -100, -40), (300, 160, 100, -40)))
        o += "".join(f'<text x="{470*math.cos(k*.785):.0f}" y="{-200+470*math.sin(k*.785):.0f}" font-size="44" fill="#f2c94c" font-family="Poppins" font-weight="800" text-anchor="middle">✦</text>' for k in range(8))
    return G_(o, x, y, s)


def goblin(x, y, s=1.0, evoluido=False, t=0.0):
    """goblin NOSSO: pele cor de terra, orelhas compridas; evoluído = mais alto, armadura azul e capa"""
    c = "#c8844a"
    bob = 6 * math.sin(t * 5)
    k = 1.35 if evoluido else 1.0
    o = ""
    if evoluido:
        o += forma("M-90,-260 L-140,0 H140 L90,-260 Z", "#3a6ad8", "", 7)
    o += R_(-70, -260, 140, 200, "#6a8a3a" if not evoluido else "#5a7ab8", 30, 7)
    o += R_(-60, -70, 50, 80, c, 20, 6) + R_(10, -70, 50, 80, c, 20, 6)
    hd = E_(0, -330, 90, 84, c, 7) + forma("M-80,-340 L-190,-390 L-90,-300 Z", c, "", 6) + forma("M80,-340 L190,-390 L90,-300 Z", c, "", 6)
    hd += E_(-32, -340, 14, 16, OL, 0) + E_(32, -340, 14, 16, OL, 0) + P_("M-30,-296 Q0,-280 30,-296", w=6)
    if evoluido:
        hd += P_("M-50,-380 L-36,-366 M50,-380 L36,-366", w=8)
    o += hd
    return G_(f'<g transform="scale({k},{k})">{o}</g>', x, y + bob, s)


def gota_marca(x, y, s=1.0, c="#3ac8b8"):
    """bandeira da cidade dos monstros — símbolo NOSSO: gota turquesa com estrela"""
    o = R_(-8, -300, 16, 300, "#5a3a22", 4, 5) + forma("M8,-300 H200 L170,-230 L200,-160 H8 Z", "#f4f0e4", "", 6)
    o += forma("M104,-280 C80,-240 76,-210 104,-196 C132,-210 128,-240 104,-280 Z", c, "", 5)
    return G_(o, x, y, s)


# ======================= objetos: café =======================
def xicara(x, y, s=1.0, cheia=True, vapor=True):
    o = E_(0, 40, 170, 34, "#f4f4f0", 7) + forma("M-120,-110 H120 C116,-10 80,30 0,34 C-80,30 -116,-10 -120,-110 Z", "#f4f4f0", "", 8)
    o += P_("M118,-80 C200,-90 200,10 106,-6", w=20) + P_("M118,-80 C200,-90 200,10 106,-6", w=10, c="#f4f4f0")
    o += E_(0, -110, 120, 24, "#6a3a22" if cheia else "#e8e4dc", 7)
    if cheia and vapor:
        o += "".join(f'<path d="M{dx},-150 C{dx-30},-200 {dx+30},-240 {dx},-290" stroke="#ffffff" stroke-width="14" fill="none" opacity=".6" stroke-linecap="round"/>' for dx in (-50, 10, 60))
    if not cheia:
        o += E_(-30, -112, 30, 6, "#c8b8a0", 0)
    return G_(o, x, y, s)


def saca_cafe(x, y, s=1.0, txt="CAFÉ"):
    o = forma("M-130,0 C-150,-120 -140,-260 -110,-300 L-60,-330 L60,-330 L110,-300 C140,-260 150,-120 130,0 Z", "#c8a878",
              '<path d="M-110,-300 Q0,-280 110,-300" stroke="#8a6a3a" stroke-width="8" fill="none"/>', 8)
    o += _txt(0, -150, txt, 56, "#5a3a22", 0)
    return G_(o, x, y, s)


# ======================= cenários: Harry (versão nossa) =======================
def armario_escada():
    a = R_(-320, -100, 1720, 2100, "#3a2a22", 0, 0)
    deg = "".join(forma(f"M{-320+k*170},{-100+k*150} H1400 V{-60+k*150} H{-320+k*170} Z", "#7a5236", "", 6) for k in range(8))
    deg += forma("M-320,-100 L1400,1100 L1400,-100 Z", "#5a3a26", "", 0)
    parede = R_(-320, 300, 1720, 1100, "#8a6a4a", 0, 0) + "".join(P_(f"M{x},300 V1400", w=4, c="#6a4a32") for x in range(-300, 1400, 120))
    parede += E_(540, 520, 60, 60, "#ffe07a", 6) + f'<circle cx="540" cy="520" r="220" fill="#ffe07a" opacity=".15"/>' + P_("M540,300 V460", w=5)
    cama = R_(120, 1150, 640, 120, "#c8506a", 20, 7) + R_(100, 1260, 680, 60, "#5a3a22", 6, 7) + E_(220, 1140, 90, 40, "#f4f4f0", 6)
    cama += R_(820, 1080, 140, 200, "#4a6a8a", 10, 7) + "".join(R_(840, 1100 + k * 50, 100, 34, ("#e5566b", "#f2c94c", "#5ad07a")[k], 4, 4) for k in range(3))
    ch = R_(-320, 1320, 1720, 900, "#5a3a26", 0, 0) + "".join(P_(f"M-320,{1360+k*80} H1400", w=4, c="#4a2a1a") for k in range(8))
    return Cen([(a, .05, None), (parede, .3, None), (deg, .5, None), (cama, .8, None), (ch, 1, None)], "")


def salao_magico(noite=True):
    a = _gr("#1a1a4a", "#5a3a7a", -100, 1300) + estrelas(90, 7, 900)
    jan = "".join(forma(f"M{x},1200 V560 C{x},440 {x+160},440 {x+160},560 V1200 Z", "#2a3a6a", f'<path d="M{x+80},470 V1200 M{x},800 H{x+160}" stroke="{OL}" stroke-width="6"/>', 8) for x in (-60, 300, 660, 1020))
    parede = R_(-320, 300, 1720, 1000, "#6a5a5a", 0, 0) + "".join(R_(x, y, 120, 60, "#7a6a68", 4, 4) for x in range(-300, 1400, 130) for y in range(320, 1300, 140))
    velas = ""
    r = random.Random(4)
    for k in range(22):
        vx, vy = r.uniform(-100, 1180), r.uniform(240, 900)
        velas += f'<circle cx="{vx:.0f}" cy="{vy-40:.0f}" r="40" fill="#ffe07a" opacity=".22"/>' + R_(vx - 10, vy - 20, 20, 60, "#f4f0e4", 4, 4) + E_(vx, vy - 32, 8, 14, "#ffb03a", 0)
    mesas = "".join(R_(x, 1240, 300, 60, "#8a5a36", 8, 7) + R_(x + 20, 1300, 30, 120, "#5a3a22", 4, 5) + R_(x + 250, 1300, 30, 120, "#5a3a22", 4, 5) for x in (-120, 260, 640, 1000))
    mesas += "".join(E_(x, 1232, 30, 12, "#f2c94c", 4) for x in range(-80, 1300, 110))
    ch = R_(-320, 1400, 1720, 900, "#4a3a3a", 0, 0) + "".join(R_(x, 1420, 200, 90, "#5a4a48", 4, 4) for x in range(-300, 1400, 210))
    return Cen([(a, .05, None), (parede + jan, .3, None), (velas, .55, None), (mesas, .85, None), (ch, 1, None)], "")


def campo_voo():
    a = _gr("#6ab8f0", "#e8f4ff", -100, 1400) + nuvem(200, 260, 1.1) + nuvem(860, 420, .8)
    torres = ""
    for k, (x, c) in enumerate(((-120, "#e5566b"), (140, "#3a8ad8"), (820, "#f2c94c"), (1080, "#5ad07a"))):
        torres += R_(x, 700, 160, 700, "#c8b898", 0, 7) + forma(f"M{x-20},700 L{x+80},560 L{x+180},700 Z", c, "", 7) + R_(x + 20, 740, 120, 80, c, 6, 5)
        torres += "".join(E_(x + 40 + j * 40, 780, 12, 12, "#f4d2b8", 3) for j in range(3))
    arcos = "".join(P_(f"M{x},1400 V{1000-(k%2)*120}", w=12, c="#d8b060") + E_(x, 930 - (k % 2) * 120, 60, 70, "none", 12, "#d8b060") for k, x in enumerate((420, 540, 660)))
    ch = R_(-320, 1380, 1720, 900, "#5aa848", 0, 0) + "".join(P_(f"M{x},1380 L{x-200},2000", w=6, c="#4a9a3a") for x in range(-200, 1400, 160))
    return Cen([(a, .05, None), (torres, .4, None), (arcos, .7, None), (ch, 1, None)], "")


def sala_planta():
    a = R_(-320, -100, 1720, 2100, "#141a14", 0, 0) + f'<circle cx="540" cy="200" r="260" fill="#9ae0a0" opacity=".15"/>'
    al = forma("M380,-100 L700,-100 L660,120 H420 Z", "#2a3a2a", "", 7)
    r = random.Random(3)
    vin = ""
    for k in range(14):
        x0 = r.uniform(-200, 1280)
        vin += P_(f"M{x0:.0f},-100 C{x0+r.uniform(-200,200):.0f},400 {x0+r.uniform(-200,200):.0f},800 {x0+r.uniform(-150,150):.0f},1500", w=36, c="#1e4a2a")
        vin += P_(f"M{x0:.0f},-100 C{x0+r.uniform(-200,200):.0f},400 {x0+r.uniform(-200,200):.0f},800 {x0+r.uniform(-150,150):.0f},1500", w=22, c="#3a8a4a")
    folhas = "".join(G_(forma("M0,0 C40,-40 90,-30 110,0 C90,30 40,40 0,0 Z", "#5ab85a", "", 5), r.uniform(-100, 1180), r.uniform(100, 1400), 1, r.uniform(0, 360)) for _ in range(30))
    ch = R_(-320, 1380, 1720, 900, "#1e2a1e", 0, 0)
    return Cen([(a + al, .05, None), (vin, .45, None), (folhas, .75, None), (ch, 1, None)], "")


def xadrez_gigante():
    a = R_(-320, -100, 1720, 2100, "#1a1626", 0, 0) + f'<circle cx="540" cy="300" r="500" fill="#8a7ac8" opacity=".14"/>'
    chao = ""
    for i in range(8):
        y0, y1 = 900 + i * 70 + i * i * 6, 900 + (i + 1) * 70 + (i + 1) ** 2 * 6
        w0, w1 = 700 + i * 220, 700 + (i + 1) * 220
        for j in range(8):
            xa0, xa1 = 540 - w0 / 2 + j * w0 / 8, 540 - w0 / 2 + (j + 1) * w0 / 8
            xb0, xb1 = 540 - w1 / 2 + j * w1 / 8, 540 - w1 / 2 + (j + 1) * w1 / 8
            col = "#e8e0d0" if (i + j) % 2 else "#2a2632"
            chao += f'<path d="M{xa0:.0f},{y0:.0f} L{xa1:.0f},{y0:.0f} L{xb1:.0f},{y1:.0f} L{xb0:.0f},{y1:.0f} Z" fill="{col}" stroke="{OL}" stroke-width="3"/>'
    pecas = peca_xadrez(200, 960, .8, "#2a2632", "rei") + peca_xadrez(880, 960, .8, "#2a2632", "cavalo") + peca_xadrez(540, 920, .6, "#2a2632")
    return Cen([(a, .05, None), (pecas, .45, None), (chao, 1, None)], "")


def sala_espelho():
    a = R_(-320, -100, 1720, 2100, "#2a2226", 0, 0) + "".join(R_(x, y, 160, 80, "#3a3034", 4, 4) for x in range(-300, 1400, 170) for y in range(-80, 1400, 100))
    toch = "".join(f'<circle cx="{x}" cy="560" r="160" fill="#ffb03a" opacity=".18"/>' + R_(x - 14, 580, 28, 120, "#5a3a22", 4, 5) + forma(f"M{x-34},590 C{x-40},520 {x},470 {x},450 C{x+10},490 {x+44},520 {x+34},590 Z", "#ffb03a", "", 4) for x in (90, 990))
    esp = forma("M300,1380 V500 C300,330 780,330 780,500 V1380 Z", "#d8b060", "", 10) + forma("M340,1340 V510 C340,380 740,380 740,510 V1340 Z", "#8ab8d8",
                '<path d="M380,1300 L700,600 M440,1300 L720,760" stroke="#fff" stroke-width="18" opacity=".3"/>', 7)
    esp += R_(260, 1360, 560, 50, "#a8843a", 8, 7)
    ch = R_(-320, 1400, 1720, 900, "#3a2e30", 0, 0) + "".join(R_(x, 1420, 220, 90, "#4a3c3e", 4, 4) for x in range(-300, 1400, 230))
    return Cen([(a, .05, None), (toch + esp, .55, None), (ch, 1, None)], "")


# ======================= cenários: Slime (versão nossa) =======================
def vila_goblins(t="day"):
    a = _gr("#8ad0f0", "#f4f0d8", -100, 1300) + nuvem(240, 230, .9) + solz(880, 260, 70)
    arv = "".join(arvore(x, 1150, 1.1 + (x % 3) * .2, "#4a9a4a") for x in (-60, 140, 940, 1120))
    cab = ""
    for x, c in ((260, "#a8743a"), (560, "#8a5a36"), (820, "#b8844a")):
        cab += R_(x - 100, 1050, 200, 220, c, 10, 7) + forma(f"M{x-140},1060 L{x},900 L{x+140},1060 Z", "#d8b060", "".join(P_(f"M{x-100+k*30},1040 L{x},920", w=3, c="#a8843a") for k in range(7)), 7)
        cab += R_(x - 30, 1170, 60, 100, "#3a2a1a", 20, 5)
    ch = R_(-320, 1260, 1720, 900, "#6ab04a", 0, 0) + capim(1300, "#4a8a3a", 30, 2)
    return Cen([(a, .05, None), (arv, .35, None), (cab, .7, None), (ch, 1, None)], "")


def cidade_tempest(t="day"):
    a = _gr("#7ac0f0", "#ffe8c8", -100, 1300) if t == "day" else _gr("#1a1a3a", "#5a3a5a", -100, 1300) + estrelas(60, 3, 800)
    mont = forma("M-320,900 L-40,560 L240,860 L520,500 L820,860 L1100,580 L1400,900 V1200 H-320 Z", "#7a8aa8", '<path d="M-40,560 L20,640 L-100,640 Z M520,500 L590,590 L450,590 Z" fill="#f4f4f0"/>', 6)
    casas = ""
    for k, x in enumerate(range(-160, 1300, 190)):
        h = 200 + (k % 3) * 70
        c = ("#e8d0a8", "#c8a878", "#f4e0c0")[k % 3]
        casas += R_(x, 1220 - h, 170, h, c, 6, 7) + forma(f"M{x-20},{1220-h} L{x+85},{1120-h} L{x+190},{1220-h} Z", ("#3ac8b8", "#c0582a", "#3a6ad8")[k % 3], "", 7)
        casas += R_(x + 50, 1220 - h + 50, 70, 70, "#ffe07a" if t != "day" else "#6a9ad8", 6, 5)
    band = gota_marca(120, 1000, .9) + gota_marca(900, 960, .9)
    ch = R_(-320, 1220, 1720, 900, "#c8b898", 0, 0) + "".join(R_(x, 1260, 150, 70, "#b8a888", 6, 4) for x in range(-300, 1400, 170))
    return Cen([(a, .05, None), (mont, .25, None), (casas + band, .7, None), (ch, 1, None)], "")


def campo_exercito():
    a = _gr("#5a3a4a", "#e88a5a", -100, 1300) + solz(540, 760, 120, "#ffb07a")
    mor = forma("M-320,1000 C0,880 300,940 540,900 C800,940 1100,880 1400,1000 V1250 H-320 Z", "#6a4a4a", "", 6)
    r = random.Random(8)
    tropa = ""
    for row in range(4):
        for k in range(26):
            x = -200 + k * 60 + (row % 2) * 30
            y = 1000 + row * 60
            tropa += E_(x, y - 50, 18, 18, "#3a2a3a", 0) + R_(x - 18, y - 34, 36, 60, "#3a2a3a", 8, 0)
            if k % 6 == 0:
                tropa += P_(f"M{x},{y-40} V{y-150}", w=5, c="#2a1e2a") + forma(f"M{x},{y-150} H{x+70} L{x+60},{y-125} L{x+70},{y-100} H{x} Z", "#8a2a3a", "", 3)
    ch = R_(-320, 1240, 1720, 900, "#8a6a5a", 0, 0) + capim(1280, "#6a5a3a", 24, 5)
    return Cen([(a, .05, None), (mor, .3, None), (tropa, .65, None), (ch, 1, None)], "")


# ======================= cenários: café =======================
def padaria():
    a = R_(-320, -100, 1720, 2100, "#f4e0c0", 0, 0) + "".join(R_(x, -100, 60, 1400, "#ead2ac", 0, 0) for x in range(-300, 1400, 120))
    pr = "".join(R_(-200, y, 1480, 26, "#8a5a36", 4, 6) for y in (360, 620))
    pr += "".join(E_(x, 330, 60, 30, "#d89a4a", 5) for x in range(-150, 1300, 140)) + "".join(R_(x, 540, 110, 80, "#c8803a", 30, 5) for x in range(-150, 1300, 150))
    maq = R_(720, 760, 300, 340, "#c8ccd4", 20, 8) + R_(760, 800, 220, 90, "#2a2a34", 10, 6) + E_(800, 846, 14, 14, "#5ad07a", 0) + R_(800, 960, 40, 60, "#5a5a64", 6, 5) + R_(900, 960, 40, 60, "#5a5a64", 6, 5)
    placa = R_(120, 720, 420, 220, "#2a2a2a", 16, 8) + _txt(330, 800, "CAFEZINHO", 52, "#f8f4ec", 0) + _txt(330, 880, "R$ 5,00", 52, "#f2c94c", 0)
    balc = R_(-320, 1120, 1720, 300, "#c8506a", 0, 8) + R_(-320, 1100, 1720, 40, "#f4f0e4", 0, 7) + "".join(R_(x, 1180, 200, 180, "#e8f4ff", 10, 5) for x in (-100, 220, 540, 860))
    ch = R_(-320, 1420, 1720, 900, "#e8d8c0", 0, 0) + "".join(R_(x, 1440 + (x // 100 % 2) * 60, 100, 60, "#d8c8b0", 0, 0) for x in range(-300, 1400, 200))
    return Cen([(a, .05, None), (pr + placa + maq, .4, None), (balc, .85, None), (ch, 1, None)], "")
