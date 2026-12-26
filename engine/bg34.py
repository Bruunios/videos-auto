"""Cenários novos (26/12, manhã): bar de blues no galpão (Pecadores — dentro e fora, noite/amanhecer),
clube de blues anos 90, Amazônia (verde x seca), rios voadores, represa com nível, campo de soja, torneira seca,
escritório de consultas espirituais (Mob Psycho — versão nossa), cidade na tempestade psíquica.
Props: violao, torneira, saleiro, aura, contador_pct, gota. Desenhos ORIGINAIS nossos, em camadas (Cen).
"""
import math, random
import bg33 as _b33
globals().update({k: v for k, v in vars(_b33).items() if not k.startswith('__')})
from bichos import OL, P_, E_, G_, forma, esc, cla

W, H = 1080, 1920


def _txt(x, y, t, fs=60, c="#fff", sw=8):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{fs}" fill="{c}" stroke="{OL}" stroke-width="{sw}" paint-order="stroke">{t}</text>'


# ---------------- props ----------------
def violao(x, y, s=1.0, rot=-20, cor="#c8823a"):
    o = forma("M-70,40 C-120,40 -130,130 -80,160 C-130,200 -110,290 0,290 C110,290 130,200 80,160 C130,130 120,40 70,40 C40,40 30,60 0,60 C-30,60 -40,40 -70,40 Z", cor,
              f'<path d="M0,60 C40,70 90,120 70,170 C110,220 90,280 0,286 Z" fill="{esc(cor,.22)}"/>', 7)
    o += E_(0, 150, 34, 34, "#2a1a10", 6) + R_(-60, 222, 120, 20, "#5a3a22", 6, 5)
    o += R_(-16, -230, 32, 290, "#6a4426", 4, 6) + R_(-26, -290, 52, 70, "#4a2e18", 10, 6)
    o += "".join(P_(f"M{d},-226 V230", w=2, c="#f2e6c8") for d in (-9, -3, 3, 9))
    return G_(o, x, y, s) if rot == 0 else f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{o}</g>'


def torneira(x, y, s=1.0, pinga=0, seca=True):
    o = R_(-160, -40, 120, 70, "#c9ced9", 14, 7) + R_(-60, -30, 150, 46, "#d8dce8", 20, 7) + R_(60, -14, 46, 90, "#c9ced9", 10, 7)
    o += R_(-120, -110, 40, 80, "#9aa4b8", 8, 6) + R_(-170, -128, 140, 30, "#e5383b", 12, 6)
    if pinga:
        o += forma("M83,100 C70,126 74,146 83,150 C92,146 96,126 83,100 Z", "#6ad0ff", "", 5)
    if seca:
        o += _txt(84, 220, "...", 70, "#f8f4ec", 6)
    return G_(o, x, y, s)


def saleiro(x, y, s=1.0):
    o = forma("M-60,-90 C-70,-20 -70,60 -56,110 H56 C70,60 70,-20 60,-90 Z", "#f4f4f0", '<path d="M10,-90 C30,-20 30,60 20,110 H56 C70,60 70,-20 60,-90 Z" fill="#d8dce8"/>', 7)
    o += R_(-66, -150, 132, 66, "#9aa4b8", 22, 7) + "".join(f'<circle cx="{a}" cy="-134" r="7" fill="{OL}"/>' for a in (-30, 0, 30))
    o += _txt(0, 40, "SAL", 46, "#3a8ad8", 0)
    return G_(o, x, y, s)


def aura(x, y, r=320, c="#b07aff", n=3):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r*(1-k*.22):.0f}" fill="{c}" opacity="{.10+k*.07:.2f}"/>' for k in range(n)) + \
        "".join(f'<path d="M{x+r*.9*math.cos(a):.0f},{y+r*.9*math.sin(a):.0f} l{40*math.cos(a+1.2):.0f},{40*math.sin(a+1.2):.0f}" stroke="{c}" stroke-width="10" stroke-linecap="round" opacity=".7"/>' for a in [k * 0.785 for k in range(8)])


def contador_pct(v, cor="#b07aff"):
    """medidor de emoção nosso: barra + número grande"""
    o = R_(-300, -70, 600, 140, "#141826", 30, 8) + R_(-280, -50, int(560 * min(v, 100) / 100), 100, cor, 22, 0)
    o += _txt(0, 34, f"{v}%" if isinstance(v, int) else v, 100, "#f8f4ec", 10)
    return o


def gota(x, y, s=1.0, c="#6ad0ff"):
    return G_(forma("M0,-80 C-30,-30 -56,10 -56,40 C-56,74 -30,96 0,96 C30,96 56,74 56,40 C56,10 30,-30 0,-80 Z", c, '<ellipse cx="-20" cy="30" rx="12" ry="22" fill="#fff" opacity=".6"/>', 6), x, y, s)


def morcego(x, y, s=1.0, c="#2a1e2a"):
    return G_(forma("M0,-10 C-30,-40 -80,-50 -130,-30 C-110,-20 -100,0 -96,16 C-76,4 -56,8 -40,20 C-30,4 -14,0 0,10 C14,0 30,4 40,20 C56,8 76,4 96,16 C100,0 110,-20 130,-30 C80,-50 30,-40 0,-10 Z", c, "", 5) + E_(-8, -6, 4, 4, "#e5383b", 0) + E_(8, -6, 4, 4, "#e5383b", 0), x, y, s)


def fantasma(x, y, s=1.0, c="#eae4ff", bravo=False):
    o = forma("M-110,120 C-120,20 -110,-120 0,-130 C110,-120 120,20 110,120 L80,90 L50,130 L20,95 L-10,135 L-40,95 L-70,130 Z", c,
              '<path d="M40,-120 C100,-90 110,20 110,120 L80,90 L60,118 C80,40 70,-60 40,-120 Z" fill="#c8bcf0"/>', 7)
    if bravo:
        o += P_("M-60,-50 L-20,-30 M60,-50 L20,-30", w=8) + E_(-38, -12, 12, 16, OL, 0) + E_(38, -12, 12, 16, OL, 0) + P_("M-30,40 Q0,20 30,40", w=7)
    else:
        o += E_(-38, -20, 14, 20, OL, 0) + E_(38, -20, 14, 20, OL, 0) + E_(0, 30, 18, 24, OL, 0)
    return G_(o, x, y, s)


# ---------------- Pecadores (versão nossa) ----------------
def _algodao(y, seed=3, c="#4a5a3a"):
    r = random.Random(seed)
    o = ""
    for _ in range(26):
        a, b = r.uniform(-200, 1280), y + r.uniform(0, 120)
        o += P_(f"M{a:.0f},{b:.0f} v-50", w=5, c=c) + f'<circle cx="{a:.0f}" cy="{b-56:.0f}" r="14" fill="#f8f4ec" stroke="{OL}" stroke-width="3"/>'
    return o


def juke_fora(t="night"):
    n = t == "night"
    ceu = _gr("#141a3a", "#4a2a5a") if n else _gr("#f2a65a", "#ffe6b0", -100, 1300, "#ff8a6a")
    a = ceu + (estrelas(70, 5) + lua(820, 280, 70) if n else solz(540, 1180, 120, "#ffd27a"))
    fundo = _silh(9, "#2a2a3a" if n else "#8a5a5a", 1180, 80, 200)
    g = "#2a3a2a" if n else "#7a8a4a"
    ch = R_(-320, 1180, 1720, 900, g, 0, 0) + _algodao(1200, 4, "#2a3a2a" if n else "#5a6a3a")
    # galpão de madeira
    mad = "#6a4a32" if n else "#8a5a3a"
    ch += R_(180, 700, 720, 560, mad, 0, 8) + "".join(P_(f"M{x},700 V1260", w=4, c=esc(mad, .3)) for x in range(220, 900, 46))
    ch += forma("M150,710 L540,470 L930,710 Z", "#4a3a2e", "", 8) + R_(470, 980, 140, 280, "#2a1a10", 6, 8)
    ch += (f'<rect x="490" y="1000" width="100" height="250" fill="#ffcf6a" opacity=".55"/>' if n else "")
    ch += R_(260, 820, 140, 110, "#ffcf6a" if n else "#3a2a22", 6, 7) + R_(680, 820, 140, 110, "#ffcf6a" if n else "#3a2a22", 6, 7)
    ch += R_(330, 610, 420, 90, "#2a1a10", 10, 7) + _txt(540, 676, "BLUES", 70, "#ffcf6a" if n else "#e8c08a", 6)
    ch += f'<path d="M180,1260 H900" stroke="{OL}" stroke-width="10"/>'
    frente = moita(-20, 1940, 2.0, esc(g, .25)) + moita(1110, 1950, 2.1, esc(g, .25))
    return Cen([(a, .05, None), (fundo, .4, None), (ch, 1, None)], frente)


def juke_dentro(perigo=False):
    pa = _gr("#3a2418", "#1e120c", -100, 1300) + "".join(P_(f"M{x},-100 V1300", w=5, c="#2a180e") for x in range(-300, 1400, 70))
    pa += "".join(R_(x, 380, 70, 130, "#2a1a10", 4, 5) + "".join(R_(x + 8 + k * 20, 400, 14, 40, c, 4, 3) for k, c in enumerate(("#5ad07a", "#e8a84a", "#8a3a2a"))) for x in (60, 900))
    pa += R_(300, 580, 480, 120, "#1e120c", 12, 7) + _txt(540, 664, "JUKE", 80, "#e5383b" if perigo else "#ffcf6a", 6)
    lz = "".join(P_(f"M{x},-100 V{y}", w=5) + E_(x, y, 30, 30, "#ffcf6a" if not perigo else "#ff6a5a", 5) + f'<path d="M{x-24},{y+20} L{x-200},{y+700} H{x+200} L{x+24},{y+20} Z" fill="#ffcf6a" opacity=".10"/>' for x, y in ((200, 180), (540, 140), (880, 180)))
    # palco + balcão
    ch = R_(-320, 1180, 1720, 900, "#5a3a22", 0, 0) + "".join(P_(f"M-320,{1220+k*90} H1400", w=4, c="#4a2e1a") for k in range(9))
    ch += R_(-320, 1020, 520, 180, "#7a4a2a", 8, 8) + R_(-320, 990, 540, 40, "#9a6a3a", 8, 7)
    ch += R_(700, 1080, 700, 120, "#4a2e1a", 10, 8) + violao(1000, 960, .7, 15)
    if perigo:
        ch += f'<rect x="-320" y="-100" width="1720" height="2200" fill="#8a0a1a" opacity=".18"/>'
    return Cen([(pa, .6, None), (lz, .8, None), (ch, 1, None)], "")


def clube_90():
    pa = _gr("#1a1426", "#3a1e3a", -100, 1300) + "".join(f'<circle cx="{random.Random(k).randint(0,1080)}" cy="{random.Random(k+9).randint(100,1100)}" r="{random.Random(k+3).randint(60,160)}" fill="#c8b8d8" opacity=".05"/>' for k in range(14))
    pa += R_(250, 560, 580, 170, "#141018", 20, 8) + _txt(540, 680, "BLUES BAR", 90, "#ff5ab0", 0) + f'<text x="540" y="680" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="90" fill="none" stroke="#ff9ad0" stroke-width="3">BLUES BAR</text>'
    pa += R_(40, 820, 180, 240, "#2a2034", 10, 6) + _txt(130, 960, "1992", 50, "#6ad0ff", 5)
    lz = f'<path d="M540,-100 L240,1300 H840 Z" fill="#ffe6a8" opacity=".08"/>'
    ch = R_(-320, 1180, 1720, 900, "#2a1e2a", 0, 0) + R_(140, 1160, 800, 60, "#5a2a4a", 10, 7) + R_(-320, 1300, 360, 40, "#4a3a4a", 8, 6) + R_(1040, 1300, 400, 40, "#4a3a4a", 8, 6)
    return Cen([(pa, .6, None), (lz, .9, None), (ch, 1, None)], "")


# ---------------- Amazônia ----------------
def _arv_tropical(x, y, s, c, seca=False):
    if seca:
        tr = "#6a5040"
        o = P_("M0,0 V-300 M0,-200 L-90,-300 M0,-240 L80,-340 M-50,-260 l-40,-30 M40,-300 l30,-40", w=22, c=OL) + P_("M0,0 V-300 M0,-200 L-90,-300 M0,-240 L80,-340 M-50,-260 l-40,-30 M40,-300 l30,-40", w=12, c=tr)
        return G_(o, x, y, s)
    o = R_(-18, -300, 36, 300, "#7a5236", 6, 6)
    o += "".join(E_(a, b, r, r * .8, c if k % 2 else esc(c, .12), 6) for k, (a, b, r) in enumerate(((-90, -330, 110), (90, -340, 120), (0, -420, 140), (-40, -300, 90), (60, -290, 90))))
    return G_(o, x, y, s)


def amazonia(seca=False):
    if seca:
        a = _gr("#e8b878", "#ffe2a8", -100, 1300) + solz(820, 300, 110, "#ffcf6a")
    else:
        a = _gr("#4fb4f5", "#dff5ff", -100, 1300) + nuvem(240, 300, 1.0) + nuvem(800, 420, .8)
    r = random.Random(7)
    fundo = "".join(_arv_tropical(r.uniform(-150, 1230), 1100 + r.uniform(0, 60), .7, "#2f7a3a" if not seca else "#8a7a5a", seca) for _ in range(16))
    meio = "".join(_arv_tropical(x, 1240, 1.0, "#3f9a3c", seca) for x in (-60, 200, 470, 760, 1040))
    if seca:
        ch = R_(-320, 1230, 1720, 900, "#c8a070", 0, 0) + "".join(P_(f"M{x},{y} l40,30 l-20,40 l50,20", w=5, c="#8a6a40") for x, y in ((100, 1400), (420, 1520), (760, 1380), (300, 1700), (880, 1640), (600, 1800)))
        ch += f'<path d="M-320,1600 C100,1560 500,1640 1400,1580" stroke="#a8804a" stroke-width="40" fill="none" opacity=".4"/>'
    else:
        ch = R_(-320, 1230, 1720, 900, "#3f8f3c", 0, 0) + f'<path d="M-320,1580 C100,1520 500,1660 1400,1560 V1700 C500,1780 100,1660 -320,1720 Z" fill="#3a8ad8" stroke="{OL}" stroke-width="6"/>' + capim(1300, "#2f6a2c", 20, 2)
    frente = (_arv_tropical(-80, 2000, 1.8, "#2f7a3a", seca) + _arv_tropical(1160, 2000, 1.9, "#2f7a3a", seca))
    return Cen([(a, .05, None), (fundo, .4, None), (meio, .7, None), (ch, 1, None)], frente)


def rios_voadores(forte=True):
    a = _gr("#3a8ad8", "#cfeeff", -100, 1300)
    rio = "".join(f'<path d="M-200,{y} C200,{y-120} 600,{y+100} 1300,{y-60}" stroke="#ffffff" stroke-width="{70 if forte else 26}" fill="none" opacity="{.55 if forte else .25}" stroke-linecap="round"/>' for y in (520, 640, 760))
    rio += "".join(gota(x, y, .4) for x, y in ((150, 470), (460, 600), (760, 520), (1000, 700)) if forte)
    rio += _txt(840, 380, "→ SUDESTE", 54, "#f8f4ec", 6)
    r = random.Random(3)
    fl = "".join(_arv_tropical(r.uniform(-150, 1230), 1250 + r.uniform(0, 80), .8, "#3f9a3c") for _ in range(14))
    ch = R_(-320, 1260, 1720, 900, "#2f7a3a", 0, 0) + "".join(f'<path d="M{x},1250 q-10,-80 0,-160" stroke="#ffffff" stroke-width="12" fill="none" opacity=".5" stroke-linecap="round"/>' for x in (120, 380, 640, 900))
    return Cen([(a, .05, None), (rio, .3, "nuvem"), (fl, .7, None), (ch, 1, None)], "")


def represa(nivel=1.0):
    a = _gr("#6ab8f0", "#e6f6ff", -100, 1300) + solz(860, 260, 80)
    mor = forma("M-320,1100 C0,700 300,760 540,900 C760,700 1100,760 1400,1000 V1300 H-320 Z", "#7aa05a", "", 6)
    y = 1150 + 700 * (1 - nivel)
    ch = forma("M-320,1100 L1400,1100 V2100 H-320 Z", "#b8946a", "", 0)
    ch += f'<path d="M-320,{y} H1400 V2100 H-320 Z" fill="#3a8ad8" stroke="{OL}" stroke-width="6"/>' + f'<path d="M-320,{y+30} H1400" stroke="#9ad6ff" stroke-width="10" opacity=".7"/>'
    ch += R_(860, 1050, 70, 800, "#d8dce8", 8, 7) + "".join(P_(f"M860,{1100+k*120} h40", w=5) + _txt(960, 1115 + k * 120, f"{100-k*20}%", 34, "#141826", 0) for k in range(6))
    return Cen([(a, .05, None), (mor, .5, None), (ch, 1, None)], "")


def soja(seca=False):
    a = _gr("#f0b070", "#ffe6b8", -100, 1300) if seca else _gr("#4fb4f5", "#dff5ff", -100, 1300)
    a += solz(800, 280, 100, "#ffcf6a")
    c = "#b8a05a" if seca else "#5ab04a"
    lin = "".join(P_(f"M{540+(k-6)*40},1180 L{540+(k-6)*260},2100", w=40, c=c) + P_(f"M{540+(k-6)*40},1180 L{540+(k-6)*260},2100", w=40 if False else 6, c=esc(c, .3)) for k in range(13))
    ch = R_(-320, 1180, 1720, 900, "#8a6a40" if seca else "#6a5030", 0, 0) + lin
    ch += R_(80, 1000, 220, 180, "#e8e4dc", 6, 7) + forma("M60,1010 L190,920 L320,1010 Z", "#e5383b", "", 7)
    return Cen([(a, .05, None), (ch, 1, None)], "")


# ---------------- Mob Psycho (versão nossa) ----------------
def escritorio_consultas():
    pa = _gr("#e8dcc8", "#d0c0a8", -100, 1300) + R_(160, 260, 760, 130, "#2a3a5a", 14, 8) + _txt(540, 350, "CONSULTAS ESPIRITUAIS", 56, "#f2c94c", 0)
    pa += R_(80, 470, 300, 380, "#bfe2ff", 8, 8) + P_("M230,470 V850 M80,660 H380", w=8)
    pa += R_(700, 480, 300, 200, "#f8f4ec", 6, 6) + _txt(850, 560, "R$ 99", 60, "#e5383b", 0) + _txt(850, 640, "POR FANTASMA", 30, "#141826", 0)
    ch = R_(-320, 1180, 1720, 900, "#8a6a4a", 0, 0) + "".join(P_(f"M{x},1180 L{540+(x-540)*2.2},2100", w=4, c="#6a4a32") for x in range(-300, 1400, 120))
    ch += R_(140, 1060, 800, 60, "#5a3a22", 10, 8) + R_(180, 1120, 40, 240, "#4a2e18", 6, 6) + R_(860, 1120, 40, 240, "#4a2e18", 6, 6) + saleiro(780, 1000, .55)
    return Cen([(pa, .6, None), (ch, 1, None)], "")


def cidade_psiquica(forte=1.0):
    a = _gr("#1a0e2e", "#6a3aa8", -100, 1300) + "".join(f'<path d="M{x},-100 L{x+40},300 L{x-20},360 L{x+60},800" stroke="#e8d0ff" stroke-width="10" fill="none" opacity="{.6*forte:.2f}"/>' for x in (180, 720))
    a += aura(540, 600, 520 * forte, "#c08aff", 4)
    pr = _linha(8, ["#3a2a5a", "#4a3a6a", "#2a2a4a"], 1260, 400, 860, True)
    r = random.Random(4)
    detr = "".join(R_(r.randint(-100, 1100), r.randint(300, 1100), r.randint(30, 90), r.randint(30, 90), "#5a4a7a", 6, 5) for _ in range(int(10 * forte)))
    ch = R_(-320, 1250, 1720, 900, "#2a2238", 0, 0) + "".join(P_(f"M{x},{1300+r.randint(0,400)} l60,40 l-30,50 l70,30", w=6, c="#c08aff") for x in (100, 400, 700, 950))
    return Cen([(a, .05, None), (pr, .5, None), (detr, .7, "nuvem"), (ch, 1, None)], "")


def escola_patio():
    a = _gr("#6ab8f0", "#e6f6ff", -100, 1300) + nuvem(260, 300, .9)
    es = R_(80, 600, 920, 650, "#f0e0c0", 0, 8) + "".join(R_(140 + k * 210, 700 + j * 200, 140, 120, "#9ad6ff", 6, 6) for k in range(4) for j in range(2)) + R_(440, 300, 200, 300, "#e8d0a8", 0, 8) + E_(540, 420, 60, 60, "#f8f4ec", 6)
    ch = R_(-320, 1250, 1720, 900, "#c8b088", 0, 0) + arvore(40, 1360, 1.1) + arvore(1040, 1360, 1.15)
    return Cen([(a, .05, None), (es, .5, None), (ch, 1, None)], "")


CENARIOS_34 = dict(juke_fora=juke_fora, juke_dentro=juke_dentro, clube_90=clube_90, amazonia=amazonia, rios_voadores=rios_voadores, represa=represa,
                   soja=soja, escritorio_consultas=escritorio_consultas, cidade_psiquica=cidade_psiquica, escola_patio=escola_patio)
