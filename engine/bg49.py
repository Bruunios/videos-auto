"""TÉCNICAS DE CÂMERA E TRANSIÇÃO (02/01/2027), desenhadas em vetor a cada quadro: a câmera atravessa de uma cena para a outra sem perder nitidez.
Uso no scenes.py:  TELA(lambda t: avenida_a_pe(t)) dentro de actors=[...], com bg=VAZIO e camera=[(0, 1, 540, 960)].
  anda(t, kind, x, pés, s)      personagem andando no lugar (passo de verdade)          lente(t, chaves, svg)  câmera: chaves = [(t, zoom, x, y)]
  avenida_a_pe   multidão vindo de frente; no fim um tênis cobre a tela (emenda no escuro)
  cidade_abre    sai do escuro, num telhado, e abre até a cidade vista de cima, com gente andando
  mapa_parede    close no rosto -> desliza até o desenho -> abre e revela quem está do lado
  sombra_carros  pessoas na calçada; na parede, a sombra do que não existe mais, que se desfaz em pontinhos
  passaro_desce  a câmera desce do fio até a avenida passando pelos andares
  faixa_horta    a mão tira a faixa da rua e planta no lugar
  carteiro       acompanha de lado, cidade correndo atrás    mapa_trilhas  vista de cima, o caminho vai sendo desenhado
  banco_tenis    dois no banco, os tênis se desmancham       vitrine       tênis na vitrine como joia, celular na cesta de promoção"""
import math, random
import bg48 as _b48
globals().update({k: v for k, v in vars(_b48).items() if not k.startswith('__')})
from bichos import OL, P_, E_, G_, forma, esc, cla
from bg33 import Cen, _gr, R_, nuvem, solz, arvore, moita, poste, banco
from chars import character

VAZIO = Cen([('<rect x="-300" y="-100" width="1700" height="2200" fill="#10131f"/>', 1, None)], "")


def TELA(fn, **kw):
    return dict(fn=lambda t: f'<g transform="translate(-540,-960)">{fn(t)}</g>', svg="<g/>", x=0, y=0, w=1080, h=1920, anim="still", **kw)


def su(x):
    x = max(0., min(1., x)); return x * x * (3 - 2 * x)


def entre(t, ch):
    """interpola [(t, v...)] com suavidade"""
    if t <= ch[0][0]: return ch[0][1:]
    for a, b in zip(ch, ch[1:]):
        if t < b[0]:
            k = su((t - a[0]) / (b[0] - a[0])); return tuple(p + (q - p) * k for p, q in zip(a[1:], b[1:]))
    return ch[-1][1:]


def lente(t, ch, svg):
    """câmera em vetor: [(t, zoom, x, y)] — (x, y) fica no centro da tela. O zoom anda em escala log (sem solavanco)"""
    z, x, y = entre(t, [(c[0], math.log(c[1]), c[2], c[3]) for c in ch]); z = math.exp(z)
    return f'<g transform="translate(540,960) scale({z:.4f}) translate({-x:.1f},{-y:.1f})">{svg}</g>'


def _pose(L=(12, -4), R=(12, -4), legs=(0, 0), knees=(0, 0), tilt=0, look=(0, 0)):
    return dict(L=L, R=R, legs=legs, knees=knees, tilt=tilt, foot=(0, 0), look=look, fist=False, front=False)


def gente(kind, expr, x, pes, s, t=0., ph=0., fala=0., flip=False, **p):
    """personagem parado, mas vivo (respira, pisca, olha)"""
    q = dict(L=(12, -4), R=(12, -4)); q.update(p)
    b = 2.5 * math.sin(t * 2.3 + ph)
    q["L"] = (q["L"][0] + b, q["L"][1] + b); q["R"] = (q["R"][0] - b, q["R"][1] + b)
    return character(kind, expr, x - 150 * s, pes - (445 + b * .6) * s, s, pose=_pose(**q), flip=flip, blink=((t + ph) % 2.7) < .11, talk=fala)


def anda(t, kind, x, pes, s, expr="smile", v=8.5, ph=0., flip=False, amp=24, tilt=0):
    a = math.sin(t * v + ph); c = math.cos(t * v + ph)
    p = _pose(L=(14 + 30 * a, 26), R=(14 - 30 * a, 26), legs=(amp * a, -amp * a), knees=(max(0, 34 * c), max(0, -34 * c)), tilt=tilt + 2 * a)
    return character(kind, expr, x - 150 * s, pes - (445 + 12 * abs(c)) * s, s, pose=p, flip=flip, blink=((t + ph) % 2.9) < .11)


def tenis(x, y, s=1., c="#e5484d", gasto=0, rot=0):
    o = forma("M-92,8 C-98,-30 -84,-66 -62,-70 C-50,-60 -34,-58 -20,-72 C0,-44 34,-30 66,-24 C92,-18 98,0 96,14 Z", c,
              f'<path d="M-110,-2 Q0,-14 110,2 V30 H-110 Z" fill="{esc(c, .2)}"/><path d="M-78,-58 q10,24 4,52" stroke="{cla(c, .45)}" stroke-width="9" fill="none"/><path d="M58,-40 q36,10 40,50 h-60 q-2,-34 20,-50 Z" fill="#fff" opacity=".85"/>', 6)
    o += R_(-98, 8, 198, 24, "#f8f4ec" if not gasto else "#cfc4ae", 12, 6) + "".join(P_(f"M{-16+k*20},{-66+k*13} l-14,20", w=7, c="#fff") for k in range(4))
    if gasto: o += forma("M58,-24 q16,-16 34,2 q6,14 -8,18 q-20,0 -26,-20 Z", "#e8b894", "", 5) + "".join(E_(66 + k * 11, -14 + k * 3, 6, 6, "#f2c9a8", 3) for k in range(3)) + P_("M-70,-30 l18,12 M-62,-40 l22,14", w=5)
    return G_(o, x, y, s, rot)


def sol_ado(k):
    """sola do tênis vista de baixo, para cobrir a tela"""
    o = forma("M-120,250 C-170,120 -110,20 -130,-110 C-140,-240 -60,-300 20,-296 C120,-290 160,-200 140,-80 C122,40 150,140 120,250 C90,330 -80,330 -120,250 Z", "#2a2733", "", 12)
    o += "".join(P_(f"M{-96+abs(j)*3},{j*40} l30,-16 l32,16 l32,-16 l32,16 l30,-16", w=13, c="#4b4658") for j in range(-6, 7))
    return o


# ------------------------------------------------------------------ 1: avenida
def _predios(seed, base, hmin, hmax, cores, x0=-260, x1=1340):
    r = random.Random(seed); o = ""; x = x0
    while x < x1:
        w = r.choice((170, 200, 230)); h = r.randint(hmin, hmax); c = r.choice(cores)
        o += R_(x, base - h, w, h + 30, c, 4, 6) + R_(x - 8, base - h - 18, w + 16, 24, esc(c, .2), 4, 6) + f'<rect x="{x+w*.7:.0f}" y="{base-h+8}" width="{w*.28:.0f}" height="{h}" fill="{esc(c,.12)}"/>'
        for j in range(int(h // 105)):
            for k in range(2):
                X, Y = x + 26 + k * (w - 52) * .55, base - h + 34 + j * 105
                o += R_(X, Y, w * .26, 56, r.choice(("#bfe9fa", "#ffe9a0", "#8ad0ee")), 4, 5)
                if r.random() < .4: o += R_(X - 6, Y + 52, w * .26 + 12, 14, "#a8663a", 4, 4) + "".join(E_(X + 6 + q * 13, Y + 48, 8, 8, r.choice(("#e5484d", "#ffd34a", "#ff9ac0")), 3) for q in range(4))
        x += w + 4
    return o


CASAS = ["#ff9a86", "#7fb4f5", "#f7cb6a", "#a98af0", "#78d0b4", "#f2a0c0"]
_AV = None


def _avenida_fundo():
    global _AV
    if _AV is None:
        a = _gr("#48aef2", "#e6f7ff", -100, 1000) + solz(830, 260, 80) + nuvem(230, 300, 1.2) + nuvem(700, 440, .8)
        a += _predios(4, 900, 330, 620, [cla(c, .35) for c in CASAS])
        # lados em perspectiva
        for sd in (-1, 1):
            for i, (d0, d1, c) in enumerate(((.0, .3, CASAS[0 if sd < 0 else 3]), (.3, .55, CASAS[1 if sd < 0 else 4]), (.55, .78, CASAS[2 if sd < 0 else 5]))):
                X = lambda d: 540 + sd * (760 - 620 * d); T = lambda d: -60 + 700 * d; B_ = lambda d: 1560 - 640 * d
                a += f'<path d="M{X(d0):.0f},{T(d0):.0f} L{X(d1):.0f},{T(d1):.0f} V{B_(d1):.0f} L{X(d0):.0f},{B_(d0):.0f} Z" fill="{c}" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
                for j in range(4):
                    for q in (.22, .62):
                        e0, e1 = d0 + (d1 - d0) * q, d0 + (d1 - d0) * (q + .2); y = lambda d, f: T(d) + (B_(d) - T(d)) * f
                        f0, f1 = .1 + j * .2, .2 + j * .2
                        a += f'<path d="M{X(e0):.0f},{y(e0,f0):.0f} L{X(e1):.0f},{y(e1,f0):.0f} L{X(e1):.0f},{y(e1,f1):.0f} L{X(e0):.0f},{y(e0,f1):.0f} Z" fill="{"#ffe9a0" if (i+j)%3==0 else "#bfe9fa"}" stroke="{OL}" stroke-width="5"/>'
        a += f'<path d="M420,905 H660 L1500,2100 H-420 Z" fill="#8b8798" stroke="{OL}" stroke-width="7"/><path d="M455,905 H625 L1130,2100 H-50 Z" fill="#77738a"/>'
        a += "".join(f'<path d="M{540-4-k*3.2:.0f},{960+k*k*16} h{8+k*6.4:.0f} l{k*1.2:.0f},{18+k*13} h{-8-k*8.8:.0f} Z" fill="#ffe07a"/>' for k in range(1, 8))
        # horta e vasos nas beiradas
        for k in range(1, 7):
            for sd in (-1, 1):
                x = 540 + sd * (120 + k * k * 17 + k * 24); y = 930 + k * k * 24; z = .22 + k * .13
                a += G_(R_(-60, -30, 120, 44, "#a8663a", 6, 6) + moita(0, -34, .62) + "".join(E_(-34 + q * 34, -62 - (q % 2) * 20, 13, 13, "#e5484d" if k % 2 else "#ffd34a", 4) for q in range(3)), x, y, z)
        _AV = a
    return _AV


TURMA = [("dona_cida", 250, 1.3), ("marcao", 830, 1.35), ("yumi", 130, 1.0), ("gui", 960, 1.0), ("seu_ze", 360, .78), ("malu", 720, .78), ("theo", 210, .62), ("nina", 870, .62), ("jorge", 440, .5), ("pri", 640, .5), ("beto", 330, .4), ("lia", 750, .4)]


def avenida_a_pe(t, fim=3.4):
    o = _avenida_fundo()
    for i, (k, x, s) in sorted(enumerate(TURMA), key=lambda q: q[1][2]):
        z = s * (1 + .05 * t); o += anda(t, k, 540 + (x - 540) * (1 + .05 * t), 905 + 560 * s * .98 + 14 * t * s, z, ("smile", "happy", "pensativo", "rindo")[i % 4], 8.5 + (i % 3), i * 1.3)
    bra = su((t - .9) / .35) - su((t - 2.3) / .3)
    a, c = math.sin(t * 8.5), math.cos(t * 8.5)
    p = _pose(L=(14 + 26 * a + 100 * bra, 26), R=(14 - 26 * a + 100 * bra, 26), legs=(22 * a, -22 * a), knees=(max(0, 30 * c), max(0, -30 * c)), tilt=2 * a)
    n = character("nico", "happy" if t < fim - .7 else "encantado", 540 - 150 * 1.95, 1640 - (445 + 10 * abs(c)) * 1.95, 1.95, pose=p, blink=1.5 < t < 1.6)
    o = lente(t, [(0, 1.12, 540, 1050), (fim - .7, 1.0, 540, 980), (fim, 1.06, 540, 1000)], o + n)
    k = (t - (fim - .62)) / .5                                     # o tênis cobre a tela
    if k > 0:
        k = min(1, k); q = k ** 2.1
        o += G_(sol_ado(k), 560 + 60 * (1 - k), 1500 - 540 * k, .25 + 5.2 * q, -18 * (1 - k)) + f'<rect x="-50" y="-50" width="1200" height="2100" fill="#2a2733" opacity="{max(0, (k-.8)/.2):.2f}"/>'
    return o


# ------------------------------------------------------------------ 2: cidade de cima
_CI = None


def _cidade():
    global _CI
    if _CI is None:
        r = random.Random(5); g = "#8fd06a"
        o = f'<rect x="-700" y="-900" width="2500" height="3700" fill="{g}"/>'
        xs, ys = [-420, -60, 300, 660, 1020, 1380], [-700, -320, 60, 440, 820, 1200, 1580, 1960, 2340]
        for x in xs: o += f'<rect x="{x}" y="-900" width="84" height="3700" fill="#e9d9b4" stroke="{OL}" stroke-width="5"/>'
        for y in ys: o += f'<rect x="-700" y="{y}" width="2500" height="84" fill="#e9d9b4" stroke="{OL}" stroke-width="5"/>'
        for x in xs: o += "".join(f'<rect x="{x+3}" y="{y+2}" width="78" height="80" fill="#e9d9b4"/>' for y in ys)
        tel = ["#d8583e", "#e08a4a", "#b84a6a", "#8a6ab8", "#4a8ab0", "#d8703a"]
        for x in xs:
            for y in ys:
                cx, cy = x + 84 + 138, y + 84 + 148
                if r.random() < .2 and (x, y) != (300, 820):
                    o += E_(cx, cy, 92, 92, "#6cbf52", 5) + E_(cx, cy, 46, 46, "#4ab8e8", 5) + E_(cx, cy, 22, 22, "#bfeaff", 0) + "".join(G_(moita(0, 20, .36), cx + 100 * math.cos(q), cy + 110 * math.sin(q)) for q in (.8, 2.3, 3.9, 5.5)); continue
                for dx, dy, w, h in ((-72, -74, 112, 120), (66, -66, 104, 136), (-66, 76, 124, 112), (70, 82, 108, 100)):
                    c = r.choice(tel); w -= r.randint(0, 14); h -= r.randint(0, 14)
                    if r.random() < .16: o += "".join(G_(moita(0, 14, .26), cx + dx - 34 + q * 34, cy + dy - 20 + (q % 2) * 44) for q in range(3)); continue
                    o += f'<g transform="translate({cx+dx},{cy+dy})"><rect x="{-w/2+10}" y="{-h/2+12}" width="{w}" height="{h}" fill="#1a1226" opacity=".22"/>' + R_(-w/2, -h/2, w, h, c, 4, 5)
                    o += f'<path d="M{-w/2},{-h/2} L{-w/5:.0f},0 L{w/5:.0f},0 L{w/2},{-h/2} Z" fill="{cla(c,.18)}"/><path d="M{w/2},{-h/2} L{w/5:.0f},0 L{w/2},{h/2} Z" fill="{esc(c,.18)}"/>' + P_(f"M{-w/2},{-h/2} L{-w/5:.0f},0 H{w/5:.0f} L{w/2},{-h/2} M{-w/2},{h/2} L{-w/5:.0f},0 M{w/2},{h/2} L{w/5:.0f},0", w=3.5)
                    o += (R_(w*.12, -h*.3, 18, 18, "#a86a54", 2, 4) if r.random() < .5 else R_(-w*.3, h*.12, 34, 24, "#2f5a9a", 2, 4)) + "</g>"
        _CI = o
    return _CI


def _deci(x, y, c, h, a, t, ph):
    """pessoa vista de cima, andando"""
    p = 9 * math.sin(t * 9 + ph)
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({a}) scale(1.45)"><ellipse cx="6" cy="8" rx="17" ry="14" fill="#1a1226" opacity=".22"/><ellipse cx="{p:.1f}" cy="-8" rx="9" ry="6" fill="{OL}"/><ellipse cx="{-p:.1f}" cy="8" rx="9" ry="6" fill="{OL}"/><ellipse rx="11" ry="18" fill="{c}" stroke="{OL}" stroke-width="2.6"/><circle r="9" fill="{h}" stroke="{OL}" stroke-width="2.4"/></g>'


def _formigas(t, n=120, seed=2, x0=-420, x1=1400, y0=-700, y1=2300):
    r = random.Random(seed); o = ""
    for i in range(n):
        v = r.choice((-1, 1)) * r.uniform(60, 120); c = r.choice(CASAS + ["#e5484d", "#3a8ad8", "#ffd34a"]); h = r.choice(("#6a4232", "#b8562e", "#f0ecf4", "#8a5a34", "#e8b84a")); ph = r.uniform(0, 6)
        if i % 2: x = r.choice((-420, -60, 300, 660, 1020, 1380)) + r.uniform(20, 64); y = y0 + (r.uniform(0, 3000) + v * t) % 3000; a = 90 if v > 0 else -90
        else: y = r.choice((-320, 60, 440, 820, 1200, 1580, 1960)) + r.uniform(20, 64); x = x0 + (r.uniform(0, 1820) + v * t) % 1820; a = 0 if v > 0 else 180
        o += _deci(x, y, c, h, a, t, ph)
    return o


def cidade_abre(t, fim=2.):
    o = _cidade() + _formigas(t)
    o = lente(t, [(0, 9, 342, 862), (.9, 1.5, 440, 900), (1.4, 1.0, 540, 960), (fim, .8, 540, 960)], o)
    o += "".join(nuvem(x + 30 * t * (1 if x < 540 else -1), y, 1.6, "#ffffff", .0 + .85 * su((t - .8) / .5)) for x, y in ((30, 260), (1060, 1330)))
    return o + f'<rect x="-50" y="-50" width="1200" height="2100" fill="#2a2733" opacity="{1 - su(t/.28):.2f}"/>'


# ------------------------------------------------------------------ 3: Nico e o desenho na parede
def mapa_parede(t, fim=2.4, fala=0.):
    o = _gr("#ffe6b0", "#ffd394", -700, 1500) + "".join(f'<path d="M{x},-700 V1380" stroke="#f4c67e" stroke-width="26" opacity=".4"/>' for x in range(-700, 2000, 110))
    o += R_(-800, 1380, 2900, 30, "#fff3d8", 0, 6) + R_(-800, 1410, 2900, 900, "#b8743f", 0, 6) + "".join(P_(f"M-800,{1500+k*110} H2100", w=5, c="#945528") for k in range(7)) + "".join(P_(f"M{-600+k*330+(j%2)*150},{1410+j*110-20*(j>0)} v{92}", w=5, c="#945528") for k in range(8) for j in range(5))
    # mural com a cidade desenhada à mão
    o += R_(560, 300, 860, 760, "#c98d54", 14, 9) + R_(590, 330, 800, 700, "#fffaf0", 4, 4)
    for x, y, w, h, c in ((650, 420, 130, 110, "#ff9a86"), (820, 390, 110, 150, "#7fb4f5"), (1190, 420, 150, 110, "#a98af0"), (660, 800, 120, 140, "#78d0b4"), (1210, 790, 130, 150, "#f7cb6a")):
        o += f'<g stroke="{OL}" stroke-width="6" stroke-linejoin="round" fill="{c}" fill-opacity=".8"><path d="M{x},{y} h{w} v{h} h{-w} Z"/><path d="M{x-14},{y} l{w/2+14},-54 l{w/2+14},54 Z" fill="{esc(c,.15)}"/><path d="M{x+w*.38},{y+h} v{-h*.45} h{w*.24} v{h*.45}" fill="#fff"/></g>'
    k = su((t - .7) / 1.0); L = 1500
    o += f'<path d="M700,700 C860,600 900,760 1000,690 S1160,560 1270,680" stroke="#e5484d" stroke-width="20" fill="none" stroke-linecap="round" stroke-dasharray="{L}" stroke-dashoffset="{L-780*k:.0f}"/>'
    px, py = entre(t, [(.7, 700, 700), (1.0, 880, 660), (1.3, 1010, 684), (1.7, 1270, 680)])
    o += tenis(1290, 690, .0 + .62 * su((t - 1.55) / .25), "#3a8ad8", 0, -12)
    o += G_(R_(-14, -150, 28, 130, "#e5484d", 5, 6) + forma("M-14,-20 H14 L0,16 Z", "#f4d9b0", "", 5), px, py, 1., 24)
    o += R_(1330, 1040, 220, 340, "#8a5a36", 8, 7) + R_(1352, 1070, 176, 120, "#a8704a", 6, 5) + R_(1352, 1210, 176, 120, "#a8704a", 6, 5) + G_(moita(0, 0, .9), 1440, 1036)
    vx = 1060 + 420 * (1 - su((t - 1.5) / .35))
    o += gente("vo_nena", "surprised" if t < 2.05 else "rindo", vx, 1530, 1.35, t, 1, flip=True, L=(12, -4), R=(12 + 100 * su((t - 1.95) / .25), 10))
    o += gente("nico", "smile" if t < .55 else ("encantado" if t < 1.5 else "happy"), 470, 1530, 1.45, t, 0, fala, R=(20 + 80 * su((t - .35) / .3), 20), L=(12 + 110 * su((t - 1.75) / .25), 24), look=(7 * su((t - .3) / .3), -4 * su((t - .3) / .3)))
    return lente(t, [(0, 3.0, 480, 1150), (.5, 2.7, 500, 1140), (.95, 1.75, 950, 720), (1.4, 1.6, 1120, 720), (1.8, .98, 790, 1010), (fim, .94, 790, 1010)], o)


# ------------------------------------------------------------------ 4: sombras
SOMB = '<filter id="sb" x="-20%" y="-20%" width="140%" height="140%"><feColorMatrix type="matrix" values="0 0 0 0 .42  0 0 0 0 .16  0 0 0 0 .34  0 0 0 1 0"/></filter>'


def sombra_carros(t, fim=3.):
    o = SOMB + _gr("#ffd27a", "#ff9f52", -100, 1330) + "".join(R_(x, y, 74, 30, "#f0893e", 4, 0, .35) for x, y in ((120, 420), (210, 460), (760, 380), (860, 540), (330, 720), (640, 640), (930, 800), (60, 840)))
    o += R_(-100, 90, 1280, 40, "#8a3a2a", 0, 6) + "".join(forma(f"M{-60+j*122},130 h122 v76 q-61,62 -122,0 Z", "#e5484d" if j % 2 else "#fff3dc", w=6) for j in range(10))
    sobe = su((t - .1) / .5)
    r = random.Random(3)
    for i, (x, m, s, dl) in enumerate(((190, "suv", 2.3, 0.), (640, "sedan", 2.0, .3), (960, "hatch", 2.1, .6))):
        k = max(0, (t - 1.25 - dl) / .55); y = (1120, 860, 1130)[i] + 60 * (1 - sobe)
        if k < 1:
            o += f'<g filter="url(#sb)" opacity="{.92*sobe*(1-su(k)):.2f}" transform="translate({x+ (60*(1-sobe))},{y}) scale({s*(1+.1*(1-sobe)):.3f})">{car_p(0, 0, 1, modelo=m)}</g>'
        if 0 < k < 2.2:                                            # se desfaz em pontinhos
            for _ in range(46):
                a, b, c = r.uniform(-360, 360), r.uniform(-300, 40), r.uniform(.5, 1.4)
                o += f'<circle cx="{x+a+70*k*c:.0f}" cy="{y+b-190*k*c-30*math.sin(k*3+a):.0f}" r="{max(0, 13*c*(1-k/2.2)):.1f}" fill="#6c2957" opacity="{.6*(1-k/2.2):.2f}"/>'
        else:
            for _ in range(46): r.uniform(0, 1); r.uniform(0, 1); r.uniform(0, 1)
    o += R_(-100, 1290, 1280, 46, "#e9c79a", 0, 6) + R_(-100, 1336, 1280, 220, "#d9a878", 0, 6) + "".join(P_(f"M{x},1340 l-34,214", w=5, c="#b98454") for x in range(0, 1300, 180)) + R_(-100, 1556, 1280, 500, "#7a5a8a", 0, 6) + R_(-100, 1556, 1280, 26, "#5e4270", 0, 0)
    vira = t > 1.5
    for i, (k, x, e) in enumerate((("dona_cida", 210, "surprised"), ("nico", 540, "confuso"), ("seu_ze", 870, "surprised"))):
        ou = su((t - 1.95 - i * .1) / .25)
        o += gente(k, ("smile" if t < .75 + i * .12 else (e if t < 2. + i * .1 else ("encantado" if i == 1 else "aliviado"))), x, 1520, 1.02, t, i * 2, R=(12 + 118 * ou * (i != 2), -4 + 66 * ou * (i != 2)), L=(12 + 118 * ou * (i == 2), -4 + 66 * ou * (i == 2)), look=(0, -7 * su((t - .7) / .2) * (1 - ou)))
    return lente(t, [(0, 1.5, 540, 1330), (.65, 1.0, 540, 960), (2.0, 1.0, 540, 960), (fim, 1.25, 540, 1120)], o)


# ------------------------------------------------------------------ 5: passarinho
def passaro(x, y, s=1., t=0., voa=0, canta=0, flip=False, c="#3a9ae8"):
    b = math.sin(t * 24) if voa else 0
    o = forma("M-96,10 L-150,-14 L-140,16 L-154,40 Z", esc(c, .15), "", 6) + forma("M-100,10 C-90,-50 -20,-66 20,-62 C40,-104 112,-96 110,-34 C108,36 20,66 -40,52 C-76,46 -98,34 -100,10 Z", c, '<path d="M-90,30 Q10,0 110,10 V80 H-100 Z" fill="#fff3d8"/>', 7)
    bo = 16 * canta
    o += forma(f"M104,-50 L156,{-44-bo} L106,-30 Z", "#ffb43a", "", 5) + forma(f"M104,-34 L146,{-26+bo} L100,-20 Z", "#f09020", "", 5) + E_(66, -50, 14, 14, "#fff", 4) + E_(70, -50, 7, 8, OL, 0) + E_(44, -26, 11, 7, "#ff8a8a", 0)
    o += G_(forma("M0,0 C-30,-40 -96,-44 -120,-10 C-90,26 -30,30 0,0 Z", esc(c, .2), "", 6), 16, -10, 1, 60 * b - (0 if voa else 8))
    if not voa: o += P_("M-10,52 v24 M20,50 v26", w=7)
    return G_(o, x, y, s, 0, flip)


def nota(x, y, s=1., c="#ffd34a", o=1.): return f'<g opacity="{o:.2f}">' + G_(P_("M14,0 V-70 L54,-82 V-14", w=12) + P_("M14,0 V-70 L54,-82 V-14", w=5, c=c) + E_(0, 2, 17, 13, c, 5) + E_(40, -12, 17, 13, c, 5), x, y, s) + "</g>"


def passaro_desce(t, fim=2.6):
    o = _gr("#48aef2", "#dff5ff", -2200, 900) + nuvem(250, -1350, 1.5) + nuvem(860, -1080, 1.2)
    c = "#ffb08a"
    o += R_(-200, -760, 1500, 2100, c, 0, 8) + R_(-240, -820, 1580, 70, "#b8503a", 6, 8)
    gs = (("dra_ana", "encantado"), ("chef2", "smile"), ("lia", "happy"), ("seu_tonho", "aliviado"), ("yumi", "rindo"), ("beto", "encantado"))
    for j in range(3):
        for i in range(2):
            x, y = 110 + i * 500, -640 + j * 620; cor = ("#fff1c8", "#d8f0e0", "#f0dcf8", "#dcecff", "#ffe0d8", "#fff1c8")[j * 2 + i]; k, e = gs[j * 2 + i]
            vis = t > .35 + j * .42
            o += R_(x, y, 360, 420, cor, 6, 9) + R_(x + 20, y + 30, 90, 70, "#9cd0f0", 4, 5) + R_(x + 260, y + 20, 70, 130, CASAS[(j + i) % 6], 4, 5)
            o += f'<svg x="{x}" y="{y}" width="360" height="420" viewBox="0 0 360 420">' + gente(k, e if vis else "neutral", 180, 590, 1.0, t, j + i, look=(0, 0), R=(12 + 118 * su((t - .35 - j * .42) / .25), 30 * su((t - .35 - j * .42) / .25))) + "</svg>"
            o += R_(x - 20, y + 400, 400, 46, "#a8663a", 8, 7) + "".join(E_(x + 10 + q * 56, y + 394, 26, 22, ("#e5484d", "#ffd34a", "#ff9ac0")[(q + j) % 3], 5) for q in range(7))
    o += R_(-200, 1300, 1500, 60, "#e6dccb", 0, 7) + R_(-200, 1360, 1500, 900, "#77738a", 0, 7) + "".join(R_(x, 1640, 170, 30, "#ffe07a", 4, 0) for x in range(-120, 1300, 300))
    # semáforo sem uso, com ninho
    o += R_(742, 820, 26, 560, "#454a63", 6, 7) + R_(690, 560, 130, 300, "#2f3348", 20, 8) + "".join(E_(755, 620 + q * 88, 34, 34, ("#6a3038", "#6a5a2a", "#2a5a40")[q], 6) for q in range(3))
    o += forma("M670,560 C676,600 834,600 840,560 C800,540 710,540 670,560 Z", "#a8763f", "".join(P_(f"M{680+q*22},{552+(q%3)*8} l40,18", w=5, c="#7a5226") for q in range(7)), 7) + "".join(E_(x, 548, 20, 16, "#fff3d8", 5) for x in (730, 782))
    px, py = entre(t, [(0, 430, -1180), (.25, 470, -1160), (1.45, 560, 300), (1.75, 690, 478)])
    pousou = t > 1.75
    o += passaro(px, py, .95, t, 0 if pousou or t < .2 else 1, max(0, math.sin(t * 15)) if pousou else 0)
    o += anda(t, "nico", entre(t, [(1.0, 60), (1.9, 330)])[0], 1560, 1.25, "smile") if t < 1.9 else gente("nico", "encantado", 330, 1560, 1.25, t, 0, L=(12, -4), R=(12 + 60 * su((t - 1.95) / .25), 40), look=(7, -7))
    for q in range(5):
        k = (t - 1.85 - q * .17) / .9
        if 0 < k < 1: o += nota(820 + 46 * math.sin(k * 6 + q) + q * 26, 430 - 330 * k, .9, ("#ffd34a", "#ff7ab0", "#7ad0ff")[q % 3], 1 - k ** 3)
    return lente(t, [(0, 1.25, 540, -1050), (.25, 1.15, 540, -1020), (1.5, 1.0, 540, 760), (1.85, 1.0, 540, 980), (fim, 1.14, 560, 900)], o)


# ------------------------------------------------------------------ 6: faixa vira horta
def braco(x, y, c="#3f8f6a", pele="#d9a27c", ang=0, seg=0):
    """braço que entra por baixo à direita; (x, y) = ponta da mão"""
    o = P_("M40,70 L420,980", w=150) + P_("M40,70 L420,980", w=132, c=c) + P_("M86,90 L440,960", w=18, c=cla(c, .2)) + P_("M6,10 L60,128", w=92) + P_("M6,10 L60,128", w=76, c=pele)
    o += E_(0, 0, 66, 60, pele, 8) + P_("M-54,-10 q-30,-34 -4,-52", w=44) + P_("M-54,-10 q-30,-34 -4,-52", w=29, c=pele) + "".join(P_(f"M{-20+q*26},-46 q{-6+q*4},-34 {2+q*4},-40", w=42) + P_(f"M{-20+q*26},-46 q{-6+q*4},-34 {2+q*4},-40", w=27, c=pele) for q in range(3))
    return G_(o, x, y, 1, ang)


def pe_horta(x, y, k, tipo):
    """planta que nasce: k 0..1"""
    if k <= 0: return ""
    e = su(min(1, k * 1.2)) * (1 + .18 * math.sin(min(1, k) * math.pi * 2) * (1 - min(1, k)))
    o = P_("M0,0 C-6,-50 6,-90 0,-150", w=18) + P_("M0,0 C-6,-50 6,-90 0,-150", w=9, c="#4aa83a")
    for a, h in ((-1, -50), (1, -70), (-1, -104), (1, -124)): o += forma(f"M0,{h} C{a*30},{h-50} {a*90},{h-40} {a*96},{h-6} C{a*70},{h+22} {a*24},{h+18} 0,{h} Z", "#5cc24a", f'<path d="M0,{h} Q{a*50},{h-20} {a*90},{h-8}" stroke="#3f9438" stroke-width="5" fill="none"/>', 6)
    if tipo == 0: o += "".join(E_(a, b, 27, 26, "#e5383b", 6) + E_(a - 8, b - 9, 7, 5, "#fff", 0) for a, b in ((-46, -66), (44, -92), (-20, -140), (34, -30)))
    elif tipo == 1: o += "".join(f'<ellipse cx="0" cy="-196" rx="20" ry="46" fill="#ffc83a" stroke="{OL}" stroke-width="5" transform="rotate({q*36} 0 -160)"/>' for q in range(10)) + E_(0, -160, 32, 32, "#7a4a22", 6)
    else: o += forma("M-70,-30 C-80,-110 80,-110 70,-30 C50,10 -50,10 -70,-30 Z", "#8ad86a", '<path d="M-40,-20 Q0,-90 40,-20 M0,-6 V-80" stroke="#5aaa44" stroke-width="7" fill="none"/>', 7)
    return G_(E_(0, 6, 92, 26, "#7a4a28", 6) + G_(o, 0, 0, e), x, y, 1.15)


def faixa_horta(t, fim=2.2):
    o = f'<rect x="-100" y="-100" width="1300" height="2200" fill="#77738a"/>' + "".join(f'<circle cx="{(k*197)%1100}" cy="{(k*311)%1950}" r="{4+k%4}" fill="#8b8798"/>' for k in range(90))
    o += R_(-100, -100, 210, 2200, "#d9d2c4", 0, 8) + "".join(P_(f"M-100,{y} H108", w=5, c="#b8ae9c") for y in range(0, 2000, 190)) + P_("M110,-100 V2100", w=26, c="#b0a692") + P_("M700,300 l60,70 l-20,60 l70,80", w=6, c="#5e5a70") + R_(820, 180, 150, 150, "#5e5a70", 75, 8) + "".join(P_(f"M{846+q*32},210 v90", w=8, c="#454156") for q in range(4))
    cx = 480; ys = (330, 780, 1230); d = .46
    for i, y in enumerate(ys):
        t0 = .18 + i * d
        o += R_(cx - 48, y - 160, 96, 300, "#65607a", 6, 0)                                  # marca que fica
        k = (t - t0) / .26
        if k <= 0: o += R_(cx - 48, y - 160, 96, 300, "#ffe07a", 8, 7) + R_(cx - 36, y - 150, 14, 280, "#fff3b8", 6, 0)
        elif k < 1: o += f'<g transform="translate({cx+620*su(k):.0f},{y+420*su(k)-160*math.sin(math.pi*k):.0f}) rotate({70*k:.0f}) scale({1-.25*k:.2f})">' + R_(-48, -160, 96, 300, "#ffe07a", 8, 7) + "</g>"
        o += pe_horta(cx, y + 110, (t - t0 - .2) / .36, (0, 1, 2)[i])
        for q in range(8):                                                                   # terra que pula
            k2 = (t - t0 - .2) / .4
            if 0 < k2 < 1: a = q * .8; o += f'<circle cx="{cx+150*k2*math.cos(a):.0f}" cy="{y+100+60*math.sin(a)*k2-170*k2*(1-k2)*2:.0f}" r="{12*(1-k2):.1f}" fill="#7a4a28" stroke="{OL}" stroke-width="3"/>'
    o += R_(770, 1450, 470, 420, "#c98d54", 10, 10) + R_(790, 1420, 420, 60, "#8a5a36", 6, 8) + "".join(f'<g transform="translate({850+i*76},{1440}) rotate({-18+i*16})">' + R_(-36, -150, 72, 190, "#ffe07a", 6, 7) + "</g>" for i in range(3) if t > .44 + i * d) + R_(770, 1480, 470, 390, "#c98d54", 10, 10) + P_("M770,1660 H1240", w=7, c="#945f30")
    hx, hy = entre(t, [(0, 800, 1000)] + [q for i, y in enumerate(ys) for q in ((.16 + i * d, cx + 70, y + 20), (.36 + i * d, 900, 1380))] + [(1.75, 1250, 1750)])
    o += braco(hx, hy)
    return lente(t, [(0, 1.12, 520, 880), (1.5, 1.0, 540, 960), (fim, 1.14, 480, 860)], o)


# ------------------------------------------------------------------ 7: carteiro
def carteiro(t, fim=2.6):
    v = 620; o = _gr("#55b6f4", "#e6f7ff", -100, 1200) + solz(840, 330, 84)
    p1 = _predios(8, 1180, 380, 640, [cla(c, .3) for c in CASAS], 0, 1700); p2 = _predios(13, 1290, 260, 520, CASAS, 0, 1900)
    for per, vel, p in ((1740, .3, p1), (1950, .62, p2)):
        d = (v * vel * t) % per; o += f'<g transform="translate({-d-100:.0f},0)">{p}</g><g transform="translate({per-d-100:.0f},0)">{p}</g>'
    o += R_(-100, 1290, 1300, 150, "#e9dcc4", 0, 7) + R_(-100, 1440, 1300, 620, "#8a86a0", 0, 7)
    d = (v * t) % 330; o += "".join(P_(f"M{x-d:.0f},1294 l-30,142", w=5, c="#c8b898") for x in range(0, 1700, 165)) + "".join(G_(moita(0, 0, .7), x - (v * t) % 660, 1290) for x in range(100, 2100, 660)) + "".join(R_(x - d, 1700, 170, 28, "#a39fb8", 4, 0) for x in range(0, 1700, 330))
    for i, (k, x0, e) in enumerate((("dona_cida", 1000, "surprised"), ("jorge", 1750, "gritando"))):   # quem ele ultrapassa
        x = x0 - v * .78 * t; passou = x < 560
        o += anda(t, k, x, 1440, 1.1, e if passou else "smile", 6, i, amp=15)
    x = 520 + 26 * math.sin(t * 2.2); a, c = math.sin(t * 19), math.cos(t * 19); s = 1.5
    for q in range(4): o += P_(f"M{x-250-q*46},{1000+q*130} h{-90-40*((q+int(t*12))%3)}", w=10, c="#ffffff")
    for q in range(6):
        k = (t * 2.3 + q / 6) % 1; o += f'<circle cx="{x-60-240*k:.0f}" cy="{1570-70*k:.0f}" r="{10+26*k:.0f}" fill="#fff" opacity="{.7*(1-k):.2f}"/>'
    for q in range(4):
        k = (t * 1.1 + q / 4) % 1; o += G_(R_(-34, -24, 68, 48, "#fffaf0", 4, 5) + P_("M-34,-24 L0,6 L34,-24", w=5), x - 150 - 520 * k, 1180 - 280 * k + 60 * math.sin(k * 9), .9, 300 * k)
    o += character("theo", "determined" if t < 1.3 else "convencido", x - 150 * s, 1590 - (445 + 26 * abs(c)) * s, s, pose=_pose(L=(20 + 62 * a, 70), R=(20 - 62 * a, 70), legs=(48 * a - 6, -48 * a - 6), knees=(max(0, 74 * c), max(0, -74 * c)), tilt=9))
    o += G_(P_("M-60,-130 L70,60", w=26) + P_("M-60,-130 L70,60", w=15, c="#a8663a") + forma("M10,40 H170 V150 Q90,176 10,150 Z", "#f2b03a", '<path d="M0,40 H180 L90,110 Z" fill="#d8902a"/>', 7) + E_(90, 104, 12, 12, "#fff3d8", 5), x - 40, 1250 - 26 * abs(c) * 1.3, 1, 8 * a)
    return lente(t, [(0, 1.0, 540, 960), (.9, 1.05, 540, 1000), (1.35, 1.55, 540, 1330), (fim, 1.5, 560, 1300)], o)


# ------------------------------------------------------------------ 8: mapa com trilhas
def mapa_trilhas(t, fim=5.):
    """Nico sai de casa e chega ao trabalho; o caminho vai sendo riscado no chão"""
    pts = [(342, 1242), (342, 862), (702, 862), (702, 482), (342, 482), (342, 102), (702, 102)]
    seg = [math.dist(a, b) for a, b in zip(pts, pts[1:])]; tot = sum(seg)
    anda_ = su((t - .25) / (fim - 1.1)) * tot
    d = anda_; ang = -90
    for a, b, l in zip(pts, pts[1:], seg):
        if d <= l or (a, b) == (pts[-2], pts[-1]):
            k = min(1, d / l); x, y = a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k; ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])); break
        d -= l
    dd = "M" + " L".join(f"{a},{b}" for a, b in pts)
    o = _cidade() + f'<path d="{dd}" stroke="{OL}" stroke-width="30" fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="{anda_:.0f} 9999"/><path d="{dd}" stroke="#ffd34a" stroke-width="18" fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="{anda_:.0f} 9999"/>'
    o += _formigas(t, 90, 4)
    o += G_(R_(-60, -50, 120, 86, "#8a5ad8", 10, 7) + forma("M-76,-46 L0,-104 L76,-46 Z", "#e5484d", "", 7) + R_(-16, -14, 32, 50, "#ffe9a0", 4, 5), 342, 1380, 1.1)
    ch = su((t - fim + 1.) / .3)
    o += G_(R_(-90, -70, 180, 116, "#3a8ad8", 10, 7) + R_(-100, -104, 200, 50, "#2b2833", 8, 6) + '<text x="0" y="-68" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="32" fill="#ffe9a0">TRABALHO</text>' + R_(-20, -22, 40, 68, "#ffe9a0", 4, 5), 800, 0, 1.15 + .2 * math.sin(math.pi * ch))
    o += gente("nico", "smile" if ch < .5 else "happy", x, y + 40, .42, t, 0, R=(12 + 118 * ch, 30 * ch), L=(12 + 118 * ch, 30 * ch)) if ch > 0 else anda(t, "nico", x, y + 40, .42, "smile" if t < 2.4 else "rindo", 13, amp=30)
    z = [(0, 2.3, 342, 1180), (.3, 2.0, 350, 1100), (1.3, 1.45, 500, 800), (fim - 1.2, 1.2, 540, 480), (fim - .5, 1.5, 640, 180), (fim, 1.6, 680, 120)]
    return lente(t, z, o)


# ------------------------------------------------------------------ 9: banco e tênis
def banco_tenis(t, fim=2.6):
    o = _gr("#6ac0f4", "#eafaff", -100, 1100) + nuvem(260, 360, 1.3) + nuvem(840, 260, 1) + _predios(21, 1130, 300, 520, [cla(c, .25) for c in CASAS])
    o += forma("M-200,1120 C200,1080 800,1140 1300,1100 V2100 H-200 Z", "#7ccc58", '<path d="M-200,1420 C300,1370 900,1470 1300,1400 V2100 H-200 Z" fill="#5fae42"/>') + arvore(170, 1200, 1.7) + arvore(960, 1180, 1.4, "#ff9ac0") + G_(banco(0, 0), 540, 1440, 2.5)
    tn = ""
    for i, (x, c) in enumerate(((170, "#e5484d"), (420, "#3a8ad8"), (670, "#ffb43a"), (920, "#8a5ad8"))):   # os 4 tênis gastos do ano
        k = (t - .25 - i * .27) / .3
        if k > 0: k = min(1, k); tn += tenis(x, 1610 - 560 * (1 - k) ** 2 * 1.0, 1.1, c, 1, 50 * (1 - k) + (6 if i % 2 else -5)) + ("".join(f'<circle cx="{x+q*40}" cy="{1650}" r="{16*(1-min(1,(t-.55-i*.27)/.3)):.0f}" fill="#fff" opacity=".8"/>' for q in (-2, 2)) if t > .55 + i * .27 else "")
    ri = t > 1.5
    n = gente("nico", "orgulhoso" if t < .5 else ("envergonhado" if not ri else "rindo"), 380, 1560, 1.3, t, 0, L=(12 + 100 * su((t - 1.5) / .25), 40), R=(12, -4), look=(3, 6 * (t > .3)))
    v = gente("vo_nena", "smile" if t < .4 else ("surprised" if t < 1.45 else "gargalhada"), 720, 1560, 1.25, t, 2, flip=True, L=(12 + 90 * su((t - .45) / .2), 20), R=(12 + 90 * su((t - .45) / .2), 20), look=(0, 6 * (t > .3)))
    return lente(t, [(0, 1.5, 420, 1250), (.45, 1.0, 540, 1160), (1.5, 1.0, 540, 1160), (fim, 1.15, 540, 1210)], o + n + v + tn)


# ------------------------------------------------------------------ 10: vitrine
def vitrine(t, fim=2.4):
    o = _gr("#f2789a", "#c8487a", -100, 1500) + R_(-60, 60, 1200, 190, "#2b2833", 10, 9) + '<text x="540" y="192" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="110" fill="#ffe9a0">TÊNIS</text>'
    o += R_(90, 320, 900, 900, "#fff3d8", 8, 14) + R_(114, 344, 852, 852, "#3a2a5a", 4, 6) + "".join(f'<path d="M540,300 L{540+a},1200 h150 Z" fill="#fff6c8" opacity="{.10+.05*math.sin(t*3+a):.2f}"/>' for a in (-420, -180, 60, 260))
    b = 10 * math.sin(t * 2.4)
    o += E_(540, 1010, 250, 46, "#8a1f3a", 8) + R_(330, 960, 420, 60, "#b8304a", 26, 8) + P_("M350,966 H730", w=10, c="#e05a74") + tenis(540, 890 + b, 1.9, "#ffc83a", 0, -6)
    for q in range(6):
        k = (t * .8 + q / 6) % 1; z = math.sin(math.pi * k); a = q * 1.05 + .3
        o += G_(forma("M0,-34 L8,-8 L34,0 L8,8 L0,34 L-8,8 L-34,0 L-8,-8 Z", "#fff6c8", "", 4), 540 + 290 * math.cos(a), 800 + 210 * math.sin(a), z)
    o += G_(R_(-165, -48, 330, 96, "#fffaf0", 10, 7) + '<text x="0" y="22" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="58" fill="#c8303a">R$ 9.000</text>', 700, 620, su((t - .25) / .2) * (1 + .1 * math.sin(t * 5)), -8)
    o += R_(-100, 1290, 1300, 30, "#8a2f5a", 0, 6) + R_(-100, 1320, 1300, 800, "#e0c4a4", 0, 7)
    kq = su((t - 1.05) / .3)                                                       # cesta de celular em promoção
    cx = 850; o += G_("".join(G_(R_(-34, -66, 68, 132, "#2a2a34", 12, 6) + R_(-25, -52, 50, 98, ("#8ad0ee", "#a98af0", "#78d0b4")[q % 3], 5, 3), -110 + q * 44, -130 - (q % 2) * 30, 1, -24 + q * 10) for q in range(6)) + forma("M-170,-110 H170 L140,70 H-140 Z", "#d8a05a", "".join(P_(f"M{-170+q*40},-110 l30,180", w=6, c="#a8703a") for q in range(9)) + P_("M-180,-50 H180 M-180,10 H180", w=6, c="#a8703a"), 8) + R_(-96, -50, 192, 76, "#ffd34a", 8, 6) + '<text x="0" y="4" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="44" fill="#2b2833">R$ 5</text>', cx, 1560, .2 + 1.0 * kq) if kq > 0 else ""
    e = "encantado" if t < 1.15 else ("surprised" if t < 1.6 else "suplicante")
    o += gente("nico", e, 380, 1590, 1.35, t, 0, R=(12 + (80 if t < 1.15 else 118) * su((t - (.1 if t < 1.15 else 1.1)) / .25), 20 if t < 1.15 else 60), L=(12 + 118 * su((t - 1.5) / .25), 60 * su((t - 1.5) / .25)), look=(3, -6) if t < 1.15 else (7, 5))
    return lente(t, [(0, 1.9, 540, 800), (.55, 1.0, 540, 960), (1.0, 1.0, 540, 960), (1.4, 1.35, 680, 1320), (1.9, 1.35, 680, 1320), (fim, 1.15, 560, 1150)], o)
