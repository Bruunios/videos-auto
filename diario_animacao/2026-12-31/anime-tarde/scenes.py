import math
from scene_base import *
from bg5 import stamp
from bg10 import say, broken_heart, icon_angry
from bg28 import contador_card, versus_card, lista_card
from bg45 import (castelo_flutuante, praca_inicial, sala_chefe, quarto_hospital, capacete, barra_vida, janela_sistema, botao_sair, espada, manto_gigante, poeira, quarto)

LOOK = "vivo"
AM, VM, VD, AZ, RS, LJ, RX, BR, VA = "#ffd23a", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ab0", "#ff8a1e", "#b07aff", "#f8f4ec", "#2ad0b0"

# fichas (versão NOSSA, iguais do início ao fim):
# garoto solitário = jogador_solo_c (cabelo azul-marinho espetado, casaco cinza-chumbo, CACHECOL verde-água = marca)
# guerreira veloz = guerreira_c (cabelo azul-violeta longo, roupa verde-menta e branca, FAIXA dourada = marca)
# líder da guilda = lider_guilda_c (cabelo prata, bigode, armadura bronze e petróleo, ESCUDO laranja no peito = marca)
# criador no céu = manto vinho SEM rosto (bg45.manto_gigante) | capacete NOSSO grafite com viseira verde-água
SELO = stamp("QUAL É O ANIME?", VM, 540, 1820, 62, -4)


def BV(cx, cy, s=1.0, k0=1.0, k1=0.0, vel=1.0, nome="VIDA"):
    return B(lambda t: barra_vida(0, 0, s, max(k1, k0 - (k0 - k1) * min(1, t * vel)), nome), cx, cy, w=int(700 * s), h=int(200 * s))


def CP(cx, cy, s=1.0):
    return B(lambda t: capacete(0, 40, s, t), cx, cy, w=int(700 * s), h=int(700 * s))


def ES(cx, cy, s=1.0, rot=0):
    return B(lambda t: espada(0, 280, s, rot, t=t), cx, cy, w=int(500 * s), h=int(900 * s))


def MG(cx, cy, s=1.0):
    return B(lambda t: manto_gigante(0, 0, s, t), cx, cy, w=int(800 * s), h=int(1100 * s))


def JS(cx, cy, linhas, s=1.0, c=VA):
    return B(lambda t: janela_sistema(0, 0, s, linhas, c, t), cx, cy, w=int(860 * s), h=int((240 + 95 * len(linhas)) * s))


def PX(cx, cy, s=1.0, c="#7ad8b0", seed=3):
    return B(lambda t: poeira(-220, 380, s * 1.5, t * 1.4, c, seed), cx, cy, w=1000, h=1000)


SCENES = [
    # GANCHO — o mais estranho: a vida zerando e o jogador sumindo de verdade
    dict(at="Nesse jogo,", musica="04_misterio_taiko", bg=praca_inicial(), actors=[A("jogador_solo_c", "apavorado", 540, 1540, 1.6, anim="panico"), BV(540, 780, 1.1, .35, .02, 1.5)],
         fg=label("MORREU AQUI", 300, 115, VM) + label("MORREU LÁ", 440, 125, BR) + SELO, fg_delay=0, fg_enter=False, cam="punch", flash=True, shake=True, trans="cut",
         sfx=[("boom", 0.0, 0.5), ("glitch", 0.2, 0.35)]),
    dict(at="quem morre lá dentro", bg=praca_inicial(), actors=[PX(540, 1150, 1.0, "#7a9ab0", 5)], fg=label("GAME OVER", 300, 140, VM) + label("versão animada do Studio Anime Flash", 1840, 34, BR), fg_delay=0.05,
         cam="zoom_out_fast", trans="glitch", auto_sfx=False, sfx=[("glitch", 0.0, 0.4)]),
    dict(at="morre de verdade.", bg=quarto("noite"), actors=[CP(540, 1000, 1.1)], fg=stamp("DE VERDADE", VM, 540, 480, 110, -8), fg_delay=0.2, cam="in", tint="red", auto_sfx=False, sfx=[("sting", 0.0, 0.4), ("carimbo", 0.2, 0.35)]),
    dict(at="E ninguém consegue sair.", bg=praca_inicial(), actors=[A("jogador_solo_c", "desconfiado", 540, 2050, 2.6, no_gesture=True), B(lambda t: botao_sair(0, 0, 1.0, 1 - t * .8), 800, 640, w=500, h=200)],
         fg=qm(250, 620, 200), fg_delay=0.2, cam="dolly", sfx=[("click", 0.0, 0.35), ("fracasso", 0.6, 0.3)]),
    # o jogo
    dict(at="Dez mil pessoas", bg=contador_card("10 MIL", "JOGADORES", cor=VA), actors=[A("guerreira_c", "encantado", 820, 1720, .7, flip=True, pose="arms_wide")], fg="", cam="punch", trans="zoom",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.3, 0.3), ("ding", 0.6, 0.35)]),
    dict(at="colocam um capacete", bg=quarto("noite"), actors=[CP(540, 980, 1.2)], fg=label("O CAPACETE", 300, 130, VA), fg_delay=0.1, cam="up", sfx=[("click", 0.0, 0.35), ("subida", 0.3, 0.3)]),
    dict(at="pra entrar num jogo de realidade virtual.", bg=castelo_flutuante(), actors=[A("jogador_solo_c", "encantado", 540, 1540, 1.4, anim="flutua")], fg=label("REALIDADE", 300, 130, AZ) + label("VIRTUAL", 440, 140, AZ),
         fg_delay=0.1, cam="zoom_out_fast", trans="glitch", fx="speed", sfx=[("whoosh", 0.0, 0.4), ("magia", 0.4, 0.3)]),
    dict(at="Viram espadachins", bg=praca_inicial(), actors=[A("jogador_solo_c", "orgulhoso", 380, 1520, 1.25, pose="flex"), ES(560, 1050, .9, 20), A("guerreira_c", "convencido", 800, 1520, 1.2, flip=True, pose="hips")],
         fg=label("ESPADACHINS", 300, 120, AM), fg_delay=0.1, cam="pan_r", sfx=[("swoosh_down", 0.0, 0.35), ("ding", 0.3, 0.3)]),
    dict(at="num castelo flutuante de cem andares.", bg=castelo_flutuante(), actors=[], fg=label("100 ANDARES", 300, 130, BR), fg_delay=0.1, cam="up", fx="sparkle", sfx=[("vento", 0.0, 0.4), ("harpa", 0.3, 0.3)]),
    # a armadilha
    dict(at="Mas, no primeiro dia,", bg=praca_inicial(), actors=[A("jogador_solo_c", "confuso", 540, 1520, 1.4, pose="lean")], fg=label("DIA 1", 300, 180, AM), fg_delay=0.1, cam="in", sfx=[("sino", 0.0, 0.4)]),
    dict(at="o botão de sair some.", bg=praca_inicial(), actors=[B(lambda t: botao_sair(0, 0, 1.4, 1 - t * 1.2), 540, 900, w=700, h=300), A("jogador_solo_c", "apavorado", 540, 1600, 1.0, pose="scared")],
         fg=stamp("SUMIU!", VM, 540, 520, 130, -8), fg_delay=0.6, cam="punch", shake=True, sfx=[("pop", 0.2, 0.35), ("carimbo", 0.6, 0.35)]),
    dict(at="O criador do jogo aparece gigante no céu", bg=praca_inicial(), actors=[MG(540, 700, 1.0), A("guerreira_c", "apavorado", 260, 1560, .9, anim="panico"), A("jogador_solo_c", "apavorado", 820, 1560, .9, flip=True)],
         fg=label("O CRIADOR", 300, 140, VM), fg_delay=0.2, cam="up", flash=True, tint="red", sfx=[("trovao", 0.0, 0.45), ("coro", 0.3, 0.3)]),
    dict(at="e avisa:", bg=praca_inicial(), actors=[MG(540, 760, 1.3)], fg=say(540, 1450, "ESCUTEM BEM", 480, 130, 52), fg_delay=0.2, cam="zoom_out_fast", sfx=[("timpano", 0.0, 0.4)]),
    dict(at="se a vida chegar a zero,", bg=contador_card("0", "PONTOS DE VIDA", cor=VM), actors=[BV(540, 1500, 1.0, 1.0, 0.0, 1.2)], fg="", cam="in", sfx=[("tick", 0.0, 0.3), ("tick", 0.4, 0.3), ("fracasso", 0.8, 0.3)]),
    dict(at="o capacete frita o cérebro do jogador.", bg=quarto("noite"), actors=[CP(540, 980, 1.2)], fg=stamp("PERIGO", VM, 540, 480, 130, 8), fg_delay=0.3, cam="punch", flash=True, shake=True, tint="red",
         auto_sfx=False, sfx=[("glitch", 0.0, 0.45), ("sting", 0.4, 0.35)]),
    dict(at="Se alguém tentar tirar o capacete aqui fora, também.", bg=quarto("noite"), actors=[A("vovo_lu", "apavorado", 360, 1520, 1.2, pose="reach"), CP(760, 1150, .7)],
         fg=stamp("NÃO TIRA!", VM, 540, 520, 120, -8), fg_delay=0.4, cam="pan_r", shake=True, sfx=[("susto", 0.2, 0.35), ("carimbo", 0.5, 0.35)]),
    dict(at="A única saída", bg=castelo_flutuante("night"), actors=[A("jogador_solo_c", "pensativo", 540, 2050, 2.6, no_gesture=True)], fg=label("A SAÍDA", 300, 160, AM), fg_delay=0.1, cam="in", sfx=[("duvida", 0.0, 0.35)]),
    dict(at="é vencer o jogo inteiro.", bg=contador_card("100", "ANDARES PRA VENCER", cor=AM), actors=[ES(860, 1550, .5, 15)], fg="", cam="zoom_out_fast", sfx=[("rufo", 0.0, 0.35), ("ding", 0.6, 0.35)]),
    # o garoto solitário
    dict(at="Um garoto que joga sozinho,", musica="02_acao_rock", bg=sala_chefe(), actors=[A("jogador_solo_c", "entediado", 540, 1540, 1.6, pose="lean")], fg=label("O SOLITÁRIO", 300, 130, VA), fg_delay=0.1,
         cam="pan_l", trans="whip_v", sfx=[("passos", 0.0, 0.4)]),
    dict(at="de roupa preta,", bg=sala_chefe(), actors=[A("jogador_solo_c", "convencido", 540, 2050, 2.6, no_gesture=True)], fg=label("DE PRETO", 300, 160, BR), fg_delay=0.1, cam="punch", sfx=[("swoosh_down", 0.0, 0.35)]),
    dict(at="vira o espadachim mais forte.", bg=sala_chefe(), actors=[A("jogador_solo_c", "orgulhoso", 420, 1540, 1.4, anim="pula"), ES(760, 1000, 1.0, 25)], fg=stamp("Nº 1", AM, 540, 520, 150, -8), fg_delay=0.3,
         cam="up", flash=True, fx="sparkle", sfx=[("fanfarra", 0.0, 0.35), ("carimbo", 0.3, 0.35)]),
    # a guerreira
    dict(at="Ele conhece uma guerreira veloz,", bg=castelo_flutuante(), actors=[A("guerreira_c", "convencido", 200, 1540, 1.3, anim="corre", vel=(520, 0))], fg=label("A GUERREIRA", 300, 120, RX), fg_delay=0.1,
         cam="pan_r", fx="speed", sfx=[("whoosh", 0.0, 0.4), ("passos", 0.2, 0.3)]),
    dict(at="vice-líder da guilda mais poderosa.", bg=praca_inicial(), actors=[A("guerreira_c", "orgulhoso", 540, 2050, 2.6, no_gesture=True)], fg=label("VICE-LÍDER", 300, 140, AM), fg_delay=0.1, cam="zoom_out_fast",
         sfx=[("ding", 0.0, 0.35)]),
    dict(at="Os dois se apaixonam,", bg=castelo_flutuante(), actors=[A("jogador_solo_c", "envergonhado", 380, 1520, 1.3, pose="shy"), A("guerreira_c", "apaixonado", 740, 1520, 1.3, flip=True)], fg=heart(560, 760, 1.2),
         fg_delay=0.3, cam="dolly", fx="hearts", sfx=[("harpa", 0.0, 0.4)]),
    dict(at="e se casam dentro do jogo.", bg=castelo_flutuante(), actors=[A("jogador_solo_c", "rindo", 300, 1600, 1.0, anim="danca"), A("guerreira_c", "rindo", 780, 1600, 1.0, flip=True, anim="danca"), JS(540, 720, ("CASAMENTO", "ACEITO!"), .9, RS)],
         fg="", cam="orbit", fx="confetti", sfx=[("sino", 0.0, 0.4), ("aplauso", 0.4, 0.3)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem.", bg=contador_card("!", "O PIOR AINDA VEM", cor=VM), actors=[A("lider_guilda_c", "convencido", 820, 1720, .75, flip=True)], fg="", cam="punch", flash=True, trans="glitch", shake=True,
         sfx=[("trovao", 0.0, 0.45), ("riser", 0.2, 0.3)]),
    dict(at="Ele repara que a vida do líder da guilda", bg=sala_chefe(), actors=[A("lider_guilda_c", "convencido", 540, 1540, 1.5, pose="hips"), BV(540, 600, .9, .5, .5, 1.0, "O LÍDER")], fg=label("O LÍDER", 300, 140, LJ),
         fg_delay=0.1, cam="dolly", sfx=[("click", 0.0, 0.35)]),
    dict(at="nunca baixa da metade.", bg=sala_chefe(), actors=[A("jogador_solo_c", "desconfiado", 540, 2050, 2.6, no_gesture=True), BV(540, 600, .9, .5, .5, 1.0, "O LÍDER")], fg=stamp("SEMPRE 50%", AM, 540, 860, 100, -6),
         fg_delay=0.3, cam="punch", sfx=[("duvida", 0.0, 0.35), ("carimbo", 0.4, 0.3)]),
    dict(at="Ataca,", bg=sala_chefe(), actors=[A("jogador_solo_c", "furioso", 320, 1540, 1.3, anim="pula"), ES(560, 1000, 1.0, 70), A("lider_guilda_c", "convencido", 820, 1540, 1.3, flip=True)],
         fg=stamp("TCHAK!", VM, 560, 520, 120, 8), fg_delay=0.1, cam="punch", flash=True, shake=True, sfx=[("swoosh_down", 0.0, 0.4), ("impact", 0.2, 0.45)]),
    dict(at="e aparece a mensagem:", bg=sala_chefe(), actors=[JS(540, 900, ("SISTEMA", "..."), 1.0)], fg="", cam="in", sfx=[("ding", 0.0, 0.4)]),
    dict(at="objeto imortal.", bg=sala_chefe(), actors=[JS(540, 900, ("OBJETO", "IMORTAL"), 1.2, VM)], fg="", cam="zoom_out_fast", flash=True, sfx=[("glitch", 0.0, 0.45), ("sting", 0.3, 0.35)]),
    dict(at="O líder era o próprio criador do jogo, disfarçado.", bg=sala_chefe(), actors=[MG(540, 700, .9), A("lider_guilda_c", "convencido", 540, 1540, 1.3, expr2="rindo")], fg=stamp("ERA ELE!", VM, 540, 1200, 120, -8),
         fg_delay=0.6, cam="up", shake=True, tint="red", sfx=[("trovao", 0.0, 0.4), ("carimbo", 0.6, 0.4)]),
    # a luta final
    dict(at="Na luta final,", musica="06_batalha", bg=sala_chefe(), actors=[A("jogador_solo_c", "furioso", 300, 1540, 1.25, pose="flex"), ES(480, 1050, .8, 30), A("lider_guilda_c", "furioso", 800, 1540, 1.3, flip=True, pose="arms_wide")],
         fg=label("LUTA FINAL", 300, 140, VM), fg_delay=0.1, cam="pan_r", trans="whip_v", sfx=[("swoosh_down", 0.0, 0.35), ("rugido", 0.3, 0.3)]),
    dict(at="a esposa entra na frente do golpe", bg=sala_chefe(), actors=[A("guerreira_c", "suplicante", 540, 1540, 1.5, pose="arms_wide")], fg=label("A ESPOSA", 300, 150, RX) + stamp("NÃO!", VM, 540, 560, 130, 8), fg_delay=0.2,
         cam="punch", flash=True, shake=True, sfx=[("impact", 0.1, 0.45), ("susto", 0.3, 0.35)]),
    dict(at="e desaparece.", bg=sala_chefe(), actors=[PX(540, 1150, 1.0, "#7ad8b0", 9)], fg="", cam="in", tint="gray", auto_sfx=False, sfx=[("glitch", 0.0, 0.35), ("vento", 0.3, 0.3)]),
    dict(at="Ele continua,", bg=sala_chefe(), actors=[A("jogador_solo_c", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=broken_heart(840, 620, 1.2), fg_delay=0.2, cam="punch", fx="rain", sfx=[("heartbeat", 0.0, 0.4)]),
    dict(at="e os dois se acertam juntos.", bg=sala_chefe(), actors=[A("jogador_solo_c", "gritando", 330, 1540, 1.25, anim="pula"), ES(540, 1000, 1.0, 90), A("lider_guilda_c", "gritando", 780, 1540, 1.25, flip=True, anim="pula")],
         fg=stamp("JUNTOS!", AM, 540, 520, 130, -8), fg_delay=0.3, cam="zoom_out_fast", flash=True, shake=True, sfx=[("impact", 0.0, 0.5), ("boom", 0.3, 0.4)]),
    dict(at="O jogo é vencido.", musica="07_emocional", bg=castelo_flutuante(), actors=[JS(540, 900, ("JOGO", "VENCIDO"), 1.2, AM)], fg="", cam="up", trans="flash", fx="confetti", sfx=[("fanfarra", 0.0, 0.4), ("aplauso", 0.3, 0.3)]),
    dict(at="Ele acorda no hospital.", bg=quarto_hospital(), actors=[A("jogador_solo_c", "tonto", 540, 1540, 1.45, pose="tired")], fg=label("NO HOSPITAL", 300, 120, AZ), fg_delay=0.1, cam="in", sfx=[("despertador", 0.0, 0.25), ("ding", 0.4, 0.3)]),
    dict(at="Mas ela, não.", bg=quarto_hospital(), actors=[CP(470, 1000, .8), A("jogador_solo_c", "suplicante", 860, 1540, .95, flip=True)], fg=label("ELA NÃO", 300, 160, RX) + broken_heart(860, 700, .9), fg_delay=0.2,
         cam="dolly", auto_sfx=False, sfx=[("sting", 0.2, 0.3)]),
    # FINAL — descubra qual é
    dict(at="E aí,", bg=contador_card("?", "", cor=VM), actors=[CP(820, 1450, .5)], fg="", cam="punch", flash=True, trans="flash", sfx=[("rufo", 0.0, 0.4)]),
    dict(at="descobriu qual é o anime?", bg=castelo_flutuante(), actors=[A("jogador_solo_c", "desconfiado", 540, 1540, 1.7, pose="point")], fg=label("QUAL É", 300, 170, AM) + label("O ANIME?", 470, 170, VM),
         fg_delay=0.1, cam="orbit", fx="sparkle", sfx=[("duvida", 0.0, 0.35), ("ding", 0.5, 0.35)]),
]
