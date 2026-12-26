from scene_base import *
from bg5 import stamp
from bg28 import contador_card, versus_card, timeline_card, antes_depois_card, mito_verdade_card, lista_card, escritorio
from bg34 import escritorio_consultas, cidade_psiquica, escola_patio, saleiro, aura, contador_pct, fantasma

LOOK = "pastel"
AM, VM, VD, AZ, RS, LJ, RX = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a", "#c08aff"


def ev(svg, t_in):
    return P(svg, 0, 0, 1080, 1920, "float", enter="pop", t_in=t_in)


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


PCT = lambda v, cy=420, t=0.2: pr(contador_pct(v), 540, cy, 640, 180, t)
SAL = lambda cx, cy, s=1.0, t=0.2: pr(saleiro(0, 0, s), cx, cy, int(200 * s), int(320 * s), t)
FAN = lambda cx, cy, s=1.0, t=0.2, bravo=False: pr(fantasma(0, 0, s, bravo=bravo), cx, cy, int(260 * s), int(300 * s), t)
AUR = lambda cx, cy, r=380, t=0.0: ev(aura(cx, cy, r, RX), t)

# fichas: Mob = garoto, moletom verde-musgo, marca = MEDIDOR DE EMOÇÃO (%) e aura roxa; Reigen = adulto, blazer azul-marinho,
# cachecol amarelo, bigodinho, marca = SALEIRO; chefe da organização = terno preto e óculos escuros. Visual nosso, não o oficial.
SCENES = [
    # GANCHO — o garoto fora de controle na cidade roxa, o mestre sem poder na frente dele; nome do anime
    dict(at="O mestre do garoto", musica="04_misterio_taiko", bg=cidade_psiquica(1.0), actors=[AUR(740, 1100, 460), A("mob_furia_c", "furioso", 760, 1600, 1.5, anim="flutua"), A("reigen_c", "suplicante", 290, 1560, 1.3, pose="reach", enter=None)],
         fg=label("MOB PSYCHO 100", 210, 104, RX) + label("A REVIRAVOLTA", 320, 80, "#f8f4ec") + say(290, 640, "MESTRE SEM PODER", 440, 150, 48) + stamp("SPOILER", VM, 830, 1840, 80, -10),
         fg_delay=0, fg_enter=False, cam="in", flash=True, shake=True, fx="sparkle", trans="cut", sfx=[("boom", 0.0, 0.55), ("trovao", 0.4, 0.35)]),
    dict(at="mais forte", bg=cidade_psiquica(1.0), actors=[AUR(540, 1100, 520), A("mob_furia_c", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=stamp("???%", RX, 540, 480, 150, -8), fg_delay=0.3,
         cam="punch", shake=True, sfx=[("impact", 0.0, 0.5)]),
    dict(at="é falso.", bg=escritorio_consultas(), actors=[A("reigen_c", "envergonhado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("FALSO", VM, 540, 480, 160, -8), fg_delay=0.1,
         cam="punch", flash=True, sfx=[("carimbo", 0.1, 0.5)]),
    dict(at="Mob tem catorze anos", bg=escola_patio(), actors=[A("mob_c", "entediado", 540, s=1.7, pose="stand")],
         fg=label("MOB", 330, 200, VD) + label("versão animada do Studio Anime Flash", 1840, 36, "#f8f4ec"), fg_delay=0.0, cam="dolly", fx="leaves", sfx=[("pop", 0.0, 0.4)]),
    dict(at="e poderes psíquicos", bg=escola_patio(), actors=[AUR(540, 1150, 360), A("mob_c", "neutral", 540, 1560, 1.6, anim="flutua")], fg=label("PSÍQUICO", 330, 150, RX), fg_delay=0.1,
         cam="up", fx="sparkle", sfx=[("magia", 0.1, 0.45)]),
    dict(at="capazes de erguer um prédio.", bg=city("day"), actors=[A("mob_c", "neutral", 540, 2050, 2.6, no_gesture=True), AUR(540, 900, 460)], fg=stamp("UM PRÉDIO!", AM, 540, 480, 130, -8),
         fg_delay=0.4, cam="zoom_out_fast", shake=True, sfx=[("rugido", 0.0, 0.3), ("impact", 0.4, 0.45)]),
    dict(at="Mas ele guarda tudo dentro.", bg=sala_aula(), actors=[A("mob_c", "entediado", 540, s=1.7, pose="shy")], fg=say(800, 600, "...", 260, 140, 80), fg_delay=0.3, cam="in",
         sfx=[("duvida", 0.3, 0.35)]),
    dict(at="Cada emoção engolida", bg=sala_aula(), actors=[A("mob_c", "envergonhado", 540, 2050, 2.6, no_gesture=True), PCT(30, 420, 0.3)], fg="", cam="punch", sfx=[("tick", 0.3, 0.35)]),
    dict(at="enche um contador.", bg=contador_card("30%", "EMOÇÃO", cor=RX, sub="ENCHENDO..."), actors=[A("mob_c", "neutral", 820, 1600, 1.0, flip=True, pose="count")], fg="", cam="in",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.3, 0.3), ("tick", 0.6, 0.3)]),
    dict(at="Quando chega a cem por cento,", bg=contador_card("100%", "EMOÇÃO", cor=VM, sub="NO LIMITE"), actors=[ev(stamp("PERIGO", VM, 540, 1450, 120, -8), 0.6)], fg="", cam="zoom_out_fast",
         shake=True, sfx=[("rufo", 0.0, 0.4), ("impact", 0.6, 0.45)]),
    dict(at="explode.", bg=city("day"), actors=[AUR(540, 1000, 560), A("mob_furia_c", "gritando", 540, 1560, 1.7, pose="arms_wide")], fg=stamp("BOOM!", VM, 540, 480, 170, -8), fg_delay=0.0,
         cam="punch", flash=True, shake=True, fx="sparkle", sfx=[("boom", 0.0, 0.6)]),
    dict(at="Pra aprender a se controlar,", bg=escritorio_consultas(), actors=[A("mob_c", "pensativo", 540, s=1.6, pose="think")], fg=label("CONTROLE", 330, 150, AZ), fg_delay=0.1, cam="dolly",
         sfx=[("pop", 0.1, 0.35)]),
    dict(at="ele trabalha pro Reigen,", musica="05_cotidiano_flauta", bg=escritorio_consultas(), actors=[A("reigen_c", "convencido", 540, s=1.75, pose="hips"), SAL(840, 1250, 0.8, 0.4)],
         fg=label("REIGEN", 330, 190, AM), fg_delay=0.0, cam="zoom_out_fast", fx="sparkle", sfx=[("fanfarra", 0.0, 0.35)]),
    dict(at="um mestre espiritual", bg=escritorio_consultas(), actors=[A("reigen_c", "orgulhoso", 540, 2050, 2.6, no_gesture=True)], fg=stamp("MESTRE", AM, 540, 480, 140, -8), fg_delay=0.2,
         cam="punch", sfx=[("carimbo", 0.2, 0.45)]),
    dict(at="que cobra caro pra espantar fantasma.", bg=escritorio_consultas(), actors=[A("reigen_c", "convencido", 300, s=1.35, pose="point"), FAN(780, 900, 1.2, 0.5)],
         fg=label("R$ 99", 1150, 120, VD), fg_delay=0.2, cam="pan_r", sfx=[("moeda", 0.2, 0.4), ("susto", 0.5, 0.3)]),
    dict(at="Só que o Reigen não tem poder nenhum.", bg=mito_verdade_card("O Reigen tem poderes", False), actors=[A("reigen_c", "envergonhado", 820, 1600, 1.0, flip=True, pose="shy")], fg="",
         cam="in", sfx=[("fracasso", 0.6, 0.4)]),
    dict(at="Ele engana os clientes", bg=escritorio_consultas(), actors=[A("reigen_c", "piscadinha", 300, s=1.35, pose="arms_wide"), A("dona_cida", "encantado", 780, s=1.3, flip=True)],
         fg=say(300, 560, "CONFIA!", 320, 150, 64), fg_delay=0.1, cam="dolly", sfx=[("risadinha", 0.1, 0.35)]),
    dict(at="com sal,", bg=escritorio_consultas(), actors=[A("reigen_c", "furioso", 380, s=1.45, pose="fist_up"), SAL(760, 1050, 1.2, 0.0)], fg=stamp("SAL!", AZ, 760, 600, 140, 8), fg_delay=0.1,
         cam="punch", fx="snow", sfx=[("splash", 0.0, 0.4)]),
    dict(at="massagem", bg=escritorio_consultas(), actors=[A("dona_cida", "aliviado", 540, 1560, 1.45, anim="flutua"), A("reigen_c", "convencido", 820, s=1.3, flip=True, pose="reach")],
         fg=label("MASSAGEM", 330, 140, RS), fg_delay=0.0, cam="orbit", sfx=[("pop", 0.0, 0.35)]),
    dict(at="e muita conversa.", bg=escritorio_consultas(), actors=[A("reigen_c", "rindo", 540, 2050, 2.6, no_gesture=True)], fg=say(300, 560, "BLÁ BLÁ", 300, 140, 64) + say(800, 700, "BLÁ!", 240, 130, 64),
         fg_delay=0.1, cam="punch", sfx=[("badumtss", 0.2, 0.35)]),
    dict(at="Quem faz o trabalho é o Mob,", bg=city("night"), actors=[AUR(700, 1150, 360), A("mob_c", "neutral", 700, s=1.5, pose="point"), FAN(300, 1000, 1.3, 0.1, True)],
         fg=stamp("PUF!", RX, 300, 760, 140, -8), fg_delay=0.6, cam="pan_l", fx="sparkle", sfx=[("magia", 0.3, 0.4), ("pop", 0.6, 0.4)]),
    dict(at="ganhando uma mixaria.", bg=escritorio_consultas(), actors=[A("mob_c", "entediado", 330, s=1.35, pose="shrug"), A("reigen_c", "convencido", 780, s=1.35, flip=True, pose="hips"), billP(230, 920, -10, 0.4)],
         fg=label("MIXARIA", 330, 150, AM), fg_delay=0.1, cam="dolly", sfx=[("moeda", 0.4, 0.4)]),
    dict(at="Mas o Reigen ensina uma coisa", musica="01_emocional_piano", bg=escola_patio(), actors=[A("reigen_c", "pensativo", 300, s=1.35, pose="point_up"), A("mob_c", "surprised", 760, s=1.3, flip=True)],
         fg="", cam="pan_r", fx="leaves", sfx=[("harpa", 0.0, 0.35)]),
    dict(at="que poder nenhum ensina:", bg=escola_patio(), actors=[A("reigen_c", "orgulhoso", 540, 2050, 2.6, no_gesture=True)], fg=label("A LIÇÃO", 330, 160, AM), fg_delay=0.1, cam="punch",
         sfx=[("ding", 0.1, 0.4)]),
    dict(at="ser forte não te faz melhor que ninguém.", bg=lista_card("A LIÇÃO DO REIGEN", ["PODER NÃO É TUDO", "SEJA GENTIL", "PEÇA AJUDA"], 0, cor=AM),
         actors=[A("mob_c", "encantado", 830, 1600, 1.0, flip=True, pose="salute")], fg="", cam="in", sfx=[("tick", 0.0, 0.3), ("ding", 0.9, 0.4)]),
    dict(at="E aí tudo vira de cabeça pra baixo.", bg=city("night"), actors=[A("mob_c", "apavorado", 540, 1500, 1.5, anim="gira")], fg=stamp("VIROU!", VM, 540, 480, 150, -8),
         fg_delay=0.3, cam="zoom_out_fast", trans="whip_v", shake=True, sfx=[("tontura", 0.0, 0.4), ("impact", 0.3, 0.4)]),
    dict(at="Uma organização de psíquicos", bg=escritorio(), actors=[A("chefe_garra_c", "evil", 540, s=1.75, pose="cross"), AUR(540, 1100, 420)], fg=label("A ORGANIZAÇÃO", 330, 110, VM),
         fg_delay=0.1, cam="dolly", tint="red", sfx=[("sting", 0.0, 0.45)]),
    dict(at="quer dominar o mundo,", bg=escritorio(), actors=[A("chefe_garra_c", "gargalhada", 540, 2050, 2.6, no_gesture=True)], fg=stamp("O MUNDO!", VM, 540, 480, 140, -8), fg_delay=0.3,
         cam="punch", shake=True, sfx=[("impact", 0.3, 0.45)]),
    dict(at="e o Mob enfrenta todos eles", musica="06_batalha", bg=city("night"), actors=[AUR(320, 1150, 340), A("mob_c", "furioso", 320, s=1.45, pose="fist_up"), A("chefe_garra_c", "furioso", 800, s=1.45, flip=True, pose="arms_wide")],
         fg=stamp("VS", AM, 540, 600, 160, -8), fg_delay=0.2, cam="pan_r", fx="speed", shake=True, sfx=[("whoosh", 0.0, 0.4), ("impact", 0.2, 0.45)]),
    dict(at="sem perder a gentileza.", bg=city("night"), actors=[A("mob_c", "happy", 540, s=1.6, pose="wave")], fg=label("GENTIL", 330, 160, RS),
         fg_delay=0.1, cam="orbit", fx="hearts", sfx=[("sparkle", 0.1, 0.4)]),
    dict(at="Até que um dia ele perde o controle de vez.", bg=cidade_psiquica(0.5), actors=[AUR(540, 1100, 420), A("mob_c", "apavorado", 540, 2050, 2.6, no_gesture=True, expr2="furioso"), PCT(99, 420, 0.4)],
         fg="", cam="punch", shake=True, auto_sfx=False, sfx=[("heartbeat", 0.0, 0.5), ("riser", 0.6, 0.4)]),
    dict(at="O contador passa de cem.", bg=contador_card("???%", "EMOÇÃO", cor=RX, sub="PASSOU DE CEM"), actors=[ev(stamp("FORA DE CONTROLE", VM, 540, 1450, 90, -8), 0.6)], fg="",
         cam="zoom_out_fast", flash=True, shake=True, trans="glitch", sfx=[("glitch", 0.0, 0.45), ("boom", 0.6, 0.5)]),
    dict(at="A cidade treme.", bg=cidade_psiquica(1.0), actors=[A("leo", "gritando", 220, s=1.25, anim="corre", vel=(-200, 0)), A("pri", "apavorado", 540, s=1.25, anim="panico"), A("gui", "gritando", 860, s=1.25, anim="corre", vel=(200, 0), flip=True)],
         fg=label("A CIDADE TREME", 330, 100, RX), fg_delay=0.0, cam="pan_l", shake=True, fx="dust", sfx=[("trovao", 0.0, 0.45)]),
    dict(at="Só um homem entra no meio da tempestade:", bg=cidade_psiquica(1.0), actors=[A("reigen_c", "convencido", 540, 1560, 1.5, anim="corre", vel=(0, -40)), AUR(540, 600, 360)],
         fg="", cam="dolly", fx="sparkle", sfx=[("passos", 0.0, 0.45), ("vento", 0.4, 0.35)]),
    dict(at="o Reigen.", bg=cidade_psiquica(1.0), actors=[A("reigen_c", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg=label("REIGEN", 330, 190, AM), fg_delay=0.0, cam="punch",
         sfx=[("sting", 0.0, 0.4)]),
    dict(at="Ele confessa:", bg=cidade_psiquica(0.8), actors=[A("reigen_c", "envergonhado", 300, s=1.35, pose="shy"), AUR(780, 1100, 380), A("mob_furia_c", "furioso", 780, s=1.35, flip=True, anim="flutua")],
         fg="", cam="pan_r", auto_sfx=False, sfx=[("heartbeat", 0.0, 0.45)]),
    dict(at="eu menti pra você,", bg=cidade_psiquica(0.6), actors=[A("reigen_c", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg=say(540, 560, "EU MENTI PRA VOCÊ", 600, 170, 58), fg_delay=0.1,
         cam="punch", auto_sfx=False, sfx=[("pop", 0.1, 0.3)]),
    dict(at="eu não sou psíquico.", bg=mito_verdade_card("Reigen é psíquico", False), actors=[A("reigen_c", "aliviado", 820, 1600, 1.0, flip=True, pose="tired")], fg="", cam="in",
         sfx=[("carimbo", 0.3, 0.45)]),
    dict(at="E o Mob volta.", bg=escola_patio(), actors=[A("mob_c", "aliviado", 330, s=1.4, pose="arms_wide"), A("reigen_c", "rindo", 760, s=1.4, flip=True, pose="victory")],
         fg=stamp("VOLTOU!", VD, 540, 480, 150, -8), fg_delay=0.2, cam="zoom_out_fast", fx="confetti", sfx=[("fanfarra", 0.2, 0.45)]),
    dict(at="Quem é o mais forte de verdade:", bg=versus_card("MOB", "REIGEN", c1=VD, c2=AM, sub1="PODER INFINITO", sub2="PODER ZERO"), fg="", cam="dolly",
         sfx=[("whoosh", 0.0, 0.4), ("pop", 0.6, 0.35)]),
    dict(at="Mob ou Reigen?", bg=escritorio_consultas(), actors=[A("mob_c", "pensativo", 300, s=1.35, pose="think"), A("reigen_c", "convencido", 780, s=1.35, flip=True, pose="point"), SAL(540, 1250, 0.6, 0.3)],
         fg=label("E VOCÊ?", 330, 160, AM), fg_delay=0.1, cam="pan_l", sfx=[("ding", 0.1, 0.4)]),
    dict(at="Porque o mestre do garoto mais forte", bg=cidade_psiquica(1.0), actors=[AUR(540, 1100, 520), A("mob_furia_c", "furioso", 540, 2050, 2.6, no_gesture=True)], fg="", cam="punch", shake=True,
         sfx=[("impact", 0.0, 0.45)]),
    dict(at="é falso.", bg=cidade_psiquica(1.0), actors=[AUR(700, 1100, 460), A("mob_furia_c", "furioso", 720, 1600, 1.6, anim="flutua"), A("reigen_c", "suplicante", 300, 1560, 1.4, pose="reach")],
         fg=label("MOB PSYCHO 100", 210, 104, RX), fg_delay=0.0, cam="zoom_out_fast", flash=True, sfx=[("boom", 0.0, 0.5)]),
]
