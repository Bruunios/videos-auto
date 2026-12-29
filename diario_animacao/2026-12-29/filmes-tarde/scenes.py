from scene_base import *
from bg5 import stamp
from bg10 import say, icon_angry
from bg28 import contador_card, versus_card, antes_depois_card, mito_verdade_card
from bg41 import (capsula, holo_pais, cristal_verde, jornal, multidao, fortaleza_gelo, torre_lex, universo_bolso,
                  buraco_negro_cidade, redacao)
from bichos import dog
from bg33 import city, espaco

LOOK = "vivo"
AM, VM, VD, AZ, RS, LJ, RX, BR = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f28a2a", "#c08aff", "#f8f4ec"


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


HOLO = lambda cx, cy, s=1.0, t=0.0: B(lambda tt: holo_pais(0, 0, s, t=tt), cx, cy, w=int(620 * s), h=int(640 * s))
CAPS = lambda: B(lambda t: capsula(-260 + t * 330, 120 - t * 110, 1.1, -30, t=t), 540, 900, w=1100, h=700)
CRI = lambda cx, cy, s=1.0, t=0.2: pr(cristal_verde(0, 0, s), cx, cy, int(340 * s), int(420 * s), t)
JOR = lambda cx, cy, s=1.0, t=0.2, tit="LEX PRESO!": pr(jornal(0, 0, s, tit), cx, cy, int(560 * s), int(700 * s), t)
MULT = lambda cx, cy, s=1.0, pl=("FORA!", "MENTIROSO", "?!"): B(lambda t: multidao(0, 0, s, t=t, placas=pl), cx, cy, w=int(1300 * s), h=int(560 * s))
KRYPTO = lambda: B(lambda t: dog(0, 0, 1.6, t=t, run=1, expr="feliz"), 300 + 0, 1330, w=700, h=560, vel=(160, 0))

# fichas (iguais do início ao fim; versão NOSSA, nada do traje/símbolo/capa oficiais):
# Kal = cabelo castanho-avermelhado, traje VERDE-ÁGUA, cachecol dourado, medalha-estrela (marca)
# Ultraman = clone, traje GRAFITE, máscara e cachecol vinho | Lex = grisalho, terno branco, ÓCULOS ESCUROS (marca)
# Lois = cabelo afro, blazer laranja (marca: o jornal) | Senhor Incrível = jaqueta roxa e FONES (marca)
# Pais = holograma azul-gelo | Krypto = cachorro caramelo
SCENES = [
    # GANCHO
    dict(at="Os pais do Superman", musica="07_investigacao", bg=fortaleza_gelo(), actors=[HOLO(400, 1150, 1.3), A("kal_c", "apavorado", 830, 1600, 1.6, anim="panico", flip=True)],
         fg=label("SUPERMAN", 230, 140, AM) + say(420, 520, "DOMINE A TERRA!", 560, 150, 54) + stamp("SPOILER", VM, 830, 1840, 80, -10), fg_delay=0, fg_enter=False, cam="punch", flash=True, shake=True, trans="cut",
         sfx=[("boom", 0.0, 0.55), ("sting", 0.2, 0.4)]),
    dict(at="mandaram ele dominar a Terra.", bg=espaco(), actors=[A("kal_c", "gritando", 540, 2050, 2.6, no_gesture=True)], fg=label("DOMINAR", 330, 150, VM) + label("A TERRA", 480, 140, BR), fg_delay=0.2,
         cam="in", shake=True, sfx=[("impact", 0.2, 0.45), ("trovao", 0.5, 0.3)]),
    dict(at="E ele nunca soube.", bg=fortaleza_gelo(), actors=[A("kal_c", "confuso", 540, s=1.5, pose="shrug")], fg=qm(540, 520, 260), fg_delay=0.2, cam="orbit", fx="snow",
         sfx=[("duvida", 0.2, 0.4)]),
    dict(at="Quando bebê,", bg=espaco(), actors=[CAPS()], fg=label("BEBÊ", 330, 170, AZ), fg_delay=0.1, cam="pan_r", fx="stars", trans="whip_v", sfx=[("whoosh", 0.0, 0.45), ("magia", 0.3, 0.3)]),
    dict(at="ele foi mandado de Krypton", bg=espaco(planeta=False), actors=[CAPS()], fg=label("KRYPTON", 330, 150, RX), fg_delay=0.1, cam="zoom_out_fast", fx="speed",
         sfx=[("motor", 0.0, 0.35), ("swoosh_down", 0.4, 0.3)]),
    dict(at="com uma mensagem gravada.", bg=fortaleza_gelo(), actors=[HOLO(540, 1150, 1.5)], fg=label("MENSAGEM", 300, 140, AZ), fg_delay=0.2, cam="up",
         sfx=[("magia", 0.0, 0.4), ("click", 0.4, 0.3)]),
    dict(at="Só que metade chegou estragada.", bg=fortaleza_gelo(), actors=[HOLO(540, 1150, 1.5)], fg=stamp("ESTRAGADA", VM, 540, 480, 120, -8), fg_delay=0.3, cam="punch",
         trans="glitch", tint="red", sfx=[("glitch", 0.0, 0.45), ("carimbo", 0.3, 0.4)]),
    dict(at="Ele cresceu ouvindo só a parte bonita:", bg=city("day"), actors=[A("kal_c", "orgulhoso", 540, s=1.6, pose="hips")],
         fg=label("KAL", 300, 190, VD) + label("versão animada do Filme em Minutos", 1840, 36, BR), fg_delay=0.0, cam="dolly", sfx=[("pop", 0.0, 0.4), ("fanfarra", 0.4, 0.25)]),
    dict(at="proteja as pessoas.", bg=city("day"), actors=[A("kal_c", "encantado", 540, 1300, 1.4, anim="flutua"), A("bia", "apaixonado", 220, s=1.2, pose="wave"), A("theo", "rindo", 860, s=1.2, flip=True, pose="victory")],
         fg=say(540, 460, "PROTEJA AS PESSOAS", 600, 150, 50), fg_delay=0.2, cam="pan_l", fx="hearts", sfx=[("harpa", 0.1, 0.35)]),
    dict(at="Aí entra Lex Luthor,", bg=torre_lex(), actors=[A("lex_c", "convencido", 540, s=1.6, pose="cross")], fg=label("LEX", 300, 200, VD), fg_delay=0.0, cam="up",
         sfx=[("pizz", 0.0, 0.4), ("pop", 0.1, 0.35)]),
    dict(at="o bilionário.", bg=torre_lex(), actors=[A("lex_c", "piscadinha", 540, 2050, 2.6, no_gesture=True)], fg=stamp("BILIONÁRIO", AM, 540, 480, 110, -8), fg_delay=0.2, cam="punch",
         sfx=[("moeda", 0.1, 0.4), ("carimbo", 0.3, 0.4)]),
    dict(at="Lex invade a Fortaleza da Solidão,", bg=fortaleza_gelo(), actors=[A("lex_c", "desconfiado", 200, s=1.4, vel=(260, 0), pose="walk")], fg=label("FORTALEZA", 300, 130, AZ), fg_delay=0.2,
         cam="pan_r", fx="snow", sfx=[("passos", 0.0, 0.4), ("vento", 0.2, 0.3)]),
    dict(at="conserta a mensagem", bg=fortaleza_gelo(), actors=[HOLO(700, 1100, 1.1), A("lex_c", "pensativo", 280, s=1.4, pose="reach")], fg=label("CLIQUE...", 300, 120, AM), fg_delay=0.3, cam="in",
         sfx=[("click", 0.2, 0.4), ("tick", 0.6, 0.3)]),
    dict(at="e mostra pro mundo inteiro.", bg=city("day"), actors=[MULT(540, 1480, 1.0, ("?!", "O QUÊ?", "!!"))], fg=label("AO VIVO", 300, 140, VM), fg_delay=0.1, cam="zoom_out_fast",
         trans="whip_v", sfx=[("telefone", 0.0, 0.35), ("susto", 0.4, 0.35)]),
    dict(at="A parte escondida dizia:", bg=fortaleza_gelo(), actors=[HOLO(540, 1150, 1.5)], fg=label("A PARTE", 280, 140, BR) + label("ESCONDIDA", 420, 130, VM), fg_delay=0.1, cam="dolly", tint="red",
         sfx=[("rufo", 0.0, 0.4)]),
    dict(at="governe os humanos fracos.", bg=espaco(), actors=[A("kal_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=label("GOVERNE", 300, 150, VM) + label("OS FRACOS", 450, 140, BR), fg_delay=0.1,
         cam="punch", shake=True, flash=True, sfx=[("timpano", 0.0, 0.45), ("trovao", 0.3, 0.3)]),
    dict(at="O herói virou ameaça", bg=antes_depois_card("HERÓI", "AMEAÇA", c1=VD, c2=VM), actors=[A("kal_c", "orgulhoso", 300, 1500, 1.0, pose="hips"), A("kal_c", "furioso", 780, 1500, 1.0, flip=True, pose="fist_up")], fg="",
         cam="in", sfx=[("ding", 0.0, 0.35), ("fracasso", 0.6, 0.35)]),
    dict(at="da noite pro dia.", bg=city("night"), actors=[A("kal_c", "sad", 540, s=1.5, pose="tired")], fg=label("DA NOITE", 300, 150, AZ) + label("PRO DIA", 450, 150, BR), fg_delay=0.1, cam="pan_l", fx="stars",
         sfx=[("sino", 0.0, 0.3)]),
    dict(at="A população se vira contra ele.", bg=city("night"), actors=[MULT(540, 1500, 1.0), A("kal_c", "envergonhado", 540, 1040, 0.9, anim="flutua")], fg=icon_angry(880, 400, 1.2), fg_delay=0.3,
         cam="orbit", shake=True, sfx=[("buzina", 0.2, 0.3), ("coro", 0.0, 0.3)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem.", musica="06_tensao", bg=torre_lex(noite=True), actors=[A("kal_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=label("MAS...", 320, 180, VM), fg_delay=0.2,
         cam="zoom_out_fast", flash=True, trans="glitch", sfx=[("glitch", 0.0, 0.45), ("heartbeat", 0.3, 0.4)]),
    dict(at="Lex tem um clone do Superman,", bg=torre_lex(noite=True), actors=[A("lex_c", "gargalhada", 280, s=1.4, pose="arms_wide"), A("ultraman_c", "furioso", 780, s=1.5, flip=True, pose="flex")],
         fg=stamp("CLONE", VM, 540, 480, 160, -8), fg_delay=0.3, cam="pan_r", sfx=[("risadinha", 0.0, 0.4), ("carimbo", 0.3, 0.45)]),
    dict(at="o Ultraman, mais bruto.", bg=versus_card("KAL", "ULTRAMAN", c1=VD, c2="#8a8a9a", sub1="ORIGINAL", sub2="CLONE"), actors=[A("kal_c", "desconfiado", 300, 1500, 1.1, pose="cross"), A("ultraman_c", "gritando", 780, 1500, 1.1, flip=True, pose="fist_up")],
         fg="", cam="punch", shake=True, sfx=[("rugido", 0.1, 0.4), ("impact", 0.4, 0.4)]),
    dict(at="E prende o herói num universo de bolso,", bg=universo_bolso(), actors=[A("kal_c", "apavorado", 540, 1500, 1.4, anim="cai")], fg=label("UNIVERSO", 260, 140, RX) + label("DE BOLSO", 400, 140, BR), fg_delay=0.2,
         cam="dolly", trans="zoom", sfx=[("queda", 0.0, 0.4), ("magia", 0.4, 0.3)]),
    dict(at="uma prisão cheia de kriptonita.", bg=universo_bolso(), actors=[A("kal_c", "tonto", 540, 2050, 2.6, no_gesture=True), CRI(860, 600, 0.9, 0.3)], fg=label("KRIPTONITA", 320, 120, VD), fg_delay=0.1,
         cam="in", tint="night", sfx=[("tontura", 0.0, 0.4), ("sparkle", 0.3, 0.3)]),
    dict(at="Quem salva é a Lois Lane", bg=redacao(), actors=[A("lois_c", "orgulhoso", 540, s=1.6, pose="point")], fg=label("LOIS", 300, 200, LJ), fg_delay=0.0, cam="up",
         sfx=[("pop", 0.0, 0.4), ("pencil", 0.4, 0.3)]),
    dict(at="e o Senhor Incrível.", bg=universo_bolso(), actors=[A("incrivel_c", "convencido", 540, s=1.6, pose="salute")], fg=label("SENHOR", 280, 150, RX) + label("INCRÍVEL", 430, 140, BR), fg_delay=0.0,
         cam="pan_l", fx="sparkle", sfx=[("ding", 0.1, 0.4), ("sparkle", 0.3, 0.3)]),
    dict(at="Só que a prisão desaba", bg=universo_bolso(), actors=[A("kal_c", "gritando", 300, s=1.3, pose="scared"), A("incrivel_c", "apavorado", 780, s=1.3, flip=True, anim="panico")],
         fg=stamp("DESABA!", VM, 540, 480, 150, -10), fg_delay=0.2, cam="punch", shake=True, flash=True, sfx=[("boom", 0.1, 0.45), ("queda", 0.4, 0.35)]),
    dict(at="e vira um buraco negro engolindo Metrópolis.", bg=buraco_negro_cidade(), actors=[A("theo", "apavorado", 300, s=1.2, anim="corre", vel=(-120, 0)), A("bia", "gritando", 760, s=1.2, anim="panico", flip=True)],
         fg=label("METRÓPOLIS", 1000, 110, AM), fg_delay=0.3, cam="zoom_out_fast", sfx=[("vento", 0.0, 0.45), ("susto", 0.4, 0.35)]),
    dict(at="O cachorro Krypto ajuda,", musica="03_aventura_epica", bg=city("day"), actors=[KRYPTO()], fg=label("KRYPTO", 320, 180, LJ), fg_delay=0.1, cam="pan_r", fx="speed",
         sfx=[("latido", 0.2, 0.45), ("fanfarra", 0.5, 0.3)]),
    dict(at="e o Superman joga o clone", bg=buraco_negro_cidade(), actors=[A("kal_c", "furioso", 300, s=1.4, pose="fist_up"), A("ultraman_c", "apavorado", 760, 1300, 1.3, anim="gira", flip=True)],
         fg=stamp("POW!", AM, 540, 480, 170, -10), fg_delay=0.3, cam="punch", shake=True, flash=True, sfx=[("impact", 0.3, 0.5), ("whoosh", 0.1, 0.4)]),
    dict(at="dentro do vórtice.", bg=buraco_negro_cidade(raio=380), actors=[A("ultraman_c", "tonto", 540, 900, 0.8, anim="gira")], fg=label("TCHAU!", 1000, 140, BR), fg_delay=0.3, cam="orbit",
         sfx=[("swoosh_down", 0.0, 0.4), ("pop", 0.6, 0.3)]),
    dict(at="A Lois publica os crimes do Lex no jornal,", bg=redacao(), actors=[A("lois_c", "orgulhoso", 260, s=1.4, pose="victory"), JOR(760, 900, 0.9, 0.3)], fg="", cam="in",
         sfx=[("paper", 0.2, 0.4), ("camera", 0.6, 0.35)]),
    dict(at="e ele vai preso.", bg=torre_lex(), actors=[A("lex_c", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=stamp("PRESO", VM, 540, 480, 170, -10), fg_delay=0.2, cam="punch", shake=True,
         sfx=[("apito", 0.0, 0.35), ("carimbo", 0.2, 0.45)]),
    dict(at="E o Superman escolhe:", bg=city("tarde"), actors=[A("kal_c", "pensativo", 540, s=1.6, pose="think")], fg=label("ESCOLHA", 300, 160, AM), fg_delay=0.2, cam="dolly", fx="fireflies",
         sfx=[("harpa", 0.0, 0.3)]),
    dict(at="não vai ser o conquistador", bg=city("tarde"), actors=[A("kal_c", "orgulhoso", 540, 2050, 2.6, no_gesture=True)], fg=stamp("NÃO", VM, 540, 480, 180, -10) + label("CONQUISTADOR", 1000, 100, BR), fg_delay=0.2,
         cam="punch", sfx=[("carimbo", 0.2, 0.45), ("fanfarra", 0.5, 0.3)]),
    dict(at="que os pais queriam.", bg=fortaleza_gelo(), actors=[HOLO(700, 1100, 1.0), A("kal_c", "aliviado", 300, s=1.4, pose="wave")], fg=label("ADEUS", 300, 160, AZ), fg_delay=0.2, cam="pan_l",
         fx="sparkle", sfx=[("sininhos", 0.1, 0.35)]),
    dict(at="E você, obedecia aos pais", bg=versus_card("PAIS", "CORAÇÃO", c1=AZ, c2=VM), actors=[HOLO(300, 1250, 0.8), A("kal_c", "pensativo", 780, 1500, 1.1, flip=True, pose="think")], fg="", cam="in",
         sfx=[("ding", 0.0, 0.4), ("pop", 0.5, 0.3)]),
    dict(at="ou ao coração?", bg=city("day"), actors=[A("kal_c", "apaixonado", 540, 2050, 2.6, no_gesture=True)], fg=qm(540, 480, 240) + heart(860, 700, 1.4), fg_delay=0.2, cam="orbit", fx="hearts",
         sfx=[("harpa", 0.1, 0.35)]),
    # LOOP -> "Os pais do Superman mandaram..."
    dict(at="Tudo começou quando o mundo descobriu que", bg=fortaleza_gelo(), actors=[HOLO(540, 1100, 1.4), A("kal_c", "desconfiado", 860, 1500, 1.1, flip=True, pose="lean")],
         fg=label("E AÍ...", 300, 160, AM), fg_delay=0.2, cam="zoom_out_fast", trans="flash", sfx=[("riser", 0.0, 0.4), ("rufo", 0.5, 0.3)]),
]
