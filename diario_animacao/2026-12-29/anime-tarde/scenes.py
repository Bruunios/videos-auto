import math
from scene_base import *
from bg5 import stamp
from bg10 import say
from bg28 import contador_card, versus_card, antes_depois_card
from bg41 import (fruta_dourada, tambor, punho_gigante, mar_pirata, navio_governo, ilha_wano, ceu_sol, vila_porto)

LOOK = "quente"
AM, VM, VD, AZ, RS, LJ, RX, BR = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f28a2a", "#c08aff", "#f8f4ec"


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


FRUTA = lambda cx, cy, s=1.0, t=0.2, br=False: pr(fruta_dourada(0, 0, s, brilho=br), cx, cy, int(560 * s), int(560 * s), t)
TAMBOR = lambda cx, cy, s=1.0: B(lambda t: tambor(0, 0, s, t=t), cx, cy, w=int(700 * s), h=int(620 * s))
PUNHO = lambda: B(lambda t: punho_gigante(-200 + t * 420, 0, 1.3 + t * .3, -8), 540, 900, w=1400, h=900)

# fichas (iguais do início ao fim; versão NOSSA, sem chapéu de palha, colete vermelho nem cicatriz oficiais):
# Luffy = cabelo castanho bagunçado, regata AZUL-CÉU, bermuda creme, MEDALHA DE SOL (marca, ligada ao Deus do Sol)
# Kaido = gigante de MOICANO VINHO, barba, casaco roxo-escuro | Shanks = loiro ondulado, casaco verde, QUEPE de capitão
# Agente do governo = terno preto, óculos escuros | a fruta = dourada com listras laranja (desenho nosso)
SCENES = [
    # GANCHO — o momento da virada: Luffy despertando, rindo, com o sol atrás
    dict(at="A fruta do Luffy", musica="03_aventura_epica", bg=ceu_sol(), actors=[A("luffy_c", "gargalhada", 540, 1560, 2.1, anim="pula"), FRUTA(860, 560, 0.75, 0.0, True)],
         fg=label("ONE PIECE", 230, 140, VM) + stamp("SPOILER", VM, 830, 1840, 80, -10), fg_delay=0, fg_enter=False, cam="punch", flash=True, shake=True, trans="cut", fx="sparkle",
         sfx=[("boom", 0.0, 0.5), ("magia", 0.2, 0.4)]),
    dict(at="nunca foi de borracha.", bg=ceu_sol(), actors=[FRUTA(540, 950, 1.3, 0.0)], fg=stamp("BORRACHA?", VM, 540, 420, 120, -8) + stamp("NÃO!", VM, 540, 1450, 150, 8), fg_delay=0.2, cam="in",
         sfx=[("boing", 0.0, 0.4), ("carimbo", 0.4, 0.45)]),
    dict(at="Era a fruta de um deus.", bg=ceu_sol(), actors=[FRUTA(540, 950, 1.4, 0.0, True)], fg=label("DE UM", 300, 150, BR) + label("DEUS", 450, 190, AM), fg_delay=0.1, cam="zoom_out_fast", fx="sparkle",
         sfx=[("coro", 0.0, 0.4), ("sininhos", 0.3, 0.3)]),
    dict(at="Luffy é um garoto", bg=vila_porto(), actors=[A("luffy_c", "rindo", 540, s=1.6, pose="wave")], fg=label("LUFFY", 300, 190, AZ) + label("versão animada do Studio Anime Flash", 1840, 34, BR), fg_delay=0.0,
         cam="up", trans="whip_v", sfx=[("pop", 0.0, 0.4), ("risadinha", 0.3, 0.3)]),
    dict(at="que comeu uma fruta do diabo", bg=vila_porto(), actors=[A("luffy_c", "nojo", 540, 2050, 2.6, no_gesture=True), FRUTA(860, 1050, 0.5, 0.2)], fg=label("ECA!", 300, 170, VD), fg_delay=0.3, cam="punch",
         sfx=[("mordida", 0.1, 0.45), ("fracasso", 0.6, 0.3)]),
    dict(at="e virou borracha:", bg=vila_porto(), actors=[A("luffy_c", "encantado", 540, 1500, 1.5, anim="pula")], fg=stamp("BORRACHA", LJ, 540, 480, 130, -8), fg_delay=0.2, cam="dolly",
         sfx=[("boing", 0.1, 0.45), ("carimbo", 0.4, 0.4)]),
    dict(at="estica, quica, apanha e não quebra.", bg=mar_pirata(), actors=[A("luffy_c", "convencido", 540, 1300, 1.5, anim="gira")], fg=label("ESTICA", 380, 120, AM) + label("QUICA", 520, 120, BR) + label("NÃO QUEBRA", 1650, 100, VD),
         fg_delay=0.1, cam="orbit", sfx=[("mola", 0.0, 0.4), ("boing", 0.4, 0.4), ("impact", 0.8, 0.3)]),
    dict(at="Ele sonha ser o Rei dos Piratas.", bg=mar_pirata("tarde"), actors=[A("luffy_c", "orgulhoso", 540, s=1.6, pose="victory")], fg=label("REI DOS", 300, 160, AM) + label("PIRATAS", 450, 160, BR), fg_delay=0.1,
         cam="pan_r", fx="confetti", sfx=[("fanfarra", 0.1, 0.4)]),
    dict(at="A fruta tinha sido roubada de um navio do Governo Mundial", bg=navio_governo(), actors=[A("agente_gov_c", "furioso", 300, s=1.4, pose="point"), FRUTA(820, 700, 0.5, 0.3)],
         fg=label("GOVERNO", 300, 140, BR) + stamp("ROUBADA", VM, 700, 1000, 110, 10), fg_delay=0.5, cam="pan_l", sfx=[("apito", 0.0, 0.4), ("carimbo", 0.5, 0.4)]),
    dict(at="pelo pirata Shanks,", bg=vila_porto(), actors=[A("shanks_c", "piscadinha", 540, s=1.6, pose="salute")], fg=label("SHANKS", 300, 180, VD), fg_delay=0.0, cam="up",
         sfx=[("pop", 0.0, 0.4), ("risadinha", 0.4, 0.3)]),
    dict(at="o herói dele.", bg=vila_porto(), actors=[A("shanks_c", "rindo", 760, s=1.4, flip=True, pose="hips"), A("luffy_c", "apaixonado", 300, 1500, 1.1, anim="pula")], fg=heart(300, 700, 1.4), fg_delay=0.3,
         cam="in", fx="hearts", sfx=[("harpa", 0.1, 0.35)]),
    dict(at="Mas por que o governo guardava uma fruta tão boba?", bg=navio_governo(), actors=[A("agente_gov_c", "desconfiado", 540, s=1.6, pose="think")], fg=qm(540, 480, 260), fg_delay=0.3, cam="dolly",
         sfx=[("duvida", 0.2, 0.4), ("pizz", 0.8, 0.3)]),
    # RE-GANCHO
    dict(at="E aí tudo vira de cabeça pra baixo.", musica="06_tensao", bg=ilha_wano("night"), actors=[A("luffy_c", "tonto", 540, 2050, 2.6, no_gesture=True)], fg=label("E AÍ...", 300, 170, VM),
         fg_delay=0.2, cam="zoom_out_fast", flash=True, trans="glitch", sfx=[("glitch", 0.0, 0.45), ("tontura", 0.3, 0.4)]),
    dict(at="Na ilha de Wano,", bg=ilha_wano(), actors=[], fg=label("WANO", 300, 200, RS), fg_delay=0.1, cam="pan_r", fx="leaves", sfx=[("vento", 0.0, 0.4), ("sino", 0.3, 0.3)]),
    dict(at="o Luffy enfrenta Kaido,", bg=ilha_wano(), actors=[A("kaido_c", "furioso", 720, s=2.0, flip=True, pose="flex"), A("luffy_c", "furioso", 230, s=1.1, pose="fist_up")], fg=label("KAIDO", 300, 190, RX), fg_delay=0.1,
         cam="up", shake=True, sfx=[("rugido", 0.0, 0.45), ("trovao", 0.4, 0.3)]),
    dict(at="o mais forte do mundo.", bg=contador_card("Nº1", "DO MUNDO", cor=RX, sub="O MAIS FORTE"), actors=[A("kaido_c", "convencido", 780, 1500, 1.1, flip=True, pose="cross")], fg="", cam="punch",
         sfx=[("timpano", 0.0, 0.45)]),
    dict(at="Perde.", bg=ilha_wano("night"), actors=[A("luffy_c", "apavorado", 540, 1500, 1.5, anim="cai")], fg=stamp("PERDE", VM, 540, 480, 160, -10), fg_delay=0.1, cam="punch", shake=True, flash=True,
         sfx=[("impact", 0.0, 0.5), ("queda", 0.3, 0.4)]),
    dict(at="Perde de novo.", bg=ilha_wano("night"), actors=[A("kaido_c", "gargalhada", 540, 2050, 2.6, no_gesture=True)], fg=stamp("DE NOVO", VM, 540, 480, 130, 8), fg_delay=0.2, cam="in", shake=True,
         sfx=[("impact", 0.0, 0.45), ("risadinha", 0.4, 0.35)]),
    dict(at="Cai, sem vida.", bg=ilha_wano("night"), actors=[L("luffy_c", "closed", 540, 1420, 1.4)], fg=label("SEM VIDA", 300, 150, BR), fg_delay=0.3, cam="dolly", tint="night", auto_sfx=False,
         sfx=[("sino", 0.0, 0.3)]),
    dict(at="De repente, o coração dele", bg=ilha_wano("night"), actors=[L("luffy_c", "closed", 540, 1420, 1.4), TAMBOR(540, 900, 0.7)], fg="", cam="in", tint="night",
         sfx=[("heartbeat", 0.0, 0.5)]),
    dict(at="começa a bater num ritmo de tambor.", bg=ceu_sol(), actors=[TAMBOR(540, 950, 1.3)], fg=label("TUM-TUM", 300, 160, VM) + label("TUM!", 1650, 180, AM), fg_delay=0.1, cam="punch", shake=True,
         sfx=[("heartbeat", 0.0, 0.5), ("timpano", 0.5, 0.4)]),
    dict(at="Ele se levanta rindo.", musica="08_heroico", bg=ceu_sol(), actors=[A("luffy_c", "rindo", 540, 1500, 1.6, anim="pula")], fg=label("HA HA HA!", 300, 150, AM), fg_delay=0.1, cam="up", fx="sparkle",
         sfx=[("risadinha", 0.0, 0.45), ("fanfarra", 0.4, 0.35)]),
    dict(at="A fruta desperta.", bg=ceu_sol(), actors=[FRUTA(540, 900, 1.5, 0.0, True)], fg=stamp("DESPERTA!", AM, 540, 1500, 130, -8), fg_delay=0.3, cam="zoom_out_fast", flash=True,
         sfx=[("magia", 0.0, 0.45), ("carimbo", 0.3, 0.4)]),
    dict(at="O nome verdadeiro era Fruta Humano Humano,", bg=contador_card("?", "NOME VERDADEIRO", cor=AM), actors=[FRUTA(540, 760, 0.6, 0.2, True)], fg=label("HUMANO", 1300, 140, BR) + label("HUMANO", 1450, 140, AM), fg_delay=0.6,
         cam="in", sfx=[("rufo", 0.0, 0.4), ("ding", 0.6, 0.4)]),
    dict(at="modelo Nika,", bg=ceu_sol(), actors=[A("luffy_c", "orgulhoso", 540, 2050, 2.6, no_gesture=True)], fg=label("NIKA", 320, 220, AM), fg_delay=0.0, cam="punch", sfx=[("coro", 0.0, 0.4)]),
    dict(at="o Deus do Sol,", bg=ceu_sol(), actors=[A("luffy_c", "encantado", 540, 1300, 1.5, anim="flutua")], fg=label("DEUS", 280, 170, BR) + label("DO SOL", 440, 160, AM), fg_delay=0.1, cam="orbit", fx="stars",
         sfx=[("sininhos", 0.0, 0.4)]),
    dict(at="o guerreiro da libertação.", bg=ilha_wano(), actors=[A("luffy_c", "convencido", 540, s=1.6, pose="salute")], fg=label("GUERREIRO", 300, 130, VM) + label("DA LIBERTAÇÃO", 440, 90, BR), fg_delay=0.1,
         cam="pan_l", fx="confetti", sfx=[("fanfarra", 0.1, 0.35)]),
    dict(at="Por oitocentos anos o governo tentou pegar essa fruta,", bg=contador_card("800", "ANOS", cor=AM, sub="ATRÁS DA FRUTA"), actors=[A("agente_gov_c", "furioso", 820, 1500, 1.0, flip=True, pose="reach")], fg="",
         cam="in", sfx=[("tick", 0.0, 0.3), ("tick", 0.5, 0.3), ("ding", 1.0, 0.35)]),
    dict(at="e escondeu o nome chamando ela de borracha.", bg=antes_depois_card("NIKA", "BORRACHA", c1=AM, c2="#8a8e98"), actors=[FRUTA(760, 640, 0.8, 0.1, True), FRUTA(760, 1400, 0.8, 0.6)], fg="", cam="punch",
         sfx=[("click", 0.0, 0.35), ("boing", 0.6, 0.35)]),
    dict(at="Agora o corpo dele vira desenho animado:", bg=ilha_wano(), actors=[A("luffy_c", "rindo", 540, 1500, 1.5, anim="danca")], fg=label("DESENHO", 400, 150, AM) + label("ANIMADO", 550, 150, BR), fg_delay=0.1, cam="dolly", fx="confetti",
         sfx=[("badumtss", 0.1, 0.35), ("boing", 0.5, 0.35)]),
    dict(at="olho saltando,", bg=ilha_wano(), actors=[A("luffy_c", "encantado", 540, 2050, 2.6, no_gesture=True, expr2="apavorado")], fg=label("BOING!", 300, 170, AM), fg_delay=0.2, cam="punch",
         sfx=[("boing", 0.0, 0.45), ("mola", 0.4, 0.35)]),
    dict(at="punho gigante,", bg=ilha_wano(), actors=[PUNHO()], fg=stamp("POW!", AM, 540, 480, 170, -10), fg_delay=0.3, cam="zoom_out_fast", fx="speed", shake=True,
         sfx=[("whoosh", 0.0, 0.45), ("impact", 0.3, 0.5)]),
    dict(at="e ele derrota o Kaido.", bg=ilha_wano("night"), actors=[A("kaido_c", "tonto", 540, 1500, 1.8, anim="cai")], fg=stamp("K.O.", VM, 540, 480, 180, -10), fg_delay=0.3, cam="punch", flash=True, shake=True,
         sfx=[("queda", 0.2, 0.45), ("aplauso", 0.6, 0.35)]),
    dict(at="Luffy vira um dos quatro imperadores do mar.", bg=contador_card("4", "IMPERADORES", cor=AZ, sub="DO MAR"), actors=[A("luffy_c", "orgulhoso", 820, 1500, 1.0, flip=True, pose="victory")], fg="",
         cam="in", fx="confetti", sfx=[("fanfarra", 0.0, 0.4), ("moeda", 0.5, 0.3)]),
    dict(at="E você, queria o poder da borracha", bg=versus_card("BORRACHA", "DEUS DO SOL", c1=LJ, c2=AM), actors=[FRUTA(300, 1500, 0.4, 0.2), FRUTA(780, 1500, 0.4, 0.5, True)], fg="", cam="punch",
         sfx=[("ding", 0.0, 0.4), ("pop", 0.5, 0.3)]),
    dict(at="ou o do Deus do Sol?", bg=ceu_sol(), actors=[A("luffy_c", "piscadinha", 540, 2050, 2.6, no_gesture=True)], fg=qm(860, 480, 220), fg_delay=0.2, cam="orbit", fx="sparkle",
         sfx=[("sininhos", 0.0, 0.35), ("duvida", 0.5, 0.3)]),
    # LOOP -> "A fruta do Luffy nunca foi de borracha."
    dict(at="Porque o segredo é que", bg=navio_governo(), actors=[FRUTA(540, 900, 1.1, 0.1)], fg=label("SEGREDO", 300, 160, AM), fg_delay=0.2, cam="zoom_out_fast", trans="flash",
         sfx=[("riser", 0.0, 0.4), ("rufo", 0.4, 0.3)]),
]
