"""INEXPLICÁVEL — O sumiço de Glenn Miller (15/12/1944)."""
from kit import *  # noqa: F401,F403


def seg1():
    s = Seg("s1", 0.0, 14.0, (2400, 3000))
    cx = 1200
    mil = cartao("miller", 900, 31, fitas=((0.5, -6),))
    mw, mh = mil.size
    s.cai("MILLER", mil, 0, cx, 900, rot=-3)
    s.letras("A82", "82 ANOS", s.q("Há exatamente"), cx, 900 - mh / 2 - 150, corpo=200)
    qa = s.q("entrou num avião")
    av = cartao("norseman", 700, 11)
    s.add(C.desliza("AVIAO", av, qa, (cx + 1400, 900 + mh / 2 + 220), (cx + 150, 900 + mh / 2 + 220), dur=16, rot=-4))
    s.carimbo("sumiu", "DESAPARECIDO", s.q("nunca mais foi visto"), cx, 900 + 120, rot=-10, esc=0.78)
    q44 = s.q("Quinze de dezembro")
    s.letras("DATA", "15.12.1944", q44, cx, 1900, corpo=180)
    s.etiqueta("ING", ["INGLATERRA"], s.q("Inglaterra"), cx - 330, 2130, rot=-4, sem=5)
    s.etiqueta("GUERRA", ["2ª GUERRA MUNDIAL"], s.q("Segunda Guerra"), cx + 260, 2280, rot=3, sem=6)
    A = (cx - 620, 900 - mh / 2 - 330, cx + 620, 900 + mh / 2 + 120)
    B = (cx - 620, 900 - 80, cx + 620, 900 + mh / 2 + 440)
    Cc = (cx - 620, 1650, cx + 620, 2480)
    rota(s, [(0, A), (qa + 4, B), (q44 - 2, Cc)])
    return s


def seg2():
    s = Seg("s2", 14.0, 23.25, (2400, 2800))
    cx = 1200
    ban = cartao("banda", 1000, 32, fitas=((0.2, -8), (0.8, 7)))
    bw, bh = ban.size
    s.cai("BANDA", ban, 0, cx, 800, rot=2)
    s.etiqueta("NOME", ["GLENN MILLER"], 2, cx, 800 + bh / 2 + 20, rot=-3, sem=7, corpo=(70, 30))
    qm = s.q("In the Mood")
    vd = cartao("vdisc", 560, 33)
    s.cai("VDISC", vd, qm, cx - 280, 1680, rot=-5)
    s.etiqueta("MOOD", ["IN THE MOOD"], qm + 2, cx + 300, 1560, rot=4, sem=8)
    s.etiqueta("SEREN", ["MOONLIGHT SERENADE"], s.q("Moonlight Serenade"), cx + 260, 1760, rot=-3, sem=9)
    qj = s.q("era major")
    s.carimbo("major", "MAJOR - EXÉRCITO EUA", qj, cx, 2150, rot=-5, esc=0.7, corpo=110)
    qt = s.q("tocava para as tropas")
    s.etiqueta("TROPAS", ["SHOWS PARA AS TROPAS"], qt, cx, 2380, rot=2, sem=10)
    A = (cx - 620, 800 - bh / 2 - 100, cx + 620, 800 + bh / 2 + 200)
    B = (cx - 620, 1380, cx + 620, 2050)
    Cc = (cx - 620, 1800, cx + 620, 2560)
    rota(s, [(0, A), (qm - 2, B), (qj + 2, Cc)])
    return s


def seg3():
    s = Seg("s3", 23.25, 34.0, (2400, 2800))
    cx = 1200
    doc = documento("ORDEM", ["DESTINO: PARIS", "MISSÃO: PREPARAR", "SHOW DE NATAL", "BANDA: 60+ MÚSICOS"], 900, 12,
                    corpo=50)
    dw, dh = doc.size
    s.cai("DOC", doc, 0, cx, 760, rot=-2)
    s.circulo("C_PARIS", cx - 70, 760 - dh / 2 + 185, 330, 70, s.q("chegar a Paris"))
    s.circulo("C_NATAL", cx - 100, 760 - dh / 2 + 340, 320, 70, s.q("show de Natal"))
    qp = s.q("o tempo estava péssimo")
    s.letras("NUV", "TEMPO PÉSSIMO", qp, cx, 1500, corpo=120)
    s.carimbo("canc", "VOOS PARADOS", s.q("voos de transporte"), cx, 1760, rot=-8, esc=0.78)
    qc = s.q("pegou carona")
    s.etiqueta("CARONA", ["MILLER PEGA CARONA"], qc, cx, 2150, rot=-3, sem=13, corpo=(64, 30))
    seta = [(cx - 380, 2300), (cx, 2420), (cx + 380, 2300)]
    s.traco("SETA", seta, qc + 2, qc + 14, esp=20, seta=True, suave=True)
    A = (cx - 620, 760 - dh / 2 - 100, cx + 620, 760 + dh / 2 + 100)
    B = (cx - 620, 1300, cx + 620, 1980)
    Cc = (cx - 620, 1950, cx + 620, 2600)
    rota(s, [(0, A), (qp - 2, B), (qc - 2, Cc)])
    return s


def seg4():
    s = Seg("s4", 34.0, 42.5, (2400, 2800))
    cx = 1200
    tor = cartao("torre", 1000, 34, fitas=((0.5, -5),))
    tw, th = tor.size
    s.cai("TORRE", tor, 0, cx, 700, rot=-2)
    s.etiqueta("TWIN", ["TWINWOOD FARM"], s.q("Twinwood Farm"), cx, 700 + th / 2 + 10, rot=3, sem=14, corpo=(66, 30))
    qn = s.q("embarcou num Norseman")
    nor = cartao("norseman", 960, 35, fitas=((0.2, 8), (0.8, -6)))
    nw, nh = nor.size
    s.cai("NOR", nor, qn, cx, 1550, rot=2)
    s.etiqueta("MONO", ["MONOMOTOR PEQUENO"], s.q("um monomotor"), cx + 220, 1550 + nh / 2 - 10, rot=-4, sem=15)
    qt = s.q("com um tenente-coronel")
    s.etiqueta("P1", ["1 TENENTE-CORONEL"], qt, cx - 260, 2280, rot=-3, sem=16)
    s.etiqueta("P2", ["1 PILOTO DE 20 ANOS"], s.q("um piloto"), cx + 220, 2430, rot=3, sem=17)
    s.etiqueta("P3", ["+ GLENN MILLER"], s.q("vinte anos"), cx - 120, 2580, rot=-2, sem=18)
    A = (cx - 620, 700 - th / 2 - 100, cx + 620, 700 + th / 2 + 140)
    B = (cx - 620, 1550 - nh / 2 - 100, cx + 620, 1550 + nh / 2 + 120)
    Cc = (cx - 620, 2120, cx + 620, 2740)
    rota(s, [(0, A), (qn - 2, B), (qt - 2, Cc)])
    return s


def seg5():
    s = Seg("s5", 42.5, 53.5, (2400, 2800))
    cx = 1200
    s.letras("NUVB", "NUVENS BAIXAS", 0, cx, 520, corpo=120)
    qf = s.q("Frio abaixo de zero")
    s.letras("TEMP", "ABAIXO DE 0 °C", qf, cx, 760, corpo=90, cor=CANETA, italico=False)
    can = cartao("canal", 980, 36, fitas=((0.5, -4),))
    cw, ch = can.size
    qd = s.q("O avião decolou")
    s.cai("CANAL", can, qd, cx, 1250, rot=-1)
    s.etiqueta("MANCHA", ["CANAL DA MANCHA"], s.q("Canal da Mancha"), cx - 200, 1250 + ch / 2 + 10, rot=-3, sem=19)
    av = cartao("norseman", 420, 12)
    qs = s.q("e sumiu")
    L = M.Camada("AV5", av, qd + 4, qs + 14, boil="obj", sombra=(8, 16, 0.3), chaves={
        "x": C.k((qd + 4, cx - 560, "lin"), (qs + 4, cx + 250, "lin"), (qs + 14, cx + 330, "segura")),
        "y": C.k((qd + 4, 1180, "lin"), (qs + 14, 980, "segura")),
        "s": C.k((qd + 4, 1.0, "lin"), (qs + 2, 0.8, "io"), (qs + 14, 0.2, "segura")),
        "op": C.k((qd + 4, 1.0, "lin"), (qs + 2, 1.0, "lin"), (qs + 14, 0.0, "segura"))})
    s.add(L)
    s.circulo("C_SUMIU", cx + 300, 980, 200, 140, qs + 6)
    y0 = 1250 + ch / 2 + 260
    s.carimbo("soc", "SEM SOCORRO", s.q("Nenhum pedido"), cx - 230, y0, rot=-6, esc=0.7, raj=False)
    s.carimbo("dest", "SEM DESTROÇOS", s.q("Nenhum destroço"), cx + 200, y0 + 200, rot=5, esc=0.7, raj=False)
    s.carimbo("corpo", "SEM CORPOS", s.q("Nenhum corpo"), cx - 150, y0 + 400, rot=-4, esc=0.7, raj=False)
    s.letras("NADA", "NADA.", s.q("Nada"), cx + 150, y0 + 640, corpo=200, cor=CANETA)
    A = (cx - 620, 300, cx + 620, 900)
    B = (cx - 620, 1250 - ch / 2 - 100, cx + 620, 1250 + ch / 2 + 130)
    Cc = (cx - 620, y0 - 180, cx + 620, y0 + 800)
    rota(s, [(0, A), (qd - 2, B), (s.q("Nenhum pedido") - 2, Cc)])
    return s


def seg6():
    s = Seg("s6", 53.5, 64.75, (2400, 2800))
    cx = 1200
    s.etiqueta("EST", ["AINDA MAIS ESTRANHO"], 0, cx, 420, rot=-3, sem=20, corpo=(80, 30))
    qa = s.q("Batalha das Ardenas")
    doc = documento("16 DEZ 1944", ["COMEÇA A BATALHA", "DAS ARDENAS", "(ÚLTIMA GRANDE OFENSIVA", " ALEMÃ NO OCIDENTE)"],
                    920, 21, corpo=46)
    dw, dh = doc.size
    s.cai("ARD", doc, qa - 4, cx, 900, rot=2)
    q3 = s.q("por três dias")
    s.contador("DIAS", q3, 3, lambda v: f"{int(round(v))} DIAS SEM NINGUÉM SABER", cx, 900 + dh / 2 + 130, corpo=64,
               dur=14, ref="3 DIAS SEM NINGUÉM SABER")
    qn = s.q("véspera de Natal")
    bb = cartao("billboard", 1000, 37, fitas=((0.3, -7), (0.7, 6)))
    bw, bh = bb.size
    s.cai("BILL", bb, s.q("O mundo só soube"), cx, 1700, rot=-2)
    s.carimbo("dez24", "24 DEZ: NOTÍCIA", qn, cx + 160, 1700 + bh / 2 - 40, rot=-7, esc=0.72, corpo=110)
    A = (cx - 620, 300, cx + 620, 900 + dh / 2 + 60)
    B = (cx - 620, 900 - dh / 2 - 40, cx + 620, 900 + dh / 2 + 260)
    Cc = (cx - 620, 1700 - bh / 2 - 100, cx + 620, 1700 + bh / 2 + 120)
    rota(s, [(0, A), (q3 - 2, B), (s.q("O mundo só soube") - 2, Cc)])
    return s


def seg7():
    s = Seg("s7", 64.75, 80.5, (2400, 3000))
    cx = 1200
    s.carimbo("teorias", "TEORIAS", 0, cx, 420, rot=-6, esc=0.75)
    q80 = s.q("Nos anos oitenta")
    s.letras("A80", "ANOS 80", q80, cx, 760, corpo=180)
    s.etiqueta("RAF", ["EX-INTEGRANTE DA RAF", "força aérea britânica"], s.q("força aérea"), cx, 960, rot=-3, sem=22,
               corpo=(54, 34))
    ql = s.q("bombardeiros Lancaster")
    lan = cartao(("lancaster2", "lancaster"), 980, 38, fitas=((0.5, -5),))
    lw, lh = lan.size
    s.cai("LANC", lan, ql, cx, 1550, rot=2)
    s.etiqueta("LANCN", ["BOMBARDEIROS LANCASTER"], ql + 4, cx, 1550 - lh / 2 - 10, rot=-3, sem=30)
    qb = s.q("soltaram as bombas")
    for i in range(4):
        x = cx - 330 + i * 220
        s.traco(f"B{i}", [(x, 1550 + lh / 2 + 40), (x + 20, 1550 + lh / 2 + 380)], qb + i * 2, qb + i * 2 + 10,
                esp=20, seta=True)
    qv = s.q("um aviãozinho")
    av = cartao("norseman", 520, 13)
    s.cai("AV7", av, qv, cx + 40, 1550 + lh / 2 + 560, rot=-3)
    qt = s.q("ser atingido")
    s.add(C.rajada("RAJ7", cx + 40, 1550 + lh / 2 + 560, qt, raio=360, cor=TEMA["rajada"]))
    s.carimbo("t1", "TEORIA 1", qt + 2, cx + 330, 1550 + lh / 2 + 760, rot=-8, esc=0.7, raj=False)
    A = (cx - 620, 250, cx + 620, 1150)
    B = (cx - 620, 1550 - lh / 2 - 100, cx + 620, 1550 + lh / 2 + 200)
    Cc = (cx - 620, 1550 + lh / 2 - 60, cx + 620, 1550 + lh / 2 + 880)
    rota(s, [(0, A), (ql - 2, B), (qb + 6, Cc)])
    return s


def seg8():
    s = Seg("s8", 80.5, 99.75, (2400, 3000))
    cx = 1200
    doc = documento("HORÁRIOS", ["BOMBARDEIROS ......... ?", "NORSEMAN ............ ?", "DIFERENÇA: 1 HORA",
                                 "ROTA: NÃO BATE"], 920, 23, corpo=46)
    dw, dh = doc.size
    s.cai("HOR", doc, 0, cx, 700, rot=-2)
    s.carimbo("naobate", "NÃO BATE", s.q("não batem"), cx + 150, 700, rot=-10, esc=0.7)
    s.circulo("C_HORA", cx - 120, 700 - dh / 2 + 340, 330, 70, s.q("uma hora"))
    s.circulo("C_ROTA", cx - 150, 700 - dh / 2 + 410, 300, 70, s.q("longe da rota"))
    qd = s.q("Dizem até")
    s.etiqueta("PARIS", ["PARIS?"], qd, cx - 250, 1500, rot=-5, sem=24, corpo=(90, 30))
    s.etiqueta("ABAF", ["\"TUDO FOI ABAFADO\""], s.q("tudo foi abafado"), cx + 200, 1700, rot=3, sem=25)
    qc = s.q("Universidade do Colorado")
    s.etiqueta("COL", ["PESQUISA:", "Universidade do Colorado"], qc, cx, 2050, rot=-2, sem=26, corpo=(56, 36))
    s.carimbo("boato", "BOATO", s.q("esse boato"), cx - 200, 1600, rot=-12, esc=0.7)
    s.carimbo("prop", "PROPAGANDA NAZISTA", s.q("propaganda nazista"), cx, 2380, rot=-5, esc=0.7, corpo=110)
    A = (cx - 620, 700 - dh / 2 - 100, cx + 620, 700 + dh / 2 + 140)
    B = (cx - 620, 1300, cx + 620, 1900)
    Cc = (cx - 620, 1850, cx + 620, 2560)
    rota(s, [(0, A), (qd - 2, B), (qc - 2, Cc)])
    return s


def seg9():
    s = Seg("s9", 99.75, 120.25, (2400, 3000))
    cx = 1200
    s.letras("SIMP", "A EXPLICAÇÃO", 0, cx, 380, corpo=100, cor=CANETA, italico=False)
    nor = cartao("norseman", 980, 39, fitas=((0.5, 6),))
    nw, nh = nor.size
    s.cai("NOR9", nor, 2, cx, 900, rot=-2)
    qc = s.q("carburador")
    s.circulo("C_MOTOR", cx + 330, 880, 210, 160, qc - 4)
    s.etiqueta("CARB", ["CARBURADOR", "problema conhecido"], qc, cx + 280, 900 + nh / 2 - 20, rot=4, sem=27,
               corpo=(56, 34))
    q14 = s.q("dois mil e catorze")
    s.letras("A14", "2014", q14, cx - 260, 1700, corpo=230)
    s.contador("ANOS", s.q("mais de quatro anos"), 4, lambda v: f"+{int(round(v))} ANOS DE PESQUISA", cx + 120, 1920,
               corpo=60, dur=12, ref="+4 ANOS DE PESQUISA")
    s.etiqueta("SPR", ["DENNIS SPRAGG", "historiador"], s.q("Dennis Spragg"), cx + 250, 1660, rot=-4, sem=28,
               corpo=(56, 34))
    qg = s.q("o combustível congelou")
    s.carimbo("gelo", "COMBUSTÍVEL CONGELOU", qg, cx, 2250, rot=-6, esc=0.7, corpo=110)
    qm = s.q("o motor parou")
    s.etiqueta("MOT", ["MOTOR PARA"], qm, cx - 280, 2470, rot=-3, sem=29)
    qq = s.q("caiu no mar")
    av = cartao("norseman", 420, 14)
    L = M.Camada("QUEDA", av, qq, 10 ** 6, boil="obj", sombra=(8, 16, 0.3), chaves={
        "x": C.k((qq, cx + 120, "lin"), (qq + 20, cx + 300, "segura")),
        "y": C.k((qq, 2400, "in"), (qq + 20, 2720, "segura")),
        "rot": C.k((qq, -5, "in"), (qq + 20, -35, "segura")),
        "op": C.k((qq, 1.0, "lin"), (qq + 14, 1.0, "lin"), (qq + 22, 0.0, "segura"))})
    s.add(L)
    s.ondas("ONDA9", cx + 300, 2760, qq + 18, s.n, raio=300)
    A = (cx - 620, 250, cx + 620, 900 + nh / 2 + 140)
    B = (cx - 620, 1450, cx + 620, 2050)
    Cc = (cx - 620, 2050, cx + 620, 2860)
    rota(s, [(0, A), (q14 - 2, B), (qg - 2, Cc)])
    return s


def seg10():
    s = Seg("s10", 120.25, DUR, (2400, 2800))
    cx = 1200
    can = cartao("canal", 980, 40, fitas=((0.5, -4),))
    cw, ch = can.size
    s.cai("CAN10", can, 0, cx, 700, rot=1)
    s.carimbo("nunca", "NUNCA RECUPERADO", s.q("ninguém recuperou"), cx, 700, rot=-8, esc=0.76, corpo=110)
    qm = s.q("Um dos músicos")
    mil = cartao("miller", 720, 41, fitas=((0.5, -6),))
    mw, mh = mil.size
    s.cai("MIL10", mil, qm, cx, 1500, rot=-3)
    s.circulo("C_MIL", cx, 1500, 420, 520, s.q("sem deixar rastro"))
    qv = s.q("E você")
    s.letras("GELO", "SÓ O GELO?", qv, cx, 1500 + mh / 2 + 200, corpo=120, cor=CANETA, italico=False)
    s.carimbo("aberto", "CASO ABERTO", s.q("esconde alguma coisa"), cx + 180, 1500 + mh / 2 + 420, rot=-7, esc=0.72)
    A = (cx - 620, 700 - ch / 2 - 120, cx + 620, 700 + ch / 2 + 160)
    B = (cx - 620, 1500 - mh / 2 - 80, cx + 620, 1500 + mh / 2 + 60)
    Cc = (cx - 620, 1500 - 120, cx + 620, 1500 + mh / 2 + 560)
    rota(s, [(0, A), (qm - 2, B), (qv - 2, Cc)])
    return s


SEGS = [seg1, seg2, seg3, seg4, seg5, seg6, seg7, seg8, seg9, seg10]
