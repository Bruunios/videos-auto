import math
from scene_base import *
from bg5 import stamp
from bg10 import say
from bg28 import contador_card, versus_card, antes_depois_card, lista_card
from bg43 import (emocao, sala_controle, fundo_mente, rinque, taco, disco, tela_desastres, turbilhao, lembranca)

LOOK = "pastel"
AM, VM, VD, AZ, RS, LJ, RX, BR, PT = "#ffd23a", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ab0", "#ff8a1e", "#b07aff", "#f8f4ec", "#1e7a8a"


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


def EM(nome, cx, cy, s=1.0, expr=None, agita=None):
    return B(lambda t: emocao(0, 175 * s, s, nome, expr, t=t, agita=agita), cx, cy, w=int(470 * s), h=int(420 * s))


TURB = lambda cx, cy, s=1.0: B(lambda t: turbilhao(0, 150 * s, s, t=t), cx, cy, w=int(720 * s), h=int(560 * s))
TELA = lambda cx, cy, s=1.0: B(lambda t: tela_desastres(0, 0, s, t=t), cx, cy, w=int(800 * s), h=int(560 * s))
LEMB = lambda cx, cy, s=1.0, c=AM: B(lambda t: lembranca(0, 0, s, c, t=t), cx, cy, w=int(300 * s), h=int(300 * s))
SELO = stamp("QUAL É O FILME?", VM, 540, 1820, 62, -4)

# fichas (versão NOSSA, iguais do início ao fim): emoções = bolinhas vivas de forma e cor próprias (bg43.EMO):
# alegria = estrela amarela | tristeza = gota azul | raiva = quadrado vermelho | medo = fina roxa | nojo = gota verde
# a nova agitada = bolinha ESPETADA LARANJA (dentes à mostra) | vergonha = bola rosa | inveja = bola verde-água | tédio = fina roxo-escura
# menina = rabo de cavalo castanho, camisa azul-petróleo, FAIXA AMARELA (marca) | amigas = tranças/verde-limão e cachos ruivos/óculos/lilás
# jogadora mais velha = cabelo preto, camisa vermelha, BONÉ VERMELHO (marca)
SCENES = [
    # GANCHO
    dict(at="Nessa cabeça,", musica="09_comedia", bg=sala_controle(True), actors=[EM("ansiedade", 540, 1150, 1.6), EM("alegria", 200, 1450, .8, "medo")],
         fg=label("EXPULSA!", 330, 160, LJ) + SELO, fg_delay=0, fg_enter=False, cam="punch", flash=True, trans="cut", sfx=[("boom", 0.0, 0.5), ("susto", 0.2, 0.35)]),
    dict(at="quatro emoções novas", bg=sala_controle(), actors=[EM("vergonha", 200, 1250, .75), EM("inveja", 420, 1250, .75), EM("tedio", 640, 1250, .75), EM("ansiedade", 870, 1250, .75)],
         fg=label("4 NOVAS", 330, 160, AM) + label("versão animada do Filme em Minutos", 1840, 34, BR), fg_delay=0.1, cam="pan_r", sfx=[("pop", 0.0, 0.3), ("pop", 0.25, 0.3), ("pop", 0.5, 0.3), ("pop", 0.75, 0.3)]),
    dict(at="chegaram de mudança.", bg=sala_controle(), actors=[pr(f'<g>{R_(-150,-110,300,220,"#c8945a",14,7)}{R_(-150,-20,300,20,"#a87a44",0,0)}</g>' if False else "", 0, 0, 1, 1)] if False else
         [EM("ansiedade", 540, 1250, 1.1), B(lambda t: f'<g transform="translate(0,{-30*abs(math.sin(t*5)):.0f})"><rect x="-150" y="-110" width="300" height="220" rx="14" fill="#c8945a" stroke="#2b2833" stroke-width="7"/><path d="M-150,-20 H150" stroke="#2b2833" stroke-width="6"/></g>', 820, 1480, w=340, h=300)],
         fg=stamp("MUDANÇA", AZ, 540, 520, 120, -6), fg_delay=0.3, cam="in", sfx=[("passos", 0.0, 0.35), ("carimbo", 0.3, 0.35)]),
    dict(at="E uma delas expulsou a alegria.", bg=sala_controle(), actors=[EM("ansiedade", 330, 1250, 1.2), EM("alegria", 780, 1150, 1.0, "medo")],
         fg=label("A ALEGRIA", 330, 150, AM), fg_delay=0.3, cam="dolly", shake=True, sfx=[("whoosh", 0.3, 0.4), ("queda", 0.7, 0.3)]),
    # a menina
    dict(at="A dona da cabeça", bg=quarto(), actors=[A("menina_hoquei_c", "pensativo", 540, 2050, 2.6, no_gesture=True)], fg=label("A MENINA", 300, 150, PT), fg_delay=0.1,
         cam="zoom_out_fast", trans="whip_v", sfx=[("ding", 0.0, 0.35)]),
    dict(at="é uma menina que acabou de virar adolescente.", bg=antes_depois_card("ANTES", "AGORA", c1=AZ, c2=LJ), actors=[A("menina_hoquei_c", "convencido", 760, 1650, .9, pose="hips")],
         fg="", cam="punch", sfx=[("riser", 0.0, 0.3), ("pop", 0.8, 0.3)]),
    dict(at="Cinco emoções antigas", bg=sala_controle(), actors=[EM("alegria", 160, 1300, .7), EM("tristeza", 350, 1300, .7), EM("raiva", 540, 1300, .7), EM("medo", 730, 1300, .7), EM("nojo", 920, 1300, .7)],
         fg=label("5 ANTIGAS", 330, 150, BR), fg_delay=0.1, cam="pan_l", sfx=[("marimba", 0.0, 0.35)]),
    dict(at="cuidam dela desde bebê.", bg=sala_controle(), actors=[EM("alegria", 540, 1200, 1.5, "feliz"), LEMB(200, 900, .8), LEMB(880, 860, .7, AZ)], fg=label("DESDE BEBÊ", 330, 130, AM), fg_delay=0.2,
         cam="in", fx="sparkle", sfx=[("sininhos", 0.0, 0.35)]),
    dict(at="Mas chegam quatro novas:", bg=sala_controle(True), actors=[EM("alegria", 540, 1250, 1.2, "medo")], fg=stamp("ALARME!", VM, 540, 560, 130, -8), fg_delay=0.2, cam="punch", flash=True, shake=True,
         sfx=[("despertador", 0.0, 0.45)]),
    dict(at="a vergonha,", bg=sala_controle(), actors=[EM("vergonha", 540, 1200, 1.6)], fg=label("VERGONHA", 330, 150, RS), fg_delay=0.1, cam="in", sfx=[("boing", 0.0, 0.35)]),
    dict(at="a inveja,", bg=sala_controle(), actors=[EM("inveja", 540, 1200, 1.6)], fg=label("INVEJA", 330, 160, "#2ad0b0"), fg_delay=0.1, cam="pan_r", sfx=[("pizz", 0.0, 0.35)]),
    dict(at="o tédio", bg=sala_controle(), actors=[EM("tedio", 540, 1200, 1.6)], fg=label("TÉDIO", 330, 160, RX) + say(820, 640, "aff...", 260, 120, 50), fg_delay=0.1, cam="dolly", sfx=[("swoosh_down", 0.0, 0.3)]),
    dict(at="e uma laranja, agitada,", bg=sala_controle(), actors=[EM("ansiedade", 540, 1200, 1.9)], fg=label("LARANJA", 330, 160, LJ), fg_delay=0.1, cam="punch", shake=True, sfx=[("tontura", 0.0, 0.4), ("heartbeat", 0.3, 0.4)]),
    dict(at="que só pensa no futuro.", bg=lista_card("E SE...", ["DER ERRADO?", "NINGUÉM GOSTAR?", "EU FALHAR?"], 0, LJ), actors=[EM("ansiedade", 860, 1700, .7)], fg="", cam="in",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.4, 0.3), ("tick", 0.8, 0.3)]),
    # hóquei e amigas
    dict(at="A menina vai pra um acampamento de hóquei.", musica="07_investigacao", bg=rinque(), actors=[A("menina_hoquei_c", "orgulhoso", 540, 1500, 1.4, anim="corre", vel=(160, 0)), B(lambda t: taco(0, 120, 1, -20 + 20 * math.sin(t * 6)), 760, 1300, w=360, h=420), B(lambda t: disco(-200 + t * 300, 0, 1), 540, 1560, w=900, h=120)],
         fg=label("HÓQUEI", 330, 170, AZ), fg_delay=0.2, cam="pan_r", trans="whip_v", sfx=[("apito", 0.0, 0.4), ("whoosh", 0.4, 0.3)]),
    dict(at="No carro,", bg=rua_bairro(), actors=[B(lambda t: car_p(-300 + t * 380, 0, 1.3, giro=t * 500), 540, 1420, w=1300, h=420)], fg="", cam="dolly", sfx=[("motor", 0.0, 0.4)]),
    dict(at="descobre que as duas melhores amigas", bg=sala_estar(), actors=[A("amiga_trancas_c", "pensativo", 250, s=1.3), A("menina_hoquei_c", "confuso", 540, s=1.3), A("amiga_cachos_c", "envergonhado", 830, s=1.3, flip=True)],
         fg=label("AS AMIGAS", 300, 150, VD), fg_delay=0.1, cam="in", sfx=[("pop", 0.0, 0.3)]),
    dict(at="vão estudar em outra escola.", bg=versus_card("ELA", "AS AMIGAS", c1=PT, c2=VD), actors=[A("menina_hoquei_c", "apavorado", 270, 1700, .9), A("amiga_trancas_c", "envergonhado", 810, 1700, .9, flip=True)],
         fg=stamp("OUTRA ESCOLA", VM, 540, 1100, 90, 6), fg_delay=0.5, cam="punch", sfx=[("fracasso", 0.4, 0.35)]),
    dict(at="Segura o choro na frente delas", bg=sala_estar(), actors=[A("menina_hoquei_c", "suplicante", 540, 2050, 2.6, no_gesture=True, expr2="aliviado")], fg=say(540, 520, "TÁ TUDO BEM!", 560, 130, 56), fg_delay=0.2,
         cam="zoom_out_fast", sfx=[("pop", 0.2, 0.3)]),
    dict(at="e desaba sozinha.", bg=quarto(True), actors=[A("menina_hoquei_c", "suplicante", 540, 1500, 1.5, pose="tired")], fg=label("SOZINHA", 330, 160, AZ), fg_delay=0.2, cam="up", fx="rain", tint="night",
         auto_sfx=False, sfx=[("chuva", 0.0, 0.3)]),
    # a tomada do painel
    dict(at="A emoção laranja toma o painel de controle", bg=sala_controle(), actors=[EM("ansiedade", 540, 1150, 1.4), EM("alegria", 160, 1450, .6, "medo"), EM("raiva", 920, 1450, .6)],
         fg=stamp("O PAINEL É MEU", LJ, 540, 520, 86, -6), fg_delay=0.4, cam="orbit", shake=True, sfx=[("click", 0.0, 0.4), ("carimbo", 0.5, 0.35)]),
    dict(at="e manda as antigas pro fundo da mente.", bg=fundo_mente(), actors=[EM("alegria", 300, 1200, .8, "medo"), EM("tristeza", 540, 1100, .7), EM("medo", 780, 1250, .7)], fg=label("FUNDO", 300, 160, RX) + label("DA MENTE", 450, 120, BR),
         fg_delay=0.1, cam="zoom_out_fast", trans="zoom", sfx=[("swoosh_down", 0.0, 0.45), ("vento", 0.3, 0.3)]),
    dict(at="Agora ela finge gostar do que não gosta,", bg=rinque(), actors=[A("menina_hoquei_c", "convencido", 540, 2050, 2.6, no_gesture=True, expr2="nojo")], fg=label("FINGINDO", 300, 150, LJ) + qm(900, 700, 200), fg_delay=0.2,
         cam="dolly", sfx=[("risadinha", 0.2, 0.3)]),
    dict(at="pra agradar uma jogadora mais velha.", bg=rinque(), actors=[A("jogadora_velha_c", "convencido", 320, s=1.55, pose="cross"), A("menina_hoquei_c", "encantado", 780, s=1.2, flip=True, pose="salute")],
         fg=label("A JOGADORA", 300, 130, VM), fg_delay=0.1, cam="pan_l", fx="hearts", sfx=[("harpa", 0.0, 0.35)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem.", musica="06_tensao", bg=sala_controle(True, t="night"), actors=[EM("ansiedade", 540, 1150, 1.8)], fg=label("O PIOR...", 300, 160, VM), fg_delay=0.2,
         cam="zoom_out_fast", flash=True, trans="glitch", sfx=[("trovao", 0.0, 0.45), ("sting", 0.3, 0.35)]),
    dict(at="Na noite antes do jogo,", bg=quarto(True), actors=[A("menina_hoquei_c", "apavorado", 540, 1500, 1.4, pose="scared")], fg=contador_card("1", "NOITE ANTES", cor=AZ) if False else label("NOITE ANTES", 330, 130, AZ),
         fg_delay=0.1, cam="in", tint="night", sfx=[("tick", 0.0, 0.35), ("tick", 0.5, 0.35)]),
    dict(at="a emoção nova projeta numa tela", bg=sala_controle(t="night"), actors=[TELA(540, 650, .95), EM("ansiedade", 540, 1300, 1.0)], fg="", cam="punch", sfx=[("glitch", 0.0, 0.4)]),
    dict(at="todos os desastres possíveis.", bg=sala_controle(t="night"), actors=[TELA(540, 900, 1.2)], fg=stamp("DESASTRE", VM, 540, 1250, 120, -8), fg_delay=0.4, cam="dolly", shake=True,
         sfx=[("trovao", 0.0, 0.35), ("fracasso", 0.6, 0.3)]),
    dict(at="Ela não dorme.", bg=quarto(True), actors=[A("menina_hoquei_c", "tonto", 540, 2050, 2.6, no_gesture=True)], fg=contador_card("3:47", "DA MANHÃ", cor=AZ) if False else stamp("ACORDADA", AZ, 540, 520, 110, 6),
         fg_delay=0.3, cam="in", tint="night", sfx=[("despertador", 0.1, 0.25), ("heartbeat", 0.4, 0.35)]),
    # o jogo
    dict(at="No jogo final,", bg=rinque(), actors=[A("menina_hoquei_c", "furioso", 540, 1500, 1.4, anim="corre", vel=(220, 0)), B(lambda t: disco(-300 + t * 500, 0, 1.1), 540, 1580, w=1000, h=120)],
         fg=label("JOGO FINAL", 300, 150, AM), fg_delay=0.1, cam="pan_r", sfx=[("apito", 0.0, 0.45), ("aplauso", 0.3, 0.3)]),
    dict(at="ela ignora as amigas,", bg=rinque(), actors=[A("menina_hoquei_c", "convencido", 330, s=1.3, pose="cross"), A("amiga_trancas_c", "suplicante", 760, s=1.2, flip=True, pose="reach")],
         fg=say(760, 560, "ME PASSA!", 420, 130, 56) + stamp("IGNORADA", VM, 540, 1700, 90, 8), fg_delay=0.3, cam="dolly", sfx=[("pop", 0.0, 0.3), ("carimbo", 0.6, 0.3)]),
    dict(at="joga com raiva", bg=rinque(), actors=[A("menina_hoquei_c", "gritando", 540, 2050, 2.6, no_gesture=True)], fg=label("RAIVA!", 330, 170, VM), fg_delay=0.1, cam="punch", shake=True,
         sfx=[("impact", 0.0, 0.45)]),
    dict(at="e fica dois minutos", bg=contador_card("2", "MINUTOS FORA", cor=VM), actors=[A("menina_hoquei_c", "envergonhado", 820, 1700, .8, flip=True, pose="tired")], fg=stamp("FORA!", VM, 540, 1250, 110, -8), fg_delay=0.6, cam="punch",
         sfx=[("apito", 0.0, 0.4), ("carimbo", 0.6, 0.35)]),
    dict(at="de castigo.", bg=rinque(torcida=False), actors=[A("menina_hoquei_c", "envergonhado", 540, 2050, 2.6, no_gesture=True, expr2="suplicante")], fg=label("CASTIGO", 390, 150, VM), fg_delay=0.1, cam="zoom_out_fast", shake=True,
         sfx=[("fracasso", 0.0, 0.35)]),
    dict(at="No banco,", musica="05_drama_piano", bg=rinque(torcida=False), actors=[A("menina_hoquei_c", "apavorado", 540, 1500, 1.5, pose="tired")], fg=label("NO BANCO", 330, 150, BR), fg_delay=0.1, cam="up",
         sfx=[("heartbeat", 0.0, 0.45)]),
    dict(at="falta o ar", bg=rinque(torcida=False), actors=[A("menina_hoquei_c", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg=label("SEM AR", 330, 170, AZ), fg_delay=0.1, cam="punch", shake=True,
         auto_sfx=False, sfx=[("heartbeat", 0.0, 0.5), ("vento", 0.3, 0.3)]),
    dict(at="e a visão embaça.", bg=rinque(torcida=False), actors=[A("menina_hoquei_c", "tonto", 540, 1500, 1.6, anim="gira")], fg=stamp("EMBAÇOU", RX, 540, 520, 110, -6), fg_delay=0.2, cam="orbit", tint="night",
         sfx=[("tontura", 0.0, 0.4)]),
    dict(at="A emoção laranja gira num furacão.", bg=sala_controle(True), actors=[TURB(540, 1050, 1.3), EM("ansiedade", 540, 1050, .9)], fg=label("FURACÃO", 380, 160, LJ), fg_delay=0.1, cam="orbit", shake=True,
         sfx=[("vento", 0.0, 0.5), ("trovao", 0.5, 0.35)]),
    # a virada
    dict(at="A alegria volta ao painel,", musica="08_heroico", bg=sala_controle(), actors=[EM("alegria", 540, 1150, 1.6, "feliz")], fg=stamp("VOLTOU!", AM, 540, 520, 130, -8), fg_delay=0.2, cam="punch", flash=True,
         fx="sparkle", trans="flash", sfx=[("fanfarra", 0.0, 0.4), ("carimbo", 0.4, 0.3)]),
    dict(at="acalma a ansiedade,", bg=sala_controle(), actors=[EM("alegria", 330, 1200, 1.1, "calma"), EM("ansiedade", 760, 1200, 1.1, "calma", agita=False)], fg=label("CALMA...", 330, 150, AM) + heart(540, 760, 1.0),
         fg_delay=0.2, cam="dolly", fx="hearts", sfx=[("harpa", 0.0, 0.4)]),
    dict(at="e a menina volta a respirar.", bg=rinque(), actors=[A("menina_hoquei_c", "aliviado", 540, 1500, 1.6, pose="arms_wide")], fg=label("RESPIROU", 300, 160, VD), fg_delay=0.2, cam="up", fx="confetti",
         sfx=[("aplauso", 0.2, 0.35), ("sparkle", 0.0, 0.3)]),
    # FINAL — descubra qual é
    dict(at="E aí,", bg=contador_card("?", "", cor=VM), actors=[EM("ansiedade", 820, 1500, .6, "agitado")], fg="", cam="punch", flash=True, trans="flash", sfx=[("rufo", 0.0, 0.4)]),
    dict(at="descobriu qual é o filme?", bg=sala_controle(), actors=[EM("alegria", 540, 1150, 1.7, "feliz")], fg=label("QUAL É", 300, 170, AM) + label("O FILME?", 470, 170, VM), fg_delay=0.1,
         cam="orbit", fx="sparkle", sfx=[("duvida", 0.0, 0.35), ("ding", 0.5, 0.35)]),
]
