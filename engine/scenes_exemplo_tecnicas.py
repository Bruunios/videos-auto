"""Exemplo das técnicas de bg49.py (27 s iniciais do mundo sem carros). AGUARDANDO APROVAÇÃO do Bruno: ainda não é regra da rotina."""
from scene_base import *
import math
import bg49 as T
LEVE = True
def S(at, fn, k=1., **kw):
    return dict(at=at, bg=T.VAZIO, actors=[T.TELA(lambda t: fn(t * k))], camera=[(0, 1, 540, 960)], trans="cut", auto_sfx=False, **kw)
SCENES = [
    S("E se não", lambda t: T.avenida_a_pe(t, 3.72), musica="03_ciencia_ukulele", sfx=[("passos", .1, .18), ("passos", 1.6, .18)]),
    S("No meu mundo", lambda t: T.cidade_abre(t, 1.65)),
    S("Eu sou o Nico.", lambda t: T.mapa_parede(t, 2.4, max(0, math.sin(t * 16)) if t < 1.1 else 0), 1.16),
    S("A primeira coisa", T.sombra_carros, 1.12),
    S("Dá pra ouvir", T.passaro_desce, 1.13),
    S("A rua virou", lambda t: T.faixa_horta(t, 2.1), sfx=[("pop", .4, .2), ("pop", .86, .2), ("pop", 1.3, .2)]),
    S("O carteiro", T.carteiro, sfx=[("passos", .05, .22), ("passos", 1.3, .22)]),
    S("Ninguém mora", T.mapa_trilhas),
    S("e eu já gastei", T.banco_tenis, 1.24),
    S("Tênis aqui", T.vitrine),
]
