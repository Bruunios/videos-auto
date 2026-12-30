"""Cenários e objetos novos (30/12, manhã) — desenhos ORIGINAIS, em camadas (Cen).
Filme em Minutos (filme de espião — versão NOSSA, formato "descubra qual é"): cidade de pedra no morro, cemitério com
túmulo, ilha-fábrica com silos, sala dos portões, mar com barquinho, céu com mísseis. Objetos: nanorrobôs, olhos azuis,
rádio, míssil, túmulo, barco.
ImaginaSó (calendário de 13 meses): calendário de parede, escritório de 1902, fábrica antiga de câmeras, salão da
assembleia, praia de Réveillon com fogos. Objetos: calendário (13 meses), folha de mês, câmera antiga, fogos, bolo.
Studio Anime Flash (mundo dos espíritos — versão NOSSA): túnel vermelho no mato, rua de barracas (vazia de dia,
cheia de lanternas e espíritos à noite), casa de banho gigante, salão da casa de banho, trem sobre o mar, céu noturno do
voo. Objetos: porco (animado), dragão branco (animado, nosso), espírito mascarado (nosso), bolinho-remédio, ouro,
contrato com o nome, sapatinho."""
import math, random
import bg41 as _b41
globals().update({k: v for k, v in vars(_b41).items() if not k.startswith('__')})
from bichos import OL, P_, E_, G_, forma, esc, cla

W, H = 1080, 1920
_T = lambda x, y, t, fs=40, c="#2b2833", a="middle", w=800: f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Poppins" font-weight="{w}" font-size="{fs}" fill="{c}">{t}</text>'


# ============================== FILMES: espião ==============================
def _casa_pedra(x, y, w, h, c="#e2c49a", seed=1):
    r = random.Random(seed)
    o = R_(x, y - h, w, h, c, 4, 6) + f'<rect x="{x+w*.72}" y="{y-h}" width="{w*.28}" height="{h}" fill="{esc(c,.14)}"/>'
    for _ in range(int(w * h / 9000)):
        o += R_(x + r.uniform(8, w - 40), y - h + r.uniform(8, h - 24), r.uniform(18, 34), 12, esc(c, .08), 3, 0)
    jx = x + w * r.uniform(.2, .5)
    o += R_(jx, y - h * .7, 34, 46, "#5a3a2a", 14, 5)
    return o


def cidade_pedra(t="day"):
    """cidade antiga de pedra no morro (versão nossa), casinhas empilhadas e igreja no alto."""
    a = _gr("#f6a85a", "#ffe8c2", -100, 1200, "#ffc88a") if t == "day" else _gr("#1e1a34", "#5a3a5a", -100, 1200)
    sky = solz(840, 300, 90, "#fff0b0") if t == "day" else lua(840, 280, 60) + estrelas(40, 4, 700)
    nv = "".join(nuvem(x, y, s, "#fff4e4", .8) for x, y, s in ((180, 260, 1.0), (620, 420, .7)))
    mor = forma("M-320,1300 C0,700 300,560 560,600 C820,640 1100,800 1400,1000 V1600 H-320 Z", "#c8a070", '<path d="M560,600 C820,640 1100,800 1400,1000 V1600 H700 Z" fill="#a8845a"/>', 7)
    cas = ""
    r = random.Random(3)
    for row in range(5):
        yy = 760 + row * 140
        for k in range(6):
            xx = -120 + k * 230 + (row % 2) * 110 + r.uniform(-20, 20)
            if abs(xx - 560) < 900 - row * 60:
                cas += _casa_pedra(xx, yy, r.uniform(150, 210), r.uniform(110, 150), r.choice(("#ecd2a8", "#e2c49a", "#d8b688", "#f0dcb8")), row * 10 + k)
    igr = R_(470, 500, 160, 160, "#f0dcb8", 4, 6) + forma("M460,500 L550,420 L640,500 Z", "#b86a4a", "", 6) + R_(600, 360, 60, 300, "#ecd2a8", 4, 6) + forma("M594,360 L630,300 L666,360 Z", "#b86a4a", "", 6) + E_(630, 420, 18, 22, "#5a3a2a", 5)
    ch = R_(-320, 1440, 1720, 600, "#b8946a", 0, 0) + "".join(R_(-300 + k * 120, 1460 + (k % 3) * 120, 110, 60, "#a8845a", 8, 4) for k in range(14))
    luz = "" if t == "day" else "".join(E_(x, y, 9, 12, "#ffe07a", 0) for x, y in ((120, 700), (330, 840), (720, 760), (900, 980), (260, 1100), (640, 1040)))
    return Cen([(a + sky, .05, None), (nv, .2, "nuvem"), (mor + igr, .4, None), (cas + luz, .7, None), (ch, 1, None)], "")


def tumulo(x, y, s=1.0, rachado=False):
    o = forma("M-150,0 V-260 C-150,-360 150,-360 150,-260 V0 Z", "#cfcac0", '<path d="M80,-340 C150,-300 150,-260 150,0 H90 Z" fill="#aaa498"/>', 8)
    o += P_("M0,-300 V-160 M-60,-240 H60", w=14, c="#8a857a")
    o += R_(-190, -10, 380, 40, "#b8b2a6", 6, 7)
    if rachado:
        o += P_("M-40,-330 L10,-250 L-30,-190 L30,-110 L-10,-20", w=8, c="#2b2833")
    o += "".join(E_(-120 + k * 80, 26, 26, 14, "#e85a6a", 4) for k in range(4))  # flores
    return G_(o, x, y, s)


def cemiterio_morro():
    a = _gr("#f2b87a", "#fbe8c8", -100, 1200)
    mor = forma("M-320,1100 C100,800 700,760 1400,900 V1600 H-320 Z", "#d8b688", "", 7)
    cas = "".join(_casa_pedra(x, 1000, w, h, c, x) for x, w, h, c in ((-60, 220, 160, "#ecd2a8"), (260, 180, 130, "#e2c49a"), (720, 240, 170, "#f0dcb8")))
    cip = "".join(G_(forma("M0,0 C-30,-120 -20,-340 0,-420 C20,-340 30,-120 0,0 Z", "#3a6a3a", "", 5), x, 1300, s) for x, s in ((80, 1.0), (980, 1.1), (180, .8)))
    ch = R_(-320, 1420, 1720, 600, "#c8a87a", 0, 0) + "".join(G_(tumulo(0, 0, .45), x, 1360) for x in (120, 940))
    return Cen([(a + solz(820, 260, 70), .05, None), (mor + cas, .4, None), (cip, .7, "balanco"), (ch, 1, None)], "")


def ilha_fabrica(t="day"):
    """ilha escondida com fábrica de veneno (silos e chaminés), mar em volta."""
    a = _gr("#6a8ab8", "#cfe0f0", -100, 1100) if t == "day" else _gr("#0e1424", "#2a3a5a", -100, 1100)
    sky = (nuvem(200, 300, 1.1, "#e8eef6", .8) + nuvem(860, 220, .9, "#e8eef6", .8)) if t == "day" else lua(860, 260, 50) + estrelas(50, 7, 800)
    ilh = forma("M-200,1150 C0,900 200,720 420,700 C640,690 900,760 1300,1150 Z", "#4a5a4a", '<path d="M640,690 C900,760 1300,1150 1300,1150 H700 Z" fill="#3a483a"/>', 8)
    fab = ""
    for x, h in ((300, 260), (420, 320), (540, 280)):
        fab += forma(f"M{x-50},960 V{960-h+40} C{x-50},{960-h} {x+50},{960-h} {x+50},{960-h+40} V960 Z", "#9aa4ae", f'<path d="M{x+20},{960-h} V960 H{x+50} V{960-h} Z" fill="#7a848e"/>', 6)
        fab += "".join(P_(f"M{x-50},{960-h+80+k*60} H{x+50}", w=4, c="#5a646e") for k in range(3))
    fab += R_(620, 840, 260, 120, "#7a848e", 4, 6) + R_(780, 640, 40, 200, "#5a646e", 4, 6)
    fumaca = "".join(E_(800 + k * 30, 600 - k * 60, 40 + k * 14, 30 + k * 10, "#8ac88a", 0, e='opacity=".55"') for k in range(4))
    luzes = "".join(E_(x, y, 8, 8, "#ffe07a" if t != "day" else "#e5383b", 0) for x, y in ((300, 760), (420, 700), (540, 740), (700, 880), (820, 880)))
    mar = R_(-320, 1100, 1720, 900, "#2a4a6a" if t != "day" else "#3a6a9a", 0, 0) + _ondas(1120, 1900, "#8ab0d0", 9, 30, .6)
    return Cen([(a + sky, .05, None), (ilh + fab + fumaca + luzes, .4, None), (mar, 1, None)], "")


def sala_portoes(abertos=0.0, alarme=False):
    """sala de controle com portões gigantes de metal no teto (abrindo)."""
    a = _gr("#2a3440", "#4a5664", -100, 2020)
    ab = max(0.0, min(1.0, abertos))
    ceu = R_(240, 160, 600, 500, "#7ab0e8", 0, 6) + nuvem(540, 360, .8, "#fff", .9)
    pl = 300 * ab
    port = R_(240 - pl, 150, 300, 520, "#6a747e", 0, 8) + R_(540 + pl, 150, 300, 520, "#6a747e", 0, 8)
    port += "".join(P_(f"M{x},{170} V650", w=6, c="#4a545e") for x in (300 - pl, 400 - pl, 480 - pl, 600 + pl, 700 + pl, 780 + pl))
    port += R_(240 - pl, 150, 40, 520, "#f2c94c", 0, 0) + R_(800 + pl, 150, 40, 520, "#f2c94c", 0, 0)
    par = R_(-320, 680, 1720, 800, "#3a4450", 0, 0) + "".join(R_(x, 760, 160, 300, "#2a323c", 8, 6) + R_(x + 20, 790, 120, 70, "#5ad07a" if not alarme else "#e5383b", 6, 4) for x in (-40, 920))
    pain = R_(260, 1060, 560, 200, "#5a646e", 14, 7) + "".join(E_(320 + k * 80, 1120, 20, 20, ("#e5383b", "#f2c94c", "#5ad07a")[k % 3], 5) for k in range(6)) + R_(480, 1180, 120, 40, "#e5383b", 8, 5)
    ch = R_(-320, 1440, 1720, 600, "#2a323c", 0, 0) + "".join(P_(f"M{-300+k*160},1440 L{-400+k*200},2000", w=4, c="#1e252e") for k in range(12))
    al = '<rect x="-300" y="-100" width="1680" height="2120" fill="#e5383b" opacity=".18"/>' if alarme else ""
    return Cen([(a, .05, None), (ceu + port, .25, None), (par + pain, .6, None), (ch + al, 1, None)], "")


def barco(x, y, s=1.0, t=0.0):
    b = 6 * math.sin(t * 3)
    o = forma("M-220,0 L220,0 L170,90 L-170,90 Z", "#f4f0e4", '<path d="M-220,0 H220 V30 H-220 Z" fill="#e5383b"/>', 8)
    o += R_(-80, -110, 170, 110, "#e8eef6", 10, 7) + R_(-50, -84, 50, 40, "#7ab0e8", 6, 4) + R_(20, -84, 50, 40, "#7ab0e8", 6, 4)
    o += P_("M-200,96 q60,30 120,0 q60,-30 120,0 q60,30 120,0", w=6, c="#e8f6ff")
    return G_(o, x, y + b, s, math.sin(t * 2.4) * 3)


def mar_barco(t="day"):
    a = _gr("#f2a86a", "#ffe0c0", -100, 1000, "#ffc08a") if t == "day" else _gr("#141a2e", "#3a3a5e", -100, 1000)
    sky = solz(540, 820, 120, "#ffd08a") if t == "day" else lua(800, 300, 60)
    ilh = forma("M700,1000 C760,880 900,860 1000,900 C1100,940 1200,1000 1300,1000 Z", "#3a4a3a", "", 6) + R_(900, 840, 24, 90, "#5a646e", 4, 4)
    mar = R_(-320, 990, 1720, 1100, "#2a6a9a" if t == "day" else "#1e3454", 0, 0) + _ondas(1010, 1900, "#9ad0f0", 12, 34, .6)
    refl = "".join(R_(540 - 160 + k * 20, 1020 + k * 40, 320 - k * 40, 10, "#ffd08a", 5, 0, .5) for k in range(7)) if t == "day" else ""
    return Cen([(a + sky, .05, None), (ilh, .3, None), (mar + refl, 1, "mar")], "")


def missil(x, y, s=1.0, rot=160, t=0.0):
    fogo = forma(f"M-30,140 C-20,{220+math.sin(t*30)*20} 20,{220+math.cos(t*30)*20} 30,140 Z", "#ffb03a", '<path d="M-14,140 C-8,180 8,180 14,140 Z" fill="#fff3b8"/>', 5)
    o = fogo + forma("M-34,140 V-120 C-34,-190 34,-190 34,-120 V140 Z", "#d8dee6", '<path d="M10,-180 C34,-150 34,-120 34,140 H14 Z" fill="#a8b2be"/>', 7)
    o += forma("M-34,80 L-80,150 L-34,140 Z", "#e5383b", "", 6) + forma("M34,80 L80,150 L34,140 Z", "#e5383b", "", 6) + R_(-34, -40, 68, 24, "#e5383b", 0, 0)
    return G_(o, x, y, s, rot)


def ceu_misseis():
    a = _gr("#ff8a4a", "#ffd08a", -100, 1400, "#ffb06a")
    nv = "".join(nuvem(x, y, s, "#ffe8d0", .85) for x, y, s in ((200, 400, 1.2), (900, 300, 1.0), (520, 640, .8)))
    mar = R_(-320, 1300, 1720, 800, "#3a5a7a", 0, 0) + _ondas(1320, 1900, "#ffd0a0", 13, 24, .55)
    ilh = forma("M-100,1320 C100,1100 600,1060 1200,1320 Z", "#3a483a", "", 7)
    return Cen([(a, .05, None), (nv, .25, "nuvem"), (ilh + mar, 1, None)], "")


def nanorobos(x, y, s=1.0, t=0.0, n=26, c="#6ad0ff"):
    """enxame de robozinhos minúsculos (desenho nosso) girando."""
    r = random.Random(5); o = ""
    for k in range(n):
        ang = k * 2.4 + t * (1.5 + (k % 3) * .4); rr = 40 + (k * 37) % 220
        px, py = rr * math.cos(ang), rr * math.sin(ang) * .7
        sz = r.uniform(.6, 1.2)
        bot = E_(0, 0, 18, 18, c, 4) + E_(-6, -4, 4, 4, "#fff", 0) + E_(6, -4, 4, 4, "#fff", 0) + P_("M-18,0 L-30,-10 M18,0 L30,-10 M-10,16 L-16,28 M10,16 L16,28", w=4)
        o += G_(bot, px, py, sz, ang * 30)
    glow = f'<circle cx="0" cy="0" r="260" fill="{c}" opacity=".12"/>'
    return G_(glow + o, x, y, s)


def olhos_azuis(x, y, s=1.0, piscar=0.0):
    def olho(dx):
        ab = 1 - min(1, piscar)
        return E_(dx, 0, 150, 90 * ab + 4, "#fff", 8) + (E_(dx, 0, 64, 64 * ab, "#3a8ae0", 6) + E_(dx, 0, 30, 30 * ab, "#141418", 0) + E_(dx - 22, -22 * ab, 14, 14 * ab, "#fff", 0) if ab > .1 else "")
    return G_(olho(-190) + olho(190), x, y, s)


def radio(x, y, s=1.0, t=0.0):
    o = R_(-130, -170, 260, 340, "#3a3a44", 30, 8) + R_(-100, -130, 200, 120, "#5ad07a", 12, 5) + "".join(R_(-90, 30 + k * 30, 180, 12, "#1e1e24", 6, 0) for k in range(4))
    o += P_("M80,-170 L120,-320", w=10) + E_(120, -330, 14, 14, "#e5383b", 5)
    ond = "".join(P_(f"M{150+k*40},{-300-k*10} q30,30 0,60", w=6, c="#6ad0ff", x=f'opacity="{.3+.7*abs(math.sin(t*4-k))}"') for k in range(3))
    return G_(o + ond, x, y, s)


# ============================== IMAGINASÓ: calendário ==============================
MESES13 = ["JAN", "FEV", "MAR", "ABR", "MAI", "JUN", "SOL", "JUL", "AGO", "SET", "OUT", "NOV", "DEZ"]


def folha_mes(x, y, s=1.0, mes="SOL", destaque=13, cor="#f28a2a", rot=0):
    """folha de um mês de 28 dias (4 semanas certinhas), começando no domingo."""
    o = R_(-300, -360, 600, 720, "#fbf6ea", 24, 8) + R_(-300, -360, 600, 130, cor, 24, 8) + R_(-300, -260, 600, 30, cor, 0, 0)
    o += _T(0, -265, mes, 90, "#fff", w=900)
    o += "".join(_T(-255 + k * 85, -180, d, 30, "#8a8478", w=800) for k, d in enumerate("DSTQQSS"))
    for d in range(28):
        cx, cy = -255 + (d % 7) * 85, -110 + (d // 7) * 110
        if d + 1 == destaque:
            o += E_(cx, cy - 14, 40, 40, "#e5383b", 5)
        o += _T(cx, cy, str(d + 1), 44, "#fff" if d + 1 == destaque else "#2b2833", w=900)
    return G_(o, x, y, s, rot)


def calendario13(x, y, s=1.0, ativo=6, t=0.0):
    """os 13 meses lado a lado (mini), o mês 'ativo' brilhando."""
    o = ""
    for k, m in enumerate(MESES13):
        cx, cy = -330 + (k % 4) * 220, -360 + (k // 4) * 220
        if k == 12:
            cx = 0
        c = "#f28a2a" if k == ativo else ("#6ad0ff" if k % 2 else "#5ad07a")
        pul = 1.0 + (0.08 * math.sin(t * 8) if k == ativo else 0)
        o += G_(R_(-90, -90, 180, 180, "#fbf6ea", 18, 6) + R_(-90, -90, 180, 54, c, 18, 6) + R_(-90, -60, 180, 24, c, 0, 0) + _T(0, -50, m, 34, "#fff", w=900)
                + "".join(R_(-70 + (d % 7) * 20, -16 + (d // 7) * 24, 14, 14, "#e5383b" if d == 12 else "#c8c2b4", 3, 0) for d in range(28)), cx, cy, pul)
    return G_(o, x, y, s)


def calendario_parede():
    """sala com calendário gigante na parede (cenário de fundo para o calendário)."""
    a = R_(-320, -100, 1720, 1600, "#f4e2c4", 0, 0) + "".join(R_(-320 + k * 120, -100, 60, 1600, "#efd8b4", 0, 0) for k in range(15))
    jan = R_(700, 260, 300, 420, "#bfe9fa", 10, 8) + P_("M850,260 V680 M700,470 H1000", w=8) + nuvem(840, 380, .5, "#fff", .9)
    rel = E_(200, 360, 110, 110, "#fbf6ea", 8) + P_("M200,360 V290 M200,360 L250,390", w=9) + "".join(E_(200 + 90 * math.cos(k * math.pi / 6), 360 + 90 * math.sin(k * math.pi / 6), 6, 6, OL, 0) for k in range(12))
    mesa = R_(-100, 1250, 760, 40, "#b8713c", 8, 7) + R_(-60, 1290, 40, 200, "#9a5a2e", 4, 6) + R_(580, 1290, 40, 200, "#9a5a2e", 4, 6)
    ch = R_(-320, 1440, 1720, 600, "#c8935a", 0, 0) + "".join(P_(f"M-320,{1480+k*80} H1400", w=4, c="#a8743e") for k in range(7))
    return Cen([(a + jan + rel, .1, None), (mesa, .7, None), (ch, 1, None)], "")


def escritorio_1902():
    """escritório antigo (começo dos anos 1900), papel de parede, lampião, mesa com papéis."""
    a = R_(-320, -100, 1720, 1600, "#5a3a4a", 0, 0) + "".join(G_(forma("M0,-30 C20,-10 20,10 0,30 C-20,10 -20,-10 0,-30 Z", "#7a4a5a", "", 0), x, y) for x in range(-280, 1400, 120) for y in range(0, 1400, 140))
    qua = R_(80, 300, 300, 220, "#c8a86a", 6, 8) + R_(110, 330, 240, 160, "#8aa0b8", 4, 5) + forma("M110,490 L200,400 L270,450 L350,380 V490 Z", "#5a7a5a", "", 4)
    est = R_(660, 220, 360, 1060, "#7a4a2a", 6, 8) + "".join(R_(680, 260 + k * 200, 320, 16, "#5a3020", 0, 0) + "".join(R_(690 + j * 44, 300 + k * 200 - 120 + 40, 34, 120, c, 4, 4) for j, c in enumerate(("#8a2a2a", "#2a5a8a", "#2a6a3a", "#c8a86a", "#5a3a6a", "#8a5a2a", "#2a2a5a"))) for k in range(5))
    lamp = P_("M300,620 V800", w=8) + forma("M220,620 L380,620 L330,540 L270,540 Z", "#2a7a4a", "", 6) + '<circle cx="300" cy="640" r="160" fill="#ffe28a" opacity=".2"/>'
    mesa = R_(-120, 1180, 820, 70, "#6a3a1e", 10, 8) + R_(-80, 1250, 60, 240, "#5a3018", 4, 6) + R_(600, 1250, 60, 240, "#5a3018", 4, 6)
    pap = "".join(G_(R_(-80, -50, 160, 100, "#fbf6ea", 4, 5) + "".join(R_(-60, -30 + k * 20, 120, 8, "#c8c2b4", 2, 0) for k in range(4)), x, 1160, 1, r) for x, r in ((40, -8), (220, 6), (400, -4)))
    ch = R_(-320, 1440, 1720, 600, "#4a2a1e", 0, 0) + "".join(P_(f"M{-320+k*140},1440 V2000", w=5, c="#3a1e14") for k in range(14))
    return Cen([(a + qua, .1, None), (est + lamp, .45, None), (mesa + pap, .75, None), (ch, 1, None)], "")


def camera_antiga(x, y, s=1.0, flash=0.0):
    o = P_("M-40,140 L-120,420 M40,140 L120,420 M0,140 V420", w=12, c="#5a3a22")
    o += forma("M-200,-120 H120 V140 H-200 Z", "#2a2a30", '<path d="M60,-120 H120 V140 H60 Z" fill="#1a1a1e"/>', 8)
    o += forma("M120,-60 L260,-110 V190 L120,140 Z", "#3a3a44", "", 7) + E_(260, 40, 60, 150, "#4a4a56", 7) + E_(260, 40, 34, 90, "#6ad0ff", 5) + E_(250, 10, 10, 26, "#fff", 0)
    o += R_(-180, -170, 120, 50, "#c8a86a", 6, 6)
    if flash > 0:
        o += f'<circle cx="-120" cy="-200" r="{140+200*flash}" fill="#fff8d0" opacity="{.8*(1-flash*.5)}"/>'
    return G_(o, x, y, s)


def fabrica_camera():
    """fábrica antiga de filmes e câmeras (anos 1920), janelas altas, esteira com caixas amarelas."""
    a = R_(-320, -100, 1720, 1600, "#8a5a3a", 0, 0) + "".join(R_(-320 + k * 90, -100, 6, 1600, "#7a4a2e", 0, 0) for k in range(20))
    jan = "".join(R_(x, 180, 220, 520, "#ffe8b0", 8, 8) + P_(f"M{x+110},180 V700 M{x},440 H{x+220}", w=8) + f'<path d="M{x},700 h220 L{x+340},1440 h-300 Z" fill="#fff4c8" opacity=".12"/>' for x in (-40, 420, 880))
    est = R_(-320, 1040, 1720, 50, "#4a4a56", 0, 7) + "".join(E_(-300 + k * 100, 1100, 26, 26, "#2a2a30", 6) for k in range(18))
    cx = "".join(R_(x, 930, 140, 110, "#f2c94c", 8, 6) + R_(x + 20, 960, 100, 30, "#e5383b", 4, 0) for x in (-200, 160, 520, 880))
    ch = R_(-320, 1440, 1720, 600, "#5a4a42", 0, 0)
    return Cen([(a + jan, .1, None), (est + cx, .6, None), (ch, 1, None)], "")


def salao_assembleia():
    """salão de assembleia internacional (1937), cúpula, bancadas em arco e bandeiras neutras de cores lisas."""
    a = _gr("#e8dcc4", "#c8b48a", -100, 1500)
    cup = forma("M-100,700 C-100,100 1180,100 1180,700 Z", "#f4ecd8", "".join(P_(f"M540,160 L{-100+k*128},700", w=4, c="#d8c8a4") for k in range(11)), 7)
    ban = "".join(P_(f"M{x},300 V700", w=6) + forma(f"M{x},300 h110 v70 h-110 Z", c, "", 5) for x, c in zip(range(-40, 1100, 140), ("#e5383b", "#3a8ad8", "#5ad07a", "#f2c94c", "#b07aff", "#f28a2a", "#6ad0ff", "#e85a9a", "#2a6a3a")))
    mesa = forma("M-200,1100 C200,980 880,980 1280,1100 V1240 C880,1120 200,1120 -200,1240 Z", "#6a3a1e", "", 8)
    pod = R_(440, 840, 200, 220, "#8a5a2e", 8, 7) + E_(540, 830, 30, 20, "#2a2a30", 5)
    ban2 = "".join(forma(f"M{x},1240 C{x+60},1200 {x+140},1200 {x+200},1240 V1440 H{x} Z", "#8a2a2a", "", 6) for x in range(-260, 1300, 230))
    ch = R_(-320, 1440, 1720, 600, "#6a2a2a", 0, 0) + R_(-320, 1440, 1720, 20, "#f2c94c", 0, 0)
    return Cen([(a + cup, .05, None), (ban, .3, "balanco"), (mesa + pod, .6, None), (ban2 + ch, 1, None)], "")


def fogos(x, y, s=1.0, t=0.0, c="#f2c94c", seed=1):
    r = random.Random(seed); k = min(1.0, t * 1.6); o = ""
    for i in range(14):
        ang = i * 2 * math.pi / 14
        d = 220 * k
        o += P_(f"M{d*.35*math.cos(ang):.0f},{d*.35*math.sin(ang):.0f} L{d*math.cos(ang):.0f},{d*math.sin(ang):.0f}", w=10, c=c, x=f'opacity="{max(0,1-k*.6):.2f}"')
        o += E_(d * math.cos(ang), d * math.sin(ang), 10, 10, "#fff", 0)
    return G_(o, x, y, s)


def praia_reveillon():
    """praia à noite de Réveillon: gente de branco, céu com fogos (fogos animados entram por B())."""
    a = _gr("#0e1030", "#3a2a6a", -100, 1100) + estrelas(60, 9, 900)
    pr = "".join(predio(x, w, h, c, 1060, True, x) for x, w, h, c in ((-80, 160, 380, "#2a2a4a"), (100, 140, 460, "#34345a"), (260, 180, 340, "#2a2a4a"), (720, 170, 420, "#34345a"), (910, 200, 360, "#2a2a4a")))
    mar = R_(-320, 1060, 1720, 220, "#1e2a5a", 0, 0) + _ondas(1070, 1260, "#8a9ae0", 15, 18, .6)
    are = R_(-320, 1270, 1720, 800, "#d8c8a0", 0, 0) + "".join(E_(x, 1300 + (x % 3) * 30, 30, 10, "#c8b88a", 0) for x in range(-300, 1400, 110))
    return Cen([(a, .05, None), (pr, .3, None), (mar, .6, "mar"), (are, 1, None)], "")


# ============================== ANIME: mundo dos espíritos ==============================
def porco(x, y, s=1.0, t=0.0, c="#f2a8b4", come=False, flip=False):
    """porco redondinho (desenho nosso). come=True: focinho mexendo, comendo."""
    b = 4 * math.sin(t * 8)
    o = "".join(R_(dx, 70, 34, 70, esc(c, .15), 10, 6) for dx in (-110, -50, 40, 100))
    o += forma("M-170,30 C-180,-110 -60,-150 30,-140 C150,-130 200,-60 190,40 C180,110 -150,120 -170,30 Z", c, f'<path d="M30,-140 C150,-130 200,-60 190,40 C180,110 60,120 40,110 Z" fill="{esc(c,.12)}"/>', 8)
    cab = forma("M110,-80 C110,-170 280,-170 290,-80 C300,10 120,20 110,-80 Z", c, "", 8)
    cab += forma("M130,-160 L150,-220 L190,-160 Z", esc(c, .1), "", 6) + forma("M220,-160 L260,-215 L270,-150 Z", esc(c, .1), "", 6)
    fo = 6 * math.sin(t * 22) if come else 0
    cab += E_(290 + fo * .3, -60 + fo * .2, 44, 34, esc(c, .2), 7) + E_(276 + fo * .3, -60, 7, 10, OL, 0) + E_(304 + fo * .3, -60, 7, 10, OL, 0)
    cab += E_(210, -100, 9, 12, OL, 0) + E_(250, -104, 9, 12, OL, 0) + E_(206, -104, 3, 4, "#fff", 0)
    cau = P_("M-170,0 q-40,-30 -30,-60 q10,-30 30,-10", w=7)
    return G_(cau + o + cab, x, y + b, s, 0, flip)


def dragao_branco(x, y, s=1.0, t=0.0, ferido=False):
    """dragão branco comprido de escamas verde-água e crina azul-clara (desenho nosso), ondulando."""
    pts = [(-560 + k * 70, 60 * math.sin(k * .55 - t * 4)) for k in range(17)]
    corpo = ""
    for k, (px, py) in enumerate(pts[:-1]):
        rr = 70 - abs(k - 6) * 3.2
        corpo += E_(px, py, rr, rr * .82, "#f4fbff", 7)
        corpo += forma(f"M{px-20},{py-rr*.8} L{px},{py-rr*1.3} L{px+20},{py-rr*.8} Z", "#7ad8f0", "", 4)
        corpo += E_(px, py + rr * .3, rr * .55, rr * .28, "#bfe8e0", 0)
    hx, hy = pts[-1]
    cab = forma("M-20,-60 C60,-90 170,-60 190,0 C170,50 60,70 -20,50 Z", "#f4fbff", '<path d="M60,30 C120,40 170,30 190,0 V60 H60 Z" fill="#d8eef4"/>', 8)
    cab += P_("M20,-60 C-40,-140 -100,-120 -140,-170 M40,-66 C10,-170 -40,-200 -60,-260", w=12, c="#4aa8d8")
    cab += E_(70, -20, 18, 14, "#1e8a7a", 5) + E_(74, -24, 5, 5, "#fff", 0) + P_("M150,30 q40,30 90,10", w=6, c="#7ad8f0") + P_("M110,-40 C150,-120 200,-130 240,-110", w=8)
    if ferido:
        cab += P_("M30,10 l30,10 M-150,0", w=8, c="#8a1e2e")
    fer = "".join(E_(px, py + 20, 14, 10, "#8a1e2e", 0, e='opacity=".7"') for px, py in pts[4:12:3]) if ferido else ""
    return G_(corpo + fer + G_(cab, hx, hy), x, y, s)


def espirito_mascarado(x, y, s=1.0, t=0.0, ouro=False, grande=False):
    """espírito alto de manto cinza-azulado com máscara redonda dourada e um traço vermelho (desenho NOSSO)."""
    w = 1.4 if grande else 1.0
    bal = 10 * math.sin(t * 2.5)
    o = forma(f"M{-130*w},260 C{-150*w},40 {-110*w},-260 0,-290 C{110*w},-260 {150*w},40 {130*w},260 C{60*w},{230+bal} {-60*w},{230-bal} {-130*w},260 Z", "#4a5a7a",
              f'<path d="M{40*w},-280 C{120*w},-220 {150*w},40 {130*w},260 H{60*w} C{80*w},80 {70*w},-120 {40*w},-280 Z" fill="#3a4866"/>', 8)
    o += E_(0, -170, 76, 92, "#f2c94c", 7) + E_(-28, -190, 12, 18, OL, 0) + E_(28, -190, 12, 18, OL, 0) + P_("M-30,-120 q30,14 60,0", w=6) + P_("M0,-250 V-215 M0,-140 V-108", w=8, c="#e5383b")
    if ouro:
        o += G_(E_(0, 0, 70, 50, "#ffd23a", 7) + E_(-20, -14, 18, 10, "#fff6c0", 0) + _T(0, 16, "$", 50, "#a87a1e", w=900), 0, 40 + bal)
    return G_(o, x, y, s)


def bolinho(x, y, s=1.0):
    o = forma("M-90,30 C-100,-60 100,-60 90,30 C70,70 -70,70 -90,30 Z", "#7aa04a", '<path d="M20,-50 C90,-40 100,0 90,30 C70,60 30,66 20,66 Z" fill="#5a8034"/>', 7)
    o += "".join(E_(dx, dy, 6, 6, "#c8e08a", 0) for dx, dy in ((-40, -10), (10, -24), (40, 10), (-10, 20)))
    return G_('<circle cx="0" cy="0" r="160" fill="#c8ff8a" opacity=".2"/>' + o, x, y, s)


def moedas_ouro(x, y, s=1.0, t=0.0):
    r = random.Random(2); o = ""
    for k in range(18):
        dx, dy = r.uniform(-200, 200), -abs(r.uniform(0, 160)) + k * 4
        o += G_(E_(0, 0, 40, 28, "#ffd23a", 6) + E_(-10, -8, 12, 6, "#fff6c0", 0), dx, dy - 20 * abs(math.sin(t * 3 + k)), 1, r.uniform(-30, 30))
    return G_('<circle cx="0" cy="-60" r="260" fill="#ffd23a" opacity=".15"/>' + o, x, y, s)


def contrato(x, y, s=1.0, sumindo=0.0, rot=-6):
    """papel de contrato: o nome some (sumindo 0..1) e as letras voam."""
    o = R_(-220, -300, 440, 600, "#fbf6ea", 10, 8) + R_(-180, -250, 360, 40, "#c8c2b4", 4, 0)
    o += "".join(R_(-180, -170 + k * 50, 360, 14, "#d8d2c4", 4, 0) for k in range(6))
    op = max(0.0, 1 - sumindo)
    o += f'<g opacity="{op:.2f}">' + P_("M-150,200 C-110,140 -70,240 -30,180 C10,130 50,240 90,170 C120,130 140,200 160,180", w=10, c="#2a3a8a") + '</g>'
    o += "".join(_T(-120 + k * 60 + sumindo * 300 * math.cos(k), 200 - sumindo * 400 - k * 20, ch, 54, "#2a3a8a", w=900).replace('fill=', f'opacity="{max(0, sumindo*(1-sumindo)*4):.2f}" fill=') for k, ch in enumerate("?????"))
    o += E_(140, 250, 50, 50, "#e5383b", 6) + _T(140, 266, "★", 44, "#fff")
    return G_(o, x, y, s, rot)


def tunel_vermelho():
    """entrada de túnel vermelho no meio do mato, com estátua de pedra sorridente (nossa) ao lado."""
    a = _gr("#9ad0f0", "#e8f6ff", -100, 1000) + nuvem(220, 280, 1.0, "#fff", .9) + nuvem(860, 360, .8, "#fff", .9)
    mor = forma("M-320,1000 C0,700 400,620 800,700 C1100,760 1300,900 1400,1000 V1500 H-320 Z", "#5aa050", '<path d="M-320,880 C0,800 400,760 800,800 C1100,840 1300,920 1400,960 V1500 H-320 Z" fill="#4a9044"/>', 7)
    arv = "".join(G_(arvore(0, 0, s, c), x, 1000) for x, s, c in ((-60, 1.3, "#3a8a3a"), (1120, 1.4, "#3a8a3a"), (150, .9, "#4aa04a"), (950, 1.0, "#4aa04a")))
    tun = forma("M200,1440 V760 C200,560 880,560 880,760 V1440 Z", "#d8503a", '<path d="M760,620 C860,680 880,720 880,760 V1440 H760 Z" fill="#b83a2a"/>', 9)
    tun += forma("M300,1440 V820 C300,660 780,660 780,820 V1440 Z", "#1e1418", f'<circle cx="540" cy="1100" r="70" fill="#ffe8b0" opacity=".55"/>', 8)
    tun += R_(360, 600, 360, 60, "#f2e6c8", 6, 6)
    est = G_(forma("M-60,0 C-70,-120 -50,-200 0,-210 C50,-200 70,-120 60,0 Z", "#a8a8a0", "", 7) + E_(0, -150, 46, 44, "#bcbcb4", 6) + P_("M-20,-150 q8,-6 14,0 M8,-150 q8,-6 14,0 M-16,-124 q16,14 32,0", w=5) + '<path d="M-50,-60 h100" stroke="#e5383b" stroke-width="10"/>', 100, 1440, 1.0)
    ch = R_(-320, 1440, 1720, 600, "#8a7a5a", 0, 0) + capim(1450, "#3f8f3c", 26, 3) + "".join(E_(x, 1520 + (x % 5) * 30, 40, 16, "#a8986e", 0) for x in range(-200, 1300, 130))
    return Cen([(a, .05, None), (mor, .3, None), (arv, .55, "balanco"), (tun + est, .85, None), (ch, 1, None)], "")


def _barraca(x, y, c="#e5383b", noite=False, comida=True):
    o = R_(x, y - 300, 300, 300, "#8a5a3a", 4, 7) + R_(x + 20, y - 280, 260, 150, "#ffe8b0" if noite else "#f4e2c0", 4, 5)
    o += forma(f"M{x-30},{y-300} L{x+330},{y-300} L{x+290},{y-380} L{x+10},{y-380} Z", c, "".join(f'<path d="M{x-30+k*45},{y-300} L{x+10+k*35},{y-380}" stroke="#fff" stroke-width="12" opacity=".5"/>' for k in range(8)), 7)
    o += R_(x - 10, y - 130, 320, 40, "#a8703a", 6, 6)
    if comida:
        o += "".join(E_(x + 40 + k * 70, y - 140, 30, 18, cc, 5) + E_(x + 40 + k * 70, y - 156, 22, 10, esc(cc, -.2), 0) for k, cc in enumerate(("#f28a2a", "#e5a83a", "#c8503a", "#f2c94c")))
    if noite:
        o += f'<circle cx="{x+150}" cy="{y-200}" r="220" fill="#ffd08a" opacity=".16"/>'
    return o


def rua_espiritos(t="day"):
    """rua de barracas de comida: vazia de dia; de noite cheia de lanternas acesas (espíritos entram por cima)."""
    n = t != "day"
    a = _gr("#f2c08a", "#fbe8cc", -100, 1100) if not n else _gr("#1a1030", "#5a2a4a", -100, 1100)
    sky = solz(820, 300, 70, "#ffe0a0") if not n else lua(820, 260, 50) + estrelas(40, 11, 700)
    fu = "".join(R_(x, 1080 - h, w, h, "#d8a88a" if not n else "#3a2a4a", 4, 6) + forma(f"M{x-30},{1080-h} L{x+w+30},{1080-h} L{x+w/2},{1080-h-90} Z", "#6a8a7a" if not n else "#2a3a3a", "", 6) for x, w, h in ((-100, 260, 420), (220, 220, 520), (520, 260, 460), (840, 260, 540)))
    fu += "" if not n else "".join(R_(x, 760, 50, 60, "#ffd08a", 6, 4) for x in (-40, 120, 280, 600, 700, 900, 1000))
    fu += R_(-320, 1080, 1720, 380, "#c8a07a" if not n else "#3a2a3e", 0, 0) + "".join(R_(x, 1150, 120, 290, "#b88a62" if not n else "#4a3448", 6, 5) + R_(x + 20, 1200, 80, 90, "#ffe8b0" if n else "#e8d0a8", 4, 4) for x in (240, 420, 600))
    br = _barraca(-60, 1440, "#e5383b", n) + _barraca(780, 1440, "#3a8ad8", n)
    lan = ""
    if n:
        lan = P_("M-300,560 C200,640 880,640 1400,560", w=6) + "".join(G_(lanterna(0, 0, .55, ("#e5383b", "#f28a2a")[k % 2]), -200 + k * 160, 620 + 30 * math.sin(k)) for k in range(10))
        lan += "".join(f'<circle cx="{-200+k*160}" cy="{620+30*math.sin(k)}" r="90" fill="#ffb06a" opacity=".2"/>' for k in range(10))
    ch = R_(-320, 1440, 1720, 600, "#a88a6a" if not n else "#4a3a4a", 0, 0) + "".join(R_(-300 + k * 140, 1470 + (k % 2) * 90, 120, 50, "#968060" if not n else "#3a2e3c", 8, 4) for k in range(12))
    return Cen([(a + sky, .05, None), (fu, .35, None), (lan, .6, "balanco"), (br, .85, None), (ch, 1, None)], "")


def casa_banho(t="night"):
    """casa de banho gigante de vários andares, chaminé, ponte vermelha, luzes acesas (desenho nosso)."""
    n = t != "day"
    a = _gr("#2a1a3a", "#a84a5a", -100, 1300) if n else _gr("#7ac0f0", "#e8f6ff", -100, 1300)
    sky = (lua(160, 240, 50) + estrelas(50, 12, 700)) if n else nuvem(200, 260, 1, "#fff", .9)
    edi = ""
    for k, (w, h) in enumerate(((820, 240), (700, 200), (580, 180), (440, 170), (300, 150))):
        yy = 1250 - sum(hh for _, hh in ((820, 240), (700, 200), (580, 180), (440, 170), (300, 150))[:k])
        edi += R_(540 - w / 2, yy - h, w, h, "#c8503a", 0, 7) + "".join(R_(540 - w / 2 + 30 + j * 90, yy - h + 40, 60, h - 80, "#ffd88a" if n else "#f4e2c0", 6, 5) for j in range(int((w - 40) / 90)))
        edi += forma(f"M{540-w/2-60},{yy-h} L{540+w/2+60},{yy-h} L{540+w/2-10},{yy-h-60} L{540-w/2+10},{yy-h-60} Z", "#2a6a5a", "", 7)
    edi += R_(820, 200, 80, 300, "#8a3a2a", 6, 7) + "".join(E_(860 + k * 30, 170 - k * 60, 40 + k * 10, 28 + k * 8, "#e8e0f0", 0, e='opacity=".6"') for k in range(3))
    brilho = '<circle cx="540" cy="900" r="520" fill="#ffd08a" opacity=".12"/>' if n else ""
    edi += R_(-320, 1250, 1720, 200, "#3a4a7a" if n else "#5a9ac8", 0, 0) + _ondas(1260, 1440, "#ffd08a" if n else "#e8f6ff", 17, 14, .5)
    pon = forma("M-320,1360 C100,1250 980,1250 1400,1360 V1420 C980,1310 100,1310 -320,1420 Z", "#e5383b", "", 8) + "".join(R_(x, 1270, 16, 90, "#e5383b", 4, 5) for x in range(-200, 1300, 150))
    ch = R_(-320, 1420, 1720, 600, "#5a4a5a" if n else "#a89a8a", 0, 0)
    return Cen([(a + sky, .05, None), (edi + brilho, .35, None), (pon, .8, None), (ch, 1, None)], "")


def salao_banho():
    """dentro da casa de banho: piso de madeira, tinas de água quente com vapor, cortinas."""
    a = R_(-320, -100, 1720, 1600, "#8a3a2a", 0, 0) + "".join(R_(-320 + k * 200, -100, 30, 1600, "#6a2a1e", 0, 0) for k in range(10))
    cor = "".join(forma(f"M{x},0 h240 v360 C{x+180},420 {x+60},420 {x},360 Z", "#2a6a5a", "", 6) for x in (-80, 900))
    lam = "".join(G_(lanterna(0, 0, .5, "#f28a2a"), x, 260) for x in (260, 540, 820))
    tin = "".join(E_(x, 1300, 220, 70, "#8a5a2e", 8) + E_(x, 1290, 190, 50, "#7ad0e8", 5) + "".join(E_(x - 80 + j * 80, 1180 - j * 20, 40, 60, "#fff", 0, e='opacity=".35"') for j in range(3)) for x in (140, 940))
    ch = R_(-320, 1440, 1720, 600, "#b8823e", 0, 0) + "".join(P_(f"M-320,{1460+k*70} H1400", w=5, c="#8a5a2a") for k in range(9))
    return Cen([(a + cor, .1, None), (lam, .4, "balanco"), (tin, .8, None), (ch, 1, None)], "")


def trem_mar(x_trem=540, t=0.0):
    """trem antigo andando sobre trilhos cobertos de água rasa, pôr do sol (desenho nosso)."""
    a = _gr("#f29a6a", "#ffe4c0", -100, 1100, "#ffbe8a") + solz(820, 760, 110, "#ffd8a0")
    nv = "".join(nuvem(x, y, s, "#ffe8d8", .9) for x, y, s in ((160, 300, 1.2), (700, 220, 1.0), (980, 480, .7)))
    mar = R_(-320, 1000, 1720, 1100, "#6ab0d8", 0, 0) + _ondas(1020, 1900, "#e8f6ff", 16, 30, .55)
    tri = P_("M-320,1180 H1400", w=10, c="#5a646e", x='opacity=".7"') + "".join(R_(-300 + k * 70, 1176, 40, 10, "#6a5a4a", 0, 0, .6) for k in range(25))
    xt = x_trem
    trem = "".join(R_(xt - 420 + k * 290, 960, 270, 200, "#c83a3a", 12, 8) + "".join(R_(xt - 400 + k * 290 + j * 64, 990, 46, 64, "#ffe8b0", 6, 5) for j in range(4)) + E_(xt - 360 + k * 290, 1170, 22, 22, "#2a2a30", 6) + E_(xt - 190 + k * 290, 1170, 22, 22, "#2a2a30", 6) for k in range(3))
    trem += "".join(E_(xt + 80 * k, 1200, 120, 14, "#fff", 0, e='opacity=".35"') for k in range(-3, 4))
    return Cen([(a, .05, None), (nv, .2, "nuvem"), (mar + tri, 1, "mar"), (trem, 1, None)], "")


def ceu_voo():
    """céu noturno roxo-azulado com nuvens grandes, para o voo nas costas do dragão."""
    a = _gr("#141a4a", "#6a5aa8", -100, 2020, "#3a3a7a") + estrelas(90, 14, 1900) + lua(820, 300, 70)
    nv1 = "".join(nuvem(x, y, s, "#b8b0e8", .7) for x, y, s in ((100, 700, 1.6), (900, 900, 1.4), (400, 1200, 1.8)))
    nv2 = "".join(nuvem(x, y, s, "#e0dcff", .85) for x, y, s in ((-50, 1600, 2.4), (800, 1700, 2.2), (400, 1850, 2.6)))
    rio = P_("M-320,1460 C100,1400 400,1520 700,1440 C900,1390 1200,1460 1400,1420", w=26, c="#6ad0ff", x='opacity=".6"')
    return Cen([(a, .05, None), (nv1 + rio, .3, "nuvem"), (nv2, .8, "nuvem")], "")


def sapatinho(x, y, s=1.0, rot=-20):
    o = forma("M-90,0 C-100,-60 -40,-70 0,-60 C40,-50 60,-20 110,-14 C140,-10 140,30 110,34 H-80 C-100,34 -96,10 -90,0 Z", "#f28ab0", '<path d="M-90,22 H130 V40 H-90 Z" fill="#fff"/>', 7)
    return G_(o + P_("M-40,-56 q30,-30 60,0", w=6), x, y, s, rot)


def gota_rio(x, y, s=1.0, t=0.0):
    o = "".join(P_(f"M-300,{k*40} q75,{-20*math.sin(t*3+k)} 150,0 q75,{20*math.sin(t*3+k)} 150,0 q75,-20 150,0 q75,20 150,0", w=14, c=c) for k, c in enumerate(("#6ad0ff", "#3a9ad8", "#bfe8ff")))
    return G_(o, x, y, s)


CENARIOS42 = dict(cidade_pedra=cidade_pedra, cemiterio_morro=cemiterio_morro, ilha_fabrica=ilha_fabrica, sala_portoes=sala_portoes, mar_barco=mar_barco,
                  ceu_misseis=ceu_misseis, calendario_parede=calendario_parede, escritorio_1902=escritorio_1902, fabrica_camera=fabrica_camera,
                  salao_assembleia=salao_assembleia, praia_reveillon=praia_reveillon, tunel_vermelho=tunel_vermelho, rua_espiritos=rua_espiritos,
                  casa_banho=casa_banho, salao_banho=salao_banho, trem_mar=trem_mar, ceu_voo=ceu_voo)
