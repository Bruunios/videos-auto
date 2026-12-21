from scene_base import *

ESPACO = "#0a0c1e"
AM, VM, VD, AZ, RS, LJ = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#ff9a3a"


def rex(cx, feet, s=1.0, flip=False, t_in=0.1, c="#5a9a4a"):
    return propP(trex(0, 330 * s, s, flip, c), cx, feet - 330 * s, 760 * s, 700 * s, "float", t_in=t_in)


def rato(cx, feet, s=1.0, flip=False, t_in=0.2):
    return propP(mouse_mammal(0, 110 * s, s, flip), cx, feet - 110 * s, 560 * s, 260 * s, "float", t_in=t_in)


def galinha(cx, feet, s=1.0, flip=False, t_in=0.2):
    return propP(chicken(0, 170 * s, s, flip), cx, feet - 170 * s, 420 * s, 400 * s, "float", t_in=t_in)


def pedra(cx, cy, s=1.0, fire=True, t_in=0.0):
    return propP(asteroid(0, 0, s, fire), cx, cy, 1100 * s, 1100 * s, "drift", t_in=t_in)


def sauroide(cx, feet, s=1.0, t_in=0.1):
    return propP(dinosauroid(0, 400 * s, s), cx, feet - 400 * s, 420 * s, 860 * s, "float", t_in=t_in)


SCENES = [
    # GANCHO
    dict(at="Se aquele asteroide", bg=earth_impact(), actors=[pedra(820, 420, 1.1)],
         fg=label("E SE ELE", 460, 130, AM) + label("ERRASSE?", 600, 150, VM), fg_delay=0, fg_enter=False,
         cam="punch", flash=True, shake=True, sfx=[("boom", 0.0, 0.5)]),
    dict(at="tivesse errado a Terra", bg=starfield(90, 6), actors=[pedra(300, 700, 0.9, True, 0.0)],
         fg='<circle cx="760" cy="1250" r="230" fill="#3a7ac8" stroke="#221c22" stroke-width="9"/>' + stamp("ERROU", VD, 540, 480, 150, -8),
         fg_delay=0.3, cam="drift", sfx=[("whoosh", 0.0, 0.45), ("impact", 0.4, 0.4)]),
    dict(at="você provavelmente nem existiria", bg=paper_bg("#1e2232"), actors=[A("voce", "scared", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("VOCÊ NÃO EXISTIRIA", VM, 540, 480, 76, -8), fg_delay=0.3, cam="in", shake=True,
         sfx=[("impact", 0.3, 0.45), ("glitch", 1.2, 0.3)]),
    dict(at="Há sessenta e seis milhões de anos", bg=prehistoric("day"), actors=[rex(760, 1560, 1.0, True, 0.1)],
         fg=bignum("66", 760, 380, AM) + label("MILHÕES DE ANOS", 1000, 80), fg_delay=0.0, cam="out",
         sfx=[("impact", 0.0, 0.4), ("tick", 0.8, 0.3)]),
    dict(at="uma rocha", bg=starfield(90, 5), actors=[pedra(560, 900, 1.3, True, 0.0)], fg=label("UMA ROCHA", 470, 130, LJ),
         fg_delay=0.0, cam="punch", sfx=[("whoosh", 0.0, 0.5)]),
    dict(at="de uns dez quilômetros de largura", bg=paper_bg(ESPACO), actors=[A("dra_ana", "surprised", 300, s=1.35, pose="both_up"), pedra(780, 800, 0.8, False, 0.0)],
         fg=label("10 KM", 470, 180, LJ) + label("DE LARGURA", 620, 80), fg_delay=0.2, cam="in", glow=True,
         sfx=[("whoosh", 0.0, 0.5), ("riser", 0.6, 0.4)]),
    dict(at="caiu onde hoje é o México", bg=earth_impact(True), fg=label("MÉXICO", 470, 160, AM) + stamp("IMPACTO", VM, 540, 1300, 120, 8),
         fg_delay=0.2, cam="punch", flash=True, shake=True, sfx=[("boom", 0.0, 0.6)]),
    dict(at="O céu escureceu", bg=prehistoric("dark"), actors=[rex(560, 1560, 1.0, False, 0.0)],
         fg=label("O CÉU ESCURECEU", 470, 92, AM), fg_delay=0.1, cam="down", tint="night", fx="dust",
         sfx=[("swoosh_down", 0.0, 0.45)]),
    dict(at="as plantas morreram", bg=prehistoric("dark", 7), fg=stamp("PLANTAS MORTAS", VM, 540, 520, 100, -6), fg_delay=0.2,
         cam="in", fx="dust", tint="gray", sfx=[("impact", 0.2, 0.4)]),
    dict(at="e três quartos das espécies sumiram", bg=paper_bg("#2a1414"), fg=bignum("3/4", 880, 400, VM) + label("DAS ESPÉCIES SUMIRAM", 1180, 70),
         fg_delay=0.0, cam="punch", shake=True, sfx=[("boom", 0.0, 0.45), ("swoosh_down", 0.8, 0.35)]),
    dict(at="Inclusive os dinossauros gigantes", bg=prehistoric("fire"), actors=[rex(540, 1560, 1.15, False, 0.0)],
         fg=stamp("EXTINTOS", VM, 540, 480, 140, -8), fg_delay=0.4, cam="in", fx="embers", tint="red",
         sfx=[("impact", 0.4, 0.5)]),
    dict(at="Mas e se a rocha tivesse passado reto", bg=starfield(90, 8), actors=[pedra(300, 600, 0.8, True, 0.0)],
         fg=label("E SE", 460, 180, AM) + label("PASSASSE RETO?", 620, 96, AZ) + '<circle cx="760" cy="1250" r="230" fill="#3a7ac8" stroke="#221c22" stroke-width="9"/>', fg_delay=0.1,
         cam="drift", sfx=[("whoosh", 0.1, 0.5), ("ding", 1.0, 0.35)]),
    dict(at="Os mamíferos da época eram", bg=prehistoric("day", 9), actors=[rato(540, 1560, 1.2, False, 0.1)],
         fg=label("OS MAMÍFEROS", 470, 110, AM), fg_delay=0.2, cam="in", sfx=[("pop", 0.1, 0.35), ("boing", 0.7, 0.3)]),
    dict(at="na maioria, pequenos", bg=prehistoric("day", 9), actors=[rato(320, 1580, 0.7, False, 0.0), rex(760, 1580, 1.1, True, 0.2)],
         fg=stamp("PEQUENOS", AZ, 340, 900, 110, -10), fg_delay=0.3, cam="out", sfx=[("pop", 0.3, 0.35), ("boom", 0.8, 0.3)]),
    dict(at="do tamanho de um rato", bg=paper_bg("#2a3a2a"), actors=[rato(540, 1300, 1.8, False, 0.0)],
         fg=label("DO TAMANHO", 470, 110, AM) + label("DE UM RATO", 600, 110), fg_delay=0.1, cam="punch",
         sfx=[("boing", 0.1, 0.35)]),
    dict(at="e muitos viviam escondidos à noite", bg=prehistoric("dark", 4) + moon(800, 300, 70), actors=[rato(540, 1560, 1.0, True, 0.1)],
         fg=label("ESCONDIDOS", 470, 120, AZ), fg_delay=0.3, cam="in", tint="night", sfx=[("click", 0.3, 0.3), ("pop", 0.9, 0.3)]),
    dict(at="Foi só com os dinossauros fora do caminho", bg=prehistoric("day", 2), actors=[A("dra_ana", "smile", 330, s=1.4, pose="point"),
         rato(780, 1560, 0.9, True, 0.3)], fg=label("CAMINHO LIVRE", 470, 88, VD), fg_delay=0.3, cam="in",
         sfx=[("pop", 0.3, 0.35), ("whoosh", 0.9, 0.3)]),
    dict(at="que eles cresceram e tomaram o planeta", bg=world_dots(50, False), actors=[rato(540, 1300, 2.2, False, 0.0)],
         fg=label("TOMARAM O PLANETA", 470, 72, AM), fg_delay=0.2, cam="out", fx="sparkle",
         sfx=[("riser", 0.0, 0.4), ("impact", 0.8, 0.45)]),
    dict(at="Sem a queda", bg=prehistoric("day", 5), actors=[rex(540, 1560, 1.2, False, 0.0)],
         fg=label("SEM A QUEDA...", 470, 110, AM), fg_delay=0.1, cam="punch", shake=True, sfx=[("boom", 0.1, 0.45)]),
    dict(at="talvez continuassem pequenos", bg=prehistoric("day", 5), actors=[rato(300, 1580, 0.6, False, 0.1), rex(760, 1580, 1.2, True, 0.0)],
         fg=stamp("TALVEZ", AZ, 540, 520, 120, -8), fg_delay=0.4, cam="in", sfx=[("pop", 0.4, 0.35)]),
    dict(at="E aí,", bg=paper_bg("#1e2232"), actors=[A("dra_ana", "neutral", 540, s=1.6, pose="shrug")],
         fg=label("E AÍ?", 470, 160, AM), fg_delay=0.0, cam="punch", sfx=[("boing", 0.0, 0.35)]),
    dict(at="nada de macacos grandes", bg=jungle(False, True), fg=stamp("SEM MACACOS", VM, 540, 700, 110, -8), fg_delay=0.2,
         cam="in", sfx=[("impact", 0.2, 0.4)]),
    dict(at="Nada de humanos", bg=future_city(), fg=stamp("SEM HUMANOS", VM, 540, 700, 110, 8), fg_delay=0.1, cam="out", tint="gray",
         sfx=[("impact", 0.1, 0.4)]),
    dict(at="Nada de você", bg=paper_bg("#1e2232"), actors=[A("voce", "surprised", 540, 2050, 2.6, no_gesture=True)],
         fg=label("NEM VOCÊ", 470, 150, VM), fg_delay=0.1, cam="punch", flash=True, shake=True,
         sfx=[("glitch", 0.0, 0.3), ("boom", 0.2, 0.45)]),
    # RE-GANCHO
    dict(at="Mas o mais estranho ainda vem", bg=paper_bg("#2a1430"), actors=[A("dra_ana", "surprised", 540, s=1.6, pose="both_up")],
         fg=label("O MAIS ESTRANHO", 450, 100, AM) + label("AINDA VEM", 580, 120), fg_delay=0.0, cam="punch", shake=True,
         sfx=[("riser", 0.0, 0.3), ("boom", 0.4, 0.45)]),
    dict(at="Os dinossauros não sumiram de verdade", bg=prehistoric("day", 11), actors=[A("dra_ana", "smile", 330, s=1.4, pose="point_up"),
         rex(780, 1560, 0.9, True, 0.3)], fg=stamp("NÃO SUMIRAM", VD, 540, 520, 110, -8), fg_delay=0.4, cam="in",
         sfx=[("impact", 0.4, 0.45)]),
    dict(at="As aves são dinossauros", bg=sky("#8ad0f0", "#e6f4f0") + ground("#5a9a4a", 1400), actors=[galinha(320, 1600, 1.0, False, 0.0),
         rex(780, 1600, 0.9, True, 0.3)], fg=label("AVES =", 450, 130, AM) + label("DINOSSAUROS", 590, 110, VD), fg_delay=0.1,
         cam="out", sfx=[("pop", 0.1, 0.35), ("ding", 0.8, 0.35)]),
    dict(at="A galinha do seu almoço", bg=restaurant(), actors=[galinha(540, 1500, 1.5, False, 0.0)],
         fg=label("A GALINHA", 470, 130, AM), fg_delay=0.1, cam="punch", sfx=[("boing", 0.1, 0.35), ("pop", 0.6, 0.3)]),
    dict(at="é parente do tiranossauro", bg=paper_bg("#2a1e14"), actors=[galinha(300, 1500, 1.0, False, 0.0), rex(760, 1520, 1.1, True, 0.2)],
         fg=stamp("PARENTES", RS, 540, 500, 130, -8) + heart(540, 780, 0.8), fg_delay=0.4, cam="in", fx="hearts",
         sfx=[("impact", 0.4, 0.45), ("sparkle", 0.9, 0.3)]),
    dict(at="Em mil novecentos", bg=paper_bg("#1e2232"), fg=bignum("19..", 900, 300, AM), fg_delay=0.0, cam="in",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.5, 0.3)]),
    dict(at="e oitenta e dois", bg=library(), actors=[A("cientista", "happy", 760, s=1.2, pose="point_up", t_in=0.35)],
         fg=bignum("1982", 700, 260, AM), fg_delay=0.0, cam="punch", sfx=[("impact", 0.0, 0.45), ("pop", 0.5, 0.3)]),
    dict(at="um paleontólogo chegou a imaginar", bg=library(), actors=[A("cientista", "think", 540, s=1.6, pose="think")],
         fg=thought(560, 560, "e se...?", 400, 160, 62), fg_delay=0.3, cam="in", sfx=[("pop", 0.3, 0.35), ("pencil", 0.8, 0.4)]),
    dict(at="um dinossauro inteligente", bg=library(), actors=[sauroide(540, 1560, 1.2, 0.0)],
         fg=label("DINOSSAURO", 450, 120, VD) + label("INTELIGENTE", 580, 110), fg_delay=0.1, cam="up", glow=True,
         sfx=[("riser", 0.0, 0.35), ("sparkle", 0.5, 0.35)]),
    dict(at="de cérebro grande", bg=paper_bg("#1e2a1e"), actors=[sauroide(540, 2000, 1.9, 0.0)],
         fg=stamp("CÉREBRO GRANDE", AM, 540, 420, 96, -8), fg_delay=0.3, cam="punch", sfx=[("impact", 0.3, 0.4)]),
    dict(at="andando em pé no nosso lugar", bg=dino_city(), actors=[sauroide(330, 1560, 1.0, 0.0), sauroide(780, 1560, 0.85, 0.3)],
         fg=label("NO NOSSO LUGAR", 470, 100, AM), fg_delay=0.3, cam="out", sfx=[("pop", 0.0, 0.3), ("pop", 0.3, 0.3), ("ding", 1.0, 0.3)]),
    dict(at="É só uma hipótese", bg=dino_city(), actors=[A("dra_ana", "neutral", 540, s=1.6, pose="shrug")],
         fg=stamp("HIPÓTESE", AZ, 540, 480, 140, -8), fg_delay=0.2, cam="in", sfx=[("impact", 0.2, 0.4)]),
    dict(at="ninguém sabe", bg=paper_bg("#1e2232"), actors=[A("dra_ana", "surprised", 540, 2050, 2.6, no_gesture=True)],
         fg=qm(540, 560, 300, AM), fg_delay=0.1, cam="punch", sfx=[("boing", 0.1, 0.35)]),
    dict(at="Mas uma coisa é certa", bg=starfield(90, 2), actors=[pedra(540, 900, 1.0, False, 0.0)], fg=label("UMA COISA É CERTA", 470, 84, AM),
         fg_delay=0.1, cam="in", glow=True, sfx=[("riser", 0.0, 0.4)]),
    dict(at="a gente deve a vida a uma pedra", bg=paper_bg("#1e2232"), actors=[A("voce", "happy", 330, s=1.4, pose="both_up"), pedra(780, 900, 0.6, False, 0.2)],
         fg=label("OBRIGADO,", 450, 120, AM) + label("PEDRA!", 580, 140, LJ), fg_delay=0.2, cam="in", fx="sparkle",
         sfx=[("sparkle", 0.2, 0.35), ("pop", 0.8, 0.35)]),
    dict(at="Você preferia um mundo de dinossauros", bg=prehistoric("day", 13), actors=[A("voce", "think", 330, s=1.4, pose="think"), rex(780, 1560, 0.9, True, 0.3)],
         fg=label("DINOSSAUROS", 470, 110, VD), fg_delay=0.2, cam="in", sfx=[("pop", 0.2, 0.35), ("boom", 1.0, 0.3)]),
    dict(at="ou de humanos", bg=future_city(), actors=[A("voce", "happy", 540, 2050, 2.6, no_gesture=True)],
         fg=label("OU HUMANOS?", 470, 130, AZ), fg_delay=0.0, cam="punch", sfx=[("impact", 0.0, 0.45)]),
    dict(at="Porque, no fundo", bg=earth_impact(), actors=[pedra(820, 420, 1.1, True, 0.0)], fg=label("NO FUNDO...", 470, 120, AM),
         fg_delay=0.2, cam="in", sfx=[("riser", 0.1, 0.5)]),
]
