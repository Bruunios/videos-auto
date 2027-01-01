import math
from scene_base import *
from bg5 import stamp
from bg10 import say, broken_heart
from bg28 import contador_card, versus_card, lista_card
from bg42 import mar_barco
from bg46 import (ilha_viking, enseada, arena_grade, ninho_vulcao, ceu_nuvens, dragao_noite, dragao_montanha, ovelha, lancador)

LOOK = "quente"
AM, VM, VD, AZ, RS, LJ, RX, BR, AG = "#ffd23a", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ab0", "#ff8a1e", "#b07aff", "#f8f4ec", "#2ad0b0"

# fichas (versão NOSSA, iguais do início ao fim):
# filho do chefe = filho_chefe_c (loiro-palha bagunçado, túnica verde-musgo, colete de couro, ÓCULOS DE INVENTOR = marca)
# chefe = chefe_viking_c (enorme, cabelo e barba pretos, casaco cinza, EMBLEMA verde) | vikings = viking_c, marcao, seu_tonho
# guerreira = guerreira_viking_c (tranças, azul-petróleo, faixa vermelha)
# dragão da noite = azul-ardósia, olhos ÂMBAR, aleta nova VERMELHA no rabo (marca) | dragão-montanha = ferrugem, chifres creme
SELO = stamp("QUAL É O FILME?", VM, 540, 1820, 62, -4)
DN = lambda cx, cy, s=1.0, **k: B(lambda t: dragao_noite(0, 300 * s, s, t=t, **k), cx, cy, w=int(1200 * s), h=int(760 * s))
DNV = lambda x0, vx, cy, s=1.0, **k: B(lambda t: dragao_noite(x0 - 350 + vx * t, 300 * s + 20 * math.sin(t * 4), s, t=t, voa=True, **k), 540, cy, w=1500, h=int(760 * s))
DM = lambda cx, cy, s=1.0, **k: B(lambda t: dragao_montanha(0, 200 * s, s, t=t, **k), cx, cy, w=int(1300 * s), h=int(1300 * s))
DMC = lambda cx, cy, s=1.0: B(lambda t: dragao_montanha(0, 200 * s, s, t=t, ruge=True, cai=min(1, t * 1.3)), cx, cy, w=int(1300 * s), h=int(1700 * s))
OV = lambda cx, cy, s=1.0, voa=False, vy=0: B(lambda t: ovelha(0, -vy * t, s, t=t, voa=voa), cx, cy, w=int(320 * s), h=int(300 * s) + int(abs(vy) * 2))
LAN = lambda cx, cy, s=1.0, disp=False: B(lambda t: lancador(0, 120 * s, s, t=t, dispara=disp and t > .3), cx, cy, w=int(700 * s), h=int(700 * s))

SCENES = [
    # GANCHO — o garoto voando no dragão sobre a vila que caça dragões
    dict(at="Nessa ilha,", musica="07_investigacao", bg=ilha_viking("night", True), actors=[DN(540, 1060, 1.0, voa=True, rabo_novo=True, sela=True), A("filho_chefe_c", "gritando", 540, 1060, .8, anim="flutua"),
         A("viking_c", "apavorado", 200, 1560, 1.1, pose="scared"), A("marcao", "furioso", 880, 1560, 1.1, flip=True, pose="point")],
         fg=label("NESSA ILHA", 300, 140, AM) + SELO, fg_delay=0, fg_enter=False, cam="punch", flash=True, fx="speed", trans="cut", sfx=[("rugido", 0.0, 0.45), ("whoosh", 0.2, 0.4)]),
    dict(at="matar um dragão", bg=ilha_viking(), actors=[A("viking_c", "furioso", 330, 1500, 1.35, pose="fist_up"), A("guerreira_viking_c", "furioso", 780, 1500, 1.3, flip=True, pose="fist_up")],
         fg=label("CAÇAR", 280, 150, VM) + label("DRAGÕES", 430, 140, BR) + label("versão animada do Filme em Minutos", 1840, 34, BR), fg_delay=0.1, cam="pan_r", sfx=[("timpano", 0.0, 0.35)]),
    dict(at="é o que faz de você alguém.", bg=ilha_viking(), actors=[A("viking_c", "orgulhoso", 540, 2050, 2.6, no_gesture=True)], fg=stamp("HERÓI", AM, 540, 520, 150, -8), fg_delay=0.2, cam="punch",
         sfx=[("fanfarra", 0.0, 0.35), ("carimbo", 0.2, 0.3)]),
    dict(at="E o filho do chefe", bg=ilha_viking(), actors=[A("filho_chefe_c", "envergonhado", 540, 1500, 1.45, pose="shy")], fg=label("O FILHO", 280, 150, AG) + label("DO CHEFE", 430, 130, BR), fg_delay=0.1,
         cam="zoom_out_fast", trans="whip_v", sfx=[("pop", 0.0, 0.3)]),
    dict(at="não consegue.", bg=ilha_viking(), actors=[A("filho_chefe_c", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg=stamp("NÃO CONSEGUE", VM, 540, 520, 100, -6) + broken_heart(880, 820, .9), fg_delay=0.2,
         cam="in", auto_sfx=False, sfx=[("fracasso", 0.2, 0.4)]),
    # a guerra
    dict(at="Os vikings dali vivem em guerra:", bg=versus_card("VIKINGS", "DRAGÕES", c1=LJ, c2=RX), actors=[A("viking_c", "furioso", 280, 1500, .8, flip=False)], fg="", cam="in", trans="flash",
         sfx=[("impact", 0.0, 0.35), ("rugido", 0.6, 0.3)]),
    dict(at="toda noite,", bg=ilha_viking("night"), actors=[DNV(0, 500, 700, .6)], fg=label("TODA NOITE", 280, 140, AZ), fg_delay=0.1, cam="pan_r", tint="night", sfx=[("rugido", 0.0, 0.35), ("vento", 0.3, 0.3)]),
    dict(at="os dragões roubam as ovelhas", bg=ilha_viking("night"), actors=[OV(360, 1400, 1.0, True, 260), OV(700, 1440, .9, True, 200), DN(760, 600, .55, voa=True)],
         fg=label("AS OVELHAS", 280, 130, BR), fg_delay=0.1, cam="up", tint="night", sfx=[("pop", 0.0, 0.3), ("whoosh", 0.5, 0.35)]),
    dict(at="e queimam as casas.", bg=ilha_viking("night", True), actors=[A("guerreira_viking_c", "apavorado", 330, 1500, 1.2, anim="panico"), A("marcao", "gritando", 780, 1500, 1.2, flip=True, anim="corre", vel=(-200, 0))],
         fg=stamp("FOGO!", LJ, 540, 520, 150, 8), fg_delay=0.2, cam="dolly", shake=True, sfx=[("fogo", 0.0, 0.4), ("susto", 0.3, 0.3)]),
    # o garoto
    dict(at="O garoto é magrelo, desastrado,", bg=ilha_viking(), actors=[A("filho_chefe_c", "tonto", 540, 1500, 1.45, anim="cai")], fg=label("MAGRELO", 280, 150, AM) + label("DESASTRADO", 430, 110, BR),
         fg_delay=0.1, cam="pan_l", sfx=[("queda", 0.4, 0.4), ("boing", 0.8, 0.3)]),
    dict(at="e vive inventando máquinas.", bg=ilha_viking(), actors=[A("filho_chefe_c", "orgulhoso", 300, 1500, 1.3, pose="point"), LAN(760, 1300, 1.0)], fg=label("INVENTOR", 280, 150, AG), fg_delay=0.1,
         cam="orbit", fx="sparkle", sfx=[("click", 0.0, 0.35), ("ding", 0.6, 0.3)]),
    dict(at="Uma noite,", bg=ilha_viking("night"), actors=[LAN(540, 1300, 1.3, True)], fg=label("UMA NOITE", 280, 150, AZ), fg_delay=0.1, cam="in", tint="night", sfx=[("whoosh", 0.3, 0.4)]),
    dict(at="ele derruba o dragão mais temido de todos,", bg=ilha_viking("night"), actors=[DNV(0, 700, 700, .7, expr="bravo"), A("filho_chefe_c", "gritando", 300, 1500, 1.2, pose="victory")],
         fg=stamp("ACERTOU!", AM, 540, 520, 120, -8), fg_delay=0.6, cam="pan_r", flash=True, fx="stars", sfx=[("impact", 0.6, 0.4), ("rugido", 0.8, 0.3)]),
    dict(at="um que ninguém nunca viu de perto.", bg=ilha_viking("night"), actors=[A("filho_chefe_c", "desconfiado", 540, 2050, 2.6, no_gesture=True)], fg=label("NINGUÉM", 280, 150, BR) + label("VIU", 430, 150, AM) + qm(860, 760, 220),
         fg_delay=0.1, cam="punch", tint="night", sfx=[("sting", 0.0, 0.35)]),
    # a floresta
    dict(at="Na floresta,", bg=floresta(), actors=[A("filho_chefe_c", "pensativo", 300, 1500, 1.3, anim="corre", vel=(220, 0))], fg=label("A FLORESTA", 280, 130, VD), fg_delay=0.1, cam="pan_r", trans="zoom",
         fx="leaves", sfx=[("passos", 0.0, 0.4), ("passarinho", 0.4, 0.25)]),
    dict(at="ele encontra o bicho preso.", bg=floresta(), actors=[DN(540, 1150, 1.0, preso=True, expr="bravo")], fg=stamp("PRESO", VM, 540, 420, 130, -6), fg_delay=0.3, cam="zoom_out_fast", shake=True,
         sfx=[("rugido", 0.0, 0.45)]),
    dict(at="Tenta matar,", bg=floresta(), actors=[A("filho_chefe_c", "furioso", 540, 2050, 2.6, no_gesture=True, expr2="apavorado")], fg="", cam="in", sfx=[("heartbeat", 0.0, 0.45)]),
    dict(at="mas não consegue.", bg=floresta(), actors=[A("filho_chefe_c", "suplicante", 330, 1500, 1.3, pose="shy"), DN(780, 1200, .6, preso=True, expr="triste")], fg=stamp("NÃO CONSEGUE", AZ, 540, 520, 100, 6),
         fg_delay=0.2, cam="dolly", sfx=[("duvida", 0.0, 0.35)]),
    dict(at="E solta.", bg=floresta(), actors=[DN(540, 1050, 1.1, expr="bravo"), A("filho_chefe_c", "apavorado", 860, 1500, .9, flip=True, anim="cai")], fg=stamp("SOLTOU", AM, 540, 420, 130, -8), fg_delay=0.1,
         cam="punch", flash=True, shake=True, sfx=[("rugido", 0.0, 0.45), ("queda", 0.4, 0.3)]),
    # a amizade
    dict(at="O dragão perdeu um pedaço do rabo", musica="05_drama_piano", bg=enseada(), actors=[DN(540, 1150, 1.0, expr="triste")], fg=label("SEM UM", 280, 150, BR) + label("PEDAÇO", 430, 140, AM),
         fg_delay=0.1, cam="in", sfx=[("harpa", 0.0, 0.3)]),
    dict(at="e não consegue mais voar.", bg=enseada(), actors=[B(lambda t: dragao_noite(0, 300 - 120 * abs(math.sin(t * 3.5)), .8, t=t, voa=True, expr="triste"), 540, 1150, w=960, h=760)],
         fg=stamp("NÃO VOA", VM, 540, 460, 130, 6), fg_delay=0.3, cam="dolly", sfx=[("boing", 0.2, 0.35), ("fracasso", 0.8, 0.3)]),
    dict(at="Então o garoto constrói um rabo novo", bg=enseada(), actors=[A("filho_chefe_c", "orgulhoso", 300, 1500, 1.25, pose="count"), DN(780, 1200, .6, rabo_novo=True)], fg=label("RABO NOVO", 280, 140, VM),
         fg_delay=0.1, cam="orbit", fx="sparkle", sfx=[("pencil", 0.0, 0.35), ("ding", 0.8, 0.3)]),
    dict(at="e uma sela,", bg=enseada(), actors=[DN(540, 1150, 1.1, rabo_novo=True, sela=True)], fg=label("A SELA", 280, 160, AM), fg_delay=0.1, cam="punch", sfx=[("click", 0.0, 0.35)]),
    dict(at="e os dois aprendem a voar juntos.", bg=ceu_nuvens(), actors=[DN(540, 1000, .95, voa=True, rabo_novo=True, sela=True), A("filho_chefe_c", "gargalhada", 540, 960, .8, anim="flutua")],
         fg=label("VOANDO!", 280, 160, AM), fg_delay=0.1, cam="up", fx="speed", sfx=[("whoosh", 0.0, 0.45), ("vento", 0.3, 0.3)]),
    # o treino
    dict(at="No treino de caçar dragões,", bg=arena_grade(), actors=[A("guerreira_viking_c", "convencido", 230, 1500, 1.15, pose="hips"), A("filho_chefe_c", "confuso", 540, 1500, 1.2), A("kenji", "apavorado", 860, 1500, 1.1, flip=True, pose="scared")],
         fg=label("O TREINO", 280, 150, AM), fg_delay=0.1, cam="pan_l", trans="whip_v", sfx=[("apito", 0.0, 0.35)]),
    dict(at="ele vira o melhor da turma,", bg=arena_grade(), actors=[A("filho_chefe_c", "orgulhoso", 540, 1500, 1.5, pose="victory")], fg=stamp("O MELHOR", AM, 540, 520, 130, -8), fg_delay=0.2, cam="up",
         fx="confetti", sfx=[("aplauso", 0.0, 0.4), ("fanfarra", 0.3, 0.3)]),
    dict(at="usando os truques que aprendeu com o amigo.", bg=lista_card("TRUQUES", ["COCEIRA", "CAPIM", "CARINHO"], ativo=2, cor=AG), actors=[A("filho_chefe_c", "piscadinha", 820, 1720, .7, flip=True)], fg="",
         cam="in", sfx=[("tick", 0.0, 0.3), ("tick", 0.5, 0.3), ("ding", 1.0, 0.3)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem.", musica="01_suspense_pulsante", bg=ilha_viking("night"), actors=[A("chefe_viking_c", "desconfiado", 540, 2050, 2.6, no_gesture=True)], fg=label("O PIOR", 280, 160, VM) + label("AINDA VEM", 430, 120, BR),
         fg_delay=0.1, cam="punch", trans="glitch", flash=True, tint="red", sfx=[("sting", 0.0, 0.45), ("trovao", 0.3, 0.3)]),
    dict(at="O pai descobre também,", bg=ilha_viking(), actors=[A("chefe_viking_c", "furioso", 330, 1540, 1.6, pose="point"), A("filho_chefe_c", "apavorado", 820, 1500, 1.1, flip=True, pose="scared")],
         fg=label("O CHEFE", 280, 150, VD), fg_delay=0.1, cam="dolly", shake=True, sfx=[("susto", 0.0, 0.4)]),
    dict(at="e usa o dragão pra achar o ninho.", bg=mar_barco("night"), actors=[DN(540, 1100, .8, preso=True, expr="bravo")], fg=label("O NINHO", 280, 160, LJ), fg_delay=0.1, cam="pan_r", tint="night",
         sfx=[("mar", 0.0, 0.35), ("rugido", 0.6, 0.3)]),
    dict(at="Lá dentro vive", bg=ninho_vulcao(), actors=[A("viking_c", "apavorado", 330, 1500, 1.2, pose="scared"), A("chefe_viking_c", "desconfiado", 780, 1540, 1.4, flip=True, pose="cross")], fg=qm(540, 700, 280), fg_delay=0.1,
         cam="in", sfx=[("rufo", 0.0, 0.4)]),
    dict(at="um dragão do tamanho", bg=ninho_vulcao(), actors=[DM(540, 900, 1.05, ruge=True)], fg=label("GIGANTE", 280, 170, VM), fg_delay=0.2, cam="zoom_out_fast", shake=True, flash=True,
         sfx=[("rugido", 0.0, 0.5), ("boom", 0.2, 0.4)]),
    dict(at="de uma montanha.", bg=ninho_vulcao(), actors=[DM(540, 1000, .8), A("viking_c", "apavorado", 250, 1560, .9, anim="panico"), A("chefe_viking_c", "gritando", 860, 1560, 1.0, flip=True, pose="scared")], fg=stamp("MONTANHA", LJ, 540, 480, 120, 6), fg_delay=0.2, cam="up", shake=True, sfx=[("rugido", 0.0, 0.4), ("carimbo", 0.2, 0.3)]),
    dict(at="O garoto e o amigo", bg=ceu_nuvens(), actors=[A("filho_chefe_c", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=label("OS DOIS", 280, 160, AM), fg_delay=0.1, cam="punch", sfx=[("heartbeat", 0.0, 0.4)]),
    dict(at="fazem o gigante mergulhar,", bg=ceu_nuvens(), actors=[DN(540, 1050, .9, voa=True, rabo_novo=True, sela=True), A("filho_chefe_c", "furioso", 540, 1010, .75, anim="flutua")],
         fg=stamp("MERGULHA!", AM, 540, 480, 120, -8), fg_delay=0.2, cam="orbit", fx="speed", sfx=[("riser", 0.0, 0.4), ("whoosh", 0.6, 0.4)]),
    dict(at="e ele se espatifa no chão.", bg=ninho_vulcao(), actors=[DMC(540, 900, 1.0)], fg=stamp("BUM!", LJ, 540, 420, 170, 8), fg_delay=0.5, cam="punch", flash=True, shake=True,
         sfx=[("queda", 0.2, 0.4), ("boom", 0.6, 0.5)]),
    # final
    dict(at="O filho do chefe acorda", musica="03_aventura_epica", bg=ilha_viking(), actors=[A("filho_chefe_c", "tonto", 540, 2050, 2.6, no_gesture=True, expr2="confuso")], fg=label("ACORDA...", 280, 150, BR), fg_delay=0.1,
         cam="in", trans="zoom", sfx=[("galo", 0.0, 0.2)]),
    dict(at="sem uma perna.", bg=ilha_viking(), actors=[A("filho_chefe_c", "apavorado", 380, 2080, 2.6, no_gesture=True), DN(820, 1250, .55, rabo_novo=True)], fg=stamp("SEM UMA PERNA", VM, 540, 480, 90, -6),
         fg_delay=0.2, cam="punch", auto_sfx=False, sfx=[("timpano", 0.1, 0.35)]),
    dict(at="E agora a ilha inteira", bg=ilha_viking(), actors=[A("viking_c", "encantado", 330, 1500, 1.2, pose="arms_wide"), A("guerreira_viking_c", "rindo", 760, 1500, 1.15, flip=True, anim="pula")], fg=label("A ILHA", 280, 160, BR), fg_delay=0.1, cam="pan_l", sfx=[("coro", 0.0, 0.3)]),
    dict(at="voa com os dragões.", bg=ilha_viking(), actors=[DN(300, 700, .5, voa=True, rabo_novo=True, sela=True), DN(800, 520, .45, voa=True), A("viking_c", "rindo", 250, 1500, 1.1, pose="arms_wide"), A("chefe_viking_c", "orgulhoso", 800, 1540, 1.3, flip=True, pose="salute")],
         fg=label("JUNTOS", 280, 150, AM), fg_delay=0.1, cam="up", fx="confetti", sfx=[("fanfarra", 0.0, 0.4), ("aplauso", 0.5, 0.3)]),
    dict(at="E aí, descobriu qual é o filme?", bg=enseada(), actors=[A("filho_chefe_c", "pensativo", 330, 1500, 1.3, pose="think"), DN(780, 1200, .6, rabo_novo=True, sela=True)],
         fg=label("QUAL É", 420, 160, AM) + label("O FILME?", 590, 150, BR) + qm(880, 980, 220), fg_delay=0.1, cam="in", fx="sparkle", sfx=[("rufo", 0.0, 0.35), ("ding", 0.8, 0.3)]),
]
