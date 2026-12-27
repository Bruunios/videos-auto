from scene_base import *
from bg5 import stamp
from bg28 import contador_card, versus_card, timeline_card, mito_verdade_card, lista_card
from bg36 import set_tv, bar_noturno, margarita, bilhete, maleta_dinheiro, aquario

LOOK = "vintage"
AM, VM, VD, AZ, RS, LJ, RX = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a", "#c08aff"


def ev(svg, t_in):
    return P(svg, 0, 0, 1080, 1920, "float", enter="pop", t_in=t_in)


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


MARG = lambda cx, cy, s=1.0, t=0.2: pr(margarita(0, 0, s), cx, cy, int(260 * s), int(320 * s), t)
MALA = lambda cx, cy, s=1.0, t=0.2: pr(maleta_dinheiro(0, 0, s), cx, cy, int(440 * s), int(320 * s), t)
NOTA = lambda cx, cy, s=1.0, t=0.2: pr(bilhete(0, 0, s), cx, cy, int(500 * s), int(340 * s), t)
AQ = lambda cx, cy, s=1.0, t=0.2, q=False: pr(aquario(0, 0, s, quebrado=q), cx, cy, int(460 * s), int(420 * s), t)

# fichas (versão NOSSA): Cliff = loiro, flanela vermelha, MEDALHA (herói de guerra), barba por fazer, corpo largo;
# Charlie = cabelo escuro, terno lilás de astro, óculos escuros; Toni = cabelo preto cacheado, vestido verde-água;
# irmãos = jaquetas pretas iguais, o ALTO de bigode e o BAIXO careca; Hot Rod = afro, jaqueta laranja; pai do Cliff = grisalho de óculos
SCENES = [
    # GANCHO — o astro bêbado fechando a encomenda com os dois irmãos
    dict(at="Bêbado,", musica="10_sombrio", bg=bar_noturno(), actors=[A("charlie_c", "tonto", 260, s=1.35, pose="point", enter=None), MALA(500, 1180, 0.6, 0.0), A("irmao_alto_c", "evil", 660, s=1.3, flip=True, pose="cross", enter=None), A("irmao_baixo_c", "evil", 880, s=1.1, flip=True, pose="hips", enter=None)],
         fg=label("CLIFF BOOTH", 210, 120, AM) + label("O NOVO FILME DA NETFLIX", 300, 54, "#f8f4ec") + stamp("$200 MIL", VD, 300, 660, 100, -6) + stamp("SPOILER", VM, 830, 1840, 80, -10),
         fg_delay=0, fg_enter=False, cam="in", flash=True, shake=True, trans="cut", sfx=[("boom", 0.0, 0.55), ("moeda", 0.4, 0.4)]),
    dict(at="ele encomendou a morte da esposa.", bg=bar_noturno(), actors=[A("charlie_c", "tonto", 540, 2050, 2.6, no_gesture=True, expr2="convencido")], fg=stamp("ENCOMENDA", VM, 540, 480, 140, -8),
         fg_delay=0.5, cam="punch", shake=True, tint="red", sfx=[("carimbo", 0.5, 0.5)]),
    dict(at="O Charlie é astro de TV", bg=set_tv(True), actors=[A("charlie_c", "orgulhoso", 540, s=1.7, pose="arms_wide")], fg=label("CHARLIE", 330, 190, RX) + label("versão animada do Filme em Minutos", 1840, 36, "#f8f4ec"),
         fg_delay=0.0, cam="dolly", fx="sparkle", sfx=[("aplauso", 0.0, 0.35)]),
    dict(at="gravando nas Filipinas.", bg=city("night"), actors=[A("charlie_c", "convencido", 540, 2050, 2.6, no_gesture=True)], fg=stamp("FILIPINAS", AZ, 540, 480, 130, -8), fg_delay=0.2,
         cam="pan_r", sfx=[("camera", 0.0, 0.4)]),
    dict(at="Num bar, ele reclama da mulher,", bg=bar_noturno(), actors=[A("charlie_c", "furioso", 330, s=1.45, pose="point"), MARG(760, 1150, 0.9, 0.3)], fg=say(330, 600, "AQUELA MULHER...", 460, 150, 50), fg_delay=0.2,
         cam="in", sfx=[("prato", 0.3, 0.3)]),
    dict(at="a Toni.", bg=sala_estar(), actors=[A("toni_c", "desconfiado", 540, s=1.7, pose="cross")], fg=label("TONI", 330, 200, VD), fg_delay=0.0, cam="punch",
         sfx=[("pop", 0.0, 0.4)]),
    dict(at="Dois irmãos ouvem", bg=bar_noturno(), actors=[A("irmao_alto_c", "desconfiado", 360, s=1.5, pose="lean"), A("irmao_baixo_c", "desconfiado", 720, s=1.3, flip=True, pose="cross")],
         fg=label("OS IRMÃOS", 330, 160, VM), fg_delay=0.1, cam="pan_l", tint="red", sfx=[("sting", 0.1, 0.45)]),
    dict(at="e oferecem o serviço:", bg=bar_noturno(), actors=[A("irmao_alto_c", "evil", 540, 2050, 2.6, no_gesture=True)], fg=say(760, 560, "A GENTE RESOLVE", 440, 150, 48), fg_delay=0.2,
         cam="punch", sfx=[("risadinha", 0.2, 0.35)]),
    dict(at="duzentos mil dólares.", bg=contador_card("$200 MIL", "", cor=VD, sub="PELO SERVIÇO"), actors=[MALA(540, 1350, 0.9, 0.4)], fg="", cam="zoom_out_fast",
         sfx=[("moeda", 0.0, 0.45), ("moeda", 0.3, 0.4), ("moeda", 0.6, 0.4)]),
    dict(at="Depois, o Charlie faz as pazes com a Toni", musica="01_emocional_piano", bg=sala_estar(), actors=[A("charlie_c", "apaixonado", 330, s=1.4, pose="reach"), A("toni_c", "encantado", 760, s=1.4, flip=True, pose="shy")],
         fg="", cam="orbit", fx="hearts", sfx=[("harpa", 0.0, 0.35)]),
    dict(at="e tenta cancelar.", bg=sala_estar(), actors=[A("charlie_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("CANCELA!", VM, 540, 480, 140, -8), fg_delay=0.2,
         cam="punch", shake=True, sfx=[("telefone", 0.0, 0.4), ("carimbo", 0.3, 0.45)]),
    dict(at="Só que os irmãos não aceitam cancelamento.", bg=mito_verdade_card("Dá pra cancelar a encomenda", False), actors=[A("irmao_baixo_c", "furioso", 830, 1600, 1.0, flip=True, pose="cross")], fg="",
         cam="in", sfx=[("fracasso", 0.5, 0.4)]),
    dict(at="Ou ele paga,", musica="06_batalha", bg=bar_noturno(), actors=[A("irmao_alto_c", "furioso", 330, s=1.45, pose="point"), MALA(780, 1150, 0.8, 0.2)], fg=label("PAGA", 330, 200, VD), fg_delay=0.1,
         cam="pan_r", sfx=[("moeda", 0.2, 0.4)]),
    dict(at="ou eles fazem o serviço.", bg=bar_noturno(), actors=[A("irmao_baixo_c", "evil", 540, 2050, 2.6, no_gesture=True)], fg=stamp("OU...", VM, 540, 480, 160, -8), fg_delay=0.3,
         cam="punch", tint="red", sfx=[("heartbeat", 0.0, 0.45)]),
    dict(at="Pra provar, quebram os ossos", bg=set_tv(False), actors=[A("irmao_alto_c", "furioso", 300, s=1.35, anim="corre", vel=(140, 0)), A("hotrod_c", "apavorado", 780, s=1.4, flip=True, anim="cai")],
         fg=stamp("CRACK!", VM, 780, 520, 140, 8), fg_delay=0.6, cam="zoom_out_fast", flash=True, shake=True, sfx=[("impact", 0.6, 0.5), ("queda", 0.8, 0.4)]),
    dict(at="do colega de elenco dele, o Hot Rod.", bg=set_tv(False), actors=[A("hotrod_c", "suplicante", 540, 2050, 2.6, no_gesture=True, bandage=True)], fg=label("HOT ROD", 330, 180, LJ), fg_delay=0.1,
         cam="in", sfx=[("fracasso", 0.4, 0.35)]),
    dict(at="Desesperado, o Charlie chama o homem", bg=sala_estar(True), actors=[A("charlie_c", "suplicante", 540, 1560, 1.6, anim="panico"), ev(phone(800, 800, 1.0, "LIGANDO..."), 0.4)], fg="",
         cam="dolly", sfx=[("telefone", 0.3, 0.45)]),
    dict(at="que resolve esse tipo de problema:", bg=bar_noturno(), actors=[A("cliff_c", "convencido", 540, s=1.75, pose="lean")], fg=say(800, 560, "EU RESOLVO.", 360, 150, 54), fg_delay=0.3,
         cam="up", sfx=[("passos", 0.0, 0.4), ("sting", 0.3, 0.35)]),
    dict(at="Cliff Booth.", bg=bar_noturno(), actors=[A("cliff_c", "convencido", 540, 2050, 2.6, no_gesture=True)], fg=label("CLIFF BOOTH", 330, 150, AM), fg_delay=0.0, cam="punch", flash=True,
         sfx=[("fanfarra", 0.0, 0.4)]),
    dict(at="Dublê, barman e herói de guerra.", bg=lista_card("QUEM É O CLIFF", ["DUBLÊ", "BARMAN", "HERÓI DE GUERRA"], 2, cor=AM), actors=[A("cliff_c", "orgulhoso", 830, 1600, 1.0, flip=True, pose="salute")],
         fg="", cam="in", sfx=[("tick", 0.0, 0.3), ("tick", 0.5, 0.3), ("fanfarra", 1.0, 0.35)]),
    dict(at="O Cliff esconde o dinheiro em casa", musica="05_cotidiano_flauta", bg=sala_estar(), actors=[A("cliff_c", "piscadinha", 330, s=1.45, pose="point_down"), MALA(780, 1300, 0.8, 0.3)],
         fg=label("ESCONDIDO", 330, 160, VD), fg_delay=0.2, cam="pan_l", sfx=[("moeda", 0.3, 0.4)]),
    dict(at="e deixa um bilhete pro pai:", bg=sala_estar(), actors=[A("pai_cliff_c", "confuso", 330, s=1.4, pose="think"), NOTA(780, 900, 0.9, 0.2)], fg=label("O PAI", 330, 200, AZ), fg_delay=0.1,
         cam="dolly", sfx=[("pencil", 0.2, 0.45)]),
    dict(at="não põe no banco.", bg=sala_estar(), actors=[NOTA(540, 950, 1.6, 0.0)], fg=stamp("NÃO!", VM, 820, 1350, 140, 10), fg_delay=0.4, cam="punch",
         sfx=[("paper", 0.0, 0.4), ("carimbo", 0.4, 0.45)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem.", musica="02_acao_rock", bg=bar_noturno(True), actors=[A("cliff_c", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=stamp("O PIOR VEM", VM, 540, 480, 120, -8),
         fg_delay=0.2, cam="zoom_out_fast", flash=True, shake=True, trans="glitch", sfx=[("boom", 0.0, 0.5)]),
    dict(at="Ele marca com os irmãos no bar onde trabalha", bg=bar_noturno(), actors=[A("cliff_c", "neutral", 220, s=1.3, pose="hips"), A("irmao_alto_c", "desconfiado", 620, s=1.3, flip=True, pose="cross"), A("irmao_baixo_c", "desconfiado", 880, s=1.15, flip=True)],
         fg=label("DEPOIS DO EXPEDIENTE", 330, 80, AM), fg_delay=0.2, cam="pan_r", sfx=[("sino", 0.0, 0.35), ("passos", 0.4, 0.35)]),
    dict(at="e serve margarita de banana.", bg=bar_noturno(), actors=[A("cliff_c", "piscadinha", 330, s=1.45, pose="reach"), MARG(720, 1100, 1.1, 0.2), pr(banana(0, 0, 1.0), 880, 1200, 300, 300, 0.5)],
         fg=stamp("SAÚDE!", AM, 600, 520, 120, -6), fg_delay=0.5, cam="in", sfx=[("splash", 0.2, 0.35), ("ding", 0.5, 0.4)]),
    dict(at="Eles descobrem quem ele é", bg=bar_noturno(), actors=[A("irmao_alto_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=label("HERÓI DE GUERRA?!", 330, 90, VM), fg_delay=0.2,
         cam="punch", sfx=[("susto", 0.1, 0.45)]),
    dict(at="tarde demais.", bg=bar_noturno(), actors=[A("cliff_c", "convencido", 540, 2050, 2.6, no_gesture=True)], fg=stamp("TARDE DEMAIS", VM, 540, 480, 88, -8), fg_delay=0.1,
         cam="in", tint="red", sfx=[("rufo", 0.0, 0.4)]),
    dict(at="A briga vira incêndio.", bg=bar_noturno(True), actors=[A("irmao_baixo_c", "gritando", 300, s=1.35, anim="panico"), A("cliff_c", "furioso", 760, s=1.4, flip=True, pose="fist_up")],
         fg=stamp("FOGO!", LJ, 540, 480, 160, -8), fg_delay=0.3, cam="zoom_out_fast", flash=True, shake=True, fx="embers", sfx=[("fogo", 0.0, 0.45), ("impact", 0.3, 0.45)]),
    dict(at="O Cliff pega fogo", bg=bar_noturno(True), actors=[A("cliff_c", "gritando", 540, 1560, 1.6, anim="panico")], fg=stamp("AAAH!", VM, 540, 480, 150, -8), fg_delay=0.2,
         cam="punch", shake=True, fx="embers", sfx=[("fogo", 0.0, 0.4)]),
    dict(at="e se apaga quebrando um aquário.", bg=bar_noturno(True, False), actors=[AQ(330, 900, 1.2, 0.0, q=True), A("cliff_c", "aliviado", 700, 1560, 1.5, anim="cai", flip=True)],
         fg=stamp("SPLASH!", AZ, 540, 520, 140, -8), fg_delay=0.3, cam="orbit", flash=True, fx="bubbles", sfx=[("splash", 0.0, 0.55), ("prato", 0.1, 0.4)]),
    dict(at="E perde a ponta de um dedo.", bg=bar_noturno(False, False), actors=[A("cliff_c", "tonto", 540, 2050, 2.6, no_gesture=True, bandage=True)], fg=label("UM DEDO A MENOS", 330, 90, AM), fg_delay=0.2,
         cam="in", sfx=[("badumtss", 0.4, 0.35)]),
    dict(at="A imagem congela.", bg=bar_noturno(True, False), actors=[A("cliff_c", "furioso", 540, s=1.7, pose="fist_up"), A("irmao_alto_c", "apavorado", 860, s=1.2, flip=True, pose="both_up")],
         fg=stamp("PAUSE", AZ, 540, 480, 150, -8), fg_delay=0.3, cam="punch", flash=True, tint="gray", auto_sfx=False, sfx=[("click", 0.3, 0.5)]),
    dict(at="Nos créditos, ele aparece vivo,", musica="03_lofi_noite", bg=bar_noturno(False, False), actors=[A("cliff_c", "aliviado", 540, s=1.7, pose="lean", bandage=True)], fg=label("VIVO!", 330, 200, VD), fg_delay=0.3,
         cam="dolly", fx="dust", sfx=[("harpa", 0.3, 0.35)]),
    dict(at="queimado e calmo, no balcão.", bg=bar_noturno(False, False), actors=[A("cliff_c", "convencido", 540, 2050, 2.6, no_gesture=True, bandage=True), MARG(860, 1250, 0.8, 0.4)],
         fg=say(760, 560, "TRANQUILO.", 360, 150, 54), fg_delay=0.2, cam="in", sfx=[("ding", 0.4, 0.35)]),
    dict(at="E você: pagava ou enfrentava?", bg=versus_card("PAGAR", "ENFRENTAR", c1=VD, c2=VM, sub1="$200 MIL", sub2="COMO O CLIFF"), fg=label("E VOCÊ?", 1720, 110, AM), fg_delay=0.5, cam="dolly",
         sfx=[("whoosh", 0.0, 0.4), ("pop", 0.5, 0.35)]),
    dict(at="Porque tudo começou quando o Charlie,", bg=bar_noturno(), actors=[A("charlie_c", "tonto", 540, 2050, 2.6, no_gesture=True)], fg="", cam="punch",
         sfx=[("rufo", 0.0, 0.35)]),
    dict(at="bêbado, encomendou a morte da esposa.", bg=bar_noturno(), actors=[A("charlie_c", "tonto", 260, s=1.35, pose="point", enter=None), MALA(500, 1180, 0.6, 0.0), A("irmao_alto_c", "evil", 660, s=1.3, flip=True, pose="cross", enter=None), A("irmao_baixo_c", "evil", 880, s=1.1, flip=True, pose="hips", enter=None)],
         fg=label("CLIFF BOOTH", 210, 120, AM), fg_delay=0.0, cam="zoom_out_fast", flash=True, sfx=[("boom", 0.0, 0.5)]),
]
