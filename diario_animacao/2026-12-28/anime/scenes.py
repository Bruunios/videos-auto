from scene_base import *
from bg5 import stamp
from bg10 import say
from bg28 import contador_card, versus_card, lista_card, antes_depois_card, escritorio
from bg37 import caverna
from bg38 import slime, dragao, goblin, vila_goblins, cidade_tempest, campo_exercito

LOOK = "vivo"
AM, VM, VD, AZ, RS, LJ, RX, BR, LM = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a", "#c08aff", "#f8f4ec", "#9ae04a"


def SL(cx, cy, s=1.0, expr="feliz", coroa=False, aura=False, fechado=False):
    """o slime vivo (balança a cada quadro) — marca do Rimuru: gosma VERDE-LIMÃO com bochechas rosadas; coroa = Lorde Demônio"""
    return B(lambda t: slime(0, 160 * s, s, expr, t=t, coroa=coroa, aura=aura, olhos_fechados=fechado), cx, cy, w=int(720 * s), h=int(720 * s))


def DR(cx, cy, s=1.0, preso=True, rugindo=False):
    """Veldora NOSSO: dragão esmeralda de chifres dourados; preso = selo dourado"""
    return B(lambda t: dragao(0, 220 * s, s, t=t, preso=preso, rugindo=rugindo), cx, cy, w=int(1000 * s), h=int(1000 * s))


def GOB(cx, cy, s=1.0, evo=False, t_in=0.2):
    return propP(goblin(0, 260 * s, s, evo), cx, cy, int(560 * s), int(720 * s), "float", enter="pop", t_in=t_in)


LOBO = lambda cx, cy, s=1.0, run=0: B(lambda t: dog(0, 0, s, cor="#7a8aa0", tipo="lobo", t=t, run=run, expr="bravo"), cx, cy, w=int(520 * s), h=int(420 * s))

# fichas (iguais do início ao fim; versão NOSSA, nada do design oficial):
# Rimuru = slime VERDE-LIMÃO translúcido, olhinhos de traço, bochechas rosadas; Lorde Demônio = coroa dourada + aura lilás
# Satoru (antes) = camisa azul-clara, gravata vermelha | Veldora = dragão esmeralda, chifres dourados, selo dourado
# Goblins = pele cor de terra; evoluídos = armadura azul e capa | Shion = coque preto, roupa vinho, faixa dourada na testa
SCENES = [
    # GANCHO — o momento da virada: o homem vira gosma
    dict(at="O homem virou uma gosma.", musica="11_citypop", bg=caverna(), actors=[A("satoru_c", "apavorado", 300, 1600, 1.15, pose="scared", enter=None), SL(720, 1200, 1.25, "espanto")],
         fg=label("TENSEI SLIME", 200, 112, LM) + label("A REVIRAVOLTA", 310, 76, BR) + stamp("SPOILER", VM, 830, 1840, 80, -10),
         fg_delay=0, fg_enter=False, cam="in", flash=True, shake=True, fx="sparkle", trans="cut", sfx=[("boom", 0.0, 0.55), ("mola", 0.3, 0.4)]),
    dict(at="E depois virou rei dos monstros.", bg=cidade_tempest(), actors=[SL(540, 1150, 1.4, "feliz", coroa=True), GOB(170, 1250, 0.9, True), GOB(910, 1250, 0.9, True)],
         fg=stamp("REI!", AM, 540, 480, 170, -8), fg_delay=0.3, cam="zoom_out_fast", fx="confetti", sfx=[("fanfarra", 0.3, 0.45)]),
    dict(at="O Satoru tem", bg=escritorio(), actors=[A("satoru_c", "entediado", 420, s=1.5, pose="tired")],
         fg=label("SATORU", 330, 180, AZ) + label("versão animada do Studio Anime Flash", 1840, 36, BR), fg_delay=0.0, cam="dolly", sfx=[("pop", 0.0, 0.4)]),
    dict(at="trinta e sete anos", bg=contador_card("37", "ANOS", cor=AZ, sub="UM CARA COMUM"), actors=[A("satoru_c", "pensativo", 830, 1640, 0.9, flip=True, pose="think")], fg="", cam="in",
         sfx=[("tick", 0.0, 0.3), ("ding", 0.5, 0.4)]),
    dict(at="e trabalha num escritório em Tóquio.", bg=escritorio(), actors=[A("satoru_c", "dormindo", 540, 2050, 2.6, no_gesture=True)], fg=label("TÓQUIO", 330, 170, BR), fg_delay=0.2,
         cam="pan_r", sfx=[("telefone", 0.2, 0.3), ("ronco", 0.6, 0.3)]),
    dict(at="Um dia, ele leva uma facada", bg=rua_bairro("night"), actors=[A("satoru_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("!!!", VM, 540, 480, 180, -8), fg_delay=0.3,
         cam="punch", flash=True, shake=True, tint="red", auto_sfx=False, sfx=[("impact", 0.3, 0.45)]),
    dict(at="protegendo um colega.", bg=rua_bairro("night"), actors=[A("satoru_c", "suplicante", 400, s=1.4, pose="arms_wide"), A("rafa", "apavorado", 820, s=1.2, flip=True, pose="scared")],
         fg=label("HERÓI", 330, 180, AM), fg_delay=0.2, cam="pan_l", tint="night", auto_sfx=False, sfx=[("heartbeat", 0.0, 0.4)]),
    dict(at="Quando acorda, está numa caverna,", musica="08_treino", bg=caverna(), actors=[SL(540, 1200, 1.2, "normal", fechado=True)], fg=label("CAVERNA", 330, 160, RX), fg_delay=0.3,
         cam="up", fx="fireflies", sfx=[("bolhas", 0.0, 0.4), ("despertador", 0.5, 0.3)]),
    dict(at="sem olhos e sem braços:", bg=caverna(), actors=[SL(540, 1150, 2.0, "espanto")], fg=qm(880, 560, 240), fg_delay=0.3,
         cam="punch", shake=True, sfx=[("susto", 0.1, 0.4), ("duvida", 0.5, 0.35)]),
    dict(at="ele virou um slime.", bg=caverna(), actors=[SL(540, 1150, 1.6, "feliz")], fg=label("SLIME!", 330, 190, LM), fg_delay=0.1,
         cam="orbit", fx="confetti", sfx=[("boing", 0.0, 0.45), ("mola", 0.4, 0.35)]),
    dict(at="Mas ganhou dois poderes.", bg=lista_card("2 PODERES", ["ENGOLIR TUDO", "COPIAR", "VOZ SÁBIA"], 0, cor=LM), actors=[SL(830, 1600, 0.6, "feliz")], fg="", cam="dolly",
         sfx=[("tick", 0.0, 0.3), ("ding", 0.6, 0.4)]),
    dict(at="Engolir qualquer coisa", bg=caverna(), actors=[SL(380, 1200, 1.3, "bravo"), propP(pizza(0, 0, 1.0), 800, 1050, 360, 360, "float", enter="pop", t_in=0.1)],
         fg=stamp("NHAC!", AM, 540, 480, 160, -8), fg_delay=0.5, cam="pan_r", sfx=[("mordida", 0.5, 0.5)]),
    dict(at="e copiar o que engoliu.", bg=caverna(), actors=[SL(300, 1200, 1.0, "feliz"), SL(780, 1200, 1.0, "bravo")], fg=label("COPIA!", 330, 180, LM), fg_delay=0.2,
         cam="zoom_out_fast", fx="sparkle", sfx=[("magia", 0.0, 0.45), ("pop", 0.4, 0.35)]),
    dict(at="E uma voz sábia na cabeça", bg=caverna(False), actors=[SL(540, 1250, 1.3, "normal")], fg=say(540, 560, "RESPOSTA: SIM.", 460, 150, 52), fg_delay=0.3,
         cam="in", fx="stars", sfx=[("harpa", 0.0, 0.4), ("click", 0.4, 0.3)]),
    dict(at="que responde tudo.", bg=contador_card("100%", "RESPOSTAS", cor=RX, sub="A VOZ SABE TUDO"), actors=[SL(830, 1620, 0.55, "feliz")], fg="", cam="dolly",
         sfx=[("ding", 0.2, 0.4)]),
    dict(at="Na caverna, ele conhece o Veldora,", musica="04_misterio_taiko", bg=caverna(), actors=[DR(540, 1050, 0.85, preso=True, rugindo=True), SL(200, 1450, 0.7, "espanto")],
         fg=label("VELDORA", 1720, 140, VD), fg_delay=0.2, cam="up", shake=True, sfx=[("rugido", 0.0, 0.5), ("trovao", 0.3, 0.35)]),
    dict(at="um dragão preso", bg=caverna(), actors=[DR(540, 1050, 0.95, preso=True, rugindo=True)], fg=stamp("PRESO!", AM, 540, 1500, 130, -8), fg_delay=0.3, cam="punch",
         shake=True, sfx=[("rugido", 0.0, 0.4), ("carimbo", 0.3, 0.45)]),
    dict(at="ali há trezentos anos.", bg=contador_card("300", "ANOS PRESO", cor=VD, sub="UM SELO DOURADO"), actors=[propP(slime(0, 120, 0.5, "espanto"), 820, 1560, 300, 280, "float", enter="pop", t_in=0.5)],
         fg=stamp("UAU!", AM, 270, 1560, 90, 8), fg_delay=0.9, cam="in", sfx=[("tick", 0.0, 0.3), ("pop", 0.5, 0.35), ("timpano", 0.9, 0.4)]),
    dict(at="Os dois viram amigos", bg=caverna(), actors=[DR(700, 950, 0.85, preso=True), SL(250, 1350, 0.9, "feliz")], fg="", fg_delay=0.2,
         cam="pan_l", fx="hearts", sfx=[("risadinha", 0.2, 0.35), ("harpa", 0.5, 0.3)]),
    dict(at="e trocam nomes.", bg=caverna(), actors=[DR(760, 950, 0.8, preso=True), SL(260, 1350, 0.9, "feliz")], fg=say(300, 700, "VOCÊ É RIMURU!", 440, 150, 48), fg_delay=0.2,
         cam="pan_r", sfx=[("pop", 0.2, 0.4)]),
    dict(at="Agora ele se chama Rimuru Tempest.", bg=caverna(), actors=[SL(540, 1180, 1.6, "feliz")], fg=label("RIMURU", 330, 180, LM) + label("TEMPEST", 470, 130, BR), fg_delay=0.1,
         cam="orbit", fx="sparkle", flash=True, sfx=[("fanfarra", 0.1, 0.45)]),
    dict(at="Pra soltar o dragão,", bg=caverna(), actors=[DR(700, 950, 0.9, preso=True), SL(260, 1350, 0.9, "bravo")], fg=label("O PLANO", 1720, 120, AM), fg_delay=0.2,
         cam="dolly", sfx=[("rufo", 0.0, 0.4)]),
    dict(at="o Rimuru engole ele inteiro.", bg=caverna(), actors=[SL(540, 1150, 2.1, "bravo")], fg=stamp("NHAC!", VM, 540, 480, 170, -8), fg_delay=0.3,
         cam="punch", shake=True, flash=True, sfx=[("mordida", 0.3, 0.5), ("boom", 0.4, 0.4)]),
    dict(at="Depois, ajuda uma vila de goblins", bg=vila_goblins(), actors=[SL(540, 1350, 0.9, "feliz"), GOB(200, 1250, 0.95), GOB(880, 1250, 0.95)], fg=label("GOBLINS", 330, 170, LJ), fg_delay=0.2,
         cam="zoom_out_fast", sfx=[("passarinho", 0.0, 0.3), ("pop", 0.4, 0.35)]),
    dict(at="e descobre um segredo:", bg=vila_goblins(), actors=[SL(540, 1150, 1.7, "normal")], fg=qm(860, 560, 240), fg_delay=0.3,
         cam="in", sfx=[("rufo", 0.0, 0.4)]),
    dict(at="quando dá nome a um monstro,", bg=vila_goblins(), actors=[SL(300, 1350, 0.85, "feliz"), GOB(760, 1200, 1.2)], fg=say(320, 760, "SEU NOME É...", 400, 140, 48), fg_delay=0.2,
         cam="pan_r", sfx=[("click", 0.2, 0.35)]),
    dict(at="o monstro evolui.", bg=vila_goblins(), actors=[GOB(540, 1150, 1.6, True, 0.0)], fg=stamp("EVOLUIU!", AZ, 540, 480, 130, -8), fg_delay=0.3,
         cam="up", flash=True, fx="sparkle", sfx=[("subida", 0.0, 0.45), ("fanfarra", 0.4, 0.4)]),
    dict(at="Goblins viram guerreiros.", bg=antes_depois_card("GOBLIN", "GUERREIRO", c1="#8a8e98", c2=AZ), actors=[GOB(270, 1500, 0.6, False), GOB(810, 1480, 0.75, True)], fg="", cam="in",
         sfx=[("whoosh", 0.0, 0.4), ("ding", 0.5, 0.4)]),
    dict(at="Lobos viram gigantes.", bg=vila_goblins(), actors=[LOBO(540, 1250, 2.0, run=1)], fg=label("GIGANTES", 330, 160, AZ), fg_delay=0.2,
         cam="pan_l", shake=True, fx="speed", sfx=[("latido", 0.1, 0.45)]),
    dict(at="Juntos, eles fundam uma cidade,", bg=cidade_tempest(), actors=[SL(540, 1350, 0.9, "feliz"), GOB(200, 1250, 0.9, True), GOB(880, 1250, 0.9, True)], fg="", fg_delay=0.2,
         cam="dolly", fx="confetti", sfx=[("aplauso", 0.1, 0.4)]),
    dict(at="a Tempest.", bg=cidade_tempest(), actors=[SL(540, 1150, 1.5, "feliz")], fg=label("TEMPEST", 330, 180, "#3ac8b8"), fg_delay=0.0,
         cam="orbit", sfx=[("sino", 0.0, 0.4)]),
    # RE-GANCHO
    dict(at="Só que aí tudo vira de cabeça pra baixo.", musica="10_sombrio", bg=cidade_tempest("night"), actors=[SL(540, 1150, 2.0, "espanto")], fg=label("VIRADA!", 330, 180, VM),
         fg_delay=0.2, cam="zoom_out_fast", flash=True, shake=True, trans="glitch", sfx=[("glitch", 0.0, 0.45), ("trovao", 0.3, 0.4)]),
    dict(at="Um reino humano ataca a cidade,", bg=campo_exercito(), actors=[], fg=stamp("ATAQUE!", VM, 540, 480, 140, -8), fg_delay=0.3,
         cam="pan_r", shake=True, sfx=[("rufo", 0.0, 0.4), ("boom", 0.6, 0.45)]),
    dict(at="e a Shion, amiga dele,", bg=cidade_tempest("night"), actors=[A("shion_c", "orgulhoso", 540, s=1.6, pose="cross")], fg=label("SHION", 330, 190, "#c83a50"), fg_delay=0.0,
         cam="in", sfx=[("pop", 0.0, 0.4)]),
    dict(at="cai.", bg=cidade_tempest("night"), actors=[A("shion_c", "dormindo", 540, 1560, 1.5, anim="cai")], fg="", cam="punch", tint="gray", auto_sfx=False,
         sfx=[("heartbeat", 0.0, 0.35)]),
    dict(at="O Rimuru enfrenta um exército inteiro sozinho,", bg=campo_exercito(), actors=[SL(540, 1350, 1.2, "bravo", aura=True)], fg=label("SOZINHO", 330, 170, RX), fg_delay=0.3,
         cam="up", shake=True, fx="embers", sfx=[("rugido", 0.2, 0.35), ("impact", 0.6, 0.45)]),
    dict(at="vira um Lorde Demônio", bg=campo_exercito(), actors=[SL(540, 1150, 1.8, "bravo", coroa=True, aura=True)], fg=label("LORDE", 330, 170, RX) + label("DEMÔNIO", 470, 140, BR), fg_delay=0.2,
         cam="punch", flash=True, shake=True, sfx=[("boom", 0.0, 0.5), ("coro", 0.3, 0.4)]),
    dict(at="e traz a Shion de volta.", musica="01_emocional_piano", bg=cidade_tempest(), actors=[A("shion_c", "aliviado", 700, 1560, 1.4, anim="flutua"), SL(250, 1450, 0.8, "feliz", coroa=True)],
         fg=stamp("VOLTOU!", VD, 540, 480, 140, -8), fg_delay=0.4, cam="dolly", fx="revival", sfx=[("harpa", 0.0, 0.45), ("coro", 0.4, 0.35)]),
    dict(at="Quem você queria do seu lado:", bg=versus_card("RIMURU", "VELDORA", c1=LM, c2=VD, sub1="ENGOLE TUDO", sub2="DRAGÃO"),
         actors=[propP(slime(0, 120, 0.55), 270, 1500, 320, 300, "float", enter="pop", t_in=0.4)], fg=qm(820, 900, 220), fg_delay=0.8, cam="in",
         sfx=[("whoosh", 0.0, 0.4), ("pop", 0.4, 0.35), ("duvida", 0.8, 0.35)]),
    dict(at="Rimuru ou Veldora?", bg=caverna(), actors=[DR(720, 950, 0.75, preso=False), SL(250, 1400, 0.85, "feliz", coroa=True)], fg=label("E VOCÊ?", 330, 160, AM), fg_delay=0.1,
         cam="pan_l", sfx=[("ding", 0.1, 0.4)]),
    dict(at="Porque o homem virou", bg=escritorio(), actors=[A("satoru_c", "confuso", 540, 1560, 1.5, anim="gira")], fg="", cam="punch",
         sfx=[("tontura", 0.0, 0.4)]),
    dict(at="uma gosma.", bg=caverna(), actors=[A("satoru_c", "apavorado", 300, 1600, 1.15, pose="scared"), SL(720, 1200, 1.25, "espanto")],
         fg=label("TENSEI SLIME", 200, 112, LM), fg_delay=0.0, cam="zoom_out_fast", flash=True, sfx=[("boom", 0.0, 0.5), ("mola", 0.3, 0.35)]),
]
