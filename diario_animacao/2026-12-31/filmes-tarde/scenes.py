import math
from scene_base import *
from bg5 import stamp
from bg10 import say, broken_heart, icon_angry
from bg28 import contador_card, versus_card, lista_card, timeline_card
from comidas import hamburguer, pizza
from bg45 import espaco
from bg28 import floresta_magica
from bg45 import (penhasco, campo_batalha, cabana_nascer, pedra, seis_pedras, luva, machado, poeira, PEDRAS)

LOOK = "frio"
AM, VM, VD, AZ, RS, LJ, RX, BR, VA = "#ffd23a", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ab0", "#ff8a1e", "#b07aff", "#f8f4ec", "#2ad0b0"

# fichas (versão NOSSA, iguais do início ao fim e às do vídeo de 21/12):
# gigante = titan_c (pele verde-acinzentada, careca, roupa vinho, corpo largo) | filha adotiva = filha_adotiva_c (pele azul-petróleo, FAIXA dourada)
# feiticeiro = feiticeiro_c (cachecol vinho) | androide = androide_c (pele coral, pedra amarela no peito) | namorada = namorada_c (ruiva, jaqueta preta e vermelha)
# deus do trovão = trovao_c (cabelo branco longo, armadura azul) | garoto mais novo = garoto_time_c (moletom vermelho/azul, fones)
# luva NOSSA = prata com faixa verde-água
SELO = stamp("QUAL É O FILME?", VM, 540, 1820, 62, -4)


def PO(cx, cy, s=1.0, c="#5a4a3a", seed=2, w=1000, h=1000):
    return B(lambda t: poeira(-220, 380, s * 1.5, t, c, seed), cx, cy, w=w, h=h)


def LU(cx, cy, s=1.0, n=6, estalo=False):
    return B(lambda t: luva(0, 60, s, t, n, estalo), cx, cy, w=int(760 * s), h=int(900 * s))


def SP(cx, cy, s=1.0, n=6):
    return B(lambda t: seis_pedras(0, 0, s, t, n), cx, cy, w=int(760 * s), h=int(760 * s))


def PD(cx, cy, s=1.0, c=AM):
    return B(lambda t: pedra(0, 0, s, c, t), cx, cy, w=int(300 * s), h=int(300 * s))


SCENES = [
    # GANCHO — o mais estranho: os heróis virando pó e o vilão sorrindo
    dict(at="Nesse universo,", musica="01_suspense_pulsante", bg=campo_batalha(), actors=[PO(330, 1150, .85, "#8a5a4a", 3), PO(1010, 1150, .85, "#4a5a8a", 5), A("titan_c", "convencido", 540, 1540, 1.55, pose="hips")],
         fg=label("O VILÃO", 260, 150, VM) + label("VENCE", 420, 170, AM) + SELO, fg_delay=0, fg_enter=False, cam="punch", flash=True, trans="cut", sfx=[("boom", 0.0, 0.5), ("vento", 0.2, 0.35)]),
    dict(at="o vilão vence", bg=campo_batalha(), actors=[A("titan_c", "gargalhada", 540, 2050, 2.6, no_gesture=True)], fg=stamp("VENCEU", VM, 540, 520, 140, -8) + label("versão animada do Filme em Minutos", 1840, 34, BR),
         fg_delay=0.1, cam="zoom_out_fast", trans="whip_v", sfx=[("carimbo", 0.1, 0.4)]),
    dict(at="no final.", bg=campo_batalha(), actors=[PO(540, 1150, 1.2, "#7a6a5a", 7)], fg=label("NO FINAL", 300, 150, BR), fg_delay=0.05, cam="orbit", tint="gray", sfx=[("vento", 0.0, 0.4)]),
    dict(at="E ninguém consegue impedir.", bg=campo_batalha(), actors=[A("trovao_c", "apavorado", 300, 1500, 1.15, anim="panico"), A("garoto_time_c", "gritando", 780, 1500, 1.05, flip=True, anim="panico")],
         fg=stamp("NINGUÉM", VM, 540, 520, 120, 6), fg_delay=0.2, cam="pan_r", shake=True, sfx=[("susto", 0.0, 0.35), ("carimbo", 0.3, 0.3)]),
    # o plano
    dict(at="Um gigante", bg=espaco(), actors=[A("titan_c", "desconfiado", 540, 1540, 1.8, pose="hips")], fg=label("O GIGANTE", 300, 150, LJ), fg_delay=0.1, cam="up", shake=True,
         sfx=[("passos", 0.0, 0.45), ("impact", 0.4, 0.35)]),
    dict(at="quer juntar seis pedras mágicas.", bg=espaco(), actors=[SP(540, 1000, 1.2)], fg=label("6 PEDRAS", 300, 160, AM), fg_delay=0.1, cam="orbit", fx="sparkle", sfx=[("magia", 0.0, 0.45), ("sparkle", 0.6, 0.3)]),
    dict(at="Cada uma controla algo:", bg=lista_card("CADA PEDRA", ["ESPAÇO", "TEMPO", "MENTE"], 3, AZ), actors=[PD(860, 1700, .8, PEDRAS[0])], fg="", cam="in",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.4, 0.3), ("tick", 0.8, 0.3)]),
    dict(at="espaço, tempo, mente,", bg=espaco(), actors=[PD(220, 900, 1.0, PEDRAS[0]), PD(540, 1000, 1.0, PEDRAS[4]), PD(860, 900, 1.0, PEDRAS[2])], fg=label("ESPAÇO", 1250, 90, AZ) + label("TEMPO", 1350, 90, VD) + label("MENTE", 1450, 90, AM),
         fg_delay=0.1, cam="pan_r", sfx=[("ding", 0.0, 0.3), ("ding", 0.4, 0.3), ("ding", 0.8, 0.3)]),
    dict(at="alma, realidade e poder.", bg=espaco(), actors=[PD(220, 900, 1.0, PEDRAS[3]), PD(540, 1000, 1.0, PEDRAS[1]), PD(860, 900, 1.0, PEDRAS[5])], fg=label("ALMA", 1250, 90, LJ) + label("REALIDADE", 1350, 90, VM) + label("PODER", 1450, 90, RX),
         fg_delay=0.1, cam="pan_l", sfx=[("ding", 0.0, 0.3), ("ding", 0.4, 0.3), ("ding", 0.8, 0.3)]),
    dict(at="Com as seis numa luva,", bg=espaco(), actors=[LU(540, 1050, 1.1)], fg=label("A LUVA", 300, 160, BR), fg_delay=0.1, cam="in", fx="stars", sfx=[("magia", 0.0, 0.4)]),
    dict(at="basta estalar os dedos,", bg=espaco(), actors=[LU(540, 1050, 1.2, 6, True)], fg=stamp("ESTALO!", AM, 540, 420, 140, -8), fg_delay=0.2, cam="punch", flash=True, shake=True,
         sfx=[("impact", 0.1, 0.5), ("boom", 0.2, 0.4)]),
    dict(at="e metade da vida", bg=contador_card("50%", "DA VIDA SOME", cor=VM), actors=[], fg="", cam="zoom_out_fast", sfx=[("swoosh_down", 0.0, 0.35)]),
    dict(at="do universo some.", bg=campo_batalha(), actors=[PO(330, 1150, 1.0, "#5a4a3a", 11), PO(760, 1150, 1.0, "#3a4a6a", 12)], fg=label("SOME!", 300, 170, VM), fg_delay=0.1, cam="pan_r", tint="gray",
         sfx=[("vento", 0.0, 0.4)]),
    dict(at="Ele acha que assim sobra comida pra todo mundo.", bg=campo_batalha(), actors=[A("titan_c", "pensativo", 400, 1500, 1.35, pose="count")], fg=hamburguer(840, 700, .9) + pizza(840, 1000, .7) + say(400, 520, "SOBRA COMIDA", 480, 120, 50),
         fg_delay=0.2, cam="dolly", sfx=[("pop", 0.2, 0.3), ("pop", 0.6, 0.3)]),
    dict(at="Mas ele vai pegando uma por uma.", bg=espaco(), actors=[SP(540, 1000, 1.1, 4), A("titan_c", "orgulhoso", 540, 1720, .8, pose="victory")], fg=label("4 DE 6", 300, 170, AM), fg_delay=0.3, cam="orbit",
         sfx=[("moeda", 0.0, 0.3), ("moeda", 0.4, 0.3), ("moeda", 0.8, 0.3)]),
    # o penhasco
    dict(at="Pra ganhar a pedra da alma,", musica="10_triste", bg=penhasco(), actors=[PD(540, 760, 1.3, PEDRAS[3])], fg=label("A ALMA", 300, 160, LJ), fg_delay=0.1, cam="up", trans="zoom", fx="sparkle",
         sfx=[("vento", 0.0, 0.4), ("magia", 0.5, 0.3)]),
    dict(at="precisa perder quem mais ama.", bg=penhasco(), actors=[A("titan_c", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg=broken_heart(840, 620, 1.3) + label("QUEM AMA", 300, 140, RS), fg_delay=0.3,
         cam="in", auto_sfx=False, sfx=[("sting", 0.2, 0.35)]),
    dict(at="Ele leva a filha adotiva", bg=penhasco(), actors=[A("titan_c", "pensativo", 330, 1500, 1.35), A("filha_adotiva_c", "desconfiado", 780, 1500, 1.15, flip=True, pose="lean")],
         fg=label("A FILHA", 300, 150, VA) + label("ADOTIVA", 450, 120, VA), fg_delay=0.1, cam="pan_r", sfx=[("passos", 0.0, 0.35)]),
    dict(at="até um penhasco.", bg=penhasco(), actors=[A("filha_adotiva_c", "apavorado", 560, 1470, 1.1, pose="scared")], fg=label("O PENHASCO", 300, 130, BR), fg_delay=0.1, cam="zoom_out_fast",
         sfx=[("vento", 0.0, 0.45), ("heartbeat", 0.3, 0.35)]),
    dict(at="E ela cai.", bg=penhasco(), actors=[A("filha_adotiva_c", "apavorado", 800, 1450, 1.0, anim="cai", vel=(0, 450))], fg="", cam="punch", flash=True, tint="night", auto_sfx=False,
         sfx=[("queda", 0.0, 0.4), ("timpano", 0.5, 0.3)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem.", musica="07_investigacao", bg=contador_card("!", "O PIOR AINDA VEM", cor=VM), actors=[A("titan_c", "convencido", 820, 1720, .75, flip=True)], fg="", cam="punch",
         flash=True, trans="glitch", shake=True, sfx=[("trovao", 0.0, 0.45), ("riser", 0.2, 0.3)]),
    dict(at="Um feiticeiro", bg=floresta_magica(), actors=[A("feiticeiro_c", "pensativo", 540, 1540, 1.6, anim="flutua")], fg=label("O FEITICEIRO", 300, 120, RX), fg_delay=0.1, cam="up", fx="sparkle",
         sfx=[("magia", 0.0, 0.4)]),
    dict(at="olha catorze milhões", bg=floresta_magica(), actors=[A("feiticeiro_c", "tonto", 540, 2050, 2.6, no_gesture=True)], fg=label("14 MILHÕES", 300, 120, VD), fg_delay=0.1, cam="punch", fx="stars",
         sfx=[("glitch", 0.0, 0.35)]),
    dict(at="de futuros.", bg=contador_card("14 MI", "DE FUTUROS", cor=VD), actors=[A("feiticeiro_c", "tonto", 820, 1720, .75, flip=True, anim="gira")], fg="", cam="zoom_out_fast",
         fx="stars", sfx=[("glitch", 0.0, 0.35), ("tick", 0.3, 0.3), ("tick", 0.6, 0.3)]),
    dict(at="Só em um", bg=contador_card("1", "SÓ UM DÁ CERTO", cor=AM), actors=[A("feiticeiro_c", "envergonhado", 820, 1720, .75, flip=True, pose="count")], fg="", cam="punch",
         sfx=[("ding", 0.0, 0.4)]),
    dict(at="eles vencem.", bg=floresta_magica(), actors=[A("feiticeiro_c", "aliviado", 380, 1520, 1.2, anim="flutua"), A("trovao_c", "orgulhoso", 800, 1520, 1.1, flip=True, pose="victory")], fg=stamp("VITÓRIA?", VD, 540, 520, 110, -6),
         fg_delay=0.2, cam="dolly", fx="sparkle", sfx=[("sting", 0.0, 0.3), ("carimbo", 0.3, 0.3)]),
    dict(at="Mesmo assim, entrega a pedra do tempo.", bg=versus_card("ELE", "VILÃO", c1=RX, c2=VM), actors=[A("feiticeiro_c", "aliviado", 280, 1700, .9), A("titan_c", "orgulhoso", 800, 1700, .9, flip=True), PD(540, 1300, .9, PEDRAS[4])],
         fg=stamp("ENTREGOU?!", AM, 540, 1150, 90, 6), fg_delay=0.5, cam="dolly", sfx=[("magia", 0.2, 0.35), ("carimbo", 0.5, 0.35)]),
    # a última pedra
    dict(at="A última pedra", bg=espaco(), actors=[PD(540, 950, 1.6, PEDRAS[2])], fg=label("A ÚLTIMA", 300, 160, AM), fg_delay=0.1, cam="in", fx="sparkle", sfx=[("sparkle", 0.0, 0.4)]),
    dict(at="está na testa de um androide.", bg=campo_batalha(), actors=[A("androide_c", "confuso", 540, 2050, 2.6, no_gesture=True), PD(540, 640, .5, PEDRAS[2])], fg=label("O ANDROIDE", 300, 140, VM),
         fg_delay=0.1, cam="punch", sfx=[("click", 0.0, 0.35), ("glitch", 0.3, 0.3)]),
    dict(at="A namorada dele destrói a pedra, chorando.", bg=campo_batalha(), actors=[A("namorada_c", "suplicante", 320, 1500, 1.25, pose="reach"), A("androide_c", "aliviado", 780, 1500, 1.25, flip=True)],
         fg=label("A NAMORADA", 400, 110, VM) + stamp("CRACK!", AM, 640, 760, 100, 8), fg_delay=0.2, cam="pan_l", flash=True, fx="rain", sfx=[("glitch", 0.3, 0.4), ("sting", 0.6, 0.3)]),
    dict(at="O gigante volta o tempo", bg=campo_batalha(), actors=[A("titan_c", "convencido", 540, 1500, 1.5, anim="gira"), PD(860, 700, .8, PEDRAS[4])], fg=label("VOLTA", 300, 170, VD) + label("O TEMPO", 470, 130, VD),
         fg_delay=0.1, cam="orbit", trans="glitch", fx="speed", sfx=[("swoosh_down", 0.0, 0.4), ("tick", 0.4, 0.3)]),
    dict(at="e arranca a pedra de novo.", bg=campo_batalha(), actors=[A("titan_c", "furioso", 540, 2050, 2.6, no_gesture=True), PD(820, 900, .9, PEDRAS[2])], fg=stamp("DE NOVO?!", VM, 540, 520, 120, -8), fg_delay=0.2,
         cam="punch", shake=True, sfx=[("impact", 0.1, 0.45), ("carimbo", 0.3, 0.35)]),
    # o machado
    dict(at="Aí o deus do trovão", bg=campo_batalha(), actors=[A("trovao_c", "furioso", 540, 1540, 1.6, anim="pula"), B(lambda t: machado(0, 0, .9, -30, t), 840, 900, w=700, h=900)],
         fg=label("O DEUS", 280, 150, AZ) + label("DO TROVÃO", 430, 120, AZ), fg_delay=0.1, cam="up", flash=True, trans="flash", sfx=[("trovao", 0.0, 0.5), ("impact", 0.4, 0.35)]),
    dict(at="crava o machado no peito dele.", bg=campo_batalha(), actors=[A("titan_c", "apavorado", 400, 1500, 1.4, pose="scared"), B(lambda t: machado(0, 0, 1.0, 60, t), 700, 1000, w=800, h=900)],
         fg=stamp("NO PEITO!", VM, 540, 480, 110, 6), fg_delay=0.2, cam="punch", shake=True, sfx=[("impact", 0.0, 0.5), ("trovao", 0.2, 0.3)]),
    dict(at="E ele sorri:", bg=campo_batalha(), actors=[A("titan_c", "convencido", 540, 2050, 2.6, no_gesture=True, expr2="rindo")], fg="", cam="in", tint="red", sfx=[("risadinha", 0.2, 0.35)]),
    dict(at="devia ter mirado na cabeça.", bg=campo_batalha(), actors=[A("titan_c", "convencido", 360, 1500, 1.4, pose="point"), A("trovao_c", "apavorado", 820, 1500, 1.2, flip=True)],
         fg=say(540, 560, "DEVIA TER MIRADO NA CABEÇA!", 760, 170, 44), fg_delay=0.1, cam="dolly", sfx=[("sting", 0.3, 0.4)]),
    # o estalo
    dict(at="Estalo.", musica="05_drama_piano", bg=espaco(), actors=[LU(540, 1000, 1.3, 6, True)], fg=stamp("ESTALO", AM, 540, 380, 150, -6), fg_delay=0.0, cam="punch", flash=True, shake=True,
         trans="flash", auto_sfx=False, sfx=[("boom", 0.0, 0.55)]),
    dict(at="Os heróis viram poeira,", bg=campo_batalha(), actors=[PO(260, 1180, 1.0, "#8a6a5a", 13), PO(560, 1180, 1.0, "#5a6a8a", 17), PO(860, 1180, 1.0, "#6a8a6a", 19)], fg=label("POEIRA", 300, 170, BR),
         fg_delay=0.1, cam="pan_r", tint="gray", auto_sfx=False, sfx=[("vento", 0.0, 0.45)]),
    dict(at="um por um.", bg=contador_card("PUF!", "UM POR UM", cor=BR), actors=[PO(540, 1500, .7, "#8a7a6a", 23, 900, 700)], fg="", cam="zoom_out_fast", auto_sfx=False,
         sfx=[("tick", 0.0, 0.3), ("tick", 0.3, 0.3), ("tick", 0.6, 0.3)]),
    dict(at="O garoto mais novo do time sussurra:", bg=campo_batalha(), actors=[A("garoto_time_c", "apavorado", 540, 1540, 1.55, pose="shy")], fg=label("O MAIS NOVO", 300, 130, VM), fg_delay=0.1, cam="in",
         auto_sfx=False, sfx=[("heartbeat", 0.0, 0.4)]),
    dict(at="eu não quero ir.", bg=campo_batalha(), actors=[A("garoto_time_c", "suplicante", 540, 2050, 2.6, no_gesture=True), PO(860, 1400, 1.0, "#c8323a", 29)], fg=say(540, 520, "NÃO QUERO IR", 520, 130, 50),
         fg_delay=0.2, cam="punch", tint="gray", auto_sfx=False, sfx=[("sting", 0.3, 0.3)]),
    # o fim
    dict(at="E o vilão descansa numa cabana,", bg=cabana_nascer(), actors=[A("titan_c", "aliviado", 700, 1500, 1.3, pose="lean")], fg=label("A CABANA", 300, 150, LJ), fg_delay=0.1, cam="pan_l", trans="zoom",
         fx="leaves", sfx=[("passarinho", 0.0, 0.35), ("vento", 0.3, 0.2)]),
    dict(at="vendo o sol nascer.", bg=cabana_nascer(), actors=[A("titan_c", "orgulhoso", 540, 2050, 2.6, no_gesture=True, expr2="aliviado")], fg=label("O SOL", 300, 170, AM), fg_delay=0.1, cam="up",
         sfx=[("harpa", 0.0, 0.35)]),
    # FINAL — descubra qual é
    dict(at="E aí,", bg=contador_card("?", "", cor=VM), actors=[PD(820, 1450, .9, PEDRAS[5])], fg="", cam="punch", flash=True, trans="flash", sfx=[("rufo", 0.0, 0.4)]),
    dict(at="descobriu qual é o filme?", bg=espaco(), actors=[A("titan_c", "desconfiado", 540, 1540, 1.7, pose="point")], fg=label("QUAL É", 300, 170, AM) + label("O FILME?", 470, 170, VM),
         fg_delay=0.1, cam="orbit", fx="sparkle", sfx=[("duvida", 0.0, 0.35), ("ding", 0.5, 0.35)]),
]
