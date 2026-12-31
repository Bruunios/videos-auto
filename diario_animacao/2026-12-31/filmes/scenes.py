import math
from scene_base import *
from bg5 import stamp
from bg10 import say, broken_heart, icon_angry
from bg28 import contador_card, versus_card, lista_card, timeline_card, floresta_magica
from bg44 import (pantano, castelo_lava, torre_alta, salao_casamento, campo_por_do_sol, burro, dragoa, criaturinhas, placa_proibido)

LOOK = "vivo"
AM, VM, VD, AZ, RS, LJ, RX, BR, OGV = "#ffd23a", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ab0", "#ff8a1e", "#b07aff", "#f8f4ec", "#7ab84a"

# fichas (versão NOSSA, iguais do início ao fim):
# ogro = ogro_c (pele verde, careca, TOCOS na cabeça = marca, túnica azul) | princesa = princesa_c (trança preta, vestido dourado, TIARA prata = marca)
# princesa à noite = princesa_ogra_c (mesma roupa e tiara, verde) | lorde = lorde_c (desenhado MENOR, roxo, COROA enorme = marca)
# burro = caramelo, focinho creme, LENÇO VERMELHO (marca) | dragoa = roxa, barriga verde-água, chifrinhos dourados
SELO = stamp("QUAL É O FILME?", VM, 540, 1820, 62, -4)


def BU(cx, cy, s=1.0, expr="normal", run=0, vx=0, fala=True, flip=False):
    return B(lambda t: burro(vx * t, 150 * s, s, expr=expr, t=t, run=run, fala=fala, flip=flip), cx, cy, w=int(620 * s) + abs(vx) * 3, h=int(660 * s))


def DR(cx, cy, s=1.0, expr="normal", apaix=False, fogo=False, flip=False):
    return B(lambda t: dragoa(0, 330 * s, s, expr=expr, t=t, apaixonada=apaix, fogo=fogo, flip=flip), cx, cy, w=int(1080 * s), h=int(760 * s))


def CR(cx, cy, s=1.0, vx=0):
    return B(lambda t: criaturinhas(vx * t, 160 * s, s, t), cx, cy, w=int(1100 * s) + abs(vx) * 3, h=int(460 * s))


SCENES = [
    # GANCHO — o momento mais estranho: a princesa verde de noite
    dict(at="Nesse reino,", musica="02_misterio_pizzicato", bg=torre_alta("night"), actors=[A("princesa_ogra_c", "apavorado", 540, 1540, 1.7, anim="panico")],
         fg=label("VIRA MONSTRO", 300, 120, OGV) + SELO, fg_delay=0, fg_enter=False, cam="punch", flash=True, trans="cut", sfx=[("boom", 0.0, 0.5), ("susto", 0.2, 0.35)]),
    dict(at="a princesa", bg=torre_alta(), actors=[A("princesa_c", "encantado", 540, 2050, 2.6, no_gesture=True)],
         fg=label("A PRINCESA", 300, 140, AM) + label("versão animada do Filme em Minutos", 1840, 34, BR), fg_delay=0.05, cam="zoom_out_fast", trans="whip_v", sfx=[("harpa", 0.0, 0.35)]),
    dict(at="vira monstro", bg=torre_alta("night"), actors=[A("princesa_ogra_c", "tonto", 540, 1500, 1.5, anim="gira")], fg=stamp("MONSTRO?!", VD, 540, 520, 120, -8), fg_delay=0.2,
         cam="orbit", flash=True, fx="sparkle", sfx=[("magia", 0.0, 0.45)]),
    dict(at="toda noite.", bg=torre_alta("night"), actors=[A("princesa_ogra_c", "envergonhado", 540, 1500, 1.5, pose="shy")], fg=label("TODA NOITE", 330, 130, AZ), fg_delay=0.1,
         cam="in", tint="night", fx="stars", sfx=[("sino", 0.0, 0.35)]),
    dict(at="E é segredo.", bg=torre_alta(), actors=[A("princesa_c", "desconfiado", 540, 2050, 2.6, no_gesture=True, expr2="piscadinha")], fg=say(540, 520, "SHHH!", 360, 130, 64), fg_delay=0.2,
         cam="dolly", sfx=[("risadinha", 0.2, 0.3)]),
    # o pântano
    dict(at="Tudo começa num pântano,", musica="04_comedia_sombria", bg=pantano(), actors=[], fg=label("O PÂNTANO", 300, 140, VD), fg_delay=0.1, cam="pan_r", trans="zoom", fx="fireflies",
         sfx=[("bolhas", 0.0, 0.4), ("passarinho", 0.5, 0.25)]),
    dict(at="onde um sujeito enorme", bg=pantano(), actors=[A("ogro_c", "convencido", 540, 1540, 2.0, pose="hips")], fg=label("GRANDALHÃO", 300, 120, OGV), fg_delay=0.1, cam="up",
         shake=True, sfx=[("passos", 0.0, 0.45), ("impact", 0.4, 0.3)]),
    dict(at="e mal-humorado", bg=pantano(), actors=[A("ogro_c", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=stamp("RABUGENTO", VM, 540, 520, 110, -6), fg_delay=0.2, cam="punch",
         sfx=[("rugido", 0.0, 0.35), ("carimbo", 0.3, 0.3)]),
    dict(at="vive sozinho.", bg=pantano("night"), actors=[A("ogro_c", "aliviado", 540, 1500, 1.4, pose="lean")], fg=label("SOZINHO", 330, 150, AZ), fg_delay=0.1, cam="zoom_out_fast", fx="fireflies",
         sfx=[("ronco", 0.2, 0.3)]),
    # o lorde e as criaturas
    dict(at="Até que o lorde baixinho", bg=salao_casamento(), actors=[A("lorde_c", "convencido", 540, 1500, 1.0, pose="hips")], fg=label("O LORDE", 300, 150, RX) + say(820, 700, "EU MANDO!", 380, 120, 52), fg_delay=0.1,
         cam="in", trans="whip_v", sfx=[("fanfarra", 0.0, 0.3)]),
    dict(at="expulsa todas as criaturas", bg=salao_casamento(), actors=[A("lorde_c", "gritando", 540, 2050, 2.4, no_gesture=True)], fg=stamp("FORA!", VM, 540, 540, 140, -10), fg_delay=0.2, cam="punch", shake=True,
         sfx=[("carimbo", 0.2, 0.4)]),
    dict(at="de conto de fadas,", bg=floresta(), actors=[CR(560, 1330, 1.1, vx=140)], fg=label("CONTO", 300, 140, RS) + label("DE FADAS", 440, 110, BR), fg_delay=0.1, cam="pan_r", fx="sparkle",
         sfx=[("sininhos", 0.0, 0.35), ("passos", 0.3, 0.3)]),
    dict(at="e despeja tudo no pântano dele.", bg=pantano(), actors=[CR(420, 1330, 1.0), A("ogro_c", "furioso", 860, 1500, 1.25, flip=True, pose="arms_wide")], fg=placa_proibido(200, 1240, .9, "MEU!") + icon_angry(860, 700, 1.2),
         fg_delay=0.2, cam="dolly", shake=True, sfx=[("splash", 0.0, 0.4), ("rugido", 0.4, 0.3)]),
    # o trato
    dict(at="Pra ter a casa de volta,", bg=pantano(), actors=[A("ogro_c", "pensativo", 540, 2050, 2.6, no_gesture=True)], fg=label("A CASA", 300, 160, AM) + qm(880, 700, 220), fg_delay=0.2, cam="in",
         sfx=[("duvida", 0.0, 0.35)]),
    dict(at="ele aceita um trato:", bg=versus_card("ELE", "O LORDE", c1=OGV, c2=RX), actors=[A("ogro_c", "desconfiado", 280, 1700, .95), A("lorde_c", "convencido", 800, 1700, .7, flip=True)],
         fg=stamp("TRATO", AM, 540, 1150, 110, 6), fg_delay=0.5, cam="punch", sfx=[("whoosh", 0.0, 0.3), ("carimbo", 0.5, 0.35)]),
    dict(at="resgatar uma princesa", bg=lista_card("MISSÃO", ["ATRAVESSAR O REINO", "ACHAR A TORRE", "TRAZER A PRINCESA"], 2, AM), actors=[A("princesa_c", "suplicante", 860, 1720, .7, flip=True)], fg="",
         cam="in", sfx=[("tick", 0.0, 0.3), ("tick", 0.4, 0.3), ("ding", 0.8, 0.3)]),
    dict(at="presa numa torre.", bg=torre_alta(), actors=[A("princesa_c", "suplicante", 540, 1500, 1.4, pose="reach")], fg=label("NA TORRE", 300, 150, AM), fg_delay=0.1, cam="zoom_out_fast",
         sfx=[("vento", 0.0, 0.35)]),
    # o burro
    dict(at="O parceiro de viagem", musica="03_aventura_epica", bg=floresta(), actors=[A("ogro_c", "entediado", 300, 1500, 1.15, anim="corre", vel=(90, 0)), BU(760, 1150, 1.0, "feliz", run=1, vx=60)],
         fg=label("O PARCEIRO", 300, 140, LJ), fg_delay=0.1, cam="pan_r", trans="whip_v", sfx=[("passos", 0.0, 0.35)]),
    dict(at="é um burro", bg=floresta(), actors=[BU(540, 1060, 1.6, "rindo")], fg=label("O BURRO", 300, 160, LJ), fg_delay=0.1, cam="punch", sfx=[("boing", 0.0, 0.4)]),
    dict(at="que não cala a boca.", bg=floresta(), actors=[BU(330, 1210, 1.0, "gargalhada"), A("ogro_c", "entediado", 800, 1500, 1.2, flip=True, pose="tired")],
         fg=say(330, 560, "BLÁ BLÁ BLÁ!", 520, 130, 56) + say(820, 820, "...", 200, 110, 60), fg_delay=0.1, cam="dolly", sfx=[("risadinha", 0.0, 0.35), ("pop", 0.5, 0.3)]),
    # o castelo e a dragoa
    dict(at="A torre fica num castelo", musica="06_tensao", bg=castelo_lava(), actors=[], fg=label("O CASTELO", 300, 140, LJ), fg_delay=0.1, cam="up", trans="zoom", sfx=[("trovao", 0.0, 0.35)]),
    dict(at="cercado de lava,", bg=castelo_lava(), actors=[A("ogro_c", "apavorado", 330, 1500, 1.1, anim="pula"), BU(760, 1200, .9, "apavorado")], fg=stamp("LAVA!", LJ, 540, 560, 130, -8),
         fg_delay=0.2, cam="punch", shake=True, sfx=[("fogo", 0.0, 0.45)]),
    dict(at="guardado por uma dragoa.", bg=castelo_lava(), actors=[DR(540, 1150, 1.3, "furioso", fogo=True)], fg=label("A DRAGOA", 280, 150, RX), fg_delay=0.1, cam="zoom_out_fast", flash=True,
         shake=True, sfx=[("rugido", 0.0, 0.5), ("fogo", 0.3, 0.4)]),
    dict(at="E a dragoa?", bg=castelo_lava(), actors=[DR(540, 1200, 1.1, "desconfiado")], fg=qm(860, 620, 260), fg_delay=0.2, cam="dolly", sfx=[("duvida", 0.0, 0.35)]),
    dict(at="Se apaixona pelo burro.", musica="09_comedia", bg=campo_por_do_sol(), actors=[DR(380, 1170, 1.0, "apaixonado", apaix=True), BU(820, 1240, .85, "apavorado", flip=True)],
         fg=heart(540, 600, 1.4), fg_delay=0.2, cam="orbit", fx="hearts", sfx=[("harpa", 0.0, 0.4), ("boing", 0.5, 0.3)]),
    # o segredo
    dict(at="A princesa é salva,", bg=torre_alta(), actors=[A("ogro_c", "orgulhoso", 330, 1500, 1.3, pose="flex"), A("princesa_c", "encantado", 790, 1500, 1.25, flip=True, pose="arms_wide")],
         fg=stamp("SALVA!", VD, 540, 520, 130, -8), fg_delay=0.2, cam="punch", sfx=[("fanfarra", 0.0, 0.35), ("carimbo", 0.3, 0.3)]),
    dict(at="mas esconde um segredo:", bg=torre_alta(), actors=[A("princesa_c", "desconfiado", 540, 2050, 2.6, no_gesture=True)], fg=label("O SEGREDO", 300, 140, RX), fg_delay=0.1, cam="in", tint="night",
         sfx=[("sting", 0.0, 0.35)]),
    dict(at="um feitiço", bg=floresta_magica(), actors=[A("princesa_c", "apavorado", 540, 1500, 1.5, anim="flutua")], fg=label("FEITIÇO", 300, 160, RX), fg_delay=0.1, cam="orbit", fx="sparkle",
         sfx=[("magia", 0.0, 0.45)]),
    dict(at="transforma o corpo dela", bg=floresta_magica(), actors=[A("princesa_ogra_c", "tonto", 540, 1500, 1.5, anim="gira")], fg=stamp("TRANSFORMOU", VD, 540, 540, 96, 6), fg_delay=0.3, cam="punch",
         flash=True, shake=True, sfx=[("glitch", 0.0, 0.4), ("magia", 0.2, 0.3)]),
    dict(at="toda vez que o sol se põe.", bg=campo_por_do_sol(), actors=[A("princesa_c", "apavorado", 540, 1520, 1.3, pose="scared", expr2="suplicante")], fg=label("PÔR DO SOL", 300, 140, LJ), fg_delay=0.1,
         cam="up", sfx=[("sino", 0.0, 0.35)]),
    dict(at="Na volta, os dois começam a se gostar.", bg=campo_por_do_sol(), actors=[A("ogro_c", "envergonhado", 360, 1500, 1.3, pose="shy"), A("princesa_c", "apaixonado", 760, 1500, 1.25, flip=True)],
         fg=heart(560, 700, 1.0), fg_delay=0.4, cam="dolly", fx="hearts", sfx=[("harpa", 0.0, 0.35), ("sparkle", 0.6, 0.3)]),
    # RE-GANCHO
    dict(at="E aí tudo vira de cabeça pra baixo.", musica="06_tensao", bg=pantano("night"), actors=[A("ogro_c", "confuso", 540, 1500, 1.5, anim="gira")], fg=stamp("VIROU TUDO", VM, 540, 540, 110, -8),
         fg_delay=0.2, cam="zoom_out_fast", flash=True, trans="glitch", sfx=[("trovao", 0.0, 0.45), ("tontura", 0.3, 0.3)]),
    dict(at="O resgatador, que é um ogro,", bg=pantano("night"), actors=[A("ogro_c", "pensativo", 540, 2050, 2.6, no_gesture=True)], fg=label("O OGRO", 300, 170, OGV), fg_delay=0.1, cam="punch",
         sfx=[("impact", 0.0, 0.4)]),
    dict(at="escuta só metade de uma conversa,", bg=pantano("night"), actors=[A("princesa_ogra_c", "suplicante", 330, 1500, 1.2), BU(620, 1250, .7, "confuso", fala=False), A("ogro_c", "desconfiado", 930, 1500, 1.0, flip=True, pose="lean")],
         fg=say(540, 640, "QUEM VAI AMAR UM MONSTRO?", 640, 150, 38), fg_delay=0.2, cam="pan_r", tint="night", sfx=[("passos", 0.0, 0.3), ("pop", 0.3, 0.3)]),
    dict(at="e acha que ela tem nojo dele.", bg=pantano("night"), actors=[A("ogro_c", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg=broken_heart(820, 700, 1.4) + label("NOJO?", 300, 160, VM), fg_delay=0.3,
         cam="in", fx="rain", auto_sfx=False, sfx=[("fracasso", 0.3, 0.35), ("chuva", 0.0, 0.25)]),
    dict(at="O lorde só quer casar", bg=salao_casamento(), actors=[A("lorde_c", "convencido", 360, 1500, 1.0, pose="hips"), A("princesa_c", "entediado", 760, 1500, 1.25, flip=True)],
         fg=label("O LORDE", 300, 140, RX) + heart(560, 760, .7), fg_delay=0.1, cam="dolly", sfx=[("sino", 0.0, 0.35)]),
    dict(at="pra virar rei.", bg=contador_card("REI", "É O QUE ELE QUER", cor=AM), actors=[A("lorde_c", "orgulhoso", 820, 1720, .7, flip=True, pose="victory")], fg=stamp("INTERESSEIRO", VM, 540, 1200, 80, 8),
         fg_delay=0.4, cam="punch", sfx=[("moeda", 0.0, 0.35), ("carimbo", 0.4, 0.35)]),
    # o casamento
    dict(at="No casamento,", musica="08_heroico", bg=salao_casamento(), actors=[A("princesa_c", "entediado", 380, 1500, 1.3), A("lorde_c", "convencido", 740, 1500, 1.0, flip=True)], fg=label("CASAMENTO", 300, 130, BR),
         fg_delay=0.1, cam="pan_l", trans="whip_v", sfx=[("sino", 0.0, 0.4), ("coro", 0.2, 0.25)]),
    dict(at="o sol se põe,", bg=salao_casamento(True), actors=[A("princesa_ogra_c", "envergonhado", 540, 1500, 1.5, anim="gira")], fg=stamp("PÔR DO SOL!", LJ, 540, 960, 100, -6), fg_delay=0.1, cam="punch",
         flash=True, fx="sparkle", sfx=[("magia", 0.0, 0.4), ("susto", 0.3, 0.3)]),
    dict(at="a dragoa engole o lorde,", bg=salao_casamento(True), actors=[DR(540, 1150, 1.3, "furioso"), A("lorde_c", "apavorado", 820, 1500, .9, flip=True, anim="panico")], fg=stamp("NHAC!", VM, 540, 420, 160, -10),
         fg_delay=0.5, cam="zoom_out_fast", shake=True, sfx=[("rugido", 0.0, 0.45), ("mordida", 0.5, 0.5)]),
    dict(at="e vem o beijo do amor verdadeiro.", bg=salao_casamento(True), actors=[A("ogro_c", "apaixonado", 400, 1500, 1.4), A("princesa_ogra_c", "apaixonado", 700, 1500, 1.4, flip=True)],
         fg=heart(550, 640, 1.5) + label("AMOR VERDADEIRO", 300, 100, RS), fg_delay=0.2, cam="in", fx="hearts", sfx=[("harpa", 0.0, 0.45), ("sparkle", 0.4, 0.3)]),
    dict(at="O feitiço se quebra,", bg=floresta_magica(), actors=[A("princesa_ogra_c", "encantado", 540, 1500, 1.5, anim="flutua")], fg=stamp("QUEBROU!", AM, 540, 520, 130, -8), fg_delay=0.2, cam="orbit",
         flash=True, fx="sparkle", sfx=[("magia", 0.0, 0.45), ("carimbo", 0.4, 0.3)]),
    dict(at="e ela fica do jeito que era à noite:", bg=salao_casamento(), actors=[A("princesa_ogra_c", "orgulhoso", 540, 2050, 2.6, no_gesture=True, expr2="rindo")], fg=label("À NOITE", 300, 150, AZ), fg_delay=0.1,
         cam="zoom_out_fast", sfx=[("ding", 0.0, 0.35)]),
    dict(at="ogra, e verde.", bg=pantano(), actors=[A("ogro_c", "gargalhada", 380, 1500, 1.4, anim="danca"), A("princesa_ogra_c", "rindo", 720, 1500, 1.35, flip=True, anim="danca")],
         fg=label("VERDE!", 300, 180, OGV), fg_delay=0.1, cam="up", fx="confetti", sfx=[("aplauso", 0.0, 0.4), ("fanfarra", 0.2, 0.3)]),
    # FINAL — descubra qual é
    dict(at="E aí,", bg=contador_card("?", "", cor=VM), actors=[BU(800, 1450, .7, "confuso")], fg="", cam="punch", flash=True, trans="flash", sfx=[("rufo", 0.0, 0.4)]),
    dict(at="descobriu qual é o filme?", bg=pantano(), actors=[A("ogro_c", "desconfiado", 540, 1540, 1.7, pose="point")], fg=label("QUAL É", 300, 170, AM) + label("O FILME?", 470, 170, VM),
         fg_delay=0.1, cam="orbit", fx="sparkle", sfx=[("duvida", 0.0, 0.35), ("ding", 0.5, 0.35)]),
]
