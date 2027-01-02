"""Filme em Minutos 02/01/2027 (manhã) — a arena com a parede invisível. Estilo das técnicas (bg49/bg51). Versão NOSSA."""
from scene_base import *
import bg49 as T
import bg51 as F
LEVE = True
LOOK = "vivo"
BR, AM = "#f8f4ec", "#ffd23a"
def S(at, fn, **kw):
    return dict(at=at, bg=T.VAZIO, actors=[T.TELA(fn)], camera=[(0, 1, 540, 960)], trans="cut", auto_sfx=False, **kw)
PERG = label("VOCÊ CONSEGUE", 250, 92, BR) + label("DESCOBRIR QUE", 350, 92, BR) + label("FILME É ESSE?", 450, 92, AM) + label("versão animada do Filme em Minutos", 1860, 30, BR)
SCENES = [
    S("Você consegue descobrir", F.f_machado, musica="01_suspense_pulsante", fg=PERG, fg_delay=0, fg_enter=False, sfx=[("sting", .05, .5), ("whoosh", .9, .45), ("vento", 1.4, .35)]),
    S("Nessa arena, só um", F.f_arena_cima, sfx=[("swoosh_down", .0, .45), ("pop", .5, .35), ("pop", .9, .35), ("pop", 1.3, .35), ("tick", 2.2, .4)]),
    S("Ele tem dezesseis anos", F.f_garoto, sfx=[("heartbeat", .0, .45), ("whoosh", 1.0, .45), ("vento", 1.6, .3)]),
    S("Ela tem dois machados.", F.f_rival, sfx=[("sting", .1, .45), ("whoosh", .4, .4), ("impact", .9, .4)]),
    S("Esse ano, em vez", F.f_fila, sfx=[("passos", .2, .4), ("pop", .6, .35), ("pop", 1.2, .35), ("passos", 1.7, .45), ("pop", 2.2, .4), ("pop", 2.8, .4)]),
    S("E ele nem foi sorteado.", F.f_sorteio, sfx=[("swoosh_down", .0, .45), ("paper", .45, .55), ("tick", .9, .4)]),
    S("Entrou no lugar", F.f_fuga, sfx=[("passos", .0, .5), ("impact", .78, .45), ("timpano", 1.1, .4), ("swoosh_down", 2.0, .4)]),
    S("A arena parece um paraíso", F.f_paraiso, sfx=[("harpa", .2, .45), ("passarinho", .8, .45), ("passos", 1.2, .35), ("sininhos", 2.2, .4), ("passos", 3.0, .35)]),
    S("Só que a água é veneno.", F.f_veneno, musica="06_tensao", sfx=[("splash", .2, .45), ("bolhas", .6, .45), ("sting", 1.4, .4), ("swoosh_down", 1.6, .4)]),
    S("Pássaros mataram", F.f_passaros, sfx=[("vento", .0, .45), ("passarinho", .3, .4), ("susto", 1.2, .45), ("queda", 1.5, .35)]),
    S("Mas antes disso", F.f_segredo, sfx=[("swoosh_down", .1, .45), ("riser", .9, .35), ("ding", 1.6, .4)]),
    S("A arena tem fim.", F.f_muro, sfx=[("passos", .0, .35), ("magia", .6, .5), ("sparkle", 1.0, .45)]),
    S("E tudo que bate nela", F.f_pedra, sfx=[("whoosh", .1, .45), ("ding", .6, .55), ("boing", .65, .4), ("pop", 1.25, .35)]),
    S("Ele corre, com ela atrás", F.f_corre, musica="03_aventura_epica", sfx=[("passos", .0, .6), ("vento", .3, .4), ("passos", 1.2, .55), ("whoosh", 1.9, .4)]),
    S("Ela ergue o machado.", F.f_borda, sfx=[("swoosh_down", .1, .45), ("sting", .45, .45), ("heartbeat", 1.4, .5)]),
    S("O machado voa.", F.f_voa, sfx=[("whoosh", .0, .55), ("whoosh", .5, .45), ("queda", 1.05, .4)]),
    S("O machado bate", F.f_volta, sfx=[("ding", .35, .6), ("impact", .4, .5), ("whoosh", .5, .5), ("timpano", 1.2, .45)]),
    S("Ele venceu.", F.f_presidente, musica="10_triste", sfx=[("aplauso", .0, .4), ("sting", 1.0, .4), ("paper", 1.3, .5)]),
    S("Em casa, a mãe", F.f_casa, sfx=[("passos", .0, .5), ("fogo", .2, .45), ("heartbeat", 1.3, .4)]),
    S("E a namorada come", F.f_docinhos, sfx=[("pop", .4, .4), ("mordida", 1.0, .5), ("sting", 1.3, .4), ("queda", 2.3, .35)]),
    S("Anos depois", F.f_anos, sfx=[("harpa", .2, .4), ("sparkle", .6, .35), ("whoosh", 2.0, .45), ("aplauso", 2.6, .45), ("fanfarra", 3.2, .35)]),
    S("Tudo que bate, volta.", F.f_final, fg=label("QUAL É O FILME?", 300, 110, AM), fg_delay=1.8, fg_enter=False, sfx=[("whoosh", .1, .45), ("ding", .5, .55), ("boing", .55, .4), ("sparkle", 1.9, .45)]),
]
