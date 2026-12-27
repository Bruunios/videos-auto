from scene_base import *
from bg5 import stamp
from bg28 import contador_card, versus_card, mito_verdade_card, lista_card, antes_depois_card
from bg35 import orla_alagada, cristo_mar
from bg36 import orla_tempestade, satelite_sul, furacao, telhado_voando, solz
import math

LOOK = "vivo"
AM, VM, VD, AZ, RS, LJ, RX = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a", "#c08aff"


def ev(svg, t_in):
    return P(svg, 0, 0, 1080, 1920, "float", enter="pop", t_in=t_in)


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


# furacão girando de verdade (redesenha a cada quadro)
FUR = lambda cx, cy, s=1.0, v=-140: B(lambda t: furacao(0, 0, s, giro=t * v), cx, cy, w=int(720 * s), h=int(720 * s))
TEL = lambda cx, cy, s=1.0, t=0.2, rot=-20: pr(telhado_voando(0, 0, s, rot), cx, cy, int(520 * s), int(300 * s), t)

# ficha: Lu Tempo (meteorologista nossa) = coque, óculos, brincos, blazer azul — aparece com o nome na 1ª vez e de novo na volta
SCENES = [
    # GANCHO — a consequência já acontecendo: furacão na orla, telhado voando, gente correndo
    dict(at="Um furacão acaba de entrar", musica="06_batalha", bg=orla_tempestade(1.0), actors=[FUR(800, 640, 0.75, -220), A("carla", "gritando", 320, 1560, 1.35, anim="corre", vel=(-160, 0), enter=None), TEL(640, 980, 1.0, 0.0)],
         fg=label("E SE...?", 230, 150, AM) + label("UM FURACÃO NO RIO", 340, 74, "#f8f4ec"),
         fg_delay=0, fg_enter=False, cam="in", flash=True, shake=True, fx="rain", trans="cut", sfx=[("trovao", 0.0, 0.55), ("vento", 0.2, 0.45)]),
    dict(at="em Copacabana.", bg=orla_tempestade(1.0), actors=[A("leo", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("COPACABANA", AZ, 540, 480, 100, -8), fg_delay=0.1,
         cam="punch", shake=True, fx="rain", sfx=[("carimbo", 0.1, 0.45)]),
    dict(at="E arranca o telhado", bg=rua_bairro("tarde"), actors=[A("dona_cida", "apavorado", 330, s=1.4, pose="both_up"), TEL(760, 760, 1.2, 0.1, rot=-35)], fg=stamp("VOOU!", VM, 760, 1150, 120, 10),
         fg_delay=0.5, cam="up", shake=True, fx="rain", tint="gray", sfx=[("vento", 0.0, 0.45), ("queda", 0.5, 0.35)]),
    dict(at="da sua casa.", bg=rua_bairro("tarde"), actors=[A("beto", "gritando", 540, 2050, 2.6, no_gesture=True)], fg=stamp("SUA CASA!", VM, 540, 480, 130, -8), fg_delay=0.1,
         cam="punch", fx="rain", sfx=[("impact", 0.1, 0.45)]),
    dict(at='Isso é um "e se",', musica="04_misterio_taiko", bg=city("day"), actors=[A("meteoro_c", "pensativo", 540, s=1.7, pose="point_up")], fg=label("LU TEMPO", 330, 140, AZ) + label("METEOROLOGISTA", 450, 60, "#f8f4ec"),
         fg_delay=0.0, cam="dolly", sfx=[("pop", 0.0, 0.4)]),
    dict(at="mas não é ficção total.", bg=mito_verdade_card("O Brasil nunca teve furacão", False), actors=[A("meteoro_c", "convencido", 830, 1600, 1.0, flip=True, pose="hips")], fg="", cam="in",
         sfx=[("carimbo", 0.4, 0.45)]),
    dict(at="Em março de dois mil e quatro,", bg=contador_card("2004", "", cor=AM, sub="MARÇO"), actors=[A("meteoro_c", "neutral", 830, 1600, 1.0, flip=True, pose="count")], fg="", cam="zoom_out_fast",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.4, 0.3), ("ding", 0.8, 0.4)]),
    dict(at="o Brasil levou o primeiro furacão", bg=satelite_sul(0, False), actors=[FUR(780, 1000, 0.95)], fg=label("VISTO DO ESPAÇO", 330, 90, "#f8f4ec"), fg_delay=0.2, cam="dolly",
         sfx=[("vento", 0.0, 0.4), ("whoosh", 0.3, 0.35)]),
    dict(at="já registrado no Atlântico Sul:", bg=satelite_sul(0, False), actors=[FUR(700, 950, 1.1)], fg=stamp("O 1º", AM, 300, 1500, 150, -8), fg_delay=0.4, cam="orbit",
         sfx=[("carimbo", 0.4, 0.45)]),
    dict(at="o Catarina.", bg=city("day"), actors=[A("meteoro_c", "surprised", 540, 2050, 2.6, no_gesture=True)], fg=stamp("CATARINA", RX, 540, 480, 140, -8), fg_delay=0.0, cam="punch", flash=True,
         sfx=[("sting", 0.0, 0.45)]),
    dict(at="Ele chegou ao litoral de Santa Catarina", bg=satelite_sul(0, True), actors=[FUR(560, 760, 1.2, -200)], fg=label("SANTA CATARINA", 1720, 90, VD), fg_delay=0.4, cam="pan_l",
         sfx=[("vento", 0.0, 0.45)]),
    dict(at="e do Rio Grande do Sul", bg=satelite_sul(0, True), actors=[FUR(480, 1150, 1.2, -200)], fg=label("RIO GRANDE DO SUL", 1720, 84, VD), fg_delay=0.1, cam="pan_r",
         sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="com ventos de até", bg=orla_tempestade(0.8), actors=[A("seu_tonho", "apavorado", 540, 1560, 1.5, anim="corre", vel=(-300, 0), ang=-10)], fg="", cam="dolly", fx="rain",
         sfx=[("vento", 0.0, 0.5)]),
    dict(at="cento e sessenta quilômetros por hora.", bg=contador_card("160", "KM/H", cor=VM, sub="MAIS QUE CARRO NA ESTRADA"), actors=[B(lambda t: car_p(-500 + t * 900, 0, 1.0, giro=t * 900), 540, 1250, w=1300, h=320), ev(stamp("VENTO!", VM, 540, 1500, 120, -8), 0.8), ev(stamp("UAU", AM, 860, 380, 90, 10), 1.3)],
         fg="", cam="zoom_out_fast", shake=True, sfx=[("tick", 0.0, 0.3), ("motor", 0.3, 0.35), ("impact", 0.9, 0.4)]),
    dict(at="Dezenas de milhares de casas", bg=rua_bairro("tarde"), actors=[A("carla", "cry", 330, s=1.4, pose="head_hold"), TEL(780, 900, 1.0, 0.3, rot=15)], fg=label("MILHARES", 330, 150, VM),
         fg_delay=0.2, cam="pan_l", tint="gray", fx="rain", sfx=[("chuva", 0.0, 0.35)]),
    dict(at="foram danificadas.", bg=rua_bairro("tarde"), actors=[A("carla", "cry", 540, 2050, 2.6, no_gesture=True)], fg=stamp("DANIFICADAS", VM, 540, 480, 96, -8), fg_delay=0.2,
         cam="in", tint="gray", sfx=[("carimbo", 0.2, 0.45)]),
    dict(at="Muita gente jurava", musica="05_cotidiano_flauta", bg=beach_day(), actors=[A("leo", "convencido", 330, s=1.4, pose="shrug"), A("pri", "convencido", 760, s=1.35, flip=True, pose="cross")],
         fg=say(540, 600, "AQUI NÃO DÁ FURACÃO!", 520, 150, 46), fg_delay=0.2, cam="orbit", fx="leaves", sfx=[("risadinha", 0.2, 0.35)]),
    dict(at="que aqui não dava furacão.", bg=beach_day(), actors=[A("leo", "convencido", 540, 2050, 2.6, no_gesture=True, expr2="envergonhado")], fg=stamp("SERÁ?", VM, 540, 480, 150, -8), fg_delay=0.6,
         cam="punch", sfx=[("duvida", 0.6, 0.4)]),
    dict(at="Furacão precisa de mar bem quente,", bg=beach_day(), actors=[A("meteoro_c", "pensativo", 330, s=1.45, pose="point"), pr(solz(0, 0, 90, "#ffb04a"), 800, 700, 500, 500, 0.3)],
         fg=label("LU TEMPO", 330, 140, AZ), fg_delay=0.0, cam="pan_r", fx="sparkle", sfx=[("ding", 0.3, 0.4)]),
    dict(at="perto de vinte e seis graus,", bg=contador_card("26°C", "", cor=LJ, sub="ÁGUA DO MAR"), actors=[A("meteoro_c", "neutral", 830, 1600, 1.0, flip=True, pose="count")], fg="", cam="in",
         sfx=[("tick", 0.0, 0.3), ("ding", 0.6, 0.4)]),
    dict(at="e de vento calmo lá no alto.", bg=city("day"), actors=[A("meteoro_c", "aliviado", 540, 1560, 1.5, anim="flutua")], fg=label("VENTO CALMO", 330, 116, AZ), fg_delay=0.2, cam="up",
         fx="leaves", sfx=[("vento", 0.2, 0.25)]),
    dict(at="No Atlântico Sul,", bg=satelite_sul(0, False), actors=[FUR(780, 1000, 0.8, -90)], fg=label("ATLÂNTICO SUL", 1720, 90, AZ), fg_delay=0.0, cam="dolly",
         sfx=[("whoosh", 0.0, 0.35)]),
    dict(at="o vento lá em cima", bg=city("day"), actors=[A("meteoro_c", "furioso", 540, s=1.6, pose="arms_wide")], fg=label("VENTO FORTE NO ALTO", 330, 80, VM), fg_delay=0.1, cam="up",
         fx="speed", sfx=[("vento", 0.0, 0.45)]),
    dict(at="costuma cortar a tempestade", bg=satelite_sul(0, False), actors=[FUR(780, 1000, 0.8, -90)], fg=stamp("CORTOU!", VM, 540, 480, 140, -8), fg_delay=0.6, cam="pan_r",
         fx="speed", sfx=[("whoosh", 0.0, 0.4), ("carimbo", 0.6, 0.45)]),
    dict(at="antes dela crescer.", bg=city("day"), actors=[A("meteoro_c", "aliviado", 540, 2050, 2.6, no_gesture=True)], fg=say(760, 560, "UFA!", 260, 140, 70), fg_delay=0.2, cam="in",
         sfx=[("pop", 0.2, 0.35)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem.", musica="10_sombrio", bg=orla_tempestade(1.0), actors=[A("meteoro_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("O PIOR VEM", VM, 540, 480, 120, -8),
         fg_delay=0.2, cam="zoom_out_fast", flash=True, shake=True, fx="rain", trans="glitch", sfx=[("trovao", 0.0, 0.5)]),
    dict(at="O mar está esquentando.", bg=antes_depois_card("MAR MORNO", "MAR MAIS QUENTE", c1=AZ, c2=VM), actors=[A("meteoro_c", "desconfiado", 830, 1600, 1.0, flip=True, pose="point")], fg="", cam="in",
         sfx=[("subida", 0.0, 0.4)]),
    dict(at="Se um dia essas condições se juntarem", bg=satelite_sul(0, True), actors=[FUR(620, 700, 1.3, -260)], fg=label("HIPÓTESE", 1720, 110, AM), fg_delay=0.3, cam="orbit",
         sfx=[("vento", 0.0, 0.45), ("rufo", 0.6, 0.35)]),
    dict(at="perto do Sudeste,", bg=cristo_mar(False), actors=[FUR(800, 420, 0.7, -260)], fg=stamp("SUDESTE", VM, 540, 1350, 120, -8), fg_delay=0.3, cam="dolly", tint="gray",
         sfx=[("trovao", 0.2, 0.4)]),
    dict(at="imagina:", bg=city("night"), actors=[A("meteoro_c", "pensativo", 540, 2050, 2.6, no_gesture=True)], fg=qm(860, 820, 260, AM), fg_delay=0.1, cam="punch",
         sfx=[("duvida", 0.1, 0.4)]),
    dict(at="ondas por cima do calçadão,", bg=orla_tempestade(1.0), actors=[A("beto", "gritando", 540, 1520, 1.4, anim="pula")], fg=stamp("TCHIBUM!", AZ, 540, 480, 130, -8), fg_delay=0.4,
         cam="zoom_out_fast", shake=True, fx="rain", sfx=[("splash", 0.3, 0.5), ("mar", 0.0, 0.35)]),
    dict(at="o mar invadindo a avenida,", bg=orla_alagada(0.6), actors=[B(lambda t: car_p(-300 + t * 260, 0, 1.2, rot=8 * math.sin(t * 3)), 540, 1380, w=1300, h=420)],
         fg=label("MAR NA AVENIDA", 330, 94, AZ), fg_delay=0.2, cam="pan_r", fx="rain", sfx=[("mar", 0.0, 0.4), ("buzina", 0.5, 0.35)]),
    dict(at="a luz caindo na cidade,", bg=city("night"), actors=[A("dona_cida", "apavorado", 540, 1560, 1.5, anim="panico")], fg=stamp("APAGÃO", VM, 540, 480, 150, -8), fg_delay=0.4,
         cam="punch", flash=True, tint="night", sfx=[("glitch", 0.3, 0.4), ("click", 0.4, 0.4)]),
    dict(at="aeroporto fechado.", bg=lista_card("FURACÃO NO RIO", ["ONDA NO CALÇADÃO", "MAR NA AVENIDA", "APAGÃO", "AEROPORTO FECHADO"], 3, cor=VM), fg="", cam="in",
         sfx=[("tick", 0.0, 0.3), ("fracasso", 0.6, 0.4)]),
    dict(at="Cientistas ainda discutem", musica="05_cotidiano_flauta", bg=city("day"), actors=[A("meteoro_c", "desconfiado", 300, s=1.35, pose="point"), A("dra_ana", "pensativo", 780, s=1.35, flip=True, pose="think")],
         fg=say(540, 600, "MAIS COMUM?", 400, 150, 54), fg_delay=0.2, cam="pan_l", sfx=[("pop", 0.2, 0.35)]),
    dict(at="se isso vai ficar mais comum.", bg=mito_verdade_card("Já é certo que vai virar comum", False), actors=[A("dra_ana", "pensativo", 830, 1600, 1.0, flip=True, pose="shrug")], fg="", cam="in",
         sfx=[("duvida", 0.3, 0.35)]),
    dict(at="Por enquanto, o Catarina segue único.", bg=satelite_sul(0, True), actors=[FUR(560, 800, 1.2, -120)], fg=stamp("ÚNICO", AM, 540, 1600, 150, -8), fg_delay=0.8, cam="zoom_out_fast",
         sfx=[("vento", 0.0, 0.35), ("carimbo", 0.8, 0.45)]),
    dict(at="Você ficaria pra ver", bg=versus_card("FICAR", "FUGIR", c1=AZ, c2=VD, sub1="PRA VER", sub2="PRA SERRA"), fg="", cam="dolly",
         sfx=[("whoosh", 0.0, 0.4), ("pop", 0.6, 0.35)]),
    dict(at="ou fugiria pra serra?", bg=floresta("day"), actors=[A("leo", "aliviado", 540, 1560, 1.5, anim="corre", vel=(220, 0), flip=True)], fg=label("E VOCÊ?", 330, 160, AM), fg_delay=0.1, cam="pan_r",
         fx="leaves", sfx=[("passos", 0.0, 0.4), ("ding", 0.4, 0.35)]),
    dict(at='Porque nesse "e se",', bg=orla_tempestade(0.8), actors=[TEL(540, 800, 1.3, 0.0, rot=25)], fg="", cam="punch", shake=True, fx="rain",
         sfx=[("vento", 0.0, 0.45)]),
    dict(at="um furacão acaba de entrar em Copacabana.", bg=orla_tempestade(1.0), actors=[A("carla", "gritando", 320, 1560, 1.35, anim="corre", vel=(-160, 0)), TEL(760, 700, 1.1, 0.0)],
         fg=label("E SE...?", 230, 150, AM), fg_delay=0.0, cam="zoom_out_fast", flash=True, fx="rain", sfx=[("trovao", 0.0, 0.5)]),
]
