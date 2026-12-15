"""ARQUIVO — 65 anos da sentença de Adolf Eichmann (15/12/1961)."""
from kit import *  # noqa: F401,F403


def seg1():
    s = Seg("s1", 0.0, 10.75, (2400, 2800))
    cx = 1200
    sen = cartao("sentenca", 960, 51, fitas=((0.2, -8), (0.8, 7)))
    sw, sh = sen.size
    s.letras("A65", "65 ANOS", 0, cx, 380, corpo=200)
    s.cai("SENT", sen, 2, cx, 960, rot=-2)
    s.carimbo("morte", "PENA DE MORTE", s.q("sentença de morte"), cx + 120, 1000 + sh / 2 - 60, rot=-8, esc=0.76)
    qd = s.q("dez anos escondido")
    s.contador("DEZ", qd, 10, lambda v: f"{int(round(v))} ANOS ESCONDIDO", cx, 1000 + sh / 2 + 300, corpo=72, dur=14,
               ref="10 ANOS ESCONDIDO")
    s.etiqueta("COMUM", ["COMO UM HOMEM COMUM"], s.q("homem comum"), cx, 1000 + sh / 2 + 480, rot=-3, sem=52)
    A = (cx - 620, 230, cx + 620, 1000 + sh / 2 + 60)
    B = (cx - 620, 960, cx + 620, 1000 + sh / 2 + 620)
    rota(s, [(0, A), (qd - 4, B)])
    return s


def seg2():
    s = Seg("s2", 10.75, 19.75, (2400, 2800))
    cx = 1200
    ei = cartao("eich42", 720, 53, fitas=((0.5, -6),))
    ew, eh = ei.size
    s.cai("EICH", ei, 0, cx - 150, 900, rot=-3)
    s.etiqueta("NOME", ["ADOLF EICHMANN"], 2, cx - 150, 900 + eh / 2 + 10, rot=2, sem=54, corpo=(66, 30))
    s.etiqueta("OFIC", ["OFICIAL NAZISTA"], s.q("oficial nazista"), cx + 380, 520, rot=5, sem=55)
    qd = s.q("deportação de milhões")
    doc = documento("DEPORTAÇÕES", ["ORGANIZADAS POR ELE:", "MILHÕES DE JUDEUS", "PARA CAMPOS DE", "EXTERMÍNIO"], 860,
                    56, corpo=46)
    dw, dh = doc.size
    s.cai("DOC", doc, qd, cx, 1800, rot=2)
    qs = s.q("ele sumiu")
    s.carimbo("sumiu", "SUMIU", qs, cx, 1800 + dh / 2 + 120, rot=-8, esc=0.75)
    s.letras("A45", "1945", s.q("a guerra acabou"), cx - 300, 1800 + dh / 2 + 90, corpo=150)
    A = (cx - 620, 400, cx + 620, 900 + eh / 2 + 120)
    B = (cx - 620, 1800 - dh / 2 - 80, cx + 620, 1800 + dh / 2 + 330)
    rota(s, [(0, A), (qd - 2, B)])
    return s


def seg3():
    s = Seg("s3", 19.75, 32.75, (2400, 3000))
    cx = 1200
    s.letras("A50", "1950", 0, cx, 380, corpo=220)
    s.etiqueta("ARG", ["ARGENTINA"], s.q("chegou à Argentina"), cx, 600, rot=-3, sem=57, corpo=(70, 30))
    pas = cartao("passaporte", 820, 58, fitas=((0.5, -5),))
    pw, ph = pas.size
    qn = s.q("com outro nome")
    s.cai("PASS", pas, qn, cx, 700 + ph / 2 + 40, rot=2)
    qk = s.q("Ricardo Klement")
    s.etiqueta("KLE", ["\"RICARDO KLEMENT\""], qk, cx + 140, 700 + ph / 2 + 40, rot=-6, sem=59, corpo=(70, 30))
    s.carimbo("falso", "NOME FALSO", qk + 6, cx - 160, 700 + ph * 0.75, rot=-10, esc=0.72, raj=False)
    y2 = 700 + ph + 260
    s.etiqueta("BA", ["BUENOS AIRES"], s.q("Buenos Aires"), cx - 260, y2, rot=-4, sem=60)
    s.etiqueta("MB", ["OPERÁRIO DA MERCEDES-BENZ"], s.q("fábrica"), cx + 20, y2 + 170, rot=3, sem=61)
    s.etiqueta("OC", ["DISCRETO, DE ÓCULOS"], s.q("Um homem discreto"), cx - 160, y2 + 340, rot=-2, sem=62)
    s.etiqueta("ONI", ["ÔNIBUS TODO DIA"], s.q("pegava ônibus"), cx + 220, y2 + 500, rot=4, sem=63)
    A = (cx - 620, 220, cx + 620, 700 + ph + 60)
    B = (cx - 620, 700 + ph / 2 - 40, cx + 620, 700 + ph + 60)
    Cc = (cx - 620, y2 - 180, cx + 620, y2 + 640)
    rota(s, [(0, A), (qk - 4, B), (s.q("Buenos Aires") - 2, Cc)])
    return s


def seg4():
    s = Seg("s4", 32.75, 49.0, (2400, 3000))
    cx = 1200
    s.letras("A57", "1957", 0, cx, 380, corpo=220)
    bau = cartao("bauer", 640, 64, fitas=((0.5, -6),))
    bw, bh = bau.size
    qb = s.q("um promotor alemão")
    s.cai("BAU", bau, qb, cx - 260, 960, rot=-3)
    s.etiqueta("BAUN", ["FRITZ BAUER", "promotor alemão"], s.q("Fritz Bauer"), cx - 260, 1000 + bh / 2 + 30, rot=2,
               sem=65, corpo=(58, 34))
    qi = s.q("informação secreta")
    doc = documento("PARA: ISRAEL", ["EICHMANN ESTÁ VIVO.", "ESTÁ NA ARGENTINA."], 760, 66, corpo=46)
    dw, dh = doc.size
    s.cai("DOCB", doc, qi, cx + 330, 960, rot=4)
    s.carimbo("sec", "SECRETO", qi + 6, cx + 300, 1050 + dh / 2 + 40, rot=-8, esc=0.7, raj=False)
    s.circulo("C_VIVO", cx + 280, 1050 - dh / 2 + 185, 330, 60, s.q("Eichmann estava vivo"))
    qx = s.q("dificilmente entregaria")
    s.etiqueta("EXT", ["EXTRADIÇÃO?"], qx, cx - 200, 1950, rot=-4, sem=67, corpo=(80, 30))
    s.carimbo("impr", "IMPROVÁVEL", qx + 10, cx + 150, 2100, rot=-9, esc=0.76)
    s.etiqueta("PLANO", ["PLANO: IR BUSCAR"], s.q("por conta própria"), cx, 2380, rot=2, sem=68, corpo=(66, 30))
    A = (cx - 620, 220, cx + 620, 1000 + bh / 2 + 160)
    B = (cx - 620, 1000 - bh / 2 - 80, cx + 620, 1000 + bh / 2 + 200)
    Cc = (cx - 620, 1780, cx + 620, 2520)
    rota(s, [(0, A), (qi - 4, B), (qx - 2, Cc)])
    return s


def seg5():
    s = Seg("s5", 49.0, 59.5, (2400, 2800))
    cx = 1200
    s.etiqueta("MOS", ["AGENTES DO MOSSAD"], 0, cx, 420, rot=-3, sem=69, corpo=(70, 30))
    doc = documento("VIGILÂNCIA", ["ALVO: R. KLEMENT", "LOCAL: RUA GARIBALDI", "SAN FERNANDO", "BUENOS AIRES"], 900,
                    70, corpo=48)
    dw, dh = doc.size
    qv = s.q("vigiaram a casa")
    s.cai("VIG", doc, qv, cx, 960, rot=-2)
    s.circulo("C_GAR", cx - 40, 1000 - dh / 2 + 260, 380, 66, s.q("rua Garibaldi"))
    s.tela("VISOR", visor("ALVO"), qv + 4, s.q("Em maio") - 2)
    qm = s.q("Em maio")
    s.letras("MAIO", "MAIO 1960", qm, cx, 1750, corpo=170)
    s.etiqueta("BUS", ["VOLTANDO DO ÔNIBUS"], s.q("voltava do ônibus"), cx - 200, 1960, rot=-3, sem=71)
    qa = s.q("foi agarrado")
    s.carimbo("capt", "CAPTURADO", qa, cx + 100, 2200, rot=-8, esc=0.75)
    s.etiqueta("CARRO", ["JOGADO NUM CARRO"], s.q("dentro de um carro"), cx + 200, 2440, rot=3, sem=72)
    A = (cx - 620, 300, cx + 620, 1000 + dh / 2 + 80)
    B = (cx - 620, 1550, cx + 620, 2560)
    rota(s, [(0, A), (qm - 2, B)])
    return s


def seg6():
    s = Seg("s6", 59.5, 74.25, (2400, 3000))
    cx = 1200
    s.etiqueta("ESC", ["DIAS ESCONDIDO"], 0, cx, 400, rot=-3, sem=73, corpo=(70, 30))
    qd = s.q("dopado e disfarçado")
    doc = documento("TRIPULAÇÃO", ["NOME: (falso)", "FUNÇÃO: comissário", "OBS: sonolento,", "\"sofreu um acidente\""],
                    880, 74, corpo=46)
    dw, dh = doc.size
    s.cai("TRIP", doc, qd, cx, 900, rot=2)
    s.carimbo("disf", "DISFARCE", qd + 8, cx + 220, 900 + dh / 2 - 40, rot=-9, esc=0.72, raj=False)
    qa = s.q("num avião rumo a Israel")
    y = 900 + dh / 2 + 260
    s.etiqueta("BAIR", ["BUENOS AIRES"], qa, cx - 250, y, rot=-3, sem=75)
    s.etiqueta("ISR", ["ISRAEL"], qa + 10, cx + 260, y + 220, rot=3, sem=76, corpo=(70, 30))
    s.traco("ROTA", [(cx - 330, y + 70), (cx - 60, y + 220), (cx + 120, y + 220)], qa + 2, qa + 16, esp=22, seta=True,
            suave=True, tracejado=(34, 22))
    qb = s.q("David Ben-Gurion")
    bg = cartao("bengurion", 700, 77, fitas=((0.5, -5),))
    gw, gh = bg.size
    s.cai("BG", bg, qb, cx, 1900 + gh / 2 - 200, rot=-2)
    s.etiqueta("BGN", ["DAVID BEN-GURION", "primeiro-ministro"], qb + 4, cx + 200, 1900 + gh - 220, rot=3, sem=78,
               corpo=(56, 34))
    s.carimbo("preso", "PRESO EM ISRAEL", s.q("Eichmann estava preso"), cx, 1900 + gh / 2, rot=-8, esc=0.76)
    A = (cx - 620, 250, cx + 620, 900 + dh / 2 + 120)
    B = (cx - 620, 900, cx + 620, y + 380)
    Cc = (cx - 620, 1650, cx + 620, 1900 + gh - 80)
    rota(s, [(0, A), (qa - 2, B), (qb - 2, Cc)])
    return s


def seg7():
    s = Seg("s7", 74.25, 86.75, (2400, 3000))
    cx = 1200
    s.letras("A61", "ABRIL 1961", 0, cx, 380, corpo=170)
    jul = cartao("julgamento", 760, 79, fitas=((0.5, -6),))
    jw, jh = jul.size
    s.cai("JUL", jul, 2, cx - 200, 600 + jh / 2, rot=-2)
    s.etiqueta("JER", ["JERUSALÉM"], s.q("em Jerusalém"), cx + 330, 700, rot=5, sem=80, corpo=(66, 30))
    qt = s.q("primeiro julgamento televisionado")
    s.carimbo("tv", "1º JULGAMENTO NA TV", qt, cx, 600 + jh + 60, rot=-6, esc=0.7, corpo=110)
    qc = s.q("cabine de vidro")
    nt = documento("SEGURANÇA", ["RÉU: A. EICHMANN", "LOCAL: CABINE DE VIDRO", "MOTIVO: EVITAR", "UM ATENTADO"], 900, 81, corpo=48)
    nw, nh = nt.size
    s.cai("NOT", nt, qc - 4, cx, 1900 + nh / 2 - 100, rot=2)
    s.etiqueta("VID", ["CABINE DE VIDRO"], qc + 2, cx - 200, 1900 - 160, rot=-4, sem=82, corpo=(66, 30))
    s.etiqueta("ATE", ["PROTEÇÃO CONTRA ATENTADO"], s.q("possível atentado"), cx + 100, 1900 + nh + 30, rot=3,
               sem=83)
    A = (cx - 620, 220, cx + 620, 600 + jh + 200)
    B = (cx - 620, 1650, cx + 620, 1900 + nh + 180)
    rota(s, [(0, A), (qc - 6, B)])
    return s


def seg8():
    s = Seg("s8", 86.75, 100.25, (2400, 3000))
    cx = 1200
    tes = documento("JERUSALÉM, 1961", ["SOBREVIVENTES", "CONTAM, DIANTE", "DAS CÂMERAS,", "O QUE VIVERAM."], 600, 84, corpo=44)
    tw, th = tes.size
    s.cai("TES", tes, 0, cx - 250, 300 + th / 2, rot=-2)
    s.etiqueta("SOB", ["SOBREVIVENTES", "testemunham"], 4, cx + 330, 500, rot=4, sem=85, corpo=(58, 34))
    qc = s.q("diante das câmeras")
    s.ondas("OND", cx + 100, 300 + th / 2, qc, s.q("E a defesa") + 4, raio=560)
    s.etiqueta("PRI", ["O MUNDO OUVE", "pela primeira vez"], s.q("Muita gente"), cx + 300, 300 + th - 200, rot=-3,
               sem=86, corpo=(56, 34))
    qd = s.q("E a defesa")
    doc = documento("A DEFESA", ["\"SÓ UMA PEQUENA", " ENGRENAGEM\"", "", "\"SÓ CUMPRIA ORDENS\""], 900, 87, corpo=50)
    dw, dh = doc.size
    s.cai("DEF", doc, qd, cx, 300 + th + 340 + dh / 2, rot=-2)
    s.circulo("C_ORD", cx, 300 + th + 340 + dh / 2 + 110, 420, 80, s.q("cumpria ordens"))
    A = (cx - 620, 200, cx + 620, 300 + th + 80)
    B = (cx - 620, 300 + th + 180, cx + 620, 300 + th + 500 + dh)
    rota(s, [(0, A), (qd - 2, B)])
    return s


def seg9():
    s = Seg("s9", 100.25, 117.5, (2400, 3200))
    cx = 1200
    s.carimbo("rej", "REJEITADO", 0, cx, 380, rot=-6, esc=0.7)
    s.contador("ACUS", s.q("quinze acusações"), 15, lambda v: f"CULPADO: {int(round(v))} ACUSAÇÕES", cx, 620,
               corpo=72, dur=14, ref="CULPADO: 15 ACUSAÇÕES")
    q15 = s.q("E em quinze de dezembro")
    sen = cartao("sentenca", 960, 88, fitas=((0.3, -6), (0.7, 7)))
    sw, sh = sen.size
    s.cai("SEN9", sen, q15, cx, 1000 + sh / 2, rot=2)
    s.letras("DATA", "15.12.1961", q15 + 6, cx, 1000 - 90, corpo=160, cor=CANETA)
    s.carimbo("morte9", "PENA DE MORTE", s.q("recebeu a pena"), cx + 100, 1000 + sh - 80, rot=-8, esc=0.76)
    q62 = s.q("Em mil novecentos e sessenta e dois")
    ra = cartao(("ramle", "julgamento"), 600, 89, fitas=((0.5, -5),))
    rw, rh = ra.size
    y3 = 1000 + sh + 200
    s.cai("RAM", ra, q62, cx - 230, y3 + rh / 2, rot=-3)
    s.letras("A62", "1962", q62 + 4, cx + 340, y3 + 120, corpo=170)
    s.etiqueta("ENF", ["ENFORCADO"], s.q("foi enforcado"), cx + 330, y3 + 330, rot=4, sem=90)
    qm = s.q("jogadas no mar")
    s.etiqueta("CIN", ["CINZAS NO MAR"], qm, cx + 300, y3 + 560, rot=-3, sem=91)
    s.ondas("MAR", cx + 300, y3 + 760, qm + 2, s.n, raio=320)
    A = (cx - 620, 220, cx + 620, 760)
    B = (cx - 620, 860, cx + 620, 1000 + sh + 60)
    Cc = (cx - 620, y3 - 60, cx + 620, y3 + rh + 80)
    rota(s, [(0, A), (q15 - 4, B), (q62 - 2, Cc)])
    return s


def seg10():
    s = Seg("s10", 117.5, DUR, (2400, 2800))
    cx = 1200
    ei = cartao("eich42", 680, 92, fitas=((0.5, -6),))
    ew, eh = ei.size
    s.cai("E10", ei, 0, cx, 400 + eh / 2, rot=-3)
    s.xis("X10", cx, 400 + eh / 2, ew * 0.7, eh * 0.7, s.q("tentando desaparecer"))
    qp = s.q("uma pergunta")
    s.letras("PERG", "CUMPRIR ORDENS", qp, cx, 400 + eh + 220, corpo=100, cor=CANETA, italico=False)
    s.letras("DESC", "DESCULPA?", s.q("desculpar"), cx, 400 + eh + 420, corpo=170, cor=CANETA, italico=False)
    s.carimbo("com", "COMENTE", s.q("Comenta aqui"), cx + 200, 400 + eh + 620, rot=-8, esc=0.7, raj=False)
    A = (cx - 620, 280, cx + 620, 400 + eh + 120)
    B = (cx - 620, 400 + eh - 200, cx + 620, 400 + eh + 760)
    rota(s, [(0, A), (qp - 2, B)])
    return s


SEGS = [seg1, seg2, seg3, seg4, seg5, seg6, seg7, seg8, seg9, seg10]
