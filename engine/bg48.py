"""Cenários DETALHADOS com ângulo próprio (pedido do Bruno, 01/01/2027: "mais cenários, mais detalhados").
Todos ORIGINAIS, em camadas (Cen). Pés em y≈1490, menos onde avisa. noite=True muda luz, céu e janelas.
rua_de_cima(noite)        vista do alto do bairro (sem chão para pés: use para abrir ou fechar a história, ou com B())
janela_de_fora(noite)     fachada: o personagem aparece ATRÁS da janela — A(kind, expr, 540, 1450, 1.5); criança: pés 1330
corredor_escola(noite)    corredor em perspectiva, armários, mural, luz das janelas no chão
casa_cortada(noite)       casa vista por dentro, 4 cômodos — pés: em cima y≈880, embaixo y≈1420; escala ~0.55
quintal(noite)            varal, churrasqueira, mangueira, casinha de cachorro, muro
ponto_onibus(chuva)       ponto de ônibus à noite, painel aceso, poças com reflexo
quarto_detalhado(noite)   cama, escrivaninha, prateleiras, pôsteres, luzinhas, roupa no chão
biblioteca_antiga()       estantes altas em perspectiva, escada, mesa com luminária
terraco(noite)            laje com caixa-d'água, antenas, varal e a cidade lá embaixo"""
import random
import bg47 as _b47
globals().update({k: v for k, v in vars(_b47).items() if not k.startswith('__')})
from bichos import OL, P_, E_, G_, forma, esc, cla
from bg33 import Cen, _gr, R_, nuvem, solz, lua, estrelas, arvore, moita, capim, _silh

CORES = ("#e5484d", "#3a8ad8", "#ffd34a", "#6cc24a", "#8a5ad8", "#ff8a4a", "#2fa58a", "#f4ecd8")


def _pol(pts, f, sw=5, o=1):
    return f'<path d="M{" L".join(f"{x:.0f},{y:.0f}" for x, y in pts)} Z" fill="{f}" stroke="{OL if sw else "none"}" stroke-width="{sw}" stroke-linejoin="round" opacity="{o}"/>'


def _sombra(x, y, rx, ry=16, o=.22):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#1a1226" opacity="{o}"/>'


def _tijolos(x0, y0, x1, y1, c, n=40, seed=1):
    r = random.Random(seed); o = ""
    for _ in range(n):
        x, y = r.uniform(x0, x1 - 60), y0 + int(r.uniform(0, (y1 - y0) / 34)) * 34
        o += f'<path d="M{x:.0f},{y:.0f} h56 v22 h-56 Z" fill="{esc(c, .12)}" opacity=".7"/><path d="M{x:.0f},{y:.0f} h56" stroke="{cla(c, .3)}" stroke-width="3"/>'
    return o


def _livros(x, y, w, h=70, seed=1):
    """fileira de livros apoiada em y"""
    r = random.Random(seed); o = ""; a = x
    while a < x + w - 12:
        l, t = r.randint(13, 26), r.randint(int(h * .6), h); c = r.choice(CORES)
        if r.random() < .1:
            a += 20; continue
        o += R_(a, y - t, l, t, c, 2, 3) + f'<path d="M{a+4},{y-t+12} h{l-8} M{a+4},{y-t+18} h{l-8}" stroke="#fff" stroke-width="2.5" opacity=".6"/>'; a += l + 1
    return o


def _vaso(x, y, s=1, c="#d8703a"):
    f = "".join(forma(f"M0,-50 Q{30*k},{-120-10*abs(k)} {62*k},{-150+34*abs(k)} Q{20*k},-90 0,-50 Z", "#4aa04a" if k % 2 else "#63b85a", "", 4) for k in (-2, -1, 0.3, 1, 2))
    return G_(f + forma("M-38,-56 H38 L28,0 H-28 Z", c, f'<path d="M8,-60 h40 v64 h-36 Z" fill="{esc(c, .25)}"/>', 5) + R_(-44, -68, 88, 18, cla(c, .15), 4, 5), x, y, s)


def _janelinha(x, y, w, h, acesa, c="#fff4d8"):
    v = "#ffdf7a" if acesa else "#9fd4ee"
    return R_(x - 7, y - 7, w + 14, h + 14, c, 4, 5) + R_(x, y, w, h, v, 2, 4) + P_(f"M{x+w/2},{y} v{h} M{x},{y+h/2} h{w}", w=4) + (f'<path d="M{x+6},{y+h-6} l{w*.3:.0f},{-h*.7:.0f} h{w*.16:.0f} l{-w*.3:.0f},{h*.7:.0f} Z" fill="#fff" opacity=".5"/>')


def _varal(x0, y0, x1, y1, pecas):
    o = P_(f"M{x0},{y0} Q{(x0+x1)/2},{max(y0,y1)+46} {x1},{y1}", w=5, c="#4a4450")
    n = len(pecas)
    for i, (tp, c) in enumerate(pecas):
        k = (i + .6) / (n + .2); x = x0 + (x1 - x0) * k; y = (1-k)**2*y0 + 2*k*(1-k)*(max(y0, y1)+46) + k*k*y1
        d = {"camisa": "M-46,0 L-74,34 L-50,54 L-40,40 V112 H40 V40 L50,54 L74,34 L46,0 Q0,22 -46,0 Z", "calca": "M-36,0 H36 L42,130 H8 L0,44 L-8,130 H-42 Z",
             "toalha": "M-52,0 H52 V100 H-52 Z", "meia": "M-12,0 H14 V44 L36,62 Q34,78 12,74 L-12,58 Z"}[tp]
        o += G_(forma(d, c, f'<path d="M14,-4 h80 v150 h-70 Z" fill="{esc(c, .2)}"/>' + (f'<path d="M-60,26 H60 M-60,74 H60" stroke="{cla(c, .5)}" stroke-width="9"/>' if tp == "toalha" else ""), 5) + R_(-34, -12, 9, 24, "#f2c27a", 2, 3) + R_(26, -12, 9, 24, "#f2c27a", 2, 3), x, y, .95)
    return o


# ------------------------------------------------------------------ 1
def rua_de_cima(noite=False):
    n = noite; r = random.Random(7)
    g, rua, calc = ("#26503e", "#3a3a5c", "#5c5a7c") if n else ("#7cc65a", "#6f7488", "#d8d2c4")
    b = _gr(g, esc(g, .12)) + "".join(f'<circle cx="{r.uniform(-150,1230):.0f}" cy="{r.uniform(-60,1980):.0f}" r="{r.choice((5,8,11))}" fill="{cla(g,.2)}" opacity=".6"/>' for _ in range(90))
    # ruas em diagonal
    def via(d, w): return P_(d, w=w + 64, c=calc) + P_(d, w=w, c=rua) + f'<path d="{d}" stroke="#ffe08a" stroke-width="7" stroke-dasharray="44 34" fill="none"/>'
    b += via("M-300,1180 C200,980 700,1120 1400,760", 130) + via("M420,-100 C360,500 560,1000 470,2050", 120)
    b += "".join(f'<path d="M{486+k*30},{1010+k*-4} l10,120" stroke="#f4f0e4" stroke-width="15"/>' for k in range(-3, 4))
    o = ""
    def casa(x, y, w, h, c, rot):
        t = f'<g transform="translate({x},{y}) rotate({rot})">' + f'<rect x="{-w/2+20}" y="{-h/2+24}" width="{w}" height="{h}" fill="#1a1226" opacity=".25"/>'
        t += R_(-w/2, -h/2, w, h, c, 4, 6) + _pol([(-w/2, -h/2), (w/2, -h/2), (w/2-46, 0), (-w/2+46, 0)], cla(c, .16), 5) + _pol([(w/2, -h/2), (w/2, h/2), (w/2-46, 0)], esc(c, .2), 5) + _pol([(-w/2, -h/2), (-w/2, h/2), (-w/2+46, 0)], esc(c, .07), 5)
        t += "".join(f'<path d="M{-w/2+18+k*26:.0f},{h/2-6} L{-w/2+56+k*(w-112)/(w/26):.0f},8" stroke="{esc(c,.25)}" stroke-width="3"/>' for k in range(int(w/26)))
        e = r.random()
        if e < .4: t += R_(w*.12, -h*.34, 32, 32, "#a86a54", 3, 5) + R_(w*.12+8, -h*.34+8, 16, 16, "#3a2a30", 2, 0)
        elif e < .7: t += R_(-w*.3, h*.12, 62, 40, "#2f5a9a", 3, 4) + P_(f"M{-w*.3+20:.0f},{h*.12:.0f} v40 M{-w*.3+41:.0f},{h*.12:.0f} v40", w=3, c="#9cc4f0")
        else: t += E_(-w*.22, -h*.2, 26, 26, "#4a8ad8", 5) + E_(-w*.22, -h*.2, 12, 12, "#8ab8f0", 0)
        return t + "</g>"
    tel = ["#d8583e", "#c8703a", "#e08a4a", "#b84a4a", "#8a6ab8", "#4a8a9a"]
    if n: tel = [esc(c, .42) for c in tel]
    for i, (x, y, w, h, a) in enumerate(((120, 120, 250, 210, -4), (150, 430, 240, 200, 3), (90, 760, 260, 200, -14), (720, 100, 260, 220, 4), (1040, 200, 240, 240, -5), (760, 430, 230, 200, -3), (1060, 560, 230, 180, -16), (770, 720, 210, 160, -14), (150, 1380, 260, 210, -8), (230, 1680, 250, 210, 4), (-60, 1640, 180, 240, 3), (700, 1320, 250, 200, -12), (980, 1180, 260, 210, -18), (730, 1620, 250, 220, 5), (1040, 1540, 240, 230, -6))):
        o += casa(x, y, w, h, tel[i % 6], a)
    f = "#2c6a4a" if n else "#3f9a48"
    for x, y, s in ((300, 260, 1), (330, 590, .8), (600, 250, .8), (610, 560, 1), (920, 360, .8), (920, 600, .9), (340, 1540, 1), (620, 1480, .9), (900, 1380, .9), (890, 1760, 1), (20, 1500, .8), (340, 1290, .7), (1180, 1380, .9), (-20, 600, 1), (1160, 380, .7)):
        o += G_('<ellipse cx="16" cy="20" rx="62" ry="58" fill="#1a1226" opacity=".25"/>' + forma("M-56,6 C-76,-30 -40,-66 -10,-52 C18,-76 66,-44 54,-8 C74,26 36,64 6,48 C-26,68 -66,42 -56,6 Z", f, f'<path d="M-60,20 Q0,50 70,0 V80 H-60 Z" fill="{esc(f,.2)}"/><path d="M-34,-22 q16,-20 36,-16 M8,4 q16,-10 28,2" stroke="{cla(f,.35)}" stroke-width="7" fill="none" stroke-linecap="round"/>'), x, y, s)
    o += R_(560, 1790, 120, 76, "#4ab8e8", 34, 7) + '<path d="M584,1820 q18,-12 36,0 t36,0" stroke="#fff" stroke-width="5" fill="none" opacity=".8"/>'   # piscina
    def carro(x, y, c, a): return f'<g transform="translate({x},{y}) rotate({a})"><rect x="-44" y="-20" width="100" height="50" rx="16" fill="#1a1226" opacity=".25"/>' + R_(-50, -25, 100, 50, c, 16, 5) + R_(-16, -20, 44, 40, "#bfe4f4", 8, 4) + R_(-6, -18, 24, 36, cla(c, .2), 4, 0) + ('<path d="M50,-20 L190,-70 V60 L50,20 Z" fill="#ffe9a0" opacity=".35"/>' if n else "") + "</g>"
    o += carro(180, 1040, "#e5484d", -6) + carro(880, 1015, "#ffd34a", 158) + carro(455, 330, "#f4f4f8", 86) + carro(520, 1600, "#3a8ad8", -88)
    if n:
        o += "".join(f'<circle cx="{x}" cy="{y}" r="120" fill="#ffe28a" opacity=".16"/><circle cx="{x}" cy="{y}" r="56" fill="#ffe28a" opacity=".3"/><circle cx="{x}" cy="{y}" r="9" fill="#fff6cc"/>' for x, y in ((300, 950), (620, 980), (960, 880), (370, 620), (380, 180), (600, 1380), (420, 1780)))
    return Cen([(b, .8, None), (o, 1, None)], (nuvem(140, 300, 1.7, "#8a8ac0" if n else "#ffffff", .8) + nuvem(980, 1500, 2, "#8a8ac0" if n else "#ffffff", .75)))


# ------------------------------------------------------------------ 2
def janela_de_fora(noite=True):
    """o personagem fica ENTRE o quarto (fundo) e a parede (frente)"""
    n = noite; pc = "#4a5a94" if n else "#f0a878"; q = "#ffe2a0" if n else "#cfe6ee"
    f = _gr(cla(q, .2), esc(q, .18)) + "".join(f'<path d="M{x},300 V1400" stroke="{esc(q,.1)}" stroke-width="26"/>' for x in range(200, 900, 76))
    f += R_(250, 560, 190, 20, "#b87a44", 3, 5) + _livros(258, 560, 170, 74, 3) + R_(640, 520, 150, 190, "#3a5aa8", 6, 6) + G_(forma("M0,-60 Q34,-20 24,40 H-24 Q-34,-20 0,-60 Z", "#f4f4f8", "", 5) + E_(0, -8, 13, 13, "#6ad0ff", 4) + forma("M-24,20 L-46,52 L-22,42 Z M24,20 L46,52 L22,42 Z", "#e5484d", "", 5) + forma("M-14,42 Q0,90 14,42 Z", "#ffb84a", "", 4), 715, 615, .9)
    f += P_("M540,200 V420", w=6) + forma("M470,470 Q540,370 610,470 Z", "#e5703a", "", 6) + '<ellipse cx="540" cy="478" rx="60" ry="10" fill="#fff6cc"/><path d="M476,480 L360,1300 H720 L604,480 Z" fill="#fff6c8" opacity=".28"/>'
    # parede com o vão da janela (evenodd)
    w = f'<path fill-rule="evenodd" d="M-320,-200 H1400 V2150 H-320 Z M230,430 H850 V1240 H230 Z" fill="{pc}"/>'
    w += _tijolos(-150, -60, 1230, 300, pc, 46, 2) + _tijolos(-150, 300, 110, 1900, pc, 46, 3) + _tijolos(980, 300, 1230, 1900, pc, 46, 4) + _tijolos(-150, 1500, 1230, 1960, pc, 60, 5)
    mad = "#f4ecd8" if not n else "#c8cce8"
    w += f'<path fill-rule="evenodd" d="M196,396 H884 V1274 H196 Z M240,440 H840 V1230 H240 Z" fill="{mad}" stroke="{OL}" stroke-width="8"/>' + R_(176, 356, 728, 46, cla(mad, .1), 6, 7) + R_(160, 1262, 760, 50, mad, 8, 8) + f'<path d="M168,1312 H912 V1336 H168 Z" fill="#1a1226" opacity=".22"/>'
    ve = "#2f8a6a" if not n else "#2a5a7a"
    for x, sg in ((20, 1), (900, -1)):      # venezianas abertas
        w += R_(x, 410, 160, 850, ve, 6, 8) + "".join(R_(x + 18, y, 124, 20, cla(ve, .16), 4, 4) for y in range(440, 1230, 36)) + f'<circle cx="{x+(140 if sg>0 else 20)}" cy="840" r="9" fill="#ffd34a" stroke="{OL}" stroke-width="4"/>'
    w += R_(230, 1300, 620, 96, "#a8643a", 8, 8) + f'<path d="M240,1360 H840 V1390 H240 Z" fill="#1a1226" opacity=".2"/>'   # jardineira
    w += "".join(moita(x, 1306, .62, "#4aa04a" if not n else "#2f6a58", c) for x, c in ((300, "#ff7ab0"), (420, "#ffd34a"), (540, "#fff"), (660, "#ff7ab0"), (780, "#ff8a4a")))
    hera = "#3f9a48" if not n else "#2a5f50"; r = random.Random(5)
    w += P_("M1010,2000 C960,1700 1100,1500 1030,1300 C980,1180 1090,1060 1060,900", w=12, c=esc(hera, .35)) + "".join(G_(forma("M0,-26 Q28,-20 22,8 Q6,30 0,26 Q-6,30 -22,8 Q-28,-20 0,-26 Z", r.choice((hera, cla(hera, .18), esc(hera, .15))), "", 4), 1035 + 60 * sin(y / 90) + r.uniform(-64, 64), y, r.uniform(.8, 1.3), r.uniform(-40, 40)) for y in range(880, 1980, 26))
    w += R_(70, 1420, 92, 124, "#e8c05a", 8, 6) + f'<text x="116" y="1502" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="60" fill="{OL}">31</text>'
    w += P_("M-150,130 C200,210 800,90 1230,170", w=6, c="#2a2436") + "".join(G_(E_(0, 0, 22, 15, "#4a4a66", 4) + E_(20, -10, 11, 10, "#4a4a66", 4) + P_("M30,-10 l12,3 l-12,4", w=3, c="#ffb84a"), x, y, 1.1) for x, y in ((300, 130), (360, 132), (760, 110)))
    if n: w += '<path d="M240,440 H840 V1230 H240 Z" fill="#ffe08a" opacity=".10"/><path d="M176,1400 H904 L1100,1990 H-20 Z" fill="#ffe08a" opacity=".10"/>'
    w += '<path d="M260,1210 L470,460 H540 L330,1210 Z M580,1210 L700,780 H730 L610,1210 Z" fill="#fff" opacity=".16"/>'
    return Cen([(f, .9, None)], w)


# ------------------------------------------------------------------ 3
def corredor_escola(noite=False):
    n = noite; VX, VY = 540, 820
    pa, ch, te = ("#4a5a8a", "#3a3a62", "#5a6a9a") if n else ("#ffe2a8", "#d8c0a0", "#fff4dc")
    L, R, T, B_ = 400, 680, 660, 1010     # parede do fundo
    o = _pol([(-320, -260), (1400, -260), (R, T), (L, T)], te, 6) + _pol([(-320, -260), (L, T), (L, B_), (-320, 2100)], pa, 6) + _pol([(1400, -260), (R, T), (R, B_), (1400, 2100)], esc(pa, .1), 6)
    o += _pol([(-320, 2100), (L, B_), (R, B_), (1400, 2100)], ch, 6) + R_(L, T, R - L, B_ - T, esc(pa, .06), 0, 6)
    o += R_(470, 740, 140, 270, "#5a9ac8" if not n else "#2a3a6a", 4, 6) + P_("M540,740 V1010", w=5) + R_(484, 760, 44, 90, "#dff4ff" if not n else "#6a7ab0", 3, 4) + R_(552, 760, 44, 90, "#dff4ff" if not n else "#6a7ab0", 3, 4) + R_(486, 690, 108, 34, "#2fa56a", 4, 4) + f'<text x="540" y="716" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="24" fill="#fff">SAÍDA</text>'
    px = lambda k: -320 + (L + 320) * k      # k 0..1 ao longo da parede
    yl = lambda y0, y1, k: y0 + (y1 - y0) * k
    for i in range(9):       # piso em faixas
        k = 1 - .74 ** i; y = 2100 - (2100 - B_) * k; xa = -320 + (L + 320) * k; xb = 1400 - (1400 - R) * k
        o += f'<path d="M{xa:.0f},{y:.0f} H{xb:.0f}" stroke="{esc(ch,.16)}" stroke-width="5"/>'
    o += "".join(f'<path d="M{x0},2100 L{VX+(x0-VX)*.166:.0f},{B_}" stroke="{esc(ch,.16)}" stroke-width="5"/>' for x0 in (-60, 240, 540, 840, 1140))
    cs = ("#3a8ad8", "#e5703a", "#2fa58a")
    ks = [1 - .8 ** i for i in range(1, 11)]
    for i, (a, b) in enumerate(zip(ks, ks[1:])):        # armários à esquerda
        c = cs[i % 3] if not n else esc(cs[i % 3], .45)
        ya, yb, za, zb = yl(260, 752, a), yl(260, 752, b), yl(1830, 980, a), yl(1830, 980, b); xa, xb = px(a), px(b)
        o += _pol([(xa, ya), (xb, yb), (xb, zb), (xa, za)], c, 5) + "".join(P_(f"M{xa+(xb-xa)*.25:.0f},{ya+(za-ya)*q:.0f} L{xa+(xb-xa)*.75:.0f},{yb+(zb-yb)*q:.0f}", w=4, c=esc(c, .35)) for q in (.1, .14, .18))
        o += E_(xa + (xb-xa)*.78, (ya + za) / 2, max(3, 13*(1-a)), max(3, 13*(1-a)), "#e8e8f0", 3) + f'<path d="M{xa+(xb-xa)*.1:.0f},{ya+8:.0f} V{za-8:.0f}" stroke="#fff" stroke-width="{max(2,9*(1-a)):.0f}" opacity=".35"/>'
        if i in (1, 4): o += G_(f'<rect x="-22" y="-26" width="44" height="52" fill="{("#ffd34a","#ff9ac0")[i==4]}" stroke="{OL}" stroke-width="4"/>' + P_("M-12,-8 h24 M-12,6 h16", w=3), (xa+xb)/2, ya+(za-ya)*.34, 1.5*(1-a), -6)
    qx = lambda k: 1400 - (1400 - R) * k
    for i in range(0, 9, 2):        # janelas à direita + luz no chão
        a, b = ks[i], ks[i+1]
        ya, yb, za, zb = yl(260, 752, a), yl(260, 752, b), yl(1180, 900, a), yl(1180, 900, b); xa, xb = qx(a), qx(b)
        o += _pol([(xa, ya), (xb, yb), (xb, zb), (xa, za)], "#a8e0fa" if not n else "#26346e", 7) + P_(f"M{(xa+xb)/2:.0f},{(ya+yb)/2:.0f} V{(za+zb)/2:.0f} M{xa:.0f},{(ya+za)/2:.0f} L{xb:.0f},{(yb+zb)/2:.0f}", w=5)
        o += f'<path d="M{xa:.0f},{yl(1980,1010,a):.0f} L{xb:.0f},{yl(1980,1010,b):.0f} L{xb-(xb-L)*.55:.0f},{yl(2060,1012,b):.0f} L{xa-(xa-px(a))*.55:.0f},{yl(2120,1014,a):.0f} Z" fill="{"#fff6c8" if not n else "#8aa0e8"}" opacity="{.4 if not n else .2}"/>'
    for i in range(1, 8, 2):        # lâmpadas
        k = ks[i]; y = -260 + (T + 260) * k; w = 340 * (1 - k)
        o += _pol([(VX-w/2, y), (VX+w/2, y), (VX+w*.42, y+60*(1-k)), (VX-w*.42, y+60*(1-k))], "#fffbe0" if not n else "#8a90b8", 4)
    d = _vaso(160, 1560, 1.25, "#e5703a") + _sombra(160, 1566, 70)
    d += G_(forma("M-40,0 C-46,-70 46,-70 40,0 Z", "#e5484d", '<path d="M10,-80 h60 v90 h-60 Z" fill="#8a2030" opacity=".4"/>', 5) + R_(-26, -30, 52, 26, "#ffb84a", 6, 4) + P_("M-14,-58 q14,-26 28,0", w=6), 880, 1420, 1.1) + _sombra(880, 1424, 54, 10)
    d += "".join(G_(R_(-26, -18, 52, 36, "#fff", 2, 4) + P_("M-16,-6 h30 M-16,4 h22", w=3, c="#8a8aa0"), x, y, 1, a) for x, y, a in ((700, 1560, 16), (770, 1610, -24), (640, 1640, 40)))
    return Cen([(o, .85, None), (d, 1, None)], "")


# ------------------------------------------------------------------ 4
def casa_cortada(noite=True):
    n = noite
    ceu = (_gr("#121a46", "#4a4a86") + estrelas(90, 4, 900) + lua(900, 190, 64)) if n else (_gr("#54b8f6", "#e4f6ff", -100, 1400) + solz(900, 200, 74) + nuvem(160, 220, .9))
    g = "#2c5a42" if n else "#6cc24a"
    fu = _silh(6, "#2e3468" if n else "#b4d8f0", 1500, 260, 620) + arvore(-40, 1490, 1.5, "#2f6a50" if n else "#58b04c") + arvore(1130, 1490, 1.4, "#2a6048" if n else "#4aa048")
    o = forma("M-320,1470 C100,1440 900,1480 1400,1450 V2100 H-320 Z", g, f'<path d="M-320,1560 C200,1510 900,1580 1400,1530 V2100 H-320 Z" fill="{esc(g,.18)}"/>') + capim(1600, esc(g, .25), 24, 3)
    o += _pol([(40, 420), (540, 130), (1040, 420)], "#c8503e" if not n else "#7a3a4e", 10) + "".join(f'<path d="M{540-k*62},{150+k*34} H{540+k*62}" stroke="{"#9a3a30" if not n else "#5a2a40"}" stroke-width="5"/>' for k in range(1, 8)) + R_(780, 170, 84, 150, "#a86a54", 4, 8) + R_(768, 156, 108, 28, "#8a5444", 4, 7)
    o += E_(540, 320, 54, 54, "#ffe08a" if n else "#bfe8fa", 8) + P_("M540,266 V374 M486,320 H594", w=6)
    o += R_(70, 420, 940, 1040, "#e8dcc4", 4, 12)
    def comodo(x, y, w, h, c, piso, aceso=True):
        cc = c if (aceso or not n) else esc(c, .55)
        return R_(x, y, w, h, cc, 2, 7) + R_(x, y + h - 46, w, 46, piso if (aceso or not n) else esc(piso, .5), 0, 6) + (f'<path d="M{x+w/2-40:.0f},{y+40} L{x+30},{y+h-46} H{x+w-30} L{x+w/2+40:.0f},{y+40} Z" fill="#fff6c8" opacity=".35"/>' + P_(f"M{x+w/2:.0f},{y} v22", w=5) + forma(f"M{x+w/2-36:.0f},{y+46} q36,-44 72,0 Z", "#ffd34a", "", 5) if aceso else "")
    # em cima: quarto e banheiro
    o += comodo(96, 446, 520, 450, "#a8b8f0", "#b87a44") + comodo(636, 446, 348, 450, "#a8e4dc", "#e8f4f4", not n)
    o += R_(120, 740, 220, 62, "#e5703a", 10, 6) + R_(112, 690, 24, 170, "#a8643a", 6, 6) + R_(330, 750, 20, 110, "#a8643a", 6, 6) + R_(136, 712, 72, 40, "#fff", 12, 5) + f'<path d="M140,770 h190 M180,742 v58 M240,742 v58 M300,742 v58" stroke="#c85a2a" stroke-width="5"/>'
    o += R_(470, 560, 120, 290, "#c98a54", 6, 6) + P_("M530,560 V850", w=5) + E_(518, 710, 6, 6, "#ffd34a", 3) + E_(542, 710, 6, 6, "#ffd34a", 3) + _janelinha(200, 520, 130, 120, False) + R_(372, 530, 74, 96, "#fff", 4, 5) + G_(E_(0, 0, 20, 20, "#ffd34a", 4), 409, 566) + P_("M380,612 l18,-22 l14,12 l20,-26", w=4, c="#3a8a4a")
    o += R_(660, 740, 210, 110, "#fff", 34, 7) + R_(648, 730, 234, 26, "#f4f8ff", 12, 6) + "".join(E_(x, 726, q, q, "#fff", 4) for x, q in ((690, 18), (722, 24), (758, 18), (792, 22))) + P_("M850,730 v-120 q0,-26 -34,-26 h-14", w=12, c="#9aa4b8") + R_(900, 560, 64, 90, "#d8f2fa", 8, 6) + R_(892, 720, 80, 30, "#fff", 8, 6) + R_(918, 750, 28, 100, "#e8eef4", 4, 5)
    # embaixo: sala e cozinha
    o += comodo(96, 916, 480, 520, "#f8c88a", "#9a6238") + comodo(596, 916, 388, 520, "#fff0b8", "#e8e0d4")
    o += R_(130, 1230, 250, 110, "#3a7ad0", 20, 7) + R_(118, 1260, 44, 124, "#4a8ae0", 16, 7) + R_(348, 1260, 44, 124, "#4a8ae0", 16, 7) + R_(150, 1300, 210, 56, "#5a9af0", 12, 6) + R_(420, 1310, 130, 80, "#8a5a36", 6, 6) + R_(424, 1210, 122, 92, "#2a2a3a", 8, 7) + f'<rect x="436" y="1222" width="98" height="66" fill="{"#8ad4ff" if n else "#4a5a7a"}"/>' + P_("M460,1206 l-20,-40 M506,1206 l22,-36", w=4)
    o += R_(150, 1010, 110, 84, "#fff", 4, 6) + forma("M156,1088 l34,-44 l24,24 l18,-20 l22,40 Z", "#6cc24a", "", 4) + _janelinha(420, 990, 110, 130, False) + _vaso(400, 1392, .5)
    o += R_(618, 1240, 250, 150, "#2fa58a", 4, 7) + R_(608, 1222, 270, 24, "#f4f0e4", 4, 6) + P_("M700,1246 v140 M784,1246 v140", w=5) + "".join(E_(x, 1300, 5, 5, "#ffd34a", 3) for x in (688, 712, 796)) + R_(884, 1060, 92, 330, "#dfe6f2", 10, 7) + P_("M884,1180 h92", w=6) + R_(896, 1110, 9, 44, "#8a94a8", 3, 3) + R_(896, 1200, 9, 60, "#8a94a8", 3, 3)
    o += R_(620, 1010, 230, 92, "#2fa58a", 4, 6) + P_("M735,1010 v92", w=5) + forma("M640,1222 q-4,-44 30,-46 h24 q34,2 30,46 Z", "#e5484d", "", 5) + P_("M655,1164 q26,-18 52,0", w=5) + G_(E_(0, 0, 13, 13, "#e5484d", 3) + E_(20, 2, 13, 13, "#ffb84a", 3) + E_(10, -12, 13, 13, "#6cc24a", 3) + forma("M-24,8 H44 Q36,34 10,34 Q-16,34 -24,8 Z", "#fff", "", 4), 790, 1188)
    o += R_(576, 916, 20, 520, "#c8b898", 0, 6) + R_(616, 446, 20, 450, "#c8b898", 0, 6) + R_(40, 1440, 1000, 34, "#8a8494", 4, 8)
    o += moita(90, 1500, .8, "#2f6a50" if n else "#4aa04a", None if n else "#ff9ac0") + moita(1000, 1504, .8, "#2f6a50" if n else "#4aa04a", None if n else "#ffd34a")
    c = "#8a8098" if n else "#e8d8b8"
    o += _pol([(470, 1474), (610, 1474), (760, 2050), (320, 2050)], c, 7) + "".join(f'<path d="M{455-k*26},{1560+k*90} H{625+k*26}" stroke="{esc(c,.2)}" stroke-width="5"/>' for k in range(5)) + R_(830, 1530, 20, 130, "#8a5a36", 3, 5) + R_(790, 1480, 110, 66, "#3a8ad8", 14, 6) + R_(890, 1470, 30, 20, "#e5484d", 3, 4)
    return Cen([(ceu, .1, None), (fu, .5, None), (o, 1, None)], "")


# ------------------------------------------------------------------ 5
def quintal(noite=False):
    n = noite; g = "#2c5a42" if n else "#74c452"; m = "#5a5a8a" if n else "#f2d8a8"
    ceu = (_gr("#141c4c", "#5a4a8a") + estrelas(70) + lua(240, 250, 66)) if n else (_gr("#58bcf6", "#e8f8ff", -100, 1200) + solz(180, 260, 78) + nuvem(620, 300, 1) + nuvem(980, 470, .7))
    fu = R_(640, 430, 420, 700, "#6a5a8a" if n else "#ff9a7a", 0, 7) + _pol([(590, 440), (850, 260), (1110, 440)], "#5a3a5a" if n else "#b85038", 8) + _janelinha(720, 540, 110, 120, n) + _janelinha(890, 540, 110, 120, False) + arvore(330, 1120, 1.25, "#2f6a50" if n else "#4a9a44") + arvore(-20, 1120, 1.0, "#2a5f4a" if n else "#5ab04c")
    mu = R_(-320, 860, 1720, 400, m, 0, 8) + _tijolos(-150, 890, 1230, 1230, m, 70, 8) + R_(-320, 840, 1720, 36, cla(m, .2), 4, 7)
    mu += R_(880, 900, 180, 360, "#3a8a6a" if not n else "#2a5a5a", 6, 8) + "".join(P_(f"M{880+k*36},904 V1258", w=4) for k in range(1, 5)) + E_(908, 1090, 9, 9, "#ffd34a", 4)
    mu += forma("M-320,1240 C0,1220 700,1262 1400,1230 V2100 H-320 Z", g, f'<path d="M-320,1420 C200,1360 800,1470 1400,1390 V2100 H-320 Z" fill="{esc(g,.16)}" opacity=".7"/>') + capim(1380, esc(g, .26), 34, 6)
    c = "#8a80a0" if n else "#e0d0b4"
    mu += "".join(E_(x, y, rx, rx * .36, c, 6) for x, y, rx in ((960, 1300, 70), (900, 1390, 82), (800, 1490, 92), (690, 1600, 104), (560, 1730, 120)))
    v = P_("M60,1330 V600 M20,620 H100", w=22, c="#8a5a36") + P_("M800,1270 V610 M760,630 H840", w=20, c="#8a5a36") + _varal(66, 640, 796, 650, [("camisa", "#e5484d"), ("toalha", "#6ad0ff"), ("calca", "#3a5aa8"), ("meia", "#ffd34a"), ("camisa", "#f4f0e4")])
    b = _sombra(1010, 1560, 130, 20) + R_(900, 1290, 220, 260, "#c86a4a" if not n else "#7a4a5a", 4, 8) + _tijolos(906, 1310, 1116, 1540, "#c86a4a" if not n else "#7a4a5a", 16, 9) + R_(934, 1380, 152, 100, "#2a2028", 6, 7) + "".join(E_(x, 1466, 20, 13, k, 3) for x, k in ((962, "#ff8a3a"), (1000, "#ffc84a"), (1040, "#ff6a2a"), (1066, "#8a3a2a"))) + R_(884, 1262, 252, 36, "#8a8494", 4, 7) + P_("M940,1370 h140", w=7, c="#b8bcc8") + R_(972, 1060, 84, 206, "#b85a40" if not n else "#6a4254", 4, 8)
    b += "".join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="#fff" opacity="{o}"/>' for x, y, q, o in ((1010, 1010, 26, .5), (1040, 950, 36, .35), (1000, 870, 46, .22)))
    b += _sombra(150, 1590, 150, 20) + R_(40, 1420, 220, 160, "#e8a04a" if not n else "#8a6a5a", 4, 8) + _pol([(10, 1430), (150, 1310), (290, 1430)], "#e5484d" if not n else "#8a3a54", 8) + forma("M104,1580 V1500 Q150,1440 196,1500 V1580 Z", "#3a2430", "", 7) + R_(100, 1386, 100, 34, "#fff4d8", 6, 5) + f'<text x="150" y="1412" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="26" fill="{OL}">BOLT</text>' + E_(300, 1590, 44, 16, "#3a8ad8", 5) + E_(300, 1582, 32, 9, "#a8643a", 3)
    b += P_("M700,1420 C560,1380 620,1330 740,1360 C860,1390 700,1470 620,1430", w=16, c="#2a8a4a") + R_(520, 1352, 60, 20, "#ffb84a", 4, 4) + G_(E_(0, 0, 40, 40, "#fff", 6) + forma("M0,-18 L17,-5 L11,15 H-11 L-17,-5 Z", "#2a2a3a", "", 3) + P_("M0,-18 V-38 M17,-5 L36,-12 M11,15 L22,32 M-11,15 L-22,32 M-17,-5 L-36,-12", w=4), 420, 1540)
    return Cen([(ceu, .05, None), (fu, .55, None), (mu + v + b, 1, None)], moita(-20, 1960, 1.9, "#25543f" if n else "#3f9040") + moita(1110, 1970, 1.9, "#25543f" if n else "#3f9040", None if n else "#ff9ac0"))


# ------------------------------------------------------------------ 6
def ponto_onibus(chuva=True):
    ceu = _gr("#101638", "#4a4478", -100, 1400) + (estrelas(40) if not chuva else "") + nuvem(200, 220, 1.5, "#3a4070") + nuvem(820, 320, 1.8, "#343a68")
    fu = _silh(8, "#262c5c", 1290, 500, 980) + _silh(3, "#333a72", 1290, 260, 620)
    r = random.Random(3); fu += "".join(f'<rect x="{r.randint(-180,1220)}" y="{r.randint(560,1200)}" width="14" height="20" fill="{r.choice(("#ffdf7a","#ffc85a","#9ad0ff"))}" opacity="{r.choice((.9,.6,.4))}"/>' for _ in range(90))
    o = R_(-320, 1270, 1720, 60, "#6a6a90", 0, 7) + _pol([(-320, 1330), (1400, 1330), (1400, 1600), (-320, 1600)], "#7a7a9e", 7) + "".join(P_(f"M{x},1332 L{x-60},1598", w=4, c="#5c5c84") for x in range(-200, 1400, 150)) + P_("M-320,1462 H1400", w=4, c="#5c5c84")
    o += R_(-320, 1596, 1720, 40, "#9a9ab8", 0, 7) + R_(-320, 1634, 1720, 500, "#34345a", 0, 0) + "".join(R_(x, 1810, 150, 20, "#e8c05a", 2, 0) for x in range(-200, 1300, 280))
    # abrigo
    o += f'<path d="M170,700 H760 V1420 H170 Z" fill="#9ad0e8" opacity=".25"/>' + P_("M170,690 V1470 M760,690 V1470 M465,700 V1420", w=18, c="#4a5478") + f'<path d="M210,1400 L380,720 H440 L270,1400 Z M540,1400 L690,790 H716 L566,1400 Z" fill="#fff" opacity=".14"/>'
    o += R_(110, 610, 860, 84, "#e5703a", 14, 9) + R_(110, 660, 860, 30, "#b84e2a", 8, 0) + f'<text x="440" y="668" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="44" fill="#fff4dc">PONTO 12</text>' + R_(190, 694, 560, 16, "#fff6c8", 4, 4) + '<path d="M200,710 H740 L880,1470 H60 Z" fill="#fff0b0" opacity=".20"/>'
    o += R_(780, 790, 210, 600, "#39406a", 12, 9) + R_(800, 812, 170, 470, "#8ae0ff", 6, 5) + G_(E_(0, -70, 52, 52, "#ffd34a", 6) + forma("M-85,120 L-30,10 L10,60 L40,20 L85,120 Z", "#2fa58a", "", 6), 885, 1060) + f'<text x="885" y="880" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="34" fill="#1e3a5a">FÉRIAS</text><text x="885" y="1240" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="20" fill="#1e3a5a">vai pra praia!</text>' + '<path d="M780,1400 H990 L1130,1600 H700 Z" fill="#8ae0ff" opacity=".22"/>'
    o += R_(220, 1230, 360, 30, "#c9824a", 6, 7) + R_(220, 1130, 360, 26, "#c9824a", 6, 6) + R_(220, 1172, 360, 26, "#b8713c", 6, 6) + P_("M250,1260 V1420 M550,1260 V1420", w=16, c="#3a4064") + G_(R_(-34, -60, 68, 60, "#8a5ad8", 12, 6) + R_(-22, -34, 44, 24, "#a87af0", 6, 4) + P_("M-14,-60 q14,-24 28,0", w=5), 300, 1230)
    o += P_("M1060,1600 V640", w=18, c="#4a5478") + R_(996, 520, 130, 140, "#3a8ad8", 14, 8) + G_(R_(-34, -30, 68, 52, "#fff", 10, 4) + R_(-26, -22, 52, 22, "#3a8ad8", 4, 3) + E_(-18, 24, 8, 8, "#fff", 4) + E_(18, 24, 8, 8, "#fff", 4), 1061, 588)
    o += P_("M40,1600 V420 q0,-60 70,-60 h40", w=18, c="#4a5478") + forma("M130,350 h110 l-16,36 h-80 Z", "#5a648c", "", 6) + '<path d="M146,388 H226 L420,1560 H-60 Z" fill="#ffe28a" opacity=".13"/><ellipse cx="186" cy="390" rx="46" ry="10" fill="#fff3b0"/>'
    o += R_(640, 1310, 84, 120, "#2f8a6a", 8, 7) + R_(630, 1296, 104, 24, "#3fa57e", 6, 6) + _sombra(682, 1434, 60, 10)
    for x, y, rx, c in ((300, 1540, 170, "#ffe08a"), (880, 1530, 130, "#8ae0ff"), (160, 1740, 220, "#e5703a"), (760, 1760, 260, "#8ae0ff")):   # poças
        o += f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{rx*.15:.0f}" fill="#4a5490"/><ellipse cx="{x}" cy="{y}" rx="{rx*.5:.0f}" ry="{rx*.08:.0f}" fill="{c}" opacity=".45"/><ellipse cx="{x-20}" cy="{y-3}" rx="{rx*.72:.0f}" ry="{rx*.1:.0f}" fill="none" stroke="#bcd0ff" stroke-width="4" opacity=".6"/>'
    return Cen([(ceu, .05, None), (fu, .4, None), (o, 1, None)], "")


# ------------------------------------------------------------------ 7
def quarto_detalhado(noite=False):
    n = noite; pa = "#3c4484" if n else "#8fd0e4"; ma = "#8a5a44" if n else "#d09058"
    o = _gr(cla(pa, .06), esc(pa, .08), -100, 1300) + "".join(f'<path d="M{x},-60 V1290" stroke="{cla(pa,.1)}" stroke-width="40" opacity=".5"/>' for x in range(-140, 1260, 110)) + R_(-320, 1262, 1720, 34, "#f4ecd8" if not n else "#8a88b0", 0, 6)
    o += R_(610, 360, 330, 400, "#a8643a" if not n else "#5a4464", 8, 8) + (R_(634, 384, 282, 352, "#1a2358", 2, 5) + lua(840, 460, 34) + estrelas(1) + "".join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#fff"/>' for x, y in ((680, 430), (740, 480), (700, 560), (800, 600), (880, 560))) if n else R_(634, 384, 282, 352, "#9fe0ff", 2, 5) + nuvem(740, 470, .5) + f'<path d="M636,690 q70,-60 140,-10 t140,-10 V734 H636 Z" fill="#6cc24a"/>') + P_("M775,384 V736 M634,560 H916", w=8, c="#f4ecd8")
    o += "".join(forma(d, "#e5703a" if not n else "#8a4a6a", f'<path d="{h}" stroke="#1a1226" stroke-width="5" opacity=".2" fill="none"/>', 7) for d, h in (("M580,330 H680 Q668,560 610,790 H566 Z", "M610,340 Q612,560 590,780 M645,340 Q640,560 606,780"), ("M970,330 H870 Q882,560 940,790 H984 Z", "M940,340 Q938,560 960,780 M905,340 Q910,560 944,780"))) + P_("M540,326 H1010", w=14, c="#8a5a36")
    # pôsteres, luzinhas, prateleiras
    o += G_(R_(-85, -115, 170, 230, "#2a2a4a", 4, 6) + E_(0, -20, 50, 50, "#ffb84a", 5) + f'<ellipse cx="0" cy="-16" rx="82" ry="18" fill="none" stroke="#f4ecd8" stroke-width="9"/>' + f'<text y="86" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="30" fill="#f4ecd8">SATURNO</text>', 130, 430, 1, -3)
    o += G_(R_(-75, -95, 150, 190, "#e5484d", 4, 6) + forma("M12,-70 L-34,10 H-4 L-16,70 L36,-18 H6 Z", "#ffd34a", "", 5), 340, 500, 1, 4) + "".join(R_(x - 20, y - 8, 40, 16, "#ffe9a0", 2, 0, .7) for x, y in ((130, 318), (340, 404)))
    o += P_("M-150,210 Q120,310 400,200 T950,200 T1230,230", w=5, c="#3a3050") + "".join((f'<circle cx="{x}" cy="{y}" r="34" fill="{c}" opacity=".25"/>' if n else "") + E_(x, y, 11, 14, c, 4) for x, y, c in ((-60, 246, "#ffd34a"), (60, 272, "#ff7ab0"), (180, 272, "#6ad0ff"), (300, 242, "#6cf08a"), (430, 200, "#ffd34a"), (560, 190, "#ff7ab0"), (690, 212, "#6ad0ff"), (820, 222, "#6cf08a"), (950, 206, "#ffd34a"), (1060, 204, "#ff7ab0")))
    o += R_(20, 700, 430, 24, ma, 4, 6) + _livros(34, 700, 210, 92, 11) + G_(E_(0, -44, 40, 40, "#4ab0e8", 5) + forma("M-24,-66 q20,-18 30,2 q-8,24 -24,16 Z M4,-36 q24,-14 28,8 q-14,20 -28,8 Z", "#6cc24a", "", 3) + P_("M0,-4 V0 M-22,0 H22", w=8), 310, 696) + G_(R_(-14, -40, 28, 40, "#ffd34a", 3, 4) + R_(-26, -74, 52, 38, "#ffd34a", 6, 4) + P_("M-26,-64 q-18,10 0,24 M26,-64 q18,10 0,24", w=5), 400, 698)
    o += R_(20, 860, 260, 22, ma, 4, 6) + _livros(30, 860, 130, 76, 5) + _vaso(220, 860, .62, "#8a5ad8")
    # piso, cama, escrivaninha
    ch = R_(-320, 1290, 1720, 800, "#c98a54" if not n else "#5a4468", 0, 7) + "".join(f'<path d="M-320,{y} H1400" stroke="{"#a86c3c" if not n else "#463454"}" stroke-width="5"/>' for y in (1370, 1460, 1565, 1690, 1830)) + "".join(f'<path d="M{x},{y} v{h}" stroke="{"#a86c3c" if not n else "#463454"}" stroke-width="5"/>' for x, y, h in ((100, 1292, 78), (620, 1292, 78), (340, 1370, 90), (900, 1370, 90), (160, 1460, 105), (720, 1460, 105), (440, 1565, 125), (980, 1565, 125)))
    ch += E_(540, 1560, 400, 96, "#e5703a" if not n else "#8a4a6a", 7) + f'<ellipse cx="540" cy="1560" rx="330" ry="72" fill="none" stroke="#ffd9a0" stroke-width="12" stroke-dasharray="30 18" opacity=".8"/><ellipse cx="540" cy="1560" rx="230" ry="46" fill="#fff" opacity=".18"/>'
    ch += R_(1000, 880, 40, 520, ma, 12, 8) + R_(600, 1160, 420, 130, "#3a6ad0" if not n else "#2f4a9a", 20, 8) + f'<path d="M606,1200 Q800,1250 1012,1196 V1284 H606 Z" fill="#1a1226" opacity=".16"/>' + "".join(G_(forma("M0,-16 L5,-5 L16,-4 L7,4 L10,15 L0,9 L-10,15 L-7,4 L-16,-4 L-5,-5 Z", "#ffd34a", "", 3), x, y, 1) for x, y in ((660, 1210), (740, 1244), (820, 1206), (700, 1264), (900, 1250))) + R_(880, 1100, 130, 76, "#fff", 26, 7) + R_(590, 1284, 440, 44, ma, 6, 7) + R_(584, 1180, 32, 200, ma, 8, 8)
    ch += R_(-60, 1110, 440, 30, ma, 5, 7) + R_(-40, 1140, 130, 250, esc(ma, .08), 4, 7) + "".join(R_(-28, y, 106, 60, cla(ma, .1), 4, 5) + E_(25, y + 30, 8, 8, "#ffd34a", 3) for y in (1152, 1226, 1300)) + P_("M360,1140 V1390", w=20, c=esc(ma, .2))
    ch += R_(150, 960, 180, 122, "#2a2a3a", 8, 7) + f'<rect x="162" y="972" width="156" height="98" fill="{"#8ae0ff" if n else "#5a7ab0"}"/>' + P_("M180,996 h70 M180,1016 h100 M180,1036 h54", w=5, c="#fff") + R_(224, 1082, 32, 28, "#4a4a5a", 2, 5) + R_(60, 1040, 60, 70, "#e5484d", 6, 6) + P_("M72,1040 l-8,-46 M90,1040 v-56 M106,1040 l12,-44", w=7, c="#ffb84a")
    if n: ch += '<path d="M150,1080 L-60,1500 H520 L330,1080 Z" fill="#8ae0ff" opacity=".12"/>'
    ch += G_(forma("M-70,10 C-60,-40 -20,-20 0,-34 C30,-50 66,-20 74,10 Z", "#6cc24a", "", 6) + P_("M-30,-10 q20,10 40,-6", w=4), 430, 1440) + G_(E_(0, 0, 34, 34, "#ff8a3a", 6) + P_("M-34,0 H34 M0,-34 V34", w=4), 900, 1500) + G_(forma("M-44,8 Q-44,-20 -14,-20 L10,-8 Q44,-6 44,8 Z", "#f4f4f8", "", 5) + P_("M-44,10 H44", w=7, c="#e5484d"), 820, 1640, 1.1, -14)
    return Cen([(o, .8, None), (ch, 1, None)], "")


# ------------------------------------------------------------------ 8
def biblioteca_antiga():
    L, R, T, B_ = 380, 700, 560, 1060
    o = _gr("#4a2c2a", "#2e1a20") + _pol([(-320, -400), (1400, -400), (R, T), (L, T)], "#5a3a34", 7) + _pol([(-320, 2100), (L, B_), (R, B_), (1400, 2100)], "#8a5238", 7)
    o += "".join(f'<path d="M{x0},2100 L{540+(x0-540)*.16:.0f},{B_}" stroke="#6a3c2a" stroke-width="6"/>' for x0 in range(-300, 1500, 170)) + _pol([(250, 2100), (482, B_), (598, B_), (830, 2100)], "#a83a3e", 7) + _pol([(300, 2100), (494, B_), (586, B_), (780, 2100)], "none", 5)
    o += R_(L, T, R-L, B_-T, "#7a5040", 0, 7) + forma("M460,1060 V720 Q540,620 620,720 V1060 Z", "#ffd88a", "", 9) + P_("M540,668 V1060 M460,800 H620 M460,930 H620", w=7) + '<path d="M460,1060 L200,2000 H880 L620,1060 Z" fill="#ffe0a0" opacity=".22"/>' + E_(540, 610, 30, 30, "#f4ecd8", 6) + P_("M540,610 V592 M540,610 H552", w=4)
    ks = [1 - .76 ** i for i in range(0, 9)]; rr = random.Random(4)
    for lado in (0, 1):
        X = (lambda k: -320 + (L + 320) * k) if not lado else (lambda k: 1400 - (1400 - R) * k)
        Y = lambda t, k: (-400 + 2500 * t) * (1 - k) + (T + (B_ - T) * t) * k
        o += _pol([(X(0), Y(.02, 0)), (X(1), Y(.02, 1)), (X(1), Y(1, 1)), (X(0), Y(1, 0))], "#6a4030", 7)
        for p in range(6):
            t0, t1 = .05 + p * .155, .05 + p * .155 + .13
            for i in range(len(ks) - 1):
                a, b = ks[i] + .012 * (1 - ks[i]), ks[i+1] - .012 * (1 - ks[i])
                o += _pol([(X(a), Y(t0, a)), (X(b), Y(t0, b)), (X(b), Y(t1, b)), (X(a), Y(t1, a))], "#2e1a1e", 4)
                m = 8 if i < 4 else 4
                for j in range(m):
                    u0, u1 = a + (b - a) * j / m, a + (b - a) * (j + .9) / m
                    if rr.random() < .1: continue
                    h = t1 - (t1 - t0) * rr.uniform(.62, .92); c = rr.choice(("#b8403e", "#3a6a9a", "#c8963a", "#4a7a4a", "#6a4a8a", "#d8c8a0", "#8a3a4a"))
                    o += _pol([(X(u0), Y(h, u0)), (X(u1), Y(h, u1)), (X(u1), Y(t1, u1)), (X(u0), Y(t1, u0))], c, 3)
    o += P_("M170,1500 L330,420 M262,1500 L390,440", w=16, c="#c98a4a") + "".join(P_(f"M{170+160*k:.0f},{1500-1080*k:.0f} L{262+128*k:.0f},{1500-1060*k:.0f}", w=12, c="#e0a860") for k in (.1, .22, .34, .46, .58, .7, .82))
    o += P_("M540,-100 V180", w=8, c="#c8963a") + G_(P_("M-150,0 Q0,90 150,0 M0,-60 V40", w=12, c="#c8963a") + "".join(f'<circle cx="{x}" cy="-26" r="60" fill="#ffe08a" opacity=".22"/>' + R_(x - 9, -24, 18, 34, "#fff4d8", 3, 4) + forma(f"M{x},-60 q14,20 0,34 q-14,-14 0,-34 Z", "#ffb84a", "", 3) for x in (-150, -75, 0, 75, 150)), 540, 230)
    d = _sombra(880, 1610, 220, 26) + R_(690, 1330, 430, 40, "#a8643a", 6, 8) + P_("M730,1370 V1600 M1080,1370 V1600", w=26, c="#7a4428") + G_(forma("M-54,0 Q0,-70 54,0 Z", "#2f8a5a", "", 6) + P_("M0,0 V66 M-30,70 H30", w=10, c="#c8963a") + '<path d="M-50,4 H50 L110,76 H-110 Z" fill="#ffe9a0" opacity=".45"/>', 980, 1258) + "".join(R_(740 + k * 4, 1306 - k * 24, 130 - k * 8, 24, c, 3, 5) for k, c in enumerate(("#b8403e", "#3a6a9a", "#c8963a"))) + G_(forma("M0,0 Q-40,-24 -84,-10 V22 Q-40,8 0,30 Q40,8 84,22 V-10 Q40,-24 0,0 Z", "#fff6e0", "", 5) + P_("M0,0 V28", w=4), 890, 1304, .7)
    d += "".join(f'<circle cx="{rr.uniform(300,800):.0f}" cy="{rr.uniform(600,1700):.0f}" r="{rr.choice((3,4,5))}" fill="#ffe9b8" opacity=".5"/>' for _ in range(40))
    return Cen([(o, .85, None), (d, 1, None)], "")


# ------------------------------------------------------------------ 9
def terraco(noite=True):
    n = noite
    ceu = (_gr("#0f1640", "#5a4a92", -100, 1200) + estrelas(120, 9, 1000) + lua(800, 300, 92)) if n else (_gr("#ff8a7a", "#ffe0a0", -100, 1200, "#ffb07a") + solz(300, 820, 110, "#fff0a0") + nuvem(760, 360, 1.1, "#ffe4d8") + nuvem(160, 480, .8, "#ffe4d8"))
    r = random.Random(12)
    fu = _silh(4, "#2a3068" if n else "#d87a8a", 1260, 380, 760) + _silh(11, "#38407c" if n else "#b85a7a", 1260, 200, 460)
    if n: fu += "".join(f'<rect x="{r.randint(-180,1240)}" y="{r.randint(720,1230)}" width="13" height="18" fill="{r.choice(("#ffdf7a","#ffb85a","#9ad8ff"))}" opacity="{r.choice((1,.8,.5))}"/>' for _ in range(150))
    m = "#6a6492" if n else "#e8b890"; c = "#4e4a78" if n else "#c8967a"
    o = R_(-320, 1160, 1720, 150, m, 0, 8) + _tijolos(-150, 1170, 1230, 1300, m, 30, 5) + R_(-320, 1136, 1720, 36, cla(m, .2), 4, 7) + R_(-320, 1306, 1720, 800, c, 0, 7) + "".join(f'<path d="M-320,{y} H1400" stroke="{esc(c,.16)}" stroke-width="5"/>' for y in (1390, 1500, 1640, 1810)) + "".join(f'<path d="M{540+(x-540)*.7:.0f},1310 L{x},2000" stroke="{esc(c,.16)}" stroke-width="5"/>' for x in range(-400, 1500, 230))
    az = "#3a6ab8" if n else "#4a9ae8"
    o += P_("M60,1330 V1010 M270,1330 V1010 M60,1200 L270,1040 M270,1200 L60,1040", w=18, c="#8a8494") + forma("M20,760 H310 L290,1010 H40 Z", az, f'<path d="M200,750 h130 v280 h-160 Z" fill="{esc(az,.25)}"/><path d="M60,790 L74,980" stroke="#fff" stroke-width="12" opacity=".35"/>', 9) + R_(6, 724, 318, 44, cla(az, .12), 10, 8) + P_("M290,980 h60 v340", w=14, c="#b8bcc8")
    o += P_("M960,1150 V700 M890,740 H1030 M905,790 H1015 M920,840 H1000", w=10, c="#4a4460") + G_(E_(0, 0, 74, 60, "#e8e8f0", 7) + P_("M0,0 L-54,-44", w=7) + E_(-54, -44, 9, 9, "#e5484d", 4) + P_("M20,50 L40,120", w=12, c="#8a8494"), 760, 1060, 1, -18)
    o += P_("M400,1330 V820", w=16, c="#8a5a36") + P_("M1120,1340 V800", w=16, c="#8a5a36") + _varal(402, 850, 1118, 836, [("toalha", "#ffd34a"), ("camisa", "#3a8ad8"), ("meia", "#e5484d"), ("meia", "#e5484d"), ("calca", "#4a5a8a")])
    o += R_(880, 1400, 230, 24, "#e5484d", 8, 6) + P_("M900,1424 L880,1520 M1090,1424 L1110,1520", w=12, c="#c8ccd8") + forma("M884,1400 L868,1270 H896 L910,1400 Z", "#e5484d", "", 6) + _sombra(995, 1526, 130, 14) + "".join(_vaso(x, 1400, s, k) for x, s, k in ((120, .8, "#d8703a"), (230, .62, "#8a5ad8")))
    if n: o += "".join(f'<circle cx="{x}" cy="{y}" r="50" fill="#ffe08a" opacity=".22"/>' + E_(x, y, 12, 15, "#ffe08a", 4) for x, y in ((470, 1120), (600, 1146), (730, 1146), (860, 1120)))
    return Cen([(ceu, .05, None), (fu, .35, None), (o, 1, None)], "")


CENARIOS_48 = dict(rua_de_cima=rua_de_cima, janela_de_fora=janela_de_fora, corredor_escola=corredor_escola, casa_cortada=casa_cortada, quintal=quintal,
                   ponto_onibus=ponto_onibus, quarto_detalhado=quarto_detalhado, biblioteca_antiga=biblioteca_antiga, terraco=terraco)
