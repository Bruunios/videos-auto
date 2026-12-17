"""ARQUIVO — 123 anos do voo dos irmãos Wright (17/12/1903) x Santos Dumont e o 14-Bis (1906)."""
from kit import *  # noqa: F401,F403

CX = 1200


def seg1():
    s = Seg("s1", 0.0, 9.0, (2400, 2800))
    cy = 1150
    fw, fh = abertura(s, "primeiro_voo", ["QUEM CRIOU", "O AVIÃO?"], CX, cy, selo="EUA x BR", larg=1000)
    qd = s.q("Dezessete de dezembro")
    s.letras("ANO", "17/12/1903", qd, CX, cy + fh / 2 + 200, corpo=170)
    qk = s.q("Kitty Hawk")
    s.etiqueta("KH", ["KITTY HAWK, EUA"], qk, CX + 160, cy + fh / 2 + 380, rot=4, sem=7, corpo=(66, 30))
    A = gancho_cam(CX, cy, fw, fh)
    B = (CX - 600, cy - 60, CX + 600, cy + fh / 2 + 520)
    rota(s, [(0, A), (qd - 2, B)])
    return s


def seg2():
    s = Seg("s2", 9.0, 15.0, (2400, 2800))
    y1 = 900
    fl = cartao("flyer_museu", 1000, 21, fitas=((0.3, -8), (0.7, 6)))
    w, h = fl.size
    s.cai("FLY", fl, 0, CX, y1, rot=-2)
    s.etiqueta("IW", ["IRMÃOS WRIGHT"], 0, CX - 180, y1 - h / 2 - 40, rot=-4, sem=22, corpo=(66, 30))
    s.etiqueta("FL", ["O FLYER"], s.q("o Flyer"), CX + 260, y1 - h / 2 - 30, rot=4, sem=23, corpo=(60, 30))
    q12 = s.q("doze segundos")
    s.contador("S12", q12, 12, lambda v: f"{int(round(v))} SEGUNDOS", CX - 200, y1 + h / 2 + 90, corpo=84, dur=12,
               ref="12 SEGUNDOS")
    s.som("relogio", q12, -6)
    q37 = s.q("trinta e sete metros")
    s.contador("M37", q37, 37, lambda v: f"{int(round(v))} METROS", CX + 220, y1 + h / 2 + 230, corpo=84, dur=12,
               ref="37 METROS")
    A = (CX - 600, y1 - h / 2 - 160, CX + 600, y1 + h / 2 + 120)
    B = (CX - 600, y1 - 60, CX + 600, y1 + h / 2 + 360)
    rota(s, [(0, A), (q12 - 4, B)])
    return s


def seg3():
    s = Seg("s3", 15.0, 22.25, (2400, 2800))
    y1 = 900
    pv = cartao("primeiro_voo", 1000, 31, fitas=((0.5, -5),))
    w, h = pv.size
    s.cai("PV", pv, 0, CX, y1, rot=2)
    qn = s.q("quase ninguém viu")
    s.carimbo("ning", "QUASE NINGUÉM VIU", qn, CX, y1 - h / 2 + 60, rot=-6, esc=0.55, corpo=110)
    qt = s.q("poucas testemunhas")
    s.circulo("CT", CX + 330, y1 + 30, 90, 150, qt)
    s.etiqueta("TEST", ["POUCAS TESTEMUNHAS"], qt + 4, CX + 120, y1 + h / 2 + 30, rot=3, sem=32, corpo=(56, 30))
    qm = s.q("nenhuma multidão")
    s.etiqueta("MULT", ["SEM PÚBLICO"], qm, CX - 260, y1 + h / 2 + 170, rot=-3, sem=33, corpo=(56, 30))
    qr = s.q("sobre um trilho")
    s.traco("TRI", [(CX - 480, y1 + 200), (CX - 60, y1 + 120)], qr - 6, qr + 6, esp=22, seta=True)
    s.etiqueta("TR", ["TRILHO"], qr, CX - 300, y1 + 260, rot=-5, sem=34, corpo=(64, 30))
    A = (CX - 600, y1 - h / 2 - 120, CX + 600, y1 + h / 2 + 120)
    B = (CX - 600, y1 - 160, CX + 600, y1 + h / 2 + 300)
    rota(s, [(0, A), (qt - 4, B)])
    return s


def seg4():
    s = Seg("s4", 22.25, 29.5, (2400, 2800))
    y1 = 900
    doc = documento("IRMÃOS WRIGHT", ["voos longe do público", "sem demonstrações", "1ª exibição aberta:"],
                    880, 41, corpo=52)
    dw, dh = doc.size
    s.cai("DOC", doc, 0, CX, y1, rot=-2)
    s.carimbo("sig", "SIGILO", s.q("longe do público"), CX + 200, y1 + dh / 2 + 30, rot=-9, esc=0.6)
    q08 = s.q("mil novecentos e oito")
    s.letras("A08", "1908", q08, CX, y1 + dh / 2 + 200, corpo=280, cor=CANETA)
    s.som("grave", q08, -6)
    A = (CX - 600, y1 - dh / 2 - 160, CX + 600, y1 + dh / 2 + 120)
    B = (CX - 600, y1 - 100, CX + 600, y1 + dh / 2 + 420)
    rota(s, [(0, A), (q08 - 6, B)])
    return s


def seg5():
    s = Seg("s5", 29.5, 41.0, (2400, 3200))
    y1 = 820
    pa = cartao("paris1900", 820, 51, fitas=((0.3, -7), (0.7, 6)))
    pw, ph = pa.size
    s.cai("PAR", pa, 0, CX - 120, y1, rot=-2)
    s.etiqueta("PARIS", ["PARIS"], s.q("em Paris"), CX + 330, y1 - ph / 2 + 40, rot=5, sem=52, corpo=(80, 30))
    qb = s.q("um brasileiro")
    ps = cartao("passaporte", 520, 53, fitas=((0.5, 6),))
    sw, sh = ps.size
    s.cai("PASS", ps, qb, CX + 330, y1 + 200, rot=5)
    s.etiqueta("BR", ["UM BRASILEIRO"], qb + 6, CX + 300, y1 + 200 + sh / 2 + 10, rot=-3, sem=54, corpo=(56, 30))
    y2 = 2250
    q06 = s.q("Vinte e três de outubro")
    s.letras("A06", "23/10/1906", q06, CX, y2 - 560, corpo=160)
    bi = cartao("bis_replica", 1000, 55, fitas=((0.3, -6), (0.7, 6)))
    bw, bh = bi.size
    qa = s.q("Alberto Santos Dumont")
    s.cai("BIS", bi, qa, CX, y2, rot=2)
    s.etiqueta("SD", ["SANTOS DUMONT"], qa + 4, CX - 200, y2 - bh / 2 - 30, rot=-4, sem=56, corpo=(62, 30))
    q14 = s.q("Quatorze-Bis")
    s.carimbo("bis", "14-BIS", q14, CX + 260, y2 + bh / 2 - 60, rot=-8, esc=0.7)
    qg = s.q("Bagatelle")
    s.etiqueta("BAG", ["CAMPO DE BAGATELLE"], qg, CX - 120, y2 + bh / 2 + 60, rot=3, sem=57, corpo=(54, 30))
    A = (CX - 620, y1 - ph / 2 - 100, CX + 620, y1 + ph / 2 + 160)
    B = (CX - 600, y2 - 680, CX + 600, y2 + bh / 2 + 160)
    rota(s, [(0, A), (q06 - 4, B)])
    s.trans.append(M.Transicao(q06 - 8, q06, "empurra", direcao=(0, -1)))
    return s


def seg6():
    s = Seg("s6", 41.0, 50.25, (2400, 2800))
    y1 = 900
    bi = cartao("bis_replica", 1000, 61, fitas=((0.5, -5),))
    w, h = bi.size
    s.cai("BIS6", bi, 0, CX, y1, rot=-2)
    for i, (fr, t, dx, dy) in enumerate([("Sem trilho", "SEM TRILHO", -260, -h / 2 - 40),
                                         ("sem catapulta", "SEM CATAPULTA", 230, -h / 2 + 50),
                                         ("próprias rodas", "COM AS PRÓPRIAS RODAS", 0, h / 2 + 30)]):
        s.etiqueta(f"E{i}", [t], s.q(fr), CX + dx, y1 + dy, rot=(-4, 3, -2)[i], sem=62 + i, corpo=(56, 30))
    qm = s.q("diante de uma multidão")
    s.carimbo("pub", "EM PÚBLICO", qm, CX - 140, y1 + h / 2 + 210, rot=-6, esc=0.62)
    qj = s.q("juízes do Aeroclube")
    s.etiqueta("JZ", ["JUÍZES DO AEROCLUBE"], qj, CX + 120, y1 + h / 2 + 380, rot=3, sem=66, corpo=(52, 30))
    q60 = s.q("Sessenta metros")
    s.contador("M60", q60, 60, lambda v: f"{int(round(v))} METROS", CX, y1 + h / 2 + 540, corpo=96, dur=12,
               ref="60 METROS")
    A = (CX - 600, y1 - h / 2 - 160, CX + 600, y1 + h / 2 + 120)
    B = (CX - 600, y1, CX + 600, y1 + h / 2 + 640)
    rota(s, [(0, A), (qm - 4, B)])
    return s


def seg7():
    s = Seg("s7", 50.25, 59.25, (2400, 2800))
    y1 = 900
    q3 = s.q("Menos de três semanas")
    s.etiqueta("3S", ["< 3 SEMANAS DEPOIS"], 0, CX, y1 - 420, rot=-3, sem=71, corpo=(60, 30))
    q220 = s.q("duzentos e vinte metros")
    s.contador("M220", q220, 220, lambda v: f"{int(round(v))} METROS", CX, y1 - 230, corpo=120, dur=14,
               ref="220 METROS")
    s.traco("VOO", [(CX - 520, y1 - 60), (CX - 100, y1 - 140), (CX + 300, y1 - 120), (CX + 540, y1 - 180)],
            q220, q220 + 16, esp=24, seta=True, suave=True)
    qr = s.q("primeiro recorde")
    doc = documento("RECORDE MUNDIAL", ["1º recorde de aviação", "reconhecido pela FAI", "Paris, 1906"], 860, 72,
                    corpo=52)
    dw, dh = doc.size
    s.cai("REC", doc, qr - 2, CX, y1 + 260, rot=2)
    s.carimbo("1o", "1º RECORDE", qr + 8, CX + 220, y1 + 300, rot=-8, esc=0.65)
    s.som("subida", max(0, qr - 14), -6)
    A = (CX - 600, y1 - 560, CX + 600, y1 + 60)
    B = (CX - 600, y1 - 120, CX + 600, y1 + 260 + dh / 2 + 120)
    rota(s, [(0, A), (qr - 6, B)])
    return s


def seg8():
    s = Seg("s8", 59.25, 66.0, (2400, 2800))
    y1 = 900
    pv = cartao("primeiro_voo", 540, 81, fitas=((0.5, -5),))
    bi = cartao("bis_replica", 540, 82, fitas=((0.5, 5),))
    pw, ph = pv.size
    s.cai("L", pv, 0, CX - 285, y1, rot=-3)
    s.etiqueta("EUA", ["EUA", "voou primeiro"], s.q("quem voou primeiro"), CX - 285, y1 + ph / 2 + 70, rot=-3, sem=83,
               corpo=(62, 36))
    qb = s.q("Pros brasileiros")
    s.cai("R", bi, qb, CX + 285, y1, rot=3)
    s.etiqueta("BRA", ["BRASIL", "provou primeiro"], s.q("quem provou primeiro"), CX + 285, y1 + ph / 2 + 70, rot=3,
               sem=84, corpo=(62, 36))
    s.letras("X", "x", qb - 4, CX, y1 - ph / 2 - 120, corpo=160, cor=CANETA, italico=False)
    A = (CX - 660, y1 - ph / 2 - 220, CX + 660, y1 + ph / 2 + 240)
    rota(s, [(0, A)])
    return s


def seg9():
    s = Seg("s9", 66.0, DUR, (2400, 2800))
    y1 = 820
    de = cartao("demoiselle", 1000, 91, fitas=((0.3, -6), (0.7, 6)))
    w, h = de.size
    s.etiqueta("MAIS", ["E TEM MAIS..."], 0, CX - 200, y1 - h / 2 - 40, rot=-4, sem=92, corpo=(62, 30))
    qd = s.q("Demoiselle")
    s.cai("DEM", de, max(0, qd - 8), CX, y1, rot=-2)
    s.carimbo("pat", "SEM PATENTE", s.q("não patenteou"), CX + 220, y1 - h / 2 + 80, rot=-8, esc=0.65)
    qp = s.q("liberou os planos")
    s.etiqueta("LIV", ["PLANOS LIBERADOS"], qp, CX + 120, y1 + h / 2 + 20, rot=3, sem=93, corpo=(58, 30))
    qe = s.q("E pra você")
    s.letras("PERG", "QUEM INVENTOU?", qe, CX, y1 + h / 2 + 240, corpo=86, cor=CANETA, italico=False)
    A = (CX - 600, y1 - h / 2 - 160, CX + 600, y1 + h / 2 + 120)
    B = (CX - 600, y1 - 60, CX + 600, y1 + h / 2 + 400)
    rota(s, [(0, A), (qe - 4, B)])
    return s


SEGS = [seg1, seg2, seg3, seg4, seg5, seg6, seg7, seg8, seg9]
