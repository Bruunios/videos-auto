"""EXEMPLO COMPLETO (canal ARQUIVO): "O Exército Fantasma", 131,5 s, 9 segmentos.
Copie a estrutura: cada segmento cobre um trecho contínuo da narração (t0 do seguinte = t1 do anterior, múltiplos de
0,25 s, o último termina em DUR), tem o seu mundo de papel, 2 a 4 áreas e uma câmera que vai de área em área no
tempo das frases (s.q("trecho literal da narração")). Fotos em fotos/ok/ (nome sem extensão).
"""
from kit import *  # noqa: F401,F403

def seg1():
    s = Seg("s1", 0.0, 13.25, (2400, 2600))
    cx, cy = 1200, 1450
    sher = PC.cartao(Image.open(foto("sherman", "ponte_reno", "frame_tanque")), 1250, semente=21, sepia=True,
                     fitas=((0.2, -10), (0.8, 8)))
    sw, sh = sher.size
    s.add(C.cai("FOTO1", sher, 0, cx, cy, rot=-2, de_y=-160))
    q = s.q("nunca disparou")
    a, b = (cx - sw * 0.36, cy - sh * 0.3), (cx + sw * 0.36, cy + sh * 0.28)
    s.add(C.Traco("X1", [a, b], q, q + 8, cor=CANETA, espessura=34).camada)
    s.add(C.Traco("X2", [(b[0], a[1]), (a[0], b[1])], q + 6, q + 14, cor=CANETA, espessura=34).camada)
    qv = s.q("de verdade")
    s.carimbo("tiro", "0 TIROS", qv, cx + 250, cy + sh * 0.42, rot=-7, esc=0.62)
    qa = s.q("mil novecentos e quarenta e quatro")
    s.add(C.letras("ANO", "1944", qa, cx, cy - sh / 2 - 260, corpo=330, cor=(120, 92, 56), mundo=True, passo=2,
                   fonte_nome="PlayfairDisplay-Italic[wght].ttf"))
    qe = s.q("Estados Unidos")
    s.add(C.cai("ET_EUA", etq(["ESTADOS UNIDOS"], 31), qe, cx - 330, cy - sh / 2 + 10, rot=-4, **ET))
    qu = s.q("unidade secreta")
    patch = PC.recorte(foto("patch"), alt=520, semente=12, envelhece=False)
    s.add(C.cai("PATCH", patch, qu, cx + 360, cy + 140, rot=6, de_y=-200, sombra=(14, 24, 0.35)))
    s.carimbo("secreto", "SECRETO", s.q("secreta"), cx - 220, cy + 120, rot=-9, esc=0.7)
    qh = s.q("mil e cem homens")
    s.add(C.contador("CONT_H", qh, qh + 16, 10 ** 6, 1100, lambda v: f"{int(v):,} HOMENS".replace(",", "."),
                     x=cx - 120, y=cy + sh / 2 + 70, corpo=70, mundo=True, largura_ref="1.100 HOMENS"))
    A = Q((cx - sw / 2 - 40, cy - sh / 2 - 60, cx + sw / 2 + 40, cy + sh / 2 + 60))
    B = Q((cx - sw / 2 - 60, cy - sh / 2 - 560, cx + sw / 2 + 60, cy + sh / 2 + 40), f=0.97)
    Cc = Q((cx - 700, cy - sh / 2 - 120, cx + 700, cy + sh / 2 + 200), f=0.95)
    s.cam = (C.Camera().plano(0, A, "lin").plano(qa - 6, deriva(A, 1.05), "io").plano(qa + 8, B, "lin")
             .plano(qu - 6, deriva(B, 1.03), "io").plano(qu + 6, Cc, "lin").plano(s.n, deriva(Cc, 1.05), "segura")
             .montar())
    return s


def seg2():
    s = Seg("s2", 13.25, 24.75, (2600, 2800))
    cx, cy = 1300, 1100
    trip = PC.cartao(Image.open(foto("tripulacao", "sherman", "frame_tanque")), 820, semente=23, sepia=True,
                     fitas=((0.5, -6),))
    tw, th = trip.size
    s.add(C.cai("FOTO2", trip, 0, cx, cy, rot=2))
    lab = etq(["SOLDADOS COMUNS"], 41)
    s.add(C.cai("ET_COMUNS", lab, 2, cx, cy + th / 2 - 30, rot=-2, **ET))
    q = s.q("não eram")
    lw = lab.size[0]
    s.add(C.Traco("RISCO", [(cx - lw / 2 + 20, cy + th / 2 - 34), (cx + lw / 2 - 20, cy + th / 2 - 40)], q, q + 8,
                  cor=CANETA, espessura=22).camada)
    profs = [("pintores", "PINTORES", (-330, 560), -5), ("desenhistas", "DESENHISTAS", (300, 640), 4),
             ("estudantes de arte", "ESTUDANTES DE ARTE", (-200, 780), 3),
             ("engenheiros de som", "ENGENHEIROS DE SOM", (180, 920), -4), ("atores", "ATORES", (-120, 1060), 5)]
    for i, (fr, txt, (dx, dy), r) in enumerate(profs):
        s.add(C.cai(f"ET_P{i}", etq([txt], 50 + i, corpo=(60, 30)), s.q(fr), cx + dx, cy + dy, rot=r, **ET))
    qat = s.q("atores")
    s.add(C.circulo("CIRC_AT", cx - 120, cy + 1060, 210, 70, qat + 4, qat + 14, espessura=14))
    qm = s.q("enganar o exército alemão")
    s.carimbo("missao", "MISSÃO: ENGANAR", qm, cx, cy + 1300, rot=-5, esc=0.62, corpo=110)
    A = Q((cx - 520, cy - th / 2 - 80, cx + 520, cy + th / 2 + 80))
    B = Q((cx - 640, cy + 420, cx + 640, cy + 1160))
    Cc = Q((cx - 640, cy + 700, cx + 640, cy + 1460))
    q1 = s.q("pintores")
    s.cam = (C.Camera().plano(0, A, "lin").plano(q1 - 8, deriva(A, 1.04), "io").plano(q1 + 4, B, "lin")
             .plano(qm - 8, deriva(B, 1.03), "io").plano(qm + 2, Cc, "lin").plano(s.n, deriva(Cc, 1.05), "segura")
             .montar())
    return s


def seg3():
    s = Seg("s3", 24.75, 42.25, (5200, 2800))
    AX, BX, CX_, Y = 900, 2600, 4200, 1400
    s.carimbo("louco", "LOUCURA?", s.q("loucura"), AX, Y - 620, rot=-6, esc=0.55, raj=False)
    fr = PC.cartao(Image.open(foto("frame_tanque")), 1150, semente=24, sepia=True, fitas=((0.15, -8), (0.85, 10)))
    fw, fh = fr.size
    s.add(C.cai("FRAME", fr, s.q("campo de batalha"), AX, Y, rot=-2))
    qb = s.q("de borracha")
    s.add(C.cai("ET_BORR", etq(["BORRACHA"], 61, corpo=(64, 30)), qb, AX + 260, Y + fh / 2 - 10, rot=4, **ET))
    tq = PC.recorte(foto("tanque"), larg=1150, semente=13, sepia=True)
    qar = s.q("Enchiam tudo com ar")
    L = M.Camada("TANQUE_INF", tq, qar, 10 ** 6, boil="obj", sombra=(12, 24, 0.3), chaves={
        "x": C.k((qar, BX, "segura")), "y": C.k((qar, Y + 60, "segura")),
        "s": C.k((qar, 0.12, "out"), (qar + 8, 0.45, "io"), (qar + 14, 0.62, "out"), (qar + 22, 0.92, "back"),
                 (qar + 30, 1.0, "segura")),
        "sx": C.k((qar, 0.7, "io"), (qar + 10, 1.12, "io"), (qar + 20, 0.94, "io"), (qar + 30, 1.0, "segura")),
        "rot": C.k((qar, -6, "io"), (qar + 16, 3, "io"), (qar + 30, 0, "segura"))})
    s.add(L)
    s.som("ar", qar, -2)
    s.add(C.cai("ET_AR", etq(["+ AR"], 62, corpo=(70, 30)), qar + 18, BX - 420, Y - 380, rot=-6, **ET))
    qn = s.q("onde antes não havia nada")
    s.add(C.cai("ET_NADA", etq(["NADA AQUI"], 63, corpo=(58, 30)), qn + 4, CX_, Y, rot=-3, fim=s.q("surgia") + 2,
                **ET))
    qs = s.q("surgia uma divisão")
    mini = PC.recorte(foto("tanque"), larg=520, semente=14, sepia=True, borda=8)
    pos = [(-520, -520), (60, -560), (560, -470), (-560, -40), (-20, 10), (520, 40), (-480, 460), (40, 500),
           (560, 520), (-260, 900), (300, 920)]
    for i, (dx, dy) in enumerate(pos):
        s.add(C.cai(f"DIV_{i}", mini, qs + i * 2, CX_ + dx, Y - 120 + dy, rot=(i * 7) % 11 - 5, de_y=-120,
                    sombra=(8, 16, 0.3), esc=0.85 + 0.05 * (i % 3)))
    qv = s.q("Vistos de cima")
    vis = M.Camada("VISOR", visor(), qv, s.n, mundo=False, boil=None, chaves={
        "op": C.k((qv, 0.0, "lin"), (qv + 4, 1.0, "segura"))})
    s.add(vis)
    s.som("obturador", qv + 2, -4)
    qr = s.q("pareciam absolutamente reais")
    s.add(C.circulo("CIRC_R1", CX_ - 20, Y - 110, 300, 170, qr - 6, qr + 6, espessura=16))
    s.carimbo("reais", "REAIS?", s.q("absolutamente reais", fim=True, desloc=-0.3), CX_ + 120, Y + 640, rot=-8,
            esc=0.75)
    A = Q((AX - fw / 2 - 40, Y - 760, AX + fw / 2 + 40, Y + fh / 2 + 120))
    B = Q((BX - 720, Y - 560, BX + 720, Y + 600))
    Cc = Q((CX_ - 800, Y - 820, CX_ + 800, Y + 1000))
    alto = (Cc[0] * 0.62, CX_, Y)
    s.cam = (C.Camera().plano(0, A, "lin").plano(qar - 10, deriva(A, 1.04), "lin").plano(qar - 2, B, "lin")
             .plano(qn - 6, deriva(B, 1.04), "lin").plano(qn + 2, Cc, "lin").plano(qv - 2, deriva(Cc, 1.03), "io")
             .plano(qv + 16, alto, "lin").plano(s.n, deriva(alto, 1.06), "segura").montar())
    s.trans.append(M.Transicao(qar - 10, qar - 2, "empurra", direcao=(-1, 0)))
    return s


def seg4():
    s = Seg("s4", 42.25, 63.0, (5000, 2800))
    AX, BX, CX_, Y = 900, 2500, 4100, 1400
    veic = PC.cartao(Image.open(foto("jeep_frame", "camuflagem", "frame_tanque")), 1000, semente=25, sepia=True)
    vw, vh = veic.size
    s.add(C.cai("VEIC", veic, 0, AX, Y - 120, rot=2))
    qc = s.q("Caminhões com alto-falantes")
    s.add(C.cai("ET_AF", etq(["ALTO-FALANTES", "gigantes"], 64, corpo=(60, 36)), qc + 4, AX - 140,
                Y + vh / 2 - 40, rot=-4, **ET))
    s.add(C.ondas("ONDAS1", AX + vw / 2 - 40, Y - 160, qc + 6, s.q("pontes sendo") + 30, raio=520, n=3, cor=CANETA,
                  espessura=14, periodo=14))
    qt = s.q("tanques se movendo")
    mini = PC.recorte(foto("tanque"), larg=560, semente=15, sepia=True, borda=8)
    s.add(C.desliza("TQ_MOV", mini, qt, (AX + 1300, Y + 560), (AX + 700, Y + 560), dur=14, rot=-2))
    qp = s.q("pontes sendo montadas")
    pt = PC.cartao(Image.open(foto("ponte_reno")), 1050, semente=26, sepia=True, fitas=((0.3, -9), (0.7, 7)))
    pw_, ph_ = pt.size
    s.add(C.cai("PONTE", pt, qp, BX, Y - 160, rot=-2))
    qn = s.q("a noite inteira")
    s.add(C.cai("ET_NOITE", etq(["A NOITE INTEIRA"], 65, corpo=(58, 30)), qn, BX + 120, Y + ph_ / 2 - 120, rot=3,
                **ET))
    qk = s.q("quilômetros de distância")
    seta = C.Traco("SETA_KM", [(AX + 380, Y + 900), (1700, Y + 980), (2300, Y + 940), (BX + 520, Y + 860)],
                   qk - 4, qk + 14, cor=CANETA, espessura=22, seta=True, suave=True)
    s.add(seta.camada)
    s.add(C.cai("ET_KM", etq(["QUILÔMETROS"], 66, corpo=(60, 30)), qk + 10, 1750, Y + 1080, rot=-3, **ET))
    qr = s.q("operadores de rádio")
    rd = PC.cartao(Image.open(foto("radio", "camuflagem")), 900, semente=27, sepia=True)
    rw, rh = rd.size
    s.add(C.cai("RADIO", rd, qr, CX_ - 120, Y - 380, rot=2))
    qm = s.q("mensagens falsas")
    tel = documento("MENSAGEM", ["DIVISÃO EM POSIÇÃO", "ATAQUE AO AMANHECER", "AGUARDEM ORDENS", "STOP"], 960, 9,
                    corpo=52)
    s.add(C.cai("TELEG", tel, qm - 6, CX_ + 150, Y + 520, rot=-3))
    s.carimbo("falso", "FALSO", s.q("falsas", fim=True), CX_ + 230, Y + 560, rot=-12, esc=0.8)
    qi = s.q("unidades reais")
    s.add(C.cai("ET_UR", etq(["IMITANDO UNIDADES REAIS"], 67, corpo=(48, 30)), qi - 4, CX_ - 60, Y + 1020, rot=2,
                **ET))
    A = Q((AX - vw / 2 - 60, Y - vh / 2 - 220, AX + vw / 2 + 360, Y + vh / 2 + 300))
    A2 = Q((AX - 300, Y - 420, AX + 1500, Y + 820))
    B = Q((BX - 640, Y - ph_ / 2 - 260, BX + 640, Y + ph_ / 2 + 120))
    K = Q((AX + 200, Y + 300, BX + 700, Y + 1250))
    Cc = Q((CX_ - 560, Y - rh / 2 - 420, CX_ + 560, Y + 1100))
    s.cam = (C.Camera().plano(0, A, "lin").plano(qt - 6, deriva(A, 1.04), "io").plano(qt + 4, A2, "lin")
             .plano(qp - 6, deriva(A2, 1.02), "io").plano(qp + 4, B, "lin").plano(qk - 8, deriva(B, 1.04), "io")
             .plano(qk + 4, K, "lin").plano(qr - 8, deriva(K, 1.03), "lin").plano(qr + 2, Cc, "lin")
             .plano(s.n, deriva(Cc, 1.05), "segura").montar())
    s.trans.append(M.Transicao(qr - 8, qr + 2, "rasgo", semente=7))
    return s


def seg5():
    s = Seg("s5", 63.0, 75.75, (2600, 2800))
    cx, cy = 1300, 1250
    rel = documento("RELATÓRIO", ["Bar Le Coq, 21h:", "dois soldados falam", "de um ataque ao norte.",
                                  "Tanques vistos", "perto da ponte."], 860, 11, corpo=44)
    rw, rh = rel.size
    s.add(C.cai("ET_MAIS", etq(["E TINHA MAIS..."], 68, corpo=(60, 30)), 0, cx, cy - rh / 2 - 260, rot=-3, **ET))
    s.add(C.cai("ET_CID", etq(["CIDADES PRÓXIMAS"], 69, corpo=(56, 30)), s.q("cidades próximas"), cx - 160,
                cy - rh / 2 - 90, rot=3, **ET))
    qb = s.q("sentavam em bares")
    s.add(C.cai("RELAT", rel, qb, cx, cy + 120, rot=-2))
    qv = s.q("voz alta")
    s.add(C.ondas("ONDAS2", cx - rw / 2 - 40, cy - 40, qv, qv + 60, raio=360, n=3, cor=CANETA, espessura=12, periodo=12))
    s.carimbo("naoexiste", "NÃO EXISTE", s.q("não existiam"), cx + 120, cy + 150, rot=-10, esc=0.62)
    qe = s.q("espiões")
    esp = etq(["ESPIÃO"], 70, corpo=(66, 30))
    s.add(C.cai("ET_ESP", esp, qe, cx + 260, cy + rh / 2 + 470, rot=4, **ET))
    s.add(C.Traco("SETA_ESP", [(cx - 160, cy + rh / 2 + 60), (cx - 60, cy + rh / 2 + 330), (cx + 120,
                                                                                            cy + rh / 2 + 450)],
                  qe - 2, qe + 12, cor=CANETA, espessura=20, seta=True, suave=True).camada)
    s.carimbo("errada", "INFORMAÇÃO ERRADA", s.q("informação errada"), cx, cy + rh / 2 + 700, rot=-4, esc=0.5,
            corpo=110)
    A = Q((cx - 640, cy - rh / 2 - 380, cx + 640, cy + rh / 2 + 260))
    B = Q((cx - 640, cy - 120, cx + 640, cy + rh / 2 + 820))
    s.cam = (C.Camera().plano(0, A, "lin").plano(qe - 12, deriva(A, 1.04), "io").plano(qe, B, "lin")
             .plano(s.n, deriva(B, 1.05), "segura").montar())
    return s


def seg6():
    s = Seg("s6", 75.75, 87.0, (2600, 2800))
    cx, cy = 1300, 1350
    tq = PC.recorte(foto("tanque"), larg=1100, semente=16, sepia=True)
    tw, th = tq.size
    qf = s.q("dois franceses")
    s.add(C.cai("ET_FR", etq(["2 FRANCESES"], 71, corpo=(60, 30)), qf, cx - 260, cy - th / 2 - 260, rot=-4, **ET))
    ql = s.q("levantando um tanque")
    q4 = s.q("quatro soldados")
    for i in range(4):
        x = cx - 360 + i * 240
        s.add(C.Traco(f"UP{i}", [(x, cy + th / 2 + 230), (x, cy + th / 2 + 40)], q4 + i * 2, q4 + i * 2 + 6,
                      cor=CANETA, espessura=22, seta=True).camada)
    L = M.Camada("TANQUE6", tq, 0, 10 ** 6, boil="obj", sombra=(14, 26, 0.32), chaves={
        "x": C.k((0, cx, "segura")), "y": C.k((0, cy, "segura"), (ql, cy, "io"), (ql + 14, cy - 150, "segura")),
        "rot": C.k((0, 0, "segura"), (ql, 0, "io"), (ql + 14, -3, "segura")),
        "sdy": C.k((0, 1, "segura"), (ql, 1, "io"), (ql + 14, 5, "segura")),
        "sbl": C.k((0, 1, "segura"), (ql, 1, "io"), (ql + 14, 2.4, "segura")),
        "sop": C.k((0, 1, "segura"), (ql, 1, "io"), (ql + 14, 0.6, "segura"))})
    s.add(L)
    s.som("levanta", ql + 2, 0)
    qt = s.q("quarenta toneladas")
    s.add(C.contador("CONT_T", qt, qt + 14, 10 ** 6, 40, lambda v: f"{int(v)} TONELADAS", x=cx + 220,
                     y=cy - th / 2 - 120, corpo=70, mundo=True, largura_ref="40 TONELADAS"))
    qr = s.q("Um soldado só respondeu")
    frase = documento("RESPOSTA", ["\"Os americanos são", " muito fortes.\""], 880, 13, corpo=52)
    s.add(C.cai("RESP", frase, qr + 6, cx, cy + th / 2 + 520, rot=-2))
    s.carimbo("fortes", "MUITO FORTES", s.q("muito fortes"), cx + 150, cy + th / 2 + 760, rot=-8, esc=0.5)
    A = Q((cx - 640, cy - th / 2 - 380, cx + 640, cy + th / 2 + 300))
    B = Q((cx - 640, cy - th / 2 - 120, cx + 640, cy + th / 2 + 900))
    s.cam = (C.Camera().plano(0, A, "lin").plano(qr - 4, deriva(A, 1.05), "io").plano(qr + 8, B, "lin")
             .plano(s.n, deriva(B, 1.04), "segura").montar())
    return s


def seg7():
    s = Seg("s7", 87.0, 107.25, (3000, 3200))
    mp, rio_x = mapa_rio("Rio Reno")
    mw, mh = mp.size
    cx, cy = 1500, 1650
    ox, oy = cx - mw / 2, cy - mh / 2
    W_ = lambda fx, fy: (ox + fx * mw, oy + fy * mh)                     # noqa: E731
    rio = lambda fy: (ox + rio_x(fy * mh), oy + fy * mh)                 # noqa: E731
    s.add(C.cai("MAPA", mp, 0, cx, cy, rot=0.6, de_y=-120, boil="paper", sombra=(8, 20, 0.22)))
    s.add(C.letras("ANO45", "1945", s.q("março"), cx, oy - 70, corpo=300, cor=(120, 92, 56), mundo=True, passo=2,
                   fonte_nome="PlayfairDisplay-Italic[wght].ttf"))
    qrn = s.q("rio Reno")
    rx, ry = rio(0.5)
    s.add(C.circulo("CIRC_RENO", rx, ry, 150, 260, qrn, qrn + 10, espessura=16))
    qf = s.q("Exército Fantasma fingiu")
    patch = PC.recorte(foto("patch"), alt=360, semente=17, envelhece=False)
    px, py = W_(0.2, 0.2)
    s.add(C.cai("PATCH7", patch, qf, px, py, rot=-6, de_y=-160, sombra=(12, 20, 0.35)))
    qd = s.q("duas divisões")
    mini = PC.recorte(foto("tanque"), larg=240, semente=18, sepia=True, borda=6)
    for g, (gx, gy) in enumerate(((0.16, 0.36), (0.3, 0.27))):
        for i in range(4):
            x, y = W_(gx + (i % 2) * 0.11 - 0.05, gy + (i // 2) * 0.06)
            s.add(C.cai(f"DV{g}_{i}", mini, qd + g * 8 + i * 2, x, y, rot=(i * 5) % 9 - 4, de_y=-80,
                        sombra=(6, 12, 0.3)))
    qh = s.q("dezenas de milhares")
    s.add(C.cai("ET_MIL", etq(["DEZENAS DE MILHARES"], 72, corpo=(48, 30)), qh, *W_(0.27, 0.45), rot=-3, **ET))
    qal = s.q("mandaram suas tropas")
    for i, (fy, ty) in enumerate(((0.32, 0.30), (0.46, 0.36), (0.6, 0.42))):
        a = W_(0.95, fy)
        b = (rio(ty)[0] + 140, rio(ty)[1])
        s.add(C.Traco(f"AL{i}", [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 40), b], qal + i * 4, qal + i * 4 + 14,
                      espessura=24, cor=(40, 34, 30), seta=True, tracejado=(34, 22), suave=True).camada)
    s.add(C.cai("ET_AL", etq(["ALEMÃES"], 73, corpo=(56, 30)), qal + 4, *W_(0.82, 0.24), rot=4, **ET))
    qat = s.q("atravessou o rio")
    a0 = W_(0.12, 0.86)
    a1 = rio(0.82)
    a2 = W_(0.86, 0.76)
    ata = C.Traco("ATAQUE", [a0, (a1[0] - 220, a1[1] + 30), (a1[0] + 220, a1[1] - 20), a2], qat - 6, qat + 22,
                  cor=CANETA, espessura=40, seta=True, tam_seta=70, suave=True)
    s.add(ata.camada)
    qlo = s.q("longe")
    pt = PC.cartao(Image.open(foto("reno_wesel", "ponte_reno")), 620, semente=28, sepia=True, fitas=((0.5, -8),))
    s.add(C.cai("FOTO_REN", pt, qlo, *W_(0.5, 0.64), rot=3))
    s.carimbo("resist", "MENOS RESISTÊNCIA", s.q("menos resistência"), *W_(0.5, 0.93), rot=-5, esc=0.48, corpo=110)
    TODO = Q((ox - 40, oy - 360, ox + mw + 40, oy + mh + 40))
    NORTE = Q((ox, oy + 0.08 * mh, ox + mw, oy + 0.58 * mh))
    SUL = Q((ox, oy + 0.52 * mh, ox + mw, oy + mh + 120))
    s.cam = (C.Camera().plano(0, TODO, "lin").plano(qf - 8, deriva(TODO, 1.03), "io").plano(qf + 4, NORTE, "lin")
             .plano(qat - 12, deriva(NORTE, 1.03), "io").plano(qat + 2, SUL, "lin")
             .plano(s.n, deriva(SUL, 1.04), "segura").montar())
    return s


def seg8():
    s = Seg("s8", 107.25, 124.5, (2600, 3000))
    cx, cy = 1300, 1300
    trip = PC.cartao(Image.open(foto("tripulacao", "sherman")), 700, alt=520, semente=29, sepia=True,
                     fitas=((0.5, -6),))
    s.add(C.cai("FOTO8", trip, 0, cx, cy - 820, rot=-3))
    s.carimbo("vidas", "MILHARES DE VIDAS", s.q("milhares de vidas"), cx + 40, cy - 640, rot=-6, esc=0.6, corpo=110)
    pasta = documento("ARQUIVO 23", ["Unidade: Tropas Especiais", "Status: ----------", "Acesso: NEGADO"], 900, 15,
                      corpo=44)
    pw_, ph_ = pasta.size
    qn = s.q("ninguém podia contar")
    s.add(C.cai("PASTA", pasta, qn - 4, cx, cy - 120, rot=-2))
    s.carimbo("confid", "CONFIDENCIAL", s.q("contar nada"), cx + 60, cy - 40, rot=-12, esc=0.68)
    qa = s.q("mais de cinquenta anos")
    s.add(C.contador("CONT_ANOS", qa, qa + 24, 10 ** 6, 50, lambda v: f"{int(v)} ANOS", x=cx - 200, y=cy + 330,
                     corpo=76, mundo=True, largura_ref="50 ANOS"))
    q96 = s.q("mil novecentos e noventa e seis")
    s.add(C.letras("A96", "1996", q96, cx + 230, cy + 520, corpo=220, cor=CANETA, mundo=True, passo=2))
    q22 = s.q("dois mil e vinte e dois")
    med = PC.recorte(foto("medalha"), alt=560, semente=19, envelhece=False, borda=10)
    s.add(C.cai("MEDALHA", med, q22, cx, cy + 1160, rot=-4, de_y=-200, sombra=(14, 24, 0.35)))
    s.add(C.letras("A22", "2022", q22 + 4, cx, cy + 800, corpo=150, cor=(120, 92, 56), mundo=True, passo=2))
    qm = s.q("Medalha de Ouro")
    s.add(C.cai("ET_MED", etq(["MEDALHA DE OURO", "do Congresso americano"], 74, corpo=(52, 34)), qm, cx,
                cy + 1500, rot=3, **ET))
    A = Q((cx - 600, cy - 1180, cx + 600, cy + ph_ / 2 + 40))
    B = Q((cx - 640, cy - 300, cx + 640, cy + 700))
    Cc = Q((cx - 640, cy + 640, cx + 640, cy + 1640))
    s.cam = (C.Camera().plano(0, A, "lin").plano(qa - 8, deriva(A, 1.03), "io").plano(qa + 2, B, "lin")
             .plano(q22 - 10, deriva(B, 1.03), "io").plano(q22, Cc, "lin").plano(s.n, deriva(Cc, 1.05), "segura")
             .montar())
    s.trans.append(M.Transicao(q22 - 10, q22, "empurra", direcao=(0, -1)))
    return s


def seg9():
    s = Seg("s9", 124.5, DUR, (2200, 2600))
    cx, cy = 1100, 1250
    patch = PC.recorte(foto("patch"), alt=700, semente=20, envelhece=False)
    s.add(C.cai("PATCH9", patch, 0, cx, cy - 160, rot=-3, de_y=-200, sombra=(16, 28, 0.35)))
    qm = s.q("mentiras bem contadas")
    s.add(C.letras("PERG", "MENTIRAS?", qm, cx, cy + 420, corpo=150, cor=CANETA, mundo=True, passo=2))
    qv = s.q("vencida")
    s.add(C.circulo("CIRC9", cx, cy - 160, 380, 420, qv, qv + 14, espessura=16))
    A = Q((cx - 600, cy - 560, cx + 600, cy + 700))
    s.cam = C.Camera().plano(0, A, "lin").plano(s.n, deriva(A, 1.08), "segura").montar()
    return s


SEGS = [seg1, seg2, seg3, seg4, seg5, seg6, seg7, seg8, seg9]
