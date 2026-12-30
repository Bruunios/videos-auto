import math
from scene_base import *
from bg5 import stamp
from bg10 import say
from bg28 import contador_card, versus_card, antes_depois_card, lista_card, ranking_card, escritorio
from bg43 import (predio_isolado, corredor_numerado, campo_futebol, bola, gol_rede, olho_campo, ranking_painel, vestiario)

LOOK = "neon"
AM, VM, VD, AZ, RS, LJ, RX, BR, ES = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f28a2a", "#c08aff", "#f8f4ec", "#1e9a6a"


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


BOLA = lambda cx, cy, s=1.0, vx=0, vy=0: B(lambda t: bola(t * vx, t * vy, s, t=t), cx, cy, w=int(160 * s + abs(vx) * 2.4), h=int(160 * s + abs(vy) * 2.4))
OLHO = lambda cx, cy, s=1.0: B(lambda t: olho_campo(0, 0, s, t=t), cx, cy, w=int(800 * s), h=int(560 * s))
GOL = lambda cx, cy, s=1.0: B(lambda t: gol_rede(0, 100 * s, s, balanco=math.sin(t * 8) * max(0, 1 - t)), cx, cy, w=int(640 * s), h=int(240 * s))
SELO = stamp("QUAL É O ANIME?", VM, 540, 1820, 62, -4)

# fichas (versão NOSSA, iguais do início ao fim): garoto = franja castanho-escura, camisa VERDE-ESMERALDA, FAIXA BRANCA na testa (marca)
# driblador = cachos mostarda e sardas, camisa laranja | velocista = coque castanho, azul-celeste, FAIXA VERMELHA (marca)
# treinador = grisalho, ÓCULOS redondos, casaco roxo e CACHECOL AMARELO (marca) | número um = cabelo branco, camisa preta, BRINCO DOURADO (marca)
SCENES = [
    # GANCHO
    dict(at="Nesse prédio,", musica="02_acao_rock", bg=predio_isolado("night"), actors=[A("atacante_c", "apavorado", 540, 1500, 1.3, pose="scared"), BOLA(820, 1430, .9, -120, 0)],
         fg=label("300", 330, 220, AM) + label("ATACANTES", 470, 110, BR) + SELO, fg_delay=0, fg_enter=False, cam="punch", flash=True, trans="cut", sfx=[("boom", 0.0, 0.5), ("apito", 0.2, 0.35)]),
    dict(at="trezentos atacantes disputam uma vaga.", bg=contador_card("300", "→ 1 VAGA", cor=AM), actors=[A("atacante_c", "desconfiado", 820, 1700, .85, flip=True, pose="cross")],
         fg=label("versão animada do Studio Anime Flash", 1840, 34, BR), fg_delay=0.1, cam="in", sfx=[("tick", 0.0, 0.3), ("ding", 0.6, 0.35)]),
    dict(at="Quem perde,", bg=campo_futebol("night"), actors=[A("atacante_c", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg=stamp("PERDEU", VM, 540, 520, 130, -8), fg_delay=0.2,
         cam="zoom_out_fast", shake=True, sfx=[("fracasso", 0.1, 0.4)]),
    dict(at="nunca mais joga pela seleção.", bg=campo_futebol("night"), actors=[A("atacante_c", "gritando", 540, 1500, 1.5, anim="cai")], fg=label("NUNCA MAIS", 360, 120, VM), fg_delay=0.1, cam="up",
         sfx=[("trovao", 0.0, 0.4), ("queda", 0.4, 0.35)]),
    # o plano
    dict(at="O país acabou de ser eliminado da Copa do Mundo.", bg=campo_futebol("night", "FIM"), actors=[A("jorge", "suplicante", 260, s=1.2, pose="tired"), A("rafa", "furioso", 540, s=1.25), A("kenji", "envergonhado", 820, s=1.2, flip=True)],
         fg=stamp("ELIMINADO", VM, 540, 560, 110, 6), fg_delay=0.5, cam="pan_r", trans="whip_v", sfx=[("apito", 0.0, 0.4), ("fracasso", 0.6, 0.35)]),
    dict(at="A federação contrata um treinador estranho,", bg=escritorio(), actors=[A("treinador_oculos_c", "convencido", 540, 1500, 1.5, pose="hips")], fg=label("O TREINADOR", 300, 130, RX), fg_delay=0.2,
         cam="in", sfx=[("sting", 0.0, 0.35)]),
    dict(at="de óculos,", bg=escritorio(), actors=[A("treinador_oculos_c", "piscadinha", 540, 2050, 2.6, no_gesture=True)], fg="", cam="punch", fx="sparkle", sfx=[("sparkle", 0.0, 0.35)]),
    dict(at="que odeia jogo coletivo.", bg=versus_card("EU", "O TIME", c1=ES, c2=AZ), actors=[A("treinador_oculos_c", "nojo", 540, 1700, .9, pose="point")], fg=stamp("ODEIA", VM, 540, 1100, 120, -8), fg_delay=0.4,
         cam="dolly", sfx=[("carimbo", 0.4, 0.4)]),
    dict(at="O plano dele:", bg=predio_isolado("day"), actors=[A("treinador_oculos_c", "convencido", 300, s=1.3, pose="point")], fg=label("O PLANO", 380, 150, AM), fg_delay=0.1, cam="pan_l", sfx=[("rufo", 0.0, 0.35)]),
    dict(at="trancar trezentos atacantes do ensino médio num prédio", bg=corredor_numerado(1), actors=[A("atacante_c", "confuso", 300, s=1.2), A("driblador_c", "rindo", 540, s=1.15), A("velocista_c", "desconfiado", 780, s=1.2, flip=True)],
         fg=stamp("TRANCADOS", VM, 540, 560, 90, 6), fg_delay=0.6, cam="dolly", sfx=[("passos", 0.0, 0.35), ("click", 0.7, 0.4)]),
    dict(at="e criar o maior goleador egoísta do mundo.", bg=predio_isolado("night"), actors=[A("treinador_oculos_c", "gargalhada", 540, 2050, 2.6, no_gesture=True)], fg=label("EGOÍSTA", 330, 160, VM), fg_delay=0.2,
         cam="zoom_out_fast", flash=True, sfx=[("trovao", 0.0, 0.4), ("risadinha", 0.5, 0.3)]),
    # o garoto
    dict(at="Um garoto desconhecido,", musica="08_treino", bg=campo_futebol("day"), actors=[A("atacante_c", "pensativo", 540, 1500, 1.5)], fg=label("O GAROTO", 300, 160, ES), fg_delay=0.1, cam="in",
         trans="zoom", sfx=[("ding", 0.0, 0.35)]),
    dict(at="que perdeu o campeonato da escola,", bg=antes_depois_card("ANTES", "DEPOIS", c1=AZ, c2=VM), actors=[A("atacante_c", "envergonhado", 760, 1650, .9, pose="tired")], fg="", cam="punch",
         sfx=[("fracasso", 0.3, 0.35)]),
    dict(at="é convidado.", bg=predio_isolado("day"), actors=[A("atacante_c", "encantado", 540, 1500, 1.3, anim="pula"), pr(f'<rect x="-160" y="-110" width="320" height="220" rx="14" fill="#fff8ea" stroke="#2b2833" stroke-width="7"/><path d="M-160,-110 L0,20 L160,-110" fill="none" stroke="#2b2833" stroke-width="7"/>', 820, 900, 360, 260, 0.2)],
         fg=stamp("CONVITE", AM, 540, 520, 120, -6), fg_delay=0.3, cam="up", sfx=[("paper", 0.0, 0.35), ("carimbo", 0.4, 0.3)]),
    dict(at="Ele cai no time", bg=vestiario(), actors=[A("atacante_c", "confuso", 200, 1500, 1.3, anim="corre", vel=(300, 0))], fg=label("O TIME", 390, 150, ES), fg_delay=0.1, cam="pan_r", sfx=[("passos", 0.0, 0.35)]),
    dict(at="do pior ranking,", bg=ranking_painel(300, "RANKING"), actors=[A("atacante_c", "apavorado", 820, 1700, .8, flip=True)], fg=stamp("PIOR", VM, 540, 1250, 120, -8), fg_delay=0.4, cam="dolly",
         sfx=[("tick", 0.0, 0.3), ("buzina", 0.4, 0.3)]),
    dict(at="o último.", bg=contador_card("Z", "O ÚLTIMO", cor=VM), actors=[A("atacante_c", "tonto", 820, 1700, .8, flip=True, pose="tired")], fg=stamp("ÚLTIMO", VM, 540, 1300, 120, 8), fg_delay=0.2, cam="punch",
         shake=True, sfx=[("fracasso", 0.0, 0.4)]),
    dict(at="Lá conhece um driblador", bg=vestiario(), actors=[A("driblador_c", "rindo", 540, 1500, 1.5, anim="danca"), BOLA(820, 1430, .8)], fg=label("O DRIBLADOR", 360, 100, LJ), fg_delay=0.1, cam="pan_r",
         sfx=[("boing", 0.0, 0.3), ("pop", 0.4, 0.3)]),
    dict(at="que diz ter um monstro na cabeça.", bg=vestiario(), actors=[A("driblador_c", "convencido", 540, 2050, 2.6, no_gesture=True, expr2="gargalhada")], fg=say(540, 520, "MEU MONSTRO!", 560, 130, 56) + qm(900, 760, 200),
         fg_delay=0.3, cam="in", sfx=[("rugido", 0.3, 0.35)]),
    dict(at="E um velocista que machucou o joelho", bg=campo_futebol("day"), actors=[A("velocista_c", "suplicante", 540, 1500, 1.5, pose="tired")], fg=label("O VELOCISTA", 300, 120, AZ) + stamp("JOELHO", VM, 540, 1250, 90, 6),
         fg_delay=0.2, cam="dolly", sfx=[("queda", 0.0, 0.35), ("carimbo", 0.6, 0.3)]),
    dict(at="e corre com medo.", bg=campo_futebol("day"), actors=[A("velocista_c", "apavorado", 300, 1500, 1.2, anim="corre", vel=(300, 0))], fg=label("COM MEDO", 380, 140, AZ), fg_delay=0.1, cam="pan_r", fx="speed",
         sfx=[("whoosh", 0.0, 0.4), ("heartbeat", 0.4, 0.3)]),
    # 1ª fase
    dict(at="A primeira fase é um campeonato de todos contra todos.", bg=lista_card("1ª FASE", ["TODOS X TODOS", "5 GRUPOS", "SÓ 2 PASSAM"], 0, AM), actors=[A("atacante_c", "pensativo", 860, 1700, .8, pose="count")], fg="", cam="in",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.6, 0.3), ("tick", 1.2, 0.3)]),
    dict(at="Só os dois melhores de cada grupo seguem.", bg=campo_futebol("day"), actors=[A("atacante_c", "furioso", 330, 1500, 1.3, anim="corre", vel=(160, 0)), A("numero_um_c", "convencido", 800, s=1.3, flip=True), BOLA(560, 1400, .8, 260, -80)],
         fg=contador_card("2", "", cor=AM) if False else label("SÓ 2", 420, 180, AM), fg_delay=0.2, cam="orbit", sfx=[("apito", 0.0, 0.35), ("impact", 0.5, 0.4)]),
    dict(at="O garoto descobre a arma dele:", bg=campo_futebol("night"), actors=[A("atacante_c", "pensativo", 540, 2050, 2.6, no_gesture=True, expr2="encantado")], fg=label("A ARMA", 300, 170, ES), fg_delay=0.2,
         cam="punch", flash=True, sfx=[("riser", 0.0, 0.4)]),
    dict(at="enxergar o campo inteiro", bg=campo_futebol("day"), actors=[OLHO(540, 1050, 1.1)], fg=label("VÊ TUDO", 300, 170, AZ), fg_delay=0.1, cam="zoom_out_fast", fx="sparkle", sfx=[("magia", 0.0, 0.4)]),
    dict(at="e achar o espaço do gol antes de todo mundo.", bg=campo_futebol("day"), actors=[A("atacante_c", "orgulhoso", 300, 1500, 1.2, anim="corre", vel=(120, 0)), BOLA(500, 1300, .8, 500, -300), GOL(760, 1050, .9)],
         fg=stamp("GOL!", AM, 540, 520, 160, -8), fg_delay=0.8, cam="pan_r", shake=True, sfx=[("impact", 0.3, 0.45), ("aplauso", 0.8, 0.35)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem.", musica="10_sombrio", bg=corredor_numerado(1), actors=[A("numero_um_c", "convencido", 540, 1500, 1.6, pose="cross")], fg=label("O PIOR...", 300, 160, VM), fg_delay=0.2,
         cam="zoom_out_fast", flash=True, trans="glitch", sfx=[("trovao", 0.0, 0.45), ("sting", 0.3, 0.35)]),
    dict(at="O número um do prédio", bg=ranking_painel(1, "Nº 1") if False else contador_card("Nº1", "DO PRÉDIO", cor=AM), actors=[A("numero_um_c", "convencido", 820, 1700, .85, flip=True, pose="hips")], fg="",
         cam="in", sfx=[("fanfarra", 0.0, 0.3)]),
    dict(at="é o irmão mais novo", bg=corredor_numerado(1), actors=[A("numero_um_c", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=label("O IRMÃO", 300, 160, BR), fg_delay=0.1, cam="punch", shake=True,
         sfx=[("impact", 0.0, 0.4)]),
    dict(at="do maior prodígio do país.", bg=campo_futebol("night"), actors=[A("numero_um_c", "desconfiado", 300, s=1.2), B(lambda t: f'<g opacity=".85"><circle cx="0" cy="-60" r="80" fill="#2b2833"/><path d="M-130,200 C-130,40 130,40 130,200 Z" fill="#2b2833"/><text x="0" y="-180" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="110" fill="#f2c94c">★</text></g>', 780, 1150, w=320, h=500)],
         fg=label("O PRODÍGIO", 300, 140, AM), fg_delay=0.2, cam="dolly", fx="stars", sfx=[("coro", 0.0, 0.35)]),
    # o jogo
    dict(at="E os sobreviventes viram um time", bg=vestiario(), actors=[A("driblador_c", "rindo", 220, s=1.1), A("atacante_c", "orgulhoso", 430, s=1.2, pose="fist_up"), A("velocista_c", "convencido", 650, s=1.1), A("numero_um_c", "entediado", 870, s=1.15, flip=True)],
         fg=label("UM TIME", 380, 150, ES), fg_delay=0.1, cam="pan_l", sfx=[("fanfarra", 0.0, 0.35)]),
    dict(at="pra enfrentar a seleção sub-vinte.", bg=versus_card("O PRÉDIO", "SUB-20", c1=ES, c2=AZ), actors=[A("atacante_c", "furioso", 270, 1700, .85), A("rocky", "convencido", 810, 1700, .85, flip=True)], fg="", cam="punch",
         flash=True, sfx=[("boom", 0.0, 0.45), ("rufo", 0.4, 0.3)]),
    dict(at="Jogo apertado,", musica="06_batalha", bg=campo_futebol("night", "? x ?"), actors=[A("atacante_c", "furioso", 330, 1500, 1.3, anim="corre", vel=(150, 0)), A("rocky", "gritando", 780, 1500, 1.3, anim="corre", vel=(-150, 0), flip=True), BOLA(540, 1420, .7)],
         fg="", cam="orbit", shake=True, sfx=[("apito", 0.0, 0.35), ("impact", 0.6, 0.35)]),
    dict(at="gol dos dois lados.", bg=campo_futebol("night", "? x ?"), actors=[GOL(300, 1100, .8), GOL(780, 1100, .8), BOLA(300, 1060, .6), BOLA(780, 1060, .6)], fg=stamp("GOL!", AM, 300, 1250, 110, -8) + stamp("GOL!", AZ, 780, 1250, 110, 8),
         fg_delay=0.3, cam="pan_r", sfx=[("aplauso", 0.0, 0.35), ("aplauso", 0.6, 0.35)]),
    dict(at="No fim,", bg=contador_card("90'", "ÚLTIMO LANCE", cor=VM), actors=[A("atacante_c", "pensativo", 820, 1700, .85, flip=True)], fg="", cam="in", sfx=[("heartbeat", 0.0, 0.45), ("rufo", 0.3, 0.35)]),
    dict(at="o garoto desconhecido", bg=campo_futebol("night"), actors=[A("atacante_c", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=label("O GAROTO", 380, 150, ES), fg_delay=0.1, cam="punch", fx="speed",
         sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="faz o gol da vitória.", musica="01_emocional_piano", bg=campo_futebol("night", "VENCEU"), actors=[A("atacante_c", "orgulhoso", 540, 1500, 1.5, anim="pula", pose="victory"), GOL(540, 1000, 1.0), BOLA(540, 960, .7)],
         fg=stamp("VITÓRIA!", AM, 540, 520, 130, -6), fg_delay=0.2, cam="up", flash=True, fx="confetti", sfx=[("fanfarra", 0.0, 0.45), ("aplauso", 0.3, 0.4)]),
    # FINAL
    dict(at="E aí,", bg=contador_card("?", "", cor=VM), actors=[BOLA(820, 1500, .9)], fg="", cam="punch", flash=True, trans="flash", sfx=[("rufo", 0.0, 0.4)]),
    dict(at="descobriu qual é o anime?", bg=predio_isolado("night"), actors=[A("atacante_c", "piscadinha", 540, 2050, 2.6, no_gesture=True)], fg=label("QUAL É", 300, 170, AM) + label("O ANIME?", 470, 170, VM), fg_delay=0.1,
         cam="orbit", fx="sparkle", sfx=[("duvida", 0.0, 0.35), ("ding", 0.5, 0.35)]),
]
