"""Cenários novos (26/12, tarde): mercadinho de bairro (Sakamoto Days — fachada nossa), orla alagada com nível do mar,
Cristo no morro cercado de mar, cidade dos bichos com o muro de clima (gelo x deserto) e mercado escondido de répteis
(Zootopia 2 — versão nossa). Desenhos ORIGINAIS, em camadas (Cen)."""
import math, random
import bg34 as _b34
globals().update({k: v for k, v in vars(_b34).items() if not k.startswith('__')})
from bichos import OL, P_, E_, G_, forma, esc, cla

W, H = 1080, 1920


def _agua(y, c1="#2a8ad8", c2="#1a5aa8", ondas=True, seed=1):
    r = random.Random(seed)
    o = _gr(c1, c2, y, 2100) + P_(f"M-300,{y} H1400", w=6, c="#d8f6ff")
    if ondas:
        o += "".join(f'<path d="M{r.randint(-100,1100)},{r.randint(y+30,1900)} q24,-14 48,0 q24,14 48,0" stroke="#d8f6ff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/>' for _ in range(16))
    return o


def mercadinho(t="day"):
    noite = t == "night"
    a = _gr("#1a2a5a", "#5a4a8a", -100, 1300) + estrelas(50, 7, 600) if noite else _gr("#6ab8f0", "#fde8c0", -100, 1300) + nuvem(250, 260, .9) + nuvem(850, 380, .7)
    fundo = _linha(11, ["#c8a888", "#a8b8c8", "#d8c0a0"], 1000, 350, 620, noite)
    lj = R_(80, 520, 920, 760, "#f4ecd8", 0, 8) + R_(60, 470, 960, 120, "#e5383b", 14, 8) + _txt(540, 555, "MERCADINHO", 76, "#f8f4ec", 8)
    lj += "".join(forma(f"M{80+k*115},590 h115 l-10,70 h-95 Z", "#f4f4f0" if k % 2 else "#e5383b", "", 5) for k in range(8))
    lj += R_(130, 720, 380, 420, "#9ad6ff" if not noite else "#ffe9a0", 6, 7) + R_(600, 720, 340, 560, "#bfe2ff" if not noite else "#ffe9a0", 6, 7) + P_("M770,720 V1280", w=6)
    lj += "".join(R_(150 + k * 70, 1000 - (k % 3) * 40, 50, 60 + (k % 3) * 40, c, 6, 4) for k, c in enumerate(["#f29a3a", "#5ad07a", "#e5566b", "#f2c94c", "#6ad0ff"]))
    lj += R_(860, 980, 50, 14, "#f2c94c", 4, 4) + _txt(320, 1220, "ABERTO", 44, "#5ad07a", 6)
    ch = R_(-320, 1280, 1720, 900, "#b8b0a8", 0, 0) + R_(-320, 1280, 1720, 40, "#8a8480", 0, 0) + "".join(R_(x, 1500, 160, 20, "#f4f4f0", 4, 0) for x in range(-200, 1300, 280))
    ch += poste(980, 1300, .9, noite)
    return Cen([(a, .05, None), (fundo, .35, None), (lj, .75, None), (ch, 1, None)], "")


def orla_alagada(nivel=0.0, t="day"):
    """nivel 0 = praia normal; 1 = água na metade dos prédios; 2 = só o topo dos prédios"""
    a = _gr("#38a8f0", "#e6f8ff", -100, 1200) + solz(860, 260, 80) + nuvem(240, 300, 1.0) + nuvem(700, 450, .7)
    morro = forma("M-300,900 C-100,560 120,520 300,760 C420,600 560,620 700,820 C860,620 1100,640 1400,860 V1300 H-300 Z", "#4a9a5a", '<path d="M-300,980 C200,880 800,980 1400,900 V1300 H-300 Z" fill="#3a7a48"/>', 6)
    pr = "".join(predio(x, w, h, c, 1300, False, 3 + i) for i, (x, w, h, c) in enumerate([(-120, 200, 620, "#e8d8c0"), (100, 180, 520, "#f2e2c8"), (300, 220, 700, "#d8e0e8"), (540, 190, 560, "#f0d8c8"), (750, 230, 660, "#e0d8f0"), (1000, 180, 520, "#f2e2c8")]))
    nv = 1300 - nivel * 330
    if nivel <= 0:
        mar = _gr("#1f8fd8", "#5ad0e8", 1300, 1700) + forma("M-320,1480 C100,1440 600,1520 1400,1460 V2100 H-320 Z", "#f8dc9a", '<path d="M-320,1560 H1400 V1600 H-320 Z" fill="#e0b878"/>')
        mar += R_(-320, 1290, 1720, 30, "#c8c0b8", 0, 0) + "".join(f'<path d="M{x},1310 q30,-16 60,0" stroke="{OL}" stroke-width="6" fill="none"/>' for x in range(-200, 1300, 120))
    else:
        mar = _agua(int(nv), "#2a90d8", "#123a7a", seed=int(nivel * 10))
    return Cen([(a, .05, None), (morro, .3, None), (pr, .65, None), (mar, 1, "nuvem" if nivel > 0 else None)], "")


def cristo_mar(mar=True):
    a = _gr("#f29a5a", "#ffe0a8", -100, 1100) + solz(800, 700, 110, "#ffd27a") + nuvem(220, 360, .9, "#fff4e4")
    morro = forma("M-200,1600 C40,1200 260,700 470,560 C520,520 560,520 610,560 C820,720 1040,1200 1300,1600 Z", "#3a8a4a", '<path d="M540,560 C700,700 900,1100 1300,1600 H700 Z" fill="#2a6a3a"/>', 7)
    cr = forma("M520,560 V330 H400 V285 H520 V250 H560 V285 H680 V330 H560 V560 Z", "#f2ece0", '<path d="M546,250 V560 H560 V250 Z M560,285 H680 V330 H560 Z" fill="#d8cfc0"/>', 6) + E_(540, 228, 26, 28, "#f2ece0", 6)
    agua = _agua(1250, "#2a7ac8", "#0e2e6a", seed=4) if mar else R_(-320, 1250, 1720, 900, "#c8b088", 0, 0) + _linha(5, ["#e8d8c0", "#d8e0e8"], 1500, 150, 300)
    return Cen([(a, .05, None), (morro + cr, .45, None), (agua, 1, "nuvem" if mar else None)], "")


def cidade_bichos(t="day"):
    """cidade nossa de bichos: domos coloridos, bairro de gelo à esquerda e de deserto à direita"""
    noite = t == "night"
    a = _gr("#1a2a5a", "#7a5aa8", -100, 1300) + estrelas(60, 3, 700) if noite else _gr("#5ac0f0", "#fff0d0", -100, 1300) + nuvem(300, 300, .9)
    gelo = forma("M-300,1250 L-200,700 L-60,880 L60,620 L200,900 L280,1250 Z", "#d8f0ff", '<path d="M60,620 L120,760 L60,900 Z" fill="#a8d8f0"/>', 6)
    deserto = forma("M760,1250 C820,1000 900,980 980,1040 C1060,960 1200,980 1400,1100 V1250 Z", "#f2c070", '<path d="M760,1250 C900,1150 1100,1150 1400,1200 V1250 Z" fill="#e0a050"/>', 6) + solz(1000, 700, 60, "#ffb04a")
    domos = "".join(forma(f"M{x-r},{1250} A{r},{r} 0 0 1 {x+r},{1250} Z", c, f'<path d="M{x-r*.6},{1250-r*.5} A{r*.8},{r*.8} 0 0 1 {x},{1250-r}" stroke="#fff" stroke-width="10" opacity=".35" fill="none"/>', 6) for x, r, c in ((300, 260, "#5ad07a"), (560, 340, "#c08aff"), (820, 200, "#ff9a5a")))
    domos += "".join(R_(x, 1250 - h, 70, h, c, 10, 6) for x, h, c in ((150, 420, "#6ad0ff"), (420, 520, "#f2c94c"), (700, 380, "#e5566b"), (920, 460, "#5a8ad8")))
    ch = R_(-320, 1250, 1720, 900, "#9ab0c0" if noite else "#c8d8c0", 0, 0) + "".join(R_(x, 1460, 140, 18, "#f4f4f0", 4, 0) for x in range(-200, 1300, 260))
    return Cen([(a, .05, None), (gelo + deserto, .3, None), (domos, .6, None), (ch, 1, None)], "")


def muro_clima(noite=False):
    """o muro gigante que separa gelo e deserto (versão nossa)"""
    a = _gr("#1a1a3a", "#4a4a8a", -100, 1300) + estrelas(60, 9, 900) if noite else _gr("#6ab8f0", "#e6f6ff", -100, 1300)
    esq = forma("M-300,1300 L-300,500 L500,500 L500,1300 Z", "#e8f6ff", "".join(f'<path d="M{x},500 l30,90 l30,-90 Z" fill="#bfe2ff"/>' for x in range(-280, 480, 90)), 0)
    dir_ = forma("M580,1300 L580,500 L1400,500 L1400,1300 Z", "#f8d48a", '<path d="M580,1100 C800,1000 1100,1050 1400,980 V1300 H580 Z" fill="#e8b060"/>', 0) + solz(1000, 650, 70, "#ffb04a")
    muro = R_(470, -100, 140, 1450, "#7a8aa8", 0, 8) + "".join(R_(470, y, 140, 16, "#5a6a88", 0, 0) for y in range(0, 1300, 120)) + "".join(E_(540, y, 18, 18, "#6ad0ff" if (y // 240) % 2 else "#ff7a4a", 5) for y in range(60, 1300, 240))
    nevi = "".join(f'<circle cx="{random.Random(k).randint(-200,460)}" cy="{random.Random(k+50).randint(0,1250)}" r="6" fill="#fff"/>' for k in range(40))
    ch = R_(-320, 1300, 1720, 900, "#5a6a88", 0, 0) + R_(-320, 1300, 1720, 30, "#3a4a68", 0, 0)
    return Cen([(a, .05, None), (esq + dir_ + nevi, .35, None), (muro, .7, None), (ch, 1, None)], "")


def mercado_escondido():
    """mercado secreto dos répteis: túnel com lanternas e barracas"""
    a = _gr("#1e2a1e", "#3a4a2a", -100, 1400) + "".join(forma(f"M{x},-100 Q{x+80},300 {x},700", "none", "", 0) for x in (100,))
    arco = P_("M-100,1300 C-100,300 1180,300 1180,1300", w=40, c="#2a3a22") + P_("M-60,1300 C-60,380 1140,380 1140,1300", w=10, c="#5a6a3a")
    lant = "".join(f'<circle cx="{x}" cy="{y}" r="60" fill="#ffd27a" opacity=".25"/>' + E_(x, y, 26, 34, "#ff9a3a", 5) + P_(f"M{x},{y-34} V{y-90}", w=4) for x, y in ((180, 620), (400, 520), (680, 520), (900, 620)))
    barr = "".join(R_(x, 1000, 260, 260, c, 10, 7) + forma(f"M{x-20},1000 L{x+130},900 L{x+280},1000 Z", c2, "", 6) + "".join(E_(x + 50 + k * 60, 1120, 22, 22, f, 4) for k, f in enumerate(("#e5383b", "#5ad07a", "#f2c94c"))) for x, c, c2 in ((40, "#6a8a4a", "#e5566b"), (400, "#8a6a4a", "#6ad0ff"), (760, "#5a7a6a", "#f2c94c")))
    ch = R_(-320, 1260, 1720, 900, "#3a3a2a", 0, 0) + "".join(E_(x, 1500 + (x % 3) * 60, 60, 16, "#2a2a1e", 0) for x in range(-100, 1200, 200))
    return Cen([(a, .05, None), (arco + lant, .4, None), (barr, .7, None), (ch, 1, None)], "")


CENARIOS_35 = dict(mercadinho=mercadinho, orla_alagada=orla_alagada, cristo_mar=cristo_mar, cidade_bichos=cidade_bichos, muro_clima=muro_clima, mercado_escondido=mercado_escondido)
