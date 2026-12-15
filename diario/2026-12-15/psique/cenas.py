"""PSIQUE — O efeito recomeço (por que as promessas começam em 1º de janeiro). Peças desenhadas (sem fotos)."""
from kit import *  # noqa: F401,F403


def calendario(mes, dia, larg=520, sem=3):
    alt = int(larg * 1.15)
    im = PC.textura_papel(larg, alt, (238, 230, 210), sem)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, larg, int(alt * 0.24)), fill=CANETA + (255,))
    tam = int(larg * 0.13)
    fm = fonte("ArchivoBlack-Regular.ttf", tam)
    while d.textlength(mes, font=fm) > larg * 0.86 and tam > 10:
        tam -= 2
        fm = fonte("ArchivoBlack-Regular.ttf", tam)
    w = d.textlength(mes, font=fm)
    d.text(((larg - w) / 2, alt * 0.12 - tam * 0.6), mes, font=fm, fill=(30, 26, 22, 255))
    fd = fonte("ArchivoBlack-Regular.ttf", int(larg * 0.42) if len(dia) < 4 else int(larg * 0.2))
    w = d.textlength(dia, font=fd)
    d.text(((larg - w) / 2, alt * 0.36), dia, font=fd, fill=TINTA + (255,))
    for i in range(2):
        d.ellipse((larg * (0.3 + 0.4 * i) - 16, 14, larg * (0.3 + 0.4 * i) + 16, 46), fill=(40, 34, 28, 255))
    return PC.rasgar(im, amp=3, passo=16, semente=sem)


def grafico(ys, titulo, larg=900, alt=620, sem=4, marca=None, rot_x=None):
    """papel com eixo e uma linha (valores 0..1); marca = índice com bolinha"""
    im = PC.textura_papel(larg, alt, (236, 226, 200), sem)
    d = ImageDraw.Draw(im)
    ft = fonte("ArchivoBlack-Regular.ttf", 44)
    d.text((40, 28), titulo, font=ft, fill=TINTA + (255,))
    x0, y0, x1, y1 = 70, 120, larg - 40, alt - 90
    d.line((x0, y1, x1, y1), fill=TINTA + (255,), width=5)
    d.line((x0, y0, x0, y1), fill=TINTA + (255,), width=5)
    pts = [(x0 + 10 + i * (x1 - x0 - 20) / (len(ys) - 1), y1 - 10 - v * (y1 - y0 - 20)) for i, v in enumerate(ys)]
    d.line(pts, fill=(52, 44, 36, 255), width=9, joint="curve")
    if marca is not None:
        x, y = pts[marca]
        d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=CANETA + (255,))
    if rot_x:
        fl = fonte("IBMPlexMono-Medium.ttf", 34)
        for i, t in rot_x:
            w = d.textlength(t, font=fl)
            d.text((pts[i][0] - w / 2, y1 + 18), t, font=fl, fill=(52, 44, 36, 255))
    return PC.rasgar(im, amp=3, passo=16, semente=sem)


def barra_busca(txt, larg=860, sem=6):
    im = Image.new("RGBA", (larg, 150), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((6, 6, larg - 6, 144), radius=70, fill=(246, 242, 232, 255), outline=(60, 52, 44, 255),
                        width=6)
    d.ellipse((50, 45, 100, 95), outline=(60, 52, 44, 255), width=8)
    d.line((92, 88, 118, 114), fill=(60, 52, 44, 255), width=9)
    f = fonte("IBMPlexMono-Medium.ttf", 64)
    d.text((150, 36), txt, font=f, fill=(30, 26, 22, 255))
    return im


def seg1():
    s = Seg("s1", 0.0, 6.5, (2400, 2400))
    cx = 1200
    s.letras("MUD", "MUDAR DE VIDA...", 0, cx, 420, corpo=110)
    qj = s.q("primeiro de janeiro")
    s.cai("CAL", calendario("JANEIRO", "1", 560, 7), max(2, qj - 8), cx, 900, rot=-4)
    s.circulo("C1", cx, 960, 230, 230, qj + 2)
    s.carimbo("nome", "TEM NOME", s.q("A ciência"), cx + 180, 1250, rot=-8, esc=0.8)
    A = (cx - 600, 260, cx + 600, 1400)
    rota(s, [(0, A)], aproxima=1.06)
    return s


def seg2():
    s = Seg("s2", 6.5, 15.25, (2400, 2400))
    cx = 1200
    s.contador("DIAS", 0, 17, lambda v: f"{int(round(v))} DIAS PARA 2027", cx, 420, corpo=84, dur=16,
               ref="17 DIAS PARA 2027")
    qp = s.q("pensando nas promessas")
    doc = documento("PROMESSAS 2027", ["", "", ""], 860, 8, corpo=60)
    dw, dh = doc.size
    s.cai("LISTA", doc, qp, cx, 900, rot=-2)
    itens = [("academia", "[ ] ACADEMIA", -60), ("dieta", "[ ] DIETA", 40), ("procrastinar", "[ ] PARAR DE PROCRASTINAR",
                                                                         140)]
    for i, (fr, t, dy) in enumerate(itens):
        s.etiqueta(f"IT{i}", [t], s.q(fr), cx - 20, 900 + dy, rot=(-2, 2, -1)[i], sem=9 + i, corpo=(50, 30))
    A = (cx - 600, 280, cx + 600, 700)
    B = (cx - 600, 900 - dh / 2 - 120, cx + 600, 900 + dh / 2 + 120)
    rota(s, [(0, A), (qp - 2, B)])
    return s


def seg3():
    s = Seg("s3", 15.25, 26.5, (2400, 2600))
    cx = 1200
    s.etiqueta("UNI", ["UNIVERSIDADE DA", "PENSILVÂNIA (EUA)"], 0, cx, 420, rot=-3, sem=12, corpo=(64, 50))
    s.carimbo("inv", "INVESTIGAÇÃO", s.q("investigar"), cx, 700, rot=-6, esc=0.75)
    nomes = [("Katherine Milkman", "KATHERINE MILKMAN", -180), ("Hengchen Dai", "HENGCHEN DAI", 200),
             ("Jason Riis", "JASON RIIS", -120)]
    for i, (fr, t, dx) in enumerate(nomes):
        s.etiqueta(f"N{i}", [t], s.q(fr), cx + dx, 1000 + i * 150, rot=(3, -3, 2)[i], sem=13 + i, corpo=(56, 30))
    qa = s.q("oito anos e meio")
    s.contador("ANOS", qa, 8.5, lambda v: f"{v:.1f} ANOS DE BUSCAS".replace(".", ","), cx, 1560, corpo=72, dur=14,
               ref="8,5 ANOS DE BUSCAS")
    s.cai("BUSCA", barra_busca("dieta"), s.q("buscas no Google"), cx, 1780, rot=-1)
    A = (cx - 600, 260, cx + 600, 860)
    B = (cx - 600, 880, cx + 600, 1900)
    rota(s, [(0, A), (s.q("Katherine Milkman") - 2, B)])
    return s


def seg4():
    s = Seg("s4", 26.5, 40.75, (2400, 2800))
    cx = 1200
    ys = [0.2, 0.22, 0.18, 0.2, 0.25, 0.95, 0.5, 0.35, 0.3, 0.28]
    g = grafico(ys, "BUSCAS POR \"DIETA\"", 920, 640, 16, marca=5, rot_x=[(5, "1º JAN")])
    gw, gh = g.size
    s.cai("GRAF", g, 0, cx, 800, rot=-1)
    qo = s.q("oitenta por cento")
    s.contador("P80", qo, 80, lambda v: f"+{int(round(v))}%", cx + 220, 800 - gh / 2 - 90, corpo=110, dur=14,
               ref="+80%")
    s.etiqueta("COMUM", ["vs. UM DIA COMUM"], qo + 10, cx + 200, 800 + gh / 2 + 40, rot=4, sem=17, corpo=(44, 30))
    qn = s.q("Mas não só em janeiro")
    s.letras("NAO", "NÃO SÓ EM JANEIRO", qn, cx, 1500, corpo=78, cor=CANETA, italico=False)
    for i, (fr, t, dx) in enumerate([("começo de toda semana", "TODA SEMANA", -250), ("de todo mês", "TODO MÊS", 230),
                                     ("depois de feriados", "DEPOIS DE FERIADOS", -40)]):
        q = s.q(fr)
        s.etiqueta(f"C{i}", [t], q, cx + dx, 1720 + i * 170, rot=(-3, 3, -2)[i], sem=18 + i, corpo=(60, 30))
        s.traco(f"UP{i}", [(cx + dx + (210 if i < 2 else 330), 1760 + i * 170),
                           (cx + dx + (210 if i < 2 else 330), 1640 + i * 170)], q + 2, q + 8, esp=18, seta=True)
    A = (cx - 600, 800 - gh / 2 - 220, cx + 600, 800 + gh / 2 + 80)
    B = (cx - 600, 1380, cx + 600, 2160)
    rota(s, [(0, A), (qn - 2, B)])
    return s


def seg5():
    s = Seg("s5", 40.75, 57.75, (2400, 3000))
    cx = 1200
    s.etiqueta("ACA", ["ACADEMIA DA UNIVERSIDADE"], 0, cx, 420, rot=-2, sem=21, corpo=(62, 30))
    s.carimbo("pad", "MESMO PADRÃO", s.q("Mesmo padrão"), cx, 680, rot=-7, esc=0.8)
    for i, (fr, t) in enumerate([("começo da semana", "SEMANA"), ("do mês", "MÊS"), ("do semestre", "SEMESTRE"),
                                 ("depois do aniversário", "ANIVERSÁRIO")]):
        q = s.q(fr)
        x = cx - 280 + (i % 2) * 560
        y = 1000 + (i // 2) * 520
        s.cai(f"CL{i}", calendario(t, "+", 420, 22 + i), q, x, y, rot=(-4, 3, 2, -3)[i])
    qs = s.q("apostam dinheiro")
    doc = documento("CONTRATO DE META", ["Se eu não cumprir", "a minha meta,", "perco o dinheiro."], 860, 27,
                    corpo=50)
    dw, dh = doc.size
    s.cai("CONT", doc, qs, cx, 2100, rot=2)
    s.carimbo("datas", "NESSAS DATAS", s.q("mais nessas datas"), cx + 150, 2100 + dh / 2 + 40, rot=-8, esc=0.75)
    A = (cx - 600, 280, cx + 600, 860)
    B = (cx - 600, 700, cx + 600, 1800)
    Cc = (cx - 600, 2100 - dh / 2 - 100, cx + 600, 2100 + dh / 2 + 220)
    rota(s, [(0, A), (s.q("começo da semana") - 2, B), (qs - 2, Cc)])
    return s


def seg6():
    s = Seg("s6", 57.75, 68.5, (2400, 2800))
    cx = 1200
    s.letras("EF1", "EFEITO", 0, cx, 520, corpo=150, cor=CANETA, italico=False)
    s.letras("EF2", "RECOMEÇO", 4, cx, 720, corpo=150, cor=CANETA, italico=False)
    s.add(C.rajada("RAJ6", cx, 620, 6, raio=560, cor=TEMA["rajada"]))
    qc = s.q("A explicação é curiosa")
    s.etiqueta("CUR", ["A EXPLICAÇÃO"], qc, cx, 920, rot=-3, sem=30, corpo=(64, 30))
    for i, (fr, mes, dia) in enumerate([("o ano novo", "JANEIRO", "1"), ("a segunda-feira", "SEGUNDA", "★"),
                                        ("o aniversário", "ANIVERSÁRIO", "♥")]):
        s.cai(f"M{i}", calendario(mes, dia if dia == "1" else "+", 330, 31 + i), s.q(fr), cx - 360 + i * 360,
              1350, rot=(-5, 2, 5)[i])
    s.etiqueta("MARC", ["MARCOS NO CALENDÁRIO"], s.q("marcos no"), cx, 1660, rot=2, sem=34, corpo=(60, 30))
    A = (cx - 600, 320, cx + 600, 1000)
    B = (cx - 600, 1080, cx + 600, 1760)
    rota(s, [(0, A), (s.q("o ano novo") - 2, B)])
    return s


def seg7():
    s = Seg("s7", 68.5, 81.75, (2400, 2600))
    cx = 1200
    ql = s.q("linha divisória")
    s.traco("DIV", [(cx, 300), (cx + 10, 760), (cx - 6, 1250)], ql, ql + 14, esp=22)
    s.etiqueta("ANT", ["EU ANTIGO"], s.q("o eu antigo"), cx - 270, 560, rot=-3, sem=35, corpo=(64, 30))
    qe = s.q("que errou")
    s.etiqueta("ERR", ["errou"], qe, cx - 270, 760, rot=2, sem=36, corpo=(60, 30))
    s.xis("XE", cx - 270, 760, 300, 120, qe + 4, esp=24)
    s.etiqueta("NOV", ["EU NOVO"], s.q("o eu novo"), cx + 270, 560, rot=3, sem=37, corpo=(64, 30))
    s.etiqueta("DIF", ["vai fazer", "diferente"], s.q("vai fazer diferente"), cx + 270, 790, rot=-2, sem=38,
               corpo=(50, 50))
    qp = s.q("tira o peso")
    s.carimbo("peso", "SEM O PESO DO PASSADO", qp, cx, 1050, rot=-5, esc=0.6, corpo=100)
    qm = s.q("injeção de motivação")
    s.letras("MOT", "+ MOTIVAÇÃO", qm, cx, 1480, corpo=120, cor=CANETA, italico=False)
    s.add(C.rajada("RAJ7", cx, 1480, qm + 4, raio=520, cor=TEMA["rajada"]))
    A = (cx - 600, 280, cx + 600, 1180)
    B = (cx - 600, 1000, cx + 600, 1700)
    rota(s, [(0, A), (qm - 4, B)])
    return s


def seg8():
    s = Seg("s8", 81.75, 96.5, (2400, 2800))
    cx = 1200
    s.etiqueta("PROB", ["O PROBLEMA..."], 0, cx, 330, rot=-3, sem=47, corpo=(64, 30))
    s.carimbo("pouco", "DURA POUCO", s.q("dura pouco"), cx, 520, rot=-6, esc=0.85)
    qa = s.q("Os próprios pesquisadores")
    ys = [0.9, 0.75, 0.55, 0.4, 0.3, 0.25, 0.22, 0.2, 0.2, 0.22]
    g = grafico(ys, "MOTIVAÇÃO (ILUSTRAÇÃO)", 920, 640, 39, rot_x=[(0, "COMEÇO"), (5, "MEIO")])
    gw, gh = g.size
    s.cai("GR8", g, qa, cx, 1050, rot=1)
    s.etiqueta("CURTO", ["SÓ POR UM TEMPO CURTO"], s.q("tempo curto"), cx, 1050 - gh / 2 - 40, rot=-3, sem=40,
               corpo=(54, 30))
    qm = s.q("chega o meio do caminho")
    s.circulo("C_MEIO", cx + 30, 1050 + gh / 2 - 130, 200, 120, qm)
    s.carimbo("dificil", "A PARTE MAIS DIFÍCIL", s.q("a parte mais difícil"), cx, 1050 + gh / 2 + 170, rot=-5,
              esc=0.62, corpo=100)
    A = (cx - 600, 260, cx + 600, 700)
    B = (cx - 600, 1050 - gh / 2 - 160, cx + 600, 1050 + gh / 2 + 300)
    rota(s, [(0, A), (qa - 2, B)])
    return s


def seg9():
    s = Seg("s9", 96.5, 115.75, (2400, 3200))
    cx = 1200
    s.letras("OQ", "O QUE FAZER?", 0, cx, 420, corpo=130, cor=CANETA, italico=False)
    cards = [("Primeiro", "1. NÃO ESPERE JANEIRO", ["Use o recomeço a seu favor.", "Toda segunda-feira", "é uma nova chance."]),
             ("Segundo", "2. PLANEJE O MEIO", ["Metas pequenas, que", "dê para cumprir mesmo", "sem vontade."]),
             ("E terceiro", "3. FALHOU? RECOMECE", ["Não espere o próximo ano.", "Escolha um novo marco."])]
    ys = [900, 1600, 2300]
    qs = []
    for i, (fr, tit, lin) in enumerate(cards):
        q = s.q(fr)
        qs.append(q)
        doc = documento(tit, lin, 920, 41 + i, corpo=46)
        s.cai(f"CARD{i}", doc, q, cx, ys[i], rot=(-2, 2, -1)[i])
    s.circulo("C_SEG", cx - 60, 900 + 60, 330, 60, s.q("Toda segunda-feira"))
    s.carimbo("rec", "RECOMECE", s.q("e recomece"), cx + 220, ys[2] + 180, rot=-8, esc=0.7)
    A = (cx - 600, 260, cx + 600, 1180)
    B = (cx - 600, 1300, cx + 600, 1900)
    Cc = (cx - 600, 2000, cx + 600, 2600)
    rota(s, [(0, A), (qs[1] - 2, B), (qs[2] - 2, Cc)])
    return s


def seg10():
    s = Seg("s10", 115.75, DUR, (2400, 2600))
    cx = 1200
    s.letras("ND", "NÃO É A DATA.", 0, cx, 460, corpo=100, italico=False)
    s.xis("XD", cx, 460, 700, 120, s.q("não depende") , esp=22)
    qd = s.q("Depende do que")
    s.letras("DS", "É O DIA SEGUINTE.", qd, cx, 720, corpo=86, cor=CANETA, italico=False)
    qv = s.q("E você")
    s.cai("CAL10", calendario("2027", "?", 460, 45), qv, cx, 1250, rot=-3)
    s.carimbo("com", "CONTA AQUI", s.q("Conta aqui"), cx + 200, 1500, rot=-8, esc=0.7)
    A = (cx - 600, 280, cx + 600, 900)
    B = (cx - 600, 950, cx + 600, 1650)
    rota(s, [(0, A), (qv - 2, B)])
    return s


SEGS = [seg1, seg2, seg3, seg4, seg5, seg6, seg7, seg8, seg9, seg10]
