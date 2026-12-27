from scene_base import *
from bg5 import stamp
from bg28 import contador_card, versus_card, mito_verdade_card, lista_card
from bg34 import aura
from bg36 import bilhete
from bg37 import (palacio, jardim_palacio, caverna, pote_po, lanterna)
from comidas import coffee, prato_feito, cookies

LOOK = "quente"
AM, VM, VD, AZ, RS, LJ, RX, LI, PE = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a", "#c08aff", "#d8d0f0", "#2a9aaa"


def ev(svg, t_in):
    return P(svg, 0, 0, 1080, 1920, "float", enter="pop", t_in=t_in)


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


POTE = lambda cx, cy, s=1.0, t=0.2, v=False: pr(pote_po(0, 0, s, veneno=v), cx, cy, int(260 * s), int(480 * s), t)
LANT = lambda cx, cy, s=1.0, t=0.2: pr(lanterna(0, 0, s), cx, cy, int(240 * s), int(320 * s), t)
BIL = lambda cx, cy, s=1.0, t=0.2, txt="CUIDADO PÓ TEM VENENO": pr(bilhete(0, 0, s, texto=txt), cx, cy, int(480 * s), int(320 * s), t)
CHA = lambda cx, cy, s=1.0, t=0.2: pr(coffee(0, 0, s), cx, cy, int(260 * s), int(260 * s), t)
PRATO = lambda cx, cy, s=1.0, t=0.2: pr(prato_feito(0, 0, s), cx, cy, int(360 * s), int(240 * s), t)
AURA_J = lambda cx, cy, r=320, t=0.0: ev(aura(cx, cy, r, AM), t)     # marca do Jinshi: brilho DOURADO (o "príncipe")
AURA_M = lambda cx, cy, r=300, t=0.0: ev(aura(cx, cy, r, VD), t)     # marca da Maomao: brilho VERDE de ervas

# fichas (iguais do início ao fim; versão NOSSA, não a oficial):
# Maomao = coque preto, roupa azul-petróleo com avental creme, brilho verde de ervas + potinho
# Jinshi = cabelo castanho-claro longo, roupa branca com faixa dourada, brilho dourado
# Gyokuyou = vestido verde-esmeralda, brincos dourados; Lakan = monóculo (óculos), farda cinza, barba por fazer
SCENES = [
    # GANCHO — o momento da virada: na caverna, o segredo do Jinshi
    dict(at="O eunuco mais lindo", musica="03_lofi_noite", bg=caverna(), actors=[AURA_J(540, 1150, 520), A("jinshi_c", "envergonhado", 540, 2050, 2.6, no_gesture=True)],
         fg=label("APOTECÁRIA", 200, 130, PE) + label("A REVIRAVOLTA", 310, 70, "#f8f4ec") + stamp("EUNUCO FALSO", VM, 540, 520, 110, -6) + stamp("SPOILER", VM, 830, 1840, 80, -10),
         fg_delay=0, fg_enter=False, cam="in", flash=True, shake=True, fx="sparkle", trans="cut", sfx=[("boom", 0.0, 0.55), ("susto", 0.3, 0.4)]),
    dict(at="do palácio é falso.", bg=palacio(), actors=[AURA_J(540, 1100, 460), A("jinshi_c", "convencido", 540, 2050, 2.6, no_gesture=True)], fg=stamp("FALSO!", VM, 540, 480, 150, -8),
         fg_delay=0.1, cam="punch", shake=True, sfx=[("carimbo", 0.1, 0.5)]),
    dict(at="E só uma garota percebeu.", bg=palacio(), actors=[AURA_M(540, 1100, 360), A("maomao_c", "desconfiado", 540, s=1.6, pose="think")], fg=label("MAOMAO", 330, 180, PE) + label("versão animada do Studio Anime Flash", 1840, 36, "#f8f4ec"),
         fg_delay=0.0, cam="pan_r", sfx=[("ding", 0.0, 0.4)]),
    dict(at="Maomao foi criada por um boticário", bg=cozinha_retro(), actors=[A("seu_tonho", "orgulhoso", 300, s=1.35, pose="point_up"), A("maomao_c", "happy", 760, s=1.2, flip=True), POTE(540, 1000, 0.6, 0.3)],
         fg=label("O BOTICÁRIO", 330, 110, AM), fg_delay=0.2, cam="dolly", sfx=[("pop", 0.3, 0.4)]),
    dict(at="e entende de veneno como ninguém.", bg=lista_card("MAOMAO", ["ERVAS", "REMÉDIOS", "VENENOS"], 2, cor=PE), actors=[A("maomao_c", "piscadinha", 830, 1650, 0.9, flip=True, pose="count")],
         fg="", cam="zoom_out_fast", sfx=[("tick", 0.0, 0.3), ("sting", 0.6, 0.35)]),
    dict(at="Um dia, ela é sequestrada", bg=floresta("night"), actors=[A("maomao_c", "apavorado", 540, 1560, 1.5, anim="panico")], fg=stamp("SEQUESTRADA!", VM, 540, 480, 100, -8),
         fg_delay=0.2, cam="orbit", shake=True, tint="night", sfx=[("susto", 0.0, 0.45), ("carimbo", 0.3, 0.4)]),
    dict(at="e vendida pro palácio do imperador,", bg=palacio(), actors=[A("maomao_c", "confuso", 540, 1560, 1.3, anim="corre", vel=(-160, 0))], fg=label("PALÁCIO", 330, 170, VM) + label("DO IMPERADOR", 470, 90, AM),
         fg_delay=0.2, cam="up", sfx=[("sino", 0.0, 0.4), ("passos", 0.2, 0.35)]),
    dict(at="como criada.", bg=jardim_palacio(), actors=[A("maomao_c", "entediado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("CRIADA", AZ, 540, 480, 140, -8), fg_delay=0.1,
         cam="punch", fx="leaves", sfx=[("carimbo", 0.1, 0.45)]),
    dict(at="Ela só quer ficar quieta.", bg=jardim_palacio(), actors=[A("maomao_c", "dormindo", 540, s=1.6, pose="tired")], fg=say(780, 600, "ZZZ...", 300, 140, 60), fg_delay=0.3,
         cam="pan_l", fx="leaves", sfx=[("ronco", 0.3, 0.35)]),
    dict(at="Mas as consortes do imperador começam a adoecer,", musica="07_emocional", bg=palacio("night"), actors=[A("gyokuyou_c", "tonto", 300, s=1.3, pose="head_hold"), A("joana", "tonto", 780, s=1.3, flip=True, pose="tired"), LANT(540, 700, 0.8, 0.0)],
         fg=label("CONSORTES", 330, 130, VD), fg_delay=0.3, cam="dolly", tint="blue", sfx=[("tontura", 0.2, 0.4)]),
    dict(at="uma atrás da outra.", bg=contador_card("1, 2, 3...", "DOENTES", cor=VM, sub="NO PALÁCIO"), actors=[A("gyokuyou_c", "tonto", 200, 1750, 0.8, pose="head_hold", t_in=0.15), A("joana", "tonto", 860, 1750, 0.8, flip=True, pose="tired", t_in=0.55)], fg="", cam="zoom_out_fast",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.4, 0.3), ("timpano", 0.8, 0.35)]),
    dict(at="Maomao descobre o motivo na hora:", bg=palacio("night"), actors=[AURA_M(540, 1100, 420), A("maomao_c", "pensativo", 540, 2050, 2.6, no_gesture=True, expr2="convencido")], fg=qm(860, 700, 220, AM),
         fg_delay=0.1, cam="in", sfx=[("duvida", 0.0, 0.35), ("ding", 0.8, 0.4)]),
    dict(at="o pó branco de maquiagem tem veneno.", bg=palacio("night"), actors=[POTE(540, 1050, 1.5, 0.0, v=True)], fg=stamp("VENENO!", VD, 540, 480, 140, -8), fg_delay=0.4,
         cam="punch", shake=True, tint="night", sfx=[("sting", 0.0, 0.45), ("carimbo", 0.4, 0.45)]),
    dict(at="Ela avisa escondido.", bg=jardim_palacio(), actors=[A("maomao_c", "piscadinha", 300, s=1.35, pose="point"), BIL(760, 1000, 0.9, 0.3)], fg="", cam="pan_r",
         sfx=[("paper", 0.2, 0.45), ("pencil", 0.4, 0.35)]),
    dict(at="A consorte Gyokuyou escuta,", bg=palacio(), actors=[A("gyokuyou_c", "pensativo", 540, s=1.6, pose="think"), BIL(820, 900, 0.6, 0.2)], fg=label("GYOKUYOU", 330, 140, VD),
         fg_delay=0.0, cam="dolly", sfx=[("harpa", 0.0, 0.35)]),
    dict(at="e se salva.", bg=palacio(), actors=[A("gyokuyou_c", "aliviado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("SALVA!", VD, 540, 480, 150, -8), fg_delay=0.1,
         cam="punch", fx="sparkle", sfx=[("fanfarra", 0.1, 0.4)]),
    dict(at="Quem investiga o aviso misterioso", musica="09_escola", bg=palacio(), actors=[AURA_J(540, 1100, 420), A("jinshi_c", "desconfiado", 540, 1560, 1.5, anim="corre", vel=(-120, 0)), BIL(830, 900, 0.6, 0.2)],
         fg=qm(220, 700, 200, AM), fg_delay=0.3, cam="pan_l", sfx=[("passos", 0.0, 0.35), ("duvida", 0.3, 0.3)]),
    dict(at="é Jinshi,", bg=palacio(), actors=[AURA_J(540, 1100, 460), A("jinshi_c", "piscadinha", 540, s=1.7, pose="hips")], fg=label("JINSHI", 330, 200, AM), fg_delay=0.0,
         cam="in", fx="sparkle", sfx=[("sparkle", 0.0, 0.45)]),
    dict(at="o eunuco que manda no palácio,", bg=palacio(), actors=[A("jinshi_c", "orgulhoso", 540, s=1.4, pose="point"), A("caio", "envergonhado", 200, s=1.1, pose="salute"), A("ravi", "envergonhado", 880, s=1.1, flip=True, pose="salute")],
         fg=stamp("O CHEFE", AM, 540, 480, 130, -8), fg_delay=0.3, cam="zoom_out_fast", sfx=[("carimbo", 0.3, 0.4)]),
    dict(at="bonito demais pra ser verdade.", bg=jardim_palacio(), actors=[AURA_J(540, 1050, 460), A("jinshi_c", "piscadinha", 540, 2050, 2.6, no_gesture=True), heartP(220, 700, 1.0, 0.2), heartP(860, 650, 0.8, 0.5)],
         fg=label("LINDO DEMAIS", 330, 110, RS), fg_delay=0.2, cam="up", fx="hearts", sfx=[("harpa", 0.2, 0.4)]),
    dict(at="Ele descobre quem escreveu", bg=jardim_palacio(), actors=[A("jinshi_c", "convencido", 300, s=1.35, pose="point"), A("maomao_c", "apavorado", 780, s=1.35, flip=True, pose="scared")],
         fg=stamp("ACHEI VOCÊ", VM, 540, 480, 110, -8), fg_delay=0.3, cam="in", shake=True, sfx=[("susto", 0.2, 0.4), ("carimbo", 0.4, 0.4)]),
    dict(at="e transforma Maomao em provadora de comida.", bg=palacio(), actors=[A("maomao_c", "nojo", 360, s=1.4, pose="reach", expr2="convencido"), PRATO(780, 1100, 1.0, 0.0), CHA(820, 850, 0.6, 0.3)],
         fg=label("PROVADORA", 330, 140, LJ), fg_delay=0.3, cam="pan_r", sfx=[("mordida", 0.4, 0.45), ("ding", 0.9, 0.35)]),
    # RE-GANCHO
    dict(at="E aí tudo vira de cabeça pra baixo.", musica="04_misterio_taiko", bg=palacio("night"), actors=[A("maomao_c", "tonto", 540, 1500, 1.5, anim="gira")], fg=stamp("REVIRAVOLTA", VM, 540, 480, 110, -8),
         fg_delay=0.2, cam="orbit", flash=True, shake=True, trans="glitch", sfx=[("boom", 0.0, 0.5), ("tontura", 0.3, 0.35)]),
    dict(at="Um estrategista esquisito, de monóculo,", bg=palacio("night"), actors=[A("lakan_c", "desconfiado", 540, 2050, 2.6, no_gesture=True)], fg=label("O ESTRATEGISTA", 330, 96, LI), fg_delay=0.2,
         cam="punch", sfx=[("sting", 0.0, 0.4)]),
    dict(at="vive rondando a Maomao.", bg=jardim_palacio(), actors=[A("lakan_c", "convencido", 280, 1560, 1.3, anim="corre", vel=(80, 0)), A("maomao_c", "nojo", 800, s=1.3, flip=True, pose="cross")], fg=qm(540, 700, 180, LI),
         fg_delay=0.4, cam="pan_l", sfx=[("passos", 0.0, 0.35), ("duvida", 0.5, 0.3)]),
    dict(at="Ele é Lakan,", bg=palacio(), actors=[A("lakan_c", "orgulhoso", 540, s=1.6, pose="salute")], fg=label("LAKAN", 330, 200, LI), fg_delay=0.0, cam="dolly",
         sfx=[("pop", 0.0, 0.4)]),
    dict(at="o pai verdadeiro dela.", bg=mito_verdade_card("Lakan é o pai da Maomao", True), actors=[A("lakan_c", "rindo", 230, 1620, 0.9, pose="arms_wide"), A("maomao_c", "nojo", 850, 1620, 0.9, flip=True, pose="cross")],
         fg="", cam="in", shake=True, sfx=[("sting", 0.0, 0.45), ("carimbo", 0.5, 0.45)]),
    dict(at="E o Jinshi?", bg=palacio("night"), actors=[AURA_J(540, 1100, 420), A("jinshi_c", "pensativo", 540, s=1.6, pose="think"), LANT(860, 700, 0.8, 0.1)], fg=qm(220, 700, 220, AM),
         fg_delay=0.2, cam="pan_r", sfx=[("duvida", 0.2, 0.4)]),
    dict(at="Na segunda temporada,", bg=contador_card("2ª", "TEMPORADA", cor=AM, sub="A REVELAÇÃO"), fg="", cam="zoom_out_fast",
         sfx=[("rufo", 0.0, 0.4)]),
    dict(at="presos numa caverna,", bg=caverna(), actors=[A("jinshi_c", "apavorado", 330, s=1.3, pose="scared"), A("maomao_c", "entediado", 760, s=1.3, flip=True, pose="cross")], fg=label("PRESOS", 330, 170, AZ),
         fg_delay=0.2, cam="dolly", fx="dust", sfx=[("queda", 0.0, 0.4), ("vento", 0.3, 0.3)]),
    dict(at="Maomao descobre:", bg=caverna(), actors=[AURA_M(540, 1100, 440), A("maomao_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=qm(860, 700, 220, VD), fg_delay=0.1,
         cam="punch", shake=True, sfx=[("susto", 0.0, 0.45)]),
    dict(at="ele nunca foi eunuco.", bg=caverna(), actors=[AURA_J(540, 1100, 460), A("jinshi_c", "envergonhado", 540, s=1.6, pose="shy")], fg=stamp("NUNCA FOI", VM, 540, 480, 130, -8),
         fg_delay=0.2, cam="in", flash=True, sfx=[("carimbo", 0.2, 0.5), ("boom", 0.0, 0.4)]),
    dict(at="Jinshi é da família imperial", bg=palacio(), actors=[AURA_J(540, 1100, 520), A("jinshi_c", "orgulhoso", 540, 1560, 1.6, anim="flutua")], fg=label("FAMÍLIA", 330, 160, AM) + label("IMPERIAL", 470, 130, AM),
         fg_delay=0.2, cam="up", fx="sparkle", sfx=[("fanfarra", 0.1, 0.45), ("magia", 0.4, 0.35)]),
    dict(at="e escondeu isso de todo mundo.", bg=lista_card("O SEGREDO", ["NÃO É EUNUCO", "É DA FAMÍLIA REAL", "NINGUÉM SABE"], 2, cor=AM), actors=[A("jinshi_c", "piscadinha", 830, 1650, 0.9, flip=True, pose="shy")],
         fg="", cam="dolly", sfx=[("tick", 0.0, 0.3), ("ding", 0.7, 0.35)]),
    dict(at="Ela cala ele,", bg=caverna(), actors=[A("maomao_c", "furioso", 330, s=1.35, pose="reach"), A("jinshi_c", "surprised", 760, s=1.35, flip=True, pose="both_up")], fg=say(330, 640, "SHHH!", 300, 140, 64),
         fg_delay=0.1, cam="pan_l", shake=True, sfx=[("swoosh_down", 0.0, 0.4)]),
    dict(at="porque quem sabe esse segredo", bg=caverna(False), actors=[A("maomao_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("SEGREDO", VM, 540, 480, 140, -8), fg_delay=0.2,
         cam="in", tint="night", sfx=[("heartbeat", 0.0, 0.4)]),
    dict(at="pode perder a cabeça.", bg=palacio("night"), actors=[A("maomao_c", "apavorado", 540, 1560, 1.5, anim="panico")], fg=stamp("PERIGO!", VM, 540, 480, 140, -8), fg_delay=0.1,
         cam="zoom_out_fast", tint="red", shake=True, sfx=[("timpano", 0.0, 0.45)]),
    dict(at="E pra você, quem é mais esperto:", bg=versus_card("JINSHI", "MAOMAO", c1=AM, c2=PE, sub1="O FALSO EUNUCO", sub2="A APOTECÁRIA"), actors=[A("jinshi_c", "convencido", 250, 1750, 0.8, pose="hips", t_in=0.2), A("maomao_c", "desconfiado", 830, 1250, 0.8, flip=True, pose="think", t_in=0.5, expr2="convencido")], fg=label("QUEM?", 1500, 120, AM), fg_delay=0.75, cam="dolly",
         sfx=[("whoosh", 0.0, 0.4), ("pop", 0.6, 0.35)]),
    dict(at="Jinshi ou Maomao?", bg=jardim_palacio(), actors=[AURA_J(300, 1100, 300), A("jinshi_c", "convencido", 300, s=1.35, pose="hips"), AURA_M(780, 1100, 300), A("maomao_c", "convencido", 780, s=1.35, flip=True, pose="count")],
         fg=label("E VOCÊ?", 330, 160, AM), fg_delay=0.1, cam="pan_r", fx="leaves", sfx=[("ding", 0.1, 0.4)]),
    dict(at="Porque no palácio,", bg=palacio(), actors=[A("maomao_c", "desconfiado", 540, s=1.6, pose="think"), LANT(860, 700, 0.8, 0.0)], fg="", cam="punch",
         sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="ninguém sabe que", bg=caverna(), actors=[AURA_J(330, 1100, 420), A("jinshi_c", "envergonhado", 330, 1600, 1.4, pose="shy"), A("maomao_c", "apavorado", 790, 1600, 1.4, flip=True, pose="scared")],
         fg=label("APOTECÁRIA", 300, 130, PE), fg_delay=0.0, cam="zoom_out_fast", flash=True, sfx=[("boom", 0.0, 0.5)]),
]
