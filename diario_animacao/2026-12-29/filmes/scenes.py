from scene_base import *
from bg5 import stamp
from bg10 import say
from bg28 import contador_card, versus_card, lista_card, antes_depois_card, timeline_card
from bg40 import (cabeca_falsa, colher, cortador, jangada, flor, alcatraz_ilha, cela, corredor_celas, chuveiro_prisao,
                  sala_diretor, telhado_prisao, baia_noite, pedras_flor)

LOOK = "frio"
AM, VM, VD, AZ, RS, LJ, RX, BR = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f28a2a", "#c08aff", "#f8f4ec"


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


CAB = lambda cx, cy, s=1.0, t=0.2: pr(cabeca_falsa(0, 0, s), cx, cy, int(300 * s), int(340 * s), t)
COL = lambda cx, cy, s=1.0, t=0.2, rot=-20: pr(colher(0, 0, s, rot), cx, cy, int(260 * s), int(380 * s), t)
COR = lambda cx, cy, s=1.0, t=0.2: pr(cortador(0, 0, s), cx, cy, int(300 * s), int(160 * s), t)
FLOR = lambda cx, cy, s=1.0, t=0.2: pr(flor(0, 0, s), cx, cy, int(300 * s), int(500 * s), t)
JAN = lambda cx, cy, s=1.0, vx=0: B(lambda t: jangada(vx * t, 0, s, t=t), cx, cy, w=int(760 * s) + abs(vx) * 3, h=int(260 * s))

# fichas (iguais do início ao fim; versão NOSSA, nada do figurino oficial):
# Frank = cabelo castanho-acinzentado, uniforme azul-acinzentado, CACHECOL TIJOLO (marca: o cérebro da fuga)
# John = ruivo cacheado, FAIXA AMARELA | Clarence = loiro raspado, bigode, BONÉ LARANJA (os irmãos)
# Charley = careca de óculos, magro (o medroso) | Wolf = brutamontes de moicano e barba preta
# Diretor = grisalho, CHAPÉU e gravata vinho | marca do final: a flor branca
SCENES = [
    # GANCHO — o momento mais chocante: a cela vazia com a cabeça falsa no travesseiro
    dict(at="Eles fugiram", musica="01_suspense_pulsante", bg=cela(cabeca=False, buraco=1, noite=False), actors=[CAB(300, 1080, 1.15, 0.0), A("policial2", "apavorado", 820, 1500, 1.35, anim="panico", flip=True)],
         fg=label("FUGA DE", 300, 120, BR) + label("ALCATRAZ", 440, 140, AM) + stamp("SPOILER", VM, 830, 1840, 80, -10),
         fg_delay=0, fg_enter=False, cam="punch", flash=True, shake=True, trans="cut", sfx=[("boom", 0.0, 0.55), ("sting", 0.2, 0.4)]),
    dict(at="e deixaram cabeças falsas na cama.", bg=cela(cabeca=False, buraco=1, noite=True), actors=[CAB(540, 1000, 2.0, 0.0)], fg=stamp("FALSA!", VM, 540, 480, 160, -8), fg_delay=0.4,
         cam="in", tint="blue", sfx=[("carimbo", 0.4, 0.45), ("risadinha", 0.8, 0.25)]),
    dict(at="E até hoje ninguém sabe", bg=alcatraz_ilha("night"), actors=[], fg=qm(540, 600, 280), fg_delay=0.3, cam="orbit", fx="stars",
         sfx=[("vento", 0.0, 0.35), ("duvida", 0.3, 0.4)]),
    dict(at="se estão vivos.", bg=baia_noite(), actors=[JAN(540, 1300, 1.0, 90)], fg=label("VIVOS?", 360, 160, AM), fg_delay=0.1, cam="pan_r",
         sfx=[("mar", 0.0, 0.4), ("pop", 0.1, 0.35)]),
    dict(at="É o filme de fuga do Clint Eastwood,", bg=alcatraz_ilha("day"), actors=[A("frank_c", "pensativo", 300, s=1.35, pose="think")],
         fg=label("CLINT", 340, 140, BR) + label("EASTWOOD", 480, 130, AM), fg_delay=0.2, cam="dolly", sfx=[("whoosh", 0.0, 0.4), ("ding", 0.3, 0.35)]),
    dict(at="que morreu semana passada,", bg=alcatraz_ilha("night"), actors=[A("frank_c", "sad", 540, 1500, 1.4, pose="tired")], fg=label("ADEUS,", 330, 130, BR) + label("CLINT", 470, 150, AM), fg_delay=0.2,
         cam="pan_l", tint="night", fx="stars", auto_sfx=False, sfx=[("harpa", 0.0, 0.3), ("sino", 0.5, 0.25)]),
    dict(at="aos noventa e seis anos.", bg=contador_card("96", "ANOS", cor=AM, sub="CLINT EASTWOOD, 1930–2026"), actors=[FLOR(830, 1560, 0.7, 0.3), FLOR(250, 1560, 0.7, 0.8)], fg="", cam="in", auto_sfx=False,
         sfx=[("tick", 0.0, 0.3), ("sparkle", 0.3, 0.3), ("sparkle", 0.8, 0.3)]),
    dict(at="Ele é Frank Morris,", bg=corredor_celas(), actors=[A("frank_c", "convencido", 540, s=1.6, pose="cross")],
         fg=label("FRANK", 330, 190, LJ) + label("versão animada do Filme em Minutos", 1840, 36, BR), fg_delay=0.0, cam="up", sfx=[("pop", 0.0, 0.4)]),
    dict(at="um preso tão esperto", bg=corredor_celas(), actors=[A("frank_c", "orgulhoso", 540, 2050, 2.6, no_gesture=True)], fg=stamp("GÊNIO", AM, 540, 480, 150, -8), fg_delay=0.3,
         cam="punch", fx="sparkle", sfx=[("sparkle", 0.1, 0.4), ("carimbo", 0.3, 0.4)]),
    dict(at="que mandam pra Alcatraz,", bg=alcatraz_ilha("day"), actors=[], fg=label("ALCATRAZ", 330, 150, AM), fg_delay=0.1, cam="zoom_out_fast", trans="whip_v",
         sfx=[("whoosh", 0.0, 0.45), ("sino", 0.3, 0.35)]),
    dict(at="uma ilha cercada de água gelada,", bg=baia_noite(nevoa=True), actors=[A("frank_c", "apavorado", 540, 1500, 1.4, anim="panico")], fg=label("ÁGUA", 620, 140, AZ) + label("GELADA", 760, 140, BR), fg_delay=0.2,
         cam="pan_l", tint="blue", fx="snow", sfx=[("mar", 0.0, 0.4), ("vento", 0.3, 0.35)]),
    dict(at="O diretor avisa:", bg=sala_diretor(), actors=[A("diretor_c", "desconfiado", 540, s=1.6, pose="hips")], fg=label("DIRETOR", 330, 160, VM), fg_delay=0.0,
         cam="in", sfx=[("pop", 0.0, 0.4), ("pizz", 0.3, 0.3)]),
    dict(at="daqui ninguém sai.", bg=sala_diretor(), actors=[A("diretor_c", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=say(540, 520, "DAQUI NINGUÉM SAI!", 560, 150, 52), fg_delay=0.2,
         cam="punch", shake=True, sfx=[("impact", 0.2, 0.4)]),
    dict(at="O concreto em volta da grade da cela", bg=cela(cabeca=False, buraco=0), actors=[A("frank_c", "pensativo", 760, s=1.35, flip=True, pose="point_down")],
         fg=label("A GRADE", 330, 150, BR), fg_delay=0.2, cam="pan_l", sfx=[("passos", 0.0, 0.3), ("click", 0.5, 0.35)]),
    dict(at="está mole.", bg=cela(cabeca=False, buraco=0.25), actors=[A("frank_c", "encantado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("MOLE!", VD, 540, 480, 170, -8), fg_delay=0.2,
         cam="punch", sfx=[("mola", 0.0, 0.35), ("carimbo", 0.2, 0.45)]),
    dict(at="Rouba um cortador de unha,", bg=sala_diretor(), actors=[A("frank_c", "piscadinha", 300, s=1.35, pose="reach"), COR(780, 980, 1.3, 0.3)],
         fg=label("SHHH...", 330, 150, AM), fg_delay=0.5, cam="pan_r", sfx=[("click", 0.3, 0.4), ("risadinha", 0.6, 0.3)]),
    dict(at="esquenta colheres e faz pazinhas.", bg=antes_depois_card("COLHER", "PÁ", c1="#8a8e98", c2=AM), actors=[COL(760, 640, 1.2, 0.1, -10), COL(760, 1380, 1.2, 0.7, 20)], fg="",
         cam="in", fx="sparkle", sfx=[("fogo", 0.0, 0.35), ("ding", 0.7, 0.4)]),
    dict(at="E cava toda noite.", bg=cela(cabeca=False, buraco=0.6, noite=True), actors=[A("frank_c", "entediado", 680, 1500, 1.4, flip=True, pose="tired"), COL(380, 1200, 0.6, 0.3)],
         fg=label("TODA NOITE", 330, 130, AZ), fg_delay=0.1, cam="dolly", fx="dust", sfx=[("tick", 0.0, 0.3), ("tick", 0.5, 0.3), ("pencil", 0.8, 0.3)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem.", musica="06_tensao", bg=corredor_celas(noite=True), actors=[A("frank_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=label("MAS...", 330, 170, VM),
         fg_delay=0.2, cam="zoom_out_fast", flash=True, trans="glitch", sfx=[("glitch", 0.0, 0.45), ("heartbeat", 0.3, 0.4)]),
    dict(at="O brutamontes Wolf", bg=chuveiro_prisao(), actors=[A("wolf_c", "furioso", 540, s=1.7, pose="flex")], fg=label("WOLF", 330, 190, VM), fg_delay=0.0,
         cam="up", shake=True, sfx=[("rugido", 0.0, 0.4), ("passos", 0.4, 0.4)]),
    dict(at="ataca Frank no chuveiro,", bg=chuveiro_prisao(), actors=[A("wolf_c", "gritando", 300, 1500, 1.4, anim="pula"), A("frank_c", "furioso", 790, s=1.35, flip=True, pose="fist_up")],
         fg=stamp("POW!", VM, 540, 480, 170, -10), fg_delay=0.3, cam="pan_r", shake=True, flash=True, sfx=[("impact", 0.3, 0.5), ("splash", 0.1, 0.3)]),
    dict(at="e os dois vão pra solitária.", bg=cela(cabeca=False, buraco=0, noite=True), actors=[A("frank_c", "sad", 540, s=1.5, pose="tired")], fg=stamp("SOLITÁRIA", VM, 540, 480, 110, -8), fg_delay=0.3,
         cam="in", tint="night", sfx=[("sino", 0.0, 0.35), ("carimbo", 0.3, 0.45)]),
    dict(at="Frank chama dois irmãos", bg=corredor_celas(), actors=[A("john_c", "convencido", 300, s=1.4, pose="wave"), A("clarence_c", "rindo", 780, s=1.4, flip=True, pose="salute")],
         fg=label("IRMÃOS", 330, 170, AM), fg_delay=0.2, cam="pan_l", sfx=[("pop", 0.1, 0.4), ("pop", 0.5, 0.35)]),
    dict(at="e o vizinho de cela.", bg=cela(cabeca=False, buraco=0.4), actors=[A("charley_c", "envergonhado", 540, s=1.6, pose="shy")], fg=label("CHARLEY", 330, 170, AZ), fg_delay=0.0,
         cam="dolly", sfx=[("pop", 0.0, 0.4), ("ding", 0.4, 0.3)]),
    dict(at="Fazem cabeças de papel", bg=lista_card("O PLANO", ["CABEÇAS", "JANGADA", "DUTO"], ativo=0, cor=AM), actors=[CAB(800, 1320, 1.1, 0.3)], fg="", cam="in",
         sfx=[("paper", 0.0, 0.4), ("pop", 0.3, 0.35)]),
    dict(at="com cabelo da barbearia,", bg=cela(cabeca=False, buraco=0.6), actors=[A("john_c", "gargalhada", 280, s=1.35, pose="point"), CAB(740, 1000, 1.3, 0.2)],
         fg=say(380, 560, "CABELO DE VERDADE!", 480, 140, 44), fg_delay=0.4, cam="pan_r", sfx=[("click", 0.2, 0.35), ("risadinha", 0.5, 0.3)]),
    dict(at="e uma jangada de capas de chuva.", bg=lista_card("O PLANO", ["CABEÇAS", "JANGADA", "DUTO"], ativo=1, cor=AM), actors=[JAN(540, 1560, 0.8, 0)], fg="", cam="orbit",
         sfx=[("chuva", 0.0, 0.3), ("pop", 0.4, 0.35)]),
    dict(at="Na noite da fuga,", bg=cela(cabeca=True, buraco=1, noite=True), actors=[A("frank_c", "desconfiado", 760, 1500, 1.4, flip=True, pose="lean")],
         fg=label("11/06/1962", 330, 130, AM), fg_delay=0.2, cam="up", sfx=[("rufo", 0.0, 0.4), ("tick", 0.5, 0.3)]),
    dict(at="o vizinho trava de medo", bg=cela(cabeca=False, buraco=0.4, noite=True), actors=[A("charley_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("TRAVOU", VM, 540, 480, 150, -8), fg_delay=0.3,
         cam="punch", shake=True, sfx=[("susto", 0.0, 0.45), ("heartbeat", 0.3, 0.35)]),
    dict(at="e fica pra trás.", bg=cela(cabeca=False, buraco=0.4, noite=True), actors=[A("charley_c", "suplicante", 540, 1500, 1.4, pose="reach")], fg=label("FICOU", 330, 170, AZ), fg_delay=0.2,
         cam="zoom_out_fast", tint="night", auto_sfx=False, sfx=[("fracasso", 0.2, 0.35)]),
    dict(at="Os três sobem pelo duto,", bg=telhado_prisao(), actors=[A("john_c", "gritando", 260, 1450, 1.15, anim="pula"), A("frank_c", "furioso", 540, 1480, 1.2, anim="pula"), A("clarence_c", "apavorado", 820, 1450, 1.15, anim="pula")],
         fg=label("O DUTO", 330, 160, AM), fg_delay=0.2, cam="up", sfx=[("swoosh_down", 0.0, 0.4), ("click", 0.4, 0.35)]),
    dict(at="correm pelo telhado", bg=telhado_prisao(), actors=[A("frank_c", "apavorado", 700, 1500, 1.3, anim="corre", vel=(-240, 0)), A("john_c", "gritando", 980, 1500, 1.2, anim="corre", vel=(-240, 0))],
         fg=label("CORRE!", 330, 170, VM), fg_delay=0.1, cam="pan_l", fx="speed", sfx=[("passos", 0.0, 0.45), ("whoosh", 0.4, 0.4)]),
    dict(at="e somem no mar.", bg=baia_noite(), actors=[JAN(540, 1280, 1.0, -160)], fg=stamp("SUMIRAM", AZ, 540, 480, 140, -8), fg_delay=0.4,
         cam="dolly", sfx=[("splash", 0.0, 0.45), ("mar", 0.2, 0.4), ("carimbo", 0.4, 0.35)]),
    dict(at="De manhã, acham pedaços da jangada", musica="05_drama_piano", bg=pedras_flor(), actors=[A("policial2", "surprised", 300, s=1.3, pose="point_down"), JAN(760, 1380, 0.5, 0)],
         fg=label("DE MANHÃ", 400, 140, AM), fg_delay=0.2, cam="pan_r", sfx=[("passarinho", 0.0, 0.35), ("mar", 0.3, 0.3)]),
    dict(at="e uma flor numa pedra.", bg=pedras_flor(), actors=[FLOR(540, 1050, 1.6, 0.1)], fg=label("UMA FLOR", 330, 150, BR), fg_delay=0.3,
         cam="in", fx="sparkle", sfx=[("harpa", 0.1, 0.45), ("sparkle", 0.4, 0.3)]),
    dict(at="O diretor jura", bg=pedras_flor(), actors=[A("diretor_c", "furioso", 540, s=1.6, pose="point")], fg=label("DIRETOR", 330, 160, VM), fg_delay=0.0,
         cam="orbit", sfx=[("pop", 0.0, 0.35), ("timpano", 0.3, 0.35)]),
    dict(at="que eles se afogaram.", bg=pedras_flor(), actors=[A("diretor_c", "convencido", 540, 2050, 2.6, no_gesture=True)], fg=stamp("AFOGADOS", VM, 540, 480, 120, -8), fg_delay=0.3,
         cam="punch", sfx=[("carimbo", 0.3, 0.45)]),
    dict(at="Mas nenhum corpo apareceu.", bg=contador_card("0", "CORPOS", cor=VM, sub="NUNCA FORAM ACHADOS"), actors=[JAN(540, 1600, 0.55, -120), FLOR(860, 400, 0.5, 0.5)], fg=stamp("NADA", VM, 540, 1450, 110, -8), fg_delay=0.9, cam="zoom_out_fast", flash=True,
         sfx=[("sting", 0.0, 0.45), ("pop", 0.5, 0.3), ("carimbo", 0.9, 0.4)]),
    dict(at="Você acha que eles conseguiram", bg=versus_card("VIVOS", "NO FUNDO", c1=VD, c2=AZ, sub1="CONSEGUIRAM", sub2="AFUNDARAM"), actors=[A("frank_c", "piscadinha", 260, 1700, 0.7, pose="wave"), JAN(800, 1650, 0.45, 60)], fg=qm(540, 520, 200), fg_delay=0.7, cam="in",
         sfx=[("whoosh", 0.0, 0.4), ("pop", 0.6, 0.35)]),
    dict(at="ou afundaram?", bg=baia_noite(), actors=[A("frank_c", "piscadinha", 540, 1500, 1.5, pose="wave"), JAN(540, 1560, 0.9, 0)], fg=label("E VOCÊ?", 330, 160, AM), fg_delay=0.1,
         cam="pan_l", sfx=[("ding", 0.1, 0.4), ("mar", 0.2, 0.3)]),
    dict(at="Porque na vida real,", bg=alcatraz_ilha("night"), actors=[A("frank_c", "orgulhoso", 540, 2050, 2.6, no_gesture=True)], fg=stamp("REAL", VD, 540, 480, 180, -8), fg_delay=0.3,
         cam="punch", flash=True, sfx=[("carimbo", 0.3, 0.5), ("boom", 0.0, 0.3)]),
    dict(at="em mil novecentos e sessenta e dois,", bg=timeline_card([("1960", "PRESO"), ("1962", "A FUGA"), ("HOJE", "SUMIDOS")], ativo=1, cor=AM), actors=[CAB(820, 1560, 0.6, 0.3), JAN(760, 900, 0.5, -80), FLOR(820, 1200, 0.45, 1.1)], fg=stamp("1962", AM, 640, 520, 110, -8), fg_delay=0.7, cam="dolly",
         sfx=[("tick", 0.0, 0.35), ("pop", 0.3, 0.3), ("carimbo", 0.7, 0.4), ("sparkle", 1.1, 0.3)]),
]
