"""EXEMPLO PRINCIPAL (Bruno aprovou em 02/01/2027: "perfeito, é isso que eu quero"). 27 s iniciais do mundo sem carros, com as técnicas de bg49.py."""
from scene_base import *
import math
import bg49 as T
LEVE = True
def S(at, fn, k=1., **kw):
    return dict(at=at, bg=T.VAZIO, actors=[T.TELA(lambda t: fn(t * k))], camera=[(0, 1, 540, 960)], trans="cut", auto_sfx=False, **kw)
SCENES = [
    S("E se não", lambda t: T.avenida_a_pe(t, 3.72), musica="03_ciencia_ukulele", sfx=[("passos", .05, .55), ("passos", 1.5, .55), ("swoosh_down", 3.05, .5), ("boom", 3.5, .35)]),
    S("No meu mundo", lambda t: T.cidade_abre(t, 1.65), sfx=[("whoosh", .2, .45), ("vento", .7, .3)]),
    S("Eu sou o Nico.", lambda t: T.mapa_parede(t, 2.4, max(0, math.sin(t * 16)) if t < 1.1 else 0), 1.16, sfx=[("pencil", .65, .6), ("pop", 1.35, .5), ("risadinha", 1.65, .3)]),
    S("A primeira coisa", T.sombra_carros, 1.12, sfx=[("motor", .2, .4), ("sparkle", 1.2, .45), ("vento", 1.5, .25)]),
    S("Dá pra ouvir", T.passaro_desce, 1.13, sfx=[("whoosh", .25, .4), ("passarinho", 1.55, .6)]),
    S("A rua virou", lambda t: T.faixa_horta(t, 2.1), sfx=[("paper", .15, .5), ("pop", .42, .5), ("paper", .62, .5), ("pop", .88, .5), ("paper", 1.08, .5), ("pop", 1.34, .5)]),
    S("O carteiro", T.carteiro, sfx=[("passos", .0, .6), ("whoosh", .95, .4), ("passos", 1.3, .6)]),
    S("Ninguém mora", T.mapa_trilhas, sfx=[("pencil", .3, .45), ("passos", 1.2, .35), ("pencil", 2.4, .35), ("ding", 4.05, .5)]),
    S("e eu já gastei", T.banco_tenis, 1.24, sfx=[("boing", .4, .35), ("pop", .62, .45), ("pop", .84, .45), ("pop", 1.06, .45), ("risadinha", 1.3, .35)]),
    S("Tênis aqui", T.vitrine, sfx=[("sparkle", .1, .5), ("ding", .3, .35), ("fracasso", 1.1, .35)]),
]
