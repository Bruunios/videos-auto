from scene_base import *
from bg31 import *

LOOK = "frio"
AM, VM, VD, AZ, RS, LJ = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a"


def ev(svg, t_in):
    return P(svg, 0, 0, 1080, 1920, "float", enter="pop", t_in=t_in)


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


OLHO = (f'<ellipse cx="0" cy="0" rx="110" ry="62" fill="#f8f4ec" stroke="{OL}" stroke-width="8"/>'
        f'<circle cx="0" cy="0" r="44" fill="#c8323a" stroke="{OL}" stroke-width="6"/><circle cx="0" cy="0" r="14" fill="{OL}"/>'
        f'<circle cx="0" cy="-28" r="8" fill="{OL}"/><circle cx="24" cy="14" r="8" fill="{OL}"/><circle cx="-24" cy="14" r="8" fill="{OL}"/>')

SCENES = [
    # GANCHO — a máscara rachada, nome do anime escrito
    dict(at="O vilão da máscara", bg=campo_guerra_ninja(), actors=[A("kakashi_c", "surprised", 220, 1560, 1.1, pose="scared"), A("obito_racha_c", "angry", 640, 1820, 2.15, flip=True, pose="fist_up")],
         fg=label("NARUTO", 230, 150, LJ) + label("O VILÃO ERA ELE", 350, 90, AM) + stamp("SPOILER", VM, 830, 1740, 90, -10),
         fg_delay=0, fg_enter=False, cam="zoom_out_fast", flash=True, shake=True, fx="embers", trans="cut", sfx=[("boom", 0.0, 0.55), ("whoosh", 0.5, 0.4)]),
    dict(at="era o amigo morto.", bg=campo_guerra_ninja(seed=5), actors=[A("tobi_c", "angry", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("O AMIGO MORTO", VM, 540, 500, 110, -8), fg_delay=0.3, cam="punch", shake=True, sfx=[("impact", 0.3, 0.5)]),
    dict(at="E foi ele quem destruiu", bg=vila_ninja("night", True) + raposa_gigante(540, 760, 0.7), fg=label("DESTRUIU", 330, 150, VM), fg_delay=0.1,
         cam="pan_r", fx="embers", sfx=[("boom", 0.0, 0.5)]),
    dict(at="a infância do Naruto.", bg=vila_ninja("day"), actors=[A("naruto_c", "sad", 540, s=1.6, pose="tired")],
         fg=stamp("SOZINHO", AZ, 540, 520, 140, -8), fg_delay=0.4, cam="dolly", sfx=[("swoosh_down", 0.0, 0.4), ("impact", 0.4, 0.4)]),
    dict(at="Obito Uchiha era", bg=vila_ninja("day", seed=8), actors=[A("obito_kid_c", "happy", 540, s=1.8, pose="victory")],
         fg=label("OBITO", 330, 170, LJ), fg_delay=0.0, cam="in", fx="leaves", sfx=[("sparkle", 0.0, 0.4)]),
    dict(at="o ninja mais atrapalhado", bg=vila_ninja("day", seed=8), actors=[A("obito_kid_c", "scared", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("ATRAPALHADO", LJ, 540, 500, 110, -8), fg_delay=0.3, cam="punch", shake=True, sfx=[("boing", 0.0, 0.4), ("impact", 0.3, 0.4)]),
    dict(at="da equipe do Minato,", bg=vila_ninja("day", seed=2), actors=[A("obito_kid_c", "happy", 250, s=1.3, pose="wave"), A("minato_c", "happy", 540, s=1.35, pose="arms_wide"),
         A("kakashi_kid_c", "neutral", 830, s=1.3, flip=True, pose="cross")], fg=label("EQUIPE MINATO", 330, 110, AZ), fg_delay=0.1, cam="orbit",
         sfx=[("pop", 0.1, 0.35), ("pop", 0.7, 0.3)]),
    dict(at="ao lado do Kakashi.", bg=vila_ninja("day", seed=2), actors=[A("kakashi_kid_c", "neutral", 540, 2050, 2.6, no_gesture=True)],
         fg=label("KAKASHI", 330, 150, AZ), fg_delay=0.0, cam="punch", sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="Sonhava em virar Hokage.", bg=vila_ninja("day"), actors=[A("obito_kid_c", "happy", 380, s=1.6, pose="point_up"), pr(icon_star(0, 0, 1.6), 800, 760, 300, 300, 0.2)],
         fg=label("HOKAGE!", 330, 150, AM), fg_delay=0.2, cam="up", fx="sparkle", sfx=[("sparkle", 0.2, 0.4)]),
    dict(at="Numa missão na guerra,", bg=campo_guerra_ninja(), actors=[A("obito_kid_c", "determined", 330, s=1.3, pose="run1"), A("kakashi_kid_c", "determined", 720, s=1.3, pose="run2")],
         fg=label("GUERRA", 330, 160, VM), fg_delay=0.0, cam="pan_l", fx="speed", sfx=[("whoosh", 0.0, 0.5)]),
    dict(at="uma caverna desaba,", bg=caverna_desaba(1), fg=stamp("DESABOU", VM, 540, 520, 150, -8), fg_delay=0.2, cam="punch", flash=True, shake=True,
         fx="dust", sfx=[("boom", 0.0, 0.55)]),
    dict(at="e Obito fica esmagado.", bg=caverna_desaba(2), actors=[A("kakashi_kid_c", "scared", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("OBITO!", VM, 540, 520, 150, -10), fg_delay=0.2, cam="punch", shake=True, fx="dust", tint="night", sfx=[("impact", 0.0, 0.5)]),
    dict(at="Antes de apagar,", bg=caverna_desaba(2), actors=[L("obito_kid_c", "closed", 520, 1420, 1.4)], fg=label("ANTES DE APAGAR", 330, 100, AZ),
         fg_delay=0.0, cam="down", fx="dust", sfx=[("swoosh_down", 0.0, 0.45)]),
    dict(at="entrega o próprio olho pro Kakashi.", bg=caverna_desaba(1), actors=[A("kakashi_kid_c", "surprised", 380, s=1.5, pose="reach"), pr(OLHO, 790, 900, 260, 160, 0.4)],
         fg=stamp("O OLHO DELE", VM, 540, 500, 110, -8), fg_delay=0.8, cam="in", fx="sparkle", sfx=[("sparkle", 0.4, 0.45), ("impact", 0.8, 0.4)]),
    dict(at="Todo mundo acha que ele morreu.", bg=funeral(), actors=[A("minato_c", "sad", 330, s=1.3, pose="tired"), A("kakashi_kid_c", "sad", 760, s=1.3, flip=True, pose="shy")],
         fg=label("MORTO?", 330, 160, AZ), fg_delay=0.2, cam="pan_r", fx="rain", sfx=[("swoosh_down", 0.1, 0.4)]),
    dict(at="Só que um velho escondido", bg=esconderijo_raiz(), actors=[A("madara_c", "neutral", 860, s=1.4, flip=True, pose="think")],
         fg=label("UM VELHO", 330, 150, VD), fg_delay=0.1, cam="dolly", fx="fireflies", sfx=[("riser", 0.0, 0.5)]),
    dict(at="embaixo da terra salva o garoto:", bg=esconderijo_raiz(), actors=[A("obito_kid_c", "sad", 330, s=1.4, pose="tired", bandage=True), A("madara_c", "neutral", 780, s=1.4, flip=True, pose="reach")],
         fg=stamp("SALVO", VD, 540, 520, 150, -8), fg_delay=0.5, cam="pan_l", sfx=[("pop", 0.1, 0.35), ("impact", 0.5, 0.4)]),
    dict(at="Madara Uchiha.", bg=esconderijo_raiz(), actors=[A("madara_c", "angry", 540, 2050, 2.6, no_gesture=True)],
         fg=label("MADARA", 330, 170, VM), fg_delay=0.0, cam="punch", flash=True, trans="flash", sfx=[("boom", 0.0, 0.5)]),
    dict(at="E enche a cabeça dele de ódio.", bg=esconderijo_raiz(), actors=[A("obito_kid_c", "angry", 540, 2050, 2.6, no_gesture=True, bandage=True)],
         fg=stamp("ÓDIO", VM, 540, 520, 170, -10), fg_delay=0.5, cam="in", fx="embers", tint="red", sfx=[("riser", 0.0, 0.5), ("impact", 0.5, 0.45)]),
    # RE-GANCHO
    dict(at="Aí tudo vira de cabeça pra baixo.", bg=lua_sonho(), fg=label("E AÍ TUDO", 1110, 110, AM) + label("VIRA DO AVESSO", 1240, 100, VM), fg_delay=0.1,
         actors=[ev(stamp("REVIRAVOLTA", RS, 540, 1700, 100, -8), 0.5)], cam="orbit", shake=True, trans="glitch", sfx=[("glitch", 0.0, 0.45), ("boom", 0.5, 0.45)]),
    dict(at="Obito coloca uma máscara,", bg=esconderijo_raiz(), actors=[A("tobi_c", "neutral", 540, s=1.6, pose="stand")],
         fg=stamp("A MÁSCARA", AM, 540, 520, 130, -8), fg_delay=0.4, cam="dolly", fx="fireflies", sfx=[("whoosh", 0.0, 0.4), ("impact", 0.4, 0.4)]),
    dict(at="se chama de Tobi", bg=esconderijo_raiz(), actors=[A("tobi_c", "happy", 540, 2050, 2.6, no_gesture=True)],
         fg=label("TOBI", 330, 190, RS), fg_delay=0.3, cam="punch", sfx=[("pop", 0.3, 0.4)]),
    dict(at="e jura que é o próprio Madara.", bg=mito_verdade_card("Tobi é o Madara", False), actors=[A("tobi_c", "angry", 820, 1900, 0.95, flip=True, pose="point"), ev(stamp("MENTIRA!", VM, 540, 1150, 120, -8), 0.45)],
         fg="", cam="in", sfx=[("impact", 0.0, 0.45), ("tick", 0.6, 0.3), ("impact", 1.0, 0.4)]),
    dict(at="No dia em que Naruto nasce,", bg=vila_ninja("night"), actors=[A("minato_c", "happy", 330, s=1.35, pose="arms_wide"), A("kushina_c", "happy", 750, s=1.35, flip=True, pose="victory"), heartP(540, 560, 1.2, 0.3)],
         fg=label("NASCEU!", 330, 150, AM), fg_delay=0.0, cam="pan_r", fx="stars", sfx=[("sparkle", 0.0, 0.4)]),
    dict(at="ele solta a Raposa", bg=vila_ninja("night", True) + raposa_gigante(540, 640, 1.0), actors=[ev(stamp("RAPOSA!", VM, 540, 1450, 150, -8), 0.5)],
         fg="", cam="zoom_out_fast", flash=True, shake=True, fx="embers", sfx=[("boom", 0.0, 0.6), ("impact", 0.5, 0.45)]),
    dict(at="de Nove Caudas em Konoha.", bg=contador_card("9", "CAUDAS", cor="#e5383b", sub="EM CIMA DA VILA"), fg="", cam="punch",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.4, 0.3), ("boom", 0.9, 0.4)]),
    dict(at="Os pais do Naruto", bg=vila_ninja("night", True), actors=[A("minato_c", "determined", 330, s=1.4, pose="reach"), A("kushina_c", "determined", 750, s=1.4, flip=True, pose="arms_wide")],
         fg=label("OS PAIS", 330, 150, AZ), fg_delay=0.0, cam="orbit", fx="embers", sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="morrem protegendo o filho.", bg=vila_ninja("night", True), actors=[A("kushina_c", "sad", 540, 2050, 2.6, no_gesture=True), pr(broken_heart(0, 0, 1.4), 830, 720, 300, 300, 0.5)],
         fg="", cam="in", tint="night", sfx=[("swoosh_down", 0.0, 0.45), ("impact", 0.5, 0.4)]),
    dict(at="Anos depois,", bg=timeline_card([("Antes", "A raposa"), ("Depois", "A guerra")], 1, cor="#e5383b"), fg="", cam="up",
         sfx=[("tick", 0.0, 0.3), ("ding", 0.5, 0.35)]),
    dict(at="Obito começa a Quarta Guerra Ninja.", bg=campo_guerra_ninja(seed=7), actors=[A("tobi_c", "happy", 540, s=1.6, pose="arms_wide")],
         fg=stamp("4ª GUERRA", VM, 540, 520, 150, -8), fg_delay=0.6, cam="dolly", fx="embers", sfx=[("riser", 0.0, 0.5), ("boom", 0.6, 0.5)]),
    dict(at="O plano:", bg=lista_card("O PLANO", ["Lua vermelha", "Sonho sem fim", "Mundo preso"], 0, cor=VM), fg="", cam="in",
         sfx=[("pop", 0.0, 0.35)]),
    dict(at="prender o mundo inteiro num sonho sem fim.", bg=lua_sonho(), fg=label("SONHO SEM FIM", 1200, 110, VM), fg_delay=0.2, cam="zoom_out_fast",
         fx="stars", sfx=[("whoosh", 0.0, 0.5), ("riser", 1.0, 0.5)]),
    dict(at="Até que,", bg=campo_guerra_ninja(seed=9), actors=[A("naruto_c", "determined", 540, 2050, 2.6, no_gesture=True)],
         fg=qm(860, 640, 240, AM), fg_delay=0.0, cam="punch", sfx=[("pop", 0.0, 0.35)]),
    dict(at="numa luta,", bg=campo_guerra_ninja(seed=9), actors=[A("naruto_c", "angry", 260, s=1.2, pose="fist_up"), A("kakashi_c", "determined", 480, s=1.2, pose="point"),
         A("tobi_c", "angry", 830, s=1.35, flip=True, pose="fist_up")], fg="", cam="pan_r", flash=True, fx="speed", sfx=[("whoosh", 0.0, 0.4), ("impact", 0.4, 0.45)]),
    dict(at="a máscara racha.", bg=campo_guerra_ninja(seed=9), actors=[A("obito_racha_c", "angry", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("CRACK!", VM, 540, 520, 170, -10), fg_delay=0.0, cam="punch", flash=True, shake=True, sfx=[("glitch", 0.0, 0.3), ("boom", 0.1, 0.55)]),
    dict(at="E Kakashi vê o rosto", bg=campo_guerra_ninja(seed=4), actors=[A("kakashi_c", "surprised", 540, 2050, 2.6, no_gesture=True)],
         fg=label("É ELE?!", 330, 170, AM), fg_delay=0.3, cam="in", sfx=[("riser", 0.0, 0.4), ("impact", 0.3, 0.4)]),
    dict(at="do melhor amigo.", bg=antes_depois_card("AMIGO", "VILÃO", c1="#5ad07a", c2="#e5383b"), actors=[A("obito_c", "sad", 820, 1900, 0.95, flip=True, pose="shy")],
         fg="", cam="punch", sfx=[("impact", 0.0, 0.45)]),
    dict(at="Naruto não desiste dele.", bg=campo_guerra_ninja(seed=2), actors=[A("naruto_c", "determined", 330, s=1.4, pose="point"), A("obito_c", "sad", 760, s=1.4, flip=True, pose="tired")],
         fg=say(380, 560, "EU NÃO DESISTO!", 560, 160, 52), fg_delay=0.2, cam="orbit", sfx=[("pop", 0.2, 0.4)]),
    dict(at="Obito muda de lado,", bg=campo_guerra_ninja(seed=2), actors=[A("obito_c", "determined", 540, s=1.6, pose="victory")],
         fg=stamp("MUDOU DE LADO", VD, 540, 520, 110, -8), fg_delay=0.3, cam="up", fx="sparkle", sfx=[("sparkle", 0.0, 0.4), ("impact", 0.3, 0.4)]),
    dict(at="enfrenta o Madara,", bg=campo_guerra_ninja(seed=6), actors=[A("obito_c", "angry", 300, s=1.35, pose="fist_up"), A("madara_jovem_c", "angry", 780, s=1.4, flip=True, pose="fist_up")],
         fg=label("VERSUS", 330, 150, VM), fg_delay=0.0, cam="pan_l", shake=True, fx="speed", sfx=[("whoosh", 0.0, 0.4), ("impact", 0.5, 0.5)]),
    dict(at="e morre protegendo Naruto e Kakashi.", bg=campo_guerra_ninja(seed=6), actors=[A("naruto_c", "sad", 250, s=1.15, pose="reach"), A("obito_c", "happy", 540, s=1.45, pose="arms_wide"),
         A("kakashi_c", "sad", 830, s=1.15, flip=True, pose="reach"), heartP(540, 520, 1.3, 0.6)], fg=label("HERÓI", 330, 170, AM), fg_delay=0.9,
         cam="dolly", fx="revival", sfx=[("sparkle", 0.3, 0.45), ("impact", 0.9, 0.4)]),
    dict(at="Obito merecia perdão", bg=versus_card("PERDÃO", "NUNCA", c1="#5ad07a", c2="#e5383b", sub1="ELE SE REDIMIU", sub2="ELE DESTRUIU TUDO"),
         fg="", cam="in", sfx=[("impact", 0.0, 0.45)]),
    dict(at="ou não?", bg=campo_guerra_ninja(seed=6), actors=[A("obito_c", "sad", 540, 2050, 2.6, no_gesture=True)],
         fg=qm(860, 640, 260, AM), fg_delay=0.0, cam="punch", sfx=[("pop", 0.0, 0.4)]),
    dict(at="Pensa bem,", bg=esconderijo_raiz(), actors=[A("tobi_c", "neutral", 540, 2050, 2.6, no_gesture=True)],
         fg=label("PENSA BEM...", 330, 120, RS), fg_delay=0.0, cam="dolly", sfx=[("riser", 0.0, 0.4)]),
    dict(at="porque", bg=campo_guerra_ninja(), actors=[A("kakashi_c", "surprised", 220, 1560, 1.1, pose="scared"), A("obito_racha_c", "angry", 640, 1820, 2.15, flip=True, pose="fist_up")],
         fg="", cam="zoom_out_fast", fx="embers", sfx=[("whoosh", 0.0, 0.4)]),
]
