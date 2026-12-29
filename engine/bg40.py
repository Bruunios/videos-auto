"""Cenários e objetos novos (29/12, manhã) — desenhos ORIGINAIS, em camadas (Cen).
Filme em Minutos (Fuga de Alcatraz — versão NOSSA): ilha-prisão à noite com holofotes, cela com grade de ventilação
(buraco em fases, cabeça falsa no travesseiro), corredor de celas, chuveiro da prisão, sala do diretor, telhado à noite,
baía escura, pedras com flor ao amanhecer. Objetos: cabeça falsa, colher-pá, cortador de unha, jangada de capas, flor.
ImaginaSó (meteoro em SP): avenida de prédios espelhados (com bola de fogo / vidro estourando), cidade russa na neve
com rastro no céu, cratera de Araguainha vista de cima, salão do museu com o meteorito de ferro, observatório.
Objetos: bola de fogo, estilhaços, meteorito de ferro, telescópio.
Studio Anime Flash (Dr. Stone — versão NOSSA): Terra vista do espaço com o anel de luz, cidade engolida pela floresta,
campo de estátuas, vila da ciência, laboratório de cabana, estação espacial. Objetos: estátua (com rachaduras),
frasco do líquido que acorda, rachadura."""
import math, random
import bg39 as _b39
globals().update({k: v for k, v in vars(_b39).items() if not k.startswith('__')})
from bichos import OL, P_, E_, G_, forma, esc, cla

W, H = 1080, 1920


def _holofote(x, y, ang, comp=1500, c="#fff6c8", o=.16):
    a1, a2 = math.radians(ang - 7), math.radians(ang + 7)
    return f'<path d="M{x},{y} L{x+comp*math.cos(a1):.0f},{y+comp*math.sin(a1):.0f} L{x+comp*math.cos(a2):.0f},{y+comp*math.sin(a2):.0f} Z" fill="{c}" opacity="{o}"/>'


def _ondas(y0, y1, c="#2a4a6a", seed=4, n=26, o=.5):
    r = random.Random(seed)
    return "".join(P_(f"M{(x:=r.uniform(-200,1250)):.0f},{(y:=r.uniform(y0,y1)):.0f} q30,-14 60,0 q30,14 60,0", w=5, c=c, x=f'opacity="{o}"') for _ in range(n))


# ======================= objetos: Alcatraz =======================
def cabeca_falsa(x, y, s=1.0, sorriso=True):
    o = E_(0, 10, 120, 140, "#e8c8a0", 8) + forma("M-125,-10 C-130,-130 130,-140 125,-10 C100,-80 -100,-80 -125,-10 Z", "#6a5040", "", 7)
    o += E_(-45, 10, 16, 10, "#3a2a22", 0) + E_(45, 10, 16, 10, "#3a2a22", 0)
    o += P_("M-60,-20 q15,-10 30,0 M30,-20 q15,-10 30,0", w=6)
    o += P_("M-40,70 q40,30 80,0" if sorriso else "M-40,80 h80", w=7)
    o += P_("M-90,40 q-10,30 6,60 M90,40 q10,30 -6,60", w=4, c="#b8946a")
    return G_(o, x, y, s)


def colher(x, y, s=1.0, rot=-20):
    o = E_(0, -110, 46, 70, "#c8ccd4", 7) + E_(0, -110, 26, 44, "#e4e8ee", 0) + R_(-12, -44, 24, 190, "#aab0ba", 10, 6)
    o += P_("M-36,-150 L36,-70", w=5, c="#fff")
    return G_(o, x, y, s, rot)


def cortador(x, y, s=1.0, rot=10):
    o = R_(-120, -22, 240, 44, "#c8ccd4", 20, 7) + R_(-120, 6, 240, 30, "#9aa0ac", 14, 6) + E_(90, -2, 18, 18, "#6a707c", 5)
    o += P_("M-100,-26 L110,-50", w=10, c="#aab0ba") + P_("M-100,-26 L110,-50", w=3, c="#fff")
    return G_(o, x, y, s, rot)


def jangada(x, y, s=1.0, t=0.0):
    b = math.sin(t * 3) * 8
    o = forma(f"M-300,{b} C-300,-60 300,-60 300,{-b} C300,60 -300,60 -300,{b} Z", "#e8a83a",
              "".join(f'<path d="M{k},-60 L{k+30},60" stroke="#b8781a" stroke-width="8"/>' for k in range(-280, 300, 90)), 8)
    o += forma("M-240,-20 C-240,-50 240,-50 240,-20 C240,10 -240,10 -240,-20 Z", "#f2c94c", "", 6)
    o += P_("M-200,20 q10,20 30,0 M120,20 q10,20 30,0", w=5)
    return G_(o, x, y, s)


def flor(x, y, s=1.0, rot=0, murcha=False):
    c = "#e8e4dc" if not murcha else "#c8c0b0"
    o = P_("M0,40 Q-10,140 10,220", w=10, c="#3a7a3a") + forma("M10,140 q50,-40 90,-10 q-40,40 -90,10 Z", "#4aa04a", "", 5)
    o += "".join(G_(forma("M0,0 C-22,-40 -14,-96 0,-110 C14,-96 22,-40 0,0 Z", c, "", 5), 0, 0, 1, k * 30 + rot) for k in range(12))
    o += E_(0, 0, 30, 30, "#f2c94c", 6)
    return G_(o, x, y, s)


# ======================= cenários: Alcatraz =======================
def alcatraz_ilha(t="night"):
    noite = t == "night"
    a = _gr("#0e1424", "#2a3a5a", -100, 1200) if noite else _gr("#e8a06a", "#f4d8a8", -100, 1200)
    a += estrelas(60, 7, 700) if noite else ""
    a += lua(860, 260, 70) if noite else solz(860, 300, 70)
    cid = "".join(predio(x, 90, h, "#1e2a3a" if noite else "#7a8aa0", 1050, noite, k) for k, (x, h) in enumerate(((-250, 200), (-140, 260), (-30, 180), (80, 300), (900, 240), (1010, 320), (1120, 200))))
    mar = R_(-320, 1000, 1720, 1100, "#14243a" if noite else "#3a6a8a", 0, 0) + _ondas(1020, 1900, "#3a5a7a" if noite else "#7ab0d0", 4, 40)
    ilha = forma("M60,1150 C120,960 300,900 540,890 C780,900 960,960 1020,1150 Z", "#4a4038", '<path d="M60,1100 Q540,1000 1020,1100 V1160 H60 Z" fill="#3a302a"/>', 8)
    pr = R_(200, 700, 680, 230, "#c8c0b0" if not noite else "#8a8478", 6, 8) + R_(200, 660, 680, 50, "#a8a090" if not noite else "#6a6458", 4, 7)
    pr += "".join(R_(230 + k * 64, 740, 30, 60, "#ffe07a" if noite and k % 3 else "#3a3a44", 4, 4) for k in range(10))
    pr += "".join(R_(230 + k * 64, 830, 30, 60, "#ffe07a" if noite and (k + 1) % 4 else "#3a3a44", 4, 4) for k in range(10))
    farol = R_(820, 440, 60, 260, "#e8e4dc", 6, 7) + forma("M806,440 L894,440 L870,390 L830,390 Z", "#3a3a44", "", 6) + E_(850, 415, 22, 22, "#fff6c8", 4)
    luz = (_holofote(850, 415, 160, 1400) + _holofote(850, 415, 200, 1400, o=.1)) if noite else ""
    caixa = R_(120, 820, 90, 110, "#a8a090", 4, 6) + R_(880, 860, 90, 70, "#a8a090", 4, 6)
    return Cen([(a, .05, None), (cid + luz, .2, None), (mar, .5, None), (ilha + pr + caixa + farol, .75, None)], "")


def cela(cabeca=False, buraco=0, noite=False):
    a = R_(-320, -100, 1720, 2100, "#8a8478" if not noite else "#4a4640", 0, 0)
    a += "".join(R_(x, y, 160, 70, "#7a7468" if not noite else "#3e3a34", 2, 3) for y in range(-80, 1300, 80) for x in range(-300 + (y // 80 % 2) * 80, 1400, 170))
    pia = R_(700, 860, 200, 100, "#e8e4dc", 20, 7) + R_(780, 960, 40, 120, "#c8c4bc", 4, 6) + P_("M800,860 v-40 h40", w=8, c="#9aa0ac")
    # grade de ventilação na parede (o ponto fraco)
    gx, gy = 330, 1050
    gr = R_(gx - 110, gy - 80, 220, 160, "#5a564e", 6, 8)
    if buraco > 0:
        gr += R_(gx - 110 * buraco, gy - 80 * buraco, 220 * buraco, 160 * buraco, "#141418", 8, 6)
        gr += "".join(E_(gx + dx, 1180 + dy, 14, 8, "#a8a090", 3) for dx, dy in ((-60, 0), (-20, 10), (30, -4), (70, 6)))
    if buraco < 1:
        gr += "".join(P_(f"M{gx-100},{gy-60+k*30} H{gx+100}", w=7, c="#3a3a40") for k in range(5))
    cama = R_(-200, 1180, 660, 90, "#9aa8b8", 14, 7) + R_(-220, 1260, 700, 50, "#5a5a64", 6, 7) + R_(-200, 1310, 30, 120, "#5a5a64", 4, 6) + R_(420, 1310, 30, 120, "#5a5a64", 4, 6)
    cama += E_(90, 1170, 90, 40, "#f4f4f0", 6)
    if cabeca:
        cama += G_(cabeca_falsa(0, 0, .42), 90, 1120) + forma("M140,1150 C220,1120 420,1120 450,1180 L140,1185 Z", "#6a8aa8", "", 6)
    ch = R_(-320, 1400, 1720, 700, "#6a665e" if not noite else "#2e2c28", 0, 0) + "".join(P_(f"M-320,{1440+k*90} H1400", w=4, c="#5a564e") for k in range(6))
    grade = "".join(R_(x, -100, 22, 2100, "#3a3a44", 6, 5) for x in range(-280, 1400, 150)) + R_(-320, 170, 1720, 30, "#3a3a44", 4, 6)
    luz = '<rect x="-320" y="-100" width="1720" height="2100" fill="#0a0e1a" opacity=".35"/>' if noite else ""
    return Cen([(a, .05, None), (pia + gr, .35, None), (cama, .7, None), (ch + luz, 1, None)], grade if noite else "")


def corredor_celas(noite=False):
    a = _gr("#9a9488", "#6a665e", -100, 1400) if not noite else _gr("#2a2a30", "#14141a", -100, 1400)
    jan = "".join(R_(x, 60, 120, 260, "#c8e0f0" if not noite else "#2a3a5a", 6, 7) + P_(f"M{x+60},60 V320 M{x},190 H{x+120}", w=6) for x in (60, 330, 600, 870))
    luzes = "".join(E_(x, 400, 40, 16, "#fff6c8", 4) + f'<path d="M{x-40},410 L{x-200},1300 L{x+200},1300 L{x+40},410 Z" fill="#fff6c8" opacity=".08"/>' for x in (200, 540, 880))
    cel = ""
    for k, x in enumerate((-260, 60, 380, 700, 1020)):
        cel += R_(x, 620, 300, 700, "#3a3a40", 4, 7) + "".join(R_(x + 20 + j * 46, 640, 14, 660, "#8a8e98", 4, 3) for j in range(6))
        cel += R_(x, 600, 300, 30, "#5a5a64", 4, 6) + _txt(x + 150, 690, f"B-{130+k*2}", 34, "#f2c94c", 4)
    pas = R_(-320, 560, 1720, 40, "#5a5a64", 4, 6) + "".join(R_(x, 500, 10, 60, "#5a5a64", 2, 3) for x in range(-300, 1400, 80)) + P_("M-320,500 H1400", w=8, c="#3a3a44")
    ch = R_(-320, 1320, 1720, 800, "#8a8a84" if not noite else "#3a3a3a", 0, 0) + "".join(P_(f"M{x},1320 L{540+(x-540)*2.2},2100", w=4, c="#6a6a64") for x in range(-300, 1400, 180))
    return Cen([(a + jan, .05, None), (luzes, .2, None), (cel + pas, .55, None), (ch, 1, None)], "")


def chuveiro_prisao():
    a = R_(-320, -100, 1720, 2100, "#d8dcd4", 0, 0) + "".join(R_(x, y, 76, 76, "#c4cac0", 2, 2) for x in range(-300, 1400, 80) for y in range(-80, 1350, 80))
    canos = "".join(P_(f"M{x},-100 V300 q0,30 40,30", w=14, c="#8a8e98") + forma(f"M{x+20},310 L{x+90},310 L{x+70},350 L{x+40},350 Z", "#9aa0ac", "", 5) for x in (60, 400, 740))
    agua = "".join(f'<path d="M{x+55+k*8},360 l{-10+k*5},700" stroke="#9ac8e8" stroke-width="5" opacity=".55"/>' for x in (60, 400, 740) for k in range(5))
    vapor = "".join(nuvem(x, y, 1.3, "#ffffff", .35) for x, y in ((200, 500), (700, 420), (500, 800)))
    ch = R_(-320, 1360, 1720, 800, "#b8c0b8", 0, 0) + "".join(R_(x, 1380, 100, 100, "#a8b0a8", 2, 2) for x in range(-300, 1400, 110)) + E_(540, 1480, 50, 14, "#5a5a64", 5)
    return Cen([(a, .05, None), (canos + agua, .4, None), (vapor, .6, None), (ch, 1, None)], "")


def sala_diretor():
    a = R_(-320, -100, 1720, 2100, "#7a5a40", 0, 0) + "".join(R_(x, -100, 10, 1500, "#6a4a32", 0, 0) for x in range(-300, 1400, 120))
    quad = R_(160, 260, 300, 220, "#c8a03a", 6, 8) + R_(184, 284, 252, 172, "#3a5a7a", 4, 5) + forma("M200,440 C260,360 330,380 420,440 Z", "#4a4038", "", 4)
    band = R_(700, 200, 260, 170, "#e8e4dc", 6, 7) + _txt(830, 300, "ALCATRAZ", 40, "#3a3a44", 0)
    jan = R_(620, 440, 360, 380, "#14243a", 8, 8) + P_("M800,440 V820 M620,630 H980", w=8) + _holofote(800, 500, 120, 500, o=.2)
    mesa = R_(-100, 1080, 900, 70, "#5a3a22", 10, 8) + R_(-60, 1150, 820, 280, "#6a4a2e", 6, 8) + R_(250, 1180, 200, 90, "#7a5a3a", 6, 6)
    mesa += R_(560, 1000, 160, 90, "#e8e4dc", 4, 6) + G_(cortador(0, 0, .45), 120, 1060) + E_(-10, 1050, 60, 30, "#3a3a44", 6)
    ch = R_(-320, 1430, 1720, 700, "#4a3020", 0, 0)
    return Cen([(a + quad + band, .05, None), (jan, .3, None), (mesa, .85, None), (ch, 1, None)], "")


def telhado_prisao():
    a = _gr("#0a0e1c", "#24304a", -100, 1300) + estrelas(70, 11, 900) + lua(200, 260, 60)
    luz = _holofote(950, 520, 200, 1500, o=.14) + _holofote(950, 520, 150, 1400, o=.1)
    torre = R_(900, 520, 100, 700, "#3a3a44", 4, 7) + R_(860, 470, 180, 80, "#4a4a54", 6, 7) + E_(950, 520, 30, 20, "#fff6c8", 5)
    mar = R_(-320, 1000, 1720, 300, "#14243a", 0, 0) + _ondas(1010, 1280, "#2a4a6a", 8, 20)
    tel = forma("M-320,1300 L1400,1240 L1400,2100 L-320,2100 Z", "#4a4a50", "".join(f'<path d="M-320,{1360+k*90} L1400,{1300+k*90}" stroke="#3a3a40" stroke-width="5"/>' for k in range(9)), 8)
    duto = R_(80, 1080, 200, 260, "#6a6a74", 10, 8) + R_(60, 1060, 240, 40, "#8a8a94", 8, 7) + "".join(P_(f"M100,{1120+k*40} H260", w=5) for k in range(5))
    return Cen([(a, .05, None), (mar, .3, None), (luz + torre, .5, None), (tel + duto, 1, None)], "")


def baia_noite(nevoa=True):
    a = _gr("#06080f", "#18243a", -100, 1100) + estrelas(40, 13, 600)
    luz = _holofote(1150, 380, 160, 1500, o=.12)
    ilha = forma("M700,700 C800,600 1100,600 1300,700 Z", "#2a2826", "", 6) + R_(860, 560, 260, 100, "#4a4640", 4, 6)
    mar = R_(-320, 680, 1720, 1500, "#0e1a2e", 0, 0) + _ondas(700, 1900, "#2a4a6a", 21, 70, .6)
    nv = "".join(nuvem(x, y, 2.2, "#cfd8e8", .14) for x, y in ((100, 900), (600, 1100), (300, 1500), (900, 1400))) if nevoa else ""
    return Cen([(a, .05, None), (luz + ilha, .3, None), (mar, .7, None), (nv, 1, None)], "")


def pedras_flor(t="dawn"):
    a = _gr("#f4b07a", "#f8e0b8", -100, 1100, "#f8c890")
    a += solz(760, 700, 90)
    mar = R_(-320, 900, 1720, 500, "#5a8ab0", 0, 0) + _ondas(910, 1350, "#a8c8e0", 6, 30)
    pd = "".join(forma(f"M{x-180},1500 C{x-170},{y} {x+150},{y-30} {x+190},1500 Z", c, f'<path d="M{x-200},{y+80} Q{x},{y+40} {x+200},{y+70} V1500 H{x-200} Z" fill="{esc(c,.2)}"/>', 8)
                 for x, y, c in ((100, 1150, "#6a6058"), (520, 1220, "#7a6e64"), (960, 1120, "#5a524c")))
    ch = R_(-320, 1480, 1720, 700, "#4a4440", 0, 0) + "".join(E_(x, 1520, 40, 14, "#8aa0b0", 3) for x in (60, 360, 700, 1000))
    return Cen([(a, .05, None), (mar, .35, None), (pd, .8, None), (ch, 1, None)], "")


# ======================= objetos: meteoro =======================
def bola_fogo(x, y, s=1.0, t=0.0, ang=35):
    f = 1 + .08 * math.sin(t * 30)
    o = f'<path d="M-40,-40 L-900,-560 L-40,40 Z" fill="#ffb84a" opacity=".35"/><path d="M-30,-26 L-700,-430 L-30,26 Z" fill="#ffe07a" opacity=".55"/>'
    o += "".join(f'<circle cx="{-k*90}" cy="{-k*56}" r="{60-k*6}" fill="#ff7a3a" opacity="{.5-k*.06:.2f}"/>' for k in range(1, 7))
    o += f'<circle r="{140*f:.0f}" fill="#ffb84a" opacity=".35"/>' + E_(0, 0, 80 * f, 80 * f, "#fff3b8", 6) + E_(10, 8, 46, 46, "#ffe07a", 0)
    return G_(o, x, y, s, 0)


def estilhacos(x, y, s=1.0, t=0.0, seed=3):
    r = random.Random(seed)
    o = ""
    for _ in range(18):
        a, d = r.uniform(0, 6.28), r.uniform(60, 420) * (0.4 + min(t, 1.2))
        px, py = d * math.cos(a), d * math.sin(a) + 200 * t * t
        sz = r.uniform(20, 50)
        o += G_(forma(f"M0,{-sz} L{sz*.7},{sz*.3} L{-sz*.5},{sz*.6} Z", "#c8f0ff", '<path d="M-6,-10 L4,8" stroke="#fff" stroke-width="5"/>', 5), px, py, 1, r.uniform(0, 360) + t * 200)
    return G_(o, x, y, s)


def meteorito_ferro(x, y, s=1.0):
    o = forma("M-260,40 C-280,-60 -180,-150 -60,-140 C40,-190 200,-150 250,-60 C300,30 240,120 120,130 C0,160 -200,140 -260,40 Z", "#5a4e48",
              "".join(f'<ellipse cx="{a}" cy="{b}" rx="{c}" ry="{c*.7}" fill="#3a322e"/>' for a, b, c in ((-140, -40, 30), (-20, 40, 40), (120, -60, 26), (160, 50, 22), (-180, 70, 18), (40, -110, 20))) +
              '<path d="M-220,-30 Q-60,-120 140,-110" stroke="#9a8a80" stroke-width="10" fill="none" opacity=".7"/>', 9)
    return G_(o, x, y, s)


def telescopio(x, y, s=1.0, rot=-30):
    o = G_(R_(-40, -260, 80, 320, "#e8e4dc", 20, 8) + R_(-52, -280, 104, 50, "#3a8ad8", 12, 7) + R_(-30, 40, 60, 40, "#3a3a44", 6, 6), 0, -40, 1, rot)
    o += P_("M0,0 L-120,220 M0,0 L120,220 M0,0 L0,240", w=12, c="#3a3a44")
    return G_(o, x, y, s)


# ======================= cenários: meteoro =======================
def avenida_sp(t="day", fogo=False, vidro=False, tt=0.0):
    noite = t == "night"
    a = _gr("#6ab0e8", "#d8ecf8", -100, 1200) if not noite else _gr("#0e1426", "#2a3458", -100, 1200)
    if fogo:
        a += '<rect x="-320" y="-100" width="1720" height="1400" fill="#ff9a3a" opacity=".28"/>'
    fundo = "".join(predio(x, w, h, "#9ab0c8" if not noite else "#2a3450", 1200, noite, k) for k, (x, w, h) in enumerate(((-260, 160, 700), (-80, 140, 900), (90, 180, 760), (300, 150, 980), (470, 170, 820), (660, 140, 1000), (820, 180, 720), (1020, 160, 880), (1200, 150, 760))))
    ant = "".join(P_(f"M{x},{1200-h} v-180 M{x-30},{1200-h-120} h60 M{x-20},{1200-h-60} h40", w=6, c="#c8303a") for x, h in ((375, 980), (730, 1000)))
    vid = ""
    for k, (x, w, h, c) in enumerate(((-300, 380, 1050, "#5aa0d8"), (640, 420, 1150, "#4a90c8"))):
        vid += R_(x, 1300 - h, w, h, c, 0, 8) + "".join(R_(x + 20 + i * 90, 1320 - h + j * 110, 76, 96, "#a8dcff" if (i + j) % 3 else "#7ac0f0", 2, 4) for i in range(int(w // 90)) for j in range(int(h // 110)))
        if fogo:
            vid += f'<rect x="{x}" y="{1300-h}" width="{w}" height="{h}" fill="#ffb84a" opacity=".3"/>'
    if vidro:
        vid += G_(estilhacos(0, 0, 1.0, tt, 5), 0, 600) + G_(estilhacos(0, 0, 1.0, tt, 9), 840, 520)
    rua = R_(-320, 1300, 1720, 900, "#5a5a64", 0, 0) + "".join(R_(x, 1560, 120, 18, "#f4f0e4", 4, 0) for x in range(-300, 1400, 240))
    rua += R_(-320, 1300, 1720, 60, "#b8b4a8", 0, 6) + "".join(poste(x, 1330, .9, noite) for x in (60, 540, 1020))
    return Cen([(a, .05, None), (fundo + ant, .25, None), (vid, .6, None), (rua, 1, None)], "")


def cidade_neve_rastro(t="day"):
    a = _gr("#9ab8d8", "#e8f0f8", -100, 1200)
    ras = '<path d="M-200,200 C200,330 600,420 1300,700" stroke="#ffffff" stroke-width="70" fill="none" opacity=".85" stroke-linecap="round"/>'
    ras += '<path d="M-200,200 C200,330 600,420 1300,700" stroke="#f4d8a8" stroke-width="24" fill="none" opacity=".7"/>' + solz(1040, 640, 60, "#fff6c8")
    bl = "".join(R_(x, 1250 - h, 240, h, c, 0, 7) + "".join(R_(x + 20 + i * 56, 1270 - h + j * 70, 36, 46, "#3a4a6a", 2, 3) for i in range(4) for j in range(int(h // 70) - 1)) +
                 R_(x - 8, 1236 - h, 256, 22, "#f4f8ff", 8, 5)
                 for x, h, c in ((-280, 620, "#c8b8a8"), (0, 760, "#d8c8b0"), (280, 560, "#b8c0c8"), (560, 700, "#c8a898"), (840, 640, "#d0c4b4")))
    neve = R_(-320, 1250, 1720, 900, "#f4f8ff", 0, 0) + "".join(E_(x, 1300 + (x * 7) % 200, 120, 26, "#e0e8f4", 0) for x in range(-300, 1400, 200))
    fl = "".join(f'<circle cx="{(k*137)%1500-200}" cy="{(k*251)%1800}" r="{4+k%5}" fill="#fff" opacity=".8"/>' for k in range(60))
    return Cen([(a + ras, .05, None), (bl, .5, None), (neve, 1, None)], fl)


def cratera_vista(t="day"):
    a = R_(-320, -100, 1720, 2100, "#7ab04a", 0, 0)
    a += "".join(E_(x, y, 160, 90, "#6aa040", 0) for x, y in ((-100, 200), (900, 300), (100, 1700), (1000, 1600), (500, 1850)))
    anel = E_(540, 950, 520, 460, "#5a8a3a", 0) + '<ellipse cx="540" cy="950" rx="520" ry="460" fill="none" stroke="#8a6a3a" stroke-width="70" opacity=".55"/>'
    anel += '<ellipse cx="540" cy="950" rx="440" ry="390" fill="none" stroke="#4a7a2e" stroke-width="40" opacity=".6"/>'
    anel += E_(540, 950, 200, 170, "#a88a5a", 6) + E_(540, 950, 120, 100, "#c8a86a", 0)
    rio = '<path d="M-300,1300 C100,1200 300,1500 600,1350 C900,1200 1100,1500 1400,1400" stroke="#4a9ad8" stroke-width="40" fill="none"/>'
    cid = "".join(R_(x, y, 34, 30, c, 3, 3) for x, y, c in ((470, 900, "#e8e4dc"), (510, 930, "#e5566b"), (560, 900, "#f4f0e4"), (590, 950, "#e8e4dc"), (500, 980, "#f2c94c"), (540, 1000, "#e8e4dc"), (450, 950, "#e5566b")))
    est = P_("M300,700 Q540,820 800,1300", w=10, c="#c8b8a0")
    return Cen([(a, .2, None), (anel + rio, .6, None), (est + cid, 1, None)], "")


def museu_meteorito():
    a = R_(-320, -100, 1720, 2100, "#e8dcc8", 0, 0) + "".join(R_(x, 0, 60, 1300, "#d8ccb4", 4, 5) + R_(x - 20, -20, 100, 40, "#c8bca4", 4, 5) for x in (-160, 300, 720, 1160))
    arc = "".join(forma(f"M{x},700 L{x},260 Q{x+150},120 {x+300},260 L{x+300},700 Z", "#c8e0f0", "", 7) for x in (-100, 400, 900))
    plac = R_(330, 300, 420, 120, "#3a3a44", 8, 7) + _txt(540, 380, "METEORITO", 56, "#f2c94c", 0)
    ped = R_(240, 1120, 600, 200, "#9a8a7a", 8, 8) + R_(200, 1300, 680, 60, "#8a7a6a", 6, 7) + G_(meteorito_ferro(0, 0, 1.1), 540, 990)
    cord = "".join(R_(x, 1240, 14, 200, "#c8a03a", 4, 4) for x in (60, 1020)) + P_("M67,1250 Q540,1330 1027,1250", w=10, c="#c8303a")
    ch = R_(-320, 1400, 1720, 800, "#c8b89a", 0, 0) + "".join(R_(x, 1400, 200, 200, "#b8a88a" if (x // 200) % 2 else "#d0c0a2", 0, 0) for x in range(-300, 1400, 200))
    return Cen([(a + arc, .05, None), (plac, .3, None), (ped + cord, .8, None), (ch, 1, None)], "")


def observatorio():
    a = _gr("#060a18", "#1e2a4a", -100, 1300) + estrelas(140, 17, 1200) + '<path d="M-200,300 Q540,100 1300,500" stroke="#c8d8ff" stroke-width="160" fill="none" opacity=".06"/>'
    morro = forma("M-320,1200 C100,1000 700,1050 1400,1150 L1400,2100 L-320,2100 Z", "#14182a", "", 0)
    dom = R_(560, 860, 380, 300, "#c8ccd4", 6, 8) + forma("M540,870 C540,640 960,640 960,870 Z", "#e8ecf4", '<rect x="720" y="600" width="60" height="300" fill="#141a2a"/>', 8)
    dom += G_(telescopio(0, 0, .5, -40), 750, 760)
    ch = R_(-320, 1400, 1720, 700, "#1e2236", 0, 0) + capim(1400, "#2a3a4a", 20, 5)
    return Cen([(a, .05, None), (morro + dom, .5, None), (ch, 1, None)], "")


# ======================= objetos: Dr. Stone (versão nossa) =======================
def estatua(x, y, s=1.0, rachando=0.0, pose="stand", c="#a8a49c"):
    """pessoa de pedra genérica (silhueta nossa) — rachando 0..1 mostra as rachaduras com luz verde-água"""
    o = E_(0, -360, 70, 80, c, 7) + forma("M-90,-280 C-110,-120 -100,0 -70,40 H70 C100,0 110,-120 90,-280 Z", c, f'<path d="M30,-280 L90,-280 V40 L60,40 Z" fill="{esc(c,.18)}"/>', 7)
    if pose == "braco":
        o += forma("M80,-260 L190,-400 L220,-380 L110,-230 Z", c, "", 6)
    else:
        o += forma("M80,-260 L130,-60 L100,-50 L60,-230 Z", c, "", 6)
    o += forma("M-80,-260 L-130,-60 L-100,-50 L-60,-230 Z", c, "", 6)
    o += forma("M-70,40 L-80,300 H-20 L-10,40 Z", c, "", 6) + forma("M10,40 L20,300 H80 L70,40 Z", c, "", 6)
    o += R_(-120, 300, 240, 40, esc(c, .25), 6, 6)
    o += "".join(E_(a, b, 18, 12, esc(c, .15), 0) for a, b in ((-30, -200), (40, -100), (-20, 120), (50, 220)))
    if rachando > 0:
        cr = "M-10,-430 L10,-380 L-20,-330 L15,-260 L-25,-160 L20,-60 L-10,60"
        o += f'<path d="{cr}" stroke="#7affe0" stroke-width="{14*rachando:.0f}" fill="none" opacity=".9"/>' + P_(cr, w=5)
        o += P_("M15,-260 L70,-220 M-25,-160 L-80,-120", w=5)
    return G_(o, x, y, s)


def frasco(x, y, s=1.0, cor="#7affe0", brilho=True):
    o = (f'<circle cx="0" cy="40" r="170" fill="{cor}" opacity=".18"/>' if brilho else "")
    o += forma("M-40,-140 H40 V-40 C130,0 140,150 0,170 C-140,150 -130,0 -40,-40 Z", "#e8f4f8", f'<path d="M-130,40 C-120,150 120,150 130,40 Z" fill="{cor}"/><circle cx="-30" cy="80" r="14" fill="#fff" opacity=".7"/><circle cx="30" cy="110" r="9" fill="#fff" opacity=".7"/>', 8)
    o += R_(-50, -170, 100, 40, "#a8743a", 8, 7) + P_("M-60,-10 C-90,30 -90,80 -70,110", w=8, c="#fff")
    return G_(o, x, y, s)


def rachadura(x, y, s=1.0):
    d = "M0,-200 L30,-120 L-20,-60 L40,10 L-10,80 L30,160 M40,10 L120,40 M-20,-60 L-110,-80"
    return G_(f'<path d="{d}" stroke="#7affe0" stroke-width="26" fill="none" opacity=".6"/>' + P_(d, w=10), x, y, s)


def estacao_espacial(x, y, s=1.0, rot=-8):
    o = R_(-60, -40, 120, 80, "#e8e4dc", 10, 7) + R_(-200, -24, 400, 48, "#c8ccd4", 10, 7)
    o += "".join(R_(xx, -150, 90, 300, "#2a5aa8", 4, 6) + "".join(P_(f"M{xx},{-150+k*60} h90", w=3, c="#8ab8ff") for k in range(1, 5)) for xx in (-330, -230, 140, 240))
    o += R_(-20, -100, 40, 60, "#f2c94c", 6, 5)
    return G_(o, x, y, s, rot)


# ======================= cenários: Dr. Stone (versão nossa) =======================
def terra_clarao(fase=1.0):
    a = R_(-320, -100, 1720, 2100, "#060814", 0, 0) + estrelas(150, 23, 1900)
    t = E_(540, 1100, 520, 520, "#2a6ad0", 8)
    t += '<path d="M200,900 C300,800 420,860 400,980 C380,1100 260,1120 220,1040 Z M600,700 C760,660 900,760 860,900 C820,1000 700,960 640,880 Z M560,1200 C700,1160 820,1260 760,1400 C700,1480 600,1420 580,1320 Z" fill="#4aa04a" stroke="#141418" stroke-width="5"/>'
    t += "".join(nuvem(x, y, .9, "#ffffff", .6) for x, y in ((380, 760), (780, 1040), (420, 1340)))
    r = 60 + 560 * fase
    anel = f'<ellipse cx="540" cy="1100" rx="{r:.0f}" ry="{r*.35:.0f}" fill="none" stroke="#7affe0" stroke-width="40" opacity=".75"/>'
    anel += f'<ellipse cx="540" cy="1100" rx="{r:.0f}" ry="{r*.35:.0f}" fill="none" stroke="#ffffff" stroke-width="10"/>'
    anel += f'<circle cx="540" cy="1100" r="{r*.6:.0f}" fill="#7affe0" opacity="{.12*fase:.2f}"/>'
    return Cen([(a, .05, None), (t, .6, None), (anel, 1, None)], "")


def cidade_floresta():
    a = _gr("#8ad0e8", "#e8f8e0", -100, 1200) + solz(820, 260, 70)
    pr = ""
    for k, (x, w, h) in enumerate(((-260, 220, 900), (20, 180, 700), (260, 240, 1000), (560, 200, 760), (820, 240, 920))):
        pr += R_(x, 1250 - h, w, h, "#8a9088", 0, 7) + "".join(R_(x + 20 + i * 60, 1270 - h + j * 90, 40, 60, "#3a4a3a", 2, 3) for i in range(int(w // 60)) for j in range(int(h // 90) - 1))
        pr += f'<path d="M{x},{1250-h+40} C{x+60},{1250-h+200} {x-20},{1250-h+400} {x+50},{1250}" stroke="#3a8a3a" stroke-width="22" fill="none"/>'
        pr += moita(x + w / 2, 1250 - h + 10, .9, "#4aa04a")
    arv = "".join(arvore(x, 1320, s, "#3f9a3c") for x, s in ((-80, 1.6), (420, 1.3), (980, 1.7), (700, 1.1)))
    ch = R_(-320, 1300, 1720, 800, "#4a8a3a", 0, 0) + capim(1300, "#2f7a2c", 40, 9) + "".join(moita(x, 1420, 1.1, "#3a8a3a", "#f2c94c" if x % 2 else None) for x in (-60, 300, 640, 1000))
    return Cen([(a, .05, None), (pr, .35, None), (arv, .7, None), (ch, 1, None)], "")


def campo_estatuas():
    a = _gr("#a8d8e8", "#f0f4e0", -100, 1200)
    mt = forma("M-320,1100 C0,800 300,850 540,950 C800,820 1100,860 1400,1050 L1400,1300 L-320,1300 Z", "#7aa86a", "", 6)
    st = "".join(G_(estatua(0, 0, s, 0, "braco" if k % 2 else "stand"), x, y) for k, (x, y, s) in enumerate(((-120, 1050, .55), (160, 1020, .5), (420, 1060, .6), (700, 1010, .5), (960, 1050, .55))))
    st += "".join(moita(x, 1080, .7, "#4a9a3a") for x in (40, 560, 860))
    ch = R_(-320, 1280, 1720, 800, "#5a9a4a", 0, 0) + capim(1280, "#3a7a34", 40, 3)
    return Cen([(a, .05, None), (mt, .3, None), (st, .65, None), (ch, 1, None)], "")


def vila_ciencia(t="day"):
    noite = t == "night"
    a = _gr("#7ac0e8", "#f4ecd0", -100, 1200) if not noite else _gr("#0e1426", "#3a3a5a", -100, 1200)
    a += (estrelas(60, 29, 700) + lua(840, 240, 60)) if noite else solz(860, 260, 70)
    mt = forma("M-320,1100 C0,860 400,900 700,980 C900,880 1200,900 1400,1000 L1400,1300 L-320,1300 Z", "#5a8a5a" if not noite else "#2a3a3a", "", 6)
    cab = ""
    for x, s in ((60, 1.0), (420, 1.2), (820, 1.0)):
        cab += G_(forma("M-170,0 L0,-160 L170,0 Z", "#c8a04a", "".join(f'<path d="M{k},-160 L{k*2},0" stroke="#a8802a" stroke-width="6"/>' for k in range(-60, 70, 30)), 7) +
                  R_(-130, 0, 260, 180, "#a8743a", 4, 7) + R_(-40, 60, 80, 120, "#4a2e1a", 6, 6), x, 1010, s)
    torre = R_(600, 780, 40, 420, "#8a5a36", 4, 6) + P_("M620,780 L560,700 M620,780 L680,700", w=8, c="#8a5a36") + E_(620, 700, 40, 26, "#f2c94c", 6)
    fum = "".join(nuvem(470 + k * 20, 760 - k * 90, .5 + k * .15, "#e8e8e8", .55) for k in range(4))
    lab = R_(250, 1180, 220, 30, "#8a5a36", 4, 6) + "".join(G_(frasco(0, 0, .25, c, False), x, 1150) for x, c in ((290, "#7affe0"), (350, "#f2c94c"), (420, "#ff7ac8")))
    ch = R_(-320, 1280, 1720, 800, "#8a6a3a" if not noite else "#3a2e22", 0, 0) + capim(1280, "#6a8a3a", 30, 7) + "".join(E_(x, 1400, 50, 18, "#a88a5a", 4) for x in (100, 500, 900))
    return Cen([(a, .05, None), (mt, .3, None), (cab + torre + fum, .65, None), (lab + ch, 1, None)], "")


def lab_cabana():
    a = R_(-320, -100, 1720, 2100, "#6a4a2a", 0, 0) + "".join(R_(x, -100, 90, 2100, "#7a5a36" if (x // 90) % 2 else "#5e4024", 0, 0) for x in range(-300, 1400, 90))
    jan = R_(700, 220, 280, 220, "#9ad0f0", 10, 8) + P_("M840,220 V440 M700,330 H980", w=6)
    est = R_(-100, 600, 640, 26, "#8a5a36", 4, 6) + R_(-100, 820, 640, 26, "#8a5a36", 4, 6)
    est += "".join(G_(frasco(0, 0, .3, c, False), x, y) for x, y, c in ((0, 545, "#7affe0"), (130, 545, "#f2c94c"), (260, 545, "#ff7ac8"), (60, 765, "#6ad0ff"), (220, 765, "#7affe0"), (380, 765, "#c08aff")))
    mesa = R_(-60, 1140, 760, 60, "#8a5a36", 8, 7) + R_(0, 1200, 40, 230, "#6a4a2a", 4, 6) + R_(620, 1200, 40, 230, "#6a4a2a", 4, 6)
    mesa += G_(frasco(0, 0, .55), 330, 1030) + P_("M450,1100 C520,980 600,1000 640,1080", w=12, c="#c8ccd4")
    fogo = E_(880, 1380, 140, 30, "#4a3a2a", 6) + forma("M800,1380 C780,1280 850,1240 880,1160 C910,1240 980,1280 960,1380 Z", "#ff9a3a", '<path d="M840,1380 C830,1320 870,1290 880,1240 C890,1290 930,1320 920,1380 Z" fill="#ffe07a"/>', 6)
    ch = R_(-320, 1420, 1720, 700, "#4a3020", 0, 0)
    return Cen([(a + jan, .05, None), (est, .4, None), (mesa + fogo, .85, None), (ch, 1, None)], "")


def orbita_iss():
    a = R_(-320, -100, 1720, 2100, "#04060e", 0, 0) + estrelas(160, 31, 1300)
    terra = E_(540, 2300, 1300, 1000, "#2a6ad0", 8) + '<path d="M-200,1500 C100,1380 400,1420 500,1500 C700,1440 900,1460 1300,1560 L1300,2000 L-200,2000 Z" fill="#4aa04a" stroke="#141418" stroke-width="5" opacity=".9"/>'
    terra += '<ellipse cx="540" cy="2300" rx="1330" ry="1030" fill="none" stroke="#8ad0ff" stroke-width="30" opacity=".4"/>'
    iss = estacao_espacial(540, 700, 1.3)
    return Cen([(a, .05, None), (terra, .6, None), (iss, 1, None)], "")


if __name__ == "__main__":
    import subprocess, os
    os.makedirs("/tmp/bg40", exist_ok=True)
    cens = dict(alcatraz_ilha=alcatraz_ilha(), cela=cela(True, .6), cela_noite=cela(True, 1, True), corredor=corredor_celas(), chuveiro=chuveiro_prisao(),
                diretor=sala_diretor(), telhado=telhado_prisao(), baia=baia_noite(), pedras=pedras_flor(),
                avenida=avenida_sp(), avenida_fogo=avenida_sp("day", True, True, .6), russa=cidade_neve_rastro(), cratera=cratera_vista(), museu=museu_meteorito(), obs=observatorio(),
                terra=terra_clarao(.7), cid_flor=cidade_floresta(), estatuas=campo_estatuas(), vila=vila_ciencia(), lab=lab_cabana(), iss=orbita_iss())
    props = [cabeca_falsa(0, 0, 1), colher(0, 0, 1), cortador(0, 0, 1), jangada(0, 0, .6), flor(0, 0, 1), bola_fogo(0, 0, .8), meteorito_ferro(0, 0, .8), telescopio(0, 0, 1), estatua(0, 0, .8, 1), frasco(0, 0, 1), rachadura(0, 0, 1), estacao_espacial(0, 0, .5)]
    for n, c in cens.items():
        open(f"/tmp/bg40/{n}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">{c}</svg>')
    pg = "".join(f'<g transform="translate({(k%4)*270+135},{(k//4)*420+260})">{p}</g>' for k, p in enumerate(props))
    open("/tmp/bg40/zprops.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1300" viewBox="0 0 1080 1300"><rect width="1080" height="1300" fill="#888"/>{pg}</svg>')
    print("ok")
