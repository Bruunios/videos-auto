from scene_base import *
from bg30 import *

LOOK = "pastel"
AM, VM, VD, AZ, RS, LJ, BR = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a", "#f8f4ec"
KIDS = ("tiago_kid", "malu")


def Ak(kind, expr="neutral", cx=540, feet=FEET, s=1.5, **kw):
    return dict(kind=kind, expr=expr, x=cx - 150 * s, y=feet - 418 * s, s=s, **kw)


def ev(svg, t_in):
    return P(svg, 0, 0, 1080, 1920, "float", enter="pop", t_in=t_in)


CD = ceu_anel("day")
CN = ceu_anel("night")
CM = ceu_anel("night", meteoros=True)
CS = ceu_anel("dusk", sombra=True)

SCENES = [
    # GANCHO: a consequência absurda já na tela
    dict(at="Um anel gigante", bg=CD, actors=[A("fe", "surprised", 540, 1820, 1.15, pose="point_up")],
         fg=label("E SE...?", 1060, 190, AM) + label("A TERRA TIVESSE ANEL?", 1190, 80, BR), fg_delay=0, fg_enter=False,
         cam="dolly", flash=True, shake=True, trans="cut", sfx=[("boom", 0.0, 0.55), ("sparkle", 0.4, 0.4)]),
    dict(at="atravessando o céu", bg=CD, actors=[A("joana", "surprised", 300, s=1.35, pose="arms_wide"), A("ravi", "scared", 780, s=1.35, flip=True, pose="head_hold")],
         fg=label("UAU!", 360, 180, AM), fg_delay=0.0, cam="pan_r", sfx=[("whoosh", 0.0, 0.35), ("pop", 0.4, 0.35)]),
    dict(at="da sua cidade.", bg=CD, actors=[A("fe", "happy", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("SUA CIDADE", VM, 540, 560, 110, -8), fg_delay=0.1, cam="punch", sfx=[("impact", 0.1, 0.45)]),
    dict(at="E isso talvez", bg=terra_anel(), actors=[ev(qm(860, 520, 220, AM), 0.3)], fg="", cam="orbit", fx="stars", sfx=[("riser", 0.0, 0.5)]),
    dict(at="já tenha acontecido de verdade.", bg=terra_anel(glow=True), actors=[], fg=stamp("DE VERDADE", VD, 540, 1300, 120, -8), fg_delay=0.3, cam="punch",
         flash=True, sfx=[("impact", 0.3, 0.5)]),
    dict(at="Em dois mil e vinte e quatro,", bg=contador_card("2024", "", cor=AZ, sub="O ESTUDO"), actors=[], fg="", cam="in", sfx=[("tick", 0.0, 0.3), ("ding", 0.5, 0.3)]),
    dict(at="cientistas da Universidade Monash,", bg=laboratorio(), actors=[A("bela_astro", "happy", 320, s=1.4, pose="point"), A("prof_zeca", "surprised", 780, s=1.35, flip=True, pose="think")],
         fg=label("CIENTISTAS", 330, 140, AZ), fg_delay=0.0, cam="pan_l", sfx=[("whoosh", 0.0, 0.35)]),
    dict(at="na Austrália,", bg=praia_noite(), actors=[A("surfista", "happy", 540, s=1.6, pose="wave")], fg=label("AUSTRÁLIA", 340, 150, AM), fg_delay=0.0, cam="dolly",
         fx="stars", sfx=[("pop", 0.0, 0.35)]),
    dict(at="acharam uma pista estranha:", bg=laboratorio(), actors=[ev(qm(820, 700, 240, VM), 0.3), A("bela_astro", "surprised", 540, 2050, 2.6, no_gesture=True)],
         fg="", cam="punch", sfx=[("pop", 0.3, 0.35), ("riser", 0.6, 0.4)]),
    dict(at="vinte e uma crateras de meteoros,", bg=mapa_crateras(), actors=[ev(label("21", 1150, 200, VM), 0.5), ev(stamp("CRATERAS", VM, 540, 1300, 100, -6), 1.1)], fg=label("21 CRATERAS", 300, 120, VM), fg_delay=0.0, cam="in",
         sfx=[("pop", 0.0, 0.3), ("pop", 0.3, 0.3), ("pop", 0.6, 0.3), ("pop", 0.9, 0.3)]),
    dict(at="todas da mesma época,", bg=timeline_card([("500 mi", ""), ("466 mi", "crateras"), ("hoje", "")], 1, cor=VM), actors=[], fg="", cam="up",
         sfx=[("tick", 0.0, 0.3), ("ding", 0.5, 0.3)]),
    dict(at="e todas perto do Equador.", bg=mapa_crateras(), actors=[ev(stamp("SÓ NO EQUADOR", AM, 540, 1300, 90, -6), 0.4)], fg="", cam="punch", shake=True,
         sfx=[("impact", 0.4, 0.45)]),
    dict(at="Pra eles,", bg=laboratorio(), actors=[A("bela_astro", "determined", 540, s=1.6, pose="count")], fg=say(560, 540, "olha só...", 340, 130, 60), fg_delay=0.1,
         cam="orbit", sfx=[("pop", 0.1, 0.35)]),
    dict(at="há uns quatrocentos e sessenta e seis", bg=contador_card("466", "MILHÕES", cor=AM, sub="DE ANOS ATRÁS"), actors=[A("bela_astro", "surprised", 860, 1800, 0.9, flip=True, pose="count"), ev(label("ANOS!", 400, 130, VM), 0.35), ev(stamp("MUITO ANTES", LJ, 540, 1300, 80, -5), 0.8), ev(qm(220, 1250, 180, AM), 1.3)],
         fg="", cam="dolly", fx="sparkle", sfx=[("tick", 0.0, 0.3), ("tick", 0.5, 0.3), ("impact", 0.9, 0.4)]),
    dict(at="milhões de anos,", bg=timeline_card([("466 mi", "o anel"), ("230 mi", "dinossauros"), ("hoje", "você")], 0, cor=AM), actors=[ev(stamp("ANTES DOS DINOS", VM, 540, 1300, 80, -6), 0.5)],
         fg="", cam="up", sfx=[("whoosh", 0.0, 0.35), ("impact", 0.5, 0.4)]),
    dict(at="um asteroide passou perto demais", bg=asteroide_quebrando(0), actors=[], fg=label("PERTO DEMAIS", 300, 120, VM), fg_delay=0.0, cam="pan_r", fx="speed",
         sfx=[("whoosh", 0.0, 0.45), ("riser", 0.5, 0.5)]),
    dict(at="da Terra e foi despedaçado", bg=asteroide_quebrando(1), actors=[], fg=label("CRAC!", 300, 200, AM), fg_delay=0.2, cam="punch", flash=True, shake=True,
         sfx=[("boom", 0.2, 0.55)]),
    dict(at="pela gravidade.", bg=asteroide_quebrando(2), actors=[], fg=stamp("GRAVIDADE", AZ, 540, 520, 120, -8), fg_delay=0.1, cam="zoom_out_fast", fx="dust",
         sfx=[("impact", 0.1, 0.4)]),
    dict(at="Os pedaços viraram um anel,", bg=terra_anel(), actors=[], fg=label("UM ANEL", 300, 170, AM), fg_delay=0.0, cam="orbit", fx="sparkle", sfx=[("sparkle", 0.0, 0.5)]),
    dict(at="igual ao de Saturno.", bg=versus_card("TERRA", "SATURNO", c1=AZ, c2=AM, sub1="1 anel", sub2="vários"), actors=[], fg="", cam="in",
         sfx=[("pop", 0.0, 0.35), ("pop", 0.5, 0.35)]),
    dict(at="Agora imagina isso hoje.", bg=praca(), actors=[A("fe", "happy", 300, s=1.4, pose="arms_wide"), Ak("tiago_kid", "surprised", 780, s=1.25, flip=True, pose="point_up")],
         fg=label("HOJE", 330, 200, RS), fg_delay=0.0, cam="pan_l", fx="leaves", trans="whip_v", sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="De dia,", bg=CD, actors=[A("dani", "happy", 540, s=1.6, pose="point_up")], fg=label("DE DIA", 300, 160, AM), fg_delay=0.0, cam="up", sfx=[("ding", 0.0, 0.3)]),
    dict(at="um arco branco atravessa", bg=CD, actors=[ev(label("→ → →", 1250, 140, BR), 0.3)], fg="", cam="pan_r", sfx=[("whoosh", 0.0, 0.5)]),
    dict(at="o céu inteiro.", bg=CD, actors=[A("vovo_lu", "surprised", 300, s=1.35, pose="head_hold"), A("seu_tonho", "happy", 780, s=1.35, flip=True, pose="wave")],
         fg=say(300, 560, "que lindo!", 330, 130, 60), fg_delay=0.1, cam="dolly", sfx=[("pop", 0.1, 0.35)]),
    dict(at="De noite,", bg=CN, actors=[A("nanda", "surprised", 540, s=1.6, pose="arms_wide")], fg=label("DE NOITE", 300, 150, AZ), fg_delay=0.0, cam="down", fx="stars",
         trans="flash", sfx=[("sparkle", 0.0, 0.4)]),
    dict(at="ele brilha.", bg=CN, actors=[A("nanda", "happy", 540, 2050, 2.6, no_gesture=True)], fg=stamp("BRILHA", AZ, 540, 560, 130, -8), fg_delay=0.1, cam="punch",
         fx="fireflies", sfx=[("sparkle", 0.1, 0.4)]),
    dict(at="O cientista que liderou o estudo", bg=laboratorio(), actors=[A("prof_zeca", "determined", 540, s=1.6, pose="salute")],
         fg=label("O LÍDER DO ESTUDO", 330, 90, AM), fg_delay=0.0, cam="in", sfx=[("whoosh", 0.0, 0.35), ("ding", 0.8, 0.3)]),
    dict(at="disse que seria espetacular.", bg=CN, actors=[A("prof_zeca", "happy", 540, 2050, 2.6, no_gesture=True)],
         fg=say(560, 520, "espetacular!", 400, 140, 60), fg_delay=0.1, cam="orbit", fx="sparkle", sfx=[("pop", 0.1, 0.35), ("sparkle", 0.5, 0.4)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem.", bg=domain_bg("#0a0e22", "#3a1a4a"), actors=[A("fe", "scared", 540, 2050, 2.6, no_gesture=True)],
         fg=label("O PIOR...", 340, 190, VM), fg_delay=0.0, cam="zoom_out_fast", shake=True, trans="glitch", sfx=[("glitch", 0.0, 0.4), ("boom", 0.5, 0.45)]),
    dict(at="De tempos em tempos,", bg=CN, actors=[ev(qm(540, 1250, 220, AM), 0.4)], fg="", cam="up", sfx=[("tick", 0.0, 0.3), ("tick", 0.5, 0.3)]),
    dict(at="pedaços do anel despencam,", bg=CM, actors=[ev(meteoros_grandes(4, 3), 0.1), A("caio", "scared", 540, s=1.5, pose="scared")], fg=label("DESPENCAM", 320, 140, LJ), fg_delay=0.0, cam="punch",
         shake=True, flash=True, sfx=[("whoosh", 0.0, 0.4), ("boom", 0.4, 0.5)]),
    dict(at="e chuva de meteoros", bg=CM, actors=[ev(meteoros_grandes(8, 5), 0.0)], fg=label("CHUVA DE", 300, 150, AM) + label("METEOROS", 450, 150, VM), fg_delay=0.0, cam="pan_l", fx="embers",
         sfx=[("whoosh", 0.0, 0.35), ("whoosh", 0.4, 0.35), ("impact", 0.8, 0.4)]),
    dict(at="vira rotina.", bg=calendar_card("TODO DIA", "METEORO"), actors=[ev(stamp("ROTINA", VM, 540, 1300, 110, -8), 0.2)], fg="", cam="in", sfx=[("impact", 0.2, 0.4)]),
    dict(at="E a sombra dele", bg=CS, actors=[A("joana", "surprised", 540, s=1.6, pose="point_up")], fg=label("A SOMBRA", 300, 150, AZ), fg_delay=0.0, cam="dolly",
         sfx=[("swoosh_down", 0.0, 0.4)]),
    dict(at="pode esfriar o planeta.", bg=montanha_neve(), actors=[A("ravi", "sad", 540, s=1.55, pose="tired")], fg=stamp("FRIO", AZ, 540, 560, 150, -8), fg_delay=0.2,
         cam="pan_r", fx="snow", sfx=[("whoosh", 0.0, 0.4), ("impact", 0.3, 0.4)]),
    dict(at="Os cientistas suspeitam", bg=laboratorio(), actors=[A("bela_astro", "determined", 300, s=1.4, pose="think"), A("prof_zeca", "neutral", 780, s=1.35, flip=True, pose="count")],
         fg=qm(540, 600, 200, AM), fg_delay=0.2, cam="orbit", sfx=[("pop", 0.2, 0.35)]),
    dict(at="que foi isso que ajudou a começar", bg=antes_depois_card("QUENTE", "GELO", c1=LJ, c2=AZ), actors=[ev(label("SOMBRA ↓", 700, 110, BR), 0.3), ev(stamp("ESFRIOU", AZ, 540, 1250, 110, -8), 0.9)], fg="", cam="in", sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="uma era do gelo.", bg=montanha_neve(), actors=[A("seu_tonho", "scared", 540, 2050, 2.6, no_gesture=True)], fg=label("ERA DO GELO", 340, 130, AZ),
         fg_delay=0.0, cam="punch", fx="snow", tint="#a8d0f0", sfx=[("boom", 0.0, 0.5)]),
    dict(at="Por enquanto é hipótese,", bg=mito_verdade_card("Já está provado", False), actors=[ev(stamp("HIPÓTESE", AM, 540, 1300, 100, -6), 0.5)], fg="", cam="up",
         sfx=[("impact", 0.5, 0.4)]),
    dict(at="e o anel teria durado", bg=terra_anel(), actors=[], fg=label("QUANTO TEMPO?", 300, 110, AM), fg_delay=0.0, cam="orbit", fx="stars", sfx=[("tick", 0.0, 0.3)]),
    dict(at="dezenas de milhões de anos.", bg=contador_card("+20", "MILHÕES", cor=VD, sub="DE ANOS DE ANEL"), actors=[ev(stamp("DEZENAS", VD, 540, 1300, 100, -6), 0.5), ev(label("!", 300, 200, AM), 1.0)], fg="", cam="punch", sfx=[("ding", 0.0, 0.35)]),
    dict(at="Você queria esse anel no céu", bg=versus_card("COM ANEL", "CÉU DE SEMPRE", c1=AM, c2=AZ), actors=[ev(qm(540, 1300, 220, VM), 0.6)], fg="", cam="in",
         sfx=[("pop", 0.0, 0.35), ("pop", 0.6, 0.35)]),
    dict(at="ou prefere o céu de sempre?", bg=praca(), actors=[A("fe", "happy", 300, s=1.4, pose="point"), A("dani", "surprised", 780, s=1.4, flip=True, pose="shrug")],
         fg=say(300, 540, "e você?", 280, 130, 64), fg_delay=0.1, cam="pan_r", sfx=[("pop", 0.1, 0.35)]),
    # LOOP: emenda na 1ª frase
    dict(at="Porque, se acontecesse de novo,", bg=CD, actors=[A("fe", "surprised", 540, 2050, 2.6, no_gesture=True)], fg=label("DE NOVO...", 360, 150, AM),
         fg_delay=0.0, cam="zoom_out_fast", sfx=[("riser", 0.0, 0.5)]),
]
