"""Cenários e objetos novos (28/12, tarde) — desenhos ORIGINAIS, em camadas (Cen).
Filme em Minutos (A Empregada — versão NOSSA): mansão, sótão com trinco por fora, escadaria com lustre, carro à noite.
Objetos: trinco, chave, prato quebrado.
Studio Anime Flash (Chainsaw Man / Reze — versão NOSSA): café na chuva com cabine telefônica, piscina da escola à
noite, estação de trem, praia ao amanhecer. Objetos: tubarão turquesa, buquê, pingente de pino (marca da Reze),
motosserra de brinquedo (marca do Denji), explosão.
ImaginaSó (internet): celular (lanterna / sem sinal / zap mudo), Praia do Futuro com cabos, fundo do mar com cabos,
caixa eletrônico com fila, ícone de wi-fi cortado."""
import math, random
import bg38 as _b38
globals().update({k: v for k, v in vars(_b38).items() if not k.startswith('__')})
from bichos import OL, P_, E_, G_, forma, esc, cla

W, H = 1080, 1920


def _chuva(n=90, seed=3, y0=-100, y1=1900, o=.45):
    r = random.Random(seed)
    return "".join(f'<path d="M{(x:=r.uniform(-200,1300)):.0f},{(y:=r.uniform(y0,y1)):.0f} l-18,70" stroke="#cfe4ff" stroke-width="5" stroke-linecap="round" opacity="{o}"/>' for _ in range(n))


# ======================= objetos =======================
def trinco(x, y, s=1.0, fechado=True):
    o = R_(-150, -60, 300, 120, "#9aa0ac", 18, 8) + R_(-130, -40, 260, 80, "#c8ccd4", 12, 5)
    bx = 40 if fechado else -60
    o += R_(-200 + bx, -22, 260, 44, "#6a707c", 20, 7) + E_(-40 + bx, -40, 26, 26, "#6a707c", 6)
    o += R_(150, -70, 60, 140, "#9aa0ac", 10, 8)
    return G_(o, x, y, s)


def chave(x, y, s=1.0, rot=-20):
    o = E_(-120, 0, 70, 70, "#e8b83a", 8) + E_(-120, 0, 30, 30, "#7a5a2a", 5) + R_(-60, -18, 220, 36, "#e8b83a", 10, 7)
    o += R_(110, 10, 26, 50, "#e8b83a", 4, 6) + R_(60, 10, 26, 40, "#e8b83a", 4, 6)
    return G_(o, x, y, s, rot)


def prato_quebrado(x, y, s=1.0):
    o = forma("M-160,0 A160,60 0 0 1 -10,-58 L10,0 L-20,58 A160,60 0 0 1 -160,0 Z", "#f4f4f0", '<ellipse cx="-80" cy="0" rx="60" ry="20" fill="none" stroke="#3a8ad8" stroke-width="6"/>', 7)
    o += G_(forma("M20,-58 A160,60 0 0 1 170,0 A160,60 0 0 1 30,58 L50,0 Z", "#f4f4f0", '<ellipse cx="100" cy="0" rx="50" ry="18" fill="none" stroke="#3a8ad8" stroke-width="6"/>', 7), 20, 10, 1, 12)
    return G_(o, x, y, s)


def tubarao(x, y, s=1.0, t=0.0, bravo=True):
    """tubarão NOSSO: turquesa com barriga creme e listras azul-escuras; nada a ver com o design oficial"""
    b = math.sin(t * 7) * 10
    o = forma(f"M-300,0 C-220,-120 120,-140 260,{-30+b} L330,{-60+b} L310,{10+b} L330,{70+b} L250,{40+b} C120,120 -220,110 -300,0 Z", "#2ac0b8",
              '<path d="M-260,20 C-120,90 120,90 240,40 C120,70 -120,70 -260,20 Z" fill="#f4ecd0"/>' +
              "".join(f'<path d="M{k},-90 q20,40 0,80" stroke="#1a6a8a" stroke-width="10" fill="none"/>' for k in (-40, 40, 120)), 8)
    o += forma("M-20,-110 L40,-220 L90,-100 Z", "#2ac0b8", "", 8) + forma("M60,60 L20,150 L130,70 Z", "#1a9a92", "", 7)
    o += E_(-200, -30, 22, 22, "#fff", 5) + E_(-196, -28, 11, 11, "#141418", 0)
    o += f'<path d="M-290,10 L-150,30" stroke="{OL}" stroke-width="7" stroke-linecap="round"/>'
    o += "".join(forma(f"M{k},14 l12,22 l12,-22 Z", "#fff", "", 3) for k in range(-280, -160, 26))
    if bravo:
        o += P_("M-232,-62 L-176,-50", w=9)
    return G_(o, x, y, s)


def buque(x, y, s=1.0, rot=-8, murcho=False):
    o = forma("M-60,260 L60,260 L120,20 L-120,20 Z", "#f4e8c8", '<path d="M-90,60 L90,60" stroke="#e5566b" stroke-width="10"/>', 7)
    cs = ("#e5566b", "#f2c94c", "#ff7ac8", "#c08aff", "#e5566b")
    for k, (fx, fy) in enumerate(((-70, -20), (0, -60), (70, -20), (-30, 30), (40, 30))):
        fy2 = fy + (40 if murcho else 0)
        o += P_(f"M0,200 L{fx},{fy2}", w=6, c="#3f8f3c")
        o += "".join(E_(fx + 26 * math.cos(a), fy2 + 26 * math.sin(a), 24, 24, cs[k], 5) for a in (0, 1.26, 2.51, 3.77, 5.03)) + E_(fx, fy2, 18, 18, "#fff3b8", 4)
    return G_(o, x, y, s, rot)


def pino(x, y, s=1.0, rot=0, brilho=False):
    """marca da Reze (nossa): pingente de anel-pino prateado num cordão rosa"""
    o = ""
    if brilho:
        o += "".join(f'<circle cx="0" cy="0" r="{r}" fill="#ff7ac8" opacity="{a}"/>' for r, a in ((200, .12), (130, .2)))
    o += P_("M-120,-160 Q0,-40 120,-160", w=10, c="#ff7ac8") + E_(0, 0, 70, 70, "none", 0)
    o += f'<circle cx="0" cy="10" r="70" fill="none" stroke="{OL}" stroke-width="30"/><circle cx="0" cy="10" r="70" fill="none" stroke="#d8dce4" stroke-width="16"/>'
    o += R_(-20, 70, 40, 110, "#d8dce4", 8, 7)
    return G_(o, x, y, s, rot)


def motosserra(x, y, s=1.0, rot=-15, ligada=False, t=0.0):
    """marca do Denji (nossa): motosserra laranja de corrente azul"""
    o = R_(-260, -70, 220, 140, "#f28a2a", 30, 8) + R_(-230, -40, 80, 40, "#2a2a34", 10, 5) + P_("M-300,-40 Q-330,0 -300,40", w=18)
    o += R_(-40, -44, 380, 88, "#c8ccd4", 44, 8)
    sh = (t * 400) % 40
    o += "".join(R_(-30 + k * 40 + sh, -56, 20, 14, "#3a8ad8", 3, 4) + R_(-30 + k * 40 + sh, 42, 20, 14, "#3a8ad8", 3, 4) for k in range(9))
    if ligada:
        o += "".join(P_(f"M{340+k*10},{-30+k*20} l{40+k*6},{-20+k*14}", w=7, c="#ffe07a") for k in range(4))
    return G_(o, x, y, s, rot)


def explosao(x, y, s=1.0, t=0.0, c1="#ff7ac8", c2="#ffe07a"):
    k = 1 + 0.08 * math.sin(t * 20)
    pts = " ".join(f"{(260 if i % 2 == 0 else 140) * k * math.cos(i * math.pi / 8):.0f},{(260 if i % 2 == 0 else 140) * k * math.sin(i * math.pi / 8):.0f}" for i in range(16))
    o = f'<circle r="330" fill="{c1}" opacity=".18"/><polygon points="{pts}" fill="{c1}" stroke="{OL}" stroke-width="9" stroke-linejoin="round"/>'
    o += E_(0, 0, 110 * k, 110 * k, c2, 7) + E_(0, 0, 50, 50, "#fff", 0)
    return G_(o, x, y, s)


def celular(x, y, s=1.0, modo="lanterna", t=0.0):
    o = R_(-140, -270, 280, 540, "#2a2a34", 40, 9) + R_(-118, -230, 236, 450, {"lanterna": "#1a1a22", "sem_sinal": "#e8eef8", "zap": "#e8f4e0"}[modo], 14, 4)
    if modo == "lanterna":
        a = 0.35 + 0.1 * math.sin(t * 6)
        o = f'<path d="M-60,-300 L-300,-900 L300,-900 L60,-300 Z" fill="#fff6c8" opacity="{a:.2f}"/>' + o + E_(0, -190, 26, 26, "#fff6c8", 5) + f'<circle cx="0" cy="-190" r="60" fill="#fff6c8" opacity=".5"/>'
        o += _txt(0, 60, "SÓ", 70, "#8a8e98", 0) + _txt(0, 140, "LANTERNA", 44, "#8a8e98", 0)
    elif modo == "sem_sinal":
        o += wifi_cortado(0, -40, .7) + _txt(0, 130, "SEM REDE", 44, "#e5383b", 0)
    else:
        o += R_(-100, -200, 200, 60, "#5ad07a", 14, 4) + _txt(0, -158, "FAMÍLIA", 34, "#fff", 0)
        o += "".join(R_(-100 + (k % 2) * 60, -110 + k * 70, 140, 50, "#fff", 14, 4) + _txt(-30 + (k % 2) * 60, -78 + k * 70, "!", 34, "#e5383b", 0) for k in range(4))
    return G_(o, x, y, s)


def wifi_cortado(x, y, s=1.0, c="#3a8ad8"):
    o = "".join(f'<path d="M{-r},{-r*0.2} Q0,{-r*1.1} {r},{-r*0.2}" stroke="{OL}" stroke-width="40" fill="none" stroke-linecap="round"/><path d="M{-r},{-r*0.2} Q0,{-r*1.1} {r},{-r*0.2}" stroke="{c}" stroke-width="24" fill="none" stroke-linecap="round"/>' for r in (60, 120, 180))
    o += E_(0, 40, 30, 30, c, 7) + P_("M-180,-180 L180,160", w=40) + P_("M-180,-180 L180,160", w=24, c="#e5383b")
    return G_(o, x, y, s)


def cabo(x0, y0, x1, y1, c="#f2c94c", w=26):
    mx, my = (x0 + x1) / 2, max(y0, y1) + 80
    return f'<path d="M{x0},{y0} Q{mx},{my} {x1},{y1}" stroke="{OL}" stroke-width="{w+12}" fill="none" stroke-linecap="round"/><path d="M{x0},{y0} Q{mx},{my} {x1},{y1}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'


# ======================= cenários: A Empregada (versão nossa) =======================
def mansao(t="day"):
    noite = t == "night"
    a = _gr("#1a2a4a", "#4a3a6a", -100, 1300) + estrelas(60, 5, 700) + lua(880, 260, 70) if noite else _gr("#7ac0f0", "#f0f6ff", -100, 1300) + nuvem(220, 260, 1.0) + solz(900, 230, 70)
    arv = "".join(arvore(x, 1180, 1.3, "#3a7a4a" if not noite else "#2a4a3a") for x in (-160, 1240))
    jan_c = "#ffe28a" if noite else "#9ac8e8"
    casa = R_(80, 560, 920, 640, "#f4f0e8" if not noite else "#c8c4d4", 0, 8)
    casa += forma("M40,580 L540,320 L1040,580 Z", "#5a4a5a", "", 8)
    casa += "".join(R_(x, 640, 110, 160, jan_c, 6, 6) + P_(f"M{x+55},640 V800 M{x},720 H{x+110}", w=4) for x in (140, 330, 640, 830))
    casa += "".join(R_(x, 880, 110, 160, jan_c, 6, 6) for x in (140, 830))
    casa += R_(450, 860, 180, 340, "#5a2a2a", 10, 8) + E_(600, 1040, 10, 10, "#f2c94c", 3)
    casa += "".join(R_(x, 600, 40, 600, "#fbfaf6" if not noite else "#d8d4e0", 4, 6) for x in (380, 660))
    casa += E_(540, 470, 50, 50, jan_c, 6)
    gram = R_(-320, 1200, 1720, 900, "#5aa04a" if not noite else "#2a4a3a", 0, 0) + forma("M450,1200 L630,1200 L760,2000 L320,2000 Z", "#d8c8a8" if not noite else "#6a6070", "", 0)
    gram += "".join(moita(x, 1230, 1.0, "#4a904a" if not noite else "#2a3a2a") for x in (100, 300, 800, 990))
    return Cen([(a, .05, None), (arv, .3, None), (casa, .6, None), (gram, 1, None)], "")


def sotao(trancado=True, escuro=False):
    a = R_(-320, -100, 1720, 2100, "#6a4a32" if not escuro else "#2a1e18", 0, 0)
    teto = forma("M-320,-100 L540,-100 L-320,900 Z", "#4a3020", "", 0) + forma("M1400,-100 L540,-100 L1400,900 Z", "#4a3020", "", 0)
    teto += "".join(P_(f"M{-320+k*120},{-100+k*140} L{-320+k*120},{-100+k*140}", w=4) for k in range(1))
    vigas = "".join(P_(f"M{x},-100 L{x - (x-540)*0.2},1300", w=6, c="#3a2416") for x in (-100, 200, 880, 1180))
    jan = E_(540, 360, 110, 110, "#2a3a6a" if escuro else "#9ac8e8", 8) + P_("M540,250 V470 M430,360 H650", w=7)
    if escuro:
        jan += estrelas(6, 3, 0)
    porta = R_(700, 640, 300, 640, "#8a5a36", 10, 8) + "".join(R_(730, 670 + k * 200, 240, 170, "#7a4a2a", 8, 5) for k in range(3))
    porta += E_(730, 980, 16, 16, "#c8ccd4", 4)
    if trancado:
        porta += G_(trinco(0, 0, .5), 850, 600)
    cama = R_(-60, 1120, 600, 110, "#e8e4dc", 16, 7) + R_(-80, 1220, 640, 60, "#5a3a22", 6, 7) + E_(40, 1110, 80, 36, "#f4f4f0", 6)
    cama += R_(180, 1060, 260, 70, "#c8a03a", 14, 6)
    caixa = R_(560, 1180, 140, 110, "#a8743a", 6, 6)
    ch = R_(-320, 1300, 1720, 900, "#5a3a26", 0, 0) + "".join(P_(f"M-320,{1340+k*80} H1400", w=4, c="#4a2a1a") for k in range(8))
    luz = '' if escuro else '<path d="M440,360 L120,1500 L700,1500 L640,360 Z" fill="#fff6c8" opacity=".12"/>'
    return Cen([(a, .05, None), (teto + vigas + jan, .3, None), (porta + luz, .6, None), (cama + caixa, .85, None), (ch, 1, None)], "", )


def escada_mansao(noite=False):
    a = R_(-320, -100, 1720, 2100, "#e8dccc" if not noite else "#5a4a5a", 0, 0) + "".join(R_(x, -100, 8, 2100, "#d8ccb8" if not noite else "#4a3a4a", 0, 0) for x in range(-300, 1400, 140))
    quad = R_(60, 300, 260, 320, "#c8a03a", 6, 8) + R_(84, 324, 212, 272, "#6a8aa8", 4, 5) + E_(190, 420, 50, 60, "#e8bc96", 4)
    lustre = P_("M540,-100 V180", w=6) + forma("M380,220 Q540,330 700,220 L640,190 Q540,250 440,190 Z", "#f2c94c", "", 7)
    lustre += "".join(E_(x, 200 + abs(x - 540) * 0.1, 14, 22, "#fff6c8", 4) + f'<circle cx="{x}" cy="{180+abs(x-540)*0.1}" r="40" fill="#ffe07a" opacity=".25"/>' for x in (400, 470, 540, 610, 680))
    lustre += "".join(E_(x, 280, 10, 20, "#c8f0ff", 4) for x in (440, 500, 580, 640))
    deg = "".join(forma(f"M{-200+k*80},{1400-k*90} H{1300} V{1400-k*90+90} H{-200+k*80} Z", "#8a3a3a" if k % 2 else "#9a4646", "", 5) for k in range(10))
    cor = P_("M-200,1300 L600,500 L1300,500", w=14, c="#5a3a22") + "".join(P_(f"M{-200+k*80},{1300-k*80} V{1400-k*80}", w=6, c="#5a3a22") for k in range(10))
    ch = R_(-320, 1400, 1720, 900, "#c8b8a0" if not noite else "#4a3a40", 0, 0) + "".join(R_(x, 1420, 200, 200, "#b8a890" if not noite else "#3a2a30", 0, 0) for x in range(-300, 1400, 400))
    return Cen([(a + quad, .05, None), (lustre, .35, None), (deg + cor, .7, None), (ch, 1, None)], "")


# ======================= cenários: Chainsaw Man / Reze (versão nossa) =======================
def cafe_chuva(chuva=True, noite=False):
    a = _gr("#4a5a7a", "#8a9ab8", -100, 1300) if not noite else _gr("#141a2a", "#2a3a5a", -100, 1300)
    pred = predio(-280, 360, 900, "#5a6a8a", 1250, noite, 3) + predio(1000, 360, 1000, "#4a5a7a", 1250, noite, 5)
    fach = R_(120, 520, 840, 760, "#8a5a46", 0, 8) + forma("M90,560 L990,560 L940,700 L140,700 Z", "#e5566b", "".join(f'<path d="M{x},560 L{x-10},700" stroke="#f4f0e4" stroke-width="40"/>' for x in range(160, 990, 120)), 8)
    fach += R_(360, 430, 360, 110, "#2a2a2a", 14, 7) + _txt(540, 505, "CAFÉ", 70, "#ffe07a", 0)
    vit = "#ffe8a8" if noite else "#f4e0b0"
    fach += R_(170, 760, 360, 360, vit, 10, 7) + R_(620, 760, 300, 520, "#5a3a2a", 10, 7) + E_(890, 1020, 12, 12, "#f2c94c", 3)
    fach += "".join(E_(x, 1000, 40, 24, "#c8803a", 4) for x in (240, 340, 440))
    cab = R_(-200, 700, 220, 600, "#d23b3b", 14, 8) + R_(-180, 760, 180, 360, "#bfe0f8", 8, 5) + R_(-170, 720, 160, 30, "#f4f0e4", 6, 4) + _txt(-90, 744, "TEL", 26, "#d23b3b", 0)
    ch = R_(-320, 1280, 1720, 900, "#3a4050", 0, 0) + "".join(E_(x, 1500, 120, 14, "#8a9ab8", 0, ) for x in (100, 500, 900))
    fr = _chuva(110, 3) if chuva else ""
    return Cen([(a, .05, None), (pred, .25, None), (fach + cab, .65, None), (ch, 1, None), (fr, 1.15, None)], "")


def escola_piscina():
    a = _gr("#0a1430", "#22305a", -100, 1300) + estrelas(80, 9, 800) + lua(860, 230, 60)
    esc_ = R_(-200, 520, 1480, 600, "#7a7a8a", 0, 8) + forma("M-220,540 L1300,540 L1300,480 L-220,480 Z", "#5a5a6a", "", 6)
    esc_ += "".join(R_(x, 600, 110, 130, "#2a3050", 4, 5) for x in range(-160, 1260, 170)) + "".join(R_(x, 800, 110, 130, "#2a3050" if x != 350 else "#ffe28a", 4, 5) for x in range(-160, 1260, 170))
    esc_ += E_(540, 470, 60, 60, "#f4f0e4", 7) + P_("M540,470 L540,430 M540,470 L570,480", w=5)
    pisc = R_(-320, 1120, 1720, 140, "#c8ccd4", 0, 6) + R_(-320, 1260, 1720, 700, "#2a8ad8", 0, 6)
    pisc += "".join(f'<path d="M{x},{y} q40,-16 80,0 t80,0" stroke="#9ad8ff" stroke-width="6" fill="none" opacity=".7"/>' for x in range(-280, 1300, 260) for y in (1340, 1480, 1640))
    pisc += "".join(P_(f"M-320,{y} H1400", w=4, c="#f4f0e4") for y in (1400, 1560))
    pisc += f'<ellipse cx="860" cy="1380" rx="160" ry="30" fill="#fff6c8" opacity=".25"/>'
    return Cen([(a, .05, None), (esc_, .4, None), (pisc, 1, None)], "")


def estacao_trem(noite=False):
    a = _gr("#f2a86a", "#fbe0b8", -100, 1100) if not noite else _gr("#141a2a", "#2a3050", -100, 1100)
    sky = solz(820, 420, 80, "#ffb07a") if not noite else lua(820, 300, 60)
    cob = forma("M-320,200 L1400,200 L1400,300 L-320,300 Z", "#5a6a7a", "", 8) + "".join(R_(x, 300, 30, 900, "#6a7a8a", 4, 6) for x in (-100, 400, 900))
    trem = R_(-320, 640, 1720, 480, "#e8e4dc", 30, 8) + R_(-320, 1000, 1720, 50, "#3a8ad8", 0, 6) + "".join(R_(x, 700, 200, 180, "#9ac8e8", 14, 6) for x in range(-260, 1400, 280))
    trem += "".join(R_(x, 700, 140, 360, "#c8ccd4", 8, 6) for x in (180, 880))
    placa = R_(330, 380, 420, 120, "#1a3a6a", 10, 7) + _txt(540, 462, "PARTIDA", 58, "#f4f0e4", 0)
    plat = R_(-320, 1200, 1720, 900, "#a8a098", 0, 0) + R_(-320, 1200, 1720, 50, "#f2c94c", 0, 6) + "".join(R_(x, 1300, 160, 120, "#988f86", 0, 0) for x in range(-300, 1400, 320))
    return Cen([(a + sky, .05, None), (trem, .45, None), (cob + placa, .7, None), (plat, 1, None)], "")


def praia_amanhecer():
    a = _gr("#f28a8a", "#fbd8a8", -100, 1000) + solz(540, 900, 110, "#ffd27a")
    mar = R_(-320, 900, 1720, 360, "#3a7ab8", 0, 0) + "".join(f'<path d="M{x},{y} q50,-18 100,0" stroke="#bfe0f8" stroke-width="7" fill="none"/>' for x in range(-300, 1400, 220) for y in (960, 1060, 1160))
    mar += f'<path d="M440,920 L640,920 L700,1250 L380,1250 Z" fill="#ffe07a" opacity=".25"/>'
    are = forma("M-320,1240 Q540,1180 1400,1250 L1400,2020 L-320,2020 Z", "#f0d29a", "".join(E_(x, y, 10, 6, "#d8b478", 0) for x, y in ((100, 1500), (400, 1700), (800, 1450), (950, 1800), (250, 1900))), 0)
    return Cen([(a, .05, None), (mar, .5, None), (are, 1, None)], "")


# ======================= cenários: internet (ImaginaSó) =======================
def praia_futuro(cabos_on=True):
    a = _gr("#6ab8f0", "#e8f4ff", -100, 900) + nuvem(250, 220, .9) + solz(880, 200, 70)
    mar = R_(-320, 760, 1720, 500, "#2a8ad8", 0, 0) + "".join(f'<path d="M{x},{y} q50,-18 100,0" stroke="#bfe0f8" stroke-width="7" fill="none"/>' for x in range(-300, 1400, 220) for y in (820, 920))
    barraca = "".join(G_(forma("M-120,0 L0,-80 L120,0 Z", c, "", 6) + P_("M0,-80 V140", w=8), x, 1150) for x, c in ((150, "#e5566b"), (480, "#f2c94c"), (860, "#5ad07a")))
    are = R_(-320, 1260, 1720, 900, "#f0d29a", 0, 0)
    cab = ""
    if cabos_on:
        for k, c in enumerate(("#f2c94c", "#e5566b", "#5ad07a", "#c08aff", "#ff7ac8", "#6ad0ff")):
            cab += cabo(-200 + k * 60, 1850 - k * 30, 300 + k * 140, 980, c, 20)
        cab += R_(-220, 1600, 520, 260, "#8a8e98", 20, 8) + _txt(40, 1760, "ESTAÇÃO", 50, "#f4f0e4", 0)
    return Cen([(a, .05, None), (mar, .4, None), (barraca, .7, None), (are + cab, 1, None)], "")


def mar_cabos():
    base = fundo_mar()
    cs = ("#f2c94c", "#e5566b", "#5ad07a", "#c08aff", "#ff7ac8", "#6ad0ff")
    cab = "".join(cabo(-300, 1300 + k * 70, 1400, 1100 + k * 90, c, 22) for k, c in enumerate(cs))
    pulsos = "".join(E_(x, 1250 + (x // 10 % 4) * 80, 16, 16, "#fff", 4) for x in range(-200, 1300, 230))
    return base + (cab + pulsos)


def caixa_eletronico(fila=True):
    a = R_(-320, -100, 1720, 2100, "#d8d4cc", 0, 0) + "".join(R_(-320, y, 1720, 8, "#c8c4bc", 0, 0) for y in range(0, 1300, 160))
    placa = R_(240, 260, 600, 140, "#3a8ad8", 14, 8) + _txt(540, 355, "24 HORAS", 70, "#f4f0e4", 0)
    caixas = ""
    for x in (180, 600):
        caixas += R_(x, 460, 300, 760, "#6a707c", 20, 8) + R_(x + 40, 520, 220, 170, "#1a2a3a", 8, 6) + _txt(x + 150, 600, "FORA DO", 30, "#e5383b", 0) + _txt(x + 150, 650, "AR", 40, "#e5383b", 0)
        caixas += R_(x + 60, 740, 180, 120, "#c8ccd4", 8, 6) + "".join(R_(x + 76 + (k % 3) * 54, 756 + (k // 3) * 36, 40, 26, "#8a8e98", 4, 3) for k in range(9))
        caixas += R_(x + 60, 900, 180, 30, "#141418", 6, 5)
    ch = R_(-320, 1300, 1720, 900, "#a8a49c", 0, 0) + "".join(R_(x, 1300, 8, 900, "#989488", 0, 0) for x in range(-300, 1400, 200))
    return Cen([(a, .05, None), (placa + caixas, .6, None), (ch, 1, None)], "")


def corrente(x, y, s=1.0, rot=0, n=7, c="#c8ccd4"):
    o = ""
    for k in range(n):
        cx = -((n - 1) * 60) / 2 + k * 60
        if k % 2 == 0:
            o += f'<ellipse cx="{cx}" cy="0" rx="46" ry="26" fill="none" stroke="{OL}" stroke-width="26"/><ellipse cx="{cx}" cy="0" rx="46" ry="26" fill="none" stroke="{c}" stroke-width="14"/>'
        else:
            o += f'<ellipse cx="{cx}" cy="0" rx="46" ry="12" fill="{OL}"/><ellipse cx="{cx}" cy="0" rx="40" ry="6" fill="{c}"/>'
    return G_(o, x, y, s, rot)
