"""PSIQUE — Por que o ano passou tão rápido? (percepção do tempo)."""
from kit import *  # noqa: F401,F403

CX = 1200


def seg1():
    s = Seg("s1", 0.0, 11.25, (2400, 3400))
    cy = 1150
    fw, fh = abertura(s, "relogio_grande", ["2026 PASSOU", "VOANDO?"], CX, cy, selo="CÉREBRO", larg=960)
    y2 = 2400
    ce = cartao("cerebro", 940, 12, fitas=((0.5, -5),))
    cw, ch = ce.size
    qc = s.q("É do seu cérebro")
    s.cai("CER", ce, qc - 2, CX, y2 - 250, rot=2)
    s.etiqueta("SEU", ["É DO SEU CÉREBRO"], qc + 2, CX, y2 - 250 - ch / 2 - 30, rot=-3, sem=13, corpo=(66, 30))
    qe = s.q("Num estudo alemão")
    s.etiqueta("EST", ["ESTUDO ALEMÃO · 2005"], qe, CX - 60, y2 - 250 + ch / 2 + 20, rot=3, sem=14, corpo=(58, 30))
    qp = s.q("quase quinhentas pessoas")
    s.contador("P", qp, 499, lambda v: f"{int(v)} PESSOAS", CX, y2 - 250 + ch / 2 + 190, corpo=90, dur=14,
               ref="499 PESSOAS")
    s.etiqueta("ID", ["DE 14 A 94 ANOS"], s.q("de catorze"), CX + 120, y2 - 250 + ch / 2 + 340, rot=-3, sem=15,
               corpo=(60, 30))
    A = gancho_cam(CX, cy, fw, fh)
    B = (CX - 600, y2 - 250 - ch / 2 - 140, CX + 600, y2 - 250 + ch / 2 + 140)
    B2 = (CX - 600, y2 - 250, CX + 600, y2 - 250 + ch / 2 + 440)
    rota(s, [(0, A), (qc - 4, B), (qp - 2, B2)])
    s.trans.append(M.Transicao(qc - 8, qc, "rasgo"))
    return s


def seg2():
    s = Seg("s2", 11.25, 20.5, (2400, 3000))
    y1 = 760
    doc = documento("A PERGUNTA", ["Quão rápido passaram", "os últimos 10 anos?"], 900, 21, corpo=56)
    dw, dh = doc.size
    s.cai("PERG", doc, 0, CX, y1, rot=-2)
    qr = s.q("Quase todo mundo")
    s.carimbo("rap", "RÁPIDO!", qr + 18, CX + 180, y1 + dh / 2 + 60, rot=-8,
              esc=0.85)
    y2 = 1950
    am = cartao("ampulheta", 620, 22, fitas=((0.5, -5),))
    aw, ah = am.size
    qi = s.q("crescia com a idade")
    s.cai("AMP", am, qi - 4, CX - 260, y2, rot=-3)
    s.etiqueta("IDA", ["+ IDADE"], qi, CX + 300, y2 + 200, rot=3, sem=23, corpo=(66, 30))
    s.etiqueta("VEL", ["+ VELOCIDADE"], qi + 10, CX + 300, y2 - 220, rot=-3, sem=24, corpo=(56, 30))
    s.traco("SOBE", [(CX + 300, y2 + 120), (CX + 320, y2 - 140)], qi + 4, qi + 14, esp=22, seta=True)
    s.etiqueta("50", ["ATÉ UNS 50 ANOS"], s.q("até uns cinquenta"), CX + 40, y2 + ah / 2 + 20, rot=-2, sem=25,
               corpo=(62, 30))
    A = (CX - 600, y1 - dh / 2 - 140, CX + 600, y1 + dh / 2 + 220)
    B = (CX - 600, y2 - ah / 2 - 100, CX + 600, y2 + ah / 2 + 140)
    rota(s, [(0, A), (qi - 6, B)])
    return s


def barra(frac, larg=900, alt=110, sem=3):
    im = PC.textura_papel(larg, alt, (236, 226, 200), sem)
    d = ImageDraw.Draw(im)
    d.rectangle((14, 14, larg - 14, alt - 14), outline=TINTA + (255,), width=6)
    d.rectangle((20, 20, 20 + (larg - 40) * frac, alt - 20), fill=CANETA + (255,))
    return PC.rasgar(im, amp=2, passo=16, semente=sem)


def seg3():
    s = Seg("s3", 20.5, 28.75, (2400, 2800))
    y1 = 700
    s.letras("MAT", "MATEMÁTICA", 0, CX, y1 - 300, corpo=110, cor=CANETA, italico=False)
    rl = cartao("relogio", 520, 31, fitas=((0.5, -5),))
    rw, rh = rl.size
    s.cai("REL", rl, 4, CX - 270, y1 + 140, rot=-4)
    q5 = s.q("aos cinco anos")
    s.etiqueta("A5", ["AOS 5 ANOS"], q5, CX + 260, y1 - 30, rot=3, sem=32, corpo=(62, 30))
    q20 = s.q("vinte por cento")
    s.contador("C20", q20, 20, lambda v: f"{int(round(v))}%", CX + 260, y1 + 150, corpo=150, dur=12, ref="20%")
    s.etiqueta("VID", ["DA VIDA"], q20 + 10, CX + 260, y1 + 300, rot=-2, sem=33, corpo=(54, 30))
    y2 = 1750
    q50 = s.q("Aos cinquenta")
    s.etiqueta("A50", ["AOS 50 ANOS"], q50, CX, y2 - 260, rot=-3, sem=34, corpo=(70, 30))
    s.cai("B20", barra(0.2, 900, 110, 35), q50 + 2, CX, y2 - 80, rot=1)
    q2 = s.q("só dois por cento")
    s.cai("B2", barra(0.02, 900, 110, 36), q2, CX, y2 + 90, rot=-1)
    s.contador("C2", q2, 2, lambda v: f"SÓ {int(round(v))}%", CX, y2 + 280, corpo=130, dur=10, ref="SÓ 2%")
    A = (CX - 600, y1 - 480, CX + 600, y1 + rh / 2 + 260)
    B = (CX - 600, y2 - 420, CX + 600, y2 + 420)
    rota(s, [(0, A), (q50 - 4, B)])
    s.trans.append(M.Transicao(q50 - 8, q50, "empurra", direcao=(0, -1)))
    return s


def seg4():
    s = Seg("s4", 28.75, 37.5, (2400, 2800))
    y1 = 700
    s.etiqueta("CH", ["CLAUDIA HAMMOND", "psicóloga"], 2, CX, y1 - 220, rot=-3, sem=41, corpo=(72, 46))
    qn = s.q("a novidade")
    ml = cartao("mala", 760, 43, fitas=((0.5, -5),))
    mw, mh = ml.size
    s.cai("MALA", ml, s.q("aponta outra peça"), CX, y1 + 200, rot=-3)
    s.carimbo("nov", "NOVIDADE", qn, CX + 120, y1 + 200 + mh / 2 - 40, rot=-6, esc=0.85)
    s.som("brilho", qn, -6)
    y2 = 1700
    qo = s.q("Olhando para trás")
    doc = documento("COMO O CÉREBRO MEDE", ["olhando para trás:", "+ memórias novas", "= tempo mais longo"], 900,
                    42, corpo=56)
    dw, dh = doc.size
    s.cai("MEDE", doc, qo, CX, y2, rot=2)
    qm = s.q("memórias")
    s.circulo("CM", CX - 40, y2 + 70, 320, 70, qm)
    A = (CX - 600, y1 - 380, CX + 600, y1 + 200 + mh / 2 + 120)
    B = (CX - 600, y2 - dh / 2 - 140, CX + 600, y2 + dh / 2 + 140)
    rota(s, [(0, A), (qo - 4, B)])
    return s


def seg5():
    s = Seg("s5", 37.5, 48.75, (2400, 3200))
    y1 = 780
    pr = cartao("praia", 960, 51, fitas=((0.3, -7), (0.7, 6)))
    pw, ph = pr.size
    s.cai("PRAIA", pr, 0, CX, y1, rot=-2)
    s.etiqueta("FER", ["FÉRIAS"], 2, CX - 300, y1 - ph / 2 - 20, rot=-4, sem=52, corpo=(70, 30))
    s.etiqueta("RAP", ["PASSAM RÁPIDO"], s.q("passam rápido"), CX + 200, y1 + ph / 2 - 10, rot=3, sem=53,
               corpo=(58, 30))
    s.etiqueta("LON", ["PARECEM LONGAS"], s.q("parecem longas"), CX - 160, y1 + ph / 2 + 130, rot=-3, sem=54,
               corpo=(58, 30))
    s.carimbo("par", "PARADOXO DAS FÉRIAS", s.q("É o paradoxo"), CX, y1 + ph / 2 + 330, rot=-5, esc=0.58,
              corpo=96)
    y2 = 2250
    qr = s.q("Na rotina")
    s.letras("ROT", "ROTINA", qr, CX, y2 - 380, corpo=120, cor=CANETA, italico=False)
    for i, d in enumerate(["SEG", "TER", "QUA", "QUI", "SEX"]):
        s.etiqueta(f"D{i}", [d], s.q("os dias se repetem") + i * 3, CX - 400 + i * 200, y2 - 150, rot=(-3, 2, -2,
                   3, -1)[i], sem=55 + i, corpo=(50, 30))
    qg = s.q("guarda pouca coisa")
    s.etiqueta("POU", ["POUCAS MEMÓRIAS"], qg, CX, y2 + 40, rot=-2, sem=61, corpo=(62, 30))
    qa = s.q("o ano encolhe")
    s.letras("ENC", "O ANO ENCOLHE", qa, CX, y2 + 260, corpo=90, italico=False)
    A = (CX - 600, y1 - ph / 2 - 140, CX + 600, y1 + ph / 2 + 160)
    A2 = (CX - 600, y1, CX + 600, y1 + ph / 2 + 460)
    B = (CX - 600, y2 - 520, CX + 600, y2 + 380)
    rota(s, [(0, A), (s.q("parecem longas") - 2, A2), (qr - 4, B)])
    s.trans.append(M.Transicao(qr - 8, qr, "rasgo"))
    return s


def seg6():
    s = Seg("s6", 48.75, 57.25, (2400, 2800))
    y1 = 760
    s.etiqueta("KAN", ["UNIVERSIDADE DO KANSAS"], 2, CX, y1 - 260, rot=-3, sem=62, corpo=(62, 30))
    doc = documento("2026", ["igual, igual, igual,", "igual, igual, igual..."], 880, 63, corpo=56)
    dw, dh = doc.size
    qb = s.q("um bloco só")
    s.cai("BLOCO", doc, 8, CX, y1 + 60, rot=2)
    s.circulo("CB", CX, y1 + 100, 420, 170, qb)
    s.etiqueta("IG", ["TUDO IGUAL"], s.q("tudo igual"), CX - 260, y1 + 60 - dh / 2 - 20, rot=-4, sem=66, corpo=(60, 30))
    s.etiqueta("BL", ["UM BLOCO SÓ"], qb + 4, CX + 240, y1 + 60 + dh / 2 + 10, rot=4, sem=64, corpo=(60, 30))
    qs = s.q("sente que ele passou")
    s.carimbo("mr", "PASSA MAIS RÁPIDO", qs + 6, CX, y1 + 60 + dh / 2 + 200, rot=-6, esc=0.62, corpo=100)
    A = (CX - 600, y1 - 420, CX + 600, y1 + dh / 2 + 160)
    B = (CX - 600, y1 - 100, CX + 600, y1 + dh / 2 + 420)
    rota(s, [(0, A), (qs - 2, B)])
    return s


def seg7():
    s = Seg("s7", 57.25, DUR, (2400, 3200))
    y1 = 760
    s.letras("BOA", "A BOA NOTÍCIA", 0, CX, y1 - 380, corpo=100, cor=CANETA, italico=False)
    fg = cartao("fogos", 560, 71, fitas=((0.5, -5),))
    fw_, fh_ = fg.size
    qe = s.q("esticar o tempo")
    s.cai("FOG", fg, qe - 4, CX - 300, y1 + 120, rot=-3)
    s.etiqueta("EST", ["ESTICAR", "O TEMPO"], qe + 2, CX + 300, y1 - 120, rot=3, sem=72, corpo=(66, 66))
    for i, (fr, t) in enumerate([("Coisas novas", "COISAS NOVAS"), ("lugares novos", "LUGARES NOVOS"),
                                 ("atenção no agora", "ATENÇÃO NO AGORA")]):
        s.etiqueta(f"T{i}", [t], s.q(fr), CX + 300, y1 + 100 + i * 150, rot=(-3, 2, -2)[i], sem=73 + i,
                   corpo=(48, 30))
    y2 = 2000
    qv = s.q("este ano voou")
    s.letras("VOOU", "VOOU?", qv, CX - 200, y2 - 120, corpo=150, cor=CANETA, italico=False)
    s.letras("ARR", "OU SE ARRASTOU?", s.q("se arrastou"), CX, y2 + 120, corpo=96, italico=False)
    s.etiqueta("CONTA", ["CONTA AQUI"], s.q("Conta aqui"), CX + 200, y2 + 330, rot=-4, sem=77, corpo=(70, 30))
    A = (CX - 600, y1 - 520, CX + 600, y1 + fh_ / 2 + 240)
    B = (CX - 600, y2 - 380, CX + 600, y2 + 480)
    rota(s, [(0, A), (s.q("E pra você") - 2, B)])
    return s


SEGS = [seg1, seg2, seg3, seg4, seg5, seg6, seg7]
