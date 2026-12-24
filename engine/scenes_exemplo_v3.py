"""EXEMPLO v3 (24/12) — copie o PADRÃO, não o conteúdo. Recursos novos: elenco novo, cenários bg28, cartões de formato, câmeras pan/dolly/orbit,
partículas novas, transições variadas (automáticas), LOOK de cor e antecipação dos gestos."""
from scene_base import *
from bg28 import *

LOOK = "vivo"
AM, VM, VD, AZ, RS, LJ = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a"

SCENES = [
    dict(at="Em Marte", bg=contador_card("38%", "DO SEU PESO", sub="EM MARTE"), fg_delay=0, fg_enter=False, cam="zoom_out_fast", flash=True,
         sfx=[("boom", 0.0, 0.5)]),
    dict(at="você ia pesar", bg=praca(), actors=[A("leo", "surprised", 320, s=1.4, pose="arms_wide"), A("carla", "happy", 780, s=1.4, flip=True, pose="victory")],
         fg=label("PESO?", 360, 150, AM), cam="pan_r", fx="leaves"),
    dict(at="menos da metade", bg=versus_card("TERRA", "MARTE", sub1="100%", sub2="38%"), cam="in", sfx=[("impact", 0.1, 0.4)]),
    dict(at="do que pesa aqui", bg=supermercado(), actors=[A("beto", "neutral", 540, s=1.6, pose="count")], fg=label("NA BALANÇA", 360, 110, VM), cam="dolly"),
    dict(at="Parece ótimo", bg=festa(), actors=[A("fe", "happy", 300, s=1.35, pose="victory"), A("gui", "happy", 780, s=1.35, flip=True, pose="flex")],
         fg=label("PARECE ÓTIMO", 360, 110, AM), cam="orbit", fx="confetti", sfx=[("sparkle", 0.1, 0.4)]),
    dict(at="mas é o começo do problema", bg=rua_chuva_neon(), actors=[A("rock_star", "angry", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("PROBLEMA", VM, 540, 520, 130, -10), cam="punch", shake=True, fx="rain"),
    dict(at="Essa semana", bg=timeline_card([("1969", "Lua"), ("1997", "Robô em Marte"), ("2026", "Starship"), ("20??", "Gente lá?")], 2), cam="up",
         sfx=[("tick", 0.1, 0.3), ("tick", 0.5, 0.3)]),
    dict(at="a SpaceX adiou", bg=laboratorio(), actors=[A("prof_zeca", "sad", 320, s=1.4, pose="tired"), A("pri", "surprised", 780, s=1.4, flip=True, pose="shy")],
         fg=stamp("ADIADO", VM, 540, 480, 140, -8), cam="pan_l"),
    dict(at="mais um voo de teste", bg=ranking_card("MAIORES FOGUETES", ["Starship", "Saturno V", "SLS"], 2), cam="in"),
    dict(at="da Starship", bg=deserto_noite(), actors=[A("surfista", "happy", 540, s=1.6, pose="point_down")], cam="dolly", fx="stars"),
    dict(at="o foguete que o Elon Musk", bg=floresta_magica(), actors=[A("nanda", "surprised", 300, s=1.35, pose="salute"), A("caio", "determined", 780, s=1.35, flip=True, pose="flex")],
         cam="orbit", fx="fireflies"),
    dict(at="quer mandar pra Marte", bg=mito_verdade_card("Já dá pra morar em Marte", False), cam="punch", shake=True),
    dict(at="Então vamos imaginar", bg=lista_card("3 PROBLEMAS", ["Frio de -60°C", "Ar sem oxigênio", "Mensagem lenta"], 0), cam="in"),
    dict(at="você embarca", bg=onibus_espacial(), actors=[A("dani", "happy", 540, s=1.6, pose="lean")], cam="pan_r", fx="speed"),
    dict(at="A viagem dura uns sete meses", bg=montanha_neve(), actors=[A("vovo_lu", "sad", 300, s=1.35, pose="tired"), A("malu", "happy", 760, s=1.35, flip=True, pose="arms_wide")],
         cam="dolly", fx="snow"),
    dict(at="numa cabine apertada", bg=quarto_gamer(), actors=[A("joana", "angry", 540, 2050, 2.6, no_gesture=True)], fg=label("APERTADO", 360, 140, LJ), cam="punch"),
    dict(at="E a radiação do espaço", bg=fundo_mar(), actors=[A("ravi", "surprised", 540, s=1.6, pose="arms_wide")], cam="up", fx="bubbles"),
    dict(at="já começa a castigar", bg=castelo(True), actors=[A("seu_tonho", "angry", 300, s=1.35, pose="point"), A("tiago_kid", "surprised", 760, s=1.35, flip=True, pose="scared")],
         cam="pan_l", fx="stars"),
    dict(at="Você pousa", bg=antes_depois_card("TERRA", "MARTE"), cam="in"),
]
