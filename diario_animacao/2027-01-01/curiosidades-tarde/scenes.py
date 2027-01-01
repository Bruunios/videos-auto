import math
from scene_base import *
from bg5 import stamp
from bg10 import say, broken_heart
from bg28 import contador_card, versus_card, lista_card
from bichos import cow, car_p
from bg33 import montanha_neve
from bg47 import lavoura_sul, mapa_rota, gafanhoto, nuvem_gafanhotos, para_brisa, aviao_agricola

LOOK = "quente"
AM, VM, VD, AZ, RS, LJ, RX, BR, AG = "#ffd23a", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ab0", "#ff8a1e", "#b07aff", "#f8f4ec", "#2ad0b0"

# fichas: agrônoma = agronoma_c (boné AMARELO, camisa verde-limão) | agricultor = fazendeiro (chapéu de palha, barba)
# vovó = vovo_lu | motorista = seu_tonho | gafanhoto = verde-oliva com asas rosadas | avião = amarelo com faixa azul
NUV = lambda cx, cy, s=1.0, d=1.0, vx=0: B(lambda t: nuvem_gafanhotos(vx * t, 0, s, t=t, dens=d), cx, cy, w=int(1200 * s) + int(abs(vx) * 3), h=int(640 * s))
GAF = lambda cx, cy, s=1.0, flip=False, come=False, vx=0: B(lambda t: gafanhoto(vx * t, 0, s, t=t, flip=flip, come=come), cx, cy, w=int(600 * s) + int(abs(vx) * 3), h=int(320 * s))
AVI = lambda cx, cy, s=1.0, vx=-300: B(lambda t: aviao_agricola(-vx * .8 + vx * t, 0, s, t=t, flip=vx > 0), cx, cy, w=int(900 * s) + int(abs(vx) * 3), h=int(460 * s))
BRISA = lambda k: B(lambda t: para_brisa(min(1, k + t * .5), t=t), 540, 960, w=1080, h=1920)
OVOS = B(lambda t: "".join(f'<ellipse cx="{x}" cy="{y}" rx="{18 + 4 * math.sin(t * 6 + x)}" ry="28" fill="#f4e0a8" stroke="#221c22" stroke-width="5"/>' for x, y in ((-160, 0), (-60, 20), (40, -10), (140, 14), (240, -6))), 540, 1420, w=700, h=200)

SCENES = [
    # GANCHO — céu preto de gafanhotos sobre a lavoura
    dict(at="E se uma nuvem", musica="01_suspense_pulsante", bg=lavoura_sul(1), actors=[NUV(540, 560, 1.6, 2.2, 60), A("fazendeiro", "apavorado", 540, 1560, 1.35, anim="panico")],
         fg=label("E SE...?", 300, 170, AM), fg_delay=0, fg_enter=False, cam="punch", flash=True, shake=True, trans="cut", sfx=[("vento", 0.0, 0.5), ("susto", 0.2, 0.35)]),
    dict(at="de gafanhotos", bg=lavoura_sul(1), actors=[GAF(540, 1000, 2.2, come=True)], fg=label("GAFANHOTOS", 300, 120, VD) + label("versão animada do ImaginaSó", 1840, 34, BR), fg_delay=0.1, cam="in", sfx=[("whoosh", 0.0, 0.4), ("mordida", 0.5, 0.3)]),
    dict(at="cobrisse o céu do Sul?", bg=lavoura_sul(1), actors=[NUV(540, 700, 1.5, 2.0, -80), A("vovo_lu", "gritando", 300, 1520, 1.2, anim="corre", vel=(160, 0))], fg=stamp("CÉU DO SUL", RX, 540, 380, 110, -6), fg_delay=0.2, cam="up",
         sfx=[("vento", 0.0, 0.4)]),
    dict(at="Ao meio-dia,", bg=lavoura_sul(0), actors=[A("agronoma_c", "encantado", 540, 1500, 1.45, pose="point")], fg=label("MEIO-DIA", 300, 150, AM), fg_delay=0.1, cam="zoom_out_fast", sfx=[("sino", 0.0, 0.35)]),
    dict(at="o sol some", bg=lavoura_sul(1), actors=[NUV(540, 360, 1.2, 1.8, 120), A("agronoma_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("SUMIU!", VM, 540, 760, 130, 8), fg_delay=0.3, cam="punch", tint="night",
         sfx=[("susto", 0.0, 0.35)]),
    dict(at="atrás de milhões de asas.", bg=lavoura_sul(1), actors=[NUV(300, 500, 1.0, 1.5, 150), NUV(760, 800, .9, 1.4, -120), GAF(540, 1300, 1.3, vx=200)], fg=label("MILHÕES", 300, 160, LJ), fg_delay=0.1, cam="pan_r",
         sfx=[("vento", 0.0, 0.4), ("whoosh", 0.6, 0.3)]),
    dict(at="E isso quase aconteceu.", bg=lavoura_sul(0), actors=[A("agronoma_c", "desconfiado", 330, 1500, 1.3, pose="cross"), A("fazendeiro", "confuso", 770, 1500, 1.3, flip=True, pose="think")],
         fg=stamp("QUASE!", AM, 540, 480, 140, -6), fg_delay=0.3, cam="dolly", sfx=[("carimbo", 0.3, 0.35)]),
    # o caso real de 2020
    dict(at="Em junho de dois mil e vinte,", bg=contador_card("2020", "JUNHO", cor=AM), actors=[GAF(400, 1500, 1.0, vx=160), propP(stamp("CASO REAL", VM, 0, 0, 100, -6), 540, 1300, 700, 260, "float", t_in=0.6), A("agronoma_c", "convencido", 880, 1720, .6, flip=True, anim="pula")], fg="", cam="in", trans="flash",
         sfx=[("tick", 0.0, 0.3), ("carimbo", 0.6, 0.35), ("ding", 1.2, 0.3)]),
    dict(at="uma nuvem gigante", bg=lavoura_sul(1), actors=[NUV(540, 700, 1.4, 2.0, -120)], fg=stamp("GIGANTE", VM, 540, 1300, 130, -6), fg_delay=0.3, cam="zoom_out_fast", sfx=[("vento", 0.0, 0.4), ("carimbo", 0.3, 0.3)]),
    dict(at="saiu do Paraguai,", bg=mapa_rota(0), actors=[NUV(300, 480, .35, 1.2, 40), GAF(760, 1500, .8, vx=-80)], fg=label("PARAGUAI", 1650, 110, AM), fg_delay=0.1, cam="pan_l", sfx=[("whoosh", 0.0, 0.35)]),
    dict(at="cruzou a Argentina", bg=mapa_rota(.5), actors=[NUV(280, 860, .35, 1.2, 30)], fg=label("ARGENTINA", 1650, 110, AZ), fg_delay=0.1, cam="up", sfx=[("whoosh", 0.0, 0.35)]),
    dict(at="e chegou a uns cem quilômetros", bg=mapa_rota(1), actors=[NUV(400, 1060, .35, 1.2, 20), propP(stamp("100 KM", VM, 0, 0, 110, -6), 740, 1500, 600, 260, "float", t_in=0.4)], fg="", cam="punch",
         sfx=[("rufo", 0.0, 0.3), ("carimbo", 0.5, 0.35)]),
    dict(at="de Uruguaiana, no Rio Grande do Sul.", bg=lavoura_sul(0), actors=[A("fazendeiro", "apavorado", 540, 1500, 1.45, pose="scared"), NUV(540, 300, .6, 1.0, 50)], fg=label("RIO GRANDE", 300, 130, VD) + label("DO SUL", 440, 130, BR),
         fg_delay=0.1, cam="zoom_out_fast", sfx=[("susto", 0.2, 0.3)]),
    dict(at="O governo declarou emergência", bg=lavoura_sul(0), actors=[A("agronoma_c", "gritando", 540, 2050, 2.6, no_gesture=True)], fg=stamp("EMERGÊNCIA", VM, 540, 520, 110, -6), fg_delay=0.2, cam="punch", shake=True,
         sfx=[("apito", 0.0, 0.35), ("carimbo", 0.4, 0.35)]),
    dict(at="no Rio Grande do Sul e em Santa Catarina.", bg=lista_card("EMERGÊNCIA", ["RIO GRANDE DO SUL", "SANTA CATARINA"], ativo=1, cor=VM), actors=[GAF(880, 1700, .6, flip=True)], fg="", cam="pan_r",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.6, 0.3)]),
    # imagina
    dict(at="Agora imagina", musica="06_tensao", bg=lavoura_sul(0), actors=[A("fazendeiro", "pensativo", 540, 2050, 2.6, no_gesture=True)], fg=label("IMAGINA", 300, 160, AM), fg_delay=0.1, cam="in", trans="whip_v",
         sfx=[("sting", 0.0, 0.35)]),
    dict(at="que ela cruzasse a fronteira.", bg=lavoura_sul(1), actors=[NUV(200, 600, 1.0, 1.6, 300)], fg=stamp("CRUZOU", VM, 540, 1300, 130, 6), fg_delay=0.4, cam="orbit", shake=True, sfx=[("vento", 0.0, 0.45), ("boom", 0.4, 0.35)]),
    dict(at="Cada gafanhoto come por dia", bg=lavoura_sul(0), actors=[GAF(540, 1050, 2.4, come=True)], fg=label("1 DIA", 300, 160, AM), fg_delay=0.1, cam="punch", sfx=[("mordida", 0.2, 0.35), ("mordida", 0.8, 0.3)]),
    dict(at="quase o próprio peso em folhas.", bg=versus_card("ELE", "O QUE COME", c1=VD, c2=LJ, sub1="O PESO DELE", sub2="QUASE IGUAL"), actors=[GAF(300, 1250, .7), propP(stamp("= PESO", AM, 0, 0, 90, -4), 540, 1620, 700, 260, "float", t_in=0.6)], fg="",
         cam="in", sfx=[("moeda", 0.0, 0.3), ("ding", 0.7, 0.3)]),
    dict(at="Juntos, comem num dia a colheita", bg=lavoura_sul(1), actors=[NUV(540, 900, 1.2, 2.0, 80), A("vovo_lu", "apavorado", 820, 1520, 1.1, flip=True, anim="panico")], fg=label("JUNTOS", 300, 160, LJ), fg_delay=0.1, cam="pan_l",
         sfx=[("mordida", 0.0, 0.35), ("mordida", 0.4, 0.3), ("mordida", 0.8, 0.3)]),
    dict(at="que alimentaria duas mil e quinhentas pessoas.", bg=contador_card("2.500", "PESSOAS POR DIA", cor=VM), actors=[A("fazendeiro", "apavorado", 180, 1720, .7, anim="pula"), A("vovo_lu", "tonto", 900, 1720, .7, flip=True)], fg="", cam="punch",
         sfx=[("tick", 0.0, 0.3), ("impact", 0.8, 0.35)]),
    dict(at="Trigo,", bg=lavoura_sul(0), actors=[GAF(400, 1250, 1.2, come=True), GAF(760, 1350, 1.0, flip=True, come=True)], fg=stamp("TRIGO", AM, 540, 500, 140, -6), fg_delay=0.1, cam="in", sfx=[("mordida", 0.0, 0.35)]),
    dict(at="aveia,", bg=lavoura_sul(0), actors=[GAF(300, 1150, 1.1, come=True), GAF(760, 1300, 1.2, flip=True, come=True)], fg=stamp("AVEIA", LJ, 540, 500, 140, 6), fg_delay=0.1, cam="pan_r", sfx=[("mordida", 0.0, 0.35)]),
    dict(at="pasto...", bg=lavoura_sul(0), actors=[B(lambda t: cow(0, 0, 1.2, t=t), 760, 1380, w=700, h=600), GAF(300, 1200, 1.0, come=True)], fg=stamp("PASTO", VD, 540, 500, 140, -4), fg_delay=0.1, cam="up", sfx=[("mugido", 0.2, 0.3)]),
    dict(at="tudo vira talo.", bg=lavoura_sul(2), actors=[A("fazendeiro", "suplicante", 540, 1500, 1.45, pose="tired")], fg=stamp("SÓ TALO", VM, 540, 520, 130, 8), fg_delay=0.3, cam="zoom_out_fast", auto_sfx=False,
         sfx=[("fracasso", 0.3, 0.35)]),
    dict(at="Na estrada, o para-brisa", bg=lavoura_sul(1), actors=[B(lambda t: car_p(-500 + t * 620, 0, 1.4, c="#3a7ad8", giro=t * 700), 540, 1420, w=1300, h=420), NUV(540, 800, .9, 1.5, -100)], fg=label("NA ESTRADA", 300, 130, BR),
         fg_delay=0.1, cam="pan_l", sfx=[("motor", 0.0, 0.35), ("buzina", 0.7, 0.3)]),
    dict(at="fica coberto de insetos.", bg=lavoura_sul(1), actors=[BRISA(.3)], fg=stamp("NÃO DÁ PRA VER", VM, 540, 300, 80, -4), fg_delay=0.5, cam="punch", shake=True, sfx=[("splash", 0.0, 0.3), ("buzina", 0.6, 0.35)]),
    # re-gancho
    dict(at="Mas o pior ainda vem.", bg=lavoura_sul(1), actors=[A("agronoma_c", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=label("O PIOR", 300, 160, VM), fg_delay=0.1, cam="in", trans="glitch", tint="night",
         sfx=[("timpano", 0.0, 0.4)]),
    dict(at="Se a nuvem pousa,", bg=lavoura_sul(0), actors=[NUV(540, 1100, 1.0, 1.4, 0), A("agronoma_c", "desconfiado", 200, 1500, 1.0)], fg=label("POUSOU", 300, 150, AM), fg_delay=0.1, cam="dolly", sfx=[("queda", 0.0, 0.35)]),
    dict(at="ela bota ovos no chão.", bg=lavoura_sul(0), actors=[OVOS, GAF(540, 1250, 1.3)], fg=stamp("OVOS", AM, 540, 520, 150, -6), fg_delay=0.3, cam="punch", sfx=[("pop", 0.2, 0.3), ("pop", 0.5, 0.3), ("pop", 0.8, 0.3)]),
    dict(at="E semanas depois", bg=contador_card("3", "SEMANAS DEPOIS", cor=RX), actors=[GAF(540, 1700, .6, vx=80)], fg="", cam="in", sfx=[("despertador", 0.0, 0.3)]),
    dict(at="nasce outra nuvem,", bg=lavoura_sul(1), actors=[NUV(540, 1200, .6 , 1.0, 0), NUV(540, 700, 1.0, 1.5, 40)], fg=label("OUTRA", 300, 160, LJ), fg_delay=0.1, cam="up", sfx=[("subida", 0.0, 0.35)]),
    dict(at="ainda maior.", bg=lavoura_sul(1), actors=[NUV(540, 800, 1.6, 2.4, -60)], fg=stamp("MAIOR!", VM, 540, 1400, 160, 8), fg_delay=0.2, cam="zoom_out_fast", shake=True, flash=True, sfx=[("boom", 0.0, 0.45)]),
    dict(at="O agricultor acorda", bg=lavoura_sul(2), actors=[A("fazendeiro", "dormindo", 540, 1500, 1.45, expr2="apavorado", pose="tired")], fg=label("O AGRICULTOR", 300, 110, AM), fg_delay=0.1, cam="in",
         sfx=[("galo", 0.0, 0.35)]),
    dict(at="e a lavoura sumiu.", bg=lavoura_sul(2), actors=[A("fazendeiro", "gritando", 540, 2050, 2.6, no_gesture=True)], fg=stamp("SUMIU", VM, 540, 520, 150, -8), fg_delay=0.3, cam="punch", sfx=[("fracasso", 0.2, 0.35)]),
    # história
    dict(at="E isso não é novidade:", musica="03_aventura_epica", bg=contador_card("1930", "E 1940", cor=AM), actors=[A("vovo_lu", "convencido", 860, 1720, .7, flip=True, pose="point")], fg="", cam="pan_r", trans="zoom", look="vintage",
         sfx=[("harpa", 0.0, 0.35)]),
    dict(at="nos anos trinta e quarenta,", bg=lavoura_sul(0), actors=[A("vovo_lu", "pensativo", 540, 1500, 1.4, pose="think")], fg=label("ANOS 30", 300, 150, AM) + label("E 40", 450, 150, BR), fg_delay=0.1, cam="dolly", look="vintage",
         sfx=[("pencil", 0.0, 0.3)]),
    dict(at="gafanhotos já destruíram arrozais no Sul.", bg=lavoura_sul(2), actors=[GAF(300, 1200, 1.1, come=True), GAF(780, 1300, 1.0, flip=True, come=True), NUV(540, 500, .8, 1.2, 60)], fg=stamp("ARROZ", VM, 540, 820, 130, -6), fg_delay=0.4,
         cam="orbit", look="vintage", sfx=[("mordida", 0.0, 0.35), ("carimbo", 0.6, 0.3)]),
    # a boa notícia
    dict(at="A boa notícia:", bg=lavoura_sul(0), actors=[A("agronoma_c", "aliviado", 540, 1500, 1.45, pose="victory")], fg=stamp("BOA NOTÍCIA", VD, 540, 520, 100, -6), fg_delay=0.2, cam="zoom_out_fast", fx="sparkle",
         sfx=[("sparkle", 0.0, 0.35)]),
    dict(at="o frio segura eles,", bg=montanha_neve(), actors=[GAF(540, 1300, 1.6), A("agronoma_c", "orgulhoso", 200, 1500, .9, anim="flutua")], fg=label("FRIO", 300, 170, AZ), fg_delay=0.1, cam="in", fx="snow", sfx=[("vento", 0.0, 0.3), ("tontura", 0.5, 0.3)]),
    dict(at="e aviões com veneno", bg=lavoura_sul(1), actors=[AVI(540, 600, 1.1, -320), NUV(700, 900, .8, 1.2, 0)], fg=label("AVIÕES", 300, 160, AM), fg_delay=0.1, cam="pan_l", sfx=[("motor", 0.0, 0.4)]),
    dict(at="conseguem parar a nuvem.", bg=lavoura_sul(0), actors=[AVI(540, 500, .9, 320), A("fazendeiro", "gargalhada", 330, 1500, 1.2, anim="danca"), A("agronoma_c", "orgulhoso", 770, 1500, 1.2, flip=True, pose="victory")],
         fg=stamp("PAROU!", VD, 540, 900, 130, 6), fg_delay=0.4, cam="up", fx="confetti", sfx=[("aplauso", 0.3, 0.35)]),
    # pergunta + loop
    dict(at="Você ficaria pra salvar a lavoura,", bg=versus_card("FICAR", "FUGIR", c1=VD, c2=VM, sub1="SALVAR A LAVOURA", sub2="CORRER"), actors=[A("fazendeiro", "furioso", 260, 1720, .7, anim="pula"), A("vovo_lu", "apavorado", 820, 1720, .7, flip=True, anim="panico"), propP(qm(0, 0, 200), 540, 1400, 300, 300, "float", t_in=0.5)], fg="", cam="in",
         sfx=[("tick", 0.0, 0.3), ("ding", 0.5, 0.3), ("pop", 0.9, 0.3)]),
    dict(at="ou fugia correndo?", bg=lavoura_sul(1), actors=[A("vovo_lu", "apavorado", 540, 1500, 1.3, anim="corre", vel=(-260, 0)), NUV(700, 600, 1.0, 1.5, -100)], fg=qm(880, 900, 220), fg_delay=0.1, cam="pan_r",
         sfx=[("passos", 0.0, 0.35)]),
    dict(at="Porque o céu já está escurecendo.", bg=lavoura_sul(1), actors=[NUV(540, 500, 1.3, 1.8, 80), A("agronoma_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=label("ESCURECENDO", 300, 110, RX), fg_delay=0.1,
         cam="punch", tint="night", sfx=[("vento", 0.0, 0.4), ("trovao", 0.8, 0.3)]),
]
