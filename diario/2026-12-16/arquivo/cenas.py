"""ARQUIVO — 82 anos da Batalha das Ardenas (16/12/1944) e a Operação Greif."""
from kit import *  # noqa: F401,F403

CX = 1200


def seg1():
    s = Seg("s1", 0.0, 9.25, (2400, 2800))
    cy = 1150
    fw, fh = abertura(s, "medico", ["ALEMÃES", "DISFARÇADOS"], CX, cy, selo="1944", larg=900)
    qd = s.q("dezesseis de dezembro")
    s.letras("DATA", "16.12.1944", qd, CX, cy + fh / 2 + 200, corpo=200)
    s.etiqueta("82", ["HÁ 82 ANOS"], s.q("Há oitenta e dois anos"), CX + 240, cy + fh / 2 - 40, rot=4, sem=7,
               corpo=(70, 30))
    A = gancho_cam(CX, cy, fw, fh)
    B = (CX - 600, cy + fh / 2 - 380, CX + 600, cy + fh / 2 + 380)
    rota(s, [(0, A), (s.q("Há oitenta e dois anos"), B)])
    return s


def seg2():
    s = Seg("s2", 9.25, 20.75, (2400, 3200))
    y1 = 760
    fl = cartao("floresta", 1000, 21, fitas=((0.3, -7), (0.7, 6)))
    w1, h1 = fl.size
    s.cai("FLOR", fl, 0, CX, y1, rot=-2)
    s.etiqueta("ULT", ["ÚLTIMO GRANDE ATAQUE"], 4, CX - 100, y1 - h1 / 2 - 40, rot=-3, sem=22, corpo=(58, 30))
    s.carimbo("ard", "ARDENAS", s.q("Batalha das Ardenas"), CX + 200, y1 + h1 / 2 + 20, rot=-7, esc=0.75)
    y2 = 1950
    tq = cartao("tanque_bastogne", 640, 23, fitas=((0.5, -5),))
    w2, h2 = tq.size
    qa = s.q("Duzentos e cinquenta mil")
    s.cai("TANQ", tq, qa - 2, CX - 250, y2, rot=2)
    s.contador("AL", qa, 250000, lambda v: f"{int(v):,}".replace(",", "."), CX + 300, y2 - 300, corpo=96, dur=14,
               ref="250.000")
    s.etiqueta("ALE", ["ALEMÃES"], qa + 8, CX + 300, y2 - 180, rot=3, sem=24, corpo=(56, 30))
    s.etiqueta("BEL", ["BÉLGICA"], s.q("na Bélgica"), CX - 250, y2 - h2 / 2 - 30, rot=-4, sem=25, corpo=(60, 30))
    qc = s.q("contra oitenta mil")
    s.etiqueta("VS", ["CONTRA"], qc, CX + 300, y2 - 40, rot=-2, sem=26, corpo=(50, 30))
    s.contador("US", qc + 4, 80000, lambda v: f"{int(v):,}".replace(",", "."), CX + 300, y2 + 100, corpo=96,
               dur=14, ref="80.000")
    s.etiqueta("AME", ["AMERICANOS"], qc + 12, CX + 300, y2 + 220, rot=-3, sem=27, corpo=(56, 30))
    A = (CX - 600, y1 - h1 / 2 - 160, CX + 600, y1 + h1 / 2 + 160)
    B = (CX - 600, y2 - h2 / 2 - 140, CX + 600, y2 + h2 / 2 + 100)
    rota(s, [(0, A), (qa - 6, B)])
    s.trans.append(M.Transicao(qa - 8, qa, "rasgo"))
    return s


def seg3():
    s = Seg("s3", 20.75, 30.0, (2400, 3000))
    y1 = 780
    ne = cartao("neblina", 980, 31, fitas=((0.3, -7), (0.7, 6)))
    w1, h1 = ne.size
    s.cai("NEB", ne, 0, CX, y1, rot=2)
    s.etiqueta("NEBL", ["NEBLINA"], 2, CX - 220, y1 - h1 / 2 - 30, rot=-4, sem=32, corpo=(66, 30))
    qv = s.q("não conseguiam voar")
    s.carimbo("sav", "SEM AVIÕES", qv, CX + 150, y1 + h1 / 2 - 10, rot=-7, esc=0.72)
    y2 = 1950
    qp = s.q("Mas o pior")
    s.letras("ATR", "ATRÁS DAS LINHAS", qp, CX, y2 - 420, corpo=80, cor=CANETA, italico=False)
    s.som("subida", qp, -5)
    qg = s.q("Operação Greif")
    doc = documento("OPERAÇÃO GREIF", ["dez. 1944", "comandos infiltrados", "atrás das linhas"], 860, 33, corpo=50)
    dw, dh = doc.size
    s.cai("DOC", doc, qp + 10, CX, y2, rot=-2)
    s.carimbo("secr", "SECRETO", qg + 8, CX + 240, y2 - dh / 2 + 30, rot=-9, esc=0.6)
    s.etiqueta("SKO", ["comandada por OTTO SKORZENY"], s.q("Otto Skorzeny"), CX, y2 + dh / 2 + 40, rot=3, sem=34,
               corpo=(52, 30))
    A = (CX - 600, y1 - h1 / 2 - 140, CX + 600, y1 + h1 / 2 + 140)
    B = (CX - 600, y2 - 560, CX + 600, y2 + dh / 2 + 140)
    rota(s, [(0, A), (qp - 4, B)])
    s.trans.append(M.Transicao(qp - 8, qp, "empurra", direcao=(0, -1)))
    return s


def placa(txt, larg=520, sem=5):
    alt = 150
    im = PC.textura_papel(larg, alt, (236, 226, 200), sem)
    d = ImageDraw.Draw(im)
    d.polygon([(10, 10), (larg - 70, 10), (larg - 10, alt / 2), (larg - 70, alt - 10), (10, alt - 10)],
              fill=(52, 70, 52, 255))
    f = fonte("ArchivoBlack-Regular.ttf", 58)
    d.text((40, alt / 2 - 36), txt, font=f, fill=(236, 226, 200, 255))
    return PC.rasgar(im, amp=2, passo=16, semente=sem)


def seg4():
    s = Seg("s4", 30.0, 40.75, (2400, 3000))
    y1 = 760
    dv = cartao("div28", 940, 41, fitas=((0.3, -7), (0.7, 6)))
    w1, h1 = dv.size
    s.cai("DIV", dv, 0, CX, y1, rot=-1)
    s.etiqueta("UNI", ["UNIFORMES E JIPES", "AMERICANOS"], s.q("uniformes"), CX - 120, y1 + h1 / 2 + 20, rot=-3,
               sem=42, corpo=(56, 44))
    s.carimbo("disf", "DISFARCE", s.q("jipes americanos"), CX + 260, y1 - h1 / 2 + 40, rot=-8, esc=0.6)
    y2 = 1950
    qp = s.q("trocavam placas")
    pl = placa("BASTOGNE", 560, 43)
    s.add(C.cai("PL1", pl, qp, CX - 250, y2 - 360, rot=-4, **ET))
    s.add(C.cai("PL2", placa("<- ERRADO", 560, 44), qp + 10, CX - 230, y2 - 230, rot=5, **ET))
    qt = s.q("linhas de telefone")
    s.traco("FIO", [(CX + 80, y2 - 380), (CX + 300, y2 - 340), (CX + 560, y2 - 380)], qt - 6, qt + 2, esp=12,
            cor=(52, 44, 36))
    s.xis("CORTE", CX + 320, y2 - 350, 120, 120, qt + 4, esp=20)
    s.etiqueta("TEL", ["CORTAVAM FIOS"], qt + 6, CX + 320, y2 - 200, rot=3, sem=45, corpo=(50, 30))
    qo = s.q("ordens falsas")
    doc = documento("ORDEM", ["Avançar pela", "estrada norte."], 640, 46, corpo=50)
    dw, dh = doc.size
    s.cai("ORD", doc, qo - 2, CX - 200, y2 + 120, rot=-3)
    s.carimbo("falsa", "FALSA", qo + 4, CX - 120, y2 + 160, rot=-12, esc=0.7)
    qr = s.q("regimento inteiro")
    s.traco("ROTA", [(CX + 260, y2 + 400), (CX + 330, y2 + 150), (CX + 480, y2 + 60), (CX + 440, y2 - 60)], qr,
            qr + 14, esp=20, seta=True)
    s.carimbo("errado", "LADO ERRADO", s.q("lado errado"), CX + 220, y2 + 420, rot=-6, esc=0.6)
    A = (CX - 600, y1 - h1 / 2 - 140, CX + 600, y1 + h1 / 2 + 200)
    B = (CX - 600, y2 - 520, CX + 600, y2 + 520)
    rota(s, [(0, A), (qp - 4, B)])
    return s


def seg5():
    s = Seg("s5", 40.75, 52.25, (2400, 3000))
    y1 = 700
    q2 = 0
    s.contador("VOL", q2, 2000, lambda v: f"{int(v):,} VOLUNTÁRIOS".replace(",", "."), CX, y1 - 160, corpo=84,
               dur=14, ref="2.000 VOLUNTÁRIOS")
    q10 = s.q("só dez")
    s.contador("DEZ", q10, 10, lambda v: f"SÓ {int(round(v))}", CX - 120, y1 + 60, corpo=150, dur=12, ref="SÓ 10")
    s.etiqueta("ING", ["FALAVAM INGLÊS", "FLUENTE"], q10 + 10, CX + 120, y1 + 260, rot=3, sem=51, corpo=(56, 44))
    y2 = 1900
    tr = cartao("trincheira", 940, 52, fitas=((0.3, -7), (0.7, 6)))
    w2, h2 = tr.size
    qp = s.q("A paranoia")
    s.cai("TRI", tr, qp - 2, CX, y2 - 120, rot=2)
    s.carimbo("par", "PARANOIA", qp + 4, CX + 200, y2 - 120 - h2 / 2 + 40, rot=-8, esc=0.72)
    s.som("grave", qp + 4, -4)
    qc = s.q("postos de controle")
    s.etiqueta("POS", ["POSTO DE CONTROLE"], qc, CX - 100, y2 - 120 + h2 / 2 + 10, rot=-3, sem=53, corpo=(70, 30))
    qb = s.q("beisebol")
    s.etiqueta("BEI", ["BEISEBOL?"], qb, CX - 200, y2 - 120 + h2 / 2 + 180, rot=4, sem=54, corpo=(84, 30))
    s.etiqueta("CUL", ["CULTURA AMERICANA?"], s.q("cultura americana"), CX + 80, y2 - 120 + h2 / 2 + 350,
               rot=-3, sem=55, corpo=(70, 30))
    A = (CX - 600, y1 - 340, CX + 600, y1 + 440)
    B = (CX - 600, y2 - 120 - h2 / 2 - 120, CX + 600, y2 - 120 + h2 / 2 + 120)
    B2 = (CX - 600, y2 - 120, CX + 600, y2 - 120 + h2 / 2 + 400)
    rota(s, [(0, A), (qp - 6, B), (qc - 2, B2)])
    s.trans.append(M.Transicao(qp - 8, qp, "rasgo"))
    return s


def seg6():
    s = Seg("s6", 52.25, 65.75, (2400, 3200))
    y1 = 760
    doc = documento("DETIDO NO POSTO", ["Gen. OMAR BRADLEY", "comandante americano"], 900, 61, corpo=58)
    dw, dh = doc.size
    s.cai("FICHA", doc, 0, CX, y1 - 120, rot=-2)
    s.carimbo("det", "DETIDO", s.q("foi detido"), CX + 220, y1 - 120 + dh / 2 - 10, rot=-9, esc=0.72)
    qi = s.q("capital de Illinois")
    s.etiqueta("ILL", ["CAPITAL DE ILLINOIS?"], qi, CX, y1 + 330, rot=-3, sem=62, corpo=(76, 30))
    qs = s.q("Springfield")
    s.etiqueta("SPR", ["SPRINGFIELD"], qs, CX - 240, y1 + 520, rot=3, sem=63, corpo=(72, 30))
    s.circulo("CSP", CX - 260, y1 + 520, 270, 80, qs + 4)
    s.etiqueta("CERTO", ["(CERTO!)"], qs + 10, CX - 240, y1 + 650, rot=-2, sem=64, corpo=(56, 30))
    qch = s.q("O soldado achava")
    s.etiqueta("CHI", ["CHICAGO"], qch, CX + 280, y1 + 520, rot=-4, sem=65, corpo=(72, 30))
    s.xis("XCH", CX + 280, y1 + 520, 340, 100, qch + 14, esp=20)
    y2 = 2400
    qe = s.q("matar Eisenhower")
    s.etiqueta("PLANO", ["PLANO PARA MATAR", "EISENHOWER?"], qe - 4, CX, y2 - 260, rot=-3, sem=66, corpo=(70, 56))
    s.carimbo("boato", "BOATO", s.q("Boatos") + 2, CX + 300, y2 - 470, rot=-10, esc=0.6)
    qq = s.q("sair do quartel-general")
    s.etiqueta("QG", ["GENERAIS NO QG"], qq, CX, y2 + 60, rot=2, sem=67, corpo=(76, 30))
    s.som("relogio", qq, -6)
    A = (CX - 600, y1 - 120 - dh / 2 - 140, CX + 600, y1 - 120 + dh / 2 + 160)
    B = (CX - 560, y1 + 180, CX + 560, y1 + 760)
    Cc = (CX - 560, y2 - 560, CX + 560, y2 + 220)
    rota(s, [(0, A), (qi - 4, B), (s.q("Boatos") - 4, Cc)])
    return s


def seg7():
    s = Seg("s7", 65.75, DUR, (2400, 3200))
    y1 = 760
    s.contador("C3", 0, 3, lambda v: f"{int(round(v))} COMANDOS", CX, y1 - 300, corpo=130, dur=10, ref="3 COMANDOS")
    s.etiqueta("CAP", ["CAPTURADOS"], s.q("capturados"), CX - 200, y1 - 120, rot=-4, sem=71, corpo=(66, 30))
    s.carimbo("esp", "FUZILADOS COMO ESPIÕES", s.q("fuzilados"), CX, y1 + 80, rot=-6, esc=0.56, corpo=96)
    s.som("grave", s.q("fuzilados"), -3)
    y2 = 1800
    tq = cartao("tanque_us", 980, 72, fitas=((0.3, -7), (0.7, 6)))
    w2, h2 = tq.size
    qb = s.q("E a batalha")
    s.cai("TQ", tq, qb - 2, CX, y2, rot=-2)
    s.etiqueta("MES", ["+ DE 1 MÊS"], s.q("Durou mais de um mês"), CX - 230, y2 - h2 / 2 - 30, rot=-4, sem=73,
               corpo=(70, 30))
    s.carimbo("maior", "A MAIOR DO OCIDENTE", s.q("a maior"), CX + 60, y2 + h2 / 2 - 20, rot=-6, esc=0.58,
              corpo=96)
    qt = s.q("Você teria passado")
    s.letras("TESTE", "PASSARIA NO TESTE?", qt, CX, y2 + h2 / 2 + 260, corpo=72, cor=CANETA, italico=False)
    A = (CX - 600, y1 - 480, CX + 600, y1 + 300)
    B = (CX - 600, y2 - h2 / 2 - 140, CX + 600, y2 + h2 / 2 + 140)
    B2 = (CX - 600, y2 - 60, CX + 600, y2 + h2 / 2 + 420)
    rota(s, [(0, A), (qb - 6, B), (qt - 2, B2)])
    s.trans.append(M.Transicao(qb - 8, qb, "empurra", direcao=(-1, 0)))
    return s


SEGS = [seg1, seg2, seg3, seg4, seg5, seg6, seg7]
