"""INEXPLICÁVEL — o 'objeto de fumaça' dos novos arquivos de OVNI do Pentágono (9ª liberação, 11/12/2026)."""
from kit import *  # noqa: F401,F403

CX = 1200


def seg1():
    s = Seg("s1", 0.0, 9.5, (2400, 2800))
    cy = 1150
    fw, fh = abertura(s, "pentagono", ["PENTÁGONO", "SEM EXPLICAÇÃO"], CX, cy, selo="CASO ABERTO", larg=1000)
    qd = s.q("Há poucos dias")
    s.letras("DATA", "11/12/2026", qd, CX - 120, cy + fh / 2 + 200, corpo=150, italico=False)
    qa = s.q("oitenta e um arquivos")
    s.contador("ARQ", qa, 81, lambda v: f"{int(round(v))} ARQUIVOS", CX, cy + fh / 2 + 400, corpo=96, dur=14,
               ref="81 ARQUIVOS")
    qo = s.q("sobre OVNIs")
    s.carimbo("ovni", "OVNI / UAP", qo, CX + 260, cy + fh / 2 + 560, rot=-7, esc=0.62)
    A = gancho_cam(CX, cy, fw, fh)
    B = (CX - 600, cy + fh / 2 - 120, CX + 600, cy + fh / 2 + 700)
    rota(s, [(0, A), (qd - 2, B)])
    return s


def seg2():
    s = Seg("s2", 9.5, 16.75, (2400, 2800))
    y1 = 900
    es = cartao("estacionamento", 1000, 23, fitas=((0.3, -8), (0.7, 6)))
    ew, eh = es.size
    s.cai("EST", es, 0, CX, y1, rot=-2)
    s.etiqueta("FED", ["2 FUNCIONÁRIOS FEDERAIS"], 2, CX - 120, y1 - eh / 2 - 40, rot=-3, sem=11, corpo=(56, 30))
    qc = s.q("caminhão de trabalho")
    s.etiqueta("CAM", ["NUM CAMINHÃO"], qc, CX + 200, y1 + eh / 2 - 20, rot=4, sem=12, corpo=(60, 30))
    qe = s.q("parados num estacionamento")
    s.circulo("CE", CX - 60, y1 + 80, 360, 140, qe)
    qs = s.q("área de segurança")
    s.carimbo("seg", "SEGURANÇA NACIONAL", qs, CX, y1 + eh / 2 + 260, rot=-5, esc=0.55, corpo=110)
    s.som("grave", qs, -5)
    A = (CX - 600, y1 - eh / 2 - 160, CX + 600, y1 + eh / 2 + 120)
    B = (CX - 600, y1 - 100, CX + 600, y1 + eh / 2 + 460)
    rota(s, [(0, A), (qs - 4, B)])
    return s


def seg3():
    s = Seg("s3", 16.75, 29.25, (2400, 3200))
    y1 = 820
    fm = cartao("fumaca2", 700, 31, fitas=((0.5, -6),))
    fw, fh = fm.size
    s.som("subida", 0, -5)
    qm = s.q("uma massa cinza")
    s.cai("FUM", fm, 0, CX - 220, y1 + 40, rot=-3)
    s.etiqueta("CINZA", ["MASSA CINZA"], qm + 4, CX + 330, y1 - 220, rot=4, sem=32, corpo=(62, 30))
    qf = s.q("parecida com fumaça")
    s.etiqueta("FUMA", ["TIPO FUMAÇA"], qf, CX + 330, y1 - 60, rot=-3, sem=33, corpo=(62, 30))
    qa = s.q("um metro do chão")
    s.contador("M1", qa, 1.2, lambda v: f"~{v:.1f} M DO CHÃO".replace(".", ","), CX + 300, y1 + 150, corpo=58,
               dur=12, ref="~1,2 M DO CHÃO")
    y2 = 2150
    nv = cartao("nevoa", 1000, 34, fitas=((0.3, -6), (0.7, 6)))
    nw, nh = nv.size
    qt = s.q("Ela atravessou")
    s.cai("NEV", nv, qt - 4, CX, y2 - 120, rot=2)
    s.traco("PATH", [(CX - 440, y2 - 120), (CX - 100, y2 - 180), (CX + 200, y2 - 140), (CX + 450, y2 - 200)],
            qt, qt + 18, esp=26, seta=True, suave=True)
    q80 = s.q("quase oitenta metros")
    s.contador("M80", q80, 80, lambda v: f"{int(round(v))} METROS", CX - 220, y2 - 120 - nh / 2 - 60, corpo=80,
               dur=12, ref="80 METROS")
    q5 = s.q("cinco segundos")
    s.etiqueta("SEG5", ["EM 5 SEGUNDOS"], q5, CX + 240, y2 - 120 - nh / 2 - 40, rot=4, sem=35, corpo=(56, 30))
    s.som("relogio", q5, -6)
    y3 = y2 + nh / 2 + 20
    for i, (fr, t, dx) in enumerate([("Sem barulho", "SEM BARULHO", -300), ("Sem calor", "SEM CALOR", 300),
                                     ("Sem sombra", "SEM SOMBRA", 0)]):
        s.carimbo(f"sem{i}", t, s.q(fr), CX + dx * 0.9, y3 + 40 + (i // 2) * 200, rot=(-7, 6, -4)[i], esc=0.6, raj=(i == 2))
    A = (CX - 600, y1 - fh / 2 - 80, CX + 600, y1 + fh / 2 + 80)
    B = (CX - 600, y2 - 120 - nh / 2 - 180, CX + 600, y2 - 120 + nh / 2 + 80)
    Cc = (CX - 600, y2 - 200, CX + 600, y3 + 300)
    rota(s, [(0, A), (qt - 6, B), (s.q("Sem barulho") - 4, Cc)])
    s.trans.append(M.Transicao(qt - 8, qt, "rasgo"))
    return s


def seg4():
    s = Seg("s4", 29.25, 36.25, (2400, 2600))
    y1 = 1000
    q1 = s.q("você viu isso")
    fm0 = cartao("estacionamento", 620, 40, fitas=((0.5, -5),))
    s.cai("TESTE", fm0, 0, CX, y1 - 200, rot=4, fim=q1)
    s.letras("V1", "\"VOCÊ VIU ISSO?\"", q1, CX, y1 - 260, corpo=88, cor=CANETA, italico=False)
    q2 = s.q("o que foi aquilo")
    s.letras("V2", "\"O QUE FOI AQUILO?\"", q2, CX, y1 - 90, corpo=80, cor=ANO_COR, italico=False)
    s.som("grave", q2, -5)
    qj = s.q("janela suja")
    fm = cartao("fumaca2", 520, 41, fitas=((0.5, -5),))
    mw, mh = fm.size
    s.cai("JAN", fm, s.q("Um disse") - 2, CX - 260, y1 + 420, rot=-4)
    s.etiqueta("SUJA", ["JANELA SUJA"], qj, CX + 300, y1 + 360, rot=4, sem=43, corpo=(62, 30))
    s.circulo("CJ", CX - 260, y1 + 420, 260, 360, qj + 4)
    A = (CX - 620, y1 - 420, CX + 620, y1 + 80)
    B = (CX - 600, y1 - 140, CX + 600, y1 + 420 + mh / 2 + 60)
    rota(s, [(0, A), (s.q("Um disse") - 4, B)])
    return s


def seg5():
    s = Seg("s5", 36.25, 44.0, (2400, 2800))
    y1 = 900
    doc = documento("DEPOIMENTO 2", ["\"mancha escura,", " quase preta\"", "~ 1 m x 1,2 m"], 860, 51, corpo=56)
    dw, dh = doc.size
    s.cai("DEP", doc, 0, CX, y1, rot=2)
    qp = s.q("quase preta")
    s.circulo("CP", CX - 80, y1 + 40, 300, 90, qp)
    qt = s.q("do tamanho de uma janela")
    s.etiqueta("TJ", ["DO TAMANHO DE UMA JANELA"], qt, CX, y1 + dh / 2 + 40, rot=-3, sem=52, corpo=(50, 30))
    qf = s.q("um fantasma")
    s.carimbo("fant", "UM FANTASMA?", qf - 4, CX + 80, y1 + dh / 2 + 330, rot=-8, esc=0.72)
    s.som("grave", qf - 4, -3)
    A = (CX - 600, y1 - dh / 2 - 140, CX + 600, y1 + dh / 2 + 120)
    B = (CX - 600, y1, CX + 600, y1 + dh / 2 + 520)
    rota(s, [(0, A), (s.q("Um deles chegou") - 4, B)])
    return s


def seg6():
    s = Seg("s6", 44.0, 56.25, (2400, 3200))
    y1 = 760
    q05 = s.q("dois mil e cinco")
    s.etiqueta("ACONT", ["ACONTECEU EM"], 0, CX - 260, y1 - 330, rot=-3, sem=60, corpo=(56, 30))
    s.letras("A05", "2005", q05, CX - 270, y1 - 150, corpo=200)
    s.traco("SETA05", [(CX - 60, y1 - 160), (CX + 60, y1 - 160)], q05 + 6, q05 + 14, esp=18, seta=True)
    qa = s.q("ouvidas agora")
    s.letras("A26", "2026", qa, CX + 270, y1 - 150, corpo=200, cor=CANETA)
    fb = cartao("fbi", 980, 61, fitas=((0.3, -6), (0.7, 6)))
    bw, bh = fb.size
    qf = s.q("pelo FBI")
    s.cai("FBI", fb, qf - 2, CX, y1 + bh / 2 + 40, rot=-2)
    s.etiqueta("ETFBI", ["FBI + PENTÁGONO"], qf + 6, CX + 160, y1 + bh + 40, rot=3, sem=62, corpo=(60, 30))
    y2 = 2350
    qc = s.q("A conclusão oficial")
    rel = documento("CONCLUSÃO OFICIAL", ["Natureza do objeto:", "????????????", "Status: EM ABERTO"], 860, 63,
                    corpo=54)
    rw, rh = rel.size
    s.cai("REL", rel, qc - 2, CX, y2, rot=2)
    qs = s.q("Sem explicação")
    s.carimbo("sem", "SEM EXPLICAÇÃO", qs, CX, y2 + 40, rot=-8, esc=0.6)
    qi = s.q("merece mais investigação")
    s.etiqueta("INV", ["MAIS INVESTIGAÇÃO"], qi, CX - 120, y2 + rh / 2 + 40, rot=-3, sem=64, corpo=(60, 30))
    A = (CX - 620, y1 - 420, CX + 640, y1 + 200)
    B = (CX - 600, y1 - 60, CX + 600, y1 + bh + 160)
    Cc = (CX - 600, y2 - rh / 2 - 140, CX + 600, y2 + rh / 2 + 200)
    rota(s, [(0, A), (qf - 6, B), (qc - 6, Cc)])
    s.trans.append(M.Transicao(qc - 8, qc, "empurra", direcao=(0, -1)))
    return s


def seg7():
    s = Seg("s7", 56.25, 69.5, (2400, 3400))
    y1 = 760
    s.etiqueta("PAC", ["NO MESMO PACOTE..."], 0, CX - 200, y1 - 470, rot=-3, sem=70, corpo=(58, 30))
    qp = s.q("cinquenta e oito documentos")
    s.contador("D58", qp, 58, lambda v: f"+{int(round(v))} DOCUMENTOS", CX, y1 - 300, corpo=88, dur=14,
               ref="+58 DOCUMENTOS")
    q52 = s.q("mil novecentos e cinquenta e dois")
    s.letras("A52", "1952", q52, CX, y1 - 100, corpo=280)
    rd = cartao("radar", 700, 71, fitas=((0.5, -5),))
    rw, rh = rd.size
    ql = s.q("luzes apareceram no radar")
    s.cai("RADAR", rd, ql - 2, CX - 220, y1 + rh / 2 + 120, rot=-3)
    for i, (dx, dy) in enumerate([(-60, -40), (40, 30), (110, -90), (-130, 90)]):
        s.circulo(f"BLIP{i}", CX - 220 + dx, y1 + rh / 2 + 120 + dy, 34, 34, ql + 6 + i * 3, esp=12)
    s.som("toque", ql + 6, -8)
    cp = cartao("capitolio", 460, 72, fitas=((0.5, 6),))
    cw, ch = cp.size
    qw = s.q("sobre Washington")
    s.cai("CAP", cp, qw, CX + 360, y1 + rh / 2 + 40, rot=4)
    s.etiqueta("WAS", ["WASHINGTON"], qw + 4, CX + 360, y1 + rh / 2 + 40 + ch / 2, rot=-3, sem=73, corpo=(54, 30))
    y2 = 2550
    jt = cartao("f94", 1000, 74, fitas=((0.3, -6), (0.7, 6)))
    jw, jh = jt.size
    qc = s.q("caças foram enviados")
    s.cai("JET", jt, qc - 2, CX, y2, rot=-2)
    s.som("whoosh", qc, -4)
    s.etiqueta("F94", ["CAÇAS F-94"], qc + 6, CX - 220, y2 - jh / 2 - 30, rot=-4, sem=75, corpo=(60, 30))
    qe = s.q("culparam o clima")
    s.carimbo("clima", "\"FOI O CLIMA\"", qe, CX + 120, y2 + jh / 2 - 10, rot=-7, esc=0.62)
    A = (CX - 600, y1 - 560, CX + 600, y1 + 60)
    B = (CX - 600, y1 - 140, CX + 600, y1 + rh + 280)
    Cc = (CX - 600, y2 - jh / 2 - 160, CX + 600, y2 + jh / 2 + 200)
    rota(s, [(0, A), (ql - 6, B), (qc - 6, Cc)])
    s.trans.append(M.Transicao(qc - 8, qc, "rasgo"))
    return s


def seg8():
    s = Seg("s8", 69.5, DUR, (2400, 2800))
    y1 = 760
    fm = cartao("nevoa", 900, 81, fitas=((0.5, -5),))
    fw, fh = fm.size
    s.cai("FIM", fm, 0, CX, y1, rot=-1)
    y2 = y1 + fh / 2 + 120
    for i, (fr, t, dx) in enumerate([("Fumaça", "FUMAÇA?", -260), ("drone secreto", "DRONE SECRETO?", 200),
                                     ("algo que a gente", "ALGO DESCONHECIDO?", 0)]):
        s.etiqueta(f"P{i}", [t], s.q(fr), CX + dx, y2 + i * 160, rot=(-4, 3, -2)[i], sem=82 + i, corpo=(84, 30))
    qe = s.q("Comenta aí")
    s.letras("COM", "COMENTA!", qe, CX, y2 + 560, corpo=140, cor=CANETA, italico=False)
    A = (CX - 600, y1 - fh / 2 - 100, CX + 600, y1 + fh / 2 + 160)
    B = (CX - 600, y2 - 260, CX + 600, y2 + 680)
    rota(s, [(0, A), (s.q("drone secreto") - 4, B)])
    return s


SEGS = [seg1, seg2, seg3, seg4, seg5, seg6, seg7, seg8]
