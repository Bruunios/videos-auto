"""Cenários e objetos novos (31/12, manhã) — desenhos ORIGINAIS, em camadas (Cen).
Filme em Minutos (filme do ogro do pântano — versão NOSSA, "descubra qual é"): pântano com cabana de barro, castelo cercado
de lava, alto da torre, salão do casamento, pôr do sol no campo. Objetos: burro falante (nosso: caramelo, focinho creme,
lenço vermelho), dragoa (nossa: roxa com barriga verde-água, asas batendo), criaturinhas de conto de fadas, beijo/feitiço.
ImaginaSó (terremoto em SP): avenida de arranha-céus, túnel do metrô, mapa das placas, sismógrafo, casinha rachada do sertão.
Objetos: arranha-céus que balançam, gelatina, copo tremendo, mesa, ondas no chão.
Studio Anime Flash (mundo onde quase todos têm poder — versão NOSSA): praia lotada de lixo, escola de heróis, rua da cidade
com fumaça. Objetos: monstro de lodo (nosso: roxo-amarronzado), robô gigante (nosso: laranja com 1 olho), fio de cabelo,
explosão de soco, mão apontando."""
import math, random
import bg43 as _b43
globals().update({k: v for k, v in vars(_b43).items() if not k.startswith('__')})
from bichos import OL, P_, E_, G_, forma, esc, cla, olhos, boch, quad
from bg import heart

W, H = 1080, 1920
_T = lambda x, y, t, fs=40, c="#2b2833", a="middle", w=800: f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Poppins" font-weight="{w}" font-size="{fs}" fill="{c}">{t}</text>'
sin, cos, pi = math.sin, math.cos, math.pi


# ================================ FILMES ================================
def pantano(t="day"):
    """pântano nosso: água esverdeada, juncos, troncos tortos e cabana redonda de barro com teto de palha."""
    n = t == "night"
    a = _gr("#1e2a4a", "#3a5a5a") + estrelas(60) + lua(820, 300, 60) if n else _gr("#9ad0c0", "#e8f2c8", -100, 1300) + solz(250, 330, 70, "#fff0a0")
    fu = "".join(forma(f"M{x},1300 C{x+20},{1000-h} {x+60},{900-h} {x+110},{1300} Z", "#3a5a3a" if n else "#6a9a5a", "", 0) for x, h in ((-80, 60), (120, 160), (330, 20), (560, 120), (780, 200), (960, 40)))
    tr = ""
    for x, s in ((90, 1.0), (930, .8)):
        tr += G_(forma("M-30,0 C-40,-160 -10,-300 -60,-420 L-20,-430 C20,-320 30,-160 30,0 Z", "#5a4030" if not n else "#3a2a22", '<path d="M-10,-40 V-300" stroke="#000" stroke-width="6" opacity=".15"/>')
                 + forma("M-60,-420 C-160,-440 -200,-380 -150,-350 M-40,-420 C40,-480 120,-440 90,-400", "none", "", 7)
                 + "".join(E_(dx, dy, 70, 40, "#4a7a3a" if not n else "#2a4a2a", 5) for dx, dy in ((-120, -400), (60, -440), (-30, -470))), x, 1330, s)
    cab = G_(forma("M-170,0 C-180,-120 -120,-200 0,-200 C120,-200 180,-120 170,0 Z", "#a8784a", '<path d="M-170,-40 H170" stroke="#000" stroke-width="10" opacity=".1"/><circle cx="-70" cy="-90" r="14" fill="#7a5030"/><circle cx="60" cy="-130" r="10" fill="#7a5030"/>')
             + forma("M-210,-150 C-150,-300 150,-300 210,-150 C120,-180 -120,-180 -210,-150 Z", "#e0b84a", "".join(f'<path d="M{x},-160 L{x+20},-260" stroke="#b8902a" stroke-width="5"/>' for x in range(-180, 200, 40)))
             + R_(-50, -130, 100, 130, "#5a3a22", 40, 6) + R_(80, -120, 60, 50, "#ffe08a" if n else "#3a2a1a", 8, 5)
             + R_(150, -260, 34, 80, "#8a6a5a", 4, 5), 560, 1360, 1.0)
    agua = R_(-320, 1360, 1720, 700, "#4a6a4a" if n else "#7a9a5a", 0, 0) + "".join(E_(x, y, 120, 14, "#fff", 0, e='opacity=".12"') for x, y in ((150, 1500), (700, 1600), (400, 1750), (950, 1460)))
    jun = "".join(P_(f"M{x},1520 q{8*((x//40)%3-1)},-120 {4},-200", w=7, c="#3a5a2a") + E_(x + 4, 1320, 10, 30, "#7a4a2a", 4) for x in range(-20, 1100, 95))
    chao = forma("M-320,1400 C200,1360 700,1440 1400,1390 V1560 C700,1600 200,1520 -320,1560 Z", "#8a7a4a" if not n else "#4a4a32", "", 6)
    return Cen([(a, .05, None), (fu, .3, None), (tr, .6, None), (cab + agua + chao + jun, 1, None)], "")


def castelo_lava():
    """castelo escuro no alto de um morro, cercado de um rio de lava, ponte de corda."""
    a = _gr("#2a0e1e", "#a83a2a", -100, 1400, "#e5683a")
    fu = "".join(forma(f"M{x},1200 L{x+120},{820-h} L{x+260},1200 Z", "#3a1a22", "", 0) for x, h in ((-100, 0), (180, 120), (560, 40), (840, 160)))
    cas = G_(R_(-260, -420, 520, 420, "#4a3a4a", 0, 8) + "".join(R_(x, -480, 50, 60, "#4a3a4a", 0, 6) for x in range(-260, 260, 90))
             + R_(-330, -760, 150, 760, "#5a4a5a", 0, 8) + forma("M-350,-760 L-255,-900 L-160,-760 Z", "#7a2a3a")
             + R_(180, -640, 150, 640, "#5a4a5a", 0, 8) + forma("M160,-640 L255,-780 L350,-640 Z", "#7a2a3a")
             + R_(-280, -560, 50, 70, "#ffd06a", 20, 5) + R_(230, -460, 50, 70, "#ffd06a", 20, 5) + R_(-70, -200, 140, 200, "#2a1a22", 70, 7), 540, 1180, .95)
    lava = R_(-320, 1260, 1720, 800, "#ff6a1e", 0, 0) + "".join(E_(x, y, r, r * .4, "#ffd23a", 0, e='opacity=".7"') for x, y, r in ((120, 1400, 90), (520, 1600, 140), (900, 1380, 80), (300, 1800, 120), (850, 1760, 100)))
    lava += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffe08a" opacity=".55"/>' for x, y, r in ((200, 1320, 20), (640, 1450, 26), (980, 1550, 18), (420, 1700, 22)))
    ponte = P_("M-100,1440 Q540,1560 1180,1420", w=14, c="#6a4a2a") + "".join(R_(x, 1440 + int(110 * math.sin((x + 100) / 1280 * pi)) - 10, 46, 20, "#a8784a", 4, 4) for x in range(-60, 1160, 70))
    return Cen([(a, .05, None), (fu, .25, None), (cas, .6, None), (lava + ponte, 1, None)], "")


def torre_alta(t="day"):
    """alto da torre (de dentro): janela redonda, cama de dossel, pedras."""
    n = t == "night"
    a = _gr("#5a4a5a", "#3a2e3a")
    ped = "".join(R_(x + (60 if (y // 110) % 2 else 0), y, 120, 100, "#6a5a6a" if (x + y) % 3 else "#5e4e5e", 10, 4) for y in range(0, 1500, 110) for x in range(-120, 1180, 120))
    jan = E_(540, 560, 230, 260, "#1e2a5a" if n else "#ffc08a", 10) + (lua(600, 520, 60) if n else solz(560, 640, 80, "#ffe07a")) + P_("M540,300 V820 M310,560 H770", w=12, c="#3a2a2a")
    cama = R_(120, 1130, 840, 220, "#c84a5a", 30, 7) + R_(100, 1100, 880, 60, "#f8f4ec", 30, 6) + R_(110, 820, 40, 560, "#6a4a2a", 10, 6) + R_(930, 820, 40, 560, "#6a4a2a", 10, 6) + forma("M110,820 Q540,700 970,820 V880 Q540,780 110,880 Z", "#e8607a")
    ch = R_(-320, 1440, 1720, 600, "#4a3a3a", 0, 0)
    return Cen([(a + ped, .2, None), (jan, .4, None), (cama + ch, 1, None)], "")


def salao_casamento(por_do_sol=False):
    """salão do casamento: vitral grande (que mostra o sol se pondo), bandeirolas roxas, altar, convidados em silhueta."""
    a = _gr("#e8d8c8", "#c8b4a4")
    vit = E_(540, 520, 260, 330, "#ff9a5a" if por_do_sol else "#8ad0ff", 10) + (solz(540, 700, 120, "#ff6a3a") if por_do_sol else "") + P_("M540,190 V850 M280,520 H800 M360,300 L720,740 M720,300 L360,740", w=9, c="#5a4a3a")
    ban = "".join(forma(f"M{x},140 h70 v220 l-35,-40 l-35,40 Z", "#7a2a9a", "", 5) for x in (60, 200, 810, 950))
    alt = R_(300, 1150, 480, 120, "#f8f4ec", 14, 7) + R_(330, 1270, 420, 30, "#d8c8b8", 6, 5)
    conv = "".join(E_(x, 1500, 60, 90, "#8a6a8a", 0, e='opacity=".5"') + E_(x, 1380, 40, 40, "#8a6a8a", 0, e='opacity=".5"') for x in (-20, 120, 960, 1100))
    ch = R_(-320, 1440, 1720, 600, "#a88a7a", 0, 0) + R_(380, 1440, 320, 600, "#c8323a", 0, 0)
    tint_ = R_(-320, -100, 1720, 2200, "#ff6a2a", 0, 0, .18) if por_do_sol else ""
    return Cen([(a + vit + ban, .3, None), (alt, .7, None), (conv + ch + tint_, 1, None)], "")


def campo_por_do_sol():
    a = _gr("#3a2a6a", "#ff9a5a", -100, 1300, "#ffcf6a") + solz(540, 1180, 160, "#ff7a3a")
    mo = forma("M-320,1250 C100,1100 500,1220 800,1120 C1000,1060 1200,1150 1400,1120 V1500 H-320 Z", "#6a4a7a", "", 0)
    ch = forma("M-320,1380 C300,1320 800,1420 1400,1360 V2100 H-320 Z", "#8a5a6a", "", 6) + capim(1440, "#5a3a5a", 22, 4)
    return Cen([(a, .05, None), (mo, .4, None), (ch, 1, None)], "")


def burro(x, y, s=1.0, flip=False, expr="normal", t=0, run=0, look=(0, 0), rot=0, fala=True):
    """burro NOSSO: caramelo, focinho creme, crina escura, orelhonas, lenço vermelho (marca). Boca mexe (fala=True)."""
    c = "#b8865a"; p = "#4a3426"; w = 12 * sin(2 * pi * 1.3 * t) if t else 0
    rabo = f'<g transform="rotate({w:.1f} -88 -26)">' + P_("M-88,-30 C-118,-14 -112,24 -112,40", w=12) + forma("M-122,34 q10,-6 20,0 q6,26 -10,40 q-16,-14 -10,-40 Z", p) + '</g>'
    det = f'<path d="M-60,-62 C-20,-70 20,-70 40,-62" stroke="{p}" stroke-width="14" fill="none" stroke-linecap="round"/>'
    bo = 6 + 8 * abs(sin(t * 11)) if (fala and t) else 6
    ore = "".join(f'<g transform="rotate({k*14 + 6*sin(t*3+k):.1f} {84+k*24} -130)">' + forma(f"M{80+k*24},-130 C{70+k*24},-200 {80+k*24},-250 {96+k*24},-256 C{112+k*24},-250 {114+k*24},-200 {104+k*24},-130 Z", c, f'<ellipse cx="{94+k*24}" cy="-190" rx="7" ry="40" fill="#e8b8a8"/>') + '</g>' for k in (-1, 1))
    crina = "".join(forma(f"M{40+k*16},-150 q10,-30 22,0 Z", p, "", 4) for k in range(5))
    H = "M40,-110 C40,-150 70,-160 100,-160 C130,-160 158,-146 160,-110 L176,-40 C180,-10 160,6 120,6 C80,6 54,-6 54,-40 Z"
    cab = ore + crina + forma(H, c, f'<ellipse cx="118" cy="-24" rx="58" ry="36" fill="#f2dcc0"/>')
    cab += olhos(100, -102, 24, 14, "#4a2a1a", expr, look) + f'<ellipse cx="104" cy="-34" rx="6" ry="5" fill="{p}"/><ellipse cx="136" cy="-34" rx="6" ry="5" fill="{p}"/>'
    cab += f'<path d="M86,-10 Q118,{-10+bo:.0f} 150,-12" fill="#7a2a3a" stroke="{OL}" stroke-width="5"/>' + f'<rect x="108" y="-12" width="20" height="10" fill="#fff" stroke="{OL}" stroke-width="3"/>'
    len_ = forma("M30,-36 Q70,0 110,-20 L120,6 Q70,26 24,-6 Z", "#e5383b", "", 5) + forma("M60,-4 l-10,44 l26,-10 Z", "#e5383b", "", 5)
    return G_(quad(c, "#e8d0b0", cab, det, rabo, t, run, p, lp=56, w=22, pescoco=len_), x, y, s * 1.5, rot, flip)


def dragoa(x, y, s=1.0, flip=False, expr="normal", t=0, apaixonada=False, fogo=False):
    """dragoa NOSSA: roxa, barriga verde-água, chifrinhos dourados, cílios longos, asas batendo. pés em y."""
    c, b2 = "#8a4ac8", "#6ae0c8"; bat = 18 * sin(t * 6)
    asa = "".join(f'<g transform="rotate({k*bat:.1f} {k*40} -300)">' + forma(f"M{k*40},-300 L{k*300},-560 L{k*260},-420 L{k*330},-380 L{k*230},-300 L{k*280},-230 Z", "#6a2a9a", f'<path d="M{k*40},-300 L{k*300},-560 M{k*40},-300 L{k*330},-380" stroke="#c8a0f0" stroke-width="5"/>') + '</g>' for k in (-1, 1))
    cauda = P_(f"M-60,-60 C-260,-40 -300,{-160+20*sin(t*3):.0f} -380,{-120+30*sin(t*3):.0f}", w=60) + P_(f"M-60,-60 C-260,-40 -300,{-160+20*sin(t*3):.0f} -380,{-120+30*sin(t*3):.0f}", w=46, c=c) + forma(f"M-400,{-150+30*sin(t*3):.0f} l-40,10 l30,36 Z", "#f2c94c")
    corpo = forma("M-150,0 C-190,-120 -140,-330 0,-340 C140,-330 190,-120 150,0 Z", c, f'<ellipse cx="0" cy="-130" rx="90" ry="150" fill="{b2}"/>' + "".join(f'<path d="M-70,{-60-k*50} Q0,{-40-k*50} 70,{-60-k*50}" stroke="#3aa890" stroke-width="5" fill="none"/>' for k in range(4)))
    pes = E_(-80, 0, 60, 26, c) + E_(80, 0, 60, 26, c)
    pesc = P_("M0,-320 C10,-420 40,-480 60,-540", w=90) + P_("M0,-320 C10,-420 40,-480 60,-540", w=74, c=c)
    hx, hy = 70, -600 + 8 * sin(t * 2.2)
    cab = forma(f"M{hx-90},{hy} C{hx-90},{hy-80} {hx+40},{hy-100} {hx+150},{hy-40} C{hx+170},{hy+10} {hx+120},{hy+50} {hx},{hy+50} C{hx-60},{hy+50} {hx-90},{hy+30} {hx-90},{hy} Z", c, f'<ellipse cx="{hx+110}" cy="{hy+20}" rx="50" ry="26" fill="{b2}"/>')
    cab += "".join(forma(f"M{hx+dx},{hy-60} l-14,-70 l40,52 Z", "#f2c94c", "", 5) for dx in (-40, 10))
    cab += olhos(hx + 10, hy - 14, 34, 18, "#e5383b" if not apaixonada else "#e84a8a", expr) + P_(f"M{hx-40},{hy-40} l-14,-16 M{hx-26},{hy-44} l-6,-20 M{hx+40},{hy-40} l8,-20", w=5)
    cab += f'<circle cx="{hx+134}" cy="{hy+4}" r="7" fill="{OL}"/>' + P_(f"M{hx+60},{hy+34} Q{hx+110},{hy+48} {hx+150},{hy+24}", w=5)
    if apaixonada:
        cab += boch(hx + 10, hy + 18, 40, 14) + "".join(heart(hx + dx, hy - 160 - 30 * abs(sin(t * 3 + dx)), .35) for dx in (-60, 60))
    fg = ""
    if fogo:
        L = 260 + 60 * sin(t * 14)
        fg = forma(f"M{hx+160},{hy+10} C{hx+160+L*.5},{hy-60} {hx+160+L},{hy-20} {hx+160+L},{hy+20} C{hx+160+L},{hy+60} {hx+160+L*.5},{hy+90} {hx+160},{hy+30} Z", "#ff8a1e", f'<ellipse cx="{hx+200+L*.3:.0f}" cy="{hy+20}" rx="{L*.35:.0f}" ry="26" fill="#ffd23a"/>', 5)
    return G_(cauda + asa + corpo + pes + pesc + cab + fg, x, y, s * .8, 0, flip)


def criaturinhas(x, y, s=1.0, t=0):
    """bando de criaturas de conto de fadas NOSSAS: 3 porquinhos de capa, fadinha, boneco de madeira, ratinhos de óculos."""
    o = ""
    for k, (dx, cor) in enumerate(((-300, "#f5a3b4"), (-200, "#f5a3b4"), (-100, "#f5a3b4"))):
        py = -abs(sin(t * 6 + k)) * 24
        o += G_(E_(0, -50, 46, 50, cor) + E_(0, -110, 38, 34, cor) + E_(0, -104, 14, 10, "#e5788a", 4) + olhos(0, -122, 14, 7, "#2a1a1a") + forma("M-40,-90 L40,-90 L50,-10 L-50,-10 Z", ["#3a8ad8", "#e5383b", "#5ad07a"][k], "", 4), dx, py, 1)
    fx_ = 120 + 40 * sin(t * 2); fy = -260 + 30 * sin(t * 3)
    o += G_(E_(-30, -10, 34, 16, "#bfe9fa", 3, e=f'opacity=".8" transform="rotate({-30+20*sin(t*20):.0f})"') + E_(30, -10, 34, 16, "#bfe9fa", 3, e=f'opacity=".8" transform="rotate({30-20*sin(t*20):.0f})"') + E_(0, 0, 18, 30, "#ff7ab0") + E_(0, -40, 18, 18, "#f2d6bc") + olhos(0, -42, 7, 4, "#2a1a1a"), fx_, fy, 1)
    o += G_(R_(-24, -150, 48, 110, "#c8945a", 10, 5) + E_(0, -180, 32, 32, "#d8a86a") + R_(20, -186, 50 + 10 * abs(sin(t)), 12, "#d8a86a", 6, 4) + olhos(-4, -184, 12, 6, "#2a1a1a"), 300, 0, 1)
    for k, dx in enumerate((-460, -400)):
        o += G_(E_(0, -30, 30, 26, "#a89a90") + E_(-16, -54, 12, 12, "#a89a90") + E_(16, -54, 12, 12, "#a89a90") + E_(0, -36, 22, 8, "#2b2833", 0) + f'<circle cx="-9" cy="-36" r="8" fill="none" stroke="#fff" stroke-width="3"/><circle cx="9" cy="-36" r="8" fill="none" stroke="#fff" stroke-width="3"/>', dx, -abs(sin(t * 7 + k)) * 16, 1)
    return G_(o, x, y, s)


def placa_proibido(x, y, s=1.0, txt="PROIBIDO"):
    return G_(R_(-14, 0, 28, 260, "#7a5a3a", 4, 5) + R_(-170, -100, 340, 120, "#f8f4ec", 10, 6) + _T(0, -24, txt, 52, "#e5383b", w=900), x, y, s)


# ================================ IMAGINASÓ ================================
def avenida_sp(t="day"):
    """avenida larga de arranha-céus de vidro (genérica, versão nossa), canteiro, faixa de pedestre."""
    n = t == "night"
    a = _gr("#141a48", "#4a4a92") + estrelas(40) if n else _gr("#6ab8ee", "#e0f2ff", -100, 1300) + solz(860, 260, 70)
    fu = _silh(11, "#3a3a7a" if n else "#a8c8e8", 1200, 500, 1000)
    pr = _linha(21, ["#4a5a90", "#3f4a7a"] if n else ["#7a9ab8", "#9ab0c8", "#6a8aa8", "#a8b8c8"], 1240, 700, 1150, n)
    rua = R_(-320, 1240, 1720, 800, "#4a4a5a" if n else "#6a6a78", 0, 0) + "".join(R_(x, 1560, 60, 200, "#f8f4ec", 4, 0) for x in range(-200, 1300, 110))
    rua += R_(-320, 1230, 1720, 40, "#c8c0b8", 0, 5) + poste(130, 1260, .9, n) + poste(950, 1260, .9, n)
    return Cen([(a, .05, None), (fu, .3, None), (pr, .65, None), (rua, 1, None)], "")


def predios_balanco(x, y, s=1.0, t=0, amp=1.0, noite=False):
    """3 arranha-céus que balançam como gelatina (skew no tempo). pés em y."""
    o = ""
    for k, (dx, w, h, c) in enumerate(((-300, 220, 1000, "#7a9ab8"), (0, 260, 1250, "#5a7aa0"), (300, 220, 900, "#9ab0c8"))):
        sk = amp * 9 * sin(t * 7 + k * 1.3)
        jan = "".join(R_(dx - w // 2 + 24 + i * 52, -h + 40 + j * 80, 34, 50, "#ffdf7a" if (noite and (i + j + k) % 3) else ("#2e3360" if noite else "#cdeefc"), 4, 3) for j in range((h - 80) // 80) for i in range((w - 30) // 52))
        o += f'<g transform="translate({dx},0) skewX({sk:.1f}) translate({-dx},0)">' + R_(dx - w // 2, -h, w, h, c, 0, 7) + jan + R_(dx - w // 2 - 10, -h - 16, w + 20, 26, cla(c, .2), 4, 6) + '</g>'
    return G_(o, x, y, s)


def gelatina(x, y, s=1.0, t=0, amp=1.0):
    k = amp * .12 * sin(t * 12)
    return G_(E_(0, 10, 200, 30, "#f8f4ec") + f'<g transform="scale({1+k:.3f},{1-k:.3f})">' + forma("M-150,0 C-160,-120 -120,-200 0,-210 C120,-200 160,-120 150,0 Z", "#ff4a6a", '<path d="M-110,-150 Q-60,-190 0,-190" stroke="#fff" stroke-width="16" opacity=".5" fill="none" stroke-linecap="round"/><ellipse cx="0" cy="-60" rx="120" ry="40" fill="#c8203a" opacity=".3"/>', 7) + '</g>', x, y, s)


def copo(x, y, s=1.0, t=0, treme=True):
    d = 8 * sin(t * 40) if treme else 0
    agua = f'<path d="M-62,-120 Q0,{-130+14*sin(t*25) if treme else -120:.0f} 62,-120 L54,-10 H-54 Z" fill="#8ad0ff" opacity=".8"/>'
    return G_(f'<g transform="rotate({d:.1f})">' + agua + P_("M-70,-200 L-56,0 H56 L70,-200", w=7) + '<path d="M-50,-180 L-40,-30" stroke="#fff" stroke-width="10" opacity=".6"/></g>', x, y, s)


def mapa_placas(t=0):
    """cartão: mapa simplificado da América do Sul (nosso), borda da placa em vermelho na costa oeste, Brasil no meio."""
    a = _gr("#1e3a5a", "#2a5a7a") + "".join(E_(x, y, 200, 40, "#fff", 0, e='opacity=".05"') for x, y in ((200, 400), (800, 1600)))
    sa = "M430,300 C560,280 720,360 820,480 C900,580 880,700 820,800 C760,960 680,1100 600,1260 C560,1360 520,1480 470,1600 C440,1660 420,1560 430,1460 C440,1300 400,1100 360,900 C330,760 300,620 330,480 C350,380 380,310 430,300 Z"
    br = "M470,420 C600,400 760,470 810,580 C840,680 780,800 700,900 C640,980 600,1060 560,1120 C520,1060 490,980 470,900 C450,780 440,640 450,520 Z"
    o = forma(sa, "#5ab06a", "", 7) + forma(br, "#ffd23a", '<path d="M470,700 H820" stroke="#e8b81a" stroke-width="10" opacity=".4"/>', 6)
    pul = .5 + .5 * sin(t * 8)
    o += P_("M400,260 C320,500 290,800 360,1100 C390,1300 420,1500 430,1660", w=22, c="#e5383b", x=f'stroke-dasharray="40 24" opacity="{.6+.4*pul:.2f}"')
    o += _T(250, 1200, "BORDA", 52, "#ff6a6a", w=900) + _T(250, 1256, "DA PLACA", 40, "#ff6a6a", w=800) + _T(640, 760, "BRASIL", 56, "#2b2833", w=900)
    o += f'<circle cx="640" cy="680" r="{24+10*pul:.0f}" fill="#e5383b" opacity=".8"/>'
    return Cen([(a, .1, None), (o, 1, None)], "")


def sismografo(x, y, s=1.0, t=0, forte=1.0):
    """sismógrafo: papel correndo e agulha riscando a onda (forte = amplitude)."""
    pts = " ".join(f"{-360+i*8},{-20*forte*sin(i*.7+t*30)*(.3+.7*abs(sin(i*.05+t))):.0f}" for i in range(80))
    return G_(R_(-400, -260, 800, 420, "#f8f4ec", 20, 8) + "".join(f'<path d="M-380,{yy} H380" stroke="#c8d8e8" stroke-width="3"/>' for yy in range(-220, 140, 40)) + f'<polyline points="{pts}" fill="none" stroke="#e5383b" stroke-width="7" stroke-linejoin="round"/>'
              + R_(260, -320, 30, 300, "#5a5a6a", 8, 5) + E_(275, -20 * forte * sin(t * 30), 14, 14, OL, 0), x, y, s)


def tunel_metro(luz=True):
    a = _gr("#2a2a34", "#1e1e26")
    arc = forma("M-100,1500 V600 C-100,200 1180,200 1180,600 V1500 Z", "#3a3a48", "".join(f'<path d="M{x},300 V1500" stroke="#2a2a36" stroke-width="8"/>' for x in range(0, 1100, 140)), 0)
    lz = "".join(E_(x, 520, 30, 16, "#ffe08a" if luz else "#5a5a40", 4) for x in (140, 540, 940))
    tr = R_(60, 900, 960, 520, "#c8d0d8", 40, 8) + R_(60, 1240, 960, 50, "#e5383b", 0, 6) + "".join(R_(110 + k * 230, 980, 180, 180, "#ffe9a0" if luz else "#3a3a4a", 14, 6) for k in range(4))
    ch = R_(-320, 1420, 1720, 600, "#2a2a30", 0, 0) + P_("M-320,1520 H1400 M-320,1600 H1400", w=10, c="#8a8a98")
    return Cen([(a, .1, None), (arc + lz, .4, None), (tr + ch, 1, None)], "")


def casinha_sertao(rachada=True, t="day"):
    """casinha de taipa do sertão (genérica), mandacaru, chão de terra; rachadura na parede."""
    a = _gr("#6ab8ee", "#ffe8c0", -100, 1300) + solz(820, 300, 80)
    mo = forma("M-320,1200 C200,1100 600,1180 1400,1100 V1400 H-320 Z", "#d8a86a", "", 0)
    ca = G_(R_(-260, -300, 520, 300, "#e8c49a", 6, 7) + forma("M-300,-300 L0,-460 L300,-300 Z", "#c8643a", "".join(f'<path d="M{x},-300 L{x//2},-460" stroke="#a84a2a" stroke-width="5"/>' for x in range(-280, 300, 70)))
            + R_(-60, -190, 120, 190, "#3a7ac8", 8, 6) + R_(120, -220, 90, 80, "#3a7ac8", 6, 5) + R_(-210, -220, 90, 80, "#3a7ac8", 6, 5)
            + (P_("M-150,-300 L-120,-230 L-170,-180 L-130,-110 L-160,-40", w=8) + P_("M180,-300 L160,-250 L200,-200", w=7) if rachada else ""), 540, 1330, 1.1)
    cac = G_(R_(-24, -300, 48, 300, "#4a9a4a", 20, 6) + R_(-90, -220, 40, 120, "#4a9a4a", 18, 6) + R_(50, -260, 40, 140, "#4a9a4a", 18, 6), 140, 1360, 1)
    ch = R_(-320, 1330, 1720, 700, "#c8945a", 0, 0) + "".join(E_(x, y, 30, 8, "#a87a44", 0) for x, y in ((200, 1500), (700, 1600), (900, 1450)))
    return Cen([(a, .05, None), (mo, .4, None), (ca + cac + ch, 1, None)], "")


def mesa(x, y, s=1.0):
    return G_(R_(-260, -260, 520, 44, "#a8784a", 10, 7) + R_(-230, -216, 30, 216, "#8a5a32", 6, 6) + R_(200, -216, 30, 216, "#8a5a32", 6, 6), x, y, s)


def ondas_chao(x, y, s=1.0, t=0):
    return G_("".join(P_(" ".join(f"{'M' if i==0 else 'L'}{-600+i*30},{14*sin(i*.6-t*14+k):.0f}" for i in range(41)), w=7, c="#ffd23a", x=f'opacity="{.9-k*.25:.2f}" transform="translate(0,{k*40})"') for k in range(3)), x, y, s)


# ================================ ANIME ================================
def praia_lixo():
    a = _gr("#7ac0f0", "#f0f8ff", -100, 1100) + solz(220, 280, 70)
    mar = R_(-320, 980, 1720, 260, "#3a9ad8", 0, 0) + "".join(E_(x, 1000, 90, 10, "#fff", 0, e='opacity=".5"') for x in (100, 500, 900))
    lixo = ""
    r = random.Random(5)
    for k in range(16):
        xx, yy = r.randint(-40, 1120), r.randint(1240, 1420); c = r.choice(["#8a8a98", "#5a6a7a", "#a8784a", "#3a3a48", "#c8643a"])
        lixo += G_(R_(-60, -80, 120, 80, c, 8, 6) if k % 3 == 0 else (E_(0, -30, 60, 30, "#2a2a30", 6) + E_(0, -30, 26, 12, "#5a5a60", 0) if k % 3 == 1 else forma("M-70,0 L-40,-90 L50,-110 L80,0 Z", c)), xx, yy, r.uniform(.8, 1.3))
    gel = G_(R_(-90, -260, 180, 260, "#e8eef4", 16, 7) + R_(-90, -170, 180, 6, "#a8b0b8", 0, 0) + R_(56, -240, 12, 50, "#8a8a98", 4, 3), 850, 1300, 1)
    ch = R_(-320, 1200, 1720, 800, "#f2dca0", 0, 0) + "".join(E_(x, y, 18, 6, "#d8b878", 0) for x, y in ((120, 1500), (460, 1640), (820, 1560), (300, 1780)))
    return Cen([(a, .05, None), (mar, .3, None), (ch + lixo + gel, 1, None)], "")


def escola_herois():
    """escola de heróis nossa: prédio enorme de vidro em forma de H, portão alto, árvores."""
    a = _gr("#5ab0f0", "#e8f6ff", -100, 1300) + nuvem(200, 280, .9) + nuvem(820, 360, .7)
    pr = G_(R_(-420, -700, 260, 700, "#8ab8e0", 10, 8) + R_(160, -700, 260, 700, "#8ab8e0", 10, 8) + R_(-160, -460, 320, 220, "#6a9ad0", 6, 8)
            + "".join(R_(x, y, 60, 70, "#cdeefc", 6, 4) for x in (-390, -300, 190, 280) for y in range(-660, -60, 110))
            + R_(-140, -200, 280, 200, "#2a3a5a", 30, 8) + _T(0, -500, "ESCOLA", 50, "#f8f4ec", w=900) + _T(0, -446, "DE HERÓIS", 40, "#ffd23a", w=900), 540, 1300, 1)
    arv = arvore(80, 1320, .9) + arvore(1000, 1330, .8)
    ch = R_(-320, 1300, 1720, 800, "#c8c0b8", 0, 0) + R_(380, 1300, 320, 800, "#d8d0c8", 0, 0)
    return Cen([(a, .05, None), (pr, .55, None), (arv + ch, 1, None)], "")


def monstro_lodo(x, y, s=1.0, t=0, agarra=False):
    """monstro de lodo NOSSO: gosma roxo-amarronzada, olhos amarelos enormes, bocão com dentes; pingos."""
    c = "#6a4a6a"; ond = 18 * sin(t * 4)
    o = forma(f"M-260,0 C-300,-160 -220,{-380+ond:.0f} -80,-420 C40,{-460-ond:.0f} 220,-380 260,-220 C300,-100 280,0 260,0 Z", c,
              '<ellipse cx="-80" cy="-320" rx="60" ry="30" fill="#fff" opacity=".18"/><ellipse cx="60" cy="-80" rx="180" ry="60" fill="#3a2a3a" opacity=".35"/>', 8)
    o += "".join(E_(dx, -60 + ((t * 300 + dx * 3) % 160), 14, 22, c, 5) for dx in (-200, -60, 120, 220))
    o += E_(-70, -280, 50, 40, "#ffd23a", 6) + E_(70, -290, 46, 38, "#ffd23a", 6) + E_(-60 + 8 * sin(t * 3), -276, 14, 20, OL, 0) + E_(80 + 8 * sin(t * 3), -286, 14, 20, OL, 0)
    o += forma("M-120,-180 Q0,-100 120,-190 Q60,-130 0,-130 Q-60,-130 -120,-180 Z", "#2a1020", "".join(f'<path d="M{dx},-170 l12,24 l12,-24 Z" fill="#fff"/>' for dx in (-90, -50, -10, 30, 70)), 6)
    if agarra:
        o += "".join(P_(f"M{k*200},-200 C{k*320},{-120+20*sin(t*5)} {k*300},-20 {k*180},40", w=56) + P_(f"M{k*200},-200 C{k*320},{-120+20*sin(t*5)} {k*300},-20 {k*180},40", w=40, c=c) for k in (-1, 1))
    return G_(o, x, y, s)


def robo_gigante(x, y, s=1.0, t=0, cai=0.0):
    """robô gigante NOSSO: laranja e grafite, 1 olho vermelho, antena; cai = 0..1 (tomba pra trás)."""
    c, g = "#f28a2a", "#3a3a48"; pas = 10 * sin(t * 3)
    o = R_(-150, -380, 100, 380, g, 20, 8) + R_(50, -380, 100, 380, g, 20, 8)
    o += R_(-280, -900, 560, 540, c, 50, 9) + R_(-200, -820, 400, 200, "#f8f4ec", 30, 6) + E_(0, -720, 70, 70, "#e5383b", 7) + E_(-20, -740, 20, 20, "#fff", 0)
    o += "".join(R_(-240 + k * 110, -540, 80, 40, "#ffd23a", 10, 5) for k in range(5))
    o += f'<g transform="rotate({-20+pas:.0f} -280 -840)">' + R_(-420, -860, 160, 420, c, 50, 8) + '</g>' + f'<g transform="rotate({20-pas:.0f} 280 -840)">' + R_(260, -860, 160, 420, c, 50, 8) + '</g>'
    o += R_(-20, -1040, 40, 140, g, 10, 6) + E_(0, -1050, 30, 30, "#e5383b" if int(t * 4) % 2 else "#ffd23a", 6)
    return G_(f'<g transform="rotate({-cai*70:.0f} 0 0)">{o}</g>', x, y, s)


def fio_cabelo(x, y, s=1.0, t=0):
    return G_(P_(f"M-120,0 C-60,{-60+10*sin(t*4):.0f} 40,{40-10*sin(t*4):.0f} 120,-20", w=14, c="#e8e8ec") + P_("M-120,0 C-60,-60 40,40 120,-20", w=5, c="#fff", x='opacity=".8"') + "".join(f'<circle cx="{dx}" cy="{-50+12*sin(t*5+dx)}" r="7" fill="#ffd23a" opacity=".8"/>' for dx in (-90, 0, 90)), x, y, s)


def estouro_soco(x, y, s=1.0, t=0):
    r = 1 + .15 * sin(t * 20)
    pts = " ".join(f"{(260 if k%2==0 else 130)*r*cos(k*pi/9):.0f},{(260 if k%2==0 else 130)*r*sin(k*pi/9):.0f}" for k in range(18))
    return G_(f'<polygon points="{pts}" fill="#ffd23a" stroke="{OL}" stroke-width="9" stroke-linejoin="round"/>' + f'<polygon points="{pts}" fill="#fff" transform="scale(.5)"/>', x, y, s)


def mao_aponta(x, y, s=1.0, t=0, cor="#e8c4a4"):
    p = 20 * sin(t * 6)
    return G_(f'<g transform="translate({p:.0f},0)">' + R_(-260, -60, 260, 120, "#1e9a6a", 40, 8) + forma("M0,-70 C60,-80 110,-70 120,-40 L320,-40 C350,-40 350,0 320,0 L120,0 C120,60 60,80 0,70 Z", cor, "", 8) + '</g>', x, y, s)
