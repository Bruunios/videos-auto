"""ImaginaSó 02/01/2027 (tarde) — E se não existissem carros? (história inventada, o mundo sem carros). 9 cenas do exemplo aprovado (bg49) + 13 novas (bg53)."""
from scene_base import *
import math
import bg49 as T
import bg53 as N
LEVE = True
LOOK = "vivo"
def S(at, fn, k=1., **kw):
    return dict(at=at, bg=T.VAZIO, actors=[T.TELA(lambda t: fn(t * k))], camera=[(0, 1, 540, 960)], trans="cut", auto_sfx=False, **kw)
SCENES = [
    S("E se a sua avó", lambda t: T.avenida_a_pe(t, 3.14), musica="03_ciencia_ukulele", sfx=[("passos", .05, .55), ("passos", 1.4, .55), ("swoosh_down", 2.5, .5), ("boom", 2.95, .35)]),
    S("No meu mundo", lambda t: T.cidade_abre(t, 2.5), sfx=[("whoosh", .2, .45), ("vento", .8, .35)]),
    S("Eu sou o Nico.", lambda t: T.mapa_parede(t, 2.4, max(0, math.sin(t * 16)) if t < 1.1 else 0), .63, sfx=[("pencil", 1.1, .6), ("pop", 2.2, .5), ("ding", 3.0, .4)]),
    S("Tirando isso", T.faixa_horta, 1.29, sfx=[("paper", .1, .5), ("pop", .35, .5), ("paper", .5, .45), ("pop", .7, .5), ("pop", 1.05, .5)]),
    S("A primeira coisa", T.sombra_carros, 1.15, sfx=[("motor", .15, .4), ("sparkle", 1.05, .45), ("vento", 1.4, .3)]),
    S("Dá pra ouvir", T.passaro_desce, .75, sfx=[("whoosh", .3, .4), ("passarinho", 2.1, .6), ("passos", 2.8, .35)]),
    S("O carteiro tem", T.carteiro, 1.02, sfx=[("passos", .0, .6), ("whoosh", .95, .4), ("passos", 1.3, .6)]),
    S("E eu já gastei", T.banco_tenis, 1.18, sfx=[("boing", .3, .35), ("pop", .5, .45), ("pop", .72, .45), ("pop", .95, .45), ("risadinha", 1.3, .35)]),
    S("Tênis aqui", T.vitrine, 1.25, sfx=[("sparkle", .1, .5), ("ding", .25, .35), ("fracasso", .9, .35)]),
    S("Só que ontem", N.n_cozinha, musica="01_curioso_marimba", sfx=[("swoosh_down", .12, .45), ("queda", .5, .55), ("tick", 1.0, .35), ("passos", 1.0, .5), ("susto", 1.7, .4)]),
    S("Eu coloquei", N.n_maca, sfx=[("paper", .1, .4), ("passos", .4, .55), ("passos", 1.4, .55), ("vento", 1.8, .35), ("passos", 2.5, .5)]),
    S("No segundo", N.n_km, sfx=[("heartbeat", .2, .45), ("tontura", 1.0, .4), ("whoosh", 1.9, .4), ("pop", 2.2, .5), ("fracasso", 3.0, .35)]),
    S("Eu gritei", N.n_grito, sfx=[("whoosh", .35, .45), ("passarinho", .5, .4), ("vento", 1.4, .35)]),
    S("Aí uma porta", N.n_porta, musica="07_maravilha", sfx=[("click", .15, .5), ("sparkle", .35, .45), ("passos", .8, .45), ("ding", 1.3, .4)]),
    S("Ele pegou", N.n_carteiro_corre, sfx=[("whoosh", .0, .5), ("passos", .2, .6), ("passos", 1.0, .6)]),
    S("Depois abriu", N.n_portas, sfx=[("click", .15, .45), ("click", .57, .45), ("click", .99, .45), ("click", 1.41, .45), ("passos", 2.0, .45), ("whoosh", 2.6, .4)]),
    S("Teve vizinho", N.n_vizinhos, sfx=[("boing", .2, .4), ("whoosh", .9, .4), ("passos", 1.3, .45), ("whoosh", 1.9, .4), ("risadinha", 2.6, .4)]),
    S("Cada vizinho", N.n_mapa, sfx=[("pencil", .2, .5), ("passos", .6, .4), ("pencil", 1.2, .45), ("passos", 1.6, .4), ("ding", 2.6, .4)]),
    S("A gente chegou", N.n_madrugada, sfx=[("sininhos", .2, .4), ("whoosh", .9, .4), ("sparkle", 1.6, .45)]),
    S("O carteiro dormiu", N.n_dorme, sfx=[("ronco", .2, .45), ("ronco", 1.3, .45), ("risadinha", 1.8, .3)]),
    S("No seu mundo", N.n_carro, 1.15, musica="02_lofi_curioso", sfx=[("pop", .5, .5), ("motor", .9, .45), ("whoosh", 1.2, .45), ("tick", 1.5, .35), ("tick", 2.0, .35)]),
    S("Mas será", lambda t: N.n_porta_final(t, 2.1), sfx=[("whoosh", .2, .45), ("heartbeat", .8, .4), ("ding", 1.1, .45)]),
]
