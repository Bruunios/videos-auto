from scene_base import *

ESC = "#140e22"
AM, VM, VD, AZ, RS, LI, TE = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#c88ae8", "#5ac8b0"


def espada(cx, cy, rot=-25, s=1.4, c=TE, glow=True, t_in=0.1):
    return propP(nichirin(0, 0, rot, s, c, glow), cx, cy, 900, 600, "float", t_in=t_in)


def fantasma(cx, cy, s=1.0, t_in=0.2):
    svg = (f'<g transform="scale({s})"><path d="M-90,120 V-20 A90,90 0 0,1 90,-20 V120 L60,95 L30,120 L0,95 L-30,120 L-60,95 Z" '
           f'fill="#e8f2ff" stroke="{OL}" stroke-width="7" opacity="0.88"/>'
           f'<circle cx="-30" cy="-20" r="13" fill="{OL}"/><circle cx="30" cy="-20" r="13" fill="{OL}"/></g>')
    return propP(svg, cx, cy, 220 * s, 280 * s, "drift", t_in=t_in)


def orbe(cx, cy, s=1.0, t_in=0.2, c=LI):
    svg = (f'<g transform="scale({s})"><circle cx="0" cy="0" r="120" fill="{c}" opacity="0.25"/>'
           f'<circle cx="0" cy="0" r="70" fill="{c}" stroke="{OL}" stroke-width="7"/>'
           f'<circle cx="-22" cy="-22" r="18" fill="#fff" opacity="0.8"/></g>')
    return propP(svg, cx, cy, 260 * s, 260 * s, "float", t_in=t_in)


def raio_puro():
    return (f'<rect width="{W}" height="{H}" fill="#0a0818"/>'
            + "".join(f'<path d="M540,900 L{540+700*__import__("math").cos(a/57.3):.0f},{900+900*__import__("math").sin(a/57.3):.0f}" '
                      f'stroke="{TE}" stroke-width="{18 if i % 2 else 8}" opacity="0.7"/>' for i, a in enumerate(range(0, 360, 20)))
            + f'<circle cx="540" cy="900" r="220" fill="{TE}" opacity="0.35"/>')


def popstamp(text, c, cx, cy, fs=120, rot=-8, t_in=0.5):
    w = max(360, len(text) * fs * 0.95 + 160)
    return propP(stamp(text, c, 0, fs * 0.35, fs, rot), cx, cy, w, fs * 1.6, "float", t_in=t_in)


SCENES = [
    # GANCHO
    dict(at="Pra derrotar o vilão", bg=raio_puro(), actors=[A("ichigo_c", "determined", 540, s=1.6, pose="fist_up")],
         fg=label("PERDEU TODOS", 440, 110, AM) + label("OS PODERES", 550, 110), fg_delay=0, fg_enter=False,
         cam="punch", flash=True, shake=True, glow=True, sfx=[("boom", 0.0, 0.5)]),
    dict(at="ele aceitou perder todos os poderes", bg=paper_bg("#1a1a24"), actors=[A("ichigo_c", "sad", 540, 2050, 2.6, no_gesture=True)],
         fg=label("BLEACH", 420, 170, TE) + stamp("SEM PODERES", VM, 540, 640, 110, -8), fg_delay=0.0, cam="in", tint="gray",
         sfx=[("impact", 0.0, 0.45), ("swoosh_down", 0.8, 0.4)]),
    dict(at="E isso nem é o final", bg=void_city(), fg=label("E NEM É", 420, 150, AM) + label("O FINAL", 560, 150)
         + label("versão animada do Studio Anime Flash", 1300, 40), fg_delay=0.2, cam="out",
         sfx=[("riser", 0.0, 0.4), ("impact", 0.6, 0.45)]),
    dict(at="Ichigo é um garoto", bg=street("day"), actors=[A("ichigo_c", "smile", 540, s=1.6, pose="hips")],
         fg=label("ICHIGO", 420, 180, TE), fg_delay=0.2, cam="in", sfx=[("pop", 0.2, 0.4)]),
    dict(at="que enxerga fantasmas", bg=night_street(), actors=[A("ichigo_c", "surprised", 540, 2050, 2.6, no_gesture=True),
         fantasma(200, 600, 1.0, 0.2), fantasma(880, 520, 0.8, 0.6)], fg=label("FANTASMAS", 400, 130, AZ), fg_delay=0.3,
         cam="punch", tint="blue", sfx=[("glitch", 0.2, 0.3), ("boing", 0.6, 0.3)]),
    dict(at="Uma noite, um monstro ataca a família dele", bg=night_street(), actors=[A("ichigo_c", "scared", 300, s=1.35, pose="scared")],
         fg=shinigami(760, 980, 1.1, "#ff4a4a") + stamp("MONSTRO", VM, 540, 540, 130, -8), fg_delay=0.5, cam="in", shake=True, flash=True,
         sfx=[("boom", 0.5, 0.5), ("heartbeat", 1.2, 0.4)]),
    dict(at="Rukia, uma ceifadora de almas", bg=shrine(), actors=[A("rukia_c", "determined", 540, s=1.6, pose="hips")],
         fg=label("RUKIA", 400, 180, LI) + label("CEIFADORA DE ALMAS", 530, 80), fg_delay=0.2, cam="in", fx="sparkle",
         sfx=[("sparkle", 0.2, 0.4)]),
    dict(at="empresta os poderes dela", bg=raio_puro(), actors=[A("rukia_c", "determined", 330, s=1.35, pose="reach"),
         A("ichigo_c", "surprised", 760, s=1.35, flip=True, pose="both_up")], fg=lightning(540, 600, 0.9), fg_delay=0.4,
         cam="punch", flash=True, glow=True, sfx=[("riser", 0.0, 0.4), ("boom", 0.4, 0.45)]),
    dict(at="pra ele lutar", bg=night_street(), actors=[A("ichigo_c", "determined", 540, s=1.6, pose="point"), espada(540, 820, -20, 1.5)],
         fg=label("ESPADA!", 420, 150, TE), fg_delay=0.3, cam="in", sfx=[("whoosh", 0.0, 0.4), ("impact", 0.3, 0.45)]),
    dict(at="Só que isso é crime no mundo dos espíritos", bg=shrine(), actors=[A("rukia_c", "scared", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("CRIME", VM, 540, 520, 190, -10), fg_delay=0.6, cam="punch", shake=True, tint="red",
         sfx=[("heartbeat", 0.0, 0.4), ("impact", 0.6, 0.5)]),
    dict(at="Rukia é presa", bg=cell(3), actors=[A("rukia_c", "sad", 540, s=1.5, pose="head_hold")],
         fg=label("PRESA", 400, 150, LI), fg_delay=0.2, cam="in", sfx=[("click", 0.0, 0.45), ("impact", 0.2, 0.4)]),
    dict(at="e condenada à morte", bg=paper_bg("#1a0a10"), actors=[A("rukia_c", "cry", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("CONDENADA", VM, 540, 520, 130, -8), fg_delay=0.3, cam="punch", tint="red", fx="rain",
         sfx=[("heartbeat", 0.0, 0.45), ("impact", 0.3, 0.5)]),
    dict(at="Ichigo invade a Soul Society", bg=stairs_city(), actors=[A("ichigo_c", "angry", 540, s=1.55, pose="run1")],
         fg=label("SOUL SOCIETY", 450, 100, AM), fg_delay=0.2, cam="up", shake=True, sfx=[("whoosh", 0.0, 0.45), ("impact", 0.2, 0.4)]),
    dict(at="sozinho", bg=stairs_city(), actors=[A("ichigo_c", "determined", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("SOZINHO", AM, 540, 520, 150, -8), fg_delay=0.1, cam="punch", sfx=[("impact", 0.1, 0.45)]),
    dict(at="pra salvar a amiga", bg=cell(3), actors=[A("rukia_c", "surprised", 540, s=1.5, pose="reach")],
         fg=heart(820, 560, 1.6, RS) + label("A AMIGA", 400, 140, LI), fg_delay=0.3, cam="in", fx="sparkle",
         sfx=[("ding", 0.3, 0.35)]),
    dict(at="Ele derrota capitão atrás de capitão", bg=shrine(), actors=[A("ichigo_c", "determined", 330, s=1.4, pose="fist_up"),
         espada(330, 760, -40, 1.2), A("kenji", "scared", 790, s=1.3, flip=True, pose="scared")],
         fg=stamp("1", AM, 760, 440, 150, -8) + stamp("2", AM, 880, 600, 150, 8) + stamp("3", AM, 640, 640, 150, -4), fg_delay=0.3,
         cam="punch", shake=True, sfx=[("impact", 0.3, 0.4), ("impact", 0.8, 0.4), ("impact", 1.3, 0.45)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem", bg=paper_bg("#1a0a10"), actors=[A("ichigo_c", "scared", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("O PIOR", VM, 540, 500, 160, -8) + label("AINDA VEM", 680, 110), fg_delay=0.3, cam="punch", tint="red",
         sfx=[("heartbeat", 0.0, 0.45), ("impact", 0.3, 0.5)]),
    dict(at="O capitão Aizen", bg=shrine(), actors=[A("aizen_c", "smile", 540, s=1.6, pose="wave")],
         fg=label("AIZEN", 400, 190, AZ), fg_delay=0.1, cam="in", sfx=[("pop", 0.1, 0.4)]),
    dict(at="o mais gentil de todos", bg=shrine(), actors=[A("aizen_c", "happy", 540, 2050, 2.6, no_gesture=True)],
         fg=heart(260, 560, 1.4) + heart(840, 640, 1.1) + label("O MAIS GENTIL", 400, 110, RS), fg_delay=0.2, cam="punch", fx="hearts",
         sfx=[("sparkle", 0.2, 0.4)]),
    dict(at="tinha fingido a própria morte", bg=paper_bg("#1e1a2a"), fg=tombstone(540, 1150, 3.2) + stamp("FALSA", VM, 540, 560, 170, -10),
         actors=[popstamp("MORTE", AM, 540, 780, 110, 6, 0.5), popstamp("?!", AZ, 860, 1250, 150, 10, 0.75)],
         fg_delay=0.6, cam="in", shake=True, sfx=[("glitch", 0.0, 0.35), ("impact", 0.6, 0.5), ("pop", 1.2, 0.4), ("boing", 1.7, 0.35)]),
    dict(at="Era ele o vilão desde o começo", bg=throne_room(True), actors=[A("aizen_c", "evil", 540, 2050, 2.6, pose="cross")],
         fg=stamp("O VILÃO", VM, 540, 500, 170, -8), fg_delay=0.4, cam="punch", glow=True, flash=True,
         sfx=[("boom", 0.4, 0.5)]),
    dict(at="Ele queria um objeto escondido dentro da Rukia", bg=paper_bg(ESC), actors=[A("rukia_c", "surprised", 540, s=1.6, pose="scared"),
         orbe(540, 980, 0.9, 0.8)], fg=label("O OBJETO", 400, 150, LI), fg_delay=0.3, cam="in", glow=True,
         sfx=[("riser", 0.0, 0.4), ("sparkle", 0.8, 0.4)]),
    dict(at="e trai a Soul Society inteira", bg=throne_room(True), actors=[A("aizen_c", "evil", 540, s=1.6, pose="both_up")],
         fg=stamp("TRAIDOR", VM, 540, 440, 170, -10), fg_delay=0.4, cam="out", shake=True, fx="embers",
         sfx=[("impact", 0.4, 0.5), ("boom", 0.9, 0.35)]),
    dict(at="Ichigo treina até o limite", bg=storm_sky(), actors=[A("ichigo_c", "angry", 540, s=1.6, pose="fist_up")],
         fg=hourglass(860, 560, 1.0, 0.3) + label("ATÉ O LIMITE", 400, 120, AM), fg_delay=0.3, cam="in", shake=True,
         sfx=[("tick", 0.0, 0.4), ("impact", 0.6, 0.4)]),
    dict(at="No combate final", bg=white_storm(), actors=[A("ichigo_c", "determined", 290, s=1.4, pose="fist_up"),
         A("aizen_c", "evil", 790, s=1.4, flip=True, pose="cross")], fg=label("COMBATE FINAL", 400, 110, VM), fg_delay=0.1,
         cam="out", fx="snow", sfx=[("riser", 0.0, 0.4), ("impact", 0.4, 0.4)]),
    dict(at="usa a técnica proibida", bg=paper_bg("#0a0818"), actors=[A("ichigo_c", "angry", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("PROIBIDA", VM, 540, 520, 150, -8), fg_delay=0.5, cam="punch", glow=True,
         sfx=[("glitch", 0.0, 0.35), ("impact", 0.5, 0.5)]),
    dict(at="e vira poder puro por alguns segundos", bg=raio_puro(), actors=[A("ichigo_c", "determined", 540, s=1.7, pose="both_up")],
         fg=lightning(220, 600, 1.0) + lightning(860, 560, 1.0) + label("PODER PURO", 400, 140, TE), fg_delay=0.2,
         cam="shake", flash=True, shake=True, glow=True, sfx=[("boom", 0.2, 0.5), ("riser", 0.9, 0.35)]),
    dict(at="Aizen cai", bg=white_storm(), actors=[A("aizen_c", "scared", 540, s=1.6, pose="scared")],
         fg=stamp("CAIU", VM, 540, 480, 180, -10), fg_delay=0.2, cam="down", shake=True, flash=True,
         sfx=[("swoosh_down", 0.0, 0.4), ("boom", 0.2, 0.5)]),
    dict(at="e Ichigo perde tudo", bg=paper_bg("#1a1a24"), actors=[A("ichigo_c", "cry", 540, 2050, 2.6, no_gesture=True)],
         fg=broken_heart(830, 600, 1.2) + label("PERDE TUDO", 420, 130, AM), fg_delay=0.3, cam="in", tint="gray", fx="rain",
         sfx=[("heartbeat", 0.0, 0.4), ("impact", 0.3, 0.4)]),
    dict(at="Mais de um ano depois", bg=street("day"), actors=[A("ichigo_c", "sad", 540, s=1.5, pose="walk")],
         fg=bignum("+1", 480, 260, AM) + label("ANO", 600, 110), fg_delay=0.2, cam="drift", sfx=[("tick", 0.0, 0.4), ("pop", 0.2, 0.35)]),
    dict(at="os poderes voltam", bg=raio_puro(), actors=[A("ichigo_c", "happy", 540, s=1.6, pose="fist_up"), espada(540, 760, -30, 1.5)],
         fg=stamp("VOLTARAM", VD, 540, 420, 150, -8), fg_delay=0.4, cam="punch", flash=True, fx="sparkle", glow=True,
         sfx=[("riser", 0.0, 0.4), ("boom", 0.4, 0.45)]),
    dict(at="E aí surge Yhwach", bg=throne_room(True), actors=[A("yhwach_c", "evil", 540, s=1.6, pose="both_up")],
         fg=label("YHWACH", 440, 150, VM), fg_delay=0.2, cam="in", flash=True, fx="embers", sfx=[("boom", 0.2, 0.5)]),
    dict(at="um rei de mil anos", bg=throne_room(True), actors=[A("yhwach_c", "creepy", 540, 2050, 2.6, no_gesture=True)],
         fg=bignum("1000", 520, 220, AM) + label("ANOS", 640, 100), fg_delay=0.2, cam="punch", glow=True,
         sfx=[("impact", 0.2, 0.45)]),
    dict(at="que quer fundir os três mundos num só", bg=three_earths(0.6, True), fg=label("3 MUNDOS", 360, 140, AM) + stamp("1 SÓ", VM, 540, 1350, 160, -8),
         actors=[popstamp("PERIGO", VM, 540, 560, 120, 6, 0.55), popstamp("!!", AM, 880, 900, 160, 8, 0.78)],
         fg_delay=0.6, cam="out", shake=True, sfx=[("riser", 0.0, 0.4), ("boom", 0.6, 0.5), ("impact", 1.3, 0.4), ("pop", 1.8, 0.35)]),
    dict(at="Pior: a mãe do Ichigo", bg=paper_bg("#1e1a2a"), actors=[A("ichigo_c", "surprised", 540, 2050, 2.6, no_gesture=True)],
         fg=label("A MÃE DELE", 420, 140, RS) + qm(860, 640, 200, AM), fg_delay=0.3, cam="punch", sfx=[("heartbeat", 0.0, 0.4), ("ding", 0.3, 0.35)]),
    dict(at="era do povo desse rei", bg=throne_room(True), actors=[A("yhwach_c", "evil", 540, s=1.6, pose="point")],
         fg=stamp("MESMO POVO", VM, 540, 500, 100, -8), fg_delay=0.4, cam="in", shake=True, tint="red",
         sfx=[("impact", 0.4, 0.5)]),
    # PERGUNTA (2 opções)
    dict(at="Quem é o maior vilão de Bleach", bg=paper_bg(ESC), actors=[A("aizen_c", "evil", 300, s=1.35, pose="cross"),
         A("yhwach_c", "evil", 780, s=1.35, flip=True, pose="hips")], fg=label("MAIOR VILÃO?", 400, 120, AM), fg_delay=0.2,
         cam="out", sfx=[("riser", 0.0, 0.35), ("pop", 0.2, 0.35)]),
    dict(at="Aizen ou Yhwach", bg=paper_bg(ESC), actors=[A("aizen_c", "smile", 300, s=1.35, pose="point"),
         A("yhwach_c", "creepy", 780, s=1.35, flip=True, pose="point")], fg=stamp("AIZEN", AZ, 300, 420, 110, -8) + stamp("YHWACH", VM, 720, 580, 100, 8),
         fg_delay=0.1, cam="punch", sfx=[("pop", 0.1, 0.35), ("pop", 0.6, 0.35)]),
    # LOOP
    dict(at="Porque no fim, pra salvar todo mundo", bg=raio_puro(), actors=[A("ichigo_c", "determined", 540, 2050, 2.6, pose="fist_up")],
         fg=label("PRA SALVAR", 450, 120, AM) + label("TODO MUNDO...", 560, 100), fg_delay=0.2, cam="in", glow=True,
         sfx=[("riser", 0.0, 0.4), ("impact", 1.0, 0.4)]),
]
