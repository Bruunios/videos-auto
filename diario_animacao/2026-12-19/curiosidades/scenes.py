from scene_base import *

DARK = "#1a1630"
NOITE = "#141826"
AM, VM, VD, AZ = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff"


def ceu():
    return sky("#0a0e24", "#26305a") + stars(70, 1500, 7) + moon(200, 300, 60)


def treno(x, y, s=1.0, fire=False, t_in=0.05, anim="drift"):
    w, h = 1150 * s, 500 * s
    return propP(sleigh(280 * s, 120 * s, s, fire), x, y, w, h, anim, t_in=t_in)


def terra():
    return space(120, 7) + earth_char(540, 900, 300, "surprised")


SCENES = [
    # GANCHO
    dict(at="E se o Papai Noel existisse de verdade", bg=roof_night(), actors=[A("noel_c", "surprised", 330, s=1.5, pose="scared")],
         fg=label("E SE O PAPAI NOEL", 600, 76) + label("FOSSE REAL?", 710, 104, AM), fg_delay=0, fg_enter=False,
         cam="punch", flash=True, fx="snow", sfx=[("boom", 0.0, 0.5), ("sparkle", 1.2, 0.3)]),
    dict(at="A física tem uma má notícia", bg=classroom(), actors=[A("cientista", "sad", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("MÁ NOTÍCIA", VM, 540, 520, 120, -8), fg_delay=0.9, cam="punch", sfx=[("impact", 0.9, 0.45)]),
    dict(at="Um físico alemão fez as contas", bg=classroom(), actors=[A("cientista", "determined", 540, s=1.6, pose="point_up")],
         fg=label("2 + 2 = ?", 330, 110, "#f8f4ec"), fg_delay=0.5, cam="in", sfx=[("pencil", 0.5, 0.4), ("pencil", 1.2, 0.35)]),
    dict(at="Mesmo entregando só pra crianças cristãs", bg=world_dots(40, False), actors=[A("noel_c", "happy", 540, 1380, 1.0, pose="wave", t_in=0.55)], fg=gift(540, 1350, 1.2), fg_delay=0.4,
         cam="in", sfx=[("whoosh", 0.0, 0.3), ("pop", 0.4, 0.35)]),
    dict(at="de até dez anos", bg=world_dots(40, False), fg=label("ATÉ 10 ANOS", 560, 130, AM), fg_delay=0.1, cam="punch",
         sfx=[("impact", 0.1, 0.4)]),
    dict(at="seriam duzentos e trinta", bg=city("night"), actors=[A("noel_c", "surprised", 540, 1380, 1.2, pose="scared", t_in=0.5)], fg=label("234", 640, 330, AM), fg_delay=0.2, cam="punch", shake=True,
         sfx=[("impact", 0.2, 0.5)]),
    dict(at="milhões de casas", bg=city("night"), fg=label("234", 560, 260, AM) + label("MILHÕES DE CASAS", 700, 90), fg_delay=0.0,
         cam="out", fx="snow", sfx=[("tick", 0.0, 0.3), ("tick", 0.2, 0.3), ("tick", 0.4, 0.3)]),
    dict(at="Em uma noite", bg=roof_night(), fg=label("1 NOITE", 520, 180, AM), fg_delay=0.1, cam="punch", fx="snow",
         sfx=[("ding", 0.1, 0.35)]),
    dict(at="Voando contra a rotação da Terra", bg=terra(), actors=[treno(540, 1480, 0.7)], fg=label("CONTRA A ROTAÇÃO", 480, 84, AM), fg_delay=0.45, cam="in",
         sfx=[("whoosh", 0.1, 0.45), ("whoosh", 1.0, 0.35)]),
    dict(at="ele ganha umas trinta e duas horas", bg=roof_night(), actors=[A("noel_c", "happy", 540, s=1.6, pose="both_up")],
         fg=label("32 HORAS", 460, 160, AM), fg_delay=1.0, cam="in", fx="sparkle", sfx=[("sparkle", 1.0, 0.4)]),
    dict(at="Mesmo assim", bg=paper_bg(NOITE), actors=[A("noel_c", "surprised", 540, 2050, 2.6, no_gesture=True)],
         fg=qm(860, 560, 200, AM), fg_delay=0.3, cam="punch", sfx=[("boing", 0.3, 0.35)]),
    dict(at="são duas mil casas por segundo", bg=paper_bg("#2a1418"), actors=[A("noel_c", "surprised", 540, 1500, 0.9, anim="run_right", t_in=0.45)], fg=label("2.000", 620, 300, AM) + label("CASAS POR SEGUNDO", 770, 80),
         fg_delay=0.2, cam="punch", shake=True, sfx=[("impact", 0.2, 0.5), ("tick", 0.8, 0.3), ("tick", 1.0, 0.3)]),
    dict(at="Desce a chaminé", bg=roof_night(), actors=[A("noel_c", "happy", 760, 760, 0.9, anim="down", no_gesture=True)],
         cam="in", sfx=[("swoosh_down", 0.0, 0.45)]),
    dict(at="deixa o presente", bg=living_xmas(), fg=gift(330, 1360, 1.0, "#d23b3b", "#f2c94c") + gift(560, 1380, 0.8), fg_delay=0.1,
         cam="in", fx="sparkle", sfx=[("pop", 0.1, 0.4), ("pop", 0.4, 0.4)]),
    dict(at="come o biscoito", bg=paper_bg("#2a2a40"), fg=cookies(540, 900, 1.7, 2), fg_delay=0.0, cam="punch",
         sfx=[("click", 0.3, 0.4), ("click", 0.6, 0.4)]),
    dict(at="Tudo em meio milésimo", bg=paper_bg(DARK), actors=[A("noel_c", "happy", 540, 1500, 0.9, anim="run_left", t_in=0.35)], fg=label("0,0005", 620, 240, AM) + label("SEGUNDO", 780, 110),
         fg_delay=0.3, cam="punch", shake=True, sfx=[("glitch", 0.3, 0.4), ("tick", 1.2, 0.3)]),
    dict(at="Com um quilo de presente por criança", bg=living_xmas(),
         fg=gift(260, 1380, 0.9) + gift(500, 1400, 0.8, "#d23b3b") + label("1 KG CADA", 480, 130, AM), fg_delay=0.4, cam="in",
         sfx=[("pop", 0.4, 0.4), ("pop", 0.8, 0.35)]),
    dict(at="o trenó passaria de duas mil toneladas", bg=ceu(), actors=[treno(540, 1150, 1.0, t_in=0.02, anim="float")],
         fg=label("2.000", 600, 200, AM) + label("TONELADAS", 730, 110), fg_delay=0.7, cam="punch", shake=True,
         sfx=[("boom", 0.7, 0.5)]),
    dict(at="Pra acelerar isso", bg=ceu(), actors=[A("noel_c", "determined", 540, 2050, 2.6, pose="fist_up")],
         cam="punch", fx="snow", sfx=[("riser", 0.0, 0.4)]),
    dict(at="ele gastaria mais energia", bg=city("night") + lightning(800, 300, 1.0), fg=label("ENERGIA", 520, 170, AM),
         fg_delay=0.3, cam="in", flash=True, sfx=[("impact", 0.3, 0.45), ("glitch", 0.9, 0.3)]),
    dict(at="do que a Alemanha usa num ano inteiro", bg=skyline(), fg=label("MAIS QUE UM PAÍS", 600, 80, AM) + label("INTEIRO EM 1 ANO", 700, 76),
         fg_delay=0.4, cam="in", shake=True, sfx=[("boom", 0.4, 0.45)]),
    dict(at="E a velocidade", bg=paper_bg(NOITE), fg=gauge(540, 1000, 1.6, 0.4), fg_delay=0.0, cam="punch",
         sfx=[("riser", 0.0, 0.4)]),
    dict(at="Uma física inglesa calculou", bg=classroom(), actors=[A("dra_ana", "determined", 540, s=1.6, pose="point")],
         fg=label("FÍSICA INGLESA", 330, 96, "#f8f4ec"), fg_delay=0.4, cam="in", sfx=[("pencil", 0.4, 0.4), ("pop", 1.4, 0.3)]),
    dict(at="quase dez milhões", bg=paper_bg(NOITE), fg=gauge(540, 1150, 1.6, 0.99)
         + label("10 MILHÕES", 560, 150, VM), fg_delay=0.2, cam="punch", shake=True,
         sfx=[("whoosh", 0.2, 0.45), ("impact", 0.6, 0.5)]),
    dict(at="de quilômetros por hora", bg=ceu(), actors=[treno(540, 1050, 0.9, anim="float")],
         fg=label("KM/H", 560, 200, AM), fg_delay=0.5, cam="in", fx="sparkle", sfx=[("whoosh", 0.0, 0.4), ("impact", 0.5, 0.4)]),
    dict(at="Nessa velocidade", bg=ceu(), actors=[treno(540, 900, 0.9, anim="run_left")], cam="in",
         sfx=[("whoosh", 0.0, 0.5)]),
    dict(at="o Papai Noel e as renas pegariam fogo", bg=ceu(), actors=[treno(540, 1000, 0.95, True, anim="float")],
         fg=stamp("PEGA FOGO!", AM, 540, 560, 100, -6), fg_delay=1.4, cam="punch", shake=True, tint="red", fx="embers",
         sfx=[("boom", 0.6, 0.45), ("impact", 1.4, 0.5)]),
    dict(at="Mas calma", bg=classroom(), actors=[A("dra_ana", "smile", 540, 2050, 2.6, pose="open")],
         fg=say(560, 520, "calma!", 340, 140, 70), fg_delay=0.1, cam="punch", sfx=[("pop", 0.1, 0.4)]),
    dict(at="a ciência tem duas saídas", bg=classroom(), actors=[A("cientista", "happy", 540, s=1.6, pose="point_up")],
         fg=label("2 SAÍDAS", 330, 140, "#f8f4ec"), fg_delay=0.5, cam="in", sfx=[("ding", 0.5, 0.35)]),
    dict(at="Pela relatividade de Einstein", bg=classroom(), actors=[A("cientista", "determined", 540, 2050, 2.6, pose="think")],
         fg=label("RELATIVIDADE", 470, 120, AM), fg_delay=0.3, cam="punch", glow=True, sfx=[("sparkle", 0.3, 0.35)]),
    dict(at="de tão rápido, ele encolheria", bg=roof_night(), actors=[A("noel_c", "surprised", 540, s=1.6, pose="scared")],
         fg=stamp("ENCOLHE", AM, 540, 500, 140, -8), fg_delay=1.0, cam="out", sfx=[("whoosh", 0.4, 0.4), ("boing", 1.0, 0.35)]),
    dict(at="e passaria por qualquer chaminé", bg=roof_night(), actors=[A("noel_c", "happy", 765, 790, 0.45, anim="down", no_gesture=True)],
         fg=label("CABE!", 520, 150, VD), fg_delay=1.0, cam="in", fx="sparkle", sfx=[("swoosh_down", 0.2, 0.4), ("ding", 1.0, 0.35)]),
    dict(at="E pela física quântica", bg=space(140, 3), fg=wave_santas(4) + label("QUÂNTICA", 520, 170, AZ), fg_delay=0.3,
         cam="in", glow=True, sfx=[("riser", 0.0, 0.35), ("sparkle", 0.3, 0.35)]),
    dict(at="ele viraria uma onda", bg=living_xmas(), fg=wave_santas(5), fg_delay=0.1, cam="punch", glow=True,
         sfx=[("glitch", 0.1, 0.4), ("sparkle", 0.6, 0.3)]),
    dict(at="espalhado pelo mundo inteiro", bg=world_dots(60, False), fg=wave_santas(6), fg_delay=0.2, cam="out", glow=True,
         sfx=[("whoosh", 0.2, 0.4)]),
    dict(at="ao mesmo tempo", bg=world_dots(60, False), fg=wave_santas(6) + label("AO MESMO TEMPO", 560, 100, AM), fg_delay=0.0,
         cam="punch", sfx=[("impact", 0.0, 0.4)]),
    dict(at="Ou seja, se o Papai Noel existe", bg=xmas_tree_hill(), actors=[A("noel_c", "happy", 540, s=1.6, pose="wave")],
         cam="in", fx="snow", sfx=[("sparkle", 0.2, 0.35)]),
    dict(at="ele é o ser mais rápido do universo", bg=space(140, 9), actors=[treno(540, 1000, 0.9, anim="float")],
         fg=label("O MAIS RÁPIDO", 620, 104, AM) + label("DO UNIVERSO", 740, 100), fg_delay=0.5, cam="in", fx="sparkle",
         sfx=[("whoosh", 0.0, 0.4), ("impact", 0.5, 0.45)]),
    dict(at="Você vai deixar biscoito", bg=paper_bg("#2a2a40"), fg=cookies(540, 1100, 1.6, 3) + label("E VOCÊ?", 560, 170, AM),
         fg_delay=0.0, cam="punch", sfx=[("impact", 0.0, 0.4)]),
    dict(at="pra ele esse ano", bg=living_xmas(), actors=[A("noel_c", "smile", 540, s=1.6, pose="shrug")],
         fg=qm(860, 640, 220, AM), fg_delay=0.2, cam="in", beats=False, fx="snow", sfx=[("pop", 0.2, 0.35)]),
]
