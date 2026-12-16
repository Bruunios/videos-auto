"""INEXPLICÁVEL — O mistério do farol das Ilhas Flannan (dezembro de 1900)."""
from kit import *  # noqa: F401,F403

CX = 1200


def seg1():
    s = Seg("s1", 0.0, 6.5, (2400, 2800))
    cy = 1150
    fw, fh = abertura(s, "farol1912", ["3 FAROLEIROS", "SUMIRAM"], CX, cy, selo="CASO ABERTO", larg=980)
    qd = s.q("Dezembro de mil e novecentos")
    s.letras("ANO", "1900", qd, CX - 220, cy + fh / 2 + 220, corpo=260)
    s.etiqueta("ESC", ["ESCÓCIA"], s.q("Escócia"), CX + 300, cy + fh / 2 + 260, rot=4, sem=7, corpo=(70, 30))
    A = gancho_cam(CX, cy, fw, fh)
    B = (CX - 600, cy + fh / 2 - 200, CX + 600, cy + fh / 2 + 480)
    rota(s, [(0, A), (qd, B)])
    return s


def seg2():
    s = Seg("s2", 6.5, 18.5, (2400, 3200))
    il = cartao("ilhas_longe", 980, 23, fitas=((0.3, -8), (0.7, 6)))
    iw, ih = il.size
    y1 = 800
    s.cai("ILHAS", il, 0, CX, y1, rot=-2)
    s.etiqueta("FLAN", ["ILHAS FLANNAN"], s.q("Ilhas Flannan"), CX - 160, y1 - ih / 2 - 40, rot=-4, sem=11,
               corpo=(66, 30))
    qr = s.q("num rochedo")
    s.circulo("CR", CX + 120, y1 + 40, 260, 150, qr)
    s.etiqueta("ATL", ["MEIO DO ATLÂNTICO"], s.q("meio do Atlântico"), CX + 140, y1 + ih / 2 + 30, rot=3, sem=12,
               corpo=(56, 30))
    qk = s.q("trinta e quatro quilômetros")
    s.contador("KM", qk, 34, lambda v: f"{int(round(v))} KM DA TERRA", CX, y1 + ih / 2 + 200, corpo=88, dur=14,
               ref="34 KM DA TERRA")
    y2 = 2150
    fn = cartao("farol_norte", 860, 24, fitas=((0.5, -5),))
    nw, nh = fn.size
    qh = s.q("Lá viviam três homens")
    s.cai("FN", fn, qh, CX, y2 - 120, rot=2)
    s.carimbo("tres", "3 HOMENS", qh + 8, CX + 260, y2 - 120 - nh / 2 + 60, rot=-8, esc=0.6)
    for i, (fr, t, dx) in enumerate([("James Ducat", "JAMES DUCAT", -240), ("Thomas Marshall", "THOMAS MARSHALL", 200),
                                     ("Donald MacArthur", "DONALD MACARTHUR", -120)]):
        s.etiqueta(f"N{i}", [t], s.q(fr), CX + dx, y2 - 120 + nh / 2 + 10 + i * 130, rot=(-3, 3, -2)[i],
                   sem=14 + i, corpo=(52, 30))
    A = (CX - 600, y1 - ih / 2 - 160, CX + 600, y1 + ih / 2 + 120)
    B = (CX - 600, y1 - 160, CX + 600, y1 + ih / 2 + 320)
    Cc = (CX - 600, y2 - 120 - nh / 2 - 60, CX + 600, y2 - 120 + nh / 2 + 420)
    rota(s, [(0, A), (qk - 4, B), (qh - 2, Cc)])
    s.trans.append(M.Transicao(qh - 8, qh, "rasgo"))
    return s


def seg3():
    s = Seg("s3", 18.5, 29.0, (2400, 3000))
    y1 = 820
    s.letras("D15", "15 DE DEZEMBRO", 0, CX, 330, corpo=96, cor=CANETA, italico=False)
    nv = cartao("navio", 960, 31, fitas=((0.2, -6), (0.8, 8)))
    nw, nh = nv.size
    qn = s.q("um navio que passava")
    s.cai("NAVIO", nv, 0, CX, y1, rot=-2)
    s.etiqueta("NAV", ["UM NAVIO PASSAVA..."], qn, CX + 150, y1 + nh / 2 + 10, rot=3, sem=35, corpo=(54, 30))
    s.som("grave", s.q("algo estranho"), -4)
    y2 = 1900
    fa = cartao("ilha_farol2", 980, 32, fitas=((0.5, -4),))
    fw, fh = fa.size
    qa = s.q("o farol estava apagado")
    s.cai("APAG", fa, qa - 4, CX, y2, rot=2)
    s.circulo("CF", CX + 10, y2 - 80, 120, 160, qa + 4)
    s.carimbo("apagado", "APAGADO", s.q("apagado"), CX + 230, y2 + fh / 2 - 60, rot=-8, esc=0.7)
    qv = s.q("Mas ninguém foi verificar")
    s.etiqueta("NV", ["NINGUÉM FOI VER"], qv, CX - 180, y2 - fh / 2 - 40, rot=-4, sem=33, corpo=(58, 30))
    q26 = s.q("dia vinte e seis")
    s.letras("D26", "26 DE DEZEMBRO", q26, CX, y2 + fh / 2 + 200, corpo=100, cor=CANETA, italico=False)
    s.etiqueta("BARCO", ["11 DIAS DEPOIS"], q26 + 12, CX + 180, y2 + fh / 2 + 360, rot=3, sem=34, corpo=(56, 30))
    A = (CX - 600, 260, CX + 600, y1 + nh / 2 + 80)
    B = (CX - 600, y2 - fh / 2 - 160, CX + 600, y2 + fh / 2 + 100)
    Cc = (CX - 600, y2 - 100, CX + 600, y2 + fh / 2 + 460)
    rota(s, [(0, A), (qa - 6, B), (q26 - 2, Cc)])
    return s


def seg4():
    s = Seg("s4", 29.0, 37.25, (2400, 2800))
    y1 = 820
    il = cartao("ilha_farol", 1000, 41, fitas=((0.3, -7), (0.7, 6)))
    iw, ih = il.size
    s.cai("CAIS", il, 0, CX, y1, rot=-1)
    s.etiqueta("NC", ["NINGUÉM NO CAIS"], 4, CX - 140, y1 - ih / 2 - 30, rot=-3, sem=42, corpo=(62, 30))
    qb = s.q("à buzina")
    s.ondas("ON", CX + 300, y1 + 40, qb, qb + 40, raio=420)
    s.som("grave", qb, -6)
    qs = s.q("nem ao sinalizador")
    s.carimbo("sr", "SEM RESPOSTA", qs, CX, y1 + ih / 2 + 30, rot=-6, esc=0.7)
    y2 = 1950
    ce = cartao("cela_farol", 900, 43, fitas=((0.5, -5),))
    cw, ch = ce.size
    qm = s.q("Joseph Moore")
    s.cai("CELA", ce, qm - 2, CX, y2, rot=2)
    s.etiqueta("JM", ["JOSEPH MOORE", "faroleiro"], qm + 2, CX - 220, y2 - ch / 2 - 30, rot=-4, sem=44,
               corpo=(54, 34))
    s.carimbo("ordem", "TUDO EM ORDEM", s.q("tudo arrumado"), CX + 120, y2 + ch / 2 - 20, rot=-7, esc=0.65)
    A = (CX - 600, y1 - ih / 2 - 140, CX + 600, y1 + ih / 2 + 160)
    B = (CX - 600, y2 - ch / 2 - 140, CX + 600, y2 + ch / 2 + 140)
    rota(s, [(0, A), (qm - 6, B)])
    s.trans.append(M.Transicao(qm - 8, qm, "empurra", direcao=(0, -1)))
    return s


def seg5():
    s = Seg("s5", 37.25, 49.25, (2400, 3200))
    y1 = 760
    le = cartao("lente", 640, 51, fitas=((0.5, -6),))
    lw, lh = le.size
    s.cai("LENTE", le, 0, CX - 230, y1, rot=-3)
    s.etiqueta("L1", ["LÂMPADAS LIMPAS"], 2, CX + 230, y1 - 160, rot=3, sem=52, corpo=(46, 30))
    s.etiqueta("L2", ["COZINHA EM ORDEM"], s.q("a cozinha"), CX + 230, y1 + 10, rot=-2, sem=53, corpo=(46, 30))
    qc = s.q("Duas capas de chuva")
    s.etiqueta("L3", ["SUMIRAM 2 CAPAS"], qc, CX + 230, y1 + 180, rot=2, sem=54, corpo=(46, 30))
    s.circulo("CC", CX + 230, y1 + 180, 300, 80, qc + 6)
    qh = s.q("E os três homens também")
    s.letras("SUM", "E OS 3 HOMENS...", qh, CX, y1 + lh / 2 + 110, corpo=96, cor=CANETA, italico=False)
    s.som("grave", qh, -4)
    y2 = 2250
    qi = s.q("Na internet")
    s.carimbo("boato", "BOATO", qi, CX + 200, y2 - 330, rot=-9, esc=0.75)
    doc = documento("DIÁRIO DO FAROL?", ["\"tempestade...\"", "\"choro...\"", "\"orações...\""], 820, 55, corpo=54)
    dw, dh = doc.size
    s.cai("DIARIO", doc, qi + 6, CX - 40, y2, rot=-2)
    s.circulo("CH", CX - 140, y2 + 60, 220, 70, s.q("de choro"))
    A = (CX - 600, y1 - lh / 2 - 100, CX + 600, y1 + lh / 2 + 220)
    Cc = (CX - 560, y2 - dh / 2 - 260, CX + 560, y2 + dh / 2 + 120)
    rota(s, [(0, A), (qi - 4, Cc)])
    s.trans.append(M.Transicao(qi - 8, qi, "rasgo"))
    return s


def seg6():
    s = Seg("s6", 49.25, 58.0, (2400, 3000))
    y1 = 760
    doc = documento("REGISTRO OFICIAL", ["15/12/1900", "- tempo, vento", "- lâmpada limpa"], 840, 61, corpo=54)
    dw, dh = doc.size
    s.cai("REG", doc, 0, CX, y1, rot=2)
    s.circulo("CT", CX - 120, y1 + 70, 240, 60, s.q("do tempo"))
    s.circulo("CL", CX - 80, y1 + 155, 280, 60, s.q("da limpeza"))
    y2 = 1900
    fn = cartao("farol_norte", 960, 62, fitas=((0.3, -6), (0.7, 7)))
    fw, fh = fn.size
    qe = s.q("A explicação oficial")
    s.cai("FN6", fn, qe - 2, CX, y2, rot=-2)
    s.carimbo("of", "VERSÃO OFICIAL", qe + 6, CX + 200, y2 - fh / 2 + 40, rot=-7, esc=0.62)
    qg = s.q("grades retorcidas")
    s.etiqueta("GR", ["GRADES RETORCIDAS"], qg, CX - 150, y2 + fh / 2 + 10, rot=-3, sem=63, corpo=(58, 30))
    s.traco("SG", [(CX - 150, y2 + fh / 2 - 40), (CX - 260, y2 + 160)], qg + 4, qg + 10, esp=16, seta=True)
    A = (CX - 600, y1 - dh / 2 - 140, CX + 600, y1 + dh / 2 + 140)
    B = (CX - 600, y2 - fh / 2 - 140, CX + 600, y2 + fh / 2 + 140)
    rota(s, [(0, A), (qe - 6, B)])
    return s


def seg7():
    s = Seg("s7", 58.0, 67.0, (2400, 3000))
    y1 = 700
    qp = s.q("uma pedra")
    s.contador("TON", qp, 1, lambda v: f"+{v:.1f} TONELADA".replace(".", ","), CX, y1 - 160, corpo=96,
               dur=12, ref="+1,0 TONELADA")
    s.etiqueta("PED", ["UMA PEDRA"], qp, CX - 120, y1 - 330, rot=-4, sem=70, corpo=(66, 30))
    s.etiqueta("FL", ["FORA DO LUGAR"], s.q("fora do"), CX + 80, y1, rot=3, sem=71, corpo=(70, 30))
    qb = s.q("uma boia arrancada")
    s.etiqueta("BOIA", ["BOIA ARRANCADA"], qb, CX - 60, y1 + 190, rot=-3, sem=72, corpo=(70, 30))
    q30 = s.q("trinta metros")
    s.contador("M30", q30, 30, lambda v: f"{int(round(v))} M ACIMA DO MAR", CX - 40, y1 + 400, corpo=88, dur=14,
               ref="30 M ACIMA DO MAR")
    s.traco("UP", [(CX + 440, y1 + 330), (CX + 440, y1 + 80)], q30 + 2, q30 + 12, esp=20, seta=True)
    y2 = 1950
    on = cartao("onda2", 760, 73, fitas=((0.5, -5),))
    ow, oh = on.size
    qo = s.q("uma onda gigante")
    s.cai("ONDA", on, qo - 4, CX, y2, rot=2)
    s.som("subida", max(0, qo - 14), -4)
    s.carimbo("onda", "ONDA GIGANTE?", qo + 4, CX, y2 + oh / 2 - 40, rot=-6, esc=0.62)
    s.som("grave", qo + 4, -3)
    A = (CX - 560, y1 - 420, CX + 560, y1 + 500)
    B = (CX - 600, y2 - oh / 2 - 100, CX + 600, y2 + oh / 2 + 120)
    rota(s, [(0, A), (qo - 6, B)])
    s.trans.append(M.Transicao(qo - 8, qo, "empurra", direcao=(-1, 0)))
    return s


def seg8():
    s = Seg("s8", 67.0, DUR, (2400, 2800))
    y1 = 820
    fa = cartao("farol1912", 980, 81, fitas=((0.2, -6), (0.8, 6)))
    fw, fh = fa.size
    s.cai("F8", fa, 0, CX, y1, rot=-1)
    s.carimbo("nunca", "NUNCA ACHADOS", s.q("nunca apareceram"), CX + 150, y1 + fh / 2 - 60, rot=-8, esc=0.7)
    y2 = 1800
    for i, (fr, t, dx) in enumerate([("Onda", "ONDA?", -200), ("acidente", "ACIDENTE?", 180),
                                     ("algo que ninguém explica", "INEXPLICÁVEL?", 0)]):
        s.etiqueta(f"P{i}", [t], s.q(fr), CX + dx, y2 - 160 + i * 170, rot=(-4, 3, -2)[i], sem=82 + i,
                   corpo=(92, 30))
    qe = s.q("Escreve aqui")
    s.letras("COM", "COMENTA!", qe, CX, y2 + 400, corpo=140, cor=CANETA, italico=False)
    A = (CX - 600, y1 - fh / 2 - 120, CX + 600, y1 + fh / 2 + 120)
    B = (CX - 580, y2 - 300, CX + 580, y2 + 520)
    rota(s, [(0, A), (s.q("Onda") - 4, B)])
    return s


SEGS = [seg1, seg2, seg3, seg4, seg5, seg6, seg7, seg8]
