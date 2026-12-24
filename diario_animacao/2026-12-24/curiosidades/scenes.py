from scene_base import *
from bg29 import *

LOOK = "frio"
AM, VM, VD, AZ, RS, LJ = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a"


def ev(svg, t_in):
    return P(svg, 0, 0, 1080, 1920, "float", enter="pop", t_in=t_in)


def voando(kind, expr, cx, feet, s=1.4, **kw):
    return A(kind, expr, cx, feet, s, pose="arms_wide", no_gesture=True, **kw)


SCENES = [
    # GANCHO (quadro 0 = a consequência mais absurda já acontecendo)
    dict(at="Você voaria", bg=cidade_vento(True), actors=[voando("caio", "scared", 560, 980, 1.45)],
         fg=label("E SE A TERRA", 250, 110, AM) + label("PARASSE?", 390, 150, VM) + stamp("E SE?", VM, 830, 1700, 100, -10),
         fg_delay=0, fg_enter=False, cam="zoom_out_fast", flash=True, shake=True, fx="speed", trans="cut", sfx=[("boom", 0.0, 0.55), ("whoosh", 0.5, 0.5)]),
    dict(at="a mil e quinhentos por hora.", bg=contador_card("1.500", "KM/H", sub="SEM SAIR DO LUGAR"), actors=[voando("caio", "scared", 820, 1750, 0.8), ev(stamp("VOANDO", VM, 540, 1450, 110, -10), 0.7)], fg="", cam="punch", sfx=[("impact", 0.0, 0.5), ("tick", 0.6, 0.3)]),
    dict(at="Sem dar um passo.", bg=praca(), actors=[A("leo", "surprised", 540, s=1.6, pose="arms_wide")],
         fg=stamp("PARADO!", LJ, 540, 520, 130, -8), fg_delay=0.1, cam="pan_r", fx="leaves", sfx=[("pop", 0.1, 0.4)]),
    dict(at="É o que aconteceria", bg=starfield(90, 5), actors=[A("caio", "determined", 540, 2050, 2.6, no_gesture=True)],
         fg=qm(860, 700, 240, AM), fg_delay=0.1, cam="in", sfx=[("riser", 0.0, 0.5)]),
    dict(at="se a Terra parasse de girar agora.", bg=terra_parada(estado="normal"), fg=stamp("PAROU", VM, 540, 1450, 150, -10),
         fg_delay=0.4, cam="orbit", flash=True, sfx=[("whoosh", 0.0, 0.5), ("impact", 0.5, 0.5)]),
    dict(at="A gente parece parado,", bg=metro(False), actors=[A("pri", "happy", 300, s=1.35, pose="lean"), A("caio", "neutral", 780, s=1.35, flip=True, pose="stand")],
         fg=label("PARADOS?", 330, 130, AZ), fg_delay=0.1, cam="dolly", sfx=[("pop", 0.1, 0.35)]),
    dict(at="mas o chão aqui no Brasil", bg=fazenda_dia(), actors=[A("surfista", "happy", 540, s=1.6, pose="point_down")],
         fg=label("O CHÃO", 330, 160, AM), fg_delay=0.1, cam="down", sfx=[("whoosh", 0.1, 0.4)]),
    dict(at="anda a uns mil e quinhentos quilômetros por hora,", bg=contador_card("1.500", "KM/H", cor="#6ad0ff", sub="O CHÃO, AGORA MESMO"),
         fg="", cam="zoom_out_fast", fx="speed", sfx=[("tick", 0.0, 0.3), ("tick", 0.4, 0.3), ("ding", 0.9, 0.35)]),
    dict(at="e você junto.", bg=fazenda_dia(), actors=[A("caio", "surprised", 540, 2050, 2.6, no_gesture=True)],
         fg=label("VOCÊ JUNTO", 330, 140, VD), fg_delay=0.0, cam="punch", sfx=[("pop", 0.0, 0.4)]),
    dict(at="Se o planeta freasse de repente,", bg=terra_parada(estado="normal"), actors=[ev(stamp("DE REPENTE", LJ, 540, 1450, 120, -8), 0.7)], fg=label("FREIO!", 330, 200, VM),
         fg_delay=0.0, cam="punch", flash=True, shake=True, trans="glitch", sfx=[("boom", 0.0, 0.55)]),
    dict(at="tudo que não está preso", bg=cidade_vento(False), actors=[A("vovo_lu", "scared", 300, s=1.35, pose="scared"), A("gui", "scared", 780, s=1.35, flip=True, pose="head_hold")],
         fg=label("SOLTO?", 330, 150, AM), fg_delay=0.1, cam="pan_l", fx="speed", sfx=[("whoosh", 0.1, 0.45)]),
    dict(at="continuaria indo pro leste nessa velocidade:", bg=cidade_vento(True, 9), actors=[voando("gui", "scared", 380, 1000, 1.2), voando("vovo_lu", "scared", 760, 1200, 1.2)],
         fg=label("PRO LESTE →", 330, 130, VM), fg_delay=0.0, cam="pan_r", shake=True, fx="speed", sfx=[("whoosh", 0.0, 0.5), ("whoosh", 0.8, 0.4)]),
    dict(at="carro, casa,", bg=lista_card("TUDO VOANDO", ["Carro", "Casa", "Gente", "Oceano"], 0, cor=AZ), fg="", cam="in",
         sfx=[("pop", 0.0, 0.35), ("pop", 0.6, 0.35)]),
    dict(at="gente", bg=lista_card("TUDO VOANDO", ["Carro", "Casa", "Gente", "Oceano"], 2, cor=AZ), actors=[voando("malu", "scared", 800, 1700, 0.9)], fg="", cam="punch",
         sfx=[("pop", 0.0, 0.35)]),
    dict(at="e até o oceano.", bg=beach_day(), actors=[A("surfista", "scared", 540, s=1.6, pose="scared")],
         fg=label("ATÉ O OCEANO", 330, 104, AZ), fg_delay=0.0, cam="orbit", shake=True, fx="bubbles", sfx=[("whoosh", 0.0, 0.5)]),
    dict(at="O ar também.", bg=cidade_vento(True, 12), actors=[A("pri", "scared", 540, 2050, 2.6, no_gesture=True)],
         fg=label("O AR!", 330, 170, VM), fg_delay=0.0, cam="punch", shake=True, fx="speed", sfx=[("whoosh", 0.0, 0.5)]),
    dict(at="Os ventos passariam da velocidade do som.", bg=versus_card("VENTO", "SOM", c1="#6ad0ff", c2="#f29a3a", sub1="1.500 KM/H", sub2="1.235 KM/H"), actors=[A("pri", "scared", 540, 1900, 1.0, pose="head_hold"), ev(stamp("MAIS QUE O SOM", VM, 540, 380, 100, -8), 0.8)], fg="",
         cam="in", sfx=[("impact", 0.0, 0.45), ("boom", 0.8, 0.4)]),
    dict(at="Nem o pior furacão da história", bg=ranking_card("MAIS RÁPIDO", ["Carro na estrada", "Pior furacão", "Terra parada"], 3), fg="", cam="up",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.4, 0.3), ("ding", 0.8, 0.35)]),
    dict(at="chega perto disso.", bg=rua_chuva_neon(), actors=[A("prof_zeca", "surprised", 540, s=1.6, pose="head_hold")],
         fg=stamp("NEM PERTO", VM, 540, 520, 130, -10), fg_delay=0.0, cam="punch", fx="rain", sfx=[("impact", 0.0, 0.45)]),
    # RE-GANCHO
    dict(at="Mas e se ela parasse devagar,", bg=terra_parada(estado="normal"), fg=label("E SE FOSSE", 300, 110, AM) + label("DEVAGAR?", 440, 130, AZ),
         fg_delay=0.0, cam="dolly", sfx=[("swoosh_down", 0.0, 0.5)]),
    dict(at="sem desastre?", bg=laboratorio(), actors=[A("prof_zeca", "neutral", 540, s=1.6, pose="count")],
         fg=qm(860, 640, 240, AM), fg_delay=0.1, cam="in", sfx=[("pop", 0.1, 0.4)]),
    dict(at="Aí é que fica estranho.", bg=laboratorio(), actors=[A("prof_zeca", "surprised", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("ESTRANHO", RS, 540, 520, 130, -8), fg_delay=0.0, cam="punch", shake=True, trans="glitch", sfx=[("glitch", 0.0, 0.4), ("impact", 0.4, 0.4)]),
    dict(at="A Terra é mais gordinha no meio", bg=terra_parada(estado="normal"), fg=label("MAIS GORDINHA", 330, 96, AM) + label("← NO MEIO →", 1350, 100, AZ),
         fg_delay=0.1, cam="out", sfx=[("boing", 0.1, 0.4), ("pop", 0.7, 0.3)]),
    dict(at="justamente porque gira.", bg=mito_verdade_card("A Terra é uma bola perfeita", False), actors=[A("prof_zeca", "happy", 820, 1900, 0.95, flip=True, pose="point")], fg="", cam="punch", sfx=[("impact", 0.0, 0.45)]),
    dict(at="Sem o giro, segundo simulações,", bg=laboratorio(), actors=[A("malu", "determined", 330, s=1.4, pose="point"), A("caio", "surprised", 760, s=1.4, flip=True, pose="shy")],
         fg=label("SIMULAÇÃO", 420, 110, AZ), fg_delay=0.1, cam="pan_l", sfx=[("ding", 0.1, 0.35), ("tick", 0.7, 0.3)]),
    dict(at="a água dos oceanos escorreria pros polos.", bg=terra_parada(estado="parada"), actors=[ev(label("↑", 520, 150, AZ) + label("↓", 1340, 150, AZ), 0.6)], fg=label("ÁGUA PROS POLOS", 330, 84, AZ),
         fg_delay=0.1, cam="up", flash=True, sfx=[("whoosh", 0.0, 0.5), ("swoosh_down", 0.6, 0.4)]),
    dict(at="Ia surgir um continente gigante", bg=terra_parada(estado="parada"), fg=label("CONTINENTE", 420, 110, LJ) + label("GIGANTE", 550, 110, AM),
         fg_delay=0.0, cam="punch", sfx=[("impact", 0.0, 0.5)]),
    dict(at="dando a volta no meio do planeta,", bg=terra_parada(estado="parada", r=430), actors=[ev(stamp("1 SÓ CONTINENTE", LJ, 540, 1480, 100, -8), 0.6)], fg=label("← DANDO A VOLTA →", 420, 80, LJ), fg_delay=0.1, cam="orbit",
         sfx=[("whoosh", 0.0, 0.4), ("ding", 0.7, 0.3)]),
    dict(at="e dois oceanos enormes,", bg=fundo_mar(), actors=[A("surfista", "happy", 540, s=1.6, pose="arms_wide")],
         fg=label("2 OCEANOS", 330, 150, AZ), fg_delay=0.1, cam="orbit", fx="bubbles", sfx=[("pop", 0.1, 0.4)]),
    dict(at="um no norte e outro no sul.", bg=terra_parada(estado="parada"), actors=[ev(label("SUL", 1420, 120, AZ), 0.6)], fg=label("NORTE", 380, 120, AZ),
         fg_delay=0.0, cam="pan_r", sfx=[("tick", 0.0, 0.3), ("tick", 0.6, 0.3)]),
    dict(at="E o dia?", bg=quarto_gamer(), actors=[A("caio", "surprised", 540, 2050, 2.6, no_gesture=True)],
         fg=qm(820, 640, 260, AM), fg_delay=0.0, cam="punch", sfx=[("pop", 0.0, 0.4)]),
    dict(at="Um dia ia durar um ano inteiro:", bg=contador_card("1 ANO", "= 1 DIA", cor="#f29a3a", sub="O SOL NASCE UMA VEZ"), actors=[A("leo", "surprised", 820, 1900, 0.95, flip=True, pose="arms_wide"), ev(stamp("POR ANO", VM, 540, 380, 110, -8), 0.7)], fg="", cam="zoom_out_fast",
         sfx=[("impact", 0.0, 0.45), ("ding", 0.7, 0.35)]),
    dict(at="seis meses de sol queimando", bg=desert("day"), actors=[A("leo", "angry", 540, s=1.6, pose="tired")],
         fg=label("6 MESES DE SOL", 330, 90, LJ), fg_delay=0.1, cam="dolly", tint="#3a1a00", fx="dust", sfx=[("whoosh", 0.1, 0.4)]),
    dict(at="e seis meses de noite congelando.", bg=montanha_neve(), actors=[A("pri", "sad", 540, s=1.6, pose="shy")],
         fg=label("6 MESES DE NOITE", 330, 80, AZ), fg_delay=0.1, cam="pan_l", tint="#0a1430", fx="snow", sfx=[("swoosh_down", 0.1, 0.4)]),
    dict(at="O Papai Noel teria", bg=roof_night(), actors=[A("noel_c", "surprised", 540, s=1.6, pose="arms_wide")],
         fg=label("E O NOEL?", 330, 150, VM), fg_delay=0.1, cam="in", fx="snow", sfx=[("ding", 0.1, 0.4)]),
    dict(at="uma noite de Natal de seis meses.", bg=roof_night(), actors=[A("noel_c", "happy", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("NATAL DE 6 MESES", VD, 540, 520, 96, -8), fg_delay=0.1, cam="punch", fx="confetti", sfx=[("sparkle", 0.1, 0.45)]),
    dict(at="Você ia preferir morar no lado do sol", bg=versus_card("SOL", "NOITE", c1="#f29a3a", c2="#3a4a8a", sub1="6 MESES DE CALOR", sub2="6 MESES DE FRIO"),
         actors=[A("leo", "angry", 260, 1900, 0.95, pose="tired"), A("pri", "sad", 820, 1900, 0.95, flip=True, pose="shy"), ev(qm(540, 420, 200, AM), 0.8)], fg="", cam="in", sfx=[("impact", 0.0, 0.45), ("impact", 0.7, 0.4)]),
    dict(at="ou no lado da noite?", bg=terra_parada(estado="dia_noite"), fg=qm(860, 1500, 260, AM), fg_delay=0.1, cam="orbit", sfx=[("pop", 0.1, 0.4)]),
    # LOOP
    dict(at="Porque se o chão parasse agora,", bg=cidade_vento(False, 3), actors=[A("caio", "scared", 540, s=1.6, pose="scared")],
         fg=label("SE PARASSE", 330, 120, AM) + label("AGORA...", 460, 110, VM), fg_delay=0.0, cam="punch", shake=True, fx="speed",
         sfx=[("riser", 0.0, 0.6)]),
]
