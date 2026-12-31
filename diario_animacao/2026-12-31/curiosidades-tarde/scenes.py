import math
from scene_base import *
from bg5 import stamp
from bg10 import say, broken_heart, icon_angry
from bg28 import contador_card, versus_card, lista_card, timeline_card, mito_verdade_card, fazenda_dia, rua_chuva_neon
from bg33 import arvore, city
from bg35 import cristo_mar
from bg36 import orla_tempestade
from bg42 import fogos, praia_reveillon
from bichos import car_p
from bg45 import (copacabana_tempestade, raio, nuvem_tempestade, termometro, espaco, sala_aula)

LOOK = "neon"
AM, VM, VD, AZ, RS, LJ, RX, BR = "#ffd23a", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ab0", "#ff8a1e", "#b07aff", "#f8f4ec"

# fichas: carla (protagonista: cabelo ruivo ondulado, blusa verde-água) | salva_vidas_c (regata vermelha, boné amarelo, apito)
# gui (cabelo loiro bagunçado) | seu_tonho (o senhor da roça)
SELO = stamp("E SE...?", AM, 540, 1820, 70, -4)


def RA(cx, cy, s=1.0, seed=1, h=900, w=700, hh=1100):
    return B(lambda t: raio(0, -hh / 2 + 20, s, t, seed, h), cx, cy, w=w, h=hh)


def FO(cx, cy, s=1.0, c=AM, seed=1):
    return B(lambda t: fogos(0, 0, s, (t * .8) % 1.2, c, seed), cx, cy, w=int(560 * s), h=int(560 * s))


def NU(cx, cy, s=1.0):
    return B(lambda t: nuvem_tempestade(0, 0, s, t), cx, cy, w=int(760 * s), h=int(360 * s))


def CAR(cx, cy, s=1.3, vx=0, c="#e5484d"):
    return B(lambda t: car_p(-300 + vx * t if vx else 0, 0, s, c, giro=t * 500 if vx else 0), cx, cy, w=1200, h=460)


SCENES = [
    # GANCHO — a consequência mais absurda já acontecendo: raio na areia lotada na virada
    dict(at="Raios caindo", musica="04_e_se_futurista", bg=copacabana_tempestade(), actors=[RA(380, 820, 1.0, 3, 800, 700, 1100), RA(800, 760, .8, 7, 700, 500, 900), A("carla", "apavorado", 640, 1560, 1.2, anim="panico")],
         fg=label("RAIO NA", 300, 150, AM) + label("VIRADA", 460, 170, BR) + SELO, fg_delay=0, fg_enter=False, cam="punch", flash=True, shake=True, trans="cut",
         sfx=[("trovao", 0.0, 0.55), ("susto", 0.2, 0.35)]),
    dict(at="na areia de Copacabana,", bg=copacabana_tempestade(), actors=[RA(540, 760, 1.1, 11, 900, 700, 1100)], fg=label("COPACABANA", 300, 120, AZ) + label("versão animada do ImaginaSó", 1840, 34, BR),
         fg_delay=0.05, cam="zoom_out_fast", trans="whip_v", sfx=[("trovao", 0.1, 0.4), ("chuva", 0.0, 0.3)]),
    dict(at="à meia-noite.", bg=praia_reveillon(), actors=[FO(300, 500, 1.0, AM, 2), FO(780, 420, .9, RS, 4), A("gui", "encantado", 540, 1540, 1.4, anim="pula")], fg=label("00:00", 300, 180, AM), fg_delay=0.05,
         cam="up", fx="confetti", sfx=[("prato", 0.0, 0.35), ("aplauso", 0.2, 0.3)]),
    dict(at="E se uma tempestade de raios", bg=copacabana_tempestade(), actors=[NU(540, 520, 1.3), RA(540, 900, .9, 5, 700, 600, 900)], fg=label("TEMPESTADE", 300, 120, AZ), fg_delay=0.1,
         cam="orbit", flash=True, fx="rain", sfx=[("trovao", 0.0, 0.45)]),
    dict(at="atingisse a virada?", bg=praia_reveillon(), actors=[A("carla", "gritando", 540, 2050, 2.6, no_gesture=True), RA(860, 700, .7, 9, 600, 400, 800)], fg=qm(830, 560, 220), fg_delay=0.2,
         cam="punch", shake=True, sfx=[("trovao", 0.0, 0.4), ("duvida", 0.4, 0.3)]),
    dict(at="É só uma hipótese.", bg=contador_card("?", "SÓ UMA HIPÓTESE", cor=AZ), actors=[A("carla", "pensativo", 820, 1720, .7, flip=True)], fg="", cam="in", sfx=[("pencil", 0.0, 0.35)]),
    # o país dos raios
    dict(at="Mas o Brasil é o país", bg=contador_card("Nº 1", "EM RAIOS NO MUNDO", cor=AM), actors=[A("carla", "orgulhoso", 820, 1720, .7, flip=True, pose="victory")], fg="", cam="punch", trans="zoom",
         sfx=[("fanfarra", 0.0, 0.3), ("ding", 0.4, 0.35)]),
    dict(at="onde mais cai raio no mundo.", bg=city("night"), actors=[RA(300, 800, .9, 13, 800, 500, 1000), RA(780, 760, .9, 17, 800, 500, 1000)], fg=stamp("CAMPEÃO", AM, 540, 520, 120, -8), fg_delay=0.3,
         cam="pan_r", flash=True, sfx=[("trovao", 0.0, 0.45), ("carimbo", 0.4, 0.3)]),
    dict(at="São quase setenta e oito milhões", bg=contador_card("78 MI", "DE RAIOS POR ANO", cor=AZ), actors=[RA(860, 1500, .5, 19, 500, 300, 600)], fg="", cam="zoom_out_fast",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.3, 0.3), ("tick", 0.6, 0.3), ("ding", 0.9, 0.35)]),
    dict(at="por ano,", bg=city("night"), actors=[RA(220, 760, .7, 61, 700, 400, 1000), RA(540, 700, .8, 63, 800, 400, 1000), RA(860, 760, .7, 65, 700, 400, 1000)], fg=label("POR ANO", 300, 160, AZ),
         fg_delay=0.05, cam="punch", flash=True, sfx=[("trovao", 0.0, 0.4)]),
    dict(at="segundo o Inpe.", bg=sala_aula(), actors=[A("prof_zeca", "convencido", 540, 1540, 1.5, pose="point")], fg=label("INPE", 300, 180, VD), fg_delay=0.1, cam="in", sfx=[("click", 0.0, 0.35)]),
    dict(at="E a temporada", bg=copacabana_tempestade(), actors=[NU(540, 520, 1.3)], fg=label("TEMPORADA", 300, 130, AM), fg_delay=0.1, cam="orbit", fx="rain", sfx=[("chuva", 0.0, 0.35)]),
    dict(at="vai de outubro a março,", bg=timeline_card([("OUT", "COMEÇA"), ("DEZ", "RÉVEILLON"), ("MAR", "ACABA")], 1, AZ), actors=[], fg="", cam="dolly",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.5, 0.3), ("tick", 1.0, 0.3)]),
    dict(at="pegando o Réveillon.", bg=praia_reveillon(), actors=[FO(540, 460, 1.2, VD, 6), A("gui", "rindo", 360, 1520, 1.2, anim="danca"), A("carla", "rindo", 760, 1520, 1.2, flip=True, anim="danca")],
         fg=label("RÉVEILLON", 300, 140, AM), fg_delay=0.1, cam="pan_l", fx="confetti", sfx=[("prato", 0.0, 0.35), ("aplauso", 0.3, 0.3)]),
    # o raio
    dict(at="Um raio é cinco vezes mais quente", musica="08_espaco", bg=copacabana_tempestade(False), actors=[RA(400, 900, 1.1, 21, 900, 600, 1100), B(lambda t: termometro(0, 120, 1.0, min(1, .2 + t * .8)), 820, 1000, w=300, h=700)],
         fg=label("5 VEZES", 300, 160, VM), fg_delay=0.1, cam="up", flash=True, sfx=[("fogo", 0.0, 0.4), ("subida", 0.2, 0.3)]),
    dict(at="que a superfície do Sol.", bg=espaco(), actors=[A("carla", "apavorado", 540, 1540, 1.4, anim="panico")], fg=label("MAIS QUENTE", 300, 120, LJ) + label("QUE O SOL", 440, 120, AM), fg_delay=0.1,
         cam="zoom_out_fast", sfx=[("fogo", 0.0, 0.4)]),
    dict(at="E cai, sim, duas vezes no mesmo lugar.", bg=city("night"), actors=[RA(540, 760, 1.0, 23, 800, 600, 1000)], fg=stamp("2 VEZES", AM, 540, 520, 120, 6) + label("MESMO LUGAR", 1300, 90, BR), fg_delay=0.3,
         cam="punch", flash=True, shake=True, sfx=[("trovao", 0.0, 0.4), ("trovao", 0.7, 0.4)]),
    dict(at="O Cristo Redentor", bg=cristo_mar(), actors=[NU(540, 260, 1.1)], fg=label("O CRISTO", 1250, 150, BR), fg_delay=0.1, cam="up", trans="whip_v", tint="night", sfx=[("vento", 0.0, 0.35), ("sino", 0.3, 0.3)]),
    dict(at="leva uns seis raios", bg=cristo_mar(), actors=[RA(560, 420, .8, 29, 600, 500, 800)], fg=label("6 POR ANO", 1250, 140, AM), fg_delay=0.1, cam="in", flash=True, tint="night",
         sfx=[("trovao", 0.0, 0.45), ("ding", 0.5, 0.3)]),
    dict(at="por ano.", bg=contador_card("6", "RAIOS POR ANO NO CRISTO", cor=AM), actors=[RA(860, 1450, .5, 67, 500, 300, 600)], fg="", cam="punch", sfx=[("ding", 0.0, 0.35)]),
    dict(at="Em dois mil", bg=timeline_card([("2014", "O RAIO"), ("HOJE", "6 POR ANO")], 0, AM), actors=[], fg="", cam="dolly", sfx=[("tick", 0.0, 0.3), ("paper", 0.3, 0.3)]),
    dict(at="e catorze,", bg=cristo_mar(), actors=[RA(600, 400, .8, 69, 600, 500, 800)], fg=label("2014", 1250, 170, AM), fg_delay=0.05, cam="in", flash=True, tint="night", sfx=[("trovao", 0.0, 0.4)]),
    dict(at="um deles danificou um dedo da estátua.", bg=cristo_mar(), actors=[RA(620, 420, .8, 31, 600, 500, 800)], fg=stamp("O DEDO!", VM, 540, 1200, 120, -8), fg_delay=0.3, cam="punch", shake=True, tint="night",
         sfx=[("trovao", 0.0, 0.4), ("carimbo", 0.4, 0.35)]),
    # a praia
    dict(at="Agora imagina a praia lotada.", musica="06_tensao", bg=copacabana_tempestade(False), actors=[A("carla", "encantado", 360, 1520, 1.2), A("gui", "rindo", 760, 1520, 1.15, flip=True)], fg=label("LOTADA", 300, 170, BR),
         fg_delay=0.1, cam="pan_r", trans="zoom", sfx=[("aplauso", 0.0, 0.3), ("mar", 0.0, 0.25)]),
    dict(at="A areia aberta", bg=copacabana_tempestade(), actors=[A("carla", "desconfiado", 540, 2050, 2.6, no_gesture=True), RA(880, 700, .7, 37, 600, 400, 900)], fg=label("AREIA ABERTA", 300, 110, LJ), fg_delay=0.1,
         cam="in", sfx=[("trovao", 0.2, 0.35)]),
    dict(at="é um dos piores lugares pra ficar.", bg=copacabana_tempestade(), actors=[A("carla", "apavorado", 540, 1540, 1.4, pose="scared"), RA(300, 760, .8, 41, 700, 500, 1000)], fg=stamp("PERIGO", VM, 540, 520, 130, -8),
         fg_delay=0.2, cam="punch", shake=True, flash=True, sfx=[("trovao", 0.0, 0.45), ("carimbo", 0.3, 0.3)]),
    dict(at="Dentro do mar, pior ainda.", bg=orla_tempestade(1.0), actors=[A("salva_vidas_c", "gritando", 540, 1540, 1.5, pose="point")], fg=label("NO MAR?", 300, 160, AZ) + say(760, 640, "PRA FORA!", 380, 120, 52), fg_delay=0.2,
         cam="orbit", fx="rain", sfx=[("apito", 0.0, 0.45), ("splash", 0.4, 0.35)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem.", bg=contador_card("!", "O PIOR AINDA VEM", cor=VM), actors=[RA(860, 1450, .5, 43, 500, 300, 600)], fg="", cam="punch", flash=True, trans="glitch", shake=True,
         sfx=[("trovao", 0.0, 0.45), ("riser", 0.2, 0.3)]),
    dict(at="Todo ano,", bg=fazenda_dia(), actors=[NU(540, 380, 1.2)], fg=label("TODO ANO", 300, 160, BR), fg_delay=0.1, cam="up", tint="night", auto_sfx=False, sfx=[("vento", 0.0, 0.35)]),
    dict(at="mais de cem brasileiros", bg=contador_card("+100", "POR ANO", cor=VM, sub="MORTES POR RAIO"), actors=[A("seu_tonho", "suplicante", 820, 1720, .7, flip=True)], fg="", cam="zoom_out_fast",
         auto_sfx=False, sfx=[("sting", 0.2, 0.35), ("heartbeat", 0.6, 0.3)]),
    dict(at="morrem atingidos por raio, em média.", bg=city("night"), actors=[RA(540, 720, .9, 71, 800, 500, 1000)], fg=broken_heart(820, 1100, 1.2) + label("EM MÉDIA", 300, 150, BR), fg_delay=0.3,
         cam="zoom_out_fast", flash=True, auto_sfx=False, sfx=[("trovao", 0.0, 0.35)]),
    dict(at="E a maioria estava ao ar livre.", bg=fazenda_dia(), actors=[A("seu_tonho", "apavorado", 540, 1520, 1.3, pose="scared"), RA(800, 760, .8, 47, 700, 500, 1000)], fg=label("AO AR LIVRE", 300, 120, AM),
         fg_delay=0.1, cam="pan_l", flash=True, tint="night", sfx=[("trovao", 0.0, 0.4)]),
    # o que fazer
    dict(at="Então, o que fazer?", musica="10_sambinha", bg=copacabana_tempestade(False), actors=[A("carla", "pensativo", 540, 2050, 2.6, no_gesture=True)], fg=qm(830, 600, 260) + label("O QUE FAZER?", 300, 110, AM),
         fg_delay=0.2, cam="in", sfx=[("duvida", 0.0, 0.35)]),
    dict(at="Sair da água,", bg=orla_tempestade(.6), actors=[A("carla", "apavorado", 200, 1520, 1.15, anim="corre", vel=(380, 0)), A("salva_vidas_c", "gritando", 820, 1520, 1.1, flip=True, pose="point")],
         fg=lista_card("FAÇA ISSO", ["SAIR DA ÁGUA", "SAIR DA AREIA", "PRÉDIO OU CARRO"], 0, VD) if False else label("1. SAIR DA ÁGUA", 300, 90, VD), fg_delay=0.1, cam="pan_r",
         sfx=[("apito", 0.0, 0.4), ("splash", 0.2, 0.3)]),
    dict(at="sair da areia", bg=copacabana_tempestade(False), actors=[A("carla", "apavorado", 220, 1520, 1.15, anim="corre", vel=(420, 0)), A("gui", "apavorado", 520, 1520, 1.1, anim="corre", vel=(380, 0))],
         fg=label("2. SAIR DA AREIA", 300, 90, AM), fg_delay=0.1, cam="pan_r", fx="speed", sfx=[("passos", 0.0, 0.4), ("whoosh", 0.3, 0.3)]),
    dict(at="e entrar num prédio", bg=rua_chuva_neon(), actors=[A("carla", "aliviado", 540, 1540, 1.4, pose="arms_wide")], fg=label("3. PRÉDIO", 300, 140, AZ), fg_delay=0.1, cam="zoom_out_fast", fx="rain",
         sfx=[("ding", 0.0, 0.35)]),
    dict(at="ou num carro fechado.", bg=rua_chuva_neon(), actors=[CAR(540, 1360, 1.4, 0, "#2a7ac8")], fg=label("OU CARRO", 300, 150, AZ) + stamp("FECHADO", VD, 540, 900, 100, 6), fg_delay=0.2, cam="punch",
         fx="rain", sfx=[("click", 0.0, 0.35), ("carimbo", 0.4, 0.3)]),
    dict(at="Debaixo de árvore, nunca.", bg=fazenda_dia(), actors=[A("gui", "desconfiado", 380, 1520, 1.2, pose="lean")], fg=arvore(760, 1500, 1.6) + stamp("NUNCA", VM, 700, 700, 130, -10), fg_delay=0.3,
         cam="dolly", tint="night", sfx=[("fracasso", 0.3, 0.35), ("carimbo", 0.4, 0.3)]),
    dict(at="O carro protege porque a lataria", bg=rua_chuva_neon(), actors=[CAR(540, 1360, 1.4, 0, "#2a7ac8"), RA(560, 640, .9, 53, 600, 500, 900)], fg=label("A LATARIA", 300, 150, AM), fg_delay=0.2,
         cam="up", flash=True, shake=True, sfx=[("trovao", 0.0, 0.45)]),
    dict(at="leva a corrente pro chão.", bg=rua_chuva_neon(), actors=[CAR(540, 1360, 1.4, 0, "#2a7ac8"), A("carla", "aliviado", 860, 1540, .9, flip=True)], fg=label("PRO CHÃO", 300, 160, VD) + say(860, 900, "UFA!", 260, 110, 60),
         fg_delay=0.2, cam="in", sfx=[("swoosh_down", 0.0, 0.35), ("ding", 0.5, 0.3)]),
    # pergunta + loop
    dict(at="E aí, você ficava na praia", bg=versus_card("PRAIA", "PRÉDIO", c1=AM, c2=AZ), actors=[A("gui", "convencido", 280, 1700, .9, pose="hips"), A("carla", "apavorado", 800, 1700, .9, flip=True)],
         fg="", cam="dolly", sfx=[("whoosh", 0.0, 0.3), ("duvida", 0.5, 0.3)]),
    dict(at="ou corria pro prédio?", bg=rua_chuva_neon(), actors=[A("carla", "suplicante", 540, 1540, 1.4, anim="corre", vel=(160, 0))], fg=label("PRAIA OU", 300, 140, AM) + label("PRÉDIO?", 450, 150, AZ), fg_delay=0.1,
         cam="punch", sfx=[("ding", 0.3, 0.35)]),
    dict(at="Porque, quando o céu ruge", bg=copacabana_tempestade(), actors=[NU(540, 420, 1.4), RA(540, 900, .9, 59, 700, 600, 1000)], fg=label("O CÉU RUGE", 300, 140, BR), fg_delay=0.1, cam="orbit", flash=True,
         sfx=[("trovao", 0.0, 0.5)]),
    dict(at="à meia-noite...", bg=copacabana_tempestade(), actors=[RA(380, 820, 1.0, 3, 800, 700, 1100), A("carla", "apavorado", 640, 1560, 1.2, anim="panico")], fg=label("00:00", 300, 180, AM),
         fg_delay=0.05, cam="punch", shake=True, trans="flash", sfx=[("trovao", 0.0, 0.45)]),
]
