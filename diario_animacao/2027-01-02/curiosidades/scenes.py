"""ImaginaSó 02/01/2027 (manhã) — E se você ficasse duas semanas sem internet no celular? Estilo das técnicas (bg49/bg52)."""
from scene_base import *
import bg49 as T
import bg52 as C
LEVE = True
LOOK = "quente"
def S(at, fn, **kw):
    return dict(at=at, bg=T.VAZIO, actors=[T.TELA(fn)], camera=[(0, 1, 540, 960)], trans="cut", auto_sfx=False, **kw)
SCENES = [
    S("E se você ficasse", C.c_abertura, musica="02_lofi_curioso", sfx=[("click", .1, .4), ("swoosh_down", 1.2, .35), ("pop", 3.5, .45), ("pop", 3.9, .45), ("pop", 4.3, .45), ("whoosh", 4.6, .45), ("duvida", 5.3, .4)]),
    S("Só ligação e mensagem", C.c_basico, sfx=[("paper", .1, .4), ("pop", .3, .4), ("pop", .6, .4), ("telefone", 1.3, .35)]),
    S("Parece castigo", C.c_castigo, sfx=[("sparkle", .4, .5), ("whoosh", .6, .45), ("ding", 1.9, .4), ("paper", 2.3, .35)]),
    S("Mais de quatrocentas", C.c_quatrocentas, sfx=[("whoosh", .0, .45), ("pop", .8, .35), ("pop", 1.4, .35), ("pop", 2.0, .35), ("swoosh_down", 2.8, .4)]),
    S("No primeiro dia", C.c_mao, sfx=[("tick", .2, .4), ("paper", .8, .4), ("tick", 1.4, .4), ("susto", 2.0, .4)]),
    S("Você desbloqueia a tela", C.c_desbloqueia, sfx=[("click", .7, .5), ("duvida", 1.2, .4), ("whoosh", 2.4, .4), ("miado", 2.8, .45)]),
    S("E aí acontece uma coisa", C.c_dia_maior, sfx=[("tick", .0, .45), ("tick", .5, .4), ("tick", 1.1, .35), ("sparkle", 1.5, .45), ("passarinho", 2.2, .4)]),
    S("O tempo de tela", C.c_tempo, sfx=[("click", .4, .45), ("swoosh_down", 1.3, .4), ("pop", 2.4, .35), ("ding", 3.5, .45)]),
    S("As pessoas saíram mais.", C.c_predio, sfx=[("whoosh", .0, .45), ("passos", .3, .4), ("passos", 1.0, .4), ("swoosh_down", 1.9, .45), ("risadinha", 2.7, .45)]),
    S("Fizeram exercício.", C.c_exercicio, sfx=[("passos", .0, .55), ("vento", .5, .4), ("passos", 1.5, .5), ("duvida", 1.8, .35)]),
    S("a maioria não aguentou.", C.c_desiste, musica="01_curioso_marimba", sfx=[("swoosh_down", .0, .45), ("miado", .6, .45), ("fracasso", .9, .35)]),
    S("Dos que instalaram", C.c_calendario, sfx=[("pencil", .2, .5), ("pencil", .8, .45), ("pencil", 1.4, .45), ("pencil", 2.0, .45), ("pencil", 2.6, .45)]),
    S("E quem participou", C.c_lupa, sfx=[("whoosh", .1, .45), ("duvida", .6, .4), ("ding", 1.2, .35)]),
    S("Mais de noventa", C.c_noventa, sfx=[("pop", .3, .4), ("pop", .9, .4), ("pop", 1.5, .4), ("whoosh", 2.0, .35), ("sparkle", 2.8, .45), ("aplauso", 3.6, .35)]),
    S("E a atenção melhorou", C.c_espelho, musica="07_maravilha", sfx=[("whoosh", 1.0, .4), ("magia", 1.2, .45), ("sparkle", 1.8, .45), ("risadinha", 2.8, .4)]),
    S("Depois, a internet voltou.", C.c_volta, sfx=[("pop", .1, .45), ("pop", .3, .45), ("ding", .6, .45), ("ding", .9, .4), ("ding", 1.2, .4)]),
    S("Mas o uso ficou menor", C.c_gaveta, sfx=[("paper", .0, .45), ("click", .8, .45), ("passos", 1.4, .45)]),
    S("Agora a pergunta", C.c_voce, sfx=[("whoosh", .1, .45), ("heartbeat", .6, .4), ("sparkle", 2.2, .4)]),
    S("Você aguentaria", C.c_escolha, sfx=[("tick", .3, .4), ("swoosh_down", 1.4, .4), ("ding", 2.2, .45), ("duvida", 2.8, .35)]),
]
