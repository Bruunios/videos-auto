from scene_base import *
from bg26 import *

AM, VM, VD, AZ, RS, RX = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#b88aff"


def dedo(cx, cy, s=1.0, rot=-20, t_in=0.1):
    return propP(cursed_finger(0, 0, s, rot), cx, cy, 520 * s, 300 * s, "float", t_in=t_in)


def maldicao(cx, cy, s=1.0, t_in=0.1, eyes=3):
    return propP(curse_blob(0, 0, s, "#4a2a5a", eyes), cx, cy, 500 * s, 440 * s, "float", t_in=t_in)


def caixa(cx, cy, s=1.0, shut=True, t_in=0.1):
    return propP(prison_cube(0, 0, s, shut), cx, cy, 560 * s, 560 * s, "float", t_in=t_in)


SCENES = [
    # GANCHO
    dict(at="Ele engoliu o dedo do demônio", bg=domain_bg(), actors=[A("yuji_c", "surprised", 540, 2050, 2.6, no_gesture=True), dedo(760, 700, 0.9, -30, 0.0)],
         fg=label("ENGOLIU", 380, 180, VM) + label("O DEDO", 540, 130) + label("JUJUTSU KAISEN", 1330, 80, RX),
         fg_delay=0, fg_enter=False, cam="punch", flash=True, shake=True, sfx=[("boom", 0.0, 0.5), ("glitch", 0.5, 0.4)]),
    dict(at="mais perigoso da história", bg=domain_bg("#2a0a14", "#8a1a2a"), actors=[dedo(540, 1000, 1.5, -15, 0.0)],
         fg=label("O MAIS PERIGOSO", 480, 95, VM) + label("DA HISTÓRIA", 600, 90), fg_delay=0.1, cam="in", glow=True, sfx=[("riser", 0.0, 0.45), ("impact", 0.9, 0.4)]),
    dict(at="E não morreu", bg=paper_bg("#1a1424"), actors=[A("yuji_c", "smile", 540, s=1.6, pose="hips")],
         fg=stamp("VIVO", VD, 540, 460, 160, -8), fg_delay=0.2, cam="punch", sfx=[("pop", 0.2, 0.45), ("ding", 0.7, 0.35)]),
    dict(at="Yuji Itadori é só um estudante", bg=school(), actors=[A("yuji_c", "happy", 540, s=1.6, pose="wave")],
         fg=label("YUJI ITADORI", 500, 110, AM) + label("versão animada do Studio Anime Flash", 1700, 38), fg_delay=0.1, cam="out",
         sfx=[("whoosh", 0.0, 0.4), ("pop", 0.6, 0.4)]),
    dict(at="até que maldições invadem a escola", bg=school(), actors=[maldicao(300, 900, 1.0, 0.0), maldicao(800, 1000, 0.8, 0.3, 2)],
         fg=label("MALDIÇÕES!", 480, 130, RX), fg_delay=0.1, cam="in", shake=True, tint="#2a0e2a", sfx=[("glitch", 0.0, 0.4), ("boom", 0.5, 0.45)]),
    dict(at="Pra salvar os amigos", bg=school(), actors=[A("megumi_c", "scared", 300, s=1.3, pose="scared"), A("nobara_c", "scared", 780, s=1.3, flip=True, pose="head_hold")],
         fg=label("OS AMIGOS", 480, 120, AM) + label("SOCORRO!", 620, 90, VM), fg_delay=0.1, cam="out", sfx=[("pop", 0.1, 0.4), ("heartbeat", 0.8, 0.4)]),
    dict(at="ele come um dedo do Sukuna", bg=domain_bg(), actors=[A("yuji_c", "determined", 360, s=1.45, pose="reach"), dedo(800, 900, 0.8, 20, 0.1)],
         fg=label("NHAC!", 420, 170, VM), fg_delay=0.1, cam="punch", flash=True, shake=True, sfx=[("pop", 0.1, 0.45), ("boom", 0.6, 0.5)]),
    dict(at="o Rei das Maldições", bg=domain_bg("#2a0a14", "#8a1a2a"), actors=[A("sukuna_c", "evil", 540, 2050, 2.6, no_gesture=True)],
         fg=label("SUKUNA", 420, 180, VM) + label("REI DAS MALDIÇÕES", 560, 70), fg_delay=0.0, cam="in", glow=True, tint="#3a0a14",
         sfx=[("glitch", 0.0, 0.45), ("heartbeat", 0.8, 0.4)]),
    dict(at="Agora o Sukuna mora dentro dele", bg=paper_bg("#1a1424"), actors=[A("yuji_c", "scared", 300, s=1.35, pose="head_hold"), A("sukuna_c", "evil", 780, s=1.35, flip=True, pose="cross")],
         fg=label("DENTRO DELE", 420, 130, VM) + label("=", 1000, 200, AM), fg_delay=0.1, cam="out", sfx=[("glitch", 0.1, 0.4), ("pop", 0.9, 0.35)]),
    dict(at="A sentença", bg=paper_bg("#2a1a20"), actors=[A("juiz_toga", "angry", 540, s=1.5, pose="point"), propP(gavel(0, 0, 1.0), 860, 900, 340, 300, "float", t_in=0.1)],
         fg=label("A SENTENÇA:", 480, 120, AM), fg_delay=0.1, cam="in", sfx=[("impact", 0.1, 0.4)]),
    dict(at="morte", bg=paper_bg("#2a0a14"), actors=[A("yuji_c", "sad", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("MORTE", VM, 540, 460, 180, -8), fg_delay=0.0, cam="punch", flash=True, shake=True, sfx=[("boom", 0.0, 0.5), ("heartbeat", 0.6, 0.4)]),
    dict(at="Mas existe uma saída", bg=school(), actors=[A("yuji_c", "surprised", 540, s=1.6, pose="point_up")],
         fg=label("UMA SAÍDA...", 480, 120, VD), fg_delay=0.1, cam="in", sfx=[("riser", 0.0, 0.4), ("ding", 0.7, 0.35)]),
    dict(at="Se o Yuji comer os vinte dedos", bg=paper_bg("#1a1424"), actors=[dedo(x, y, 0.45, r, 0.1 + i * 0.08) for i, (x, y, r) in enumerate(((220, 1150, -30), (540, 1100, 10), (860, 1150, 30), (380, 1350, -10), (700, 1350, 20)))],
         fg=bignum("20", 760, 460, VM) + label("DEDOS", 1000, 110), fg_delay=0.0, cam="punch", sfx=[("tick", 0.0, 0.3), ("tick", 0.25, 0.3), ("tick", 0.5, 0.3), ("tick", 0.75, 0.3)]),
    dict(at="o Sukuna morre junto com ele", bg=domain_bg(), actors=[A("yuji_c", "determined", 300, s=1.35, pose="fist_up"), A("sukuna_c", "angry", 780, s=1.35, flip=True, pose="scared")],
         fg=label("JUNTOS", 420, 160, VM) + broken_heart(540, 640, 0.8), fg_delay=0.1, cam="out", shake=True, sfx=[("impact", 0.1, 0.45), ("boom", 0.8, 0.4)]),
    dict(at="Quem banca essa ideia é o Gojo", bg=school(), actors=[A("gojo_c", "smile", 540, s=1.6, pose="hips")],
         fg=label("GOJO", 480, 190, AZ), fg_delay=0.0, cam="punch", flash=True, fx="sparkle", sfx=[("whoosh", 0.0, 0.4), ("sparkle", 0.5, 0.4)]),
    dict(at="o feiticeiro mais forte do mundo", bg=sky("#1a2a5a", "#6a8ad8"), actors=[propP(infinity_aura(0, 0, 1.0), 540, 950, 700, 700, "float", t_in=0.0), A("gojo_c", "smile", 540, s=1.5, pose="both_up")],
         fg=label("O MAIS FORTE", 380, 130, AM) + icon_star(880, 650, 1.2), fg_delay=0.1, cam="out", glow=True, sfx=[("riser", 0.0, 0.4), ("ding", 0.8, 0.35)]),
    dict(at="de venda nos olhos e poder infinito", bg=sky("#1a2a5a", "#6a8ad8"), actors=[A("gojo_c", "smile", 540, 2050, 2.6, no_gesture=True)],
         fg=label("∞", 560, 260, AZ) + label("PODER INFINITO", 700, 90), fg_delay=0.1, cam="in", glow=True, fx="sparkle", sfx=[("sparkle", 0.1, 0.4), ("glitch", 0.9, 0.35)]),
    dict(at="O Yuji treina", bg=gym(), actors=[A("yuji_c", "determined", 540, s=1.6, pose="fist_up")],
         fg=label("TREINO", 480, 150, AM), fg_delay=0.1, cam="punch", shake=True, sfx=[("impact", 0.1, 0.45), ("impact", 0.5, 0.4)]),
    dict(at="perde amigos", bg=paper_bg("#1a1424"), actors=[A("yuji_c", "cry", 540, s=1.6, pose="head_hold")],
         fg=broken_heart(540, 560, 1.4), fg_delay=0.1, cam="in", fx="rain", tint="#0e1a2e", sfx=[("heartbeat", 0.1, 0.45)]),
    dict(at="e vê o Sukuna usar o corpo dele pra coisas horríveis", bg=domain_bg("#2a0a14", "#8a1a2a"), actors=[A("sukuna_c", "evil", 540, s=1.6, pose="both_up")],
         fg=label("O CORPO DELE", 490, 110, VM) + stamp("HORRÍVEL", VM, 540, 680, 100, -8), fg_delay=0.2, cam="out", shake=True, tint="#3a0a14",
         sfx=[("glitch", 0.1, 0.4), ("boom", 0.9, 0.45), ("heartbeat", 1.6, 0.4)]),
    # RE-GANCHO
    dict(at="Mas segura, que o pior vem agora", bg=paper_bg("#2a0e14"), actors=[A("yuji_c", "scared", 540, 2050, 2.6, no_gesture=True)],
         fg=label("SEGURA...", 380, 150, AM) + label("O PIOR VEM", 540, 120, VM), fg_delay=0.0, cam="punch", flash=True, shake=True, sfx=[("whoosh", 0.0, 0.4), ("boom", 0.5, 0.5)]),
    dict(at="Em Shibuya", bg=tokyo_modern(night=True), fg=label("SHIBUYA", 420, 190, RS) + label("31/10", 600, 90), fg_delay=0.1, cam="drift",
         sfx=[("whoosh", 0.0, 0.4), ("tick", 0.6, 0.3)]),
    dict(at="os vilões montam uma armadilha só pro Gojo", bg=tokyo_modern(night=True), actors=[maldicao(260, 1000, 0.8, 0.0, 2), A("kenjaku_c", "evil", 780, s=1.4, flip=True, pose="point")],
         fg=label("UMA ARMADILHA", 500, 100, VM) + label("SÓ PRO GOJO", 630, 90, AZ), fg_delay=0.1, cam="in", sfx=[("click", 0.1, 0.4), ("heartbeat", 0.9, 0.4), ("tick", 1.5, 0.3)]),
    dict(at="Uma caixa amaldiçoada", bg=domain_bg(), actors=[caixa(540, 1000, 1.3, True, 0.0)],
         fg=label("A CAIXA", 380, 170, RX), fg_delay=0.1, cam="punch", glow=True, sfx=[("glitch", 0.0, 0.45), ("impact", 0.7, 0.4)]),
    dict(at="E o mais forte de todos", bg=sky("#1a2a5a", "#6a8ad8"), actors=[A("gojo_c", "surprised", 540, s=1.6, pose="scared")],
         fg=label("O MAIS FORTE...", 420, 120, AM), fg_delay=0.1, cam="in", sfx=[("riser", 0.0, 0.45)]),
    dict(at="fica preso em um segundo", bg=domain_bg(), actors=[caixa(540, 1000, 1.4, True, 0.0)],
         fg=stamp("PRESO", VM, 540, 420, 170, -8) + label("1 SEGUNDO", 1300, 100, AM), fg_delay=0.0, cam="punch", flash=True, shake=True, sfx=[("boom", 0.0, 0.55), ("click", 0.6, 0.4)]),
    dict(at="Quem armou tudo", bg=paper_bg("#1a1424"), actors=[A("silhueta", "neutral", 540, s=1.6, pose="cross")],
         fg=label("QUEM ARMOU?", 420, 130, AM) + qm(880, 950, 260, VM), fg_delay=0.1, cam="in", sfx=[("riser", 0.1, 0.4), ("tick", 0.8, 0.3)]),
    dict(at="Um feiticeiro de mil anos", bg=domain_bg("#0e0a1a", "#3a1a4a"), actors=[A("kenjaku_c", "evil", 540, 2050, 2.6, no_gesture=True)],
         fg=bignum("1000", 560, 300, RX) + label("ANOS", 760, 110), fg_delay=0.0, cam="punch", glow=True, sfx=[("glitch", 0.0, 0.45), ("boom", 0.4, 0.45)]),
    dict(at="vivendo no corpo do melhor amigo morto do Gojo", bg=paper_bg("#1a1424"), actors=[A("kenjaku_c", "smile", 300, s=1.35, pose="wave"), A("gojo_c", "sad", 780, s=1.35, flip=True, pose="head_hold")],
         fg=label("NO CORPO DO", 500, 100, VM) + label("MELHOR AMIGO", 620, 95, AM), fg_delay=0.1, cam="out", shake=True,
         sfx=[("heartbeat", 0.1, 0.45), ("impact", 1.0, 0.45), ("heartbeat", 1.8, 0.4)]),
    dict(at="Sem o Gojo, o caos explode", bg=ruined_city(), actors=[maldicao(300, 1100, 0.7, 0.0, 2), maldicao(780, 1150, 0.6, 0.2, 3)],
         fg=stamp("CAOS", VM, 540, 440, 180, -8), fg_delay=0.1, cam="punch", flash=True, shake=True, fx="embers", sfx=[("boom", 0.1, 0.55), ("boom", 0.8, 0.4)]),
    dict(at="O Sukuna toma o controle", bg=domain_bg("#2a0a14", "#8a1a2a"), actors=[A("sukuna_c", "evil", 540, 2050, 2.6, no_gesture=True)],
         fg=label("SUKUNA", 400, 170, VM) + label("NO CONTROLE", 540, 100), fg_delay=0.0, cam="in", glow=True, tint="#3a0a14", sfx=[("glitch", 0.0, 0.45), ("heartbeat", 0.8, 0.4)]),
    dict(at="e destrói metade de Shibuya", bg=ruined_city(), actors=[A("sukuna_c", "evil", 540, s=1.5, pose="both_up")],
         fg=label("METADE", 420, 170, VM) + label("DE SHIBUYA", 560, 100, RS), fg_delay=0.1, cam="out", shake=True, flash=True, fx="embers",
         sfx=[("boom", 0.0, 0.55), ("boom", 0.7, 0.45), ("impact", 1.3, 0.4)]),
    dict(at="Quando o Yuji acorda", bg=ruined_city(False), actors=[A("yuji_c", "surprised", 540, s=1.6, pose="scared")],
         fg=label("ACORDOU...", 420, 140, AM), fg_delay=0.1, cam="in", fx="dust", sfx=[("whoosh", 0.0, 0.4), ("heartbeat", 0.7, 0.4)]),
    dict(at="a culpa é dele", bg=ruined_city(False), actors=[A("yuji_c", "cry", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("CULPA", VM, 540, 460, 160, -8), fg_delay=0.0, cam="punch", shake=True, fx="rain", tint="#0e1a2e", sfx=[("impact", 0.0, 0.5)]),
    dict(at="Mesmo assim, ele levanta", bg=ruined_city(False), actors=[A("yuji_c", "determined", 540, s=1.6, pose="fist_up")],
         fg=label("DE PÉ", 420, 180, VD), fg_delay=0.1, cam="up", fx="sparkle", sfx=[("riser", 0.0, 0.45), ("impact", 0.8, 0.45)]),
    dict(at="Gojo ou Sukuna", bg=domain_bg(), actors=[A("gojo_c", "smile", 300, s=1.35, pose="hips"), A("sukuna_c", "evil", 780, s=1.35, flip=True, pose="cross")],
         fg=label("GOJO", 400, 130, AZ) + label("OU", 540, 90) + label("SUKUNA?", 680, 130, VM), fg_delay=0.0, cam="out", sfx=[("pop", 0.0, 0.4), ("pop", 0.6, 0.4)]),
    dict(at="quem é o mais forte", bg=paper_bg("#1a1424"), actors=[A("voce", "think", 540, s=1.6, pose="think")],
         fg=label("QUEM É O", 400, 130, AM) + label("MAIS FORTE?", 540, 120) + qm(880, 950, 220, VM), fg_delay=0.1, cam="in", sfx=[("pop", 0.1, 0.4), ("tick", 0.8, 0.3)]),
    dict(at="E pensar que tudo começou porque", bg=domain_bg(), actors=[dedo(540, 1000, 1.4, -20, 0.0), A("yuji_c", "surprised", 820, s=1.1, pose="scared", t_in=0.45)],
         fg=label("TUDO COMEÇOU", 480, 110, AM) + label("PORQUE...", 610, 110, VM), fg_delay=0.1, cam="punch", glow=True, shake=True, sfx=[("riser", 0.0, 0.45), ("impact", 0.9, 0.45), ("pop", 1.0, 0.4)]),
]
