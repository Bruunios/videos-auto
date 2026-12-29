import math
from scene_base import *
from bg5 import stamp, phone
from bg10 import say
from bg28 import contador_card, versus_card, mito_verdade_card
from bg41 import (carta_antiga, guarda_sol, onda, lisboa_1755, oceano_onda, vila_1755, boa_viagem, mapa_atlantico, vulcao_ilha)
from bg35 import orla_alagada
from bg37 import mapa_placa
from bg33 import sala_estar, sala_aula
from bichos import car_p

LOOK = "frio"
AM, VM, VD, AZ, RS, LJ, RX, BR = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f28a2a", "#c08aff", "#f8f4ec"


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


ONDA = lambda cx, cy, s=1.0: B(lambda t: onda(0, 0, s, t=t, alt=600), cx, cy, w=int(1300 * s), h=int(820 * s))
CARTA = lambda cx, cy, s=1.0, t=0.2: pr(carta_antiga(0, 0, s), cx, cy, int(560 * s), int(720 * s), t)
GSOL = lambda: B(lambda t: guarda_sol(-300 + t * 520, -t * 260, 1.0, t * 260), 540, 900, w=1400, h=1000)
CARRO = lambda: B(lambda t: car_p(-200 + t * 160, math.sin(t * 3) * 20, 1.4, rot=math.sin(t * 2.5) * 12), 540, 1380, w=1300, h=480)
PHONE = lambda cx, cy, s=1.0, txt="ALERTA!": pr(phone(0, 0, s, txt), cx, cy, int(320 * s), int(560 * s), 0.3)

# fichas (iguais do início ao fim): Jana Salva-vidas = tranças, regata VERMELHA, boné AMARELO (marca: o boné de salva-vidas)
# Seu Bento = pescador de 1755, chapéu de palha e barba grisalha | Dona Inês = vestido azul, 1755
# Prof. Zeca = o especialista (cabelo grisalho bagunçado) | banhistas: Leo, Carla, Beto
SCENES = [
    # GANCHO — a onda gigante já chegando na praia do Recife
    dict(at="E se uma onda gigante", musica="11_terror", bg=boa_viagem(onda_alt=1500), actors=[A("jana_salva_c", "apavorado", 820, 1500, 1.25, anim="corre", vel=(-120, 0), flip=True)],
         fg=label("E SE...?", 230, 150, AM) + label("RECIFE", 380, 120, BR), fg_delay=0, fg_enter=False, cam="punch", flash=True, shake=True, trans="cut",
         sfx=[("boom", 0.0, 0.55), ("mar", 0.0, 0.45)]),
    dict(at="invadisse o Recife?", bg=boa_viagem(onda_alt=1300), actors=[A("jana_salva_c", "gritando", 540, 2050, 2.6, no_gesture=True)], fg=stamp("TSUNAMI", VM, 540, 480, 150, -8), fg_delay=0.2,
         cam="in", shake=True, sfx=[("splash", 0.1, 0.45), ("carimbo", 0.3, 0.4)]),
    dict(at="Parece filme.", bg=boa_viagem(), actors=[A("jana_salva_c", "desconfiado", 540, s=1.5, pose="cross"), A("leo", "rindo", 220, s=1.2, pose="wave")],
         fg=label("JANA", 300, 180, VM) + label("versão animada do ImaginaSó", 1840, 36, BR), fg_delay=0.0, cam="pan_r", sfx=[("badumtss", 0.2, 0.35)]),
    dict(at="Mas o Brasil já levou um tsunami de verdade.", bg=mito_verdade_card("O BRASIL JÁ TEVE TSUNAMI", True), actors=[], fg=stamp("VERDADE", VD, 540, 1200, 130, -8), fg_delay=0.9,
         cam="punch", sfx=[("rufo", 0.0, 0.35), ("carimbo", 0.9, 0.45)]),
    dict(at="Primeiro de novembro de 1755.", bg=contador_card("1755", "", cor=AM, sub="1º DE NOVEMBRO"), actors=[A("prof_zeca", "pensativo", 820, 1500, 1.0, flip=True, pose="count")], fg="",
         cam="in", trans="whip_v", sfx=[("tick", 0.0, 0.3), ("sino", 0.4, 0.3)]),
    dict(at="Um terremoto enorme destrói Lisboa,", bg=lisboa_1755(), actors=[A("ines_1755_c", "apavorado", 300, s=1.3, anim="panico"), A("bento_1755_c", "gritando", 780, s=1.3, flip=True, anim="corre", vel=(120, 0))],
         fg=label("LISBOA", 300, 160, AM), fg_delay=0.1, cam="orbit", shake=True, fx="dust", sfx=[("trovao", 0.0, 0.45), ("queda", 0.5, 0.4)]),
    dict(at="em Portugal.", bg=mapa_atlantico(seta=0), actors=[], fg=label("PORTUGAL", 1500, 110, AM), fg_delay=0.1, cam="dolly", sfx=[("pop", 0.0, 0.4), ("whoosh", 0.3, 0.3)]),
    dict(at="Magnitude perto de nove.", bg=contador_card("~9", "MAGNITUDE", cor=VM, sub="UM DOS MAIORES DA HISTÓRIA"), actors=[A("prof_zeca", "apavorado", 830, 1500, 1.0, flip=True, anim="panico", expr2="gritando")], fg=stamp("ENORME", VM, 540, 1700, 110, -8), fg_delay=0.8, cam="punch", shake=True,
         sfx=[("timpano", 0.0, 0.45), ("impact", 0.4, 0.35), ("carimbo", 0.8, 0.4)]),
    dict(at="O mar recua, volta,", bg=oceano_onda(alt=250), actors=[], fg=label("RECUA...", 300, 150, AZ) + label("VOLTA!", 460, 160, BR), fg_delay=0.2, cam="pan_l",
         sfx=[("mar", 0.0, 0.45), ("swoosh_down", 0.5, 0.35)]),
    dict(at="e a onda atravessa o oceano Atlântico inteiro.", bg=mapa_atlantico(seta=1), actors=[ONDA(700, 760, 0.35)], fg=label("ATLÂNTICO", 900, 100, BR), fg_delay=0.3, cam="zoom_out_fast",
         sfx=[("whoosh", 0.0, 0.45), ("mar", 0.3, 0.35)]),
    dict(at="Horas depois, ela chega no Nordeste.", bg=vila_1755(0), actors=[A("bento_1755_c", "pensativo", 540, s=1.5, pose="think")], fg=label("NORDESTE", 300, 150, AM), fg_delay=0.1,
         cam="up", fx="leaves", sfx=[("passarinho", 0.0, 0.3), ("tick", 0.6, 0.3)]),
    dict(at="Em Tamandaré, Pernambuco,", bg=oceano_onda(alt=700), actors=[A("bento_1755_c", "apavorado", 760, 1500, 1.3, anim="corre", vel=(-200, 0), flip=True)], fg=label("TAMANDARÉ", 300, 130, AM) + label("PE", 440, 120, BR),
         fg_delay=0.1, cam="punch", shake=True, sfx=[("splash", 0.2, 0.45), ("susto", 0.0, 0.35)]),
    dict(at="e em Lucena, na Paraíba,", bg=vila_1755(.3), actors=[A("ines_1755_c", "gritando", 540, 1400, 1.4, anim="pula")], fg=label("LUCENA", 300, 160, AM) + label("PB", 450, 120, BR), fg_delay=0.1,
         cam="pan_r", sfx=[("splash", 0.1, 0.4), ("bolhas", 0.5, 0.3)]),
    dict(at="a água sobe quase dois metros.", bg=contador_card("~2", "METROS", cor=AZ, sub="ESTIMATIVA DE ESTUDOS"), actors=[A("jana_salva_c", "apavorado", 820, 1500, 1.0, flip=True, pose="point_up")], fg="",
         cam="in", sfx=[("subida", 0.0, 0.4), ("ding", 0.6, 0.3)]),
    dict(at="Uma carta da época conta", bg=vila_1755(0), actors=[CARTA(540, 900, 1.2, 0.1)], fg=label("CARTA DE 1756", 260, 100, AM), fg_delay=0.2, cam="dolly",
         sfx=[("paper", 0.0, 0.45), ("pencil", 0.4, 0.3)]),
    dict(at="que a enchente entrou terra adentro uma légua.", bg=vila_1755(.8), actors=[A("bento_1755_c", "apavorado", 540, 1250, 1.4, anim="flutua")], fg=label("1 LÉGUA", 420, 160, AZ), fg_delay=0.3,
         cam="pan_l", tint="blue", sfx=[("splash", 0.0, 0.4), ("bolhas", 0.4, 0.35)]),
    dict(at="Uns quatro, cinco quilômetros.", bg=contador_card("4–5", "KM", cor=AM, sub="TERRA ADENTRO, SEGUNDO A CARTA"), actors=[A("bento_1755_c", "apavorado", 830, 1500, 1.0, flip=True, anim="corre", vel=(-160, 0), expr2="gritando")], fg=stamp("LONGE!", VM, 540, 1700, 110, 8), fg_delay=0.9, cam="punch",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.4, 0.3), ("ding", 0.8, 0.35)]),
    dict(at="Um rapaz e uma mulher sumiram.", bg=vila_1755(.5), actors=[A("bento_1755_c", "sad", 540, s=1.5, pose="tired")], fg=label("SUMIRAM", 300, 160, BR) + qm(860, 600, 200), fg_delay=0.3,
         cam="in", tint="night", auto_sfx=False, sfx=[("sino", 0.0, 0.3)]),
    # RE-GANCHO
    dict(at="E aí vem a parte assustadora.", musica="06_tensao", bg=boa_viagem(onda_alt=500), actors=[A("jana_salva_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=label("E AÍ...", 300, 170, VM),
         fg_delay=0.2, cam="zoom_out_fast", flash=True, trans="glitch", sfx=[("glitch", 0.0, 0.45), ("heartbeat", 0.3, 0.4)]),
    dict(at="Imagina isso hoje,", bg=boa_viagem(), actors=[A("jana_salva_c", "pensativo", 540, s=1.5, pose="think")], fg=stamp("HIPÓTESE", AM, 540, 420, 130, -8), fg_delay=0.2, cam="up",
         sfx=[("magia", 0.0, 0.35), ("carimbo", 0.2, 0.4)]),
    dict(at="numa praia lotada de domingo.", bg=boa_viagem(), actors=[A("leo", "rindo", 200, s=1.15, anim="danca"), A("carla", "encantado", 540, s=1.15, pose="victory"), A("beto", "gargalhada", 880, s=1.15, flip=True, pose="arms_wide")],
         fg=label("DOMINGO", 300, 170, AM), fg_delay=0.1, cam="pan_r", fx="confetti", sfx=[("passarinho", 0.0, 0.3), ("risadinha", 0.4, 0.3)]),
    dict(at="Guarda-sol voando,", bg=boa_viagem(onda_alt=600), actors=[GSOL(), A("carla", "gritando", 760, s=1.2, flip=True, anim="panico")], fg=label("VOOU!", 300, 170, BR), fg_delay=0.3, cam="orbit",
         sfx=[("vento", 0.0, 0.45), ("whoosh", 0.3, 0.35)]),
    dict(at="carro boiando no calçadão,", bg=orla_alagada(1.0), actors=[CARRO()], fg=label("BOIANDO", 300, 160, AZ), fg_delay=0.2, cam="pan_l",
         sfx=[("splash", 0.0, 0.4), ("buzina", 0.5, 0.3)]),
    dict(at="gente correndo pro prédio mais alto.", bg=boa_viagem(onda_alt=900), actors=[A("leo", "apavorado", 300, s=1.2, anim="corre", vel=(-160, 0)), A("beto", "gritando", 700, s=1.2, anim="corre", vel=(-160, 0))],
         fg=label("CORRE!", 300, 180, VM), fg_delay=0.1, cam="punch", shake=True, fx="speed", sfx=[("passos", 0.0, 0.45), ("apito", 0.4, 0.35)]),
    dict(at="Isso é hipótese,", bg=mito_verdade_card("TSUNAMI GIGANTE NO RECIFE HOJE", False), actors=[], fg=stamp("HIPÓTESE", AM, 540, 1220, 120, -8), fg_delay=0.5, cam="in",
         sfx=[("duvida", 0.0, 0.35), ("carimbo", 0.5, 0.45)]),
    dict(at="mas a onda de 1755 foi real.", bg=vila_1755(.4), actors=[A("ines_1755_c", "apavorado", 540, s=1.4, pose="scared")], fg=stamp("REAL", VD, 540, 640, 170, -8), fg_delay=0.3, cam="punch",
         sfx=[("carimbo", 0.3, 0.45), ("timpano", 0.0, 0.3)]),
    dict(at="Em 2021, um vulcão nas Canárias acordou,", bg=vulcao_ilha(), actors=[], fg=label("2021", 260, 170, AM) + label("CANÁRIAS", 420, 120, BR), fg_delay=0.1, cam="dolly", fx="embers", shake=True,
         sfx=[("trovao", 0.0, 0.4), ("fogo", 0.3, 0.35)]),
    dict(at="e o Brasil inteiro entrou em pânico", bg=sala_estar(), actors=[A("carla", "apavorado", 300, s=1.4, anim="panico"), PHONE(780, 1000, 1.1, "TSUNAMI?!")], fg=label("PÂNICO", 300, 170, VM), fg_delay=0.1,
         cam="pan_r", shake=True, sfx=[("telefone", 0.0, 0.4), ("susto", 0.3, 0.35)]),
    dict(at="com medo de outra onda.", bg=oceano_onda(alt=900, t="night"), actors=[], fg=qm(540, 500, 260), fg_delay=0.2, cam="zoom_out_fast",
         sfx=[("mar", 0.0, 0.4), ("duvida", 0.3, 0.35)]),
    dict(at="A boa notícia:", musica="09_comedia", bg=boa_viagem(), actors=[A("jana_salva_c", "aliviado", 540, s=1.6, pose="arms_wide")], fg=label("BOA", 280, 170, VD) + label("NOTÍCIA", 440, 150, BR), fg_delay=0.1,
         cam="up", fx="sparkle", sfx=[("ding", 0.0, 0.45), ("aplauso", 0.3, 0.25)]),
    dict(at="o Brasil fica longe das bordas das placas,", bg=mapa_placa(), actors=[A("prof_zeca", "convencido", 820, 1500, 1.1, flip=True, pose="point")], fg=label("LONGE", 1650, 170, VD), fg_delay=0.3,
         cam="in", sfx=[("pop", 0.1, 0.4), ("marimba", 0.5, 0.3)]),
    dict(at="e especialistas dizem que não há por que temer", bg=sala_aula(), actors=[A("prof_zeca", "orgulhoso", 540, s=1.6, pose="salute")], fg=label("PROF. ZECA", 420, 110, AM) + say(540, 560, "SEM PÂNICO!", 520, 150, 56),
         fg_delay=0.2, cam="pan_l", sfx=[("pop", 0.0, 0.4), ("ding", 0.5, 0.3)]),
    dict(at="um tsunami como o do Japão.", bg=versus_card("JAPÃO", "BRASIL", c1=VM, c2=VD, sub1="NA BORDA DA PLACA", sub2="NO MEIO DA PLACA"), actors=[A("jana_salva_c", "piscadinha", 540, 1800, 0.8, anim="pula", expr2="rindo")],
         fg=stamp("SEM PERIGO", VD, 540, 360, 100, -8), fg_delay=0.9, cam="punch", sfx=[("whoosh", 0.0, 0.4), ("pop", 0.5, 0.3)]),
    dict(at="Você correria pro prédio ou pro morro?", bg=versus_card("PRÉDIO", "MORRO", c1=AZ, c2=VD), actors=[A("leo", "confuso", 260, 1800, 0.8, pose="shrug"), A("carla", "pensativo", 820, 1800, 0.8, flip=True, pose="think")],
         fg=qm(540, 360, 200), fg_delay=0.4, cam="in", sfx=[("ding", 0.0, 0.4), ("duvida", 0.5, 0.35)]),
    # LOOP -> "E se uma onda gigante..."
    dict(at="Então, se o mar recuar sem motivo, pensa:", bg=boa_viagem(onda_alt=300), actors=[A("jana_salva_c", "desconfiado", 540, 2050, 2.6, no_gesture=True)], fg=label("E SE...?", 300, 160, AM),
         fg_delay=0.3, cam="zoom_out_fast", trans="flash", sfx=[("riser", 0.0, 0.4), ("mar", 0.3, 0.3)]),
]
