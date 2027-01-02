"""Studio Anime Flash 02/01/2027 (tarde) — descubra qual é: o labirinto do dragão (versão NOSSA). Cenas em bg54 (estilo das técnicas)."""
from scene_base import *
import bg49 as T
import bg54 as A
LEVE = True
LOOK = "frio"
def S(at, fn, fim, **kw):
    return dict(at=at, bg=T.VAZIO, actors=[T.TELA(lambda t: fn(t, fim))], camera=[(0, 1, 540, 960)], trans="cut", auto_sfx=False, **kw)
SCENES = [
    S("Você consegue", A.a_olho, 2.38, musica="04_misterio_taiko", sfx=[("rugido", .05, .35), ("whoosh", .25, .45), ("sparkle", .9, .4)]),
    S("Nesse labirinto", A.a_andares, 3.85, sfx=[("whoosh", .1, .45), ("vento", .8, .4), ("magia", 1.8, .4), ("swoosh_down", 2.9, .4)]),
    S("E o corpo", A.a_sombra, 2.61, sfx=[("rugido", .3, .45), ("mordida", 1.0, .5), ("swoosh_down", 1.6, .4)]),
    S("Ela se sacrificou", A.a_sacrificio, 1.70, sfx=[("magia", .05, .55), ("sparkle", .6, .45), ("whoosh", .9, .4)]),
    S("Ele não tem", A.a_bolsa, 3.83, sfx=[("paper", .3, .5), ("vento", .9, .35), ("fracasso", 1.3, .35), ("click", 2.2, .45)]),
    S("No grupo", A.a_grupo, 4.92, musica="05_cotidiano_flauta", sfx=[("passos", .0, .5), ("passos", 1.4, .5), ("whoosh", 1.6, .4), ("duvida", 2.3, .4), ("passos", 3.2, .45)]),
    S("Cogumelo que anda", A.a_cogumelo, 3.50, sfx=[("passos", .1, .45), ("pop", 1.05, .55), ("fogo", 1.2, .35), ("risadinha", 2.2, .4)]),
    S("Até que eles", A.a_acham, 1.63, musica="06_batalha", sfx=[("whoosh", .05, .5), ("ronco", .6, .5), ("susto", 1.1, .4)]),
    S("A luta quase", A.a_luta, 2.85, sfx=[("rugido", .1, .5), ("whoosh", .5, .5), ("impact", 1.05, .55), ("queda", 1.3, .5)]),
    S("Ele abre", A.a_barriga, 3.31, musica="01_emocional_piano", sfx=[("swoosh_down", .6, .45), ("heartbeat", 1.3, .45), ("paper", 2.3, .35)]),
    S("E o pior", A.a_alma, 3.17, sfx=[("magia", .2, .4), ("heartbeat", 1.1, .45), ("vento", 2.0, .35)]),
    S("Aí a maga", A.a_segredo, 4.49, sfx=[("whoosh", .2, .4), ("paper", 1.4, .5), ("magia", 1.7, .5), ("sparkle", 2.4, .45)]),
    S("Com o próprio", A.a_circulo, 2.32, sfx=[("pencil", .1, .55), ("pencil", .8, .5), ("magia", 1.6, .45)]),
    S("Junta os ossos", A.a_junta, 1.84, sfx=[("paper", .35, .5), ("paper", 1.05, .5), ("paper", 1.7, .45)]),
    S("E a carne", A.a_carne, 1.88, sfx=[("whoosh", .1, .45), ("magia", .9, .5), ("sparkle", 1.3, .45)]),
    S("A magia suga", A.a_desmaia, 2.68, sfx=[("subida", .0, .45), ("queda", .8, .5), ("vento", 1.5, .35)]),
    S("E a irmã", A.a_acorda, 2.68, musica="07_emocional", sfx=[("heartbeat", .05, .4), ("sparkle", .4, .5), ("whoosh", .8, .4), ("risadinha", 1.7, .35)]),
    S("Feita, em parte", A.a_feita, 3.08, sfx=[("rugido", .4, .35), ("magia", 1.6, .4), ("sparkle", 2.2, .4)]),
    S("E o anão?", A.a_banquete, 4.58, sfx=[("fogo", .1, .4), ("pop", 1.3, .55), ("mordida", 2.2, .45), ("aplauso", 3.0, .35)]),
    S("Nesse labirinto", A.a_sobe, 3.70, sfx=[("whoosh", .1, .5), ("vento", 1.2, .4), ("magia", 2.6, .4)]),
    S("Descobriu qual", A.a_pergunta, 3.18, sfx=[("pop", .2, .5), ("ding", .5, .45), ("sparkle", 1.4, .4)]),
]
