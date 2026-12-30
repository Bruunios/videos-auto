import math
from scene_base import *
from bg5 import stamp
from bg10 import say, icon_angry
from bg28 import contador_card, versus_card, antes_depois_card, timeline_card, laboratorio
from bg39 import estacao_trem, explosao
from bg42 import (cidade_pedra, cemiterio_morro, ilha_fabrica, sala_portoes, mar_barco, ceu_misseis, tumulo, barco, missil,
                  nanorobos, olhos_azuis, radio)

LOOK = "quente"
AM, VM, VD, AZ, RS, LJ, RX, BR = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f28a2a", "#c08aff", "#f8f4ec"


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


ROBOS = lambda cx, cy, s=1.0, c=AZ: B(lambda t: nanorobos(0, 0, s, t=t, c=c), cx, cy, w=int(620 * s), h=int(520 * s))
OLHOS = lambda cx, cy, s=1.0: B(lambda t: olhos_azuis(0, 0, s, piscar=max(0, 1 - abs(t - 0.9) * 8) if 0.8 < t < 1.0 else 0), cx, cy, w=int(800 * s), h=int(260 * s))
RADIO = lambda cx, cy, s=1.0: B(lambda t: radio(0, 0, s, t=t), cx, cy, w=int(420 * s), h=int(620 * s))
BARCO = lambda cx, cy, s=1.0, vx=0: B(lambda t: barco(t * vx, 0, s, t=t), cx, cy, w=int(900 * s), h=int(300 * s))
MISSIL = lambda x0, y0, s=1.0: B(lambda t: missil(x0 + t * 260, y0 + t * 520, s, rot=154, t=t), 540, 960, w=1080, h=1920)
BOOM = lambda cx, cy, s=1.0: B(lambda t: explosao(0, 0, s * min(1, .3 + t * 2), t=t, c1="#ff8a3a", c2="#ffe07a"), cx, cy, w=int(620 * s), h=int(620 * s))
SELO = stamp("QUAL É O FILME?", VM, 540, 1820, 62, -4)

# fichas (iguais do início ao fim; versão NOSSA): espião = terno azul-marinho + GRAVATA VERMELHA (marca)
# mãe = cabelo castanho-avermelhado, vestido verde, brincos dourados | filha = maria-chiquinha, camiseta amarela
# nova espiã = roupa preta, brincos vermelhos | vilão = túnica verde-acinzentada + MEIA-MÁSCARA verde (marca)
SCENES = [
    # GANCHO — o momento mais estranho: ele não pode tocar na filha
    dict(at="Nessa ilha,", musica="02_misterio_pizzicato", bg=ilha_fabrica("night"), actors=[A("espiao_c", "suplicante", 390, s=1.6, pose="reach"), A("filha_azul_c", "rindo", 740, s=1.6, flip=True, pose="wave")],
         fg=label("NÃO PODE", 300, 140, BR) + label("TOCAR!", 450, 150, VM) + SELO, fg_delay=0, fg_enter=False, cam="punch", flash=True, trans="cut",
         sfx=[("boom", 0.0, 0.5), ("sting", 0.2, 0.35)]),
    dict(at="o espião não pode mais tocar", bg=ilha_fabrica("night"), actors=[A("espiao_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=label("O ESPIÃO", 300, 150, AZ) + label("versão animada do Filme em Minutos", 1840, 34, BR),
         fg_delay=0.0, cam="in", sfx=[("heartbeat", 0.0, 0.45)]),
    dict(at="na própria filha.", bg=ilha_fabrica("night"), actors=[A("filha_azul_c", "encantado", 540, 1500, 1.7, anim="pula")], fg=label("A FILHA", 300, 160, AM) + heart(860, 700, 1.2), fg_delay=0.1,
         cam="dolly", sfx=[("harpa", 0.0, 0.35), ("pop", 0.4, 0.3)]),
    dict(at="Se encostar nela,", bg=ilha_fabrica("night"), actors=[A("espiao_c", "pensativo", 320, s=1.4, pose="reach"), A("filha_azul_c", "confuso", 790, s=1.4, flip=True), ROBOS(320, 900, .5)],
         fg=stamp("PERIGO", VM, 540, 460, 120, -8), fg_delay=0.4, cam="pan_r", sfx=[("riser", 0.0, 0.35), ("carimbo", 0.5, 0.4)]),
    dict(at="ela morre.", bg=ilha_fabrica("night"), actors=[A("espiao_c", "gritando", 540, 1500, 1.7, anim="panico")], fg=label("ELA MORRE", 360, 140, VM), fg_delay=0.1, cam="punch", shake=True, tint="night",
         sfx=[("timpano", 0.0, 0.45)]),
    # começo: a cidade de pedra
    dict(at="Tudo começa anos antes,", bg=timeline_card([("ANTES", "A CIDADE"), ("+5 ANOS", "A ARMA"), ("FIM", "A ILHA")], 0, AM), actors=[A("espiao_c", "pensativo", 880, 1800, .9, flip=True, pose="think")], fg=stamp("ANOS ANTES", AM, 600, 1380, 90, -6), fg_delay=0.6, cam="zoom_out_fast", trans="whip_v", sfx=[("tick", 0.0, 0.3), ("whoosh", 0.4, 0.35)]),
    dict(at="numa cidade antiga de pedra", bg=cidade_pedra(), actors=[A("espiao_c", "encantado", 330, s=1.3, pose="arms_wide"), A("mae_espia_c", "apaixonado", 760, s=1.3, flip=True)], fg="", cam="pan_l", fx="leaves",
         sfx=[("sino", 0.0, 0.35), ("passarinho", 0.5, 0.3)]),
    dict(at="na Itália.", bg=cidade_pedra(), actors=[], fg=label("ITÁLIA", 330, 170, AM), fg_delay=0.0, cam="up", sfx=[("harpa", 0.0, 0.35)]),
    dict(at="Ele está aposentado", bg=cidade_pedra(), actors=[A("espiao_c", "aliviado", 540, 1500, 1.7, pose="lean")], fg=stamp("APOSENTADO", AZ, 540, 460, 100, -6), fg_delay=0.3, cam="dolly",
         sfx=[("carimbo", 0.3, 0.4)]),
    dict(at="e apaixonado.", bg=cidade_pedra("night"), actors=[A("mae_espia_c", "apaixonado", 330, s=1.4), A("espiao_c", "apaixonado", 760, s=1.4, flip=True)], fg=label("A NAMORADA", 300, 120, VD) + heart(540, 640, 1.6), fg_delay=0.1,
         cam="in", fx="hearts", sfx=[("harpa", 0.0, 0.35), ("sparkle", 0.3, 0.3)]),
    dict(at="Vai visitar o túmulo de um antigo amor,", bg=cemiterio_morro(), actors=[A("espiao_c", "pensativo", 320, s=1.4, pose="think"), pr(tumulo(0, 0, 1.0), 760, 1260, 420, 420, 0.3)],
         fg=label("UM ANTIGO", 300, 130, BR) + label("AMOR", 440, 150, RS), fg_delay=0.4, cam="pan_r", sfx=[("vento", 0.0, 0.35), ("sino", 0.6, 0.3)]),
    dict(at="e o túmulo explode.", bg=cemiterio_morro(), actors=[BOOM(700, 1100, 1.2), A("espiao_c", "apavorado", 260, 1500, 1.3, anim="cai", vel=(-60, 0))], fg=stamp("BUM!", VM, 540, 460, 170, -10), fg_delay=0.1,
         cam="punch", flash=True, shake=True, sfx=[("boom", 0.0, 0.55)]),
    dict(at="Ele acha que a namorada o traiu,", bg=cidade_pedra("night"), actors=[A("espiao_c", "desconfiado", 300, s=1.4, pose="point"), A("mae_espia_c", "suplicante", 780, s=1.4, flip=True, pose="open")],
         fg=stamp("TRAIÇÃO?", VM, 540, 460, 120, 8), fg_delay=0.5, cam="orbit", sfx=[("duvida", 0.0, 0.35), ("carimbo", 0.5, 0.4)]),
    dict(at="coloca ela num trem", bg=estacao_trem(), actors=[A("mae_espia_c", "gritando", 700, s=1.4, flip=True, expr2="suplicante"), A("espiao_c", "furioso", 280, s=1.4, pose="cross")], fg=say(700, 520, "ESPERA!", 380, 140, 60), fg_delay=0.3,
         cam="pan_l", sfx=[("apito", 0.0, 0.4)]),
    dict(at="e desaparece.", bg=estacao_trem(), actors=[A("espiao_c", "entediado", 540, 1500, 1.5, vel=(-520, 0))], fg=label("SUMIU", 330, 170, BR), fg_delay=0.3, cam="zoom_out_fast", fx="dust",
         sfx=[("passos", 0.0, 0.35), ("whoosh", 0.5, 0.35)]),
    # a arma
    dict(at="Cinco anos depois,", bg=contador_card("5", "ANOS DEPOIS", cor=AM), actors=[], fg="", cam="punch", trans="glitch", sfx=[("glitch", 0.0, 0.4), ("tick", 0.4, 0.3)]),
    dict(at="roubam uma arma nova de um laboratório:", bg=laboratorio(), actors=[A("cientista", "apavorado", 300, s=1.4, pose="scared"), ROBOS(780, 900, .6, VD)], fg=stamp("ROUBADA", VM, 700, 1300, 110, 8), fg_delay=0.6,
         cam="dolly", tint="night", sfx=[("despertador", 0.0, 0.35), ("carimbo", 0.6, 0.4)]),
    dict(at="robôs minúsculos,", bg=laboratorio(), actors=[ROBOS(540, 900, 1.3)], fg=label("ROBÔS", 320, 160, AZ), fg_delay=0.1, cam="in", sfx=[("glitch", 0.0, 0.35), ("click", 0.3, 0.3)]),
    dict(at="menores que um grão de areia,", bg=antes_depois_card("GRÃO", "ROBÔ", c1=AM, c2=AZ), actors=[ROBOS(760, 1400, .35)], fg=stamp("MINÚSCULO", AZ, 540, 960, 100, -8), fg_delay=0.7, cam="punch", sfx=[("pop", 0.0, 0.35), ("sparkle", 0.5, 0.3)]),
    dict(at="que matam só quem tem um certo DNA.", bg=laboratorio(), actors=[A("cientista", "gritando", 540, 2050, 2.6, no_gesture=True), ROBOS(540, 600, .7, VM)], fg=label("DNA", 300, 190, VM), fg_delay=0.6,
         cam="orbit", sfx=[("sting", 0.0, 0.4)]),
    dict(at="E o número de agente dele", bg=contador_card("???", "O NÚMERO DELE", cor=AZ), actors=[A("espiao_c", "confuso", 880, 1800, 0.9, flip=True, pose="shrug")], fg=stamp("PERDEU", VM, 540, 1380, 120, -8), fg_delay=0.9, cam="in",
         sfx=[("rufo", 0.0, 0.35)]),
    dict(at="já foi dado a uma nova espiã.", bg=laboratorio(), actors=[A("espia_nova_c", "convencido", 560, s=1.6, pose="hips")], fg=label("A NOVA", 300, 150, BR) + label("ESPIÃ", 450, 150, VM), fg_delay=0.1,
         cam="up", sfx=[("ding", 0.0, 0.4), ("badumtss", 0.5, 0.3)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem.", musica="01_suspense_pulsante", bg=ilha_fabrica("night"), actors=[A("espiao_c", "apavorado", 540, 2050, 2.6, no_gesture=True, expr2="furioso")], fg=label("O PIOR...", 300, 160, VM),
         fg_delay=0.2, cam="zoom_out_fast", flash=True, trans="glitch", sfx=[("trovao", 0.0, 0.45), ("susto", 0.4, 0.3)]),
    dict(at="Ele reencontra a ex", bg=cidade_pedra("night"), actors=[A("espiao_c", "envergonhado", 300, s=1.4, pose="shy"), A("mae_espia_c", "desconfiado", 780, s=1.4, flip=True, pose="cross")], fg=label("A EX", 300, 170, VD),
         fg_delay=0.1, cam="pan_r", sfx=[("pizz", 0.0, 0.35)]),
    dict(at="e vê uma menina", bg=cidade_pedra("night"), actors=[A("filha_azul_c", "piscadinha", 540, 1500, 1.8, anim="pula")], fg="", cam="in", fx="sparkle", sfx=[("sininhos", 0.0, 0.35)]),
    dict(at="de olhos azuis,", bg=contador_card("", "", cor=AZ), actors=[OLHOS(540, 900, 1.1)], fg=label("OLHOS AZUIS", 1400, 110, AZ), fg_delay=0.3, cam="punch", sfx=[("ding", 0.0, 0.4)]),
    dict(at="iguais aos dele.", bg=versus_card("ELE", "ELA", c1=AZ, c2=AM), actors=[OLHOS(300, 1250, .5), OLHOS(780, 1250, .5)], fg=stamp("IGUAIS", AZ, 540, 1650, 110, -6), fg_delay=0.5, cam="orbit",
         sfx=[("click", 0.0, 0.35), ("carimbo", 0.5, 0.4)]),
    dict(at="A mãe jura", bg=cidade_pedra("night"), actors=[A("mae_espia_c", "convencido", 540, 2050, 2.6, no_gesture=True)], fg=label("A MÃE", 300, 160, VD), fg_delay=0.0, cam="dolly", sfx=[("pop", 0.0, 0.3)]),
    dict(at="que não é filha dele.", bg=cidade_pedra("night"), actors=[A("mae_espia_c", "desconfiado", 320, s=1.4, pose="point"), A("filha_azul_c", "confuso", 780, s=1.3, flip=True)], fg=say(320, 560, "NÃO É SUA!", 440, 140, 56),
         fg_delay=0.1, cam="pan_l", sfx=[("duvida", 0.2, 0.35)]),
    dict(at="É.", bg=contador_card("É", "FILHA DELE", cor=AM), actors=[A("espiao_c", "encantado", 880, 1800, 0.9, flip=True, pose="victory")], fg="", cam="punch", flash=True, shake=True,
         sfx=[("impact", 0.0, 0.5), ("fanfarra", 0.2, 0.3)]),
    # a ilha
    dict(at="Ele vai até a ilha do vilão,", bg=ilha_fabrica(), actors=[A("vilao_ilha_c", "convencido", 540, s=1.7, pose="arms_wide")], fg=label("O VILÃO", 300, 160, VD), fg_delay=0.1, cam="up",
         sfx=[("trovao", 0.0, 0.35), ("risadinha", 0.4, 0.3)]),
    dict(at="uma fábrica escondida de veneno,", bg=ilha_fabrica(), actors=[], fg=label("VENENO", 320, 170, VD) + stamp("SECRETO", VM, 700, 1400, 100, 8), fg_delay=0.2, cam="pan_r", fx="dust",
         sfx=[("vento", 0.0, 0.35), ("carimbo", 0.6, 0.4)]),
    dict(at="e manda mãe e filha embora num barco.", bg=mar_barco(), actors=[BARCO(540, 1150, .9, 140), A("espiao_c", "suplicante", 200, 1700, 1.1, pose="wave")], fg=say(560, 760, "VÃO!", 280, 140, 64), fg_delay=0.3,
         cam="dolly", sfx=[("motor", 0.0, 0.35), ("splash", 0.6, 0.3)]),
    dict(at="Na luta,", bg=sala_portoes(0, True), actors=[A("espiao_c", "furioso", 300, s=1.4, pose="fist_up"), A("vilao_ilha_c", "furioso", 780, s=1.4, flip=True, pose="flex")], fg=stamp("LUTA!", VM, 540, 460, 150, -8),
         fg_delay=0.1, cam="punch", shake=True, fx="speed", sfx=[("impact", 0.0, 0.45), ("whoosh", 0.3, 0.35)]),
    dict(at="é atingido pelos robôs,", bg=sala_portoes(0, True), actors=[A("espiao_c", "apavorado", 540, 1500, 1.7, anim="panico"), ROBOS(540, 900, .9, VM)], fg="", cam="in", flash=True,
         sfx=[("glitch", 0.0, 0.45), ("tontura", 0.4, 0.35)]),
    dict(at="programados com o DNA das duas.", bg=versus_card("A MÃE", "A FILHA", c1=VD, c2=AM), actors=[ROBOS(540, 960, .6, VM)], fg=label("DNA", 1650, 160, VM), fg_delay=0.5, cam="orbit",
         sfx=[("click", 0.0, 0.35), ("sting", 0.6, 0.35)]),
    # o fim
    dict(at="Ele nunca mais vai poder", musica="10_triste", bg=mar_barco("night"), actors=[A("espiao_c", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg=label("NUNCA MAIS", 300, 140, BR), fg_delay=0.2, cam="dolly",
         auto_sfx=False, sfx=[("sino", 0.0, 0.3)]),
    dict(at="abraçar a família.", bg=mar_barco("night"), actors=[A("mae_espia_c", "suplicante", 330, s=1.3, pose="arms_wide"), A("filha_azul_c", "suplicante", 640, 1500, 1.1, pose="reach"), A("espiao_c", "suplicante", 900, s=1.2, flip=True)],
         fg=heart(540, 600, 1.4), fg_delay=0.4, cam="pan_l", fx="fireflies", auto_sfx=False, sfx=[("harpa", 0.0, 0.3)]),
    dict(at="Então fica,", bg=ilha_fabrica(), actors=[A("espiao_c", "orgulhoso", 540, 1500, 1.7, pose="salute")], fg=label("ELE FICA", 330, 160, AZ), fg_delay=0.2, cam="up", sfx=[("timpano", 0.0, 0.35)]),
    dict(at="abre os portões", bg=sala_portoes(0.8), actors=[A("espiao_c", "furioso", 540, 1500, 1.5, pose="both_up")], fg=stamp("ABERTO", VD, 540, 1700, 110, -6), fg_delay=0.4, cam="zoom_out_fast",
         sfx=[("motor", 0.0, 0.4), ("carimbo", 0.5, 0.35)]),
    dict(at="e espera os mísseis.", bg=ceu_misseis(), actors=[MISSIL(-420, -1000, .8), MISSIL(-60, -1250, .7), A("espiao_c", "aliviado", 760, 1500, 1.1, flip=True)], fg=label("MÍSSEIS", 300, 160, VM), fg_delay=0.2,
         cam="down", shake=True, sfx=[("whoosh", 0.0, 0.45), ("trovao", 0.6, 0.4)]),
    dict(at="Pelo rádio,", bg=mar_barco(), actors=[RADIO(540, 900, 1.2)], fg="", cam="in", sfx=[("click", 0.0, 0.35), ("telefone", 0.3, 0.25)]),
    dict(at="diz que ela tem todo o tempo do mundo.", bg=mar_barco(), actors=[A("mae_espia_c", "suplicante", 330, s=1.4), RADIO(800, 1100, .6)], fg=say(560, 520, "TODO O TEMPO DO MUNDO", 700, 140, 50), fg_delay=0.5,
         cam="dolly", tint="night", auto_sfx=False, sfx=[("harpa", 0.2, 0.3)]),
    # FINAL — descubra qual é
    dict(at="E aí,", bg=contador_card("?", "", cor=VM), actors=[A("filha_azul_c", "pensativo", 820, 1500, 1.0, flip=True, pose="think")], fg="", cam="punch", flash=True, trans="flash", sfx=[("rufo", 0.0, 0.4)]),
    dict(at="descobriu qual é o filme?", bg=ilha_fabrica("night"), actors=[A("espiao_c", "piscadinha", 540, 2050, 2.6, no_gesture=True)], fg=label("QUAL É", 300, 170, AM) + label("O FILME?", 470, 170, VM), fg_delay=0.1,
         cam="orbit", fx="sparkle", sfx=[("duvida", 0.0, 0.35), ("ding", 0.5, 0.35)]),
]
