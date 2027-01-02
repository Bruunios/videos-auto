"""Studio Anime Flash 02/01/2027 (manhã) — a menina que a escola evita. Estilo das técnicas (bg49/bg50). Versão NOSSA."""
from scene_base import *
import bg49 as T
import bg50 as A5
LEVE = True
LOOK = "pastel"
BR, AM, RS = "#f8f4ec", "#ffd23a", "#ff7ab0"
def S(at, fn, **kw):
    return dict(at=at, bg=T.VAZIO, actors=[T.TELA(fn)], camera=[(0, 1, 540, 960)], trans="cut", auto_sfx=False, **kw)
PERG = label("VOCÊ CONSEGUE", 250, 92, BR) + label("DESCOBRIR QUE", 350, 92, BR) + label("ANIME É ESSE?", 450, 92, AM) + label("versão animada do Studio Anime Flash", 1860, 30, BR)
SCENES = [
    S("Você consegue descobrir", A5.a_olho, musica="01_emocional_piano", fg=PERG, fg_delay=0, fg_enter=False, sfx=[("heartbeat", .05, .5), ("vento", .9, .4), ("whoosh", 1.6, .4)]),
    S("Nessa escola, ninguém", A5.a_sala_abre, sfx=[("whoosh", .1, .5), ("tick", 1.2, .35), ("duvida", 1.9, .35)]),
    S("O cabelo cobre", A5.a_turma_medo, sfx=[("swoosh_down", .45, .45), ("susto", .6, .5), ("boing", 1.1, .4), ("queda", 1.5, .35)]),
    S("Chamam ela pelo nome", A5.a_sombra, sfx=[("riser", .3, .4), ("sting", 1.25, .45), ("susto", 1.5, .4)]),
    S("Só que ela só queria", A5.a_sombra_some, sfx=[("sparkle", .1, .45), ("harpa", .8, .4), ("pop", 1.2, .35)]),
    S("No primeiro dia", A5.a_mapa, sfx=[("passos", .0, .4), ("duvida", .3, .35), ("pencil", .8, .5), ("pencil", 1.8, .4)]),
    S("Ela mostrou.", A5.a_cerejeira, sfx=[("vento", .0, .4), ("ding", .5, .45), ("whoosh", 1.55, .45)]),
    S("Hoje ele é o mais popular", A5.a_corredor, sfx=[("passos", .0, .5), ("aplauso", .5, .35), ("passos", 1.2, .45), ("pop", 2.5, .4), ("sininhos", 3.0, .4)]),
    S("Aí duas meninas", A5.a_almoco, sfx=[("swoosh_down", .1, .45), ("paper", .75, .45), ("pop", .95, .45), ("paper", 1.15, .45), ("pop", 1.4, .45)]),
    S("A brava e a vaidosa.", A5.a_duas, sfx=[("whoosh", .2, .4), ("ding", .35, .4), ("whoosh", .85, .4), ("sparkle", 1.1, .45)]),
    S("Pela primeira vez", A5.a_risos, sfx=[("risadinha", .3, .5), ("pop", .45, .4), ("pop", .95, .4), ("pop", 1.45, .4), ("risadinha", 1.7, .4)]),
    S("Mas aí nasce um boato.", A5.a_boato, musica="10_sombrio", sfx=[("pencil", .05, .55), ("pencil", .5, .5), ("paper", .95, .5), ("whoosh", 1.3, .45)]),
    S("Dizem que ela espalhou", A5.a_aviao, sfx=[("vento", .0, .45), ("whoosh", .9, .4), ("duvida", 1.6, .35)]),
    S("E a escola acha", A5.a_escola_olha, sfx=[("swoosh_down", .2, .4), ("duvida", .6, .4), ("tick", 1.2, .35), ("sting", 1.6, .4)]),
    S("Ela se afasta", A5.a_afasta, sfx=[("passos", .0, .45), ("vento", 1.2, .4), ("passos", 1.6, .4)]),
    S("No banheiro", A5.a_banheiro, sfx=[("passos", .2, .45), ("riser", 1.0, .35), ("impact", 2.1, .45), ("impact", 2.9, .45)]),
    S("Ela, que quase não fala", A5.a_olho2, sfx=[("heartbeat", .1, .5), ("vento", .4, .4), ("sting", 1.3, .45)]),
    S("Não fui eu.", A5.a_fala, sfx=[("swoosh_down", .5, .45), ("susto", .6, .35), ("harpa", 1.0, .35), ("sininhos", 2.2, .35)]),
    S("Do lado de fora", A5.a_fora, sfx=[("whoosh", .3, .5), ("heartbeat", 1.0, .4), ("chuva", 1.4, .3)]),
    S("A porta abre.", lambda t: A5.a_porta(t) if t < 3.3 else A5.a_abraco(t - 3.3), musica="07_emocional", sfx=[("impact", .0, .55), ("passos", 1.0, .5), ("swoosh_down", 1.2, .4), ("sparkle", 3.5, .45), ("harpa", 3.9, .45)]),
    S("E o garoto do caminho", A5.a_garoto, sfx=[("vento", .0, .4), ("whoosh", .4, .35), ("sininhos", 1.4, .45), ("ding", 2.2, .45)]),
    S("Descobriu qual é o anime?", A5.a_final, fg=label("QUAL É O ANIME?", 300, 110, AM), fg_delay=0, fg_enter=False, sfx=[("whoosh", .0, .5), ("ding", .5, .5), ("sparkle", 1.2, .45)]),
]
