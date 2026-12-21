from scene_base import *

NOITE = "#121a34"
AM, VM, VD, AZ, RS, LI, TE = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#c88ae8", "#5ac8b0"


def anel(cx, cy, s=1.0, t_in=0.2):
    return propP(lotus_ring(0, 0, s), cx, cy, 520 * s, 560 * s, "float", t_in=t_in)


def cajado(cx, cy, s=1.0, rot=0, t_in=0.2):
    return propP(staff(0, 0, s, rot), cx, cy, 300 * s, 760 * s, "float", t_in=t_in)


def circulo(cx, cy, s=1.0, c=AZ, t_in=0.1):
    return propP(magic_circle(0, 0, s, c), cx, cy, 640 * s, 640 * s, "float", t_in=t_in)


def estatua(cx, base, s=1.0, t_in=0.1):
    return propP(hero_statue(0, 450 * s, s), cx, base - 450 * s, 520 * s, 1000 * s, "pop", t_in=t_in)


SCENES = [
    # GANCHO
    dict(at="Ela levou dez anos pra salvar o mundo", bg=fantasy_forest(), actors=[A("frieren_c", "neutral", 540, s=1.6, pose="stand"),
         cajado(820, 1180, 1.0, 12, 0.0)], fg=label("SALVOU O MUNDO", 470, 92, AM) + label("FRIEREN", 1300, 70, LI),
         fg_delay=0, fg_enter=False, cam="punch", flash=True, glow=True, fx="sparkle", sfx=[("boom", 0.0, 0.5), ("sparkle", 0.3, 0.3)]),
    dict(at="e só chorou cinquenta anos depois", bg=funeral(), actors=[A("frieren_c", "cry", 540, 2050, 2.6, no_gesture=True)],
         fg=label("SÓ CHOROU", 420, 130, AZ) + label("50 ANOS DEPOIS", 560, 90), fg_delay=0.1, cam="in", fx="rain", tint="blue",
         sfx=[("heartbeat", 0.0, 0.45), ("swoosh_down", 0.9, 0.35)]),
    dict(at="Frieren é uma elfa maga", bg=fantasy_forest(), actors=[A("frieren_c", "smile", 540, s=1.6, pose="point_up")],
         fg=label("FRIEREN", 420, 160, LI) + label("ELFA MAGA", 560, 80) + label("versão animada do Studio Anime Flash", 1300, 40),
         fg_delay=0.2, cam="in", fx="sparkle", sfx=[("pop", 0.2, 0.4), ("sparkle", 0.6, 0.3)]),
    dict(at="que vive mais de mil anos", bg=paper_bg("#1e1a34"), actors=[A("frieren_c", "neutral", 540, 2050, 2.6, no_gesture=True)],
         fg=hourglass(860, 640, 0.9) + label("+1.000 ANOS", 440, 120, AM), fg_delay=0.1, cam="punch",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.5, 0.3), ("impact", 0.9, 0.4)]),
    dict(at="Junto com o herói Himmel", bg=fantasy_forest(), actors=[A("himmel_c", "smile", 330, s=1.4, pose="fist_up"),
         A("frieren_c", "neutral", 760, s=1.4, flip=True, pose="stand")], fg=label("HIMMEL", 420, 150, AM) + label("O HERÓI", 540, 80),
         fg_delay=0.2, cam="in", sfx=[("pop", 0.2, 0.4)]),
    dict(at="ela derrotou o Rei Demônio", bg=paper_bg("#2a0e14"), actors=[A("himmel_c", "determined", 300, s=1.35, pose="reach"),
         A("frieren_c", "determined", 760, s=1.35, flip=True, pose="point")], fg=explosion(540, 760, 1.2) + stamp("REI DEMÔNIO", VM, 540, 420, 110, -8),
         fg_delay=0.3, cam="punch", flash=True, shake=True, sfx=[("boom", 0.3, 0.5)]),
    dict(at="Pra ela, dez anos", bg=paper_bg("#1e2232"), fg=bignum("10", 880, 480, AM) + label("ANOS", 1180, 110), fg_delay=0.0,
         cam="punch", sfx=[("impact", 0.0, 0.4), ("tick", 0.6, 0.3)]),
    dict(at="foram um piscar de olhos", bg=paper_bg("#1e2232"), actors=[A("frieren_c", "closed", 540, 2050, 2.6, no_gesture=True)],
         fg=label("UM PISCAR", 470, 120, AM) + label("DE OLHOS", 600, 90), fg_delay=0.2, cam="in",
         sfx=[("click", 0.3, 0.3), ("pop", 0.9, 0.35)]),
    dict(at="Cinquenta anos depois", bg=paper_bg(NOITE), actors=[A("himmel_velho", "happy", 830, s=1.0, pose="wave", t_in=0.4),
         A("frieren_c", "neutral", 250, s=1.0, pose="stand", t_in=0.7)], fg=bignum("50", 800, 460, AM) + label("ANOS DEPOIS", 1060, 90), fg_delay=0.0,
         cam="punch", sfx=[("whoosh", 0.0, 0.4), ("impact", 0.3, 0.45), ("pop", 0.75, 0.35), ("pop", 1.25, 0.35)]),
    dict(at="o grupo se reencontra", bg=fantasy_forest(night=True), actors=[A("himmel_velho", "happy", 260, s=1.25, pose="wave"),
         A("frieren_c", "neutral", 540, s=1.25, pose="stand"), A("seu_ze", "happy", 820, s=1.25, flip=True, pose="wave")],
         fg=label("REENCONTRO", 470, 110, AM), fg_delay=0.3, cam="out", sfx=[("pop", 0.3, 0.35), ("pop", 0.7, 0.3)]),
    dict(at="pra ver uma chuva de meteoros", bg=meteor_shower(), actors=[A("himmel_velho", "happy", 300, s=1.3, pose="point_up"),
         A("frieren_c", "surprised", 760, s=1.3, flip=True, pose="stand")],
         fg=label("CHUVA DE METEOROS", 470, 78, AZ), fg_delay=0.2, cam="up", fx="sparkle",
         sfx=[("sparkle", 0.2, 0.35), ("whoosh", 0.8, 0.3)]),
    dict(at="Himmel já está velho", bg=meteor_shower(), actors=[A("himmel_velho", "smile", 540, 2050, 2.6, no_gesture=True)],
         fg=label("HIMMEL", 420, 140, AM) + stamp("VELHO", LI, 540, 600, 120, 8), fg_delay=0.2, cam="punch", sfx=[("impact", 0.3, 0.4)]),
    dict(at="Pouco depois, ele morre", bg=funeral(), fg=label("ELE MORRE", 420, 140, VM), fg_delay=0.1, cam="down", tint="gray",
         sfx=[("swoosh_down", 0.0, 0.4), ("heartbeat", 0.6, 0.4)]),
    dict(at="No funeral, Frieren chora", bg=funeral(), actors=[A("frieren_c", "cry", 540, s=1.6, pose="head_hold")],
         fg=label("ELA CHORA", 420, 130, AZ), fg_delay=0.3, cam="in", fx="rain", tint="blue", sfx=[("heartbeat", 0.3, 0.45)]),
    dict(at="Ela percebe", bg=funeral(), actors=[A("frieren_c", "surprised", 540, s=1.6, pose="think")],
         fg=qm(820, 600, 240, AZ), fg_delay=0.2, cam="in", tint="blue", sfx=[("boing", 0.2, 0.35)]),
    dict(at="que nunca conheceu o amigo de verdade", bg=paper_bg("#1e2232"), actors=[A("frieren_c", "sad", 540, 2050, 2.6, no_gesture=True)],
         fg=thought(560, 560, "eu nunca conheci ele...", 560, 180, 46), fg_delay=0.3, cam="in", tint="blue",
         sfx=[("pop", 0.3, 0.35), ("swoosh_down", 1.4, 0.3)]),
    dict(at="Então ela parte de novo", bg=fantasy_forest(seed=8), actors=[A("frieren_c", "determined", 540, s=1.5, pose="walk")],
         fg=label("PARTE DE NOVO", 420, 110, AM), fg_delay=0.2, cam="out", sfx=[("whoosh", 0.1, 0.4), ("pop", 0.6, 0.3)]),
    dict(at="com uma aprendiz, Fern", bg=fantasy_forest(seed=8), actors=[A("fern_c", "neutral", 540, 2050, 2.6, no_gesture=True)],
         fg=label("FERN", 420, 170, VD) + label("A APRENDIZ", 560, 80), fg_delay=0.1, cam="punch", sfx=[("pop", 0.1, 0.4)]),
    dict(at="e um guerreiro medroso, Stark", bg=fantasy_forest(seed=8), actors=[A("stark_a", "scared", 540, s=1.6, pose="scared")],
         fg=label("STARK", 420, 160, AM) + stamp("MEDROSO", VM, 540, 600, 110, 8), fg_delay=0.2, cam="in", shake=True,
         sfx=[("boing", 0.2, 0.35), ("impact", 0.6, 0.4)]),
    dict(at="O destino:", bg=fantasy_forest(seed=12) + magic_circle(540, 800, 0.7, AM), fg=label("O DESTINO", 470, 140, AM), fg_delay=0.0, cam="drift",
         sfx=[("paper", 0.0, 0.35), ("pencil", 0.4, 0.4)]),
    dict(at="o lugar onde as almas descansam", bg=soul_land(), actors=[A("frieren_c", "surprised", 300, s=1.3, pose="point"),
         A("fern_c", "surprised", 540, s=1.3, pose="stand"), A("stark_a", "surprised", 800, s=1.3, flip=True, pose="shrug")],
         fg=label("ONDE AS ALMAS", 420, 100, AM) + label("DESCANSAM", 540, 100), fg_delay=0.3, cam="out", fx="sparkle", glow=True,
         sfx=[("riser", 0.0, 0.4), ("sparkle", 0.6, 0.35)]),
    dict(at="pra falar com Himmel mais uma vez", bg=soul_land(), actors=[A("himmel_c", "smile", 540, 2050, 2.6, no_gesture=True)],
         fg=say(560, 560, "mais uma vez...", 480, 150, 58), fg_delay=0.3, cam="in", glow=True, fx="sparkle", sfx=[("sparkle", 0.3, 0.35)]),
    # RE-GANCHO
    dict(at="Mas o melhor ainda vem", bg=paper_bg("#2a1430"), actors=[A("frieren_c", "surprised", 540, s=1.6, pose="both_up")],
         fg=label("O MELHOR", 400, 150, AM) + label("AINDA VEM", 540, 120), fg_delay=0.0, cam="punch", flash=True, shake=True,
         sfx=[("riser", 0.0, 0.3), ("boom", 0.4, 0.45)]),
    dict(at="Em cada cidade, tem uma estátua do Himmel", bg=fantasy_forest(), actors=[estatua(300, 1500, 0.95, 0.0),
         estatua(820, 1460, 0.7, 0.5)], fg=label("ESTÁTUAS", 420, 140, AM), fg_delay=0.2, cam="up",
         sfx=[("impact", 0.0, 0.4), ("impact", 0.5, 0.4), ("pop", 1.0, 0.3)]),
    dict(at="Ele mandou fazer", bg=fantasy_forest(), actors=[A("himmel_c", "happy", 540, s=1.6, pose="point_up")],
         fg=say(540, 560, "é pra ela!", 380, 140, 62), fg_delay=0.2, cam="in", sfx=[("pop", 0.2, 0.4)]),
    dict(at="pra Frieren não ficar sozinha no futuro", bg=fantasy_forest(), actors=[A("frieren_c", "cry", 330, s=1.4, pose="head_hold"),
         estatua(780, 1500, 0.85, 0.2)], fg=heart(560, 600, 1.1) + label("NÃO FICAR SOZINHA", 470, 70, RS), fg_delay=0.4, cam="in",
         fx="hearts", sfx=[("sparkle", 0.4, 0.35), ("heartbeat", 1.2, 0.3)]),
    dict(at="E o anel que ele deu pra ela", bg=paper_bg("#1e1a34"), actors=[anel(540, 900, 1.2, 0.1)], fg=label("O ANEL", 420, 160, AM),
         fg_delay=0.0, cam="punch", glow=True, sfx=[("ding", 0.1, 0.4), ("sparkle", 0.5, 0.3)]),
    dict(at="Tem a flor que significa amor eterno", bg=meteor_shower(seed=3), actors=[anel(540, 900, 1.4, 0.0)],
         fg=label("AMOR ETERNO", 420, 120, RS), fg_delay=0.3, cam="in", fx="hearts", glow=True,
         sfx=[("sparkle", 0.3, 0.4), ("pop", 1.0, 0.3)]),
    dict(at="Frieren enfrenta a demônia Aura", bg=paper_bg("#2a0e2a"), actors=[A("aura_c", "evil", 540, 2050, 2.6, no_gesture=True)],
         fg=label("AURA", 420, 180, VD) + label("A DEMÔNIA", 560, 80), fg_delay=0.1, cam="punch", tint="red",
         sfx=[("impact", 0.1, 0.45), ("glitch", 0.6, 0.3)]),
    dict(at="que perde pro próprio feitiço", bg=paper_bg("#2a0e2a") + scale_balance(540, 1100, 1.1, -14),
         actors=[A("frieren_c", "determined", 260, s=1.25, pose="point"), A("aura_c", "scared", 820, s=1.25, flip=True, pose="scared")],
         fg=stamp("PRÓPRIO FEITIÇO", VM, 540, 420, 90, -8), fg_delay=0.5, cam="in", shake=True, flash=True,
         sfx=[("tick", 0.0, 0.3), ("boom", 0.5, 0.45)]),
    dict(at="Depois, encara a prova de mago", bg=exam_hall(), actors=[A("frieren_c", "determined", 540, s=1.5, pose="hips")],
         fg=label("PROVA DE MAGO", 470, 100, LI), fg_delay=0.2, cam="out", glow=True,
         sfx=[("whoosh", 0.0, 0.35), ("pencil", 0.6, 0.4)]),
    dict(at="e é reprovada pela grande maga Serie", bg=exam_hall(), actors=[A("serie_c", "evil", 330, s=1.4, pose="point"),
         A("frieren_c", "surprised", 780, s=1.4, flip=True, pose="shrug")], fg=stamp("REPROVADA", VM, 540, 420, 130, -10) + label("SERIE", 1300, 80, AM),
         fg_delay=0.4, cam="punch", shake=True, sfx=[("impact", 0.4, 0.5), ("boing", 1.0, 0.3)]),
    dict(at="Você prefere viver mil anos sozinho", bg=paper_bg("#1e2232"), actors=[A("estudante2", "think", 540, s=1.6, pose="think")],
         fg=label("MIL ANOS", 400, 140, LI) + label("SOZINHO?", 540, 110), fg_delay=0.1, cam="in", sfx=[("pop", 0.1, 0.4), ("tick", 0.8, 0.3)]),
    dict(at="ou cem anos com quem ama", bg=paper_bg("#2a1430"), actors=[A("estudante2", "happy", 540, 2050, 2.6, no_gesture=True)],
         fg=label("OU CEM ANOS", 400, 130, RS) + heart(540, 600, 0.9), fg_delay=0.0, cam="punch", fx="hearts",
         sfx=[("impact", 0.1, 0.4), ("sparkle", 0.6, 0.3)]),
    dict(at="Porque só no fim", bg=meteor_shower(seed=11), actors=[A("frieren_c", "neutral", 300, s=1.35, pose="stand"),
         estatua(800, 1500, 0.8, 0.2)], fg=label("SÓ NO FIM", 470, 130, AM), fg_delay=0.2, cam="out", fx="sparkle",
         sfx=[("sparkle", 0.2, 0.35), ("pop", 0.7, 0.3)]),
    dict(at="ela entende por que", bg=meteor_shower(seed=11), actors=[A("frieren_c", "smile", 540, 2050, 2.6, no_gesture=True)],
         fg=label("ELA ENTENDE", 470, 110, LI), fg_delay=0.1, cam="in", glow=True,
         sfx=[("riser", 0.2, 0.45)]),
]
