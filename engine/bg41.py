"""Cenários e objetos novos (29/12, tarde) — desenhos ORIGINAIS, em camadas (Cen).
Filme em Minutos (Superman 2025 — versão NOSSA): fortaleza de gelo, torre do bilionário, universo de bolso roxo com
cristais verdes, cidade com buraco negro no céu, redação do jornal. Objetos: cápsula, holograma dos pais, cristal verde,
jornal com manchete, multidão com placas.
ImaginaSó (tsunami de 1755): Lisboa antiga tremendo, oceano com a onda, vila colonial na praia (água subindo em fases),
praia moderna com prédios e a onda chegando, mapa do Atlântico com a seta, vulcão numa ilha à noite.
Objetos: carta antiga, guarda-sol, onda.
Studio Anime Flash (One Piece — versão NOSSA): mar com navio pirata (bandeira do sol sorrindo, nossa), navio cinza do
governo, ilha com castelo de telhados e nuvens, céu do sol radiante, vila do porto. Objetos: fruta dourada (nossa),
tambor, punho gigante."""
import math, random
import bg40 as _b40
globals().update({k: v for k, v in vars(_b40).items() if not k.startswith('__')})
from bichos import OL, P_, E_, G_, forma, esc, cla

W, H = 1080, 1920
_T = lambda x, y, t, fs=40, c="#2b2833", a="middle", w=800: f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Poppins" font-weight="{w}" font-size="{fs}" fill="{c}">{t}</text>'


def _onda_g(x0, x1, y, alt, c="#2a7ab8", espuma="#e8f6ff", seed=1):
    """parede de água com crista enrolada (vai da esquerda pra direita)."""
    d = f"M{x0},{y} C{x0+200},{y-alt*.3} {x1-420},{y-alt} {x1-160},{y-alt} C{x1-40},{y-alt} {x1+40},{y-alt*.7} {x1-60},{y-alt*.55} C{x1-120},{y-alt*.5} {x1-110},{y-alt*.35} {x1-40},{y-alt*.3} L{x1+80},{y} Z"
    o = forma(d, c, f'<path d="M{x0},{y-alt*.25} C{x0+300},{y-alt*.5} {x1-300},{y-alt*.8} {x1},{y-alt*.45} L{x1+80},{y} H{x0} Z" fill="{esc(c,.25)}"/>', 8)
    r = random.Random(seed)
    o += P_(f"M{x1-420},{y-alt*.96} C{x1-250},{y-alt*1.04} {x1-60},{y-alt*.95} {x1-60},{y-alt*.6}", w=22, c=espuma)
    o += "".join(E_(x1 - 120 + r.uniform(-260, 60), y - alt * r.uniform(.6, 1.05), r.uniform(10, 22), r.uniform(8, 16), espuma, 0) for _ in range(14))
    o += "".join(P_(f"M{x0+k*140},{y-alt*.2-k*8} q40,-18 80,0", w=6, c="#bfe6ff", x='opacity=".7"') for k in range(int((x1 - x0) / 140)))
    return o


def _palmeira(x, y, s=1.0):
    o = P_("M0,0 q24,-200 -10,-380", w=24, c="#8a5a36") + P_("M0,0 q24,-200 -10,-380", w=12, c="#b07a46")
    o += "".join(G_(forma("M0,0 C40,-30 140,-30 200,20 C140,0 60,0 0,0 Z", "#3f9a4a", '<path d="M10,-6 C70,-20 130,-10 190,16" stroke="#2a6a32" stroke-width="5" fill="none"/>', 5), -10, -380, 1, a) for a in (-160, -120, -60, -20, 20, 200))
    o += E_(-10, -372, 22, 18, "#6a4a22", 4) + E_(12, -366, 20, 16, "#6a4a22", 4)
    return G_(o, x, y, s)


# ======================= objetos: Superman (nosso) =======================
def capsula(x, y, s=1.0, rot=-20, t=0.0):
    fogo = forma(f"M-60,60 C-40,{150+math.sin(t*20)*20} 40,{150+math.cos(t*20)*20} 60,60 Z", "#ffb03a", '<path d="M-30,60 C-20,120 20,120 30,60 Z" fill="#fff3b8"/>', 5)
    o = fogo + forma("M-80,60 C-90,-60 -50,-150 0,-170 C50,-150 90,-60 80,60 Z", "#e8eef6", '<path d="M30,-150 C70,-90 80,-20 76,58 H40 Z" fill="#b8c6d8"/>', 8)
    o += E_(0, -60, 40, 46, "#6ad0ff", 6) + E_(-12, -74, 12, 16, "#fff", 0) + R_(-84, 40, 168, 28, "#f2c94c", 10, 6)
    return G_(o, x, y, s, rot)


def holo_pais(x, y, s=1.0, cor="#7ae8ff", t=0.0):
    fl = .82 + .12 * math.sin(t * 9)
    def sil(dx, mulher):
        corpo = forma(f"M{dx-115},0 C{dx-115},-170 {dx-80},-245 {dx},-255 C{dx+80},-245 {dx+115},-170 {dx+115},0 Z", cor, f'<path d="M{dx+30},-250 C{dx+90},-230 {dx+115},-160 {dx+115},0 H{dx+50} Z" fill="#3ab0d8" opacity=".5"/>', 7)
        cab = (forma(f"M{dx-78},-330 C{dx-90},-440 {dx+90},-440 {dx+78},-330 L{dx+90},-230 L{dx-90},-230 Z", "#bff4ff", "", 6) if mulher else forma(f"M{dx-70},-360 C{dx-70},-440 {dx+70},-440 {dx+70},-360 Z", "#bff4ff", "", 6))
        rosto = E_(dx, -330, 60, 70, "#d8faff", 7) + E_(dx - 22, -336, 9, 11, "#1e6a9a", 0) + E_(dx + 22, -336, 9, 11, "#1e6a9a", 0) + P_(f"M{dx-18},-296 q18,8 36,0", w=5, c="#1e6a9a")
        gola = forma(f"M{dx-60},-245 L{dx},-170 L{dx+60},-245 Z", "#f2c94c", "", 5)
        return cab + corpo + gola + rosto
    base = E_(0, 30, 280, 44, "#3a4a6a", 7) + E_(0, 22, 230, 28, cor, 0, e='opacity=".9"')
    raio = f'<path d="M-230,20 L-300,-560 L300,-560 L230,20 Z" fill="{cor}" opacity=".22"/>'
    lin = "".join(P_(f"M-250,{-k*46} H250", w=4, c="#ffffff", x='opacity=".3"') for k in range(12))
    return G_(raio + f'<g opacity="{fl:.2f}">' + sil(-120, True) + sil(120, False) + '</g>' + lin + base, x, y + 250 * s, s)


def cristal_verde(x, y, s=1.0, rot=0):
    o = forma("M0,-160 L60,-40 L40,120 L-40,120 L-60,-40 Z", "#4aff8a", '<path d="M0,-160 L60,-40 L40,120 L10,120 Z" fill="#1eb85a"/><path d="M-20,-90 L-36,40" stroke="#d8ffe8" stroke-width="10" stroke-linecap="round"/>', 7)
    return '<g opacity=".35">' + G_(E_(0, 0, 160, 200, "#4aff8a", 0), x, y, s) + '</g>' + G_(o, x, y, s, rot)


def jornal(x, y, s=1.0, titulo="LEX PRESO!", rot=-6):
    o = R_(-260, -320, 520, 640, "#f4f0e4", 6, 8) + R_(-230, -290, 460, 70, "#2b2833", 4, 0)
    o += _T(0, -240, "DIÁRIO DA CIDADE", 40, "#f4f0e4") + _T(0, -140, titulo, 64, "#d23b3b", w=900)
    o += R_(-230, -100, 220, 180, "#a8b4c8", 6, 5) + "".join(R_(10, -100 + k * 34, 220, 14, "#9a968c", 4, 0) for k in range(6))
    o += "".join(R_(-230, 110 + k * 34, 460, 14, "#9a968c", 4, 0) for k in range(5))
    return G_(o, x, y, s, rot)


def multidao(x, y, s=1.0, t=0.0, placas=("FORA!", "MENTIROSO", "?!")):
    r = random.Random(7); o = ""
    cores = ["#e5484d", "#3a8ad8", "#f2c94c", "#5ad07a", "#b07aff", "#f28a2a", "#6ad0ff"]
    for k in range(13):
        dx = -600 + k * 100 + r.uniform(-20, 20); pul = abs(math.sin(t * 6 + k)) * 18
        o += E_(dx, -60 - pul, 60, 90, cores[k % 7], 6) + E_(dx, -180 - pul, 44, 46, r.choice(("#f2d0b4", "#c88a5a", "#8a5a3a", "#e8bc96")), 6)
    for k, p in enumerate(placas):
        dx = -380 + k * 380; sob = abs(math.sin(t * 5 + k * 2)) * 30
        o += P_(f"M{dx},{-120-sob} V{-330-sob}", w=12, c="#8a5a36") + R_(dx - 150, -460 - sob, 300, 140, "#f4f0e4", 10, 7) + _T(dx, -372 - sob, p, 54, "#d23b3b", w=900)
    return G_(o, x, y, s)


def fortaleza_gelo():
    a = _gr("#0e2a4a", "#6ad0ff", -100, 1500, "#2a6a9a")
    fu = "".join(forma(f"M{x},1500 L{x+w*.5},{1500-h} L{x+w},1500 Z", c, f'<path d="M{x+w*.5},{1500-h} L{x+w},1500 H{x+w*.6} Z" fill="#ffffff" opacity=".25"/>', 6)
                 for x, w, h, c in ((-260, 260, 1200, "#8ad8f8"), (-60, 220, 900, "#aee6ff"), (120, 260, 1400, "#7ac8f0"), (720, 240, 1000, "#8ad8f8"), (900, 260, 1350, "#aee6ff"), (1080, 220, 880, "#7ac8f0")))
    meio = "".join(forma(f"M{x},1500 L{x+w*.5},{1500-h} L{x+w},1500 Z", "#d8f4ff", f'<path d="M{x+w*.5},{1500-h} L{x+w},1500 H{x+w*.55} Z" fill="#8ad0f0"/>', 6)
                   for x, w, h in ((40, 160, 600), (300, 120, 420), (660, 140, 520), (860, 170, 700)))
    luz = '<path d="M440,-100 L640,-100 L900,1500 L180,1500 Z" fill="#e8fbff" opacity=".18"/>'
    ch = R_(-320, 1470, 1720, 600, "#cfefff", 0, 0) + "".join(P_(f"M{x},1500 l90,{60+x%90}", w=5, c="#9ad8f4") for x in range(-300, 1400, 160))
    return Cen([(a, .05, None), (fu + luz, .3, None), (meio, .65, None), (ch, 1, None)], "")


def torre_lex(noite=False):
    a = (_gr("#141a48", "#6a4a92") + estrelas(60, 3, 900)) if noite else _gr("#48aef2", "#dcf4ff", -100, 1300)
    cid = _linha(4, ["#4a4a90", "#5a4a8a"] if noite else ["#7fb4f5", "#a98af0", "#78d0b4", "#f7cb6a"], 1100, 300, 800, noite)
    jan = "".join(R_(x, -100, 26, 1300, "#2b2833", 0, 0) for x in range(-300, 1400, 300)) + R_(-320, 1100, 1720, 40, "#2b2833", 0, 0)
    mesa = R_(140, 1240, 800, 70, "#2b2833", 10, 7) + R_(180, 1310, 40, 180, "#2b2833", 4, 6) + R_(860, 1310, 40, 180, "#2b2833", 4, 6)
    mesa += "".join(R_(x, 1100, 200, 130, "#1e2a3a", 8, 6) + R_(x + 14, 1112, 172, 100, "#3ae88a" if k == 1 else "#6ad0ff", 4, 0) for k, x in enumerate((180, 440, 700)))
    mesa += _T(540, 1180, "LEX", 40, "#141418")
    ch = R_(-320, 1480, 1720, 600, "#e8e4dc", 0, 0) + "".join(P_(f"M{x},1480 l-60,500", w=4, c="#c8c4bc") for x in range(-300, 1500, 180))
    return Cen([(a, .05, None), (cid, .3, None), (jan, .6, None), (mesa + ch, 1, None)], "")


def universo_bolso():
    a = _gr("#14062a", "#4a1a6a", -100, 2000, "#2a0e4a")
    r = random.Random(11)
    cub = "".join(G_(R_(-50, -50, 100, 100, r.choice(("#6a3a9a", "#8a4ab8", "#3a2a6a")), 10, 6), r.uniform(-200, 1280), r.uniform(0, 1300), r.uniform(.5, 1.6), r.uniform(0, 90)) for _ in range(16))
    esp = "".join(P_(f"M540,700 m{-k*120},0 a{k*120},{k*70} 0 1,0 {k*240},0", w=6, c="#c08aff", x='opacity=".35"') for k in range(1, 8))
    cri = cristal_verde(150, 1300, .9, -12) + cristal_verde(930, 1300, 1.0, 10) + cristal_verde(540, 1380, .6, 0)
    cela = "".join(R_(x, 600, 18, 900, "#2b2833", 6, 4) for x in range(260, 840, 80)) + R_(240, 580, 620, 30, "#2b2833", 6, 4)
    ch = forma("M-320,1480 C200,1430 880,1430 1400,1480 V2100 H-320 Z", "#2a1a4a", "", 6)
    return Cen([(a, .05, None), (esp + cub, .3, None), (cri + ch, 1, None)], cela)


def buraco_negro_cidade(raio=320):
    a = _gr("#1e0e2a", "#8a4a6a", -100, 1400, "#4a1a4a")
    bn = "".join(f'<ellipse cx="540" cy="520" rx="{raio*(1.9-k*.25):.0f}" ry="{raio*(.9-k*.1):.0f}" fill="none" stroke="{c}" stroke-width="{26-k*3}" opacity="{.35+k*.08:.2f}"/>' for k, c in enumerate(("#ff9a3a", "#ffb86a", "#ffd88a", "#ffefc0", "#fff")))
    bn += E_(540, 520, raio * .62, raio * .62, "#050208", 8)
    r = random.Random(5)
    deb = "".join(G_(R_(-30, -20, 60, 40, r.choice(("#7a7a8a", "#5a5a6a", "#e5484d")), 4, 4), r.uniform(0, 1080), r.uniform(300, 1000), 1, r.uniform(0, 90)) for _ in range(14))
    cid = _linha(6, ["#3a2a4a", "#4a3a5a", "#2a2a3a"], 1380, 300, 760, True)
    ch = R_(-320, 1380, 1720, 800, "#3a3448", 0, 0) + "".join(f'<path d="M{x},1600 h160 l-14,24 h-160 Z" fill="#ffe07a"/>' for x in range(-260, 1400, 320))
    return Cen([(a + bn, .05, None), (deb, .3, None), (cid, .6, None), (ch, 1, None)], "")


def redacao():
    a = R_(-320, -100, 1720, 1700, "#e8dcc8", 0, 0) + "".join(R_(x, 200, 220, 300, "#bfe9fa", 6, 6) + P_(f"M{x+110},200 V500 M{x},350 H{x+220}", w=5) for x in (-120, 200, 520, 840))
    rel = E_(540, 120, 70, 70, "#f4f0e4", 6) + P_("M540,120 V76 M540,120 L572,140", w=6)
    meio = "".join(R_(x, 1150, 300, 50, "#a8663a", 6, 6) + R_(x + 60, 1020, 180, 130, "#2b2833", 8, 6) + R_(x + 72, 1032, 156, 100, "#6ad0ff", 4, 0) + "".join(R_(x + 30 + j * 80, 1100, 50, 50, "#f4f0e4", 2, 3) for j in range(1)) for x in (-200, 400, 1000))
    meio += _T(540, 800, "DIÁRIO DA CIDADE", 64, "#2b2833")
    ch = R_(-320, 1470, 1720, 600, "#8a6a4a", 0, 0) + "".join(P_(f"M-320,{1520+k*80} H1400", w=4, c="#6a4a32") for k in range(6))
    return Cen([(a + rel, .1, None), (meio, .6, None), (ch, 1, None)], "")


# ======================= objetos/cenários: tsunami de 1755 =======================
def carta_antiga(x, y, s=1.0, rot=-5):
    o = forma("M-240,-320 H240 C260,-300 260,-280 240,-260 V300 C260,320 240,340 220,330 H-240 C-260,320 -260,300 -240,280 Z", "#f0dcb0", '<path d="M150,-320 H240 V330 H180 Z" fill="#dcc088"/>', 7)
    o += _T(0, -230, "1756", 56, "#6a3a1a", w=900)
    o += "".join(P_(f"M-190,{-160+k*52} q60,-10 120,0 t120,0 t110,0", w=5, c="#8a5a3a") for k in range(9))
    o += E_(150, 270, 46, 46, "#b8302a", 5) + _T(150, 284, "PE", 30, "#f4d8a8")
    return G_(o, x, y, s, rot)


def guarda_sol(x, y, s=1.0, rot=0, c="#e5484d", c2="#fff"):
    o = P_("M0,0 V320", w=12, c="#8a5a36")
    o += "".join(forma(f"M0,0 L{-240+k*80},90 C{-220+k*80},70 {-180+k*80},70 {-160+k*80},90 Z", c if k % 2 else c2, "", 5) for k in range(6))
    o += forma("M-240,90 C-180,-80 180,-80 240,90 Z", "none", "", 6)
    return G_(o, x, y, s, rot)


def onda(x, y, s=1.0, t=0.0, alt=700):
    b = math.sin(t * 4) * 12
    return G_(_onda_g(-600, 500, 0, alt + b), x, y, s)


def lisboa_1755(treme=True):
    a = _gr("#8a5a4a", "#e8b88a", -100, 1300, "#c87a5a")
    fum = "".join(E_(x, y, 160, 90, "#6a5a5a", 0, e='opacity=".45"') for x, y in ((200, 500), (420, 420), (820, 520), (700, 380)))
    cas = ""
    for k, x in enumerate(range(-200, 1300, 170)):
        h = 260 + (k * 53) % 200; inc = (-6 if k % 2 else 5) if treme else 0
        cas += G_(R_(-70, -h, 140, h, ("#f0d8b0", "#e8c08a", "#f4e4c8", "#d8a878")[k % 4], 0, 6) + forma(f"M-84,{-h} L0,{-h-70} L84,{-h} Z", "#c8604a", "", 6)
                  + "".join(R_(-44 + j * 52, -h + 50 + i * 80, 36, 50, "#3a2a22", 4, 4) for j in range(2) for i in range(max(1, h // 120))), x, 1180, 1, inc)
    igr = R_(380, 520, 320, 660, "#f4e8d0", 0, 7) + R_(380, 380, 100, 200, "#f4e8d0", 0, 7) + R_(600, 380, 100, 200, "#f4e8d0", 0, 7)
    igr += forma("M370,380 L430,300 L490,380 Z M590,380 L650,300 L710,380 Z", "#8a8478", "", 6) + E_(540, 700, 60, 80, "#3a2a22", 6) + R_(500, 980, 80, 200, "#5a3a22", 6, 6)
    igr += P_("M420,620 l40,90 l-30,60 l50,110", w=8, c="#2b2833") if treme else ""
    rio = R_(-320, 1180, 1720, 300, "#3a7ab0", 0, 0) + _ondas(1200, 1460, "#8ac8ee", 3, 20, .8)
    ch = R_(-320, 1460, 1720, 600, "#b89a7a", 0, 0) + "".join(E_(x, 1520 + (x % 50), 40, 16, "#8a7a6a", 4) for x in range(-200, 1300, 140))
    return Cen([(a + fum, .05, None), (cas, .4, None), (igr, .6, None), (rio + ch, 1, None)], "")


def oceano_onda(alt=600, t="day"):
    a = _gr("#4a7ab8", "#c8e4f4", -100, 1100) if t == "day" else _gr("#14243a", "#3a5a7a", -100, 1100)
    nv = nuvem(220, 320, 1.0, "#e8f0f8") + nuvem(800, 260, .8, "#e8f0f8")
    mar = R_(-320, 900, 1720, 1200, "#1e5a8a", 0, 0) + _ondas(920, 1900, "#6aa8d8", 9, 40, .7)
    on = _onda_g(-300, 900, 1500, alt)
    return Cen([(a, .05, None), (nv, .2, "nuvem"), (mar, .5, None), (on, 1, None)], "")


def vila_1755(agua=0.0):
    a = _gr("#6ab8ee", "#f4e8c8", -100, 1200)
    mar = R_(-320, 860, 1720, 300, "#2a8ab8", 0, 0) + _ondas(880, 1140, "#8ad0f0", 5, 18, .8)
    pal = _palmeira(60, 1200, 1.0) + _palmeira(980, 1200, 1.1) + _palmeira(660, 1210, .8)
    cas = "".join(R_(x, 1000, 170, 200, c, 0, 6) + forma(f"M{x-14},1000 L{x+85},930 L{x+184},1000 Z", "#c8604a", "", 6) + R_(x + 60, 1100, 50, 100, "#5a3a22", 4, 5) for x, c in ((140, "#f4e8d0"), (330, "#f0d8a0"), (560, "#f4e8d0")))
    igr = R_(720, 800, 220, 400, "#f8f4ec", 0, 7) + forma("M700,800 L830,700 L960,800 Z", "#c8604a", "", 6) + R_(800, 640, 60, 110, "#f8f4ec", 0, 6) + P_("M830,610 V650 M812,628 H848", w=7) + R_(800, 1080, 60, 120, "#5a3a22", 4, 5)
    areia = R_(-320, 1200, 1720, 900, "#f0d8a0", 0, 0) + "".join(E_(x, 1300 + (x * 7) % 300, 30, 10, "#d8b878", 0) for x in range(-300, 1400, 110))
    fr = ""
    if agua > 0:
        ya = 1490 - 520 * agua
        fr = forma(f"M-320,{ya} " + " ".join(f"q60,-24 120,0" for _ in range(15)) + " V2100 H-320 Z", "#2a7ab8", f'<path d="M-320,{ya+30} H1400" stroke="#bfe6ff" stroke-width="10" opacity=".7"/>', 7).replace('fill="#2a7ab8"', 'fill="#2a7ab8" fill-opacity=".82"')
    return Cen([(a, .05, None), (mar, .3, None), (pal + cas + igr, .7, None), (areia, 1, None)], fr)


def boa_viagem(onda_alt=0, t="day"):
    a = _gr("#48aef2", "#dcf4ff", -100, 1100) + solz(860, 260, 70) if t == "day" else _gr("#3a3a5a", "#8a8aa8", -100, 1100)
    pr = "".join(predio(x, w, h, c, 1000, False, k) for k, (x, w, h, c) in enumerate(((-260, 200, 620, "#f4f0e4"), (-40, 170, 760, "#a8c8e8"), (150, 210, 540, "#f2c98a"), (380, 180, 820, "#e8e4dc"), (580, 200, 600, "#a8d8c8"), (800, 190, 720, "#f4e4c8"), (1010, 220, 560, "#c8c8e8"))))
    cal = R_(-320, 990, 1720, 60, "#e8d8c0", 0, 0) + "".join(R_(x, 990, 40, 60, "#c8604a", 0, 0) for x in range(-300, 1400, 80))
    cal += "".join(_palmeira(x, 1000, .8) for x in (-100, 360, 820, 1200))
    areia = R_(-320, 1050, 1720, 1000, "#f4dca8", 0, 0) + guarda_sol(160, 1180, .7) + guarda_sol(880, 1200, .7, 0, "#3a8ad8") + guarda_sol(560, 1260, .55, 0, "#f2c94c", "#5ad07a")
    mar = R_(-320, 1520, 1720, 600, "#2a9ad8", 0, 0) + _ondas(1540, 1900, "#bfe6ff", 6, 22, .8)
    fr = _onda_g(-300, 1000, 1960, onda_alt) if onda_alt else ""
    return Cen([(a, .05, None), (pr, .35, None), (cal, .6, None), (areia + mar, 1, None)], fr)


def mapa_atlantico(seta=1.0):
    a = R_(-320, -100, 1720, 2200, "#2a6a9a", 0, 0) + "".join(P_(f"M-320,{y} H1400", w=2, c="#4a8ac0") for y in range(0, 2000, 120)) + "".join(P_(f"M{x},-100 V2100", w=2, c="#4a8ac0") for x in range(-300, 1400, 120))
    terra = forma("M640,200 C720,160 860,180 900,260 C940,340 880,420 860,520 C840,600 760,620 700,560 C660,500 680,420 640,360 C600,300 600,240 640,200 Z", "#e8c88a", "", 7)
    terra += G_(forma("M-200,900 C-40,820 200,860 300,980 C380,1080 360,1220 300,1360 C240,1520 160,1700 60,1800 C-40,1700 -120,1500 -200,1400 Z", "#8ad07a", "", 7), 160, 0)
    terra += _T(780, 330, "PORTUGAL", 40, "#6a3a1a") + _T(240, 1200, "BRASIL", 64, "#2a5a2a", w=900)
    terra += E_(700, 440, 22, 22, "#d23b3b", 5) + E_(290, 1040, 22, 22, "#f2c94c", 5) + _T(330, 1000, "PE", 36, "#fff", "start")
    x1, y1 = 700 + (310 - 700) * seta, 440 + (1030 - 440) * seta
    s = P_(f"M700,440 Q640,760 {x1:.0f},{y1:.0f}", w=18, c="#fff", x='stroke-dasharray="40 24"') if seta > 0 else ""
    return Cen([(a, .05, None), (terra + s, 1, None)], "")


def vulcao_ilha():
    a = _gr("#1a0e1e", "#6a2a2a", -100, 1300, "#3a1220") + estrelas(40, 8, 600)
    v = forma("M100,1150 L440,520 C500,480 580,480 640,520 L980,1150 Z", "#3a2a2a", '<path d="M540,520 L980,1150 H700 Z" fill="#2a1e1e"/>', 8)
    v += forma("M470,520 C500,440 580,440 610,520 C600,700 620,900 680,1150 L620,1150 C560,900 520,700 470,520 Z", "#ff6a2a", '<path d="M520,520 C540,700 560,900 600,1150 H640 C600,900 580,700 560,520 Z" fill="#ffd34a"/>', 0)
    fum = "".join(E_(540 + dx, 400 - k * 110, 120 + k * 30, 80 + k * 20, "#4a3a3a", 0, e=f'opacity="{.7-k*.1:.2f}"') for k, dx in enumerate((0, -40, 50, -20, 30)))
    mar = R_(-320, 1150, 1720, 900, "#141a2a", 0, 0) + _ondas(1170, 1900, "#ff8a4a", 12, 24, .35)
    return Cen([(a, .05, None), (fum, .25, None), (v, .6, None), (mar, 1, None)], "")


# ======================= One Piece (nosso) =======================
def fruta_dourada(x, y, s=1.0, rot=0, brilho=False):
    o = ('<g opacity=".5">' + "".join(f'<circle r="{r}" fill="#ffe07a" opacity="{o_}"/>' for r, o_ in ((260, .15), (200, .2))) + '</g>') if brilho else ""
    o += E_(0, 20, 150, 140, "#f2b83a", 8) + f'<path d="M-130,30 C-90,110 90,110 130,30" fill="#d8902a"/>'
    o += "".join(P_(f"M{a},{-80+abs(a)*.2:.0f} q30,40 0,80 q-30,40 0,80", w=8, c="#e86a2a") for a in (-80, -20, 40, 100))
    o += E_(-50, -50, 30, 22, "#fff3b8", 0) + P_("M0,-120 q10,-50 50,-60", w=12, c="#5a3a22") + forma("M40,-170 C90,-200 140,-170 130,-140 C100,-130 60,-140 40,-170 Z", "#5ad07a", "", 6)
    return G_(o, x, y, s, rot)


def tambor(x, y, s=1.0, t=0.0):
    p = 1 + .08 * abs(math.sin(t * 8))
    o = R_(-170, -120, 340, 240, "#c8503a", 20, 8) + E_(0, -120, 170, 46, "#f4e8d0", 8) + "".join(P_(f"M{-150+k*60},-100 L{-120+k*60},110", w=6, c="#f2c94c") for k in range(6))
    o += P_("M-200,-260 L-60,-150 M200,-260 L60,-150", w=16, c="#8a5a36")
    ond = "".join(P_(f"M{-220-k*40},{-200} q-30,60 0,120 M{220+k*40},-200 q30,60 0,120", w=8, c="#ffe07a", x=f'opacity="{.8-k*.25:.2f}"') for k in range(3))
    return G_(G_(o + ond, 0, 0, p), x, y, s)


def punho_gigante(x, y, s=1.0, rot=0, c="#f2d0b4"):
    o = forma("M-200,-150 C-120,-220 140,-220 200,-140 C250,-60 240,100 160,160 C60,220 -120,210 -190,130 C-250,60 -250,-80 -200,-150 Z", c, f'<path d="M60,-200 C180,-180 240,-60 200,120 C150,190 80,200 40,190 Z" fill="{esc(c,.2)}"/>', 9)
    o += "".join(P_(f"M{-150+k*85},-170 C{-170+k*85},-100 {-170+k*85},-40 {-140+k*85},0", w=8) for k in range(4))
    o += P_("M-480,-60 L-260,-40 M-480,60 L-260,40 M-440,0 L-260,0", w=14, c="#fff", x='opacity=".7"')
    return G_(o, x, y, s, rot)


def _navio(x, y, s, casco="#8a5a36", vela="#f4f0e4", bandeira="sol", t=0.0):
    b = math.sin(t * 2.5) * 6
    o = forma("M-360,0 L360,0 L300,140 L-300,140 Z", casco, f'<path d="M-360,0 H360 V30 H-360 Z" fill="{esc(casco,.3)}"/>', 8)
    o += "".join(E_(-220 + k * 110, 70, 22, 22, "#2b2833", 5) for k in range(5))
    o += P_("M-40,0 V-520 M160,0 V-380", w=16, c="#5a3a22")
    o += forma("M-40,-500 C60,-460 70,-260 -40,-140 Z", vela, "", 7) + forma("M-40,-500 C-150,-460 -160,-260 -40,-140 Z", vela, "", 7)
    o += forma("M160,-360 C240,-330 240,-200 160,-130 Z", vela, "", 6)
    if bandeira == "sol":
        o += R_(-40, -620, 150, 100, "#2b2833", 4, 6) + E_(35, -570, 30, 30, "#f2c94c", 4) + "".join(P_(f"M{35+44*math.cos(a):.0f},{-570+44*math.sin(a):.0f} l{14*math.cos(a):.0f},{14*math.sin(a):.0f}", w=5, c="#f2c94c") for a in [k * .785 for k in range(8)]) + P_("M22,-566 q13,12 26,0", w=4)
    else:
        o += R_(-40, -620, 150, 100, "#e8ecf4", 4, 6) + R_(-40, -585, 150, 30, "#3a6ab8", 0, 0)
    return G_(o, x, y + b, s)


def mar_pirata(t="day", tt=0.0):
    a = _gr("#3a9ae8", "#d8f0ff", -100, 1100) + solz(820, 280, 80) if t == "day" else _gr("#e86a3a", "#ffd89a", -100, 1100, "#ff9a6a") + solz(540, 900, 110, "#ffd08a")
    nv = nuvem(200, 300, 1.1) + nuvem(760, 480, .8)
    mar = R_(-320, 1000, 1720, 1100, "#1e7ab8", 0, 0) + _ondas(1020, 1900, "#8ad0f0", 2, 40, .8)
    nav = _navio(560, 1260, 1.1, t=tt)
    return Cen([(a, .05, None), (nv, .2, "nuvem"), (mar, .6, None), (nav, 1, None)], "")


def navio_governo():
    a = _gr("#5a6a7a", "#c8d0d8", -100, 1100)
    nv = nuvem(220, 340, 1.0, "#c8ccd4") + nuvem(820, 260, .9, "#c8ccd4")
    mar = R_(-320, 1000, 1720, 1100, "#2a4a6a", 0, 0) + _ondas(1020, 1900, "#6a8aa8", 7, 40, .8)
    nav = _navio(540, 1250, 1.3, "#6a707c", "#e8ecf4", "gov") + G_(R_(-90, -60, 180, 120, "#3a3a44", 10, 7) + _T(0, 16, "SECRETO", 34, "#f2c94c"), 540, 1180, .9)
    return Cen([(a, .05, None), (nv, .2, "nuvem"), (mar, .6, None), (nav, 1, None)], "")


def ilha_wano(t="day"):
    a = _gr("#e86a8a", "#ffe0c8", -100, 1200, "#ff9a9a") if t == "day" else _gr("#1e1430", "#6a2a4a", -100, 1200)
    nv = "".join(nuvem(x, y, s, "#fff0f4", .9) for x, y, s in ((160, 300, 1.2), (900, 220, 1.0), (520, 520, .7)))
    mon = forma("M-300,1100 L200,480 L540,900 L840,420 L1380,1100 Z", "#8a6a9a", '<path d="M200,480 L260,560 L160,560 Z M840,420 L900,500 L790,500 Z" fill="#fff"/>', 6)
    cas = ""
    for k, (w, h) in enumerate(((420, 120), (340, 110), (260, 100), (180, 90))):
        yy = 1150 - k * 150
        cas += R_(540 - w / 2 + 40, yy - h, w - 80, h, "#f4e8d0", 0, 6) + forma(f"M{540-w/2-30},{yy-h} L{540+w/2+30},{yy-h} L{540+w/2-30},{yy-h-50} L{540-w/2+30},{yy-h-50} Z", "#3a2a4a", "", 6)
    cas += "".join(G_(forma("M0,0 C-40,-40 -30,-90 0,-80 C30,-90 40,-40 0,0 Z", "#ff9ac8", "", 4), x, y, 1.0) for x, y in ((160, 1120), (220, 1080), (880, 1120), (930, 1060), (120, 1160)))
    mar = R_(-320, 1200, 1720, 900, "#3a5a9a", 0, 0) + _ondas(1220, 1900, "#ffc8d8", 4, 30, .6)
    return Cen([(a, .05, None), (nv, .2, "nuvem"), (mon, .35, None), (cas, .7, None), (mar, 1, None)], "")


def ceu_sol():
    a = _gr("#ff9a3a", "#fff3c8", -100, 2000, "#ffc86a")
    rai = "".join(f'<path d="M540,800 L{540+1600*math.cos(k*.3927-.1):.0f},{800+1600*math.sin(k*.3927-.1):.0f} L{540+1600*math.cos(k*.3927+.1):.0f},{800+1600*math.sin(k*.3927+.1):.0f} Z" fill="#fff8d8" opacity=".35"/>' for k in range(16))
    sol = solz(540, 800, 200, "#ffe07a")
    nv = "".join(nuvem(x, y, s, "#ffffff", .95) for x, y, s in ((120, 1300, 1.6), (900, 1280, 1.5), (520, 1450, 1.8)))
    ch = forma("M-320,1490 C200,1440 880,1440 1400,1490 V2100 H-320 Z", "#ffffff", '<path d="M-320,1560 C200,1520 880,1520 1400,1560 V2100 H-320 Z" fill="#e8f0ff"/>', 6)
    return Cen([(a + rai, .05, None), (sol, .2, None), (nv, .6, "nuvem"), (ch, 1, None)], "")


def vila_porto():
    a = _gr("#48aef2", "#dcf4ff", -100, 1100) + solz(200, 260, 70)
    mar = R_(-320, 900, 1720, 300, "#2a8ab8", 0, 0) + _ondas(920, 1180, "#8ad0f0", 3, 16, .8) + _navio(820, 1040, .45)
    cas = R_(-100, 760, 700, 500, "#e8a86a", 0, 7) + forma("M-140,760 L250,600 L640,760 Z", "#8a3a2a", "", 7) + R_(30, 900, 160, 140, "#bfe9fa", 6, 6) + R_(380, 980, 140, 280, "#5a3a22", 6, 6)
    cas += R_(120, 800, 360, 80, "#2b2833", 8, 6) + _T(300, 856, "BAR DO PORTO", 40, "#ffe07a")
    ch = R_(-320, 1260, 1720, 900, "#c8a878", 0, 0) + "".join(R_(x, 1260 + (x % 3) * 60, 200, 40, "#a8865a", 4, 4) for x in range(-300, 1400, 230))
    ch += R_(700, 1280, 90, 120, "#8a5a36", 8, 6) + R_(820, 1300, 90, 100, "#8a5a36", 8, 6)
    return Cen([(a, .05, None), (mar, .35, None), (cas, .7, None), (ch, 1, None)], "")
