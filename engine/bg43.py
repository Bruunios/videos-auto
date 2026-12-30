"""Cenários e objetos novos (30/12, tarde) — desenhos ORIGINAIS, em camadas (Cen).
Filme em Minutos (filme das emoções dentro da cabeça — versão NOSSA, formato "descubra qual é"): sala de controle da mente
(painel, telão, alarme, furacão), fundo da mente (prateleiras de lembranças), rinque de hóquei, telão dos desastres.
Objetos: emoção (bolinha viva NOSSA: forma, cor e cara por emoção), furacão laranja, taco e disco de hóquei, lembrança.
ImaginaSó (Mega da Virada): lotérica, palco do sorteio com globo, sala do bilhão (pilhas de dinheiro). Objetos: globo
giratório com bolinhas, bolinha numerada, volante com 6 marcados, chuva de notas, ampulheta de 90 dias.
Studio Anime Flash (prédio dos 300 atacantes — versão NOSSA): prédio isolado no meio do nada, corredor numerado, campo de
futebol (dia/noite, com placar), vestiário. Objetos: bola (gira), gol com rede, olho que enxerga o campo, painel de ranking."""
import math, random
import bg42 as _b42
globals().update({k: v for k, v in vars(_b42).items() if not k.startswith('__')})
from bichos import OL, P_, E_, G_, forma, esc, cla

W, H = 1080, 1920
_T = lambda x, y, t, fs=40, c="#2b2833", a="middle", w=800: f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Poppins" font-weight="{w}" font-size="{fs}" fill="{c}">{t}</text>'


# ============================== FILMES: emoções ==============================
EMO = {  # cor e forma de cada emoção NOSSA (bolinhas, nada do design oficial)
    "alegria": ("#ffd23a", "estrela"), "tristeza": ("#5a8ae8", "gota"), "raiva": ("#e5383b", "quadrado"),
    "medo": ("#b07aff", "fino"), "nojo": ("#7ad05a", "gota"), "ansiedade": ("#ff8a1e", "raio"),
    "vergonha": ("#ff7ab0", "bola"), "inveja": ("#2ad0b0", "bola"), "tedio": ("#6a5a9a", "fino"),
}


def _corpo(forma_, c):
    if forma_ == "estrela":
        pts = []
        for k in range(10):
            r = 170 if k % 2 == 0 else 120
            a = -math.pi / 2 + k * math.pi / 5
            pts.append(f"{r*math.cos(a):.0f},{r*math.sin(a)-150:.0f}")
        return forma("M" + " L".join(pts) + " Z", c, f'<path d="M-160,-110 Q0,-20 160,-110 V0 H-160 Z" fill="{esc(c,.18)}"/>', 8)
    if forma_ == "gota":
        return forma("M0,-330 C60,-240 150,-170 150,-90 C150,-10 80,10 0,10 C-80,10 -150,-10 -150,-90 C-150,-170 -60,-240 0,-330 Z", c, f'<path d="M-150,-80 Q0,-20 150,-80 V20 H-150 Z" fill="{esc(c,.18)}"/>', 8)
    if forma_ == "quadrado":
        return R_(-140, -280, 280, 290, c, 50, 8) + f'<rect x="-140" y="-80" width="280" height="90" rx="40" fill="{esc(c,.18)}"/>'
    if forma_ == "fino":
        return forma("M-90,0 C-110,-120 -100,-260 -40,-310 C-10,-334 10,-334 40,-310 C100,-260 110,-120 90,0 Z", c, f'<path d="M-100,-60 Q0,-10 100,-60 V10 H-100 Z" fill="{esc(c,.18)}"/>', 8)
    if forma_ == "raio":  # bolinha espetada e arrepiada (agitada)
        pts = []
        for k in range(22):
            r = 175 if k % 2 == 0 else 135
            a = k * math.pi / 11
            pts.append(f"{r*math.cos(a):.0f},{r*math.sin(a)*.95-150:.0f}")
        return forma("M" + " L".join(pts) + " Z", c, f'<path d="M-160,-100 Q0,-10 160,-100 V20 H-160 Z" fill="{esc(c,.2)}"/>', 8)
    return E_(0, -150, 150, 150, c, 8) + f'<path d="M-150,-130 Q0,-40 150,-130 A150,150 0 0 1 -150,-130 Z" fill="{esc(c,.18)}"/>'


def emocao(x, y, s=1.0, nome="alegria", expr=None, t=0.0, agita=None, braco=True):
    """emoção NOSSA: bolinha viva (pés em y). expr: feliz, triste, bravo, medo, agitado, vergonha, inveja, tedio, calma."""
    c, f_ = EMO[nome]
    expr = expr or {"alegria": "feliz", "tristeza": "triste", "raiva": "bravo", "medo": "medo", "nojo": "inveja",
                    "ansiedade": "agitado", "vergonha": "vergonha", "inveja": "inveja", "tedio": "tedio"}[nome]
    ag = (nome == "ansiedade") if agita is None else agita
    jit = (6 * math.sin(t * 47), 5 * math.cos(t * 39)) if ag else (0, 0)
    pulo = -abs(math.sin(t * (7 if ag else 3.4))) * (26 if ag else 12)
    sq = 1 + .04 * math.sin(t * (14 if ag else 5))
    o = E_(0, 8, 130, 22, "#000", 0, e='opacity=".22"')
    b = _corpo(f_, c)
    b += f'<ellipse cx="-60" cy="-230" rx="28" ry="16" fill="#fff" opacity=".55" transform="rotate(-30 -60 -230)"/>'
    ey = -170
    pisc = (t * 1.3) % 3 < .12
    if expr in ("feliz", "calma"):
        b += P_(f"M-70,{ey} Q-48,{ey-26} -26,{ey}", w=10) + P_(f"M26,{ey} Q48,{ey-26} 70,{ey}", w=10)
        b += forma(f"M-50,{ey+40} Q0,{ey+100} 50,{ey+40} Z", "#7a2a2a", f'<ellipse cx="0" cy="{ey+70}" rx="22" ry="10" fill="#ff8a8a"/>', 6) if expr == "feliz" else P_(f"M-34,{ey+50} Q0,{ey+70} 34,{ey+50}", w=8)
    elif expr == "agitado":
        for dx in (-50, 50):
            b += E_(dx, ey - 6, 34, 40, "#fff", 6) + E_(dx + 6 * math.sin(t * 9), ey - 2, 13, 15, OL, 0)
        b += P_(f"M-90,{ey-70} L-30,{ey-56} M90,{ey-70} L30,{ey-56}", w=8)
        b += R_(-56, ey + 44, 112, 46, "#fff", 18, 6) + P_(f"M-56,{ey+67} H56 M-28,{ey+44} V{ey+90} M0,{ey+44} V{ey+90} M28,{ey+44} V{ey+90}", w=4)
        b += P_(f"M-160,{ey-90} q-20,-30 0,-60 M160,{ey-90} q20,-30 0,-60", w=7, c="#fff")
    else:
        lid = {"triste": f"M-80,{ey-40} L-30,{ey-54} M80,{ey-40} L30,{ey-54}", "bravo": f"M-84,{ey-56} L-24,{ey-30} M84,{ey-56} L24,{ey-30}",
               "medo": f"M-80,{ey-60} Q-50,{ey-76} -24,{ey-58} M80,{ey-60} Q50,{ey-76} 24,{ey-58}", "inveja": f"M-80,{ey-20} H-22 M80,{ey-20} H22",
               "tedio": f"M-80,{ey-12} H-22 M80,{ey-12} H22", "vergonha": f"M-76,{ey-46} Q-50,{ey-60} -28,{ey-46} M76,{ey-46} Q50,{ey-60} 28,{ey-46}"}.get(expr, "")
        for dx in (-50, 50):
            if pisc:
                b += P_(f"M{dx-22},{ey} H{dx+22}", w=8)
            else:
                ry = 12 if expr in ("inveja", "tedio") else 22
                b += E_(dx, ey, 18, ry, "#fff", 5) + E_(dx + (8 if expr == "inveja" else 0), ey + 2, 8, min(10, ry - 2), OL, 0)
        b += P_(lid, w=8)
        boca = {"triste": f"M-34,{ey+66} Q0,{ey+40} 34,{ey+66}", "bravo": f"M-40,{ey+60} H40", "medo": f"M-30,{ey+56} q15,-14 30,0 q15,14 30,0",
                "inveja": f"M-30,{ey+56} Q10,{ey+70} 34,{ey+48}", "tedio": f"M-30,{ey+58} H30", "vergonha": f"M-24,{ey+56} Q0,{ey+66} 24,{ey+56}"}.get(expr, f"M-30,{ey+56} H30")
        b += P_(boca, w=8)
        if expr == "vergonha" or expr == "feliz":
            b += f'<ellipse cx="-88" cy="{ey+30}" rx="24" ry="13" fill="#ff5a8a" opacity=".55"/><ellipse cx="88" cy="{ey+30}" rx="24" ry="13" fill="#ff5a8a" opacity=".55"/>'
        if expr == "triste":
            b += E_(-50, ey + 34 + (t * 120) % 60, 8, 12, "#9ad0ff", 3)
    if braco:
        a1 = 30 * math.sin(t * (16 if ag else 5))
        b += G_(P_("M0,0 C-40,-10 -70,10 -96,-10", w=14, c=OL) + P_("M0,0 C-40,-10 -70,10 -96,-10", w=8, c=c), -130, -110, 1, a1)
        b += G_(P_("M0,0 C40,-10 70,10 96,-10", w=14, c=OL) + P_("M0,0 C40,-10 70,10 96,-10", w=8, c=c), 130, -110, 1, -a1)
    b += P_("M-50,0 v24 h-26 M50,0 v24 h26", w=12, c=OL)
    o += G_(b, jit[0], pulo + jit[1], 1)
    return G_(G_(o, 0, 0, 1) if sq == 1 else f'<g transform="scale({2-sq:.3f},{sq:.3f})">{o}</g>', x, y, s)


def _painel(x, y, w, t=0.0, alarme=False, quebrado=False):
    o = forma(f"M{x-w/2},{y} L{x-w/2+60},{y-120} H{x+w/2-60} L{x+w/2},{y} V{y+150} H{x-w/2} Z", "#e8e0f4", f'<path d="M{x-w/2},{y} H{x+w/2} V{y+150} H{x-w/2} Z" fill="#c8bce0"/>', 8)
    cores = ["#ffd23a", "#5a8ae8", "#e5383b", "#b07aff", "#7ad05a", "#ff8a1e"]
    for k in range(9):
        bx = x - w / 2 + 110 + k * (w - 220) / 8
        on = (int(t * 6) + k) % 3 == 0 or alarme
        cc = "#ff3a3a" if alarme and (int(t * 8) + k) % 2 else cores[k % 6]
        o += E_(bx, y - 60, 22, 14, cc if on else esc(cc, .35), 5)
    o += R_(x - 50, y - 110, 100, 40, "#ff8a1e" if quebrado else "#2b2833", 10, 5)
    o += P_(f"M{x-20},{y-100} L{x+30},{y-150}", w=12) + E_(x + 34, y - 156, 20, 20, "#e5383b", 6)
    return o


def sala_controle(alarme=False, giro=None, t="day"):
    """sala de controle da mente (versão nossa): parede arredondada, telão com a vista dos olhos, painel colorido."""
    a = _gr("#3a2a6a", "#6a4aa8", -100, 2020, "#5a3a8a")
    luz = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".05"/>' for x, y, r in ((200, 300, 260), (900, 500, 320)))
    tela = R_(110, 360, 860, 520, "#1e1830", 40, 9) + R_(140, 390, 800, 460, "#8ad0ff" if t == "day" else "#2a3a6a", 24, 5)
    tela += forma("M140,720 C300,640 500,700 700,650 C820,620 900,650 940,640 V850 H140 Z", "#7ac06a" if t == "day" else "#2a4a3a", "", 0)
    tela += solz(780, 500, 50) if t == "day" else lua(780, 480, 40)
    if alarme:
        tela += R_(140, 390, 800, 460, "#ff3a3a", 24, 0, .35)
    pil = "".join(R_(x, 300, 46, 1300, "#4a3a7a", 20, 6) for x in (30, 1004))
    prat = "".join(E_(160 + k * 110, 1010, 34, 34, c, 5) for k, c in enumerate(["#ffd23a", "#5a8ae8", "#ffd23a", "#e5383b", "#7ad05a", "#ffd23a", "#b07aff", "#ffd23a"]))
    prat = R_(100, 1040, 880, 26, "#8a7ab8", 8, 5) + prat
    ch = R_(-320, 1500, 1720, 500, "#2a1e4a", 0, 0) + "".join(E_(x, 1560, 120, 20, "#fff", 0, e='opacity=".06"') for x in (200, 540, 880))
    pain = _painel(540, 1320, 900, 0, alarme)
    al = ""
    if alarme:
        al = '<circle cx="540" cy="220" r="70" fill="#ff3a3a" stroke="#1e1830" stroke-width="8"/><circle cx="540" cy="220" r="160" fill="#ff3a3a" opacity=".2"/>'
    return Cen([(a + luz, .05, None), (pil + tela + al, .3, None), (prat, .6, None), (pain + ch, 1, None)], "")


def fundo_mente():
    """o fundo da mente (nosso): escuro, prateleiras infinitas de bolinhas de lembrança, neblina."""
    a = _gr("#14102a", "#3a2a5a", -100, 2020)
    r = random.Random(4)
    pr1 = ""
    for row in range(6):
        y = 380 + row * 170
        pr1 += R_(-200, y, 1500, 18, "#4a3a6a", 6, 0)
        for k in range(14):
            pr1 += E_(-160 + k * 100 + (row % 2) * 50, y - 32, 28, 28, r.choice(["#ffd23a", "#5a8ae8", "#e5383b", "#b07aff", "#7ad05a"]), 0, e='opacity=".55"')
    nev = "".join(E_(x, 1380, 380, 80, "#b8a8e8", 0, e='opacity=".12"') for x in (100, 600, 1000))
    ch = forma("M-320,1450 C200,1380 700,1420 1400,1400 V2000 H-320 Z", "#2a2048", "", 0)
    return Cen([(a + estrelas(40, 8, 1300), .05, None), (pr1, .35, None), (nev, .7, "nuvem"), (ch, 1, None)], "")


def rinque(t="day", torcida=True):
    """rinque de hóquei (nosso): gelo azulado, linhas, placas laterais e arquibancada."""
    a = _gr("#2a3a5a", "#4a6a9a", -100, 900)
    hol = "".join(f'<path d="M{x},0 L{x-200},900 L{x+200},900 Z" fill="#fff6c8" opacity=".08"/>' for x in (200, 540, 880))
    r = random.Random(9)
    arq = R_(-320, 560, 1720, 360, "#3a3a5a", 0, 0)
    if torcida:
        arq += "".join(E_(r.uniform(-200, 1280), r.uniform(600, 880), 18, 22, r.choice(["#e5566b", "#f2c94c", "#f8f4ec", "#5ad07a", "#6ad0ff", "#f28a2a"]), 0) for _ in range(200))
    pl = R_(-320, 900, 1720, 140, "#f8f4ec", 0, 7) + R_(-320, 1010, 1720, 30, "#e5383b", 0, 0)
    pl += "".join(R_(x, 930, 120, 50, c, 8, 4) for x, c in ((60, "#6ad0ff"), (420, "#f2c94c"), (780, "#5ad07a")))
    gelo = R_(-320, 1040, 1720, 1000, "#e6f4ff", 0, 0) + R_(-320, 1200, 1720, 26, "#3a8ad8", 0, 0) + R_(-320, 1640, 1720, 26, "#3a8ad8", 0, 0)
    gelo += f'<ellipse cx="540" cy="1430" rx="230" ry="80" fill="none" stroke="#e5383b" stroke-width="10"/>' + R_(-320, 1420, 1720, 16, "#e5383b", 0, 0, .7)
    gelo += "".join(P_(f"M{x},{y} l{w},4", w=4, c="#fff") for x, y, w in ((100, 1300, 140), (700, 1520, 180), (300, 1760, 120)))
    return Cen([(a + hol, .05, None), (arq, .3, None), (pl, .7, None), (gelo, 1, None)], "")


def taco(x, y, s=1.0, rot=-20):
    o = R_(-14, -300, 28, 300, "#c8945a", 8, 6) + forma("M-14,0 H120 C140,0 140,40 120,40 H-20 Z", "#2b2833", "", 6) + R_(-14, -300, 28, 60, "#2b2833", 6, 0)
    return G_(o, x, y, s, rot)


def disco(x, y, s=1.0):
    return G_(E_(0, 10, 60, 20, "#141418", 5) + R_(-60, -10, 120, 20, "#141418", 0, 0) + E_(0, -10, 60, 20, "#2b2833", 5), x, y, s)


def tela_desastres(x, y, s=1.0, t=0.0):
    """telão com desastres (nossos): taco quebrado, X vermelho, raio, nota zero, piscando em sequência."""
    o = R_(-380, -260, 760, 520, "#1e1830", 30, 9) + R_(-350, -230, 700, 460, "#2a2a4a", 18, 4)
    k = int(t * 3) % 4
    if k == 0:
        o += G_(P_("M-160,120 L-20,-20", w=34, c="#c8945a") + P_("M20,-60 L160,-180", w=34, c="#c8945a") + P_("M-30,-30 L10,-10 L-10,-50 L30,-60", w=8, c="#ffd23a"), 0, 0)
    elif k == 1:
        o += P_("M-150,-150 L150,150 M150,-150 L-150,150", w=50, c="#e5383b")
    elif k == 2:
        o += forma("M20,-200 L-80,10 H0 L-40,200 L110,-30 H20 Z", "#ffd23a", "", 8)
    else:
        o += _T(0, 90, "0", 280, "#e5383b", w=900)
    o += f'<rect x="-350" y="-230" width="700" height="460" rx="18" fill="#ff8a1e" opacity="{.12+.1*math.sin(t*12):.2f}"/>'
    return G_(o, x, y, s)


def turbilhao(x, y, s=1.0, t=0.0, c="#ff8a1e"):
    """furacão laranja (nosso) girando: espirais e faíscas."""
    o = ""
    for k in range(5):
        r = 80 + k * 55
        a0 = t * (300 - k * 30) + k * 50
        o += G_(f'<path d="M{r},0 A{r},{r*.45} 0 1 1 {-r},0" fill="none" stroke="{c if k%2==0 else "#ffd23a"}" stroke-width="{26-k*3}" stroke-linecap="round" opacity="{.95-k*.12:.2f}"/>', 0, -k * 70, 1, a0 % 360 * 0 + math.sin(t * 6 + k) * 8)
    o += "".join(E_(140 * math.cos(t * 5 + j), -150 + 120 * math.sin(t * 7 + j * 2), 12, 12, "#fff3b8", 0) for j in range(8))
    return G_(o, x, y, s)


def lembranca(x, y, s=1.0, c="#ffd23a", t=0.0):
    o = f'<circle cx="0" cy="0" r="{120+6*math.sin(t*4):.0f}" fill="{c}" opacity=".18"/>' + E_(0, 0, 90, 90, c, 7, e='opacity=".9"') + '<ellipse cx="-30" cy="-36" rx="26" ry="14" fill="#fff" opacity=".7"/>'
    return G_(o, x, y, s)


# ============================== ANIME: o prédio dos 300 ==============================
def predio_isolado(t="night"):
    """prédio azul gigante e isolado no meio do nada (versão nossa), com holofotes."""
    a = _gr("#0e1430", "#3a4a7a", -100, 1400) if t == "night" else _gr("#6ab0e8", "#d8ecf8", -100, 1400)
    sky = lua(860, 260, 50) + estrelas(60, 6, 900) if t == "night" else solz(860, 260, 70) + nuvem(200, 300, 1, "#fff", .9)
    hol = "".join(f'<path d="M540,500 L{x},-100 L{x+120},-100 Z" fill="#bfe2ff" opacity=".12"/>' for x in (100, 700)) if t == "night" else ""
    pr = forma("M330,1300 V420 L540,300 L750,420 V1300 Z", "#2a5ad8", '<path d="M540,300 L750,420 V1300 H540 Z" fill="#1e46b0"/>', 9)
    pr += "".join(R_(370 + c * 80, 470 + r * 90, 50, 50, "#9ad8ff" if (r * 3 + c) % 4 else "#ffe07a", 6, 4) for r in range(9) for c in (0, 1, 3, 4))
    pr += R_(480, 1180, 120, 120, "#141c3a", 14, 7) + forma("M520,330 L540,240 L560,330 Z", "#e5383b", "", 6)
    cerca = "".join(R_(x, 1220, 14, 110, "#5a646e", 3, 3) for x in range(-200, 1300, 70)) + R_(-200, 1236, 1500, 10, "#5a646e", 0, 0)
    ch = R_(-320, 1300, 1720, 800, "#2a4a2a" if t == "night" else "#5aa04a", 0, 0) + capim(1320, "#1e3a1e" if t == "night" else "#3f8f3c", 30, 3)
    return Cen([(a + sky, .05, None), (hol + pr, .35, None), (cerca, .7, None), (ch, 1, None)], "")


def corredor_numerado(n0=1):
    """corredor futurista com portas numeradas (versão nossa)."""
    a = _gr("#1e2a4a", "#3a4a7a", -100, 2020)
    pis = forma("M-320,1500 L380,900 H700 L1400,1500 V2000 H-320 Z", "#2a3a5a", '<path d="M540,900 V2000" stroke="#6ad0ff" stroke-width="8" opacity=".5"/>', 0)
    port = ""
    for k, (x, y, w, h) in enumerate(((40, 520, 220, 900), (820, 520, 220, 900), (290, 760, 120, 420), (670, 760, 120, 420))):
        port += R_(x, y, w, h, "#3a5a9a", 12, 7) + R_(x + w * .15, y + h * .1, w * .7, h * .16, "#141c3a", 8, 4)
        port += _T(x + w / 2, y + h * .23, str(n0 + k * 37), int(w * .3), "#6ad0ff", w=900)
    luz = "".join(R_(x, 380, 120, 20, "#bfe2ff", 10, 0, .8) for x in (180, 480, 780))
    return Cen([(a + luz, .05, None), (port, .5, None), (pis, 1, None)], "")


def campo_futebol(t="day", placar=None):
    """campo de futebol (nosso) com arquibancada, gol ao fundo e placar opcional ("4 x 3")."""
    a = _gr("#6ab0e8", "#d8ecf8", -100, 800) if t == "day" else _gr("#0e1430", "#2a3460", -100, 800)
    r = random.Random(12)
    arq = R_(-320, 420, 1720, 420, "#3a3a5a", 0, 0) + "".join(E_(r.uniform(-200, 1280), r.uniform(460, 820), 16, 20, r.choice(["#e5566b", "#f2c94c", "#f8f4ec", "#3a8ad8", "#6ad0ff"]), 0) for _ in range(220))
    if t == "night":
        arq += "".join(f'<path d="M{x},60 L{x-240},900 L{x+240},900 Z" fill="#fff6c8" opacity=".09"/>' for x in (150, 930))
    plc = ""
    if placar:
        plc = R_(340, 150, 400, 170, "#141418", 16, 8) + _T(540, 280, placar, 110, "#ffe07a", w=900)
    gr = ""
    for k in range(8):
        gr += R_(-320, 840 + k * 150, 1720, 150, "#4aa84a" if k % 2 else "#3f983f", 0, 0)
    gr += P_("M-320,1000 H1400", w=10, c="#f8f4ec") + R_(300, 840, 480, 160, "none", 0, 10).replace(OL, "#f8f4ec")
    gol = R_(380, 700, 320, 150, "none", 4, 12).replace(OL, "#f8f4ec") + "".join(P_(f"M{x},704 V846", w=2, c="#dfe6ee") for x in range(400, 700, 22)) + "".join(P_(f"M384,{y} H696", w=2, c="#dfe6ee") for y in range(720, 846, 22))
    return Cen([(a, .05, None), (arq + plc, .3, None), (gol, .6, None), (gr, 1, None)], "")


def bola(x, y, s=1.0, t=0.0, giro=600):
    rot = t * giro
    o = E_(0, 0, 70, 70, "#f8f4ec", 7)
    o += G_(forma("M0,-26 L25,-8 L16,22 L-16,22 L-25,-8 Z", "#2b2833", "", 0) + "".join(P_(f"M{24*math.cos(a):.0f},{24*math.sin(a):.0f} L{62*math.cos(a):.0f},{62*math.sin(a):.0f}", w=5) for a in [math.pi / 2 * 0 - math.pi / 2 + k * 2 * math.pi / 5 for k in range(5)]), 0, 0, 1, rot)
    o += '<ellipse cx="-24" cy="-30" rx="18" ry="10" fill="#fff" opacity=".7"/>'
    return G_(o, x, y, s)


def gol_rede(x, y, s=1.0, balanco=0.0):
    o = R_(-300, -200, 600, 200, "none", 4, 14).replace(OL, "#f8f4ec") + R_(-300, -200, 600, 200, "none", 4, 4)
    o += "".join(P_(f"M{xx},-196 Q{xx+balanco*20},-100 {xx},0", w=3, c="#dfe6ee") for xx in range(-280, 300, 28))
    o += "".join(P_(f"M-296,{yy} H296", w=3, c="#dfe6ee") for yy in range(-176, 0, 28))
    return G_(o, x, y, s)


def olho_campo(x, y, s=1.0, t=0.0):
    """o olho que enxerga o campo inteiro (nosso): olho grande com grade e setas."""
    o = forma("M-300,0 C-160,-170 160,-170 300,0 C160,170 -160,170 -300,0 Z", "#f8f4ec", "", 9)
    o += E_(0, 0, 120, 120, "#3a8ad8", 7) + E_(0, 0, 54, 54, OL, 0) + '<circle cx="-34" cy="-40" r="20" fill="#fff"/>'
    for k in range(-3, 4):
        o += P_(f"M{k*90},-260 V260", w=3, c="#6ad0ff") + P_(f"M-380,{k*70} H380", w=3, c="#6ad0ff")
    ang = t * 90
    o = f'<g opacity=".95">{o}</g>' + G_(P_("M0,0 L320,0", w=10, c="#ffe07a") + forma("M320,-24 L370,0 L320,24 Z", "#ffe07a", "", 5), 0, 0, 1, ang)
    return G_(o, x, y, s)


def ranking_painel(destaque=300, titulo="RANKING"):
    """painel de ranking do prédio (nosso): lista de números com 1 destaque piscando."""
    a = _gr("#141c3a", "#2a3a6a", -100, 2020)
    o = R_(110, 220, 860, 1300, "#1e2a4a", 30, 9) + _T(540, 340, titulo, 90, "#6ad0ff", w=900)
    for k in range(9):
        n = destaque - 8 + k
        y = 420 + k * 115
        on = n == destaque
        o += R_(170, y, 740, 92, "#e5383b" if on else "#2a3a6a", 16, 5) + _T(240, y + 64, f"#{n}", 54, "#fff" if on else "#9ad8ff", "start", 900)
        o += R_(480, y + 30, 380 if not on else 120, 30, "#6ad0ff" if not on else "#ffe07a", 12, 0)
    return Cen([(a, .05, None), (o, .6, None)], "")


def vestiario():
    a = _gr("#2a3a5a", "#4a5a7a", -100, 2020)
    arm = "".join(R_(x, 520, 180, 760, "#3a6ac8", 10, 7) + R_(x + 30, 560, 120, 30, "#141c3a", 6, 0) + E_(x + 150, 900, 10, 10, "#ffe07a", 3) for x in (20, 220, 420, 620, 820))
    banco = R_(-100, 1360, 1300, 50, "#c8945a", 10, 7) + R_(100, 1410, 30, 120, "#5a646e", 4, 5) + R_(900, 1410, 30, 120, "#5a646e", 4, 5)
    ch = R_(-320, 1300, 1720, 800, "#8a9ab0", 0, 0) + "".join(P_(f"M{x},1300 L{x-200},2000", w=3, c="#6a7a90") for x in range(-100, 1400, 140))
    return Cen([(a, .05, None), (arm, .5, None), (ch + banco, 1, None)], "")


# ============================== CURIOSIDADES: Mega da Virada ==============================
def loterica(t="day", fila=True):
    """fachada de lotérica (nossa, sem marca real), com fila na porta."""
    a = _gr("#6ab0e8", "#d8ecf8", -100, 1300) if t == "day" else _gr("#141a3a", "#3a3a6a", -100, 1300)
    sky = solz(880, 240, 70) + nuvem(220, 300, 1, "#fff", .9) if t == "day" else lua(880, 240, 50) + estrelas(40, 3, 600)
    viz = predio(-160, 300, 900, "#c8a070", 1300, t == "night", 2) + predio(940, 300, 950, "#a8b4c8", 1300, t == "night", 5)
    loj = R_(140, 560, 800, 740, "#f8f4ec", 10, 9) + R_(110, 470, 860, 150, "#3a8ad8", 16, 9) + _T(540, 572, "LOTÉRICA", 92, "#fff", w=900)
    loj += "".join(E_(220 + k * 160, 680, 34, 34, c, 6) + _T(220 + k * 160, 696, str(n), 38, "#fff", w=900) for k, (c, n) in enumerate(zip(["#e5383b", "#f2c94c", "#5ad07a", "#b07aff", "#f28a2a"], (7, 13, 21, 33, 59))))
    loj += R_(200, 780, 300, 520, "#9ad8ff", 8, 7) + R_(580, 780, 300, 300, "#9ad8ff", 8, 7) + _T(730, 950, "APOSTE", 50, "#2a4a8a", w=900)
    ch = R_(-320, 1300, 1720, 800, "#b8b0a4", 0, 0) + R_(-320, 1300, 1720, 40, "#8a8478", 0, 0)
    return Cen([(a + sky, .05, None), (viz, .3, None), (loj, .7, None), (ch, 1, None)], "")


def _bolinha(x, y, n, c="#f8f4ec", s=1.0):
    return G_(E_(0, 0, 60, 60, c, 7) + E_(0, 0, 36, 36, "#fff", 0) + _T(0, 16, f"{n:02d}", 44, "#2b2833", w=900) + '<ellipse cx="-24" cy="-30" rx="14" ry="8" fill="#fff" opacity=".8"/>', x, y, s)


def bolinha(x, y, s=1.0, n=10, c="#5ad07a"):
    return _bolinha(x, y, n, c, s)


def globo_sorteio(x, y, s=1.0, t=0.0):
    """globo giratório (nosso) com bolinhas pulando lá dentro."""
    r = random.Random(3)
    o = R_(-40, 250, 80, 200, "#8a8478", 6, 7) + R_(-200, 430, 400, 60, "#5a5650", 14, 7)
    o += E_(0, 0, 270, 270, "#dff2ff", 9, e='opacity=".55"')
    for k in range(16):
        a = k * 1.7 + t * 4 * (1 if k % 2 else -1.2)
        rr = 60 + (k * 41) % 170
        o += _bolinha(rr * math.cos(a), rr * math.sin(a) * .9, (k * 7) % 60 + 1, r.choice(["#5ad07a", "#f2c94c", "#e5383b", "#6ad0ff", "#f28a2a"]), .55)
    rot = t * 120
    o += G_(f'<ellipse cx="0" cy="0" rx="270" ry="80" fill="none" stroke="{OL}" stroke-width="7"/><ellipse cx="0" cy="0" rx="80" ry="270" fill="none" stroke="{OL}" stroke-width="7"/>', 0, 0, 1, rot)
    o += '<ellipse cx="-100" cy="-150" rx="60" ry="30" fill="#fff" opacity=".5" transform="rotate(-35 -100 -150)"/>'
    return G_(o, x, y, s)


def palco_sorteio(t="night"):
    """palco do sorteio (nosso): fundo azul com luzes, telão e bancada."""
    a = _gr("#0e1a4a", "#2a3a8a", -100, 2020)
    luz = "".join(f'<path d="M{x},0 L{x-220},1300 L{x+220},1300 Z" fill="#bfe2ff" opacity=".08"/>' for x in (120, 540, 960))
    tel = R_(160, 300, 760, 420, "#141c3a", 24, 9) + _T(540, 560, "1 BILHÃO", 120, "#ffe07a", w=900)
    pontos = "".join(E_(x, y, 6, 6, "#ffe07a", 0) for x in range(60, 1080, 80) for y in (200, 820))
    banc = R_(80, 1240, 920, 300, "#3a8ad8", 20, 9) + R_(80, 1240, 920, 60, "#2a6ac0", 20, 0)
    ch = R_(-320, 1520, 1720, 600, "#141c3a", 0, 0)
    return Cen([(a + luz, .05, None), (tel + pontos, .4, None), (banc + ch, 1, None)], "")


def volante(x, y, s=1.0, marcados=(7, 13, 21, 33, 42, 59), t_marca=6):
    """volante (nosso) de 60 números, com até 6 marcados em X."""
    o = R_(-260, -360, 520, 720, "#fff8ea", 10, 8) + R_(-260, -360, 520, 90, "#3a8ad8", 10, 0) + _T(0, -300, "6 DE 60", 50, "#fff", w=900)
    for n in range(1, 61):
        cx, cy = -200 + ((n - 1) % 6) * 80, -230 + ((n - 1) // 6) * 56
        o += R_(cx - 30, cy - 22, 60, 44, "#fff", 6, 3) + _T(cx, cy + 12, f"{n:02d}", 26, "#8a8a9a", w=700)
        if n in marcados[:t_marca]:
            o += P_(f"M{cx-24},{cy-18} L{cx+24},{cy+18} M{cx+24},{cy-18} L{cx-24},{cy+18}", w=8, c="#e5383b")
    return G_(o, x, y, s)


def nota(x, y, s=1.0, rot=0, c="#7ad09a"):
    o = R_(-130, -64, 260, 128, c, 10, 6) + E_(0, 0, 40, 40, esc(c, .2), 4) + _T(0, 16, "R$", 38, "#2a5a3a", w=900)
    o += R_(-112, -46, 40, 30, esc(c, .15), 4, 0) + R_(72, 16, 40, 30, esc(c, .15), 4, 0)
    return G_(o, x, y, s, rot)


def chuva_notas(x, y, s=1.0, t=0.0, n=14):
    r = random.Random(8); o = ""
    for k in range(n):
        px = r.uniform(-480, 480); py = (r.uniform(-700, 700) + t * r.uniform(250, 420)) % 1400 - 700
        o += nota(px, py, r.uniform(.5, .9), (t * 90 + k * 40) % 360 * (1 if k % 2 else -1) * .3, r.choice(["#7ad09a", "#8ad0e0", "#e8c870"]))
    return G_(o, x, y, s)


def sala_bilhao():
    """sala com pilhas e pilhas de dinheiro (nossa) e um cofre aberto."""
    a = _gr("#3a2a1e", "#6a4a2e", -100, 2020)
    luz = '<circle cx="540" cy="400" r="500" fill="#ffe07a" opacity=".1"/>'
    cof = R_(620, 500, 380, 520, "#8a9aa8", 20, 9) + E_(810, 760, 120, 120, "#5a646e", 8) + E_(810, 760, 40, 40, "#c8d0d8", 6)
    pil = ""
    for k, (x, h) in enumerate(((60, 6), (200, 9), (340, 5), (500, 8), (860, 4))):
        for j in range(h):
            pil += R_(x, 1300 - j * 46, 160, 46, ["#7ad09a", "#8ad0e0", "#e8c870"][(k + j) % 3], 6, 5)
    ch = R_(-320, 1300, 1720, 800, "#4a3220", 0, 0) + "".join(R_(x, 1300, 4, 800, "#3a2618", 0, 0) for x in range(-200, 1400, 160))
    return Cen([(a + luz, .05, None), (cof, .4, None), (pil, .7, None), (ch, 1, None)], "")


def ampulheta(x, y, s=1.0, t=0.0, dur=3.0):
    k = min(1.0, t / dur)
    o = forma("M-140,-220 H140 C140,-120 30,-40 30,0 C30,40 140,120 140,220 H-140 C-140,120 -30,40 -30,0 C-30,-40 -140,-120 -140,-220 Z", "#e8f6ff", "", 8)
    o += forma(f"M{-110*(1-k):.0f},{-200+150*k:.0f} H{110*(1-k):.0f} L0,-10 Z", "#f2c94c", "", 0)
    o += forma(f"M-120,210 H120 L{110*k:.0f},{210-140*k:.0f} H{-110*k:.0f} Z", "#f2c94c", "", 0) + P_("M0,-10 V200", w=5, c="#f2c94c")
    o += R_(-170, -250, 340, 40, "#8a5a36", 10, 7) + R_(-170, 210, 340, 40, "#8a5a36", 10, 7)
    return G_(o, x, y, s)
