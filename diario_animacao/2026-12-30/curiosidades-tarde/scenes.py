import math
from scene_base import *
from bg5 import stamp
from bg10 import say
from bg28 import contador_card, versus_card, antes_depois_card, lista_card, mito_verdade_card
from bg43 import (loterica, palco_sorteio, sala_bilhao, globo_sorteio, bolinha, volante, nota, chuva_notas, ampulheta)
from bg42 import praia_reveillon, fogos

LOOK = "quente"
AM, VM, VD, AZ, RS, LJ, RX, BR = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f28a2a", "#c08aff", "#f8f4ec"


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


GLOBO = lambda cx, cy, s=1.0: B(lambda t: globo_sorteio(0, -40 * s, s, t=t), cx, cy, w=int(620 * s), h=int(1000 * s))
CHUVA = lambda: B(lambda t: chuva_notas(0, 0, 1, t=t), 540, 960, w=1080, h=1920)
FOGOS = lambda cx, cy, c=AM, sd=1: B(lambda t: fogos(0, 0, 1.0, t=t, c=c, seed=sd), cx, cy, w=700, h=700)
AMP = lambda cx, cy, s=1.0: B(lambda t: ampulheta(0, 0, s, t=t, dur=2.0), cx, cy, w=int(380 * s), h=int(540 * s))
BOL = lambda n, c, cx, cy, s=1.0, t_in=0.2: pr(bolinha(0, 0, s, n, c), cx, cy, int(140 * s), int(140 * s), t_in)
SELO = stamp("E SE?", VM, 540, 1820, 70, -4)

# ficha (nossa): o apostador = black power, barba, camisa AMARELA e BONÉ VERDE (marca), o mesmo do início ao fim
SCENES = [
    # GANCHO
    dict(at="Um bilhão de reais,", musica="10_sambinha", bg=sala_bilhao(), actors=[CHUVA(), A("apostador_c", "gargalhada", 540, 1500, 1.4, anim="pula", pose="arms_wide")],
         fg=label("1 BILHÃO", 390, 170, AM) + SELO, fg_delay=0, fg_enter=False, cam="punch", flash=True, trans="cut", sfx=[("moeda", 0.0, 0.5), ("fanfarra", 0.2, 0.35)]),
    dict(at="numa manhã de ano novo.", bg=praia_reveillon(), actors=[FOGOS(300, 600, AM, 1), FOGOS(800, 500, RS, 2), A("apostador_c", "encantado", 540, 1500, 1.3)], fg=label("ANO NOVO", 390, 160, BR), fg_delay=0.1,
         cam="pan_r", fx="confetti", sfx=[("boom", 0.0, 0.35), ("aplauso", 0.4, 0.3)]),
    dict(at="E se fosse seu?", bg=loterica(), actors=[A("apostador_c", "convencido", 540, 2050, 2.6, no_gesture=True, expr2="piscadinha")], fg=label("E SE...?", 390, 170, AM), fg_delay=0.1, cam="zoom_out_fast",
         sfx=[("duvida", 0.0, 0.35)]),
    dict(at="É o prêmio estimado da Mega da Virada deste ano,", bg=palco_sorteio(), actors=[GLOBO(540, 1150, 1.0)], fg=label("PRÊMIO", 390, 130, BR), fg_delay=0.2, cam="in",
         sfx=[("rufo", 0.0, 0.35), ("sininhos", 0.8, 0.3)]),
    dict(at="o maior da história.", bg=contador_card("1 BI", "O MAIOR JÁ OFERECIDO", cor=AM), actors=[A("apostador_c", "apaixonado", 820, 1700, .85, flip=True)], fg=stamp("RECORDE", VM, 540, 1300, 120, -8),
         fg_delay=0.4, cam="punch", sfx=[("fanfarra", 0.0, 0.35), ("carimbo", 0.4, 0.35)]),
    dict(at="E o sorteio nem é na virada:", bg=praia_reveillon(), actors=[FOGOS(540, 560, LJ, 3), A("dona_cida", "confuso", 330, s=1.2), A("apostador_c", "desconfiado", 760, s=1.2, flip=True)],
         fg=stamp("NÃO É NA VIRADA", VM, 540, 1250, 80, 6), fg_delay=0.5, cam="dolly", sfx=[("boom", 0.0, 0.3), ("duvida", 0.6, 0.3)]),
    dict(at="ficou pro dia primeiro de janeiro,", bg=contador_card("1º", "DE JANEIRO", cor=AZ), actors=[A("apostador_c", "pensativo", 820, 1700, .85, flip=True, pose="count")], fg="", cam="in",
         sfx=[("paper", 0.0, 0.35)]),
    dict(at="às onze da manhã.", bg=palco_sorteio(), actors=[GLOBO(540, 1150, 1.0)], fg=label("11H", 390, 200, AM), fg_delay=0.1, cam="orbit", sfx=[("despertador", 0.0, 0.3), ("tick", 0.5, 0.3)]),
    # a chance
    dict(at="A aposta simples custa seis reais.", musica="01_curioso_marimba", bg=loterica(), actors=[A("apostador_c", "orgulhoso", 330, s=1.3, pose="point"), pr(nota(0, 0, 1.0, -8), 800, 1000, 300, 170, 0.3)],
         fg=label("R$ 6", 390, 200, VD), fg_delay=0.1, cam="pan_l", trans="whip_v", sfx=[("moeda", 0.3, 0.4)]),
    dict(at="A chance de acertar os seis números?", bg=loterica(), actors=[pr(volante(0, 0, 1.0), 540, 1000, 560, 760, 0.1)], fg=qm(900, 600, 220), fg_delay=0.3, cam="in", sfx=[("pencil", 0.0, 0.35), ("pencil", 0.5, 0.35)]),
    dict(at="Uma em cinquenta milhões.", bg=contador_card("1 EM", "50 MILHÕES", cor=VM), actors=[A("apostador_c", "apavorado", 820, 1700, .85, flip=True, pose="scared")], fg="", cam="punch", shake=True,
         sfx=[("trovao", 0.0, 0.4)]),
    dict(at="Se cada brasileiro fizesse uma aposta,", bg=city(), actors=[A("pri", "rindo", 180, s=1.0), A("seu_ze", "convencido", 400, s=1.0), A("apostador_c", "encantado", 620, s=1.05), A("caio", "orgulhoso", 860, s=1.0, flip=True)],
         fg=label("TODO MUNDO", 390, 120, AM), fg_delay=0.1, cam="pan_r", sfx=[("passos", 0.0, 0.3), ("pop", 0.5, 0.3)]),
    dict(at="só uns quatro iam ganhar.", bg=contador_card("4", "GANHADORES", cor=AM), actors=[A("apostador_c", "tonto", 820, 1700, .85, flip=True)], fg=stamp("SÓ 4", VM, 540, 1300, 130, 8), fg_delay=0.4, cam="dolly",
         sfx=[("fracasso", 0.3, 0.35)]),
    # não acumula
    dict(at="E esse prêmio não acumula.", bg=palco_sorteio(), actors=[GLOBO(540, 1150, .95)], fg=stamp("NÃO ACUMULA", VM, 540, 860, 100, -6), fg_delay=0.3, cam="punch", flash=True,
         sfx=[("carimbo", 0.3, 0.4)]),
    dict(at="Se ninguém acertar os seis,", bg=ranking_card("SE NINGUÉM...", ["6 ACERTOS", "5 ACERTOS", "4 ACERTOS"], 1, AM) if False else lista_card("SE NINGUÉM...", ["ACERTAR 6", "VAI PRA 5", "OU PRA 4"], 0, AM),
         actors=[A("apostador_c", "pensativo", 860, 1700, .8, pose="count")], fg="", cam="in", sfx=[("tick", 0.0, 0.3)]),
    dict(at="o dinheiro desce pra quem acertou cinco.", bg=lista_card("SE NINGUÉM...", ["ACERTAR 6", "VAI PRA 5", "OU PRA 4"], 1, AM), actors=[BOL(5, VD, 860, 1650, 1.4)], fg="", cam="dolly",
         sfx=[("swoosh_down", 0.0, 0.4), ("moeda", 0.5, 0.3)]),
    dict(at="Ninguém?", bg=loterica(), actors=[A("apostador_c", "confuso", 540, 2050, 2.6, no_gesture=True)], fg=qm(540, 600, 260), fg_delay=0.1, cam="punch", sfx=[("duvida", 0.0, 0.4)]),
    dict(at="Vai pra quem acertou quatro.", bg=lista_card("SE NINGUÉM...", ["ACERTAR 6", "VAI PRA 5", "OU PRA 4"], 2, AM), actors=[BOL(4, AZ, 860, 1650, 1.4)], fg="", cam="pan_r", sfx=[("swoosh_down", 0.0, 0.4)]),
    dict(at="No ano passado, seis apostas dividiram mais de um bilhão.", bg=sala_bilhao(), actors=[A("pri", "gargalhada", 170, s=.95), A("seu_ze", "rindo", 350, s=.95), A("dona_cida", "encantado", 530, s=.95), A("caio", "orgulhoso", 710, s=.95), A("joana", "rindo", 890, s=.95, flip=True)],
         fg=label("6 APOSTAS", 390, 150, AM), fg_delay=0.2, cam="pan_l", fx="confetti", sfx=[("aplauso", 0.0, 0.35), ("moeda", 0.6, 0.3)]),
    dict(at="Cada uma levou uns cento e oitenta e um milhões.", bg=contador_card("181", "MILHÕES CADA", cor=VD), actors=[A("dona_cida", "apaixonado", 820, 1700, .85, flip=True)], fg="", cam="punch",
         sfx=[("moeda", 0.0, 0.35), ("moeda", 0.4, 0.35)]),
    # RE-GANCHO
    dict(at="Mas o mais estranho ainda vem.", musica="02_lofi_curioso", bg=palco_sorteio(), actors=[GLOBO(540, 1150, 1.05)], fg=label("O ESTRANHO...", 390, 110, RX), fg_delay=0.2, cam="zoom_out_fast",
         flash=True, trans="glitch", sfx=[("sting", 0.0, 0.4), ("rufo", 0.3, 0.3)]),
    dict(at="Tem número que nunca saiu na Virada:", bg=palco_sorteio(), actors=[A("apostador_c", "desconfiado", 540, 1500, 1.4, pose="cross")], fg=stamp("NUNCA SAIU", VM, 540, 860, 110, -6), fg_delay=0.4, cam="in",
         sfx=[("carimbo", 0.4, 0.35)]),
    dict(at="o sete,", bg=palco_sorteio(), actors=[BOL(7, VM, 540, 1000, 3.0, 0.05)], fg="", cam="punch", sfx=[("pop", 0.0, 0.4)]),
    dict(at="o oito,", bg=palco_sorteio(), actors=[BOL(7, VM, 300, 900, 1.8, 0.0), BOL(8, AM, 760, 1050, 2.4, 0.05)], fg="", cam="dolly", sfx=[("pop", 0.0, 0.4)]),
    dict(at="o vinte e três e o sessenta.", bg=palco_sorteio(), actors=[BOL(7, VM, 220, 800, 1.3, 0), BOL(8, AM, 420, 760, 1.3, 0), BOL(23, AZ, 640, 1060, 1.9, 0.1), BOL(60, VD, 880, 1180, 1.9, 0.6)], fg="",
         cam="pan_r", sfx=[("pop", 0.1, 0.35), ("pop", 0.6, 0.35)]),
    dict(at="E o dez", bg=palco_sorteio(), actors=[BOL(10, LJ, 540, 1000, 3.0, 0.05)], fg="", cam="punch", flash=True, sfx=[("pop", 0.0, 0.4), ("ding", 0.2, 0.3)]),
    dict(at="já saiu cinco vezes.", bg=contador_card("5x", "O NÚMERO 10", cor=AM), actors=[BOL(10, LJ, 820, 1650, 1.6)], fg=stamp("5 VEZES", VM, 540, 1250, 100, -6), fg_delay=0.6, cam="in",
         sfx=[("ding", 0.0, 0.35), ("carimbo", 0.6, 0.35)]),
    dict(at="Só que não muda nada:", bg=mito_verdade_card("NÚMERO DA SORTE AJUDA?", False) if False else versus_card("NÚMERO 10", "NÚMERO 7", c1=LJ, c2=VM), actors=[A("apostador_c", "entediado", 540, 1700, .9, pose="shrug") if False else A("apostador_c", "entediado", 540, 1700, .9)],
         fg=stamp("MESMA CHANCE", AZ, 540, 1100, 90, 6), fg_delay=0.5, cam="punch", sfx=[("carimbo", 0.5, 0.35)]),
    dict(at="todo número tem a mesma chance.", bg=palco_sorteio(), actors=[GLOBO(540, 1150, 1.0)], fg=label("TANTO FAZ", 390, 150, AZ), fg_delay=0.1, cam="orbit", sfx=[("marimba", 0.0, 0.35)]),
    # o prazo
    dict(at="Ganhou?", musica="06_divertido", bg=sala_bilhao(), actors=[CHUVA(), A("apostador_c", "gargalhada", 540, 1500, 1.5, anim="danca")], fg=label("GANHOU?", 390, 160, AM), fg_delay=0.1, cam="punch",
         flash=True, sfx=[("fanfarra", 0.0, 0.4)]),
    dict(at="Corre:", bg=city(), actors=[A("apostador_c", "apavorado", 200, 1500, 1.3, anim="corre", vel=(520, 0))], fg=label("CORRE!", 390, 170, VM), fg_delay=0.1, cam="pan_r", fx="speed",
         sfx=[("whoosh", 0.0, 0.45), ("passos", 0.2, 0.35)]),
    dict(at="são noventa dias", bg=contador_card("90", "DIAS", cor=AZ), actors=[AMP(820, 1600, .8)], fg="", cam="in", sfx=[("tick", 0.0, 0.3), ("tick", 0.5, 0.3)]),
    dict(at="pra buscar,", bg=loterica(), actors=[A("apostador_c", "apavorado", 200, 1500, 1.2, anim="corre", vel=(420, 0))], fg=label("BUSCAR!", 390, 160, AM), fg_delay=0.1, cam="pan_r", fx="speed",
         sfx=[("whoosh", 0.0, 0.4), ("passos", 0.2, 0.3)]),
    dict(at="com o bilhete.", bg=loterica(), actors=[A("apostador_c", "orgulhoso", 330, s=1.3, pose="fist_up"), pr(volante(0, 0, 1.0), 780, 1000, 420, 560, 0.2)], fg=label("O BILHETE", 390, 150, AM), fg_delay=0.1,
         cam="dolly", sfx=[("paper", 0.2, 0.4)]),
    dict(at="Perdeu o papel?", bg=city(), actors=[A("apostador_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=qm(880, 700, 220), fg_delay=0.2, cam="zoom_out_fast", shake=True, sfx=[("susto", 0.0, 0.45)]),
    dict(at="Adeus, bilhão.", bg=city(), actors=[A("apostador_c", "suplicante", 540, 1500, 1.5, anim="cai"), B(lambda t: volante(200 + t * 260, -200 - t * 300, .5, t_marca=6), 540, 900, w=1080, h=1200)],
         fg=stamp("ADEUS", VM, 540, 520, 130, -8), fg_delay=0.3, cam="up", auto_sfx=False, sfx=[("vento", 0.0, 0.4), ("fracasso", 0.4, 0.4)]),
    # final em loop
    dict(at="E você,", musica="11_disco", bg=versus_card("CONTAR", "SEGREDO", c1=AM, c2=RX), actors=[A("apostador_c", "pensativo", 540, 1700, .9, pose="count")], fg="", cam="in", trans="flash",
         sfx=[("duvida", 0.0, 0.35)]),
    dict(at="ia contar pra todo mundo", bg=praia_reveillon(), actors=[A("apostador_c", "gritando", 540, 1500, 1.4, pose="arms_wide"), FOGOS(300, 560, AM, 4)], fg=say(540, 560, "GANHEI!", 420, 140, 64), fg_delay=0.2,
         cam="pan_l", sfx=[("aplauso", 0.2, 0.35)]),
    dict(at="ou guardar segredo?", bg=sala_estar(True), actors=[A("apostador_c", "piscadinha", 540, 2050, 2.6, no_gesture=True)], fg=label("SEGREDO?", 390, 160, RX), fg_delay=0.1, cam="punch",
         sfx=[("risadinha", 0.0, 0.35)]),
    dict(at="Porque com um bilhão de reais", bg=sala_bilhao(), actors=[CHUVA(), A("apostador_c", "convencido", 540, 1500, 1.4, pose="hips")], fg=label("1 BILHÃO", 390, 170, AM), fg_delay=0.1, cam="orbit",
         fx="sparkle", sfx=[("moeda", 0.0, 0.4), ("sininhos", 0.4, 0.3)]),
]
