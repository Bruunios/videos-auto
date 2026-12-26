from scene_base import *
from bg5 import stamp
from bg28 import contador_card, versus_card, timeline_card, antes_depois_card, mito_verdade_card, lista_card, laboratorio, fazenda_dia
from bg34 import torneira, gota
from bg35 import orla_alagada, cristo_mar
from bichos import forma, P_, G_
from bg33 import R_, solz
import math

LOOK = "frio"
AM, VM, VD, AZ, RS, LJ, BR = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a", "#f8f4ec"
NV = 1300 - 1.4 * 330   # linha d'água da orla alagada


def ev(svg, t_in):
    return P(svg, 0, 0, 1080, 1920, "float", enter="pop", t_in=t_in)


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


def barco(x=0, y=0, s=1.0, c="#e5566b"):
    o = forma("M-200,-20 H200 L150,70 H-150 Z", c, '<path d="M-200,10 H200 V30 H-200 Z" fill="#f8f4ec"/>', 7) + P_("M0,-20 V-260", w=8) + forma("M8,-250 L150,-40 H8 Z", "#f8f4ec", "", 6)
    return G_(o, x, y, s)


BARCO = lambda cx, cy, s=1.0, t=0.0, c="#e5566b": B(lambda tt: barco(0, 6 * math.sin(2 * math.pi * 0.6 * tt), s, c), cx, cy, w=int(440 * s), h=int(380 * s), t_in=t)

# ficha: Duda Surf (protagonista) = regata azul, bermuda laranja, cabelo loiro ondulado; marca = PRANCHA/BARCO vermelho (o lugar dele no mar novo).
SCENES = [
    # GANCHO — Copacabana debaixo d'água, Duda num barco no meio dos prédios
    dict(at="Copacabana virou", musica="08_espaco", bg=orla_alagada(1.4), actors=[BARCO(560, NV + 60, 1.7), A("surfista_br_c", "apavorado", 560, NV + 30, 1.45, pose="arms_wide")],
         fg=label("E SE...?", 230, 150, AM) + label("O GELO DERRETESSE", 340, 80, BR) + stamp("E SE?", VM, 860, 1780, 80, -10),
         fg_delay=0, fg_enter=False, cam="in", flash=True, shake=True, fx="rain", trans="cut", sfx=[("boom", 0.0, 0.5), ("mar", 0.0, 0.4)]),
    dict(at="fundo do mar.", bg=fundo_mar(), actors=[A("surfista_br_c", "gritando", 540, 1560, 1.5, anim="flutua"), B(lambda t: fish(0, 0, 1.4, t=t), 800, 700, 400, 260)],
         fg=stamp("COPACABANA", AZ, 540, 480, 110, -8), fg_delay=0.1, cam="punch", fx="bubbles", sfx=[("bolhas", 0.0, 0.45)]),
    dict(at="E o mar não para de subir.", bg=orla_alagada(1.0), actors=[A("surfista_br_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=label("SUBINDO", 330, 160, AZ), fg_delay=0.3,
         cam="up", shake=True, sfx=[("splash", 0.2, 0.45)]),
    dict(at="É só hipótese,", bg=orla_alagada(0), actors=[A("surfista_br_c", "aliviado", 540, s=1.6, pose="shrug")], fg=stamp("HIPÓTESE", AM, 540, 480, 120, -8),
         fg_delay=0.2, cam="zoom_out_fast", fx="sparkle", sfx=[("carimbo", 0.2, 0.45)]),
    dict(at="mas imagina:", bg=orla_alagada(0), actors=[A("surfista_br_c", "pensativo", 540, 2050, 2.6, no_gesture=True)], fg=label("DUDA SURF", 330, 140, AZ), fg_delay=0.0, cam="punch",
         sfx=[("pop", 0.0, 0.4)]),
    dict(at="todo o gelo do planeta derretendo.", bg=montanha_neve(), actors=[A("surfista_br_c", "confuso", 300, s=1.35, pose="think"), pr(sorvete(0, 0, 1.3), 780, 1100, 300, 420, 0.5)],
         fg=say(780, 640, "DERRETENDO!", 380, 140, 50), fg_delay=0.6, cam="pan_r", fx="snow", sfx=[("splash", 0.6, 0.35)]),
    dict(at="Geleiras,", bg=montanha_neve(), actors=[A("prof_zeca", "surprised", 540, s=1.55, pose="point_up")], fg=label("GELEIRAS", 330, 150, AZ), fg_delay=0.0, cam="dolly",
         fx="snow", sfx=[("vento", 0.0, 0.35)]),
    dict(at="Groenlândia,", bg=montanha_neve(), actors=[A("prof_zeca", "pensativo", 540, 2050, 2.6, no_gesture=True)], fg=label("GROENLÂNDIA", 330, 120, BR), fg_delay=0.0, cam="punch", fx="snow",
         sfx=[("pop", 0.0, 0.35)]),
    dict(at="Antártida,", bg=montanha_neve(), actors=[A("nanda", "apavorado", 540, 1560, 1.5, anim="panico")], fg=label("ANTÁRTIDA", 330, 140, BR), fg_delay=0.0, cam="orbit", fx="snow",
         sfx=[("vento", 0.0, 0.35)]),
    dict(at="tudo.", bg=espaco(), actors=[A("surfista_br_c", "tonto", 540, 1500, 1.3, anim="gira")], fg=stamp("TUDO!", VM, 540, 480, 160, -8), fg_delay=0.0, cam="zoom_out_fast", fx="stars",
         shake=True, sfx=[("impact", 0.0, 0.45)]),
    dict(at="Segundo o serviço geológico", bg=laboratorio(), actors=[A("prof_zeca", "orgulhoso", 540, s=1.7, pose="point")], fg=label("PROF. ZECA", 330, 140, AM), fg_delay=0.1, cam="dolly",
         sfx=[("click", 0.1, 0.4)]),
    dict(at="dos Estados Unidos,", bg=laboratorio(), actors=[A("prof_zeca", "pensativo", 540, 2050, 2.6, no_gesture=True)], fg=stamp("USGS", AZ, 540, 480, 150, -8), fg_delay=0.2, cam="punch",
         sfx=[("carimbo", 0.2, 0.45)]),
    dict(at="o mar subiria uns setenta metros.", bg=contador_card("70 M", "DE MAR A MAIS", cor=AZ, sub="SE O GELO DERRETER"), actors=[A("prof_zeca", "apavorado", 830, 1600, 1.0, flip=True, pose="count")],
         fg="", cam="in", sfx=[("rufo", 0.0, 0.4), ("timpano", 0.8, 0.45)]),
    dict(at="Setenta metros é", bg=city("day"), actors=[A("surfista_br_c", "surprised", 540, s=1.1, pose="point_up")], fg=label("70 METROS", 330, 150, AZ), fg_delay=0.0, cam="up",
         sfx=[("subida", 0.0, 0.4)]),
    dict(at="um prédio de mais de vinte andares.", bg=city("day"), actors=[A("surfista_br_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("+20 ANDARES", AM, 540, 480, 110, -8),
         fg_delay=0.6, cam="zoom_out_fast", shake=True, sfx=[("impact", 0.6, 0.45)]),
    dict(at="Primeiro some a areia.", bg=orla_alagada(0.3), actors=[A("vovo_lu", "apavorado", 540, 1500, 1.4, anim="corre", vel=(-160, 0))], fg=stamp("1", AZ, 900, 480, 170, -8), fg_delay=0.2,
         cam="pan_l", fx="rain", sfx=[("mar", 0.0, 0.4), ("pop", 0.2, 0.35)]),
    dict(at="Depois a avenida.", bg=orla_alagada(0.8), actors=[B(lambda t: car_p(-200 + t * 300, 6 * math.sin(t * 6), 1.3, giro=t * 300), 540, NV + 260, w=1200, h=420), A("seu_tonho", "gritando", 200, NV + 520 - 140, 1.2, anim="flutua")],
         fg=stamp("2", AZ, 900, 480, 170, -8), fg_delay=0.1, cam="dolly", shake=True, sfx=[("buzina", 0.1, 0.4), ("splash", 0.5, 0.4)]),
    dict(at="Depois o prédio inteiro.", bg=orla_alagada(1.8), actors=[BARCO(540, 1300 - 1.8 * 330 + 40, 1.1, 0.1, "#5ad07a")], fg=stamp("3", VM, 900, 480, 170, -8), fg_delay=0.1,
         cam="zoom_out_fast", flash=True, sfx=[("boom", 0.0, 0.45)]),
    dict(at="A orla do Rio,", musica="10_sombrio", bg=orla_alagada(1.2), actors=[BARCO(320, 1300 - 1.2 * 330 + 40, 0.9), A("surfista_br_c", "apavorado", 320, 1300 - 1.2 * 330 + 20, 0.85)],
         fg=label("RIO", 330, 200, AZ), fg_delay=0.0, cam="pan_r", sfx=[("mar", 0.0, 0.4)]),
    dict(at="Recife, Belém,", bg=lista_card("DEBAIXO D'ÁGUA", ["ORLA DO RIO", "RECIFE", "BELÉM", "SANTOS", "PORTO ALEGRE"], 2, cor=AZ), actors=[A("nanda", "gritando", 830, 1600, 1.0, flip=True, pose="arms_wide")],
         fg="", cam="in", sfx=[("tick", 0.0, 0.3), ("tick", 0.6, 0.3)]),
    dict(at="Santos e Porto Alegre", bg=lista_card("DEBAIXO D'ÁGUA", ["ORLA DO RIO", "RECIFE", "BELÉM", "SANTOS", "PORTO ALEGRE"], 4, cor=AZ), actors=[A("nanda", "apavorado", 830, 1600, 1.0, flip=True, pose="count")],
         fg="", cam="dolly", sfx=[("tick", 0.0, 0.3), ("tick", 0.8, 0.3)]),
    dict(at="ficariam debaixo d'água.", bg=fundo_mar(), actors=[A("nanda", "apavorado", 540, 1560, 1.5, anim="flutua"), B(lambda t: turtle(0, 0, 1.2, t=t), 820, 1200, 360, 260)],
         fg=stamp("SUBMERSO", AZ, 540, 480, 120, -8), fg_delay=0.3, cam="punch", fx="bubbles", sfx=[("bolhas", 0.0, 0.45)]),
    dict(at="Milhões de brasileiros", bg=rua_bairro(), actors=[A("vovo_lu", "apavorado", 200, s=1.2, anim="corre", vel=(100, 0)), A("seu_tonho", "gritando", 540, s=1.25, anim="panico"), A("tiago_kid", "surprised", 860, s=1.15, flip=True, pose="arms_wide")],
         fg=label("MILHÕES", 330, 160, AM), fg_delay=0.2, cam="pan_l", sfx=[("passos", 0.0, 0.4)]),
    dict(at="teriam que fugir pro interior,", bg=rua_bairro(), actors=[B(lambda t: car_p(-500 + t * 620, 0, 1.4, giro=t * 700), 540, 1400, w=1300, h=440)], fg=stamp("PRO INTERIOR", LJ, 540, 480, 100, -8),
         fg_delay=0.2, cam="pan_r", fx="speed", sfx=[("motor", 0.0, 0.45)]),
    dict(at="com mudança,", bg=rua_bairro(), actors=[A("surfista_br_c", "tired", 540, s=1.6, pose="tired"), pr(R_(-150, -110, 300, 220, "#c8955a", 10, 7) + P_("M-150,-40 H150", w=6), 540, 900, 320, 240, 0.1)],
         fg=label("MUDANÇA", 330, 150, LJ), fg_delay=0.0, cam="punch", sfx=[("queda", 0.1, 0.4)]),
    dict(at="cachorro e geladeira.", bg=rua_bairro(), actors=[B(lambda t: dog(0, 0, 1.4, t=t, run=1, expr="feliz"), 380, 1330, w=700, h=560), A("tiago_kid", "rindo", 820, s=1.3, flip=True, pose="point")],
         fg=say(760, 620, "E A GELADEIRA?!", 440, 140, 46), fg_delay=0.4, cam="dolly", sfx=[("latido", 0.0, 0.45)]),
    dict(at="Mas o pior ainda vem.", bg=orla_alagada(1.4), actors=[A("surfista_br_c", "desconfiado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("O PIOR", VM, 540, 480, 150, -8), fg_delay=0.4,
         cam="punch", tint="red", trans="whip_v", shake=True, auto_sfx=False, sfx=[("heartbeat", 0.0, 0.45), ("impact", 0.4, 0.45)]),
    dict(at="A água salgada entraria nos rios", bg=floresta("day"), actors=[A("prof_zeca", "furioso", 540, s=1.6, pose="point_down")], fg=stamp("SAL", BR, 540, 480, 160, -8), fg_delay=0.5,
         cam="dolly", sfx=[("splash", 0.0, 0.35), ("carimbo", 0.5, 0.45)]),
    dict(at="e estragaria a água", bg=kitchen(), actors=[A("vovo_lu", "nojo", 300, s=1.4, pose="shy"), pr(torneira(0, 0, 1.0, pinga=1, seca=False), 780, 900, 380, 360, 0.2)], fg="",
         cam="pan_r", sfx=[("splash", 0.3, 0.35)]),
    dict(at="que a gente bebe.", bg=kitchen(), actors=[A("vovo_lu", "nojo", 540, 2050, 2.6, no_gesture=True)], fg=say(540, 560, "SALGADA!", 380, 150, 60), fg_delay=0.1, cam="punch",
         sfx=[("fracasso", 0.2, 0.35)]),
    dict(at="As plantações perto do litoral", bg=fazenda_dia(), actors=[A("seu_tonho", "pensativo", 540, s=1.6, pose="think"), B(lambda t: cow(0, 0, 1.0, t=t), 850, 1330, 480, 380)],
         fg=label("PLANTAÇÕES", 330, 120, VD), fg_delay=0.1, cam="orbit", fx="leaves", sfx=[("mugido", 0.4, 0.35)]),
    dict(at="morreriam no sal.", bg=fazenda_dia(), actors=[A("seu_tonho", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg=stamp("SECOU", VM, 540, 480, 150, -8), fg_delay=0.2, cam="punch", tint="red",
         sfx=[("fracasso", 0.2, 0.4)]),
    dict(at="E sem o gelo branco", bg=montanha_neve(), actors=[A("prof_zeca", "pensativo", 300, s=1.35, pose="point_up"), ev(solz(800, 420, 90), 0.2)], fg="", cam="up", fx="snow",
         sfx=[("harpa", 0.0, 0.35)]),
    dict(at="pra refletir o sol,", bg=mito_verdade_card("Gelo branco devolve o sol pro espaço", True), actors=[A("prof_zeca", "orgulhoso", 830, 1600, 1.0, flip=True, pose="salute")], fg="",
         cam="in", sfx=[("carimbo", 0.4, 0.45)]),
    dict(at="o planeta esquentaria ainda mais.", bg=espaco(), actors=[A("surfista_br_c", "apavorado", 540, 1560, 1.4, anim="flutua")], fg=stamp("+CALOR", VM, 540, 480, 140, -8), fg_delay=0.5,
         cam="zoom_out_fast", tint="red", fx="stars", sfx=[("fogo", 0.3, 0.4)]),
    dict(at="A boa notícia:", musica="09_baiao", bg=city("day"), actors=[A("surfista_br_c", "aliviado", 540, s=1.6, pose="victory")], fg=stamp("BOA NOTÍCIA", VD, 540, 480, 110, -8), fg_delay=0.1,
         cam="dolly", fx="confetti", sfx=[("fanfarra", 0.1, 0.4)]),
    dict(at="São Paulo fica a mais de setecentos metros", bg=city("day"), actors=[A("nanda", "orgulhoso", 300, s=1.35, pose="hips"), A("tiago_kid", "rindo", 800, s=1.25, flip=True, anim="pula")],
         fg=label("SÃO PAULO", 330, 140, AM) + label("+700 M", 520, 120, VD), fg_delay=0.2, cam="pan_r", sfx=[("ding", 0.2, 0.4), ("boing", 0.9, 0.35)]),
    dict(at="de altura,", bg=city("day"), actors=[A("nanda", "convencido", 540, 2050, 2.6, no_gesture=True)], fg=stamp("A SALVO", VD, 540, 480, 140, -8), fg_delay=0.1, cam="punch",
         sfx=[("carimbo", 0.1, 0.45)]),
    dict(at="e Brasília, a mais de mil.", bg=contador_card("+1.000 M", "BRASÍLIA", cor=VD, sub="LONGE DO MAR"), actors=[A("vovo_lu", "rindo", 830, 1600, 1.0, flip=True, pose="victory")], fg="",
         cam="in", sfx=[("tick", 0.0, 0.3), ("ding", 0.6, 0.4)]),
    dict(at="O Cristo Redentor continuaria lá em cima,", bg=cristo_mar(), actors=[BARCO(760, 1300, 0.7, 0.2), A("surfista_br_c", "encantado", 760, 1290, 0.65)], fg=label("CRISTO", 1050, 180, BR), fg_delay=0.2,
         cam="up", sfx=[("coro", 0.0, 0.35), ("mar", 0.3, 0.35)]),
    dict(at="olhando o mar novo.", bg=cristo_mar(), actors=[A("surfista_br_c", "pensativo", 540, 2050, 2.6, no_gesture=True)], fg="", cam="punch", fx="sparkle", sfx=[("harpa", 0.0, 0.35)]),
    dict(at="E calma: pra derreter tudo,", bg=montanha_neve(), actors=[A("prof_zeca", "aliviado", 540, s=1.6, pose="arms_wide")], fg=say(540, 600, "CALMA!", 300, 140, 64), fg_delay=0.1,
         cam="dolly", fx="snow", sfx=[("harpa", 0.0, 0.35)]),
    dict(at="levaria mais de cinco mil anos,", bg=contador_card("5.000+", "ANOS", cor=AZ, sub="PRA DERRETER TUDO"), actors=[A("prof_zeca", "orgulhoso", 830, 1600, 1.0, flip=True, pose="salute")],
         fg="", cam="in", trans="glitch", sfx=[("despertador", 0.3, 0.35)]),
    dict(at="segundo cientistas.", bg=laboratorio(), actors=[A("prof_zeca", "piscadinha", 540, 2050, 2.6, no_gesture=True)], fg=stamp("+5 MIL ANOS", AM, 540, 480, 110, -8), fg_delay=0.1, cam="punch",
         sfx=[("carimbo", 0.1, 0.45)]),
    dict(at="Você iria pra montanha", bg=versus_card("MONTANHA", "BARCO", c1=VD, c2=AZ), fg="", cam="dolly", sfx=[("whoosh", 0.0, 0.4), ("pop", 0.6, 0.35)]),
    dict(at="ou moraria num barco?", bg=orla_alagada(1.4), actors=[BARCO(540, NV + 40, 1.2, 0.0, "#5ad07a"), A("surfista_br_c", "rindo", 540, NV + 20, 1.1, pose="wave")], fg=label("E VOCÊ?", 330, 160, AM), fg_delay=0.1,
         cam="pan_l", sfx=[("ding", 0.1, 0.4), ("mar", 0.0, 0.3)]),
    dict(at="Porque, nesse futuro,", bg=orla_alagada(1.4), actors=[A("surfista_br_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg="", cam="punch", shake=True, sfx=[("splash", 0.0, 0.45)]),
]
