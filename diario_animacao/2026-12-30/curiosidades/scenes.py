import math
from scene_base import *
from bg5 import stamp
from bg10 import say
from bg28 import contador_card, versus_card, timeline_card, mito_verdade_card, festa
from bg42 import (calendario_parede, escritorio_1902, fabrica_camera, salao_assembleia, praia_reveillon, folha_mes, calendario13,
                  camera_antiga, fogos)

LOOK = "pastel"
AM, VM, VD, AZ, RS, LJ, RX, BR = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f28a2a", "#c08aff", "#f8f4ec"


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


GATO = lambda cx, cy, s=1.0: B(lambda t: cat(0, 0, s, t=t, tipo="preto", expr="bravo" if t > .6 else "normal"), cx, cy, w=int(420 * s), h=int(420 * s))
MES = lambda cx, cy, s=1.0, mes="SOL", d=13, c=LJ, t_in=0.2: pr(folha_mes(0, 0, s, mes, d, c), cx, cy, int(640 * s), int(760 * s), t_in)
CAL13 = lambda cx, cy, s=1.0, at=6: B(lambda t: calendario13(0, 0, s, ativo=at, t=t), cx, cy, w=int(920 * s), h=int(980 * s))
FOGOS = lambda cx, cy, s=1.0, c=AM, d=0.0: B(lambda t: fogos(0, 0, s, t=max(0, t - d) % 1.2, c=c, seed=int(cx)), cx, cy, w=int(520 * s), h=int(520 * s))
CAM = lambda cx, cy, s=1.0: B(lambda t: camera_antiga(0, 0, s, flash=max(0, 1 - abs(t - .6) * 4)), cx, cy, w=int(620 * s), h=int(720 * s))

# fichas: Nanda (protagonista, black power, roupa laranja, faixa rosa) | o inventor de 1902 (bigode branco, terno marrom)
# Beto, Vovó Lu e Léo (figurantes) | calendário: meses de 28 dias, o 13 em vermelho, o mês SOL em laranja
SCENES = [
    # GANCHO — sexta-feira 13 em todo mês
    dict(at="Sexta-feira treze,", musica="01_curioso_marimba", bg=calendario_parede(), actors=[MES(330, 820, .95, "SEXTA 13", 13, VM, 0.0), GATO(820, 1330, 1.1), A("nanda", "apavorado", 760, 1520, 1.2, anim="panico")],
         fg=label("E SE...?", 300, 170, AM) + stamp("TODO MÊS!", VM, 540, 1760, 90, -6), fg_delay=0, fg_enter=False, cam="punch", flash=True, trans="cut",
         sfx=[("boom", 0.0, 0.5), ("miado", 0.4, 0.35)]),
    dict(at="em todo mês do ano.", bg=calendario_parede(), actors=[CAL13(540, 900, 1.0, 0)], fg=label("TODO MÊS", 330, 140, VM) + label("versão animada do ImaginaSó", 1840, 34, BR), fg_delay=0.2, cam="in",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.4, 0.3), ("tick", 0.8, 0.3)]),
    dict(at="É o que aconteceria", bg=rua_bairro(), actors=[A("nanda", "confuso", 540, 2050, 2.6, no_gesture=True)], fg=qm(860, 520, 220), fg_delay=0.2, cam="dolly",
         sfx=[("duvida", 0.1, 0.35)]),
    dict(at="se o ano tivesse treze meses.", bg=contador_card("13", "MESES", cor=LJ, sub="NO ANO"), actors=[A("nanda", "encantado", 820, 1500, 1.0, flip=True, pose="count")], fg="", cam="punch",
         sfx=[("ding", 0.0, 0.4), ("pop", 0.4, 0.3)]),
    dict(at="E isso quase virou lei no mundo.", bg=salao_assembleia(), actors=[A("beto", "pensativo", 300, s=1.3, pose="think"), A("vovo_lu", "desconfiado", 790, s=1.3, flip=True)], fg=stamp("QUASE LEI", VM, 540, 460, 110, -6),
         fg_delay=0.5, cam="pan_r", sfx=[("aplauso", 0.0, 0.3), ("carimbo", 0.5, 0.4)]),
    # o inventor
    dict(at="Em mil novecentos e dois,", bg=timeline_card([("1902", "A IDEIA"), ("1928", "A EMPRESA"), ("1937", "O NÃO")], 0, AM), actors=[], fg="", cam="zoom_out_fast", trans="whip_v",
         sfx=[("whoosh", 0.0, 0.4), ("tick", 0.4, 0.3)]),
    dict(at="um inglês chamado Moses Cotsworth", bg=escritorio_1902(), actors=[A("inventor_1902_c", "orgulhoso", 540, s=1.6, pose="salute")], fg=label("O INVENTOR", 300, 130, AM), fg_delay=0.1, cam="up",
         sfx=[("pop", 0.0, 0.35), ("sino", 0.4, 0.3)]),
    dict(at="inventou um calendário novo:", bg=escritorio_1902(), actors=[A("inventor_1902_c", "convencido", 300, s=1.4, pose="point"), MES(780, 900, .7, "NOVO", 0, AZ, 0.3)], fg="", cam="dolly", fx="sparkle",
         sfx=[("pencil", 0.0, 0.35), ("ding", 0.6, 0.35)]),
    dict(at="treze meses,", bg=calendario_parede(), actors=[CAL13(540, 900, 1.0, 12)], fg=label("13 MESES", 330, 150, LJ), fg_delay=0.1, cam="in", sfx=[("marimba", 0.0, 0.35)]),
    dict(at="todos com vinte e oito dias.", bg=contador_card("28", "DIAS", cor=AZ, sub="CADA MÊS"), actors=[A("inventor_1902_c", "orgulhoso", 860, 1780, .85, flip=True, pose="count")], fg=stamp("TODOS", AZ, 540, 1380, 110, -6), fg_delay=0.8, cam="punch", sfx=[("ding", 0.0, 0.4), ("carimbo", 0.8, 0.35)]),
    dict(at="Exatamente quatro semanas.", bg=calendario_parede(), actors=[MES(540, 880, 1.0, "FEV", 0, VD, 0.1), A("nanda", "encantado", 880, 1560, .9, flip=True, pose="count")], fg=label("4 SEMANAS", 300, 140, VD), fg_delay=0.2,
         cam="dolly", sfx=[("click", 0.0, 0.3), ("click", 0.3, 0.3), ("click", 0.6, 0.3)]),
    dict(at="O mês extra se chamaria Sol", bg=beach_day(), actors=[MES(540, 900, .9, "SOL", 0, LJ, 0.1)], fg=label("MÊS SOL", 300, 160, LJ), fg_delay=0.1, cam="up", fx="sparkle", sfx=[("coro", 0.0, 0.35)]),
    dict(at="e ficaria entre junho e julho.", bg=versus_card("JUNHO", "JULHO", c1=AZ, c2=VD), actors=[MES(540, 960, .5, "SOL", 0, LJ, 0.3)], fg="", cam="orbit", sfx=[("swoosh_down", 0.2, 0.35)]),
    dict(at="Todo mês começaria num domingo.", bg=praca(), actors=[A("leo", "rindo", 330, s=1.4, anim="danca"), A("nanda", "gargalhada", 780, s=1.4, flip=True, anim="pula")], fg=label("DOMINGO", 300, 160, VD) + label("TODO MÊS", 450, 120, BR),
         fg_delay=0.1, cam="pan_l", fx="confetti", sfx=[("fanfarra", 0.0, 0.35)]),
    dict(at="Seu aniversário cairia sempre", bg=festa(), actors=[pr(bolo(0, 0, 1.2), 540, 1150, 460, 460, 0.1), A("nanda", "apaixonado", 300, 1500, 1.1)], fg=label("PARABÉNS!", 330, 140, RS), fg_delay=0.2, cam="in",
         sfx=[("pop", 0.0, 0.35), ("sininhos", 0.4, 0.3)]),
    dict(at="no mesmo dia da semana.", bg=contador_card("SEMPRE", "O MESMO DIA", cor=RS), actors=[A("nanda", "convencido", 860, 1780, .85, flip=True, anim="pula")], fg=stamp("TODO ANO", RS, 540, 1380, 100, -6), fg_delay=0.7, cam="punch",
         sfx=[("click", 0.0, 0.35), ("ding", 0.5, 0.35)]),
    dict(at="Nasceu numa segunda?", bg=festa(), actors=[A("beto", "desconfiado", 540, 2050, 2.6, no_gesture=True)], fg=label("SEGUNDA?", 300, 160, AZ), fg_delay=0.1, cam="dolly", sfx=[("despertador", 0.0, 0.35)]),
    dict(at="Adeus, festa.", bg=festa(), actors=[A("beto", "entediado", 540, 1500, 1.6, pose="tired")], fg=stamp("ADEUS FESTA", VM, 540, 460, 100, -8), fg_delay=0.2, cam="zoom_out_fast", tint="night",
         sfx=[("fracasso", 0.0, 0.4), ("carimbo", 0.3, 0.35)]),
    # a conta
    dict(at="Mas treze vezes vinte e oito", bg=contador_card("13×28", "", cor=AM), actors=[A("inventor_1902_c", "pensativo", 830, 1700, .9, flip=True, pose="think")], fg="", cam="in", sfx=[("pencil", 0.0, 0.35)]),
    dict(at="dá trezentos e sessenta e quatro.", bg=contador_card("364", "DIAS", cor=AZ), actors=[A("nanda", "confuso", 860, 1780, .85, flip=True, pose="count")], fg=stamp("FALTA 1", VM, 540, 1380, 110, -6), fg_delay=1.0, cam="punch", flash=True, sfx=[("ding", 0.0, 0.45), ("carimbo", 1.0, 0.35)]),
    dict(at="Sobra um dia.", bg=contador_card("+1", "SOBRA UM DIA", cor=VM), actors=[A("nanda", "apavorado", 820, 1700, .9, flip=True, anim="pula")], fg="", cam="punch", shake=True, sfx=[("susto", 0.0, 0.4)]),
    dict(at="Seria o Dia do Ano,", musica="11_disco", bg=calendario_parede(), actors=[MES(540, 880, 1.0, "DIA DO ANO", 0, RX, 0.1)], fg=label("DIA DO ANO", 330, 130, RX), fg_delay=0.2, cam="up", fx="stars",
         sfx=[("magia", 0.0, 0.4)]),
    dict(at="fora de qualquer semana:", bg=calendario_parede(), actors=[A("leo", "tonto", 540, 1500, 1.5, anim="flutua")], fg=label("FORA DA", 300, 150, BR) + label("SEMANA", 450, 150, RX), fg_delay=0.1, cam="orbit",
         sfx=[("tontura", 0.0, 0.35)]),
    dict(at="nem segunda, nem domingo.", bg=versus_card("SEGUNDA", "DOMINGO", c1=AZ, c2=VD), actors=[], fg=stamp("NENHUM", VM, 540, 960, 140, -10), fg_delay=0.6, cam="punch", sfx=[("click", 0.0, 0.35), ("carimbo", 0.6, 0.4)]),
    dict(at="E sabe quando ele cairia?", bg=calendario_parede(), actors=[A("nanda", "pensativo", 540, 2050, 2.6, no_gesture=True)], fg=qm(860, 520, 220), fg_delay=0.3, cam="dolly", sfx=[("rufo", 0.0, 0.4)]),
    dict(at="No lugar do trinta e um de dezembro.", bg=contador_card("31", "DE DEZEMBRO", cor=AM), actors=[A("vovo_lu", "apavorado", 860, 1780, .85, flip=True, anim="panico"), FOGOS(260, 400, .6, RS, .3)], fg=stamp("SUMIU", VM, 540, 1380, 120, -8), fg_delay=1.1, cam="in", sfx=[("ding", 0.0, 0.4), ("carimbo", 0.8, 0.4)]),
    dict(at="O Réveillon seria", bg=praia_reveillon(), actors=[FOGOS(260, 520, 1.0, AM), FOGOS(800, 420, 1.1, RS, .4), A("nanda", "encantado", 540, 1560, 1.3, anim="pula")], fg=label("RÉVEILLON", 300, 140, AM), fg_delay=0.1,
         cam="up", fx="confetti", sfx=[("boom", 0.0, 0.35), ("boom", 0.4, 0.3)]),
    dict(at="num dia que não existe.", bg=praia_reveillon(), actors=[FOGOS(540, 520, 1.3, AZ), A("vovo_lu", "confuso", 300, 1560, 1.2), A("leo", "gargalhada", 790, 1560, 1.2, flip=True, anim="danca")],
         fg=stamp("NÃO EXISTE", RX, 540, 1000, 110, -6), fg_delay=0.4, cam="orbit", sfx=[("boom", 0.0, 0.35), ("carimbo", 0.4, 0.35)]),
    # RE-GANCHO
    dict(at="Mas o mais estranho ainda vem.", musica="07_maravilha", bg=fabrica_camera(), actors=[A("nanda", "apavorado", 540, 2050, 2.6, no_gesture=True, expr2="desconfiado")], fg=label("O MAIS", 300, 150, BR) + label("ESTRANHO", 450, 150, VM),
         fg_delay=0.2, cam="zoom_out_fast", flash=True, trans="glitch", sfx=[("glitch", 0.0, 0.4), ("riser", 0.3, 0.3)]),
    dict(at="Uma empresa gigante usou de verdade:", bg=fabrica_camera(), actors=[A("seu_tonho", "orgulhoso", 300, s=1.4, pose="arms_wide"), CAM(780, 1100, .9)], fg=stamp("DE VERDADE", VD, 540, 460, 110, -6),
         fg_delay=0.5, cam="pan_r", sfx=[("camera", 0.6, 0.45), ("carimbo", 0.5, 0.35)]),
    dict(at="a Kodak,", bg=fabrica_camera(), actors=[CAM(540, 1000, 1.3)], fg=label("A EMPRESA", 300, 140, AM) + label("DE FILMES", 450, 120, BR), fg_delay=0.0, cam="punch", sfx=[("camera", 0.5, 0.5)]),
    dict(at="de mil novecentos e vinte e oito", bg=timeline_card([("1902", "A IDEIA"), ("1928", "A EMPRESA"), ("1937", "O NÃO")], 1, AM), actors=[CAM(820, 1500, .5)], fg=stamp("1928", AM, 720, 1150, 100, -6), fg_delay=0.9, cam="in", sfx=[("tick", 0.0, 0.3), ("camera", 0.6, 0.35), ("carimbo", 0.9, 0.35)]),
    dict(at="até mil novecentos e oitenta e nove.", bg=contador_card("61", "ANOS", cor=VD, sub="1928 → 1989"), actors=[A("seu_tonho", "rindo", 820, 1700, .9, flip=True, pose="victory")], fg="", cam="punch",
         sfx=[("moeda", 0.0, 0.35), ("fanfarra", 0.4, 0.3)]),
    dict(at="A Liga das Nações quase aprovou,", bg=salao_assembleia(), actors=[A("inventor_1902_c", "suplicante", 330, s=1.4, pose="open"), A("beto", "pensativo", 780, s=1.3, flip=True, pose="think")], fg=label("QUASE...", 300, 160, AM),
         fg_delay=0.2, cam="dolly", sfx=[("rufo", 0.0, 0.4)]),
    dict(at="mas recusou em mil novecentos e trinta e sete.", bg=salao_assembleia(), actors=[A("inventor_1902_c", "gritando", 540, 2050, 2.6, no_gesture=True)], fg=stamp("RECUSADO", VM, 540, 480, 130, -10) + label("1937", 1380, 150, BR),
         fg_delay=0.4, cam="punch", shake=True, sfx=[("fracasso", 0.3, 0.4), ("carimbo", 0.4, 0.45)]),
    # pergunta (2 opções) + loop
    dict(at="E você,", bg=praca(), actors=[A("nanda", "desconfiado", 540, 1500, 1.7, pose="point")], fg=label("E VOCÊ?", 330, 160, AZ), fg_delay=0.1, cam="in", sfx=[("whoosh", 0.0, 0.35)]),
    dict(at="ia querer treze meses", bg=versus_card("13 MESES", "12 MESES", c1=LJ, c2=AZ), actors=[MES(300, 1300, .4, "SOL", 0, LJ, 0.1)], fg="", cam="punch", sfx=[("ding", 0.0, 0.4)]),
    dict(at="ou ficar com doze?", bg=versus_card("13 MESES", "12 MESES", c1=LJ, c2=AZ), actors=[MES(300, 1300, .4, "SOL", 0, LJ, 0.0), MES(780, 1300, .4, "DEZ", 0, AZ, 0.2)], fg=qm(540, 1720, 160), fg_delay=0.3, cam="orbit",
         sfx=[("pop", 0.0, 0.35), ("duvida", 0.4, 0.3)]),
    dict(at="Porque com treze meses,", bg=calendario_parede(), actors=[CAL13(540, 900, 1.0, 6), GATO(860, 1360, .8)], fg="", cam="dolly", trans="flash", sfx=[("riser", 0.0, 0.4), ("miado", 0.6, 0.3)]),
    dict(at="ia ter", bg=calendario_parede(), actors=[MES(540, 900, 1.0, "SEXTA 13", 13, VM, 0.0)], fg="", cam="punch", flash=True, sfx=[("sting", 0.0, 0.4)]),
]
