import math
from scene_base import *
from bg5 import stamp
from bg10 import say
from bg28 import contador_card, versus_card, antes_depois_card, lista_card
from bg42 import (tunel_vermelho, rua_espiritos, casa_banho, salao_banho, trem_mar, ceu_voo, porco, dragao_branco, espirito_mascarado,
                  bolinho, moedas_ouro, contrato, sapatinho, gota_rio)
from bg34 import fantasma

LOOK = "vivo"
AM, VM, VD, AZ, RS, LJ, RX, BR = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f28a2a", "#c08aff", "#f8f4ec"


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


PORCO = lambda cx, cy, s=1.0, come=True, flip=False, c="#f2a8b4": B(lambda t: porco((75 if flip else -75) * s, 40 * s, s, t=t, come=come, flip=flip, c=c), cx, cy, w=int(760 * s), h=int(460 * s))
DRAGAO = lambda cx, cy, s=1.0, fer=False, vx=0: B(lambda t: dragao_branco(t * vx, 20 * math.sin(t * 2), s, t=t, ferido=fer), cx, cy, w=int(1500 * s), h=int(700 * s))
ESPIRITO = lambda cx, cy, s=1.0, ouro=False, gr=False: B(lambda t: espirito_mascarado(0, 0, s, t=t, ouro=ouro, grande=gr), cx, cy, w=int(520 * s), h=int(700 * s))
FANT = lambda cx, cy, s=1.0, vx=0: B(lambda t: fantasma(t * vx, 18 * math.sin(t * 3 + cx), s), cx, cy, w=int(320 * s), h=int(320 * s))
OURO = lambda cx, cy, s=1.0: B(lambda t: moedas_ouro(0, 0, s, t=t), cx, cy, w=int(620 * s), h=int(520 * s))
NOME = lambda cx, cy, s=1.0: B(lambda t: contrato(0, 0, s, sumindo=min(1, max(0, t - .3) * .8)), cx, cy, w=int(520 * s), h=int(700 * s))
RIO = lambda cx, cy, s=1.0: B(lambda t: gota_rio(0, 0, s, t=t), cx, cy, w=int(700 * s), h=int(240 * s))
SELO = stamp("QUAL É O ANIME?", VM, 540, 1820, 62, -4)

# fichas (versão NOSSA, iguais do início ao fim): menina = maria-chiquinha preta, camiseta LARANJA, bermuda azul, FAIXA VERDE (marca)
# pai = polo azul e óculos | mãe = chanel castanho, blusa vinho | garoto do rio = cabelo prateado, roupa azul-escura, LENÇO AZUL-ÁGUA (marca)
# bruxa = coque vermelho, vestido magenta, brincos dourados | espírito = manto cinza-azulado, MÁSCARA DOURADA redonda (desenho nosso)
# dragão = branco, escamas e crina azul-claras (desenho nosso) | porcos = rosados (o pai, de óculos não; só corpo)
SCENES = [
    # GANCHO — os pais viraram porcos
    dict(at="Nesse mundo dos espíritos,", musica="05_cotidiano_flauta", bg=rua_espiritos("night"), actors=[A("menina_tunel_c", "apavorado", 540, 1420, 1.2, anim="panico"), PORCO(250, 1400, .95), PORCO(830, 1410, .95, flip=True, c="#f4b4a0")],
         fg=label("VIRARAM", 300, 150, BR) + label("PORCOS!", 450, 160, RS) + SELO, fg_delay=0, fg_enter=False, cam="punch", flash=True, trans="cut",
         sfx=[("boom", 0.0, 0.5), ("susto", 0.2, 0.35)]),
    dict(at="os pais dela viraram porcos.", bg=rua_espiritos("night"), actors=[PORCO(540, 1200, 1.7)], fg=label("OS PAIS", 300, 160, AM) + label("versão animada do Studio Anime Flash", 1840, 34, BR), fg_delay=0.1, cam="in",
         sfx=[("ronco", 0.0, 0.4), ("pop", 0.6, 0.3)]),
    dict(at="E ela pode ser a próxima.", bg=rua_espiritos("night"), actors=[A("menina_tunel_c", "gritando", 540, 2050, 2.6, no_gesture=True)], fg=label("A MENINA", 300, 150, LJ) + qm(880, 700, 200), fg_delay=0.1,
         cam="zoom_out_fast", shake=True, sfx=[("heartbeat", 0.0, 0.45)]),
    # a viagem
    dict(at="Uma menina de dez anos", bg=contador_card("10", "ANOS", cor=LJ, sub="A MENINA"), actors=[A("menina_tunel_c", "entediado", 820, 1500, 1.0, flip=True, pose="cross")], fg="", cam="punch", trans="whip_v",
         sfx=[("ding", 0.0, 0.35)]),
    dict(at="está de mudança com os pais.", bg=rua_bairro(), actors=[B(lambda t: car_p(-400 + t * 420, 0, 1.3, giro=t * 500), 540, 1420, w=1300, h=420), A("menina_tunel_c", "entediado", 880, 1500, 1.1, flip=True)],
         fg=label("MUDANÇA", 330, 150, AZ), fg_delay=0.2, cam="pan_r", sfx=[("motor", 0.0, 0.4), ("buzina", 0.7, 0.25)]),
    dict(at="O pai pega um atalho", bg=floresta(), actors=[A("pai_tunel_c", "convencido", 330, s=1.5, pose="point"), A("mae_tunel_c", "desconfiado", 780, s=1.4, flip=True, pose="cross")], fg=label("O PAI", 300, 160, AZ) + label("A MÃE", 470, 120, RS),
         fg_delay=0.1, cam="dolly", sfx=[("passarinho", 0.0, 0.3), ("pop", 0.3, 0.3)]),
    dict(at="e eles acham um túnel.", bg=tunel_vermelho(), actors=[A("menina_tunel_c", "desconfiado", 820, 1500, 1.2, flip=True)], fg=label("UM TÚNEL", 330, 150, VM), fg_delay=0.2, cam="in",
         sfx=[("vento", 0.0, 0.4), ("pizz", 0.6, 0.3)]),
    dict(at="Do outro lado,", bg=tunel_vermelho(), actors=[A("menina_tunel_c", "apavorado", 540, 1500, 1.4, vel=(0, 0), pose="scared")], fg="", cam="zoom_out_fast", flash=True, trans="zoom", sfx=[("whoosh", 0.0, 0.45)]),
    dict(at="uma cidade vazia,", bg=rua_espiritos(), actors=[A("pai_tunel_c", "encantado", 330, s=1.3, pose="arms_wide"), A("menina_tunel_c", "confuso", 780, s=1.15, flip=True)], fg=stamp("VAZIA", BR, 540, 460, 130, -6), fg_delay=0.3,
         cam="pan_l", fx="leaves", sfx=[("vento", 0.0, 0.35), ("carimbo", 0.4, 0.35)]),
    dict(at="com comida quentinha.", bg=rua_espiritos(), actors=[pr(hamburguer(0, 0, 1.0), 300, 900, 380, 380, 0.1), pr(pizza(0, 0, 1.0), 780, 960, 380, 380, 0.4), pr(churrasco(0, 0, 1.0), 540, 1250, 420, 420, 0.7)],
         fg=label("HUMMM!", 330, 160, AM), fg_delay=0.2, cam="in", fx="sparkle", sfx=[("pop", 0.1, 0.35), ("pop", 0.4, 0.35), ("pop", 0.7, 0.35)]),
    dict(at="Os pais comem sem pedir.", bg=rua_espiritos(), actors=[A("pai_tunel_c", "rindo", 320, s=1.4, pose="flex"), A("mae_tunel_c", "gargalhada", 760, s=1.4, flip=True)], fg=stamp("SEM PEDIR", VM, 540, 460, 110, 8), fg_delay=0.5,
         cam="orbit", sfx=[("mordida", 0.0, 0.45), ("mordida", 0.6, 0.4)]),
    dict(at="Quando escurece,", musica="04_misterio_taiko", bg=rua_espiritos("night"), actors=[A("menina_tunel_c", "apavorado", 540, 1500, 1.6, pose="scared")], fg="", cam="up", tint="night", trans="glitch",
         sfx=[("sting", 0.0, 0.4), ("sino", 0.4, 0.3)]),
    dict(at="a cidade se enche de espíritos,", bg=rua_espiritos("night"), actors=[FANT(250, 900, 1.0, 60), FANT(560, 760, .8, -40), FANT(860, 1000, 1.1, -70), FANT(420, 1180, .7, 50)], fg=label("ESPÍRITOS", 330, 140, RX),
         fg_delay=0.2, cam="pan_r", fx="fireflies", sfx=[("coro", 0.0, 0.35), ("risadinha", 0.6, 0.3)]),
    dict(at="e os dois viram porcos.", bg=rua_espiritos("night"), actors=[PORCO(260, 1300, 1.0), PORCO(820, 1310, 1.0, flip=True, c="#f4b4a0")], fg=stamp("PORCOS!", RS, 540, 460, 140, -8), fg_delay=0.2, cam="punch", flash=True, shake=True,
         sfx=[("ronco", 0.0, 0.5), ("magia", 0.3, 0.35)]),
    dict(at="Um garoto misterioso ajuda ela.", bg=rua_espiritos("night"), actors=[A("garoto_rio_c", "pensativo", 330, s=1.35, pose="reach"), A("menina_tunel_c", "suplicante", 780, s=1.2, flip=True)], fg=label("O GAROTO", 300, 150, AZ),
         fg_delay=0.1, cam="dolly", fx="fireflies", sfx=[("harpa", 0.0, 0.35)]),
    # a casa de banho
    dict(at="Pra sobreviver,", bg=casa_banho(), actors=[A("menina_tunel_c", "orgulhoso", 540, 1500, 1.4, pose="fist_up")], fg="", cam="up", sfx=[("timpano", 0.0, 0.35)]),
    dict(at="ela pede trabalho", bg=salao_banho(), actors=[A("menina_tunel_c", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg=say(540, 520, "ME DÁ TRABALHO!", 640, 140, 54), fg_delay=0.2, cam="in",
         sfx=[("pop", 0.2, 0.35)]),
    dict(at="numa casa de banho gigante,", bg=casa_banho(), actors=[], fg=label("CASA", 300, 150, AM) + label("DE BANHO", 450, 130, BR), fg_delay=0.1, cam="zoom_out_fast", fx="stars",
         sfx=[("sino", 0.0, 0.35), ("vento", 0.3, 0.3)]),
    dict(at="comandada por uma bruxa de cabeça enorme.", bg=salao_banho(), actors=[A("bruxa_banho_c", "furioso", 540, 2600, 3.6, no_gesture=True)], fg=label("A BRUXA", 300, 160, RX), fg_delay=0.3, cam="punch", shake=True,
         sfx=[("trovao", 0.0, 0.4), ("rugido", 0.5, 0.3)]),
    dict(at="A bruxa rouba o nome dela", bg=salao_banho(), actors=[A("bruxa_banho_c", "convencido", 300, s=1.6, pose="reach"), NOME(780, 900, .9)], fg=stamp("ROUBADO", VM, 760, 1400, 100, 8), fg_delay=0.6, cam="dolly",
         sfx=[("paper", 0.0, 0.35), ("magia", 0.4, 0.35)]),
    dict(at="e dá outro.", bg=salao_banho(), actors=[A("menina_tunel_c", "confuso", 540, 1500, 1.6, anim="gira")], fg=label("NOME NOVO", 330, 130, AM), fg_delay=0.1, cam="orbit", sfx=[("tontura", 0.0, 0.4)]),
    dict(at="Quem esquece o nome verdadeiro", bg=lista_card("A REGRA", ["ESQUECEU O NOME?", "FICA AQUI", "PRA SEMPRE"], 0, AM), actors=[A("bruxa_banho_c", "convencido", 860, 1800, .85, flip=True, pose="point")], fg=stamp("PRESA", VM, 540, 1380, 120, -8), fg_delay=0.8, cam="in", sfx=[("tick", 0.0, 0.3), ("tick", 0.6, 0.3)]),
    dict(at="nunca mais volta pra casa.", bg=tunel_vermelho(), actors=[A("menina_tunel_c", "suplicante", 540, 1500, 1.5, pose="reach")], fg=stamp("SEM VOLTA", VM, 540, 460, 120, -8), fg_delay=0.3, cam="pan_l", tint="night",
         sfx=[("fracasso", 0.2, 0.35)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem.", bg=salao_banho(), actors=[ESPIRITO(540, 1050, 1.6, gr=True)], fg=label("O PIOR...", 300, 160, VM), fg_delay=0.2, cam="zoom_out_fast", flash=True, trans="glitch",
         sfx=[("trovao", 0.0, 0.45), ("susto", 0.4, 0.3)]),
    dict(at="Um espírito mascarado,", bg=casa_banho(), actors=[ESPIRITO(540, 1100, 1.3)], fg=label("O MASCARADO", 300, 120, AM), fg_delay=0.1, cam="in", sfx=[("coro", 0.0, 0.35)]),
    dict(at="que não fala,", bg=casa_banho(), actors=[ESPIRITO(540, 1300, 2.2)], fg=say(780, 460, "...", 240, 140, 80), fg_delay=0.2, cam="dolly", auto_sfx=False, sfx=[("pizz", 0.0, 0.3)]),
    dict(at="oferece ouro", bg=salao_banho(), actors=[ESPIRITO(320, 1100, 1.1, ouro=True), OURO(780, 1200, .9)], fg=label("OURO!", 330, 170, AM), fg_delay=0.1, cam="punch", fx="sparkle", sfx=[("moeda", 0.0, 0.45), ("moeda", 0.4, 0.35)]),
    dict(at="e engole os funcionários.", bg=salao_banho(), actors=[ESPIRITO(540, 1100, 1.7, gr=True), A("seu_tonho", "apavorado", 220, 1500, 1.1, anim="panico"), A("gui", "gritando", 880, 1500, 1.1, anim="corre", vel=(220, 0))],
         fg=stamp("NHAC!", VM, 540, 460, 160, -10), fg_delay=0.4, cam="punch", shake=True, sfx=[("mordida", 0.4, 0.5), ("susto", 0.1, 0.35)]),
    # o dragão
    dict(at="O garoto aparece ferido,", bg=casa_banho(), actors=[A("garoto_rio_c", "tonto", 540, 1500, 1.6, anim="cai")], fg=stamp("FERIDO", VM, 540, 460, 120, 8), fg_delay=0.3, cam="in", sfx=[("queda", 0.2, 0.4)]),
    dict(at="na forma de um dragão branco.", bg=ceu_voo(), actors=[DRAGAO(540, 960, 1.0, True, 80)], fg=label("DRAGÃO", 300, 170, BR), fg_delay=0.1, cam="pan_r", fx="sparkle", sfx=[("rugido", 0.0, 0.45), ("whoosh", 0.5, 0.35)]),
    dict(at="Ela dá a ele um remédio mágico", bg=salao_banho(), actors=[A("menina_tunel_c", "orgulhoso", 320, s=1.4, pose="reach"), pr(bolinho(0, 0, 1.0), 760, 1000, 380, 380, 0.4)], fg=label("REMÉDIO", 330, 150, VD), fg_delay=0.2,
         cam="dolly", sfx=[("magia", 0.4, 0.4)]),
    dict(at="e atravessa o mar num trem.", bg=trem_mar(540), actors=[A("menina_tunel_c", "pensativo", 880, 1750, .8, flip=True)], fg=label("UM TREM", 300, 150, AM) + label("NO MAR", 450, 140, AZ), fg_delay=0.2, cam="pan_r",
         sfx=[("apito", 0.0, 0.4), ("mar", 0.3, 0.3)]),
    dict(at="Na volta,", musica="07_emocional", bg=ceu_voo(), actors=[DRAGAO(540, 1000, .9, False, -60)], fg="", cam="up", fx="stars", sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="voando nas costas do dragão,", bg=ceu_voo(), actors=[DRAGAO(540, 1100, 1.0), A("menina_tunel_c", "encantado", 520, 1100, 1.0, anim="flutua")], fg=label("VOANDO", 300, 170, AZ), fg_delay=0.2, cam="orbit", fx="stars",
         sfx=[("vento", 0.0, 0.4), ("sininhos", 0.6, 0.3)]),
    dict(at="ela lembra:", bg=ceu_voo(), actors=[A("menina_tunel_c", "pensativo", 540, 2050, 2.6, no_gesture=True, expr2="encantado")], fg=label("ELA LEMBRA", 300, 140, AM), fg_delay=0.2, cam="in", sfx=[("ding", 0.3, 0.4)]),
    dict(at="ele era o rio", bg=ceu_voo(), actors=[RIO(540, 1000, 1.4)], fg=label("ELE ERA", 300, 150, BR) + label("O RIO", 450, 170, AZ), fg_delay=0.1, cam="punch", flash=True, sfx=[("splash", 0.0, 0.45), ("coro", 0.2, 0.35)]),
    dict(at="onde ela caiu quando pequena.", bg=antes_depois_card("PEQUENA", "AGORA", c1=AZ, c2=LJ), actors=[pr(sapatinho(0, 0, 1.0), 760, 620, 320, 240, 0.2), A("menina_tunel_c", "encantado", 760, 1650, .9)], fg="", cam="dolly",
         sfx=[("splash", 0.0, 0.35), ("harpa", 0.5, 0.3)]),
    dict(at="Ele recupera o nome.", bg=ceu_voo(), actors=[A("garoto_rio_c", "aliviado", 540, 1500, 1.6, anim="flutua")], fg=stamp("NOME DE VOLTA", AZ, 540, 460, 90, -6), fg_delay=0.3, cam="up", fx="sparkle",
         sfx=[("fanfarra", 0.0, 0.35), ("carimbo", 0.4, 0.35)]),
    # o teste
    dict(at="No teste final,", bg=salao_banho(), actors=[A("bruxa_banho_c", "convencido", 540, s=1.7, pose="hips")], fg=label("O TESTE", 300, 170, VM), fg_delay=0.1, cam="punch", sfx=[("rufo", 0.0, 0.4)]),
    dict(at="ela olha os porcos", bg=rua_espiritos(), actors=[PORCO(200, 1350, .8), PORCO(540, 1340, .8, c="#f4b4a0"), PORCO(880, 1350, .8, flip=True), A("menina_tunel_c", "desconfiado", 540, 1900, 1.4, no_gesture=True)],
         fg=qm(540, 520, 220), fg_delay=0.3, cam="pan_l", sfx=[("ronco", 0.0, 0.35), ("duvida", 0.6, 0.3)]),
    dict(at="e diz:", bg=rua_espiritos(), actors=[A("menina_tunel_c", "orgulhoso", 540, 2050, 2.6, no_gesture=True)], fg="", cam="in", sfx=[("pop", 0.0, 0.3)]),
    dict(at="nenhum deles é meu pai.", bg=rua_espiritos(), actors=[A("menina_tunel_c", "orgulhoso", 540, 1500, 1.6, pose="victory")], fg=say(540, 500, "NENHUM É MEU PAI!", 680, 140, 52) + stamp("ACERTOU", VD, 540, 1700, 100, -6),
         fg_delay=0.2, cam="punch", fx="confetti", sfx=[("fanfarra", 0.0, 0.4), ("aplauso", 0.5, 0.35)]),
    # FINAL — descubra qual é
    dict(at="E aí,", bg=contador_card("?", "", cor=VM), actors=[ESPIRITO(820, 1500, .7)], fg="", cam="punch", flash=True, trans="flash", sfx=[("rufo", 0.0, 0.4)]),
    dict(at="descobriu qual é o anime?", bg=tunel_vermelho(), actors=[A("menina_tunel_c", "piscadinha", 540, 2050, 2.6, no_gesture=True)], fg=label("QUAL É", 300, 170, AM) + label("O ANIME?", 470, 170, VM), fg_delay=0.1,
         cam="orbit", fx="sparkle", sfx=[("duvida", 0.0, 0.35), ("ding", 0.5, 0.35)]),
]
