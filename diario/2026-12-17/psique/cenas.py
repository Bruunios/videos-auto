"""PSIQUE — a psicologia do presente de Natal (Galak/Givi/Williams 2016; Gino & Flynn 2011; Dunn, Aknin & Norton 2008)."""
from kit import *  # noqa: F401,F403

CX = 1200


def seg1():
    s = Seg("s1", 0.0, 7.75, (2400, 2800))
    cy = 1150
    fw, fh = abertura(s, "presente", ["SEU PRESENTE", "ESTÁ ERRADO?"], CX, cy, selo="CIÊNCIA", larg=900)
    qp = s.q("Pesquisadores da Carnegie")
    cm = cartao("cmu", 900, 12, fitas=((0.5, -5),))
    cw, ch = cm.size
    s.cai("CMU", cm, qp, CX, cy + fh / 2 + ch / 2 + 60, rot=2)
    s.etiqueta("ECMU", ["CARNEGIE MELLON (EUA)"], qp + 4, CX - 120, cy + fh / 2 + 70, rot=-3, sem=13,
               corpo=(54, 30))
    qe = s.q("um erro clássico")
    s.carimbo("erro", "ERRO CLÁSSICO", qe, CX + 160, cy + fh / 2 + ch + 20, rot=-7, esc=0.62)
    A = gancho_cam(CX, cy, fw, fh)
    B = (CX - 600, cy + fh / 2 - 20, CX + 600, cy + fh / 2 + ch + 220)
    rota(s, [(0, A), (qp - 2, B)])
    return s


def seg2():
    s = Seg("s2", 7.75, 15.75, (2400, 2800))
    y1 = 900
    pr = cartao("presente", 620, 21, fitas=((0.5, -5),))
    pw, ph = pr.size
    s.cai("PR", pr, 0, CX - 260, y1, rot=-3)
    s.etiqueta("QD", ["QUEM DÁ"], 0, CX - 260, y1 - ph / 2 - 40, rot=-4, sem=22, corpo=(70, 30))
    qs = s.q("a surpresa")
    s.etiqueta("SUR", ["A SURPRESA"], qs, CX + 300, y1 - 120, rot=4, sem=23, corpo=(60, 30))
    qu = s.q("o uau")
    s.letras("UAU", "UAU!", qu, CX + 260, y1 + 60, corpo=130, cor=CANETA, italico=False)
    s.som("brilho", qu, -6)
    qr = s.q("Quem recebe")
    s.etiqueta("QR", ["QUEM RECEBE"], qr, CX - 220, y1 + ph / 2 + 60, rot=-3, sem=24, corpo=(70, 30))
    qd = s.q("no dia a dia")
    s.etiqueta("DIA", ["VAI USAR NO DIA A DIA?"], qd - 6, CX + 80, y1 + ph / 2 + 230, rot=3, sem=25, corpo=(56, 30))
    s.circulo("CD", CX + 80, y1 + ph / 2 + 230, 380, 90, qd + 6)
    A = (CX - 620, y1 - ph / 2 - 160, CX + 620, y1 + ph / 2 + 60)
    B = (CX - 600, y1 - 40, CX + 600, y1 + ph / 2 + 380)
    rota(s, [(0, A), (qr - 4, B)])
    return s


def seg3():
    s = Seg("s3", 15.75, 20.25, (2400, 2800))
    y1 = 1000
    ar = cartao("armario", 640, 31, fitas=((0.5, -5),))
    aw, ah = ar.size
    s.cai("ARM", ar, 0, CX - 150, y1, rot=2)
    s.etiqueta("BON", ["ALGO BONITO..."], 2, CX + 320, y1 - 220, rot=4, sem=32, corpo=(56, 30))
    qf = s.q("fundo do armário")
    s.carimbo("arm", "FUNDO DO ARMÁRIO", qf, CX + 60, y1 + ah / 2 - 80, rot=-7, esc=0.5, corpo=110)
    s.som("grave", qf, -7)
    A = (CX - 600, y1 - ah / 2 - 120, CX + 600, y1 + ah / 2 + 100)
    rota(s, [(0, A)])
    return s


def seg4():
    s = Seg("s4", 20.25, 31.5, (2400, 3200))
    y1 = 800
    hv = cartao("harvard", 980, 41, fitas=((0.3, -6), (0.7, 6)))
    hw, hh = hv.size
    s.cai("HAR", hv, 0, CX, y1, rot=-2)
    s.etiqueta("HS", ["HARVARD + STANFORD"], 0, CX - 120, y1 - hh / 2 - 40, rot=-3, sem=42, corpo=(62, 30))
    s.etiqueta("ES", ["ESTUDO 2011"], s.q("foi além"), CX + 260, y1 + hh / 2 - 10, rot=4, sem=43, corpo=(56, 30))
    y2 = 2150
    ls = cartao("lista", 900, 44, fitas=((0.5, -5),))
    lw, lh = ls.size
    ql = s.q("listas de desejos")
    s.cai("LIS", ls, ql - 4, CX, y2, rot=2)
    s.etiqueta("LD", ["LISTA DE DESEJOS"], ql + 4, CX - 140, y2 - lh / 2 - 40, rot=-4, sem=45, corpo=(62, 30))
    qg = s.q("mais grato")
    s.carimbo("grato", "MAIS GRATO", qg, CX + 160, y2 + 40, rot=-8, esc=0.62)
    qa = s.q("mais atencioso")
    s.etiqueta("AT", ["+ ATENCIOSO"], qa, CX - 160, y2 + lh / 2 + 40, rot=-3, sem=46, corpo=(66, 30))
    s.som("brilho", qa, -7)
    A = (CX - 600, y1 - hh / 2 - 160, CX + 600, y1 + hh / 2 + 120)
    B = (CX - 600, y2 - lh / 2 - 160, CX + 600, y2 + lh / 2 + 160)
    rota(s, [(0, A), (ql - 6, B)])
    s.trans.append(M.Transicao(ql - 8, ql, "rasgo"))
    return s


def seg5():
    s = Seg("s5", 31.5, 43.5, (2400, 3200))
    y1 = 760
    doc = documento("QUEM DÁ ACHA QUE...", ["surpresa > lista", "dinheiro = pior", "   presente"], 1000, 51, corpo=72)
    dw, dh = doc.size
    s.cai("DOC", doc, 0, CX, y1, rot=-2)
    s.carimbo("err", "ERRADO", s.q("que a surpresa"), CX + 230, y1 + 20, rot=-9, esc=0.62)
    y2 = 2050
    dl = cartao("dolares", 980, 52, fitas=((0.3, -6), (0.7, 6)))
    ww, wh = dl.size
    qd = s.q("E o dinheiro")
    s.cai("DOL", dl, qd - 2, CX, y2, rot=2)
    s.som("subida", max(0, qd - 12), -7)
    qm = s.q("menos valorizado")
    s.etiqueta("MV", ["\"MENOS VALORIZADO\""], qm, CX - 150, y2 - wh / 2 - 40, rot=-4, sem=53, corpo=(58, 30))
    qp = s.q("preferia dinheiro")
    s.carimbo("pref", "QUEM RECEBE PREFERE", qp, CX, y2 + 60, rot=-6, esc=0.5, corpo=110)
    A = (CX - 600, y1 - dh / 2 - 160, CX + 600, y1 + dh / 2 + 160)
    B = (CX - 600, y2 - wh / 2 - 160, CX + 600, y2 + wh / 2 + 160)
    rota(s, [(0, A), (qd - 6, B)])
    s.trans.append(M.Transicao(qd - 8, qd, "empurra", direcao=(0, -1)))
    return s


def seg6():
    s = Seg("s6", 43.5, 55.25, (2400, 3200))
    y1 = 760
    s.letras("A08", "2008", 0, CX - 220, y1 - 160, corpo=240)
    qs = s.q("revista Science")
    s.etiqueta("SCI", ["REVISTA SCIENCE"], qs, CX + 300, y1 - 160, rot=4, sem=61, corpo=(60, 30))
    q5 = s.q("cinco ou vinte")
    s.contador("US", q5, 20, lambda v: f"US$ 5 OU US$ {int(round(v))}", CX, y1 + 60, corpo=90, dur=12,
               ref="US$ 5 OU US$ 20")
    s.som("toque", q5, -8)
    dl = cartao("dolares", 700, 62, fitas=((0.5, -5),))
    dw, dh = dl.size
    s.cai("DOL6", dl, s.q("para estudantes"), CX, y1 + 200 + dh / 2, rot=-2)
    y2 = 2300
    pr = cartao("presente", 560, 63, fitas=((0.5, 5),))
    pw, ph = pr.size
    qa = s.q("Metade gastou consigo")
    s.etiqueta("M1", ["PARA SI"], qa, CX - 300, y2 - ph / 2 - 40, rot=-4, sem=64, corpo=(60, 30))
    s.traco("DIV", [(CX, y2 - ph / 2 - 20), (CX, y2 + ph / 2 + 40)], qa, qa + 10, esp=14)
    qo = s.q("A outra metade")
    s.etiqueta("M2", ["PARA OS OUTROS"], qo, CX + 300, y2 + ph / 2 + 100, rot=3, sem=65, corpo=(56, 30))
    s.cai("PR6", pr, qo + 4, CX + 300, y2 + 40, rot=3)
    s.letras("EU", "EU", qa + 4, CX - 300, y2 + 40, corpo=200, cor=ANO_COR, italico=False)
    A = (CX - 600, y1 - 380, CX + 600, y1 + 200 + dh + 60)
    B = (CX - 620, y2 - ph / 2 - 160, CX + 620, y2 + ph / 2 + 220)
    rota(s, [(0, A), (qa - 6, B)])
    s.trans.append(M.Transicao(qa - 8, qa, "rasgo"))
    return s


def seg7():
    s = Seg("s7", 55.25, 60.25, (2400, 2800))
    y1 = 1000
    s.etiqueta("FD", ["NO FIM DO DIA..."], 0, CX - 180, y1 - 380, rot=-4, sem=71, corpo=(62, 30))
    qf = s.q("estava mais feliz")
    s.letras("FEL", "+ FELIZ", qf - 6, CX, y1 - 150, corpo=200, cor=CANETA, italico=False)
    s.etiqueta("QO", ["QUEM DEU PARA OS OUTROS"], s.q("quem gastou"), CX, y1 + 30, rot=2, sem=72, corpo=(54, 30))
    qv = s.q("o valor não fez")
    s.carimbo("val", "VALOR NÃO IMPORTA", qv, CX, y1 + 230, rot=-6, esc=0.55, corpo=110)
    s.som("brilho", qf, -6)
    A = (CX - 600, y1 - 520, CX + 600, y1 + 380)
    rota(s, [(0, A)])
    return s


def seg8():
    s = Seg("s8", 60.25, DUR, (2400, 2800))
    y1 = 820
    pr = cartao("presente", 760, 81, fitas=((0.3, -6), (0.7, 6)))
    w, h = pr.size
    s.cai("PR8", pr, 0, CX, y1, rot=-2)
    s.etiqueta("DAR", ["DAR FAZ BEM"], s.q("dar faz bem"), CX - 220, y1 - h / 2 - 40, rot=-4, sem=82, corpo=(66, 30))
    s.etiqueta("OUV", ["ACERTAR = OUVIR"], s.q("mas acertar"), CX + 200, y1 + h / 2 + 20, rot=3, sem=83,
               corpo=(66, 30))
    y2 = y1 + h / 2 + 220
    qv = s.q("Você prefere")
    s.etiqueta("P1", ["SURPRESA?"], qv, CX - 230, y2 + 60, rot=-4, sem=84, corpo=(84, 30))
    s.etiqueta("P2", ["LISTA?"], s.q("presente da lista"), CX + 260, y2 + 200, rot=3, sem=85, corpo=(84, 30))
    s.letras("COM", "COMENTA!", qv + 20, CX, y2 + 400, corpo=130, cor=CANETA, italico=False)
    A = (CX - 600, y1 - h / 2 - 160, CX + 600, y1 + h / 2 + 140)
    B = (CX - 600, y1 + 40, CX + 600, y2 + 540)
    rota(s, [(0, A), (qv - 4, B)])
    return s


SEGS = [seg1, seg2, seg3, seg4, seg5, seg6, seg7, seg8]
