from scene_base import *
from bg26 import *

AM, VM, VD, AZ, RS, LJ = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f08a2a"


def bicho(cx, cy, s=1.0, mood="happy", wet=False, t_in=0.1, anim="float"):
    return propP(mogwai(0, 0, s, mood, wet), cx, cy, 420 * s, 420 * s, anim, t_in=t_in)


def monstro(cx, cy, s=1.0, leader=False, flip=False, t_in=0.1, anim="float"):
    return propP(creature(0, 0, s, leader, True, flip), cx, cy, 420 * s, 480 * s, anim, t_in=t_in)


def casulo(cx, cy, s=1.0, t_in=0.1):
    return propP(cocoon(0, 0, s), cx, cy, 260 * s, 320 * s, "float", t_in=t_in)


SCENES = [
    # GANCHO
    dict(at="O presente de Natal dele", bg=snow_town(True), actors=[monstro(300, 1150, 1.1, True, False, 0.0), monstro(800, 1200, 0.9, False, True, 0.0)],
         fg=label("DESTRUIU", 380, 170, VM) + label("A CIDADE", 540, 130) + label("GREMLINS", 1330, 90, VD),
         fg_delay=0, fg_enter=False, cam="punch", flash=True, shake=True, fx="snow", sfx=[("boom", 0.0, 0.5), ("swoosh_down", 0.4, 0.4)]),
    dict(at="quase destruiu a cidade inteira", bg=snow_town(True) + explosion(800, 900, 1.4), actors=[A("billy_c", "scared", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("PRESENTE?!", VM, 540, 460, 120, -8), fg_delay=0.1, cam="in", shake=True, fx="snow", sfx=[("impact", 0.1, 0.45), ("boom", 0.8, 0.4)]),
    dict(at="Um pai acha numa lojinha escondida de Chinatown", bg=hidden_shop(), actors=[A("pai_rand_c", "surprised", 360, s=1.4, pose="walk")],
         fg=label("LOJA ESCONDIDA", 480, 90, AM) + label("versão animada do Filme em Minutos", 1700, 38), fg_delay=0.1, cam="drift",
         sfx=[("whoosh", 0.0, 0.4), ("ding", 0.9, 0.35)]),
    dict(at="um bichinho peludo chamado Gizmo", bg=hidden_shop(), actors=[bicho(540, 1050, 1.5, "happy", False, 0.0)],
         fg=label("GIZMO", 380, 180, AM), fg_delay=0.1, cam="punch", fx="sparkle", sfx=[("pop", 0.0, 0.45), ("sparkle", 0.6, 0.35)]),
    dict(at="O dono não vende", bg=hidden_shop(), actors=[A("velho_loja_c", "angry", 540, s=1.6, pose="cross")],
         fg=stamp("NÃO VENDE", VM, 540, 420, 120, -8), fg_delay=0.1, cam="in", sfx=[("impact", 0.1, 0.45)]),
    dict(at="mas o neto vende escondido", bg=hidden_shop(False), actors=[A("estudante2", "smile", 330, s=1.35, pose="reach"),
         A("pai_rand_c", "happy", 780, s=1.35, flip=True, pose="wave"), billP(500, 900, -12, 0.3)],
         fg=say(330, 520, "psiu...", 300, 140, 64), fg_delay=0.1, cam="out", sfx=[("tick", 0.1, 0.3), ("paper", 0.6, 0.4)]),
    dict(at="Com três regras", bg=paper_bg("#1e1a2a"), actors=[bicho(540, 1100, 1.1, "happy", False, 0.0)],
         fg=bignum("3", 760, 520, AM) + label("REGRAS", 1450, 140), fg_delay=0.0, cam="punch", sfx=[("tick", 0.0, 0.3), ("tick", 0.3, 0.3), ("tick", 0.6, 0.3)]),
    dict(at="Nada de luz forte", bg=rules_card(1), fg="", cam="in", sfx=[("impact", 0.1, 0.45)]),
    dict(at="Nunca molhar", bg=rules_card(2), fg="", cam="drift", sfx=[("impact", 0.0, 0.45), ("swoosh_down", 0.4, 0.3)]),
    dict(at="E nunca, jamais", bg=rules_card(3), fg=stamp("NUNCA!", VM, 540, 1080, 150, -8), fg_delay=0.5,
         cam="punch", shake=True, sfx=[("impact", 0.0, 0.45), ("boom", 0.5, 0.45)]),
    dict(at="dar comida depois da meia-noite", bg=paper_bg("#1c1f44"), actors=[propP(clock(0, 0, 200, 12, 0), 540, 800, 460, 460, "float", t_in=0.0),
         propP(drumstick(0, 0, 1.0), 540, 1250, 420, 240, "float", t_in=0.5)],
         fg=label("00:00", 470, 150, AM) + stamp("PROIBIDO", VM, 540, 1050, 110, -8), fg_delay=0.9, cam="in", shake=True,
         sfx=[("tick", 0.0, 0.35), ("pop", 0.5, 0.4), ("impact", 0.9, 0.45), ("tick", 1.4, 0.3)]),
    dict(at="Billy ganha o Gizmo de presente", bg=living_xmas(), actors=[A("billy_c", "happy", 400, s=1.45, pose="both_up"), bicho(800, 1250, 0.8, "happy", False, 0.3)],
         fg=label("BILLY", 420, 160, AM) + label("FELIZ NATAL", 560, 90, VD), fg_delay=0.1, cam="out", fx="sparkle", sfx=[("ding", 0.1, 0.4), ("pop", 0.6, 0.4)]),
    dict(at="Até que um copo d'água vira", bg=kitchen(), actors=[propP(water_glass(0, 0, 1.6, 60), 600, 900, 400, 400, "float", t_in=0.0),
         bicho(540, 1250, 0.9, "sad", True, 0.2)], fg=label("SPLASH!", 420, 170, AZ), fg_delay=0.1, cam="punch", shake=True, fx="bubbles",
         sfx=[("swoosh_down", 0.0, 0.45), ("pop", 0.5, 0.4)]),
    dict(at="Saem cinco filhotes das costas do Gizmo", bg=kitchen(), actors=[bicho(540, 1150, 1.0, "sad", False, 0.0)] +
         [propP(mogwai(0, 0, 0.45, "happy"), x, 1450, 190, 190, "float", t_in=0.2 + i * 0.15) for i, x in enumerate((140, 330, 540, 750, 940))],
         fg=bignum("5", 640, 380, AM) + label("FILHOTES", 820, 110), fg_delay=0.1, cam="out", sfx=[("pop", 0.2, 0.35), ("pop", 0.5, 0.35), ("pop", 0.8, 0.35), ("pop", 1.1, 0.35)]),
    dict(at="E o líder, o Stripe", bg=paper_bg("#2a1a2e"), actors=[propP(mogwai(0, 0, 1.3, "sad"), 540, 1050, 560, 560, "float", t_in=0.0)],
         fg=label("O LÍDER", 380, 170, LJ) + label("STRIPE", 1500, 140, AM), fg_delay=0.0, cam="punch", sfx=[("riser", 0.0, 0.4), ("impact", 0.7, 0.4)]),
    dict(at="tem um moicano branco e cara de mau", bg=paper_bg("#2a1a2e"), actors=[monstro(540, 1050, 1.3, True, False, 0.0)],
         fg=label("CARA DE MAU", 470, 120, VM) + label("versão nossa", 1600, 46), fg_delay=0.1, cam="in", tint="#3a1020", sfx=[("glitch", 0.1, 0.4), ("heartbeat", 0.8, 0.4)]),
    dict(at="Os filhotes roem o fio do relógio", bg=bedroom(True), actors=[propP(clock(0, 0, 160, 11, 30), 540, 700, 360, 360, "float", t_in=0.0),
         propP(mogwai(0, 0, 0.6, "happy"), 300, 1250, 260, 260, "float", t_in=0.2)], fg=label("11:30?", 1650, 120, AM) + label("O FIO ROÍDO", 420, 90, VM),
         fg_delay=0.1, cam="in", sfx=[("tick", 0.1, 0.3), ("click", 0.6, 0.4), ("tick", 1.0, 0.3)]),
    dict(at="e o Billy dá frango depois da meia-noite", bg=bedroom(True), actors=[A("billy_c", "smile", 330, s=1.35, pose="reach"),
         propP(drumstick(0, 0, 1.0), 700, 1000, 420, 240, "float", t_in=0.2), propP(mogwai(0, 0, 0.6, "happy"), 820, 1300, 260, 260, "float", t_in=0.3)],
         fg=label("JÁ ERA 00:15", 460, 100, VM), fg_delay=0.1, cam="out", sfx=[("pop", 0.2, 0.4), ("tick", 0.8, 0.35)]),
    dict(at="De manhã, casulos", bg=bedroom(False), actors=[casulo(260, 1200, 1.0, 0.0), casulo(540, 1150, 1.2, 0.2), casulo(820, 1200, 1.0, 0.4)],
         fg=label("CASULOS", 380, 170, VD), fg_delay=0.1, cam="punch", shake=True, sfx=[("swoosh_down", 0.0, 0.4), ("boing", 0.4, 0.4)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem", bg=paper_bg("#2a0e14"), actors=[A("billy_c", "scared", 540, 2050, 2.6, no_gesture=True)],
         fg=label("O PIOR", 380, 170, VM) + label("AINDA VEM", 540, 120), fg_delay=0.0, cam="punch", shake=True, flash=True, sfx=[("whoosh", 0.0, 0.4), ("boom", 0.4, 0.5)]),
    dict(at="Dos casulos saem gremlins", bg=bedroom(True), actors=[casulo(260, 1250, 0.8, 0.0), monstro(560, 1100, 1.2, False, False, 0.2), monstro(860, 1150, 0.9, False, True, 0.5)],
         fg=stamp("GREMLINS", VD, 540, 420, 140, -8), fg_delay=0.2, cam="in", flash=True, shake=True, tint="#2a0e20", sfx=[("glitch", 0.0, 0.4), ("boom", 0.3, 0.5)]),
    dict(at="Eles atacam a casa", bg=kitchen(dark=True), actors=[A("mae_billy_c", "angry", 330, s=1.4, pose="fist_up"), monstro(800, 1150, 0.9, False, True, 0.1)],
         fg=label("ATAQUE NA COZINHA", 380, 90, VM), fg_delay=0.1, cam="out", shake=True, sfx=[("impact", 0.1, 0.45), ("boing", 0.6, 0.4)]),
    dict(at="depois a cidade toda", bg=snow_town(True, False), actors=[monstro(200, 1300, 0.7, False, False, 0.0), monstro(540, 1250, 0.8, False, True, 0.2), monstro(880, 1300, 0.7, False, False, 0.4)],
         fg=label("A CIDADE TODA", 380, 120, VM), fg_delay=0.1, cam="drift", fx="snow", sfx=[("whoosh", 0.0, 0.4), ("pop", 0.5, 0.4), ("pop", 0.8, 0.4)]),
    dict(at="na véspera de Natal", bg=snow_town(True), actors=[A("billy_c", "scared", 540, s=1.6, pose="head_hold")],
         fg=stamp("24/12", VM, 540, 440, 140, -8), fg_delay=0.1, cam="in", fx="snow", sfx=[("ding", 0.1, 0.4), ("impact", 0.6, 0.4)]),
    dict(at="O Stripe pula numa piscina", bg=pool_hall(), actors=[monstro(540, 700, 1.0, True, False, 0.0, "fall")],
         fg=label("TCHIBUM!", 380, 170, AZ), fg_delay=0.1, cam="down", fx="bubbles", sfx=[("swoosh_down", 0.0, 0.45), ("impact", 0.6, 0.45)]),
    dict(at="e cria um exército", bg=pool_hall(), actors=[monstro(x, 1250 + (i % 2) * 120, 0.6, False, i % 2 == 0, 0.1 + i * 0.12) for i, x in enumerate((130, 330, 540, 750, 950))],
         fg=label("UM EXÉRCITO", 380, 130, VM), fg_delay=0.1, cam="out", shake=True, sfx=[("pop", 0.1, 0.35), ("pop", 0.35, 0.35), ("pop", 0.6, 0.35), ("boom", 0.9, 0.4)]),
    dict(at="Os gremlins lotam o cinema pra ver Branca de Neve", bg=cinema_hall(), actors=[monstro(x, 1250, 0.55, False, False, 0.1 + i * 0.1) for i, x in enumerate((200, 420, 660, 880))],
         fg=label("SESSÃO LOTADA", 520, 100, AM) + label("BRANCA DE NEVE", 380, 70, "#1e1a2a"), fg_delay=0.1, cam="in", sfx=[("pop", 0.2, 0.35), ("tick", 0.8, 0.3), ("pop", 1.4, 0.35)]),
    dict(at="e o Billy explode tudo", bg=cinema_hall(True), actors=[A("billy_c", "determined", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("BUM!", VM, 540, 460, 200, -8), fg_delay=0.0, cam="punch", flash=True, shake=True, tint="#3a1a0a", sfx=[("boom", 0.0, 0.6)]),
    dict(at="Só que o Stripe escapa", bg=store_fountain(), actors=[monstro(540, 1100, 1.0, True, False, 0.0)],
         fg=label("ESCAPOU!", 450, 150, LJ), fg_delay=0.1, cam="punch", sfx=[("whoosh", 0.0, 0.4), ("glitch", 0.5, 0.4)]),
    dict(at="pra uma fonte numa loja", bg=store_fountain(), actors=[monstro(540, 1250, 0.8, True, True, 0.0)],
         fg=label("A FONTE", 380, 160, AZ) + qm(900, 900, 220, VM), fg_delay=0.1, cam="in", fx="bubbles", sfx=[("swoosh_down", 0.1, 0.4), ("heartbeat", 0.7, 0.4)]),
    dict(at="Aí o Gizmo abre a cortina", bg=store_fountain(), actors=[bicho(540, 1100, 1.4, "happy", False, 0.0)],
         fg=label("A CORTINA!", 470, 130, AM), fg_delay=0.1, cam="up", sfx=[("riser", 0.0, 0.45), ("click", 0.8, 0.4)]),
    dict(at="O sol derrete o Stripe", bg=store_fountain(True), actors=[monstro(540, 1200, 1.0, True, False, 0.0, "fall")],
         fg=stamp("DERRETEU", AM, 540, 520, 130, -8), fg_delay=0.3, cam="punch", flash=True, shake=True, glow=True, sfx=[("sparkle", 0.0, 0.4), ("boom", 0.4, 0.5)]),
    dict(at="No fim, o velho leva o Gizmo embora", bg=living_xmas(), actors=[A("velho_loja_c", "neutral", 420, s=1.45, pose="reach"), bicho(820, 1250, 0.8, "sad", False, 0.2)],
         fg=label("ADEUS, GIZMO", 480, 110, AM), fg_delay=0.1, cam="out", fx="snow", sfx=[("whoosh", 0.1, 0.4), ("ding", 0.8, 0.35)]),
    dict(at="vocês ainda não estão prontos", bg=living_xmas(), actors=[A("velho_loja_c", "determined", 540, 2050, 2.6, no_gesture=True)],
         fg=say(540, 460, "ainda não...", 520, 170, 72), fg_delay=0.1, cam="in", sfx=[("pop", 0.1, 0.4), ("heartbeat", 0.8, 0.35)]),
    dict(at="Gizmo ou Stripe", bg=paper_bg("#1e1a2a"), actors=[bicho(300, 1050, 0.9, "happy", False, 0.0), monstro(800, 1050, 0.9, True, True, 0.2)],
         fg=label("GIZMO", 380, 120, AM) + label("OU", 520, 90) + label("STRIPE?", 660, 120, LJ), fg_delay=0.0, cam="out", sfx=[("pop", 0.0, 0.4), ("pop", 0.6, 0.4)]),
    dict(at="qual você levaria pra casa", bg=living_xmas(), actors=[A("voce", "think", 540, s=1.6, pose="think")],
         fg=label("QUAL VOCÊ", 380, 130, AM) + label("LEVARIA?", 520, 130) + qm(880, 950, 220, VM), fg_delay=0.1, cam="in", sfx=[("pop", 0.1, 0.4), ("tick", 0.8, 0.3)]),
    dict(at="Pensa bem, porque", bg=snow_town(True), actors=[propP(gift(0, 0, 1.6, "#3a9a5a"), 540, 1100, 420, 420, "float", t_in=0.0)],
         fg=label("PENSA BEM...", 380, 130, VM), fg_delay=0.1, cam="punch", shake=True, fx="snow", sfx=[("riser", 0.0, 0.45), ("impact", 0.7, 0.45)]),
]
