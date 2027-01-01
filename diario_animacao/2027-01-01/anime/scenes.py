import math
from scene_base import *
from bg5 import stamp
from bg10 import say, broken_heart
from bg28 import contador_card, versus_card
from bg38 import vassoura
from bg28 import castelo
from bg46 import (vila_igreja, torre_cerimonia, rua_pedra_noite, livro_magico, espada_negra, faisca_falha)

LOOK = "vintage"
AM, VM, VD, AZ, RS, LJ, RX, BR, AG = "#ffd23a", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ab0", "#ff8a1e", "#b07aff", "#f8f4ec", "#2ad0b0"

# fichas (versão NOSSA, iguais do início ao fim):
# garoto sem magia = garoto_semmagia_c (cabelo castanho-avermelhado espetado, regata verde-oliva, FAIXA LARANJA = marca)
# amigo gênio = amigo_genio_c (loiro-claro de franja, capa azul-marinho, CACHECOL DOURADO = marca)
# ladrão = ladrao_c (careca, bigode, óculos escuros, casaco roxo) | capitão = capitao_c (ruivo de barba, emblema laranja)
# adversário = nobre_c (lilás, branco e dourado) | cuidadora da igreja = dona_cida
# livro do amigo = capa verde-água com 4 folhas douradas | livro dele = preto surrado com 5 folhas cinza | espada = preta, fio prata
SELO = stamp("QUAL É O ANIME?", VM, 540, 1820, 62, -4)
LIV = lambda cx, cy, s=1.0, f=4, sujo=False, ab=False: B(lambda t: livro_magico(0, 0, s, t=t, folhas=f, sujo=sujo, aberto=ab), cx, cy, w=int(520 * s), h=int(560 * s))
ESP = lambda cx, cy, s=1.0, rot=0: B(lambda t: espada_negra(0, 380 * s, s, rot=rot + 4 * math.sin(t * 3), t=t), cx, cy, w=int(520 * s), h=int(1140 * s))
FAI = lambda cx, cy, s=1.0: B(lambda t: faisca_falha(0, 60 * s, s, t=t), cx, cy, w=int(260 * s), h=int(420 * s))
VAS = lambda cx, cy, s=1.0: B(lambda t: vassoura(0, 0, s, rot=-10 + 8 * math.sin(t * 4)), cx, cy, w=int(700 * s), h=int(300 * s))
CESTA = ('<g transform="translate(160,120)">'
         '<ellipse cx="0" cy="30" rx="150" ry="70" fill="#c8944a" stroke="#221c22" stroke-width="8"/>'
         '<path d="M-140,20 Q0,70 140,20" stroke="#8a5a2a" stroke-width="8" fill="none"/>'
         '<circle cx="-50" cy="-10" r="42" fill="#f0d0b0" stroke="#221c22" stroke-width="7"/><circle cx="50" cy="-10" r="42" fill="#f4dcc4" stroke="#221c22" stroke-width="7"/>'
         '<path d="M-64,-12 q6,-6 12,0 M-42,-12 q6,-6 12,0 M36,-12 q6,-6 12,0 M58,-12 q6,-6 12,0" stroke="#221c22" stroke-width="5" fill="none"/>'
         '<path d="M-90,-40 q40,-30 80,0 M10,-40 q40,-30 80,0" stroke="#8a3a22" stroke-width="10" fill="none"/>'
         '<path d="M-150,20 Q0,120 150,20 V60 Q0,140 -150,60 Z" fill="#f8f4ec" stroke="#221c22" stroke-width="7"/></g>')
BEBES = lambda cx, cy, s=1.0: B(lambda t: f'<g transform="rotate({4 * math.sin(t * 3):.1f}) scale({s}) translate(-160,-120)">{CESTA}</g>', cx, cy, w=int(360 * s), h=int(300 * s))

SCENES = [
    # GANCHO — todo mundo com magia, menos ele
    dict(at="Nesse reino,", musica="04_misterio_taiko", bg=vila_igreja(), actors=[A("nobre_c", "convencido", 190, 1300, 1.0, anim="flutua"), A("pri", "encantado", 890, 1300, 1.0, flip=True, anim="flutua"),
         A("garoto_semmagia_c", "suplicante", 540, 1560, 1.35, pose="tired")], fg=label("SEM MAGIA", 300, 140, AM) + SELO, fg_delay=0, fg_enter=False, cam="punch", flash=True, fx="sparkle", trans="cut",
         sfx=[("boom", 0.0, 0.45), ("magia", 0.2, 0.35)]),
    dict(at="todo mundo nasce com magia.", bg=vila_igreja(), actors=[A("kenji", "orgulhoso", 220, 1500, 1.1, anim="gira"), A("fe", "rindo", 540, 1500, 1.1, anim="flutua"), A("caio", "encantado", 860, 1500, 1.05, flip=True, anim="pula")],
         fg=label("MAGIA", 300, 160, RX) + label("versão animada do Studio Anime Flash", 1840, 34, BR), fg_delay=0.1, cam="pan_r", fx="sparkle", sfx=[("magia", 0.0, 0.35), ("sininhos", 0.4, 0.3)]),
    dict(at="Menos ele.", bg=vila_igreja(), actors=[A("garoto_semmagia_c", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg=stamp("ZERO", VM, 540, 520, 150, -8), fg_delay=0.2, cam="punch",
         auto_sfx=False, sfx=[("fracasso", 0.2, 0.35)]),
    dict(at="Aqui, até pra acender o fogão", bg=cozinha_retro(), actors=[A("dona_cida", "piscadinha", 540, 1500, 1.35, pose="point")], fg=label("ATÉ O", 280, 130, BR) + label("FOGÃO", 420, 150, LJ),
         fg_delay=0.1, cam="zoom_out_fast", trans="whip_v", fx="sparkle", sfx=[("fogo", 0.2, 0.35)]),
    dict(at="as pessoas usam feitiço.", bg=cozinha_retro(), actors=[A("dona_cida", "orgulhoso", 540, 2050, 2.6, no_gesture=True)], fg=say(540, 520, "PUF! FOGO!", 420, 130, 62), fg_delay=0.1, cam="in",
         fx="stars", sfx=[("magia", 0.0, 0.4), ("pop", 0.3, 0.3)]),
    # a origem
    dict(at="Dois bebês", bg=vila_igreja("night"), actors=[BEBES(540, 1280, 1.4)], fg=label("DOIS BEBÊS", 300, 140, AM), fg_delay=0.1, cam="in", tint="night", trans="zoom",
         sfx=[("sininhos", 0.0, 0.3)]),
    dict(at="são deixados na porta de uma igreja.", bg=vila_igreja("night"), actors=[A("dona_cida", "encantado", 330, 1500, 1.3, pose="arms_wide"), BEBES(760, 1380, 1.1)],
         fg=label("NA IGREJA", 300, 140, BR), fg_delay=0.2, cam="dolly", tint="night", sfx=[("sino", 0.0, 0.4)]),
    dict(at="Um cresce e vira um gênio da magia.", bg=vila_igreja(), actors=[A("amigo_genio_c", "convencido", 540, 1500, 1.5, anim="flutua")], fg=label("O GÊNIO", 300, 160, AZ), fg_delay=0.1,
         cam="up", fx="sparkle", sfx=[("magia", 0.0, 0.4), ("harpa", 0.5, 0.3)]),
    dict(at="O outro não consegue soltar nem uma faísca.", bg=vila_igreja(), actors=[A("garoto_semmagia_c", "envergonhado", 380, 1500, 1.4, pose="reach", expr2="confuso"), FAI(800, 1000, 1.2)],
         fg=label("SEM MAGIA", 300, 130, AM) + stamp("NADA!", VM, 760, 620, 100, 8), fg_delay=0.3, cam="pan_l", sfx=[("fracasso", 0.4, 0.35), ("tontura", 0.9, 0.25)]),
    dict(at="Então ele treina o corpo todo dia,", bg=contador_card("7/7", "TREINO TODO DIA", cor=LJ), actors=[A("garoto_semmagia_c", "furioso", 540, 1720, .9, pose="flex")], fg="", cam="in",
         sfx=[("tick", 0.0, 0.3), ("passos", 0.4, 0.3)]),
    dict(at="até cair de cansaço.", bg=floresta(), actors=[A("garoto_semmagia_c", "tonto", 540, 1500, 1.4, anim="cai")], fg=stamp("CANSADO", AZ, 540, 520, 120, -6), fg_delay=0.4, cam="dolly",
         shake=True, sfx=[("queda", 0.4, 0.4)]),
    # a cerimônia
    dict(at="Aos quinze anos,", bg=contador_card("15", "ANOS", cor=AG), actors=[A("garoto_semmagia_c", "encantado", 260, 1720, .7), A("amigo_genio_c", "orgulhoso", 820, 1720, .7, flip=True)], fg="",
         cam="punch", trans="flash", sfx=[("ding", 0.0, 0.35)]),
    dict(at="todo jovem recebe um livro mágico", bg=torre_cerimonia(), actors=[LIV(540, 1000, 1.3, 4), LIV(220, 700, .5, 4), LIV(880, 760, .5, 4)], fg=label("LIVRO", 280, 160, AG) + label("MÁGICO", 430, 140, BR), fg_delay=0.1, cam="in", fx="sparkle", sfx=[("magia", 0.0, 0.4)]),
    dict(at="numa cerimônia.", bg=torre_cerimonia(), actors=[A("nobre_c", "orgulhoso", 230, 1500, 1.1), LIV(540, 900, .8), A("pri", "encantado", 850, 1500, 1.05, flip=True)],
         fg=label("A CERIMÔNIA", 280, 120, AM), fg_delay=0.1, cam="orbit", fx="sparkle", sfx=[("coro", 0.0, 0.3), ("magia", 0.4, 0.35)]),
    dict(at="O amigo ganha o livro mais raro de todos,", bg=torre_cerimonia(), actors=[A("amigo_genio_c", "orgulhoso", 330, 1500, 1.4, pose="victory"), LIV(800, 1000, .9, 4)], fg=label("O AMIGO", 280, 150, AZ),
         fg_delay=0.1, cam="pan_r", fx="stars", sfx=[("fanfarra", 0.0, 0.35), ("aplauso", 0.5, 0.3)]),
    dict(at="de quatro folhas.", bg=torre_cerimonia(), actors=[LIV(540, 1000, 1.6, 4)], fg=label("4 FOLHAS", 300, 160, AM), fg_delay=0.1, cam="punch", fx="sparkle", sfx=[("sparkle", 0.0, 0.4)]),
    dict(at="E ele?", bg=torre_cerimonia(), actors=[A("garoto_semmagia_c", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg=qm(860, 700, 260), fg_delay=0.1, cam="in", sfx=[("rufo", 0.0, 0.35)]),
    dict(at="Nada.", bg=torre_cerimonia(), actors=[A("garoto_semmagia_c", "apavorado", 540, 1500, 1.4, pose="shy")], fg=stamp("NADA", VM, 540, 560, 170, -8), fg_delay=0.1, cam="zoom_out_fast",
         auto_sfx=False, shake=True, sfx=[("fracasso", 0.1, 0.45)]),
    dict(at="O salão inteiro ri dele.", bg=torre_cerimonia(), actors=[A("nobre_c", "gargalhada", 200, 1500, 1.1, pose="point"), A("kenji", "rindo", 540, 1500, 1.1), A("fe", "gargalhada", 880, 1500, 1.05, flip=True, pose="point")],
         fg=say(540, 560, "HA HA HA!", 460, 130, 64), fg_delay=0.1, cam="pan_l", sfx=[("risadinha", 0.0, 0.4), ("badumtss", 0.6, 0.25)]),
    # RE-GANCHO
    dict(at="Mas aí a história vira.", musica="10_sombrio", bg=rua_pedra_noite(), actors=[A("garoto_semmagia_c", "desconfiado", 540, 2050, 2.6, no_gesture=True)], fg=label("MAS AÍ...", 300, 160, RX),
         fg_delay=0.1, cam="punch", trans="glitch", flash=True, sfx=[("sting", 0.0, 0.45), ("trovao", 0.3, 0.3)]),
    dict(at="Naquela noite,", bg=rua_pedra_noite(), actors=[A("amigo_genio_c", "pensativo", 540, 1500, 1.3, pose="lean"), LIV(820, 1100, .6, 4)], fg=label("À NOITE", 300, 150, AZ), fg_delay=0.1,
         cam="pan_r", tint="night", fx="fireflies", sfx=[("vento", 0.0, 0.3)]),
    dict(at="um ladrão ataca o amigo", bg=rua_pedra_noite(), actors=[A("ladrao_c", "furioso", 300, 1500, 1.45, anim="corre", vel=(160, 0)), A("amigo_genio_c", "apavorado", 820, 1500, 1.25, flip=True, pose="scared")],
         fg=label("O LADRÃO", 280, 150, RX), fg_delay=0.1, cam="dolly", shake=True, sfx=[("susto", 0.0, 0.4), ("impact", 0.5, 0.35)]),
    dict(at="pra roubar o livro.", bg=rua_pedra_noite(), actors=[A("ladrao_c", "convencido", 540, 2050, 2.6, no_gesture=True), LIV(860, 800, .7, 4)], fg=stamp("ROUBO!", VM, 360, 560, 120, -8), fg_delay=0.2,
         cam="punch", sfx=[("carimbo", 0.2, 0.35), ("risadinha", 0.6, 0.3)]),
    dict(at="Ele apanha feio,", bg=rua_pedra_noite(), actors=[A("garoto_semmagia_c", "gritando", 540, 1500, 1.4, anim="cai")], fg=stamp("POW!", AM, 540, 560, 150, 8), fg_delay=0.2, cam="zoom_out_fast",
         flash=True, shake=True, sfx=[("impact", 0.1, 0.45), ("queda", 0.5, 0.35)]),
    dict(at="mas não desiste.", bg=rua_pedra_noite(), actors=[A("garoto_semmagia_c", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=label("NÃO", 280, 170, LJ) + label("DESISTE", 440, 150, BR), fg_delay=0.1,
         cam="in", sfx=[("heartbeat", 0.0, 0.4), ("timpano", 0.6, 0.3)]),
    # o livro sujo
    dict(at="E do nada surge", bg=rua_pedra_noite(), actors=[A("garoto_semmagia_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=label("DO NADA", 280, 150, AM), fg_delay=0.1, cam="punch", flash=True, sfx=[("riser", 0.0, 0.4)]),
    dict(at="um livro velho e sujo,", bg=rua_pedra_noite(), actors=[A("garoto_semmagia_c", "encantado", 300, 1500, 1.3, pose="arms_wide"), LIV(780, 950, 1.0, 5, True)],
         fg=label("VELHO E SUJO", 280, 110, BR), fg_delay=0.1, cam="orbit", fx="sparkle", sfx=[("riser", 0.0, 0.35), ("magia", 0.6, 0.4)]),
    dict(at="de cinco folhas, só pra ele.", bg=rua_pedra_noite(), actors=[LIV(540, 1000, 1.6, 5, True)], fg=label("5 FOLHAS", 300, 160, BR), fg_delay=0.1, cam="punch", flash=True,
         sfx=[("boom", 0.0, 0.4), ("sparkle", 0.4, 0.3)]),
    dict(at="De dentro sai uma espada enorme,", bg=rua_pedra_noite(), actors=[ESP(540, 1050, 1.25, 0)], fg=label("A ESPADA", 260, 150, AM), fg_delay=0.1, cam="up", shake=True, flash=True,
         sfx=[("boom", 0.0, 0.45), ("whoosh", 0.3, 0.35)]),
    dict(at="que corta qualquer magia.", bg=rua_pedra_noite(), actors=[A("garoto_semmagia_c", "orgulhoso", 360, 1500, 1.45, pose="victory"), ESP(760, 1000, .8, 25)],
         fg=stamp("CORTA MAGIA", AG, 540, 560, 100, -6), fg_delay=0.2, cam="dolly", fx="speed", sfx=[("swoosh_down", 0.1, 0.4), ("carimbo", 0.4, 0.3)]),
    # o teste
    dict(at="No teste dos cavaleiros,", musica="08_treino", bg=castelo(), actors=[A("garoto_semmagia_c", "encantado", 330, 1500, 1.2), A("nobre_c", "convencido", 760, 1500, 1.2, flip=True, pose="cross")],
         fg=label("O TESTE", 280, 160, AM), fg_delay=0.1, cam="pan_l", trans="whip_v", sfx=[("fanfarra", 0.0, 0.35)]),
    dict(at="ele nem consegue voar na vassoura.", bg=castelo(), actors=[A("amigo_genio_c", "orgulhoso", 800, 1000, 1.0, anim="flutua", flip=True), VAS(330, 1420, 1.0), A("garoto_semmagia_c", "tonto", 330, 1500, 1.2, anim="pula")],
         fg=stamp("NÃO VOA", VM, 540, 500, 110, 6), fg_delay=0.4, cam="up", sfx=[("boing", 0.2, 0.35), ("fracasso", 0.8, 0.3)]),
    dict(at="Mas parte o feitiço do adversário", bg=castelo(), actors=[A("nobre_c", "furioso", 280, 1500, 1.3, pose="reach"), A("garoto_semmagia_c", "furioso", 780, 1500, 1.3, flip=True, pose="fist_up")],
         fg=label("O ADVERSÁRIO", 280, 110, RX), fg_delay=0.1, cam="orbit", fx="sparkle", sfx=[("magia", 0.0, 0.4), ("riser", 0.4, 0.3)]),
    dict(at="com um golpe só.", bg=castelo(), actors=[ESP(540, 1000, 1.1, -40), A("nobre_c", "apavorado", 860, 1500, 1.0, flip=True, anim="panico")], fg=stamp("1 GOLPE", AM, 380, 560, 130, -8), fg_delay=0.2,
         cam="punch", flash=True, shake=True, sfx=[("swoosh_down", 0.0, 0.45), ("impact", 0.2, 0.4)]),
    # o esquadrão
    dict(at="Só um capitão aceita ele:", bg=castelo(True), actors=[A("capitao_c", "convencido", 540, 1540, 1.6, pose="hips")], fg=label("O CAPITÃO", 280, 150, LJ), fg_delay=0.1, cam="zoom_out_fast",
         trans="zoom", sfx=[("sting", 0.0, 0.35), ("passos", 0.3, 0.3)]),
    dict(at="o do esquadrão mais bagunçado do reino.", bg=sala_estar(), actors=[A("beto", "gargalhada", 200, 1500, 1.05, anim="danca"), A("capitao_c", "entediado", 540, 1500, 1.2, pose="lean"), A("rock_star", "rindo", 880, 1500, 1.05, flip=True, anim="pula")],
         fg=label("BAGUNÇA", 280, 160, RS), fg_delay=0.1, cam="pan_r", fx="confetti", sfx=[("prato", 0.0, 0.35), ("badumtss", 0.6, 0.3)]),
    # final
    dict(at="E os dois amigos juram:", musica="07_emocional", bg=vila_igreja("night"), actors=[A("garoto_semmagia_c", "orgulhoso", 330, 1500, 1.3, pose="salute"), A("amigo_genio_c", "aliviado", 760, 1500, 1.3, flip=True, pose="salute")],
         fg=label("A PROMESSA", 280, 140, AM), fg_delay=0.1, cam="dolly", fx="fireflies", sfx=[("harpa", 0.0, 0.35)]),
    dict(at="um deles vai ser", bg=contador_card("1", "SÓ UM", cor=AM), actors=[A("garoto_semmagia_c", "furioso", 260, 1720, .7), A("amigo_genio_c", "convencido", 820, 1720, .7, flip=True)], fg="", cam="punch", sfx=[("timpano", 0.0, 0.35)]),
    dict(at="o mago mais poderoso de todos.", bg=vila_igreja("night"), actors=[A("garoto_semmagia_c", "gritando", 330, 1500, 1.35, pose="victory"), A("amigo_genio_c", "convencido", 760, 1500, 1.3, flip=True, pose="fist_up")],
         fg=label("O MAIS", 280, 140, BR) + label("PODEROSO", 430, 140, AM), fg_delay=0.1, cam="up", fx="stars", sfx=[("fanfarra", 0.1, 0.4), ("timpano", 0.8, 0.3)]),
    dict(at="E aí, já sabe qual é o anime?", bg=vila_igreja(), actors=[A("garoto_semmagia_c", "pensativo", 330, 1500, 1.3, pose="think"), A("amigo_genio_c", "desconfiado", 760, 1500, 1.3, flip=True, pose="think")],
         fg=label("QUAL É", 420, 160, AM) + label("O ANIME?", 590, 150, BR) + qm(880, 980, 220), fg_delay=0.1, cam="in", fx="sparkle", sfx=[("rufo", 0.0, 0.35), ("ding", 0.8, 0.3)]),
]
