from scene_base import *
from bg27 import *
from bg21 import _earth

AM, VM, VD, AZ, RS, LJ = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a"
NOITE = "#141826"


def marte(cx, cy, r=200, t_in=0.1):
    return propP(mars_planet(0, 0, r), cx, cy, r * 2 + 40, r * 2 + 40, "float", t_in=t_in)


def foguete(cx, cy, s=1.0, t_in=0.0, anim="float"):
    return propP(rocket(0, 400 * s, s), cx, cy, 380 * s, 840 * s, anim, t_in=t_in)


def rad(cx, cy, s=1.0, t_in=0.1):
    return propP(radiation(0, 0, s), cx, cy, 300 * s, 300 * s, "float", t_in=t_in)


SCENES = [
    # GANCHO
    dict(at="Em Marte", bg=mars_surface(), actors=[A("nina_astro", "surprised", 540, s=1.6, pose="both_up", feet=1350)],
         fg=label("EM MARTE VOCÊ", 330, 96) + label("PESA MENOS", 450, 120, AM) + label("DA METADE", 570, 120, AM),
         fg_delay=0, fg_enter=False, cam="punch", flash=True, shake=True, fx="dust", sfx=[("boom", 0.0, 0.5)]),
    dict(at="você ia pesar", bg=mars_surface(), actors=[A("nina_astro", "happy", 540, 2050, 2.6, no_gesture=True)],
         fg=label("BALANÇA:", 380, 120, AZ) + qm(860, 760, 220, AM), fg_delay=0.0, cam="punch", flash=True, sfx=[("pop", 0.0, 0.4), ("tick", 0.4, 0.3)]),
    dict(at="menos da metade", bg=paper_bg("#2a1410"), fg=bignum("38%", 900, 360, AM) + label("DO SEU PESO", 1150, 100),
         fg_delay=0.0, cam="in", sfx=[("impact", 0.0, 0.45), ("tick", 0.6, 0.3)]),
    dict(at="do que pesa aqui", bg=city("day"), actors=[A("nina", "neutral", 540, s=1.6, pose="stand")],
         fg=label("AQUI: 100%", 380, 120, AZ), fg_delay=0.1, cam="out", sfx=[("pop", 0.1, 0.4)]),
    dict(at="Parece ótimo", bg=mars_surface(), actors=[A("nina_astro", "happy", 540, s=1.6, pose="both_up", feet=1250)],
         fg=label("BOING!", 380, 150, AM), fg_delay=0.0, cam="up", fx="sparkle", sfx=[("boing", 0.0, 0.45), ("boing", 0.6, 0.4)]),
    dict(at="mas é o começo do problema", bg=mars_surface(False, "#6a3a2a", "#a8643a"), actors=[A("nina_astro", "scared", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("PROBLEMA", VM, 540, 520, 130, -10), fg_delay=0.1, cam="punch", shake=True, sfx=[("impact", 0.1, 0.5), ("heartbeat", 0.7, 0.4)]),
    dict(at="Essa semana, a SpaceX adiou", bg=nasa_base(), actors=[foguete(540, 1000, 1.2, 0.0)],
         fg=stamp("ADIADO", VM, 540, 460, 150, -10) + label("ESSA SEMANA", 300, 90, AM), fg_delay=0.2, cam="in",
         sfx=[("impact", 0.2, 0.5), ("glitch", 0.8, 0.3)]),
    dict(at="mais um voo de teste da Starship", bg=nasa_base(), actors=[foguete(540, 960, 1.4, 0.0)],
         fg=label("STARSHIP", 330, 150, AZ) + label("VOO DE TESTE", 460, 90),
         fg_delay=0.0, cam="up", fx="embers", sfx=[("riser", 0.0, 0.6)]),
    dict(at="o foguete que o Elon Musk quer mandar pra Marte", bg=space(140, 2), actors=[foguete(300, 1000, 0.9, 0.0), marte(800, 600, 180, 0.3)],
         fg=label("DESTINO: MARTE", 1350, 100, LJ), fg_delay=0.2, cam="drift", sfx=[("whoosh", 0.0, 0.5), ("ding", 0.8, 0.35)]),
    dict(at="Então vamos imaginar", bg=paper_bg("#1a1630"), actors=[A("nina", "smile", 540, 2050, 2.6, no_gesture=True)],
         fg=label("HIPÓTESE", 380, 150, AM) + label("VAMOS IMAGINAR", 520, 80), fg_delay=0.1, cam="in", fx="sparkle",
         sfx=[("sparkle", 0.1, 0.4)]),
    dict(at="você embarca", bg=nasa_base(), actors=[A("nina_astro", "happy", 300, s=1.4, pose="wave"), foguete(800, 900, 1.0, 0.2)],
         fg=label("EMBARQUE", 360, 140, AZ), fg_delay=0.1, cam="out", sfx=[("pop", 0.1, 0.4), ("riser", 0.5, 0.5)]),
    dict(at="A viagem dura uns sete meses", bg=space(140, 5), actors=[foguete(540, 1000, 0.9, 0.0, "float")],
         fg=bignum("7", 520, 300, AM) + label("MESES DE VIAGEM", 700, 90), fg_delay=0.0, cam="drift",
         sfx=[("whoosh", 0.0, 0.5), ("tick", 0.6, 0.3), ("tick", 1.0, 0.3)]),
    dict(at="numa cabine apertada", bg=capsule_cabin(), actors=[A("nina_astro", "sad", 540, s=1.5, pose="cross")],
         fg=label("APERTADO", 330, 140, LJ), fg_delay=0.1, cam="punch", sfx=[("impact", 0.1, 0.4), ("tick", 0.8, 0.3)]),
    dict(at="E a radiação do espaço", bg=space(140, 6), actors=[rad(540, 860, 1.6, 0.0)],
         fg=label("RADIAÇÃO", 380, 160, AM), fg_delay=0.0, cam="punch", flash=True, tint="#2a2a0a", sfx=[("glitch", 0.0, 0.5), ("heartbeat", 0.6, 0.4)]),
    dict(at="já começa a castigar o seu corpo", bg=capsule_cabin(), actors=[A("nina_astro", "sad", 540, 2050, 2.6, no_gesture=True), rad(870, 560, 0.7, 0.3)],
         fg=stamp("PERIGO", VM, 420, 560, 110, -10), fg_delay=0.2, cam="in", shake=True, sfx=[("impact", 0.2, 0.45), ("glitch", 0.8, 0.3)]),
    dict(at="Você pousa", bg=mars_surface(True), actors=[foguete(540, 900, 1.1, 0.0)],
         fg=stamp("POUSO!", AM, 540, 420, 150, -8), fg_delay=0.1, cam="down", shake=True, fx="dust", sfx=[("boom", 0.1, 0.55)]),
    dict(at="O céu é cor de caramelo", bg=mars_surface(), actors=[A("nina_astro", "surprised", 540, s=1.6, pose="point_up")],
         fg=label("CÉU CARAMELO", 330, 100, LJ), fg_delay=0.1, cam="up", fx="dust", sfx=[("sparkle", 0.1, 0.4), ("whoosh", 0.8, 0.3)]),
    dict(at="e a temperatura média é de sessenta graus negativos", bg=mars_surface(False, "#4a5a7a", "#a8b8d0"),
         actors=[A("nina_astro", "scared", 540, s=1.6, pose="cross")],
         fg=bignum("-60°C", 600, 230, AZ) + label("MÉDIA", 720, 80), fg_delay=0.0, cam="punch", fx="snow", tint="#0a1a3a",
         sfx=[("impact", 0.0, 0.45), ("swoosh_down", 0.7, 0.35)]),
    dict(at="O ar é quase todo gás carbônico", bg=mars_surface(), fg=label("AR DE MARTE", 330, 110, AM) + bignum("95%", 860, 300, LJ)
         + label("GÁS CARBÔNICO", 1060, 90), fg_delay=0.0, cam="in", sfx=[("impact", 0.0, 0.4), ("pop", 0.7, 0.35)]),
    dict(at="e tão fino que", bg=mars_surface(), actors=[A("nina_astro", "neutral", 540, 2050, 2.6, no_gesture=True)],
         fg=label("FININHO", 380, 150, AZ), fg_delay=0.1, cam="drift", fx="dust", sfx=[("whoosh", 0.1, 0.4)]),
    dict(at="sem traje espacial", bg=mars_surface(), actors=[A("nina", "scared", 540, s=1.6, pose="scared")],
         fg=stamp("SEM TRAJE", VM, 540, 480, 120, -10), fg_delay=0.1, cam="punch", flash=True, sfx=[("impact", 0.1, 0.5)]),
    dict(at="você desmaiava em segundos", bg=mars_surface(False, "#3a1a14", "#6a2a1a"), actors=[L("nina", "closed", 540, 1380, 1.4)],
         fg=label("EM SEGUNDOS", 380, 104, VM) + label("Zzz", 1000, 160, AZ), fg_delay=0.2, cam="down", shake=True, tint="#2a0a0a",
         sfx=[("swoosh_down", 0.0, 0.45), ("boom", 0.5, 0.45)]),
    dict(at="Com pouca gravidade", bg=dome_town(True, "#c88a5a", "#f0c08a"), actors=[A("nina_astro", "happy", 540, s=1.5, pose="run1", feet=1250)],
         fg=label("POUCA GRAVIDADE", 330, 84, AM), fg_delay=0.1, cam="up", sfx=[("boing", 0.1, 0.4), ("whoosh", 0.7, 0.3)]),
    dict(at="seus músculos e ossos vão afinando", bg=gym(), actors=[A("nina_astro", "sad", 380, s=1.5, pose="shrug"),
         propP(dumbbell(0, 0, 1.0), 820, 1250, 360, 200, "float", t_in=0.3)],
         fg=label("MÚSCULOS ↓", 560, 100, VM) + label("OSSOS ↓", 680, 100, VM), fg_delay=0.1, cam="in",
         sfx=[("swoosh_down", 0.1, 0.4), ("swoosh_down", 0.6, 0.4)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem", bg=paper_bg("#2a0e14"), actors=[A("nina_astro", "scared", 540, 2050, 2.6, no_gesture=True)],
         fg=label("O PIOR", 380, 170, VM) + label("AINDA VEM", 540, 120), fg_delay=0.0, cam="punch", shake=True, flash=True,
         sfx=[("boom", 0.0, 0.5), ("heartbeat", 0.6, 0.4)]),
    dict(at="Mandar um oi pra sua mãe", bg=dome_town(True, "#c88a5a", "#f0c08a"), actors=[A("nina_astro", "smile", 330, s=1.4, pose="wave"),
         propP(phone(0, 0, 1.0, "OI, MÃE!", "#1a1e2e", AM), 800, 900, 300, 500, "float", t_in=0.2)],
         fg=say(330, 560, "oi, mãe!", 400, 150, 64), fg_delay=0.1, cam="in", sfx=[("pop", 0.1, 0.4), ("ding", 0.6, 0.35)]),
    dict(at="leva até", bg=paper_bg("#141826"), actors=[propP(clock(0, 0, 220, 3, 0), 540, 860, 480, 480, "float", t_in=0.0)],
         fg=label("LEVA ATÉ...", 380, 130, AZ), fg_delay=0.0, cam="punch", sfx=[("tick", 0.0, 0.3), ("tick", 0.3, 0.3)]),
    dict(at="vinte e dois minutos pra chegar", bg=signal_card("22", "MINUTOS"), fg=label("ATÉ", 760, 100, AZ),
         fg_delay=0.0, cam="drift", sfx=[("whoosh", 0.0, 0.5), ("tick", 0.6, 0.3), ("tick", 1.0, 0.3)]),
    dict(at="Ligação ao vivo", bg=kitchen(), actors=[A("dona_cida", "happy", 540, s=1.6, pose="wave"),
         propP(phone(0, 0, 1.0, "CHAMANDO...", "#1a1e2e", VD), 860, 900, 300, 500, "float", t_in=0.1)],
         fg=label("AO VIVO?", 360, 150, AM), fg_delay=0.0, cam="in", sfx=[("ding", 0.0, 0.4), ("ding", 0.5, 0.4)]),
    dict(at="Impossível", bg=kitchen(), actors=[A("dona_cida", "sad", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("IMPOSSÍVEL", VM, 540, 520, 120, -10), fg_delay=0.0, cam="punch", shake=True, sfx=[("impact", 0.0, 0.5)]),
    dict(at="E voltar só dá mais ou menos a cada dois anos", bg=space(140, 8), actors=[marte(800, 560, 150, 0.0), propP(_earth(0, 0, 150), 260, 1150, 340, 340, "float", t_in=0.2)],
         fg=bignum("2", 900, 260, AM) + label("ANOS", 1020, 90), fg_delay=0.1, cam="in",
         sfx=[("tick", 0.1, 0.3), ("tick", 0.5, 0.3), ("impact", 1.0, 0.4)]),
    dict(at="quando os planetas ficam na posição certa de novo", bg=space(140, 9), actors=[marte(820, 760, 130, 0.0), propP(_earth(0, 0, 130), 260, 760, 300, 300, "float", t_in=0.0)],
         fg=label("JANELA DE", 400, 110, AZ) + label("LANÇAMENTO", 520, 110, AZ) + '<path d="M400,760 H680" stroke="#f2c94c" stroke-width="14" stroke-dasharray="30 20"/>',
         fg_delay=0.1, cam="drift", fx="sparkle", sfx=[("sparkle", 0.1, 0.4), ("ding", 0.9, 0.35)]),
    dict(at="Pelo menos o dia lá tem quase o mesmo tamanho", bg=mars_surface(True), actors=[A("nina_astro", "smile", 540, s=1.6, pose="shrug")],
         fg=label("PELO MENOS...", 360, 120, VD), fg_delay=0.1, cam="out", sfx=[("pop", 0.1, 0.4), ("sparkle", 0.8, 0.3)]),
    dict(at="vinte e quatro horas e quarenta minutos", bg=paper_bg("#2a1410"), actors=[propP(clock(0, 0, 220, 12, 40), 540, 760, 480, 480, "float", t_in=0.0)],
         fg=label("24h40", 1200, 220, AM) + label("1 DIA EM MARTE", 1350, 70), fg_delay=0.1, cam="in",
         sfx=[("tick", 0.1, 0.3), ("tick", 0.5, 0.3), ("ding", 0.9, 0.35)]),
    dict(at="Você ia pra Marte na primeira viagem", bg=nasa_base(), actors=[A("nina_astro", "happy", 300, s=1.4, pose="point"), foguete(800, 900, 1.0, 0.1)],
         fg=label("1ª VIAGEM", 360, 140, AM) + label("OU...", 520, 110), fg_delay=0.0, cam="in", sfx=[("pop", 0.0, 0.4), ("tick", 0.7, 0.3)]),
    dict(at="ou esperava a segunda", bg=city("day"), actors=[A("nina", "smile", 540, s=1.6, pose="think")],
         fg=label("ESPERAR A 2ª?", 360, 120, AZ) + qm(880, 800, 240, AM), fg_delay=0.0, cam="punch", sfx=[("impact", 0.0, 0.4), ("ding", 0.6, 0.3)]),
    # LOOP
    dict(at="E tem um detalhe que ninguém te conta", bg=mars_surface(), actors=[A("nina_astro", "neutral", 540, 2050, 2.6, no_gesture=True)],
         fg=qm(860, 560, 240, AM) + label("ImaginaSó", 1700, 44), fg_delay=0.1, cam="in", fx="dust", sfx=[("riser", 0.0, 0.6)]),
]
