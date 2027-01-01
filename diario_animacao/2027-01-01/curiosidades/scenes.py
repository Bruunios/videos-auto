import math
from scene_base import *
from bg5 import stamp
from bg10 import say, broken_heart
from bg28 import contador_card, versus_card, lista_card, escritorio
from bg36 import telhado_voando
from bg45 import nuvem_tempestade
from bg46 import curitiba_tempestade, rua_destruida, tornado, placa_alerta

LOOK = "vivo"
AM, VM, VD, AZ, RS, LJ, RX, BR, AG = "#ffd23a", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ab0", "#ff8a1e", "#b07aff", "#f8f4ec", "#2ad0b0"

# fichas: morador = gui (fone verde) | meteorologista = meteorologista_c (capa de chuva AMARELA, óculos) | vizinha = dona_cida
# tornado = funil cinza com destroços | carros = car_p vermelho e azul
TOR = lambda cx, cy, s=1.0, vx=0: B(lambda t: tornado(vx * t, 0, s, t=t), cx, cy, w=int(900 * s) + int(abs(vx) * 3), h=int(1400 * s))
CARV = lambda cx, cy, s=1.0, c="#e5484d", vx=260, vy=-120: B(lambda t: car_p(vx * t - vx * .6, vy * t + 30 * math.sin(t * 5), s, c=c, rot=t * 160 - 40, giro=t * 900), cx, cy, w=int(700 * s) + int(abs(vx) * 2), h=int(420 * s) + int(abs(vy) * 2))
TEL = lambda cx, cy, s=1.0, vx=300: B(lambda t: telhado_voando(vx * t - vx * .6, -60 * t, s, rot=t * 220), cx, cy, w=int(600 * s) + int(abs(vx) * 2), h=int(500 * s))
NUV = lambda cx, cy, s=1.0: B(lambda t: nuvem_tempestade(0, 0, s, t=t), cx, cy, w=int(800 * s), h=int(420 * s))
ALE = lambda cx, cy, s=1.0: B(lambda t: placa_alerta(0, -20, s, t=t), cx, cy, w=int(400 * s), h=int(480 * s))
GALHOS = lambda cx, cy, s=1.0: B(lambda t: "".join(f'<g transform="translate({(k * 170 - 250) + 240 * t:.0f},{(k % 2) * 90 - 60 * t:.0f}) rotate({t * 300 + k * 50:.0f})"><path d="M-70,0 L70,0 M0,0 L40,-40 M-20,0 L-50,-36" stroke="#6a4a2a" stroke-width="16" stroke-linecap="round"/><ellipse cx="50" cy="-46" rx="30" ry="20" fill="#4a8a3a" stroke="#221c22" stroke-width="5"/></g>' for k in range(4)), cx, cy, w=int(1000 * s), h=int(420 * s))
PLACA = lambda cx, cy, s=1.0: B(lambda t: f'<g transform="translate({-200 + 320 * t:.0f},{-40 * t:.0f}) rotate({t * 260:.0f}) scale({s})"><rect x="-120" y="-70" width="240" height="140" rx="12" fill="#2a8a4a" stroke="#221c22" stroke-width="8"/><text x="0" y="18" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="56" fill="#fff">PARE</text></g>', cx, cy, w=int(900 * s), h=int(420 * s))

SCENES = [
    # GANCHO — carros voando sobre Curitiba
    dict(at="Carros voando", musica="04_e_se_futurista", bg=curitiba_tempestade(1), actors=[TOR(540, 1000, 1.0), CARV(380, 760, .8), CARV(760, 560, .6, "#3a7ad8", -200, -80)],
         fg=label("E SE...?", 300, 170, AM), fg_delay=0, fg_enter=False, cam="punch", flash=True, shake=True, trans="cut", sfx=[("vento", 0.0, 0.5), ("buzina", 0.2, 0.35)]),
    dict(at="por cima dos telhados", bg=curitiba_tempestade(1), actors=[TEL(540, 900, 1.1, 400), CARV(540, 600, .7, "#f2c94c", 300, -60)], fg=label("TELHADOS", 280, 150, LJ), fg_delay=0.1, cam="up", fx="rain", sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="de Curitiba.", bg=curitiba_tempestade(1), actors=[TEL(540, 700, .9), A("gui", "apavorado", 540, 1500, 1.3, anim="panico")],
         fg=label("CURITIBA", 280, 150, BR) + label("versão animada do ImaginaSó", 1840, 34, BR), fg_delay=0.1, cam="pan_r", fx="rain", sfx=[("whoosh", 0.0, 0.4), ("susto", 0.5, 0.3)]),
    dict(at="E se um tornado", bg=curitiba_tempestade(1), actors=[TOR(540, 1100, 1.1)], fg=label("E SE UM", 280, 140, BR) + label("TORNADO?", 430, 150, AM), fg_delay=0.1, cam="punch", fx="rain", sfx=[("vento", 0.0, 0.45)]),
    dict(at="atingisse a cidade?", bg=curitiba_tempestade(1), actors=[TOR(300, 1200, .8, 250), A("dona_cida", "gritando", 780, 1500, 1.2, flip=True, anim="panico")], fg=stamp("CIDADE", VM, 540, 500, 120, 6), fg_delay=0.1, cam="up",
         fx="rain", sfx=[("vento", 0.0, 0.45), ("trovao", 0.6, 0.3)]),
    dict(at="É só uma hipótese.", bg=curitiba_tempestade(0), actors=[A("meteorologista_c", "piscadinha", 540, 1500, 1.45, pose="point")], fg=stamp("HIPÓTESE", AZ, 540, 520, 130, -6), fg_delay=0.2,
         cam="zoom_out_fast", sfx=[("carimbo", 0.2, 0.35)]),
    dict(at="Mas o sul do Brasil é considerado", bg=curitiba_tempestade(0), actors=[A("meteorologista_c", "pensativo", 540, 2050, 2.6, no_gesture=True)], fg=label("SUL DO", 280, 150, BR) + label("BRASIL", 430, 150, VD),
         fg_delay=0.1, cam="in", sfx=[("pop", 0.0, 0.3)]),
    dict(at="a segunda região do planeta", bg=contador_card("2º", "NO PLANETA", cor=AM), actors=[A("meteorologista_c", "orgulhoso", 260, 1720, .7, anim="pula"), propP(stamp("SUL DO BR", VD, 0, 0, 90, -6), 540, 1450, 760, 300, "float", t_in=0.5)], fg="", cam="in", sfx=[("tick", 0.0, 0.3)]),
    dict(at="mais propícia a tornados,", bg=contador_card("2º", "EM TORNADOS", cor=LJ), actors=[A("gui", "apavorado", 820, 1720, .7, flip=True, anim="panico"), TOR(260, 1700, .25), propP(stamp("SEGUNDO!", VM, 0, 0, 100, 6), 540, 1450, 760, 300, "float", t_in=0.6)], fg="", cam="punch", trans="flash",
         sfx=[("tick", 0.0, 0.3), ("ding", 0.7, 0.35)]),
    dict(at="atrás só dos Estados Unidos.", bg=versus_card("EUA", "SUL BR", c1=AZ, c2=VD, sub1="1º LUGAR", sub2="2º LUGAR"), actors=[TOR(280, 1250, .35), TOR(800, 700, .3), propP(stamp("SÓ ATRÁS", AM, 0, 0, 90, -4), 540, 1600, 760, 300, "float", t_in=0.7)], fg="", cam="in", sfx=[("impact", 0.0, 0.35), ("whoosh", 0.5, 0.3)]),
    dict(at="Existe um corredor de tornados", bg=curitiba_tempestade(0), actors=[A("meteorologista_c", "convencido", 330, 1500, 1.3, pose="point"), TOR(780, 1350, .35)], fg=label("CORREDOR", 280, 150, LJ),
         fg_delay=0.1, cam="dolly", sfx=[("vento", 0.0, 0.35)]),
    dict(at="entre o Paraná e o Rio Grande do Sul.", bg=lista_card("CORREDOR", ["PARANÁ", "SANTA CATARINA", "RIO GRANDE DO SUL"], ativo=2, cor=LJ), actors=[], fg="", cam="pan_l",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.6, 0.3), ("ding", 1.2, 0.3)]),
    # imagina
    dict(at="Agora imagina:", bg=curitiba_tempestade(0), actors=[A("gui", "desconfiado", 540, 2050, 2.6, no_gesture=True)], fg=label("IMAGINA", 280, 160, AM), fg_delay=0.1, cam="punch", trans="whip_v",
         sfx=[("sting", 0.0, 0.35)]),
    dict(at="o céu escurece de repente.", bg=curitiba_tempestade(1), actors=[A("gui", "apavorado", 330, 1500, 1.25, pose="scared"), A("dona_cida", "confuso", 780, 1500, 1.2, flip=True, pose="think")],
         fg=stamp("ESCURECEU", RX, 540, 520, 110, -6), fg_delay=0.3, cam="up", tint="night", sfx=[("trovao", 0.0, 0.45)]),
    dict(at="Uma nuvem em forma de funil", bg=curitiba_tempestade(1), actors=[NUV(540, 420, 1.3), B(lambda t: tornado(0, 0, .3 + .2 * min(1, t), t=t, destrocos=False), 540, 1000, w=500, h=900)],
         fg=label("FUNIL", 280, 160, BR), fg_delay=0.1, cam="in", fx="rain", sfx=[("vento", 0.0, 0.4)]),
    dict(at="desce até o chão.", bg=curitiba_tempestade(1), actors=[TOR(540, 1250, .9)], fg=stamp("TOCOU!", VM, 540, 420, 130, 8), fg_delay=0.3, cam="zoom_out_fast", shake=True,
         sfx=[("boom", 0.2, 0.4), ("vento", 0.0, 0.4)]),
    dict(at="O barulho parece um trem", bg=curitiba_tempestade(1), actors=[A("gui", "gritando", 540, 2050, 2.6, no_gesture=True)], fg=say(540, 520, "VRUUUUM!", 440, 130, 64), fg_delay=0.1, cam="punch",
         shake=True, sfx=[("motor", 0.0, 0.4), ("vento", 0.3, 0.4)]),
    dict(at="passando do lado.", bg=curitiba_tempestade(1), actors=[TOR(300, 1250, .6, 300), A("gui", "apavorado", 800, 1500, 1.2, flip=True, anim="corre", vel=(160, 0))], fg=label("DO LADO", 280, 150, AM),
         fg_delay=0.1, cam="pan_r", fx="rain", sfx=[("whoosh", 0.0, 0.4), ("passos", 0.3, 0.3)]),
    dict(at="Telhas,", bg=curitiba_tempestade(1), actors=[TEL(540, 900, 1.2, 400)], fg=label("TELHAS", 280, 160, LJ), fg_delay=0.1, cam="in", sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="placas e galhos", bg=curitiba_tempestade(1), actors=[PLACA(540, 800, 1.0), GALHOS(540, 1150, 1.0)], fg=label("PLACAS", 280, 140, VD) + label("GALHOS", 430, 140, BR), fg_delay=0.1, cam="orbit",
         fx="leaves", sfx=[("whoosh", 0.0, 0.35), ("swoosh_down", 0.5, 0.3)]),
    dict(at="viram projéteis.", bg=curitiba_tempestade(1), actors=[TEL(400, 800, .8, 500), GALHOS(540, 1100, 1.1), A("gui", "apavorado", 760, 1500, 1.1, flip=True, pose="scared")],
         fg=stamp("PROJÉTEIS", VM, 540, 480, 110, -6), fg_delay=0.2, cam="punch", shake=True, sfx=[("impact", 0.2, 0.4), ("queda", 0.6, 0.3)]),
    # RE-GANCHO — aconteceu de verdade
    dict(at="Mas o pior ainda vem.", musica="10_sombrio", bg=rua_destruida(), actors=[A("gui", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg=label("O PIOR", 280, 160, VM) + label("AINDA VEM", 430, 120, BR),
         fg_delay=0.1, cam="punch", trans="glitch", flash=True, sfx=[("sting", 0.0, 0.45)]),
    dict(at="Isso já aconteceu aqui.", bg=rua_destruida(), actors=[A("meteorologista_c", "pensativo", 540, 1500, 1.4, pose="lean")], fg=stamp("REAL", VM, 540, 520, 160, -8), fg_delay=0.2, cam="dolly",
         sfx=[("carimbo", 0.2, 0.4)]),
    dict(at="Em novembro de dois mil e vinte e cinco,", bg=contador_card("2025", "NOVEMBRO", cor=AZ), actors=[A("meteorologista_c", "pensativo", 820, 1720, .7, flip=True, expr2="apavorado"), propP(stamp("PARANÁ", VD, 0, 0, 100, -6), 540, 1450, 760, 300, "float", t_in=0.7), propP(stamp("TORNADO", VM, 0, 0, 100, 5), 540, 420, 760, 300, "float", t_in=1.3)], fg="", cam="in", trans="flash",
         sfx=[("tick", 0.0, 0.3), ("ding", 0.8, 0.3)]),
    dict(at="um tornado atingiu", bg=rua_destruida(), actors=[TOR(540, 1250, .8, 150)], fg=stamp("TORNADO", VM, 540, 480, 120, -6), fg_delay=0.2, cam="zoom_out_fast", shake=True, sfx=[("vento", 0.0, 0.45), ("impact", 0.3, 0.3)]),
    dict(at="Rio Bonito do Iguaçu,", bg=rua_destruida(), actors=[TOR(860, 1250, .45)], fg=label("RIO BONITO", 280, 130, BR) + label("DO IGUAÇU", 420, 120, AM), fg_delay=0.1, cam="pan_r",
         sfx=[("vento", 0.0, 0.4), ("trovao", 0.5, 0.3)]),
    dict(at="no Paraná,", bg=rua_destruida(), actors=[A("dona_cida", "suplicante", 540, 1500, 1.35, pose="tired")], fg=label("PARANÁ", 280, 160, VD), fg_delay=0.1, cam="in", sfx=[("pop", 0.0, 0.3)]),
    dict(at="com ventos de até", bg=rua_destruida(), actors=[A("gui", "apavorado", 540, 1500, 1.3, anim="panico", ang=-8), TEL(540, 700, .7, 500)], fg=label("VENTOS", 280, 160, AZ), fg_delay=0.1, cam="pan_r", fx="leaves", sfx=[("vento", 0.0, 0.45)]),
    dict(at="duzentos e cinquenta quilômetros por hora.", bg=contador_card("250", "KM/H", cor=VM), actors=[TEL(540, 1500, .6, 500), propP(stamp("VENTO!", AZ, 0, 0, 110, -6), 540, 420, 760, 300, "float", t_in=0.6), A("gui", "apavorado", 820, 1760, .6, flip=True, anim="panico")], fg="", cam="punch", shake=True,
         sfx=[("vento", 0.0, 0.45), ("ding", 1.2, 0.3)]),
    dict(at="Ele destruiu noventa por cento das casas", bg=contador_card("90%", "DAS CASAS", cor=LJ), actors=[A("gui", "apavorado", 820, 1720, .7, flip=True, anim="cai"), TEL(300, 1500, .5, 400), propP(stamp("DESTRUÍDAS", VM, 0, 0, 90, 6), 540, 420, 760, 300, "float", t_in=0.7), propP(stamp("9 EM 10", AM, 0, 0, 90, -6), 540, 1450, 760, 300, "float", t_in=1.5)], fg="", cam="in",
         sfx=[("queda", 0.0, 0.35), ("ding", 0.9, 0.3)]),
    dict(at="e comércios da cidade,", bg=rua_destruida(), actors=[A("gui", "suplicante", 330, 1500, 1.2, pose="tired"), A("dona_cida", "pensativo", 780, 1500, 1.15, flip=True)],
         fg=label("DESTRUÍDA", 280, 140, BR), fg_delay=0.1, cam="pan_l", fx="dust", sfx=[("vento", 0.0, 0.3)]),
    dict(at="e seis pessoas morreram.", bg=rua_destruida(), actors=[A("meteorologista_c", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg=label("6 VIDAS", 300, 150, BR) + broken_heart(860, 760, .9), fg_delay=0.2,
         cam="in", tint="gray", auto_sfx=False, sfx=[("heartbeat", 0.0, 0.3)]),
    dict(at="O Simepar não registrava", bg=escritorio(), actors=[A("meteorologista_c", "pensativo", 540, 2050, 2.6, no_gesture=True)], fg=label("OS REGISTROS", 280, 120, BR), fg_delay=0.1, cam="in", sfx=[("click", 0.0, 0.3)]),
    dict(at="um tornado tão forte", bg=escritorio(), actors=[A("meteorologista_c", "desconfiado", 540, 1500, 1.4, pose="count")], fg=label("TÃO FORTE", 280, 140, AM), fg_delay=0.1,
         cam="orbit", sfx=[("click", 0.0, 0.3), ("telefone", 0.6, 0.25)]),
    dict(at="no estado fazia trinta e dois anos.", bg=contador_card("32", "ANOS", cor=RX), actors=[A("meteorologista_c", "apavorado", 820, 1720, .7, flip=True, anim="pula"), propP(stamp("TÃO FORTE", AM, 0, 0, 110, -6), 540, 420, 760, 300, "float", t_in=0.6), propP(stamp("NO PARANÁ", VD, 0, 0, 90, 5), 540, 1450, 760, 300, "float", t_in=1.4)], fg="", cam="punch",
         sfx=[("tick", 0.0, 0.3), ("timpano", 0.7, 0.35)]),
    # o que fazer
    dict(at="No alerta,", musica="03_ciencia_ukulele", bg=sala_estar(), actors=[ALE(540, 700, 1.2), A("gui", "apavorado", 540, 1500, 1.3, pose="scared")], fg="", cam="punch", trans="zoom",
         sfx=[("despertador", 0.0, 0.35)]),
    dict(at="fique longe das janelas,", bg=sala_estar(), actors=[A("gui", "desconfiado", 700, 1500, 1.3, anim="corre", vel=(-200, 0))], fg=label("LONGE DAS", 280, 130, BR) + label("JANELAS", 420, 150, AZ), fg_delay=0.1,
         cam="pan_l", sfx=[("passos", 0.0, 0.35)]),
    dict(at="no cômodo mais protegido.", bg=quarto(), actors=[A("gui", "aliviado", 540, 1500, 1.4, pose="shy")], fg=stamp("PROTEGIDO", VD, 540, 520, 110, -6), fg_delay=0.2, cam="in",
         sfx=[("carimbo", 0.2, 0.35)]),
    dict(at="E você:", bg=curitiba_tempestade(0), actors=[A("gui", "convencido", 540, 2050, 2.6, no_gesture=True)], fg=label("E VOCÊ?", 300, 160, AM), fg_delay=0.1, cam="punch", sfx=[("ding", 0.0, 0.35)]),
    dict(at="se esconderia no banheiro, ou fugiria de carro?", bg=versus_card("BANHEIRO", "CARRO", c1=AZ, c2=LJ), actors=[A("gui", "pensativo", 540, 1720, .8, pose="think")], fg="", cam="in",
         sfx=[("whoosh", 0.0, 0.3), ("duvida", 0.9, 0.35)]),
    dict(at="Porque um dia podem ser", bg=curitiba_tempestade(1), actors=[TOR(540, 1150, .8), A("gui", "apavorado", 540, 1500, 1.1, pose="scared")], fg="", cam="zoom_out_fast", fx="rain",
         sfx=[("trovao", 0.0, 0.4)]),
    dict(at="carros voando por cima", bg=curitiba_tempestade(1), actors=[TEL(540, 900, 1.0, 400), CARV(540, 600, .7, "#f2c94c", 300, -60)], fg="", cam="up", fx="rain", sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="dos telhados de Curitiba.", bg=curitiba_tempestade(1), actors=[TOR(540, 1000, 1.0), CARV(380, 760, .8), CARV(760, 560, .6, "#3a7ad8", -200, -80)],
         fg=label("E SE...?", 300, 170, AM), fg_delay=0.1, cam="punch", shake=True, sfx=[("vento", 0.0, 0.45), ("buzina", 0.3, 0.3)]),
]
