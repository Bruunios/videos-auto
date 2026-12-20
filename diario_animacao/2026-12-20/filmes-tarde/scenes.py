from scene_base import *

NOITE = "#10142a"
AM, VM, VD, AZ, DOU = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#e8c060"


def torre(lit=0.6, seed=12):
    """arranha-céu à noite (prédio alto no meio)"""
    out = sky("#0b0e24", "#2a2850") + buildings(1650, True, 0.5, seed)
    out += f'<rect x="300" y="260" width="480" height="1500" fill="#2a2e44" stroke="{OL}" stroke-width="9"/>'
    import random
    r = random.Random(seed)
    for row in range(16):
        for col in range(5):
            on = r.random() < lit
            out += (f'<rect x="{330+col*92}" y="{300+row*88}" width="64" height="56" fill="{"#f2d07a" if on else "#1a1e30"}" '
                    f'stroke="{OL}" stroke-width="3"/>')
    return out


def relogio(cx, cy, s=1.0, t_in=0.1, ouro=True):
    svg = (f'<g transform="scale({s})"><rect x="-60" y="-230" width="120" height="460" rx="26" fill="{DOU if ouro else "#8a8a96"}" stroke="{OL}" stroke-width="8"/>'
           f'<circle cx="0" cy="0" r="130" fill="#f2ead8" stroke="{OL}" stroke-width="12"/>'
           f'<circle cx="0" cy="0" r="112" fill="none" stroke="{DOU}" stroke-width="10"/>'
           f'<path d="M0,0 V-80 M0,0 L56,30" stroke="{OL}" stroke-width="11" stroke-linecap="round"/><circle cx="0" cy="0" r="11" fill="{OL}"/></g>')
    return propP(svg, cx, cy, 300 * s, 500 * s, "float", t_in=t_in)


def fita(cx, cy, s=1.0, t_in=0.1):
    svg = (f'<g transform="scale({s})"><circle cx="0" cy="0" r="110" fill="#c8c0b0" stroke="{OL}" stroke-width="9"/>'
           f'<circle cx="0" cy="0" r="50" fill="#2a2a30" stroke="{OL}" stroke-width="7"/>'
           f'<path d="M100,40 L330,120 L320,170 L90,90 Z" fill="#d8d0c0" stroke="{OL}" stroke-width="6"/></g>')
    return propP(svg, cx, cy, 700 * s, 300 * s, "float", t_in=t_in)


def cacos():
    out = ""
    import random
    r = random.Random(5)
    for _ in range(26):
        x, y = r.uniform(80, 1000), r.uniform(1380, 1820)
        out += f'<path d="M{x},{y} l{r.uniform(20,60):.0f},{r.uniform(-40,-10):.0f} l{r.uniform(5,30):.0f},{r.uniform(20,50):.0f} Z" fill="#bfe6f2" stroke="{OL}" stroke-width="3" opacity="0.9"/>'
    return out


def tv_ao_vivo():
    return (tv_news(person=True) + f'<rect x="200" y="620" width="230" height="70" rx="10" fill="{VM}"/>'
            f'<text x="315" y="670" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="44" fill="#fff">AO VIVO</text>')


SCENES = [
    # GANCHO
    dict(at="No final, o vilão despenca do prédio", bg=torre(0.6), actors=[A("hans_c", "scared", 540, 1200, 1.3, pose="scared")],
         fg=label("O VILÃO CAI", 430, 120, VM) + label("DO PRÉDIO", 550, 100), fg_delay=0, fg_enter=False,
         cam="down", flash=True, shake=True, sfx=[("boom", 0.0, 0.5), ("swoosh_down", 0.3, 0.4)]),
    dict(at="por causa de um relógio", bg=paper_bg(NOITE), actors=[relogio(540, 980, 1.5, 0.05)],
         fg=label("DURO DE MATAR", 330, 120, AM) + label("por causa de um relógio", 1270, 60), fg_delay=0.0, cam="punch", glow=True,
         sfx=[("tick", 0.0, 0.4), ("tick", 0.4, 0.4), ("impact", 0.8, 0.4)]),
    dict(at="E tudo começa numa festa de Natal", bg=living_xmas(), actors=[A("holly_c", "happy", 360, s=1.4, pose="wave"),
         A("rafa", "happy", 760, s=1.3, flip=True, pose="both_up")], fg=label("FESTA DE NATAL", 430, 100, VM), fg_delay=0.3,
         cam="in", fx="sparkle", sfx=[("sparkle", 0.0, 0.4), ("pop", 0.3, 0.35)]),
    dict(at="John McClane", bg=paper_bg("#1e2232"), actors=[A("mcclane_c", "smile", 540, 2050, 2.6, pose="hips")],
         fg=label("JOHN McCLANE", 400, 130, AM), fg_delay=0.1, cam="punch", sfx=[("impact", 0.1, 0.45)]),
    dict(at="policial de Nova York", bg=night_street(), actors=[A("mcclane_c", "determined", 540, s=1.6, pose="point")],
         fg=stamp("POLICIAL", AZ, 540, 420, 140, -8) + label("NOVA YORK", 600, 100), fg_delay=0.3, cam="in",
         sfx=[("impact", 0.3, 0.4)]),
    dict(at="voa pra Los Angeles", bg=sky("#f2a65a", "#ffd9a0"), fg=plane(540, 800, 2.0) + label("LOS ANGELES", 1300, 130, NOITE),
         fg_delay=0.1, cam="drift", sfx=[("whoosh", 0.0, 0.5)]),
    dict(at="pra fazer as pazes com a esposa", bg=interior(True), actors=[A("mcclane_c", "sad", 330, s=1.4, pose="open"),
         A("holly_c", "neutral", 760, s=1.4, flip=True, pose="cross")], fg=broken_heart(540, 560, 1.2), fg_delay=0.3, cam="in",
         sfx=[("pop", 0.3, 0.35)]),
    dict(at="Holly", bg=interior(True), actors=[A("holly_c", "smile", 540, 2050, 2.6, no_gesture=True)],
         fg=label("HOLLY", 420, 170, AZ), fg_delay=0.0, cam="punch", sfx=[("ding", 0.0, 0.35)]),
    dict(at="Ela trabalha num arranha-céu", bg=torre(0.7, 4), fg=label("ARRANHA-CÉU", 400, 110, AM), fg_delay=0.3, cam="up",
         sfx=[("riser", 0.0, 0.4), ("pop", 0.3, 0.35)]),
    dict(at="em plena festa da empresa", bg=meeting_room(), actors=[A("bia", "happy", 260, s=1.25, pose="both_up"),
         A("holly_c", "smile", 540, s=1.25, pose="wave"), A("jorge", "happy", 820, s=1.25, flip=True, pose="fist_up")],
         fg=gift(200, 600, 1.0) + gift(880, 640, 0.9, "#b8323a"), fg_delay=0.3, cam="out", fx="sparkle",
         sfx=[("pop", 0.3, 0.35), ("sparkle", 0.6, 0.35)]),
    dict(at="John tira os sapatos", bg=interior(True), actors=[A("mcclane_c", "happy", 540, s=1.6, pose="shrug")],
         fg=label("SEM SAPATOS", 420, 130, AM), fg_delay=0.3, cam="in", sfx=[("boing", 0.3, 0.35)]),
    dict(at="pra relaxar os pés", bg=interior(True), actors=[A("mcclane_c", "closed", 540, 2050, 2.6, no_gesture=True)],
         fg=say(540, 420, "que alívio...", 520, 140, 56), fg_delay=0.3, cam="punch", sfx=[("pop", 0.3, 0.35)]),
    dict(at="Erro enorme", bg=paper_bg("#1a0a10"), fg=stamp("ERRO", VM, 540, 820, 240, -10) + stamp("ENORME", VM, 540, 1080, 150, 6),
         fg_delay=0.0, cam="punch", shake=True, flash=True, sfx=[("impact", 0.0, 0.5), ("impact", 0.4, 0.45)]),
    dict(at="Um grupo armado invade o prédio", bg=meeting_room(), actors=[A("vilao", "evil", 300, s=1.35, pose="point"),
         A("hans_c", "evil", 560, s=1.35, pose="cross"), A("marcao", "angry", 820, s=1.35, flip=True, pose="point")],
         fg=stamp("INVASÃO", VM, 540, 420, 140, -8), fg_delay=0.6, cam="in", tint="red", shake=True,
         sfx=[("boom", 0.0, 0.45), ("impact", 0.6, 0.45)]),
    dict(at="e faz todo mundo de refém", bg=meeting_room(), actors=[A("bia", "scared", 260, s=1.25, pose="scared"),
         A("holly_c", "scared", 540, s=1.25, pose="both_up"), A("jorge", "scared", 820, s=1.25, flip=True, pose="both_up")],
         fg=stamp("REFÉNS", VM, 540, 420, 150, 6), fg_delay=0.5, cam="out", shake=True, sfx=[("heartbeat", 0.0, 0.4), ("impact", 0.5, 0.45)]),
    dict(at="O chefe é Hans Gruber", bg=paper_bg("#1a1a24"), actors=[A("hans_c", "smile", 540, 2050, 2.6, pose="hips")],
         fg=label("HANS GRUBER", 400, 140, VM), fg_delay=0.3, cam="punch", sfx=[("impact", 0.3, 0.45)]),
    dict(at="calmo e perigoso", bg=paper_bg("#1a1a24"), actors=[A("hans_c", "evil", 540, s=1.6, pose="cross")],
         fg=label("CALMO", 380, 130, AZ) + stamp("PERIGOSO", VM, 540, 560, 130, -8), fg_delay=0.5, cam="in", glow=True,
         sfx=[("pop", 0.0, 0.35), ("impact", 0.5, 0.45)]),
    dict(at="Eles dizem que são terroristas", bg=tv_ao_vivo(), actors=[A("hans_c", "smile", 760, s=1.1, flip=True, pose="open")],
         fg=say(380, 420, "somos terroristas", 560, 140, 50), fg_delay=0.4, cam="in", sfx=[("click", 0.0, 0.3), ("pop", 0.4, 0.35)]),
    dict(at="mas é mentira", bg=paper_bg("#1a1a24"), actors=[A("hans_c", "evil", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("MENTIRA", VM, 540, 520, 170, -10), fg_delay=0.2, cam="punch", shake=True, sfx=[("impact", 0.2, 0.5)]),
    dict(at="Na verdade, são ladrões", bg=vault(False), actors=[A("hans_c", "happy", 360, s=1.4, pose="point"),
         A("vilao", "evil", 760, s=1.3, flip=True, pose="hips")], fg=stamp("LADRÕES", AM, 540, 420, 150, -6), fg_delay=0.5,
         cam="in", sfx=[("whoosh", 0.0, 0.35), ("impact", 0.5, 0.45)]),
    dict(at="atrás de seiscentos e quarenta milhões de dólares", bg=money_room(), fg=bignum("640", 760, 300, VD) + label("MILHÕES DE DÓLARES", 900, 80),
         fg_delay=0.3, cam="punch", fx="sparkle", sfx=[("ding", 0.3, 0.4), ("sparkle", 0.6, 0.35)]),
    dict(at="em títulos, no cofre", bg=vault(True), fg=label("NO COFRE", 360, 140, AM), fg_delay=0.2, cam="out",
         sfx=[("click", 0.0, 0.4), ("impact", 0.6, 0.4)]),
    dict(at="E John", bg=paper_bg("#1e2232"), actors=[A("mcclane_c", "surprised", 540, 2050, 2.6, pose="think")],
         fg=qm(860, 520, 240, AM), fg_delay=0.1, cam="punch", sfx=[("boing", 0.1, 0.35)]),
    dict(at="Descalço, sozinho", bg=dark_room(), actors=[A("mcclane_c", "scared", 540, s=1.6, pose="scared")],
         fg=label("DESCALÇO", 380, 130, AM) + label("E SOZINHO", 520, 110), fg_delay=0.2, cam="in", tint="blue",
         sfx=[("heartbeat", 0.0, 0.4), ("pop", 0.6, 0.3)]),
    dict(at="escondido nos andares vazios", bg=elevator(), actors=[A("mcclane_c", "determined", 540, s=1.5, pose="walk")],
         fg=label("ANDARES VAZIOS", 330, 100, AZ), fg_delay=0.3, cam="drift", sfx=[("whoosh", 0.0, 0.35), ("tick", 0.6, 0.3)]),
    dict(at="A única ajuda é um policial lá fora", bg=police_lights(), actors=[A("policial2", "smile", 540, s=1.6, pose="wave")],
         fg=label("A ÚNICA AJUDA", 330, 110, AM), fg_delay=0.3, cam="in", sfx=[("pop", 0.3, 0.35), ("ding", 1.0, 0.3)]),
    dict(at="pelo rádio", bg=paper_bg("#1e2232"), fg=radio(540, 900, 1.6) + sound_waves(820, 700) + say(540, 420, "tá aí, John?", 460, 140, 56),
         fg_delay=0.1, cam="punch", sfx=[("glitch", 0.0, 0.3), ("click", 0.4, 0.35)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem", bg=paper_bg("#1a0a10"), actors=[A("mcclane_c", "scared", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("O PIOR", VM, 540, 500, 160, -8) + label("AINDA VEM", 680, 110), fg_delay=0.3, cam="punch", tint="red",
         sfx=[("heartbeat", 0.0, 0.45), ("impact", 0.3, 0.5)]),
    dict(at="Hans manda estourar os vidros", bg=glass_crack(), actors=[A("hans_c", "evil", 540, s=1.6, pose="point")],
         fg=stamp("CRASH!", AZ, 540, 420, 160, -10), fg_delay=0.5, cam="shake", flash=True, shake=True,
         sfx=[("glitch", 0.0, 0.35), ("boom", 0.5, 0.5)]),
    dict(at="e John atravessa os cacos assim mesmo", bg=interior(True) + cacos(), actors=[A("mcclane_c", "angry", 540, s=1.6, pose="walk")],
         fg=stamp("AI!", VM, 800, 520, 150, 12) + stamp("AI!", VM, 280, 700, 110, -12), fg_delay=0.5, cam="in", shake=True,
         sfx=[("impact", 0.5, 0.4), ("impact", 1.1, 0.4)]),
    dict(at="Depois, a TV mostra os filhos dele", bg=tv_ao_vivo(), actors=[A("hans_c", "surprised", 820, s=1.1, flip=True, pose="think")],
         fg=label("NA TV", 470, 130, AM), fg_delay=0.2, cam="in", sfx=[("click", 0.0, 0.35), ("pop", 0.2, 0.35)]),
    dict(at="e Hans descobre quem é Holly", bg=paper_bg("#1a1a24"), actors=[A("hans_c", "evil", 540, 2050, 2.6, no_gesture=True)],
         fg=label("A ESPOSA", 400, 140, VM) + qm(860, 620, 200, AM), fg_delay=0.5, cam="punch", glow=True,
         sfx=[("riser", 0.0, 0.4), ("impact", 0.5, 0.45)]),
    dict(at="Ela vira o escudo do vilão", bg=meeting_room(), actors=[A("holly_c", "scared", 420, s=1.45, pose="scared"),
         A("hans_c", "evil", 720, s=1.45, flip=True, pose="reach")], fg=stamp("ESCUDO", VM, 540, 420, 150, -8), fg_delay=0.5,
         cam="in", tint="red", sfx=[("heartbeat", 0.0, 0.4), ("impact", 0.5, 0.45)]),
    dict(at="No último encontro", bg=meeting_room(), actors=[A("mcclane_c", "determined", 280, s=1.4, pose="hips"),
         A("hans_c", "evil", 800, s=1.4, flip=True, pose="cross")], fg=label("O ÚLTIMO ENCONTRO", 430, 80, AM), fg_delay=0.2,
         cam="out", sfx=[("riser", 0.0, 0.4), ("pop", 0.2, 0.35)]),
    dict(at="John esconde uma arma nas costas", bg=paper_bg("#1e2232"), actors=[A("mcclane_c", "smile", 540, 2050, 2.6, pose="shrug")],
         fg=stamp("TRUQUE", AM, 540, 480, 150, -8) + label("NAS COSTAS", 660, 100), fg_delay=0.6, cam="punch",
         sfx=[("whoosh", 0.0, 0.35), ("impact", 0.6, 0.4)]),
    dict(at="presa com fita", bg=paper_bg("#1e2232"), actors=[fita(540, 900, 1.3, 0.05)], fg=label("FITA", 420, 160, AM),
         fg_delay=0.2, cam="in", sfx=[("paper", 0.0, 0.45), ("pop", 0.2, 0.35)]),
    dict(at="Hans cai pela janela", bg=torre(0.6), actors=[A("hans_c", "scared", 540, 1200, 1.3, pose="scared")],
         fg=stamp("CAI!", VM, 540, 1250, 170, -8), fg_delay=0.4, cam="down", flash=True, shake=True,
         sfx=[("swoosh_down", 0.0, 0.5), ("impact", 0.4, 0.45)]),
    dict(at="agarrado no relógio da Holly", bg=paper_bg(NOITE), actors=[relogio(540, 960, 1.6, 0.05)],
         fg=label("O RELÓGIO", 360, 140, AM), fg_delay=0.2, cam="punch", shake=True, sfx=[("tick", 0.0, 0.4), ("heartbeat", 0.3, 0.4)]),
    dict(at="e John abre a pulseira", bg=paper_bg(NOITE), actors=[relogio(540, 960, 1.6, 0.05, False)],
         fg=stamp("CLICK", VD, 540, 520, 170, -8), fg_delay=0.5, cam="punch", flash=True,
         sfx=[("click", 0.5, 0.5), ("swoosh_down", 0.8, 0.4)]),
    # PERGUNTA (2 opções)
    dict(at="Duro de Matar é filme de Natal", bg=xmas_tree_hill(), actors=[A("mcclane_c", "happy", 540, s=1.6, pose="both_up")],
         fg=label("FILME DE NATAL?", 330, 110, VM), fg_delay=0.2, cam="in", fx="snow", sfx=[("sparkle", 0.2, 0.4)]),
    dict(at="sim ou não", bg=paper_bg("#1a1a24"), actors=[A("holly_c", "smile", 540, 2050, 2.6, pose="shrug")],
         fg=stamp("SIM", VD, 300, 520, 160, -8) + stamp("NÃO", VM, 780, 520, 160, 8), fg_delay=0.1, cam="punch",
         sfx=[("pop", 0.1, 0.35), ("pop", 0.5, 0.35)]),
    # LOOP
    dict(at="Porque, no final", bg=torre(0.6, 7), actors=[A("hans_c", "scared", 540, 1250, 1.2, pose="scared")],
         fg=label("NO FINAL...", 430, 120, AM), fg_delay=0.1, cam="down", sfx=[("riser", 0.0, 0.4), ("swoosh_down", 0.6, 0.4)]),
]
