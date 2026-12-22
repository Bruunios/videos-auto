from scene_base import *
from bg25 import *

AM, VM, VD, AZ, RS, LJ = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a"


def termo(cx, cy, s=1.0, k=0.8, t_in=0.1):
    return propP(thermometer(0, 200, s, k), cx, cy, 200 * s, 520 * s, "float", t_in=t_in)


def gota(cx, cy, s=1.0, t_in=0.1):
    return propP(sweat(0, 0, s), cx, cy, 120 * s, 170 * s, "float", t_in=t_in)


def bulbo(cx, cy, s=1.0, k=0.8, t_in=0.1):
    return propP(wetbulb(0, 200, s, k), cx, cy, 460 * s, 600 * s, "float", t_in=t_in)


SCENES = [
    # GANCHO
    dict(at="Com cinquenta graus e ar úmido", bg=heat_city(), actors=[A("bia", "scared", 540, s=1.6, pose="head_hold"), termo(880, 900, 1.0, 1.0, 0.0)],
         fg=bignum("50°", 660, 360, VM) + label("E SE FIZESSE...", 400, 90, AM), fg_delay=0, fg_enter=False, cam="punch", flash=True, shake=True,
         fx="embers", sfx=[("boom", 0.0, 0.5), ("riser", 0.9, 0.4)]),
    dict(at="o seu corpo começa a cozinhar por dentro", bg=paper_bg("#3a1408"), actors=[A("bia", "surprised", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("COZINHANDO", VM, 540, 460, 120, -8) + flames(180, 1500, 0.5) + flames(900, 1500, 0.5), fg_delay=0.1, cam="in", tint="#5a1a0a",
         sfx=[("impact", 0.1, 0.45), ("heartbeat", 0.8, 0.4)]),
    dict(at="E o pior", bg=paper_bg("#2a0e14"), fg=label("E O PIOR:", 860, 170, VM), fg_delay=0.0, cam="punch", sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="o suor para", bg=paper_bg("#2a1a20"), actors=[gota(540, 900, 2.6, 0.0)], fg=label("O SUOR...", 400, 140, AZ),
         fg_delay=0.0, cam="in", sfx=[("pop", 0.0, 0.4)]),
    dict(at="de funcionar", bg=paper_bg("#3a1418"), actors=[A("bia", "scared", 540, 2050, 2.6, no_gesture=True), gota(880, 800, 1.0, 0.0)],
         fg=stamp("PARA DE FUNCIONAR", VM, 540, 460, 80, -8), fg_delay=0.1, cam="punch", shake=True, sfx=[("impact", 0.1, 0.45)]),
    dict(at="Esta semana, o Rio", bg=beach_day(), actors=[A("rafa", "happy", 300, s=1.3, pose="wave")], fg=label("RIO, ESTA SEMANA", 380, 100, AM) + label("versão animada do ImaginaSó", 1700, 38),
         fg_delay=0.1, cam="out", sfx=[("whoosh", 0.0, 0.4), ("pop", 0.7, 0.35)]),
    dict(at="entrou no nível quatro de calor", bg=heat_city(), fg=bignum("4", 820, 420, LJ) + label("NÍVEL DE CALOR", 1150, 100), fg_delay=0.0, cam="punch",
         flash=True, sfx=[("impact", 0.0, 0.5), ("tick", 0.6, 0.3)]),
    dict(at="com previsão de quarenta graus", bg=heat_city(), actors=[termo(540, 900, 1.6, 0.8, 0.0)], fg=label("40°C", 380, 200, LJ), fg_delay=0.0, cam="in",
         fx="embers", sfx=[("riser", 0.0, 0.45), ("ding", 0.8, 0.3)]),
    dict(at="E se fizesse cinquenta", bg=speed_lines(AM, "#7a1620"), actors=[A("bia", "scared", 540, 2050, 2.6, no_gesture=True)],
         fg=label("E SE FOSSE", 380, 120, AM) + label("50°?", 540, 200, "#f8f4ec"), fg_delay=0.0, cam="punch", shake=True, flash=True,
         sfx=[("boom", 0.0, 0.55)]),
    dict(at="Seu corpo vive a trinta e sete graus", bg=hospital_room(), actors=[A("bia", "smile", 300, s=1.35, pose="point"), termo(800, 900, 1.2, 0.5, 0.2)],
         fg=label("37°", 400, 220, VD), fg_delay=0.1, cam="out", sfx=[("ding", 0.1, 0.4), ("pop", 0.8, 0.35)]),
    dict(at="Pra não passar disso", bg=hospital_room(), actors=[A("bia", "determined", 540, 2050, 2.6, no_gesture=True)],
         fg=label("NÃO PODE PASSAR", 400, 100, AM), fg_delay=0.1, cam="in", sfx=[("tick", 0.1, 0.35), ("tick", 0.6, 0.35)]),
    dict(at="ele sua", bg=heat_city(), actors=[A("bia", "sad", 540, s=1.6, pose="stand"), gota(380, 900, 0.8, 0.1), gota(720, 860, 0.7, 0.4)],
         fg=label("SUOR!", 400, 170, AZ), fg_delay=0.0, cam="punch", sfx=[("pop", 0.1, 0.4), ("pop", 0.4, 0.4)]),
    dict(at="O suor evapora", bg=paper_bg("#1e2a3a"), actors=[gota(540, 1050, 2.0, 0.0)], fg=label("EVAPORA ↑", 400, 140, AZ), fg_delay=0.1, cam="up",
         fx="bubbles", sfx=[("swoosh_down", 0.1, 0.4), ("sparkle", 0.7, 0.3)]),
    dict(at="e leva o calor embora", bg=paper_bg("#1e2a3a"), actors=[A("bia", "happy", 540, s=1.6, pose="both_up")], fg=label("ALÍVIO", 400, 170, VD),
         fg_delay=0.1, cam="out", fx="sparkle", sfx=[("ding", 0.1, 0.4), ("pop", 0.8, 0.3)]),
    dict(at="O inimigo é a umidade", bg=paper_bg("#14202a"), actors=[gota(320, 900, 1.2, 0.0), gota(760, 950, 1.0, 0.2)],
         fg=stamp("UMIDADE", AZ, 540, 520, 150, -8) + label("O INIMIGO", 300, 110, VM), fg_delay=0.1, cam="punch", shake=True, fx="rain",
         sfx=[("impact", 0.1, 0.5), ("heartbeat", 0.8, 0.4)]),
    dict(at="Com o ar cheio de água", bg=rain_street(), actors=[A("bia", "sad", 540, s=1.6, pose="shrug")], fg=label("AR CHEIO DE ÁGUA", 400, 100, AZ) + sweat_rain(6, 4),
         fg_delay=0.1, cam="in", fx="rain", sfx=[("whoosh", 0.1, 0.4), ("pop", 0.7, 0.3)]),
    dict(at="o suor não evapora", bg=paper_bg("#2a1a20"), actors=[gota(540, 900, 2.2, 0.0)], fg=label("NÃO EVAPORA", 400, 130, VM) + label("✕", 1350, 200, VM),
         fg_delay=0.0, cam="punch", sfx=[("impact", 0.0, 0.45), ("boing", 0.6, 0.3)]),
    dict(at="Só escorre", bg=heat_city(), actors=[A("bia", "cry", 540, 2050, 2.6, no_gesture=True)], fg=sweat_rain(8, 6), fg_delay=0.1, cam="down",
         sfx=[("swoosh_down", 0.1, 0.45), ("pop", 0.6, 0.3)]),
    dict(at="e não esfria nada", bg=heat_city(), actors=[A("bia", "angry", 540, s=1.6, pose="head_hold"), termo(880, 900, 1.0, 1.0, 0.2)],
         fg=stamp("ZERO ALÍVIO", VM, 540, 460, 110, -8), fg_delay=0.2, cam="in", tint="#5a1a0a", sfx=[("impact", 0.2, 0.45)]),
    dict(at="Os cientistas medem isso", bg=capsule_lab(), actors=[A("cientista", "think", 540, s=1.6, pose="think")], fg=label("OS CIENTISTAS", 400, 120, AZ),
         fg_delay=0.1, cam="out", sfx=[("tick", 0.1, 0.35), ("ding", 0.8, 0.3)]),
    dict(at="com o termômetro", bg=capsule_lab(), actors=[termo(540, 900, 1.6, 0.6, 0.0)], fg=label("UM TERMÔMETRO", 380, 110, AM),
         fg_delay=0.0, cam="in", sfx=[("pop", 0.0, 0.4)]),
    dict(at="de bulbo úmido", bg=paper_bg("#14202a"), actors=[bulbo(540, 900, 1.4, 0.8, 0.0)], fg=label("BULBO ÚMIDO", 380, 130, AZ) + stamp("MEDE CALOR + UMIDADE", AZ, 540, 1350, 60, -6),
         fg_delay=0.0, cam="punch", glow=True, fx="bubbles", sfx=[("pop", 0.0, 0.4), ("sparkle", 0.6, 0.35)]),
    dict(at="Por anos, o limite teórico do corpo", bg=library(), actors=[A("cientista", "neutral", 300, s=1.35, pose="point")],
         fg=label("O LIMITE", 400, 140, AM) + label("NA TEORIA", 560, 90), fg_delay=0.1, cam="in", sfx=[("paper", 0.1, 0.4), ("tick", 0.8, 0.3)]),
    dict(at="era trinta e cinco graus nele", bg=paper_bg("#1e2232"), actors=[bulbo(300, 950, 0.9, 0.9, 0.0)], fg=bignum("35°", 900, 380, AM) + label("TEORIA", 1250, 90),
         fg_delay=0.0, cam="punch", sfx=[("impact", 0.0, 0.45), ("tick", 0.7, 0.3)]),
    dict(at="Mas em dois mil", bg=paper_bg("#1e2232"), fg=label("MAS EM...", 900, 170, AM), fg_delay=0.0, cam="in", sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="e vinte e dois", bg=paper_bg("#1e2232"), fg=bignum("2022", 900, 300, AZ), fg_delay=0.0, cam="punch", flash=True,
         sfx=[("impact", 0.0, 0.45), ("ding", 0.6, 0.3)]),
    dict(at="a Penn State testou gente de verdade", bg=capsule_lab(True), actors=[A("theo", "sad", 300, s=1.3, pose="walk"), A("dra_ana", "think", 780, s=1.35, flip=True, pose="point")],
         fg=label("PENN STATE (EUA)", 400, 100, AM) + stamp("TESTE REAL", VD, 540, 620, 90, -8), fg_delay=0.1, cam="out",
         sfx=[("pop", 0.1, 0.4), ("impact", 0.8, 0.4)]),
    dict(at="E o limite real foi menor", bg=paper_bg("#2a0e14"), actors=[A("dra_ana", "surprised", 540, 2050, 2.6, no_gesture=True)],
         fg=label("MENOR!", 400, 180, VM), fg_delay=0.0, cam="punch", flash=True, sfx=[("boom", 0.0, 0.5)]),
    dict(at="uns trinta e um", bg=paper_bg("#2a0e14"), actors=[bulbo(300, 950, 0.9, 0.7, 0.0)], fg=bignum("31°", 900, 400, VM) + label("NA VIDA REAL", 1250, 80),
         fg_delay=0.0, cam="in", shake=True, sfx=[("impact", 0.0, 0.5), ("heartbeat", 0.6, 0.4)]),
    # RE-GANCHO
    dict(at="E aí tudo vira de cabeça pra baixo", bg=speed_lines("#f8f4ec", "#2a0e14"), actors=[A("bia", "scared", 540, s=1.6, pose="scared")],
         fg=stamp("DE PONTA-CABEÇA", VM, 540, 470, 80, -8), fg_delay=0.0, cam="punch", flash=True, shake=True,
         sfx=[("whoosh", 0.0, 0.4), ("boom", 0.5, 0.5)]),
    dict(at="Acima disso", bg=paper_bg("#2a1a20"), fg=label("ACIMA DE 31°", 860, 115, VM) + label("↑", 1150, 260, AM), fg_delay=0.0, cam="up",
         sfx=[("riser", 0.0, 0.45)]),
    dict(at="nem parado na sombra você esfria", bg=heat_city() + tree(300, 1500, 1.6), actors=[A("bia", "sad", 620, s=1.5, pose="stand")],
         fg=label("NA SOMBRA", 380, 130, AZ) + stamp("NÃO ADIANTA", VM, 540, 560, 100, -8), fg_delay=0.1, cam="in", tint="#5a1a0a",
         sfx=[("tick", 0.1, 0.35), ("impact", 0.9, 0.45)]),
    dict(at="Passou de quarenta, é insolação", bg=hospital_room(), actors=[A("bia", "cry", 540, s=1.6, pose="head_hold"), termo(880, 900, 1.1, 1.0, 0.1)],
         fg=stamp("INSOLAÇÃO", VM, 540, 460, 130, -8) + label("40°+", 1350, 160, LJ), fg_delay=0.1, cam="punch", flash=True, shake=True,
         sfx=[("impact", 0.1, 0.5), ("heartbeat", 0.6, 0.45)]),
    dict(at="O coração dispara", bg=paper_bg("#2a0e14"), fg=heart(540, 900, 5.0, VM) + label("TUM TUM", 400, 130, AM), fg_delay=0.0, cam="punch", shake=True,
         sfx=[("heartbeat", 0.0, 0.5), ("heartbeat", 0.4, 0.5), ("heartbeat", 0.8, 0.5)]),
    dict(at="e a cabeça confunde", bg=paper_bg("#2a1a20"), actors=[A("bia", "surprised", 540, 2050, 2.6, no_gesture=True)],
         fg=qm(200, 900, 200, AM) + qm(880, 800, 240, VM) + label("CONFUSÃO", 400, 130, RS), fg_delay=0.1, cam="in", glow=True,
         sfx=[("glitch", 0.1, 0.45), ("boing", 0.7, 0.3)]),
    dict(at="A saída", bg=paper_bg("#14302a"), fg=label("A SAÍDA?", 860, 170, VD), fg_delay=0.0, cam="punch", sfx=[("ding", 0.0, 0.45)]),
    dict(at="Água, sombra e lugar fresco", bg=kitchen(), actors=[A("bia", "happy", 300, s=1.35, pose="both_up"), propP(faucet(0, 0, 1.0), 800, 900, 300, 300, "float", t_in=0.1)],
         fg=label("ÁGUA", 470, 120, AZ) + label("SOMBRA", 590, 100, VD) + label("FRESCO", 700, 90, AM), fg_delay=0.1, cam="out", fx="bubbles",
         sfx=[("pop", 0.1, 0.4), ("pop", 0.5, 0.4), ("pop", 0.9, 0.4)]),
    dict(at="Você aguentaria mais o calor seco do deserto", bg=desert("day"), actors=[A("voce", "think", 540, s=1.6, pose="think")],
         fg=label("SECO DO DESERTO", 450, 88, LJ), fg_delay=0.1, cam="in", fx="dust", sfx=[("whoosh", 0.1, 0.4), ("tick", 0.8, 0.3)]),
    dict(at="ou o abafado do Rio", bg=beach_day(), actors=[A("voce", "surprised", 540, 2050, 2.6, no_gesture=True)],
         fg=label("OU ABAFADO DO RIO?", 450, 80, AZ) + qm(880, 1100, 220, AM), fg_delay=0.0, cam="punch", sfx=[("boing", 0.0, 0.4), ("pop", 0.6, 0.3)]),
    dict(at="Porque com cinquenta graus e ar úmido", bg=heat_city(), actors=[A("bia", "scared", 540, s=1.6, pose="head_hold"), termo(880, 900, 1.0, 1.0, 0.1)],
         fg=bignum("50°", 600, 360, VM), fg_delay=0.1, cam="in", fx="embers", sfx=[("riser", 0.0, 0.5), ("boom", 1.0, 0.4)]),
]
