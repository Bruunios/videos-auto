import math
from scene_base import *
from bg5 import stamp
from bg10 import say
from bg28 import contador_card, versus_card, mito_verdade_card, antes_depois_card
from bg33 import city, floresta
from bg40 import (estatua, frasco, rachadura, terra_clarao, cidade_floresta, campo_estatuas, vila_ciencia, lab_cabana, orbita_iss)

LOOK = "pastel"
AM, VM, VD, AZ, RS, LJ, RX, BR, VA = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f28a2a", "#c08aff", "#f8f4ec", "#7affe0"


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


EST = lambda cx, cy, s=1.0, t=0.1, r=0.0, pose="stand": pr(estatua(0, 40, s, r, pose), cx, cy, int(460 * s), int(860 * s), t, anim="still")
FRA = lambda cx, cy, s=1.0, t=0.2: pr(frasco(0, 0, s), cx, cy, int(360 * s), int(400 * s), t)
RAC = lambda cx, cy, s=1.0, t=0.2: pr(rachadura(0, 0, s), cx, cy, int(320 * s), int(440 * s), t, anim="still")

# fichas (versão NOSSA; nada do cabelo/roupa oficiais), iguais do início ao fim:
# Senku = cabelo AZUL-ESCURO de franja, óculos, JALECO BRANCO (marca: o frasco verde-água)
# Taiju = grandão, cabelo preto raspado, regata verde-musgo, FAIXA VERMELHA na testa
# Tsukasa = grandão, cabelo PRATEADO ondulado, colete vinho, cachecol dourado (marca: o punho fechado)
# Byakuya = astronauta de barba grisalha, macacão branco com capacete | estátuas = pedra cinza com rachadura verde-água
SCENES = [
    # GANCHO — o momento da virada: as pessoas viram pedra no meio da rua
    dict(at="Num segundo,", musica="04_misterio_taiko", bg=city("day"), actors=[EST(230, 1150, 0.9, 0.0, 0, "braco"), EST(830, 1150, 0.9, 0.0), A("senku_c", "apavorado", 540, 1500, 1.4, anim="panico")],
         fg=label("DR. STONE", 300, 140, VA) + label("A REVIRAVOLTA", 410, 76, BR) + stamp("SPOILER", VM, 830, 1840, 80, -10),
         fg_delay=0, fg_enter=False, cam="punch", flash=True, shake=True, fx="revival", trans="cut", sfx=[("boom", 0.0, 0.55), ("magia", 0.1, 0.4)]),
    dict(at="a humanidade inteira virou pedra.", bg=campo_estatuas(), actors=[], fg=stamp("PEDRA!", "#8a8e98", 540, 480, 170, -8), fg_delay=0.3,
         cam="zoom_out_fast", shake=True, sfx=[("carimbo", 0.3, 0.5), ("vento", 0.0, 0.3)]),
    dict(at="E ficou assim", bg=cidade_floresta(), actors=[EST(300, 1150, 0.8, 0.0, 0, "braco"), EST(780, 1150, 0.8, 0.3), B(lambda t: butterfly(-120 + t * 200, -30 * math.sin(t * 4), 1.0, t=t), 540, 900, w=600, h=400)],
         fg=label("ASSIM...", 330, 160, BR), fg_delay=0.2, cam="pan_r", fx="leaves", sfx=[("vento", 0.0, 0.3), ("passarinho", 0.3, 0.3)]),
    dict(at="por três mil e setecentos anos.", bg=contador_card("3.700", "ANOS", cor=VA, sub="TUDO COBERTO DE MATO"), actors=[EST(820, 1560, 0.45, 0.3), EST(260, 1560, 0.45, 0.9, 0, "braco")], fg=stamp("PEDRA", "#8a8e98", 540, 470, 120, -8), fg_delay=1.3, cam="in",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.5, 0.3), ("ding", 0.9, 0.35), ("carimbo", 1.3, 0.4)]),
    dict(at="Senku, um garoto de dezesseis anos,", bg=city("day"), actors=[A("senku_c", "convencido", 540, s=1.6, pose="cross")],
         fg=label("SENKU", 330, 190, AZ) + label("versão animada do Studio Anime Flash", 1840, 34, BR), fg_delay=0.0, cam="up", sfx=[("pop", 0.0, 0.4), ("sparkle", 0.3, 0.3)]),
    dict(at="passou tudo isso preso na pedra,", bg=floresta("day"), actors=[EST(540, 1050, 1.3, 0.0)], fg=label("PRESO", 330, 180, BR), fg_delay=0.2,
         cam="dolly", fx="leaves", sfx=[("passarinho", 0.0, 0.3), ("vento", 0.3, 0.3)]),
    dict(at="contando os segundos pra não apagar.", bg=floresta("night"), actors=[A("senku_pedra_c", "pensativo", 540, 2050, 2.6, no_gesture=True)],
         fg=label("1, 2, 3...", 400, 140, VA), fg_delay=0.2, cam="punch", fx="fireflies", sfx=[("tick", 0.0, 0.35), ("tick", 0.5, 0.35), ("tick", 1.0, 0.35)]),
    dict(at="Até que a pedra racha.", bg=floresta("day"), actors=[EST(540, 1050, 1.3, 0.0, 1.0), RAC(540, 900, 1.2, 0.3)], fg=stamp("CRACK!", VA, 540, 480, 160, -8), fg_delay=0.2,
         cam="in", flash=True, shake=True, sfx=[("impact", 0.1, 0.5), ("queda", 0.4, 0.35)]),
    dict(at="Ele acorda numa Terra só de floresta,", bg=cidade_floresta(), actors=[A("senku_c", "surprised", 540, 1500, 1.5, pose="arms_wide")], fg=label("ANO 5738", 330, 150, AM), fg_delay=0.2,
         cam="zoom_out_fast", fx="leaves", sfx=[("passarinho", 0.0, 0.4), ("harpa", 0.3, 0.35)]),
    dict(at="sem ninguém.", bg=cidade_floresta(), actors=[A("senku_c", "entediado", 540, 1500, 1.2, pose="shrug"), B(lambda t: butterfly(-150 + t * 160, -40 * math.sin(t * 3), 1.0, t=t), 760, 1000, w=600, h=400)],
         fg=label("NINGUÉM", 430, 160, BR), fg_delay=0.1, cam="pan_l", sfx=[("vento", 0.0, 0.35)]),
    dict(at="O Senku é um gênio da ciência.", bg=lab_cabana(), actors=[A("senku_c", "orgulhoso", 540, s=1.6, pose="point_up")], fg=stamp("GÊNIO", AM, 540, 480, 160, -8), fg_delay=0.3,
         cam="orbit", fx="sparkle", sfx=[("sparkle", 0.0, 0.35), ("carimbo", 0.3, 0.45)]),
    dict(at="Com ácido nítrico,", bg=lab_cabana(), actors=[FRA(540, 950, 1.6, 0.0)], fg=label("ÁCIDO", 330, 160, VA) + label("NÍTRICO", 470, 140, BR), fg_delay=0.1,
         cam="in", sfx=[("bolhas", 0.0, 0.45), ("pop", 0.2, 0.35)]),
    dict(at="ele cria um líquido que acorda as pessoas.", bg=antes_depois_card("PEDRA", "ACORDADO", c1="#8a8e98", c2=VA), actors=[EST(780, 760, 0.55, 0.1, 1.0), A("senku_c", "encantado", 780, 1640, 0.85, flip=True, pose="victory")], fg="",
         cam="dolly", fx="sparkle", sfx=[("magia", 0.2, 0.45), ("ding", 0.8, 0.4)]),
    dict(at="O primeiro é o melhor amigo,", bg=campo_estatuas(), actors=[EST(320, 1150, 0.9, 1.0), A("senku_c", "happy", 800, s=1.3, flip=True, pose="point")], fg=label("1º", 330, 200, AM), fg_delay=0.1,
         cam="pan_r", sfx=[("impact", 0.0, 0.35), ("pop", 0.3, 0.35)]),
    dict(at="o fortão Taiju.", bg=campo_estatuas(), actors=[A("taiju_c", "gargalhada", 540, 1500, 1.6, anim="pula")], fg=label("TAIJU", 330, 190, VM), fg_delay=0.0,
         cam="up", fx="confetti", sfx=[("pop", 0.0, 0.4), ("aplauso", 0.2, 0.3)]),
    dict(at="Depois acorda Tsukasa,", musica="06_batalha", bg=floresta("day"), actors=[A("tsukasa_c", "desconfiado", 540, s=1.7, pose="hips")], fg=label("TSUKASA", 330, 170, AM), fg_delay=0.0,
         cam="dolly", tint="red", sfx=[("timpano", 0.0, 0.45), ("rugido", 0.3, 0.3)]),
    dict(at="o cara mais forte do mundo.", bg=floresta("day"), actors=[A("tsukasa_c", "convencido", 540, 2050, 2.6, no_gesture=True)], fg=stamp("O MAIS FORTE", VM, 540, 480, 100, -8), fg_delay=0.3,
         cam="punch", shake=True, sfx=[("impact", 0.3, 0.45)]),
    dict(at="Só que o Tsukasa não quer o mundo antigo de volta.", bg=city("night"), actors=[A("tsukasa_c", "furioso", 540, s=1.6, pose="cross")], fg=say(540, 560, "MUNDO VELHO? NUNCA!", 540, 150, 50), fg_delay=0.3,
         cam="pan_l", tint="red", sfx=[("sting", 0.2, 0.4), ("trovao", 0.6, 0.3)]),
    dict(at="Ele quebra as estátuas dos adultos", bg=campo_estatuas(), actors=[A("tsukasa_c", "gritando", 540, 1500, 1.5, anim="pula")], fg=stamp("CRACK!", VM, 540, 480, 160, -8), fg_delay=0.3,
         cam="orbit", shake=True, flash=True, fx="dust", sfx=[("impact", 0.3, 0.5), ("queda", 0.5, 0.35)]),
    dict(at="e tenta acabar com o Senku.", bg=floresta("night"), actors=[A("tsukasa_c", "furioso", 300, s=1.35, pose="reach"), A("senku_c", "apavorado", 790, 1500, 1.3, anim="panico", flip=True)],
         fg=label("FOGE!", 330, 170, VM), fg_delay=0.2, cam="pan_r", tint="red", sfx=[("susto", 0.1, 0.45), ("heartbeat", 0.4, 0.4)]),
    # RE-GANCHO
    dict(at="E aí tudo vira de cabeça pra baixo.", bg=floresta("night"), actors=[A("senku_c", "tonto", 540, 1500, 1.5, anim="gira")], fg=label("VIROU", 330, 170, AM) + label("TUDO!", 470, 150, BR),
         fg_delay=0.2, cam="zoom_out_fast", flash=True, trans="glitch", sfx=[("glitch", 0.0, 0.45), ("tontura", 0.3, 0.4)]),
    dict(at="Fugindo,", bg=cidade_floresta(), actors=[A("senku_c", "apavorado", 700, 1500, 1.4, anim="corre", vel=(-320, 0))], fg="", cam="pan_l", fx="speed",
         sfx=[("passos", 0.0, 0.5), ("whoosh", 0.3, 0.35)]),
    dict(at="Senku acha uma vila de gente viva,", bg=vila_ciencia(), actors=[A("seu_tonho", "happy", 250, s=1.25, pose="wave"), A("senku_c", "surprised", 540, s=1.3, pose="scared"), A("malu", "rindo", 830, s=1.25, flip=True, pose="wave")],
         fg=label("UMA VILA!", 430, 140, VD), fg_delay=0.2, cam="dolly", sfx=[("galo", 0.0, 0.35), ("pop", 0.3, 0.35)]),
    dict(at="que nunca virou pedra.", bg=mito_verdade_card("Todo mundo virou pedra", False), actors=[A("senku_c", "confuso", 830, 1640, 0.9, flip=True, pose="think")], fg="", cam="in",
         sfx=[("rufo", 0.0, 0.3), ("carimbo", 0.7, 0.45)]),
    dict(at="O pai dele, Byakuya,", musica="01_emocional_piano", bg=orbita_iss(), actors=[A("byakuya_c", "orgulhoso", 540, 1600, 1.5, anim="flutua")], fg=label("BYAKUYA", 330, 160, AZ) + label("O PAI", 470, 120, BR), fg_delay=0.1,
         cam="up", fx="stars", sfx=[("harpa", 0.0, 0.4)]),
    dict(at="estava na estação espacial", bg=orbita_iss(), actors=[A("byakuya_c", "encantado", 760, 1700, 1.1, anim="flutua", vel=(-60, 0))], fg=label("NO ESPAÇO", 330, 140, BR), fg_delay=0.2,
         cam="orbit", fx="stars", sfx=[("sininhos", 0.0, 0.35), ("riser", 0.4, 0.3)]),
    dict(at="na hora do clarão.", bg=terra_clarao(0.8), actors=[], fg=label("O CLARÃO", 330, 150, VA), fg_delay=0.1, cam="zoom_out_fast", flash=True, shake=True,
         sfx=[("boom", 0.0, 0.5), ("magia", 0.2, 0.35)]),
    dict(at="Ele voltou com mais cinco astronautas", bg=contador_card("6", "ASTRONAUTAS", cor=AZ, sub="OS ÚNICOS SEM VIRAR PEDRA"), actors=[A("byakuya_c", "orgulhoso", 900, 1760, 0.6, flip=True, pose="salute")], fg="",
         cam="in", sfx=[("tick", 0.0, 0.3), ("fanfarra", 0.6, 0.3)]),
    dict(at="e fundou essa vila.", bg=vila_ciencia(), actors=[A("byakuya_c", "happy", 540, 1500, 1.5, pose="arms_wide")], fg=label("A VILA", 330, 170, AM), fg_delay=0.1,
         cam="pan_r", fx="leaves", sfx=[("passarinho", 0.0, 0.35), ("pop", 0.2, 0.35)]),
    dict(at="O povo inteiro descende deles.", bg=vila_ciencia(), actors=[A("seu_tonho", "aliviado", 220, s=1.15, pose="wave"), A("malu", "apaixonado", 430, s=1.15, pose="both_up"), A("tiago_kid", "rindo", 650, 1500, 1.15, anim="pula"), A("vovo_lu", "encantado", 870, s=1.15, flip=True, pose="arms_wide")],
         fg=label("FAMÍLIA", 330, 170, RS), fg_delay=0.2, cam="zoom_out_fast", fx="hearts", sfx=[("aplauso", 0.2, 0.35)]),
    dict(at="Senku transforma a vila no Reino da Ciência", musica="02_acao_rock", bg=vila_ciencia("night"), actors=[A("senku_c", "orgulhoso", 540, 1500, 1.5, pose="victory"), FRA(860, 1050, 0.8, 0.4)],
         fg=label("REINO DA", 330, 140, BR) + label("CIÊNCIA", 470, 160, VA), fg_delay=0.1, cam="up", fx="sparkle", sfx=[("fanfarra", 0.0, 0.4), ("bolhas", 0.5, 0.3)]),
    dict(at="e vence o Tsukasa.", bg=floresta("day"), actors=[A("senku_c", "gargalhada", 300, s=1.35, pose="fist_up"), A("tsukasa_c", "tonto", 790, 1500, 1.35, anim="cai", flip=True)],
         fg=stamp("VENCEU!", VD, 540, 480, 150, -8), fg_delay=0.3, cam="pan_l", shake=True, sfx=[("impact", 0.2, 0.45), ("carimbo", 0.3, 0.4)]),
    dict(at="Mas quem petrificou o mundo continua por aí.", bg=terra_clarao(0.3), actors=[], fg=qm(540, 620, 300, VA) + label("QUEM?", 860, 130, BR), fg_delay=0.3,
         cam="dolly", tint="night", sfx=[("sting", 0.2, 0.4), ("heartbeat", 0.6, 0.35)]),
    dict(at="Você ficaria com o Senku", bg=versus_card("SENKU", "TSUKASA", c1=AZ, c2=VM, sub1="A CIÊNCIA", sub2="A FORÇA"), actors=[], fg="", cam="in",
         sfx=[("whoosh", 0.0, 0.4), ("pop", 0.6, 0.35)]),
    dict(at="ou com o Tsukasa?", bg=floresta("day"), actors=[A("senku_c", "piscadinha", 300, s=1.3, pose="point_up"), A("tsukasa_c", "desconfiado", 790, s=1.35, flip=True, pose="cross")],
         fg=label("E VOCÊ?", 330, 160, AM), fg_delay=0.1, cam="pan_r", sfx=[("ding", 0.1, 0.4)]),
    dict(at="Cuidado com o clarão,", bg=city("day"), actors=[A("taiju_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=label("CUIDADO!", 330, 150, VM), fg_delay=0.1,
         cam="punch", flash=True, fx="revival", sfx=[("riser", 0.0, 0.4), ("sting", 0.3, 0.35)]),
    dict(at="porque", bg=terra_clarao(1.0), actors=[], fg="", cam="zoom_out_fast", flash=True, sfx=[("magia", 0.0, 0.45)]),
]
