import math
from scene_base import *
from bg5 import stamp
from bg10 import say, broken_heart
from bg28 import contador_card, versus_card
from bg3 import hospital_room
from bg23 import city_day
from bg26 import ruined_city
from bg44 import (praia_lixo, escola_herois, monstro_lodo, robo_gigante, fio_cabelo, estouro_soco, mao_aponta)

LOOK = "quente"
AM, VM, VD, AZ, RS, LJ, RX, BR, AG = "#ffd23a", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ab0", "#ff8a1e", "#b07aff", "#f8f4ec", "#2ad0b0"

# fichas (versão NOSSA, iguais do início ao fim):
# garoto sem poder = garoto_sempoder_c (cabelo azul-marinho, moletom AMARELO, TÊNIS VERMELHO = marca)
# colega explosivo = colega_explosivo_c (cabelo vinho espetado, jaqueta roxa; faíscas = marca)
# herói sorridente = heroi_sorridente_c (enorme, cabelo prata, verde e branco, SOL no peito = marca, cachecol vermelho)
# garota = garota_c (maria-chiquinha verde-água, laranja) | médico = medico | heróis profissionais = heroina, heroi_t
# monstro de lodo = gosma roxo-amarronzada de olhos amarelos | robô = laranja e grafite, 1 olho vermelho
SELO = stamp("QUAL É O ANIME?", VM, 540, 1820, 62, -4)
ML = lambda cx, cy, s=1.0, ag=False: B(lambda t: monstro_lodo(0, 230 * s, s, t=t, agarra=ag), cx, cy, w=int(820 * s), h=int(560 * s))
RG = lambda cx, cy, s=1.0, cai=False: B(lambda t: robo_gigante(0, 560 * s, s, t=t, cai=min(1, t * 1.4) if cai else 0), cx, cy, w=int(1100 * s), h=int(1220 * s))
FIO = lambda cx, cy, s=1.0: B(lambda t: fio_cabelo(0, 0, s, t=t), cx, cy, w=int(300 * s), h=int(160 * s))
SOCO = lambda cx, cy, s=1.0: B(lambda t: estouro_soco(0, 0, s, t=t), cx, cy, w=int(560 * s), h=int(560 * s))
MAO = lambda cx, cy, s=1.0: B(lambda t: mao_aponta(-60 * s, 0, s, t=t), cx, cy, w=int(760 * s), h=int(200 * s))

SCENES = [
    # GANCHO — todo mundo com poder, menos ele
    dict(at="Nesse mundo,", musica="02_misterio_pizzicato", bg=city(), actors=[A("heroina", "convencido", 200, 1300, 1.0, anim="flutua"), A("colega_explosivo_c", "convencido", 880, 1300, 1.0, flip=True, anim="flutua"),
         A("garoto_sempoder_c", "suplicante", 540, 1560, 1.35, pose="tired")], fg=label("SEM PODER", 300, 150, AM) + SELO, fg_delay=0, fg_enter=False, cam="punch", flash=True, fx="sparkle", trans="cut",
         sfx=[("boom", 0.0, 0.45), ("magia", 0.2, 0.35)]),
    dict(at="quase todo mundo nasce com um superpoder.", bg=city_day(), actors=[A("dani", "orgulhoso", 230, 1500, 1.1, anim="flutua"), A("caio", "rindo", 540, 1500, 1.1, anim="pula"), A("pri", "encantado", 850, 1500, 1.05, flip=True, anim="gira")],
         fg=label("SUPERPODER", 300, 140, LJ) + label("versão animada do Studio Anime Flash", 1840, 34, BR), fg_delay=0.1, cam="pan_r", fx="sparkle", sfx=[("magia", 0.0, 0.35), ("whoosh", 0.4, 0.3)]),
    dict(at="Menos ele.", bg=city_day(), actors=[A("garoto_sempoder_c", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg=stamp("ZERO", VM, 540, 520, 150, -8), fg_delay=0.2, cam="punch",
         auto_sfx=False, sfx=[("fracasso", 0.2, 0.35)]),
    dict(at="Oito em cada dez pessoas", bg=contador_card("8 EM 10", "TÊM PODER", cor=AM), actors=[A("garoto_sempoder_c", "envergonhado", 820, 1720, .7, flip=True)], fg="", cam="in",
         sfx=[("tick", 0.0, 0.3), ("ding", 0.5, 0.3)]),
    dict(at="têm um dom especial,", bg=city(), actors=[A("caio", "convencido", 330, 1500, 1.2, anim="flutua"), A("dani", "piscadinha", 760, 1500, 1.2, flip=True, pose="flex")], fg=label("DOM", 300, 160, RX) + label("ESPECIAL", 450, 120, BR),
         fg_delay=0.1, cam="dolly", fx="stars", sfx=[("sparkle", 0.0, 0.35)]),
    dict(at="e herói virou profissão.", bg=city(), actors=[A("heroina", "orgulhoso", 330, 1500, 1.25, pose="salute"), A("heroi_t", "convencido", 760, 1500, 1.3, flip=True, pose="hips")],
         fg=label("PROFISSÃO", 300, 140, AZ) + label("HERÓI", 450, 130, AM), fg_delay=0.1, cam="up", sfx=[("fanfarra", 0.0, 0.3)]),
    # o garoto
    dict(at="Um garoto magrelo", bg=quarto(), actors=[A("garoto_sempoder_c", "encantado", 540, 1500, 1.45)], fg=label("O GAROTO", 300, 150, AM), fg_delay=0.1, cam="zoom_out_fast", trans="whip_v",
         sfx=[("pop", 0.0, 0.3)]),
    dict(at="sonha ser herói,", bg=quarto(True), actors=[A("garoto_sempoder_c", "apaixonado", 540, 2050, 2.6, no_gesture=True)], fg=say(540, 520, "UM DIA!", 360, 130, 64), fg_delay=0.2, cam="in", fx="stars",
         sfx=[("sininhos", 0.0, 0.35)]),
    dict(at="mas o médico dá a notícia:", bg=hospital_room(), actors=[A("medico", "pensativo", 330, 1500, 1.25), A("garoto_sempoder_c", "confuso", 760, 1500, 1.2, flip=True)], fg=label("O MÉDICO", 300, 150, AZ),
         fg_delay=0.1, cam="dolly", sfx=[("heartbeat", 0.0, 0.35)]),
    dict(at="ele nasceu sem nada.", bg=hospital_room(), actors=[A("garoto_sempoder_c", "apavorado", 540, 2050, 2.6, no_gesture=True, expr2="suplicante")], fg=stamp("SEM PODER", VM, 540, 520, 110, -6) + broken_heart(860, 820, 1.0),
         fg_delay=0.3, cam="punch", shake=True, auto_sfx=False, sfx=[("fracasso", 0.3, 0.4)]),
    # o colega
    dict(at="Na escola,", bg=sala_aula(), actors=[A("garoto_sempoder_c", "envergonhado", 540, 1500, 1.3, pose="shy")], fg=label("A ESCOLA", 300, 150, AM), fg_delay=0.1, cam="pan_l", trans="zoom", sfx=[("sino", 0.0, 0.35)]),
    dict(at="o colega explosivo", bg=sala_aula(), actors=[A("colega_explosivo_c", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=label("EXPLOSIVO", 300, 150, VM), fg_delay=0.1, cam="punch", flash=True, fx="sparkle",
         sfx=[("boom", 0.0, 0.4)]),
    dict(at="humilha ele todo dia.", bg=sala_aula(), actors=[A("colega_explosivo_c", "convencido", 330, 1500, 1.3, pose="cross"), A("garoto_sempoder_c", "envergonhado", 780, 1500, 1.15, flip=True, pose="shy")],
         fg=say(330, 620, "SEM PODER? HA!", 520, 130, 52), fg_delay=0.1, cam="dolly", sfx=[("risadinha", 0.0, 0.35)]),
    # o monstro de lodo
    dict(at="Um dia, um monstro de lodo", musica="06_tensao", bg=city(t="dusk"), actors=[ML(540, 1240, 1.3)], fg=label("O MONSTRO", 280, 150, RX), fg_delay=0.1, cam="zoom_out_fast", trans="glitch", shake=True,
         sfx=[("bolhas", 0.0, 0.45), ("rugido", 0.3, 0.35)]),
    dict(at="agarra esse colega na rua.", bg=city(t="dusk"), actors=[ML(540, 1260, 1.25, ag=True), A("colega_explosivo_c", "gritando", 540, 1300, .9, anim="panico")], fg=stamp("PRESO!", VM, 540, 480, 130, -8),
         fg_delay=0.3, cam="punch", shake=True, sfx=[("splash", 0.0, 0.4), ("susto", 0.3, 0.3)]),
    dict(at="Os heróis profissionais ficam parados.", bg=city(t="dusk"), actors=[A("heroina", "confuso", 330, 1500, 1.2, pose="scared"), A("heroi_t", "apavorado", 760, 1500, 1.25, flip=True, pose="cross")],
         fg=stamp("PARADOS", AZ, 520, 540, 110, 6), fg_delay=0.4, cam="dolly", sfx=[("duvida", 0.0, 0.3), ("carimbo", 0.4, 0.35)]),
    dict(at="O garoto sem poder", bg=city(t="dusk"), actors=[A("garoto_sempoder_c", "orgulhoso", 540, 2050, 2.6, no_gesture=True)], fg=label("O GAROTO", 300, 150, AM), fg_delay=0.1, cam="punch",
         sfx=[("heartbeat", 0.0, 0.4)]),
    dict(at="é o único que corre pra ajudar.", bg=city(t="dusk"), actors=[A("garoto_sempoder_c", "gritando", 260, 1500, 1.3, anim="corre", vel=(380, 0))], fg=stamp("CORREU!", AM, 540, 520, 130, -8), fg_delay=0.2,
         cam="pan_r", fx="speed", sfx=[("passos", 0.0, 0.4), ("whoosh", 0.3, 0.35)]),
    # o herói sorridente
    dict(at="Quem vê tudo", musica="03_aventura_epica", bg=city(), actors=[A("heroi_sorridente_c", "desconfiado", 540, 2050, 2.6, no_gesture=True)], fg="", cam="in", trans="whip_v", sfx=[("sting", 0.0, 0.35)]),
    dict(at="é o maior herói do país,", bg=city(), actors=[A("heroi_sorridente_c", "orgulhoso", 540, 1540, 1.9, pose="flex")], fg=label("O MAIOR", 280, 150, AM) + label("HERÓI", 430, 150, VD), fg_delay=0.1, cam="up",
         fx="sparkle", sfx=[("fanfarra", 0.0, 0.4), ("aplauso", 0.3, 0.3)]),
    dict(at="o que vive sorrindo.", bg=city(), actors=[A("heroi_sorridente_c", "gargalhada", 540, 2050, 2.6, no_gesture=True)], fg=label("SORRINDO", 300, 150, AM), fg_delay=0.1, cam="punch",
         sfx=[("risadinha", 0.0, 0.35)]),
    dict(at="E ele guarda um segredo:", bg=rooftop() if False else city(t="night"), actors=[A("heroi_sorridente_c", "pensativo", 540, 1540, 1.7, pose="lean")], fg=label("O SEGREDO", 300, 140, RX) + qm(880, 700, 220),
         fg_delay=0.1, cam="dolly", tint="night", sfx=[("sting", 0.0, 0.35)]),
    dict(at="o poder dele pode ser passado", bg=city(t="night"), actors=[A("heroi_sorridente_c", "convencido", 330, 1540, 1.55, pose="reach"), A("garoto_sempoder_c", "encantado", 800, 1500, 1.15, flip=True)],
         fg=label("PASSAR", 300, 150, AM) + label("O PODER", 450, 130, BR), fg_delay=0.1, cam="orbit", fx="sparkle", sfx=[("magia", 0.0, 0.4)]),
    dict(at="pra outra pessoa.", bg=city(t="night"), actors=[A("garoto_sempoder_c", "encantado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("PRA ELE?", AM, 540, 520, 120, -6), fg_delay=0.2, cam="punch",
         sfx=[("carimbo", 0.2, 0.35)]),
    # RE-GANCHO e treino
    dict(at="Mas o melhor ainda vem.", bg=praia_lixo(), actors=[A("garoto_sempoder_c", "orgulhoso", 540, 1500, 1.5, anim="pula")], fg=label("O MELHOR...", 300, 140, AM), fg_delay=0.1, cam="zoom_out_fast",
         flash=True, trans="flash", sfx=[("subida", 0.0, 0.4), ("sting", 0.4, 0.3)]),
    dict(at="O garoto treina dez meses", bg=contador_card("10", "MESES DE TREINO", cor=LJ), actors=[A("garoto_sempoder_c", "tonto", 820, 1720, .7, flip=True, pose="tired")], fg="", cam="punch",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.4, 0.3), ("ding", 0.8, 0.3)]),
    dict(at="limpando uma praia lotada de lixo,", bg=praia_lixo(), actors=[A("garoto_sempoder_c", "furioso", 420, 1500, 1.3, pose="flex"), A("heroi_sorridente_c", "rindo", 860, 1520, 1.25, flip=True, pose="cross")],
         fg=label("A PRAIA", 300, 160, AZ), fg_delay=0.1, cam="pan_r", sfx=[("mar", 0.0, 0.3), ("queda", 0.5, 0.3)]),
    dict(at="e recebe o poder", bg=praia_lixo(), actors=[A("heroi_sorridente_c", "convencido", 330, 1540, 1.55, pose="reach"), FIO(760, 900, 1.4)], fg=label("O PODER", 300, 150, AM), fg_delay=0.1, cam="in",
         fx="sparkle", sfx=[("magia", 0.0, 0.4)]),
    dict(at="comendo um fio de cabelo do herói.", bg=praia_lixo(), actors=[A("garoto_sempoder_c", "nojo", 540, 2050, 2.6, no_gesture=True, expr2="tonto"), FIO(540, 700, 1.6)], fg=stamp("ECA!", VD, 540, 380, 140, -8),
         fg_delay=0.4, cam="punch", shake=True, sfx=[("mordida", 0.3, 0.45)]),
    # o teste
    dict(at="No teste da escola de heróis,", musica="08_heroico", bg=escola_herois(), actors=[A("garoto_sempoder_c", "apavorado", 380, 1500, 1.2), A("garota_c", "feliz", 760, 1500, 1.15, flip=True)],
         fg=label("O TESTE", 300, 160, AM), fg_delay=0.1, cam="up", trans="whip_v", sfx=[("apito", 0.0, 0.4)]),
    dict(at="aparece um robô gigante.", bg=escola_herois(), actors=[RG(540, 1150, 1.05)], fg=stamp("GIGANTE", VM, 540, 300, 120, -6), fg_delay=0.3, cam="zoom_out_fast", shake=True,
         sfx=[("passos", 0.0, 0.45), ("impact", 0.3, 0.4)]),
    dict(at="Ele salta", bg=escola_herois(), actors=[A("garoto_sempoder_c", "furioso", 540, 1500, 1.5, anim="pula")], fg="", cam="up", fx="speed", sfx=[("whoosh", 0.0, 0.45)]),
    dict(at="e derruba o robô com um soco só,", bg=escola_herois(), actors=[RG(640, 1150, 1.0, cai=True), SOCO(420, 700, 1.2)], fg=stamp("POW!", AM, 300, 360, 150, -10), fg_delay=0.1, cam="punch", flash=True,
         shake=True, sfx=[("impact", 0.0, 0.5), ("queda", 0.6, 0.45)]),
    dict(at="pra salvar uma garota,", bg=escola_herois(), actors=[A("garota_c", "aliviado", 540, 2050, 2.6, no_gesture=True)], fg=label("A GAROTA", 300, 150, AG), fg_delay=0.1, cam="in", fx="hearts",
         sfx=[("harpa", 0.0, 0.35)]),
    dict(at="e quebra o braço e as pernas.", bg=escola_herois(), actors=[A("garoto_sempoder_c", "tonto", 540, 1500, 1.4, anim="cai")], fg=stamp("QUEBROU", VM, 540, 520, 120, 8), fg_delay=0.3, cam="dolly",
         tint="red", auto_sfx=False, sfx=[("queda", 0.0, 0.4), ("carimbo", 0.3, 0.3)]),
    # o herói passa a vez
    dict(at="Anos depois,", musica="05_drama_piano", bg=contador_card("ANOS", "DEPOIS", cor=AZ), actors=[], fg="", cam="punch", trans="zoom", sfx=[("tick", 0.0, 0.3), ("tick", 0.4, 0.3)]),
    dict(at="o herói sorridente gasta o resto da força", bg=ruined_city(), actors=[A("heroi_sorridente_c", "furioso", 540, 1540, 1.8, pose="flex")], fg=label("A ÚLTIMA", 300, 150, LJ) + label("FORÇA", 450, 150, BR),
         fg_delay=0.1, cam="up", fx="sparkle", shake=True, sfx=[("trovao", 0.0, 0.4)]),
    dict(at="na última luta,", bg=ruined_city(), actors=[A("heroi_sorridente_c", "gritando", 540, 2050, 2.6, no_gesture=True), SOCO(820, 760, .9)], fg="", cam="punch", flash=True, shake=True,
         sfx=[("impact", 0.0, 0.5), ("boom", 0.3, 0.4)]),
    dict(at="e aponta pra câmera:", bg=ruined_city(fire=False), actors=[A("heroi_sorridente_c", "tired" if False else "aliviado", 330, 1540, 1.5), MAO(720, 1180, 1.2)], fg="", cam="in",
         sfx=[("whoosh", 0.0, 0.35)]),
    dict(at="agora é a sua vez.", musica="08_heroico", bg=city(), actors=[A("garoto_sempoder_c", "orgulhoso", 540, 2050, 2.6, no_gesture=True)], fg=label("SUA VEZ", 300, 170, AM), fg_delay=0.2, cam="zoom_out_fast",
         fx="confetti", sfx=[("fanfarra", 0.0, 0.45)]),
    # FINAL — descubra qual é
    dict(at="E aí,", bg=contador_card("?", "", cor=VM), actors=[A("garoto_sempoder_c", "confuso", 820, 1720, .7, flip=True)], fg="", cam="punch", flash=True, trans="flash", sfx=[("rufo", 0.0, 0.4)]),
    dict(at="descobriu qual é o anime?", bg=city(), actors=[A("heroi_sorridente_c", "piscadinha", 540, 1540, 1.8, pose="salute")], fg=label("QUAL É", 300, 170, AM) + label("O ANIME?", 470, 170, VM), fg_delay=0.1,
         cam="orbit", fx="sparkle", sfx=[("duvida", 0.0, 0.35), ("ding", 0.5, 0.35)]),
]
