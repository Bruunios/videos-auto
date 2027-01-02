"""Filme em Minutos 02/01/2027 (tarde) — descubra qual é: os brinquedos no lixão (versão NOSSA). Cenas em bg55 (estilo das técnicas)."""
from scene_base import *
import bg49 as T
import bg55 as F
LEVE = True
LOOK = "quente"
def S(at, fn, fim, **kw):
    return dict(at=at, bg=T.VAZIO, actors=[T.TELA(lambda t: fn(t, fim))], camera=[(0, 1, 540, 960)], trans="cut", auto_sfx=False, **kw)
SCENES = [
    S("Você consegue", F.f_olho, 2.47, musica="06_tensao", sfx=[("fogo", .05, .4), ("whoosh", .6, .45), ("heartbeat", 1.5, .4)]),
    S("Nesse lixão", F.f_desce, 3.16, sfx=[("vento", .1, .4), ("whoosh", .5, .45), ("swoosh_down", 1.6, .45), ("fogo", 2.3, .4)]),
    S("E nenhum humano", F.f_humano, 3.14, sfx=[("passos", .3, .55), ("passos", 1.2, .55), ("susto", .8, .35), ("passos", 2.1, .5)]),
    S("O dono cresceu", F.f_dono, 3.91, musica="05_drama_piano", sfx=[("pencil", .2, .5), ("pencil", .45, .5), ("pencil", .7, .5), ("pencil", .95, .5), ("queda", 2.6, .45)]),
    S("Eles acabam", F.f_creche, 3.98, musica="09_comedia", sfx=[("passos", .3, .45), ("passos", 1.0, .45), ("sparkle", 1.5, .45), ("pop", 2.3, .45)]),
    S("Parece um paraíso", F.f_ditador, 2.75, musica="04_comedia_sombria", sfx=[("sparkle", .1, .4), ("swoosh_down", 1.0, .45), ("rufo", 1.4, .35), ("susto", 2.0, .35)]),
    S("E no grupo", F.f_aliens, 4.60, sfx=[("sininhos", .2, .45), ("pop", 1.5, .4), ("pop", 1.8, .4), ("pop", 2.1, .4), ("whoosh", 3.0, .4)]),
    S("O cowboy tenta", F.f_mapa, 2.49, sfx=[("pencil", .1, .55), ("pencil", 1.0, .5), ("ding", 2.1, .4)]),
    S("Mas o urso engana", F.f_cacamba, 3.59, musica="06_tensao", sfx=[("risadinha", .3, .4), ("queda", .8, .5), ("queda", 1.1, .5), ("impact", 2.3, .5)]),
    S("Caminhão.", F.f_caminhao, 2.96, sfx=[("motor", .0, .5), ("buzina", .6, .35), ("whoosh", 1.45, .45), ("queda", 1.6, .45)]),
    S("O urso escapa", F.f_escapa, 2.74, sfx=[("passos", .3, .45), ("passos", .9, .45), ("risadinha", 1.7, .45)]),
    S("Lá embaixo", F.f_forno, 2.24, sfx=[("swoosh_down", .1, .5), ("fogo", .6, .55), ("timpano", 1.3, .4)]),
    S("A vaqueira grita", F.f_maos, 2.90, musica="10_triste", sfx=[("susto", .1, .45), ("paper", .9, .5), ("heartbeat", 1.5, .45)]),
    S("Depois, um por um", F.f_todos, 2.64, sfx=[("paper", .4, .45), ("paper", 1.0, .45), ("paper", 1.6, .45), ("fogo", 1.9, .35)]),
    S("Ninguém corre", F.f_fecham, 2.43, sfx=[("heartbeat", .3, .45), ("fogo", 1.2, .4)]),
    S("E aí, uma luz", F.f_garra, 3.16, musica="08_heroico", sfx=[("sparkle", .2, .5), ("subida", .6, .4), ("whoosh", 1.1, .5), ("impact", 2.4, .45)]),
    S("Os bonequinhos verdes", F.f_salvos, 3.73, sfx=[("whoosh", .1, .5), ("aplauso", 1.4, .45), ("fanfarra", 2.2, .4)]),
    S("O urso termina", F.f_urso_preso, 3.10, sfx=[("motor", .0, .45), ("chuva", .1, .4), ("buzina", 1.4, .4), ("fracasso", 2.2, .35)]),
    S("E o cowboy deixa", F.f_bilhete, 2.77, musica="05_drama_piano", sfx=[("pencil", .3, .55), ("pencil", 1.0, .5), ("pencil", 1.7, .5)]),
    S("O dono entrega", F.f_entrega, 3.87, sfx=[("paper", .3, .45), ("sparkle", 1.0, .45), ("whoosh", 1.9, .4), ("risadinha", 2.6, .4)]),
    S("Descobriu qual", F.f_pergunta, 3.06, sfx=[("pop", .15, .5), ("ding", .45, .45), ("sparkle", 1.3, .4)]),
]
