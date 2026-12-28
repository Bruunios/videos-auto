from scene_base import *
from bg5 import stamp
from bg10 import say, icon_angry
from bg28 import contador_card, versus_card, mito_verdade_card, lista_card, antes_depois_card, castelo
from bg30 import porta_casa
from bg37 import coluna_cinza
from bg38 import (varinha, vassoura, pedra_brilho, carta, cao_tres, rosto_nuca, armario_escada, salao_magico, campo_voo,
                  sala_planta, xadrez_gigante, sala_espelho, peca_xadrez)

LOOK = "frio"
AM, VM, VD, AZ, RS, LJ, RX, BR = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f28a2a", "#c08aff", "#f8f4ec"


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


VAR = lambda cx, cy, s=1.0, t=0.2: pr(varinha(0, 140, s, -20), cx, cy, int(300 * s), int(420 * s), t)
VAS = lambda cx, cy, s=1.0, t=0.2: pr(vassoura(0, 0, s, -8), cx, cy, int(700 * s), int(260 * s), t)
PEDRA = lambda cx, cy, s=1.0, t=0.2: pr(pedra_brilho(0, 0, s), cx, cy, int(360 * s), int(360 * s), t)
CARTA = lambda cx, cy, s=1.0, t=0.2: pr(carta(0, 0, s), cx, cy, int(420 * s), int(300 * s), t)
CAO = lambda cx, cy, s=1.0, t=0.2, bravo=True: pr(cao_tres(0, 60, s, bravo), cx, cy, int(760 * s), int(700 * s), t)
ROSTO = lambda cx, cy, s=1.0, t=0.2: pr(rosto_nuca(0, 0, s), cx, cy, int(420 * s), int(420 * s), t)
PECA = lambda cx, cy, s=1.0, t=0.2, tipo="peao", c="#2a2632": pr(peca_xadrez(0, 150, s, c, tipo), cx, cy, int(240 * s), int(340 * s), t)
CINZA = lambda cx, cy, s=1.0, t=0.2: pr(coluna_cinza(0, 200, s), cx, cy, int(420 * s), int(520 * s), t)
BOLO = lambda cx, cy, s=1.0, t=0.2: pr(bolo(0, 0, s), cx, cy, int(360 * s), int(360 * s), t)

# fichas (iguais do início ao fim; versão NOSSA, nada do design oficial):
# Harry = cabelo castanho bagunçado, moletom verde-azulado, CACHECOL LARANJA (a marca dele) — sem óculos nem cicatriz
# Rony = cabelo loiro-escuro raspado, sardas, suéter mostarda | Hermione = tranças pretas, suéter roxo, brincos
# Snape = cabelo grisalho, capa ameixa | Quirrell = TURBANTE OCRE com pedrinha verde, roupa oliva (marca dele)
# Hagrid = gigante de barba grisalha, casaco verde | rosto escondido = lilás pálido de olhos vermelhos
SCENES = [
    # GANCHO — o momento da virada: o rosto na nuca do professor medroso
    dict(at="O professor medroso", musica="07_investigacao", bg=sala_espelho(), actors=[ROSTO(700, 760, 1.15, 0.0), A("quirrell_sem_c", "evil", 700, 1560, 1.5, pose="arms_wide", enter=None), A("harry_c", "apavorado", 230, 1600, 1.2, anim="panico"), PEDRA(230, 1000, 0.5, 0.0)],
         fg=label("HARRY POTTER", 200, 112, AM) + label("A REVIRAVOLTA", 310, 76, BR) + stamp("SPOILER", VM, 830, 1840, 80, -10),
         fg_delay=0, fg_enter=False, cam="in", flash=True, shake=True, fx="sparkle", trans="cut", sfx=[("boom", 0.0, 0.55), ("sting", 0.2, 0.4)]),
    dict(at="era o vilão.", bg=sala_espelho(), actors=[A("quirrell_c", "evil", 540, 2050, 2.6, no_gesture=True)], fg=stamp("VILÃO!", VM, 540, 480, 150, -8), fg_delay=0.2,
         cam="punch", shake=True, tint="red", sfx=[("carimbo", 0.2, 0.45)]),
    dict(at="E ninguém desconfiou.", bg=salao_magico(), actors=[A("harry_c", "surprised", 230, s=1.15, pose="scared"), A("rony_c", "confuso", 540, s=1.15, pose="shrug"), A("hermione_c", "pensativo", 850, s=1.15, flip=True, pose="think")],
         fg=label("NINGUÉM", 330, 130, BR) + label("SABIA", 470, 130, AM), fg_delay=0.1, cam="zoom_out_fast", sfx=[("duvida", 0.1, 0.4), ("pop", 0.5, 0.3)]),
    dict(at="O Harry é um menino órfão", bg=armario_escada(), actors=[A("harry_c", "sad", 420, s=1.5, pose="tired")],
         fg=label("HARRY", 330, 190, LJ) + label("versão animada do Filme em Minutos", 1840, 36, BR), fg_delay=0.0, cam="dolly", sfx=[("pop", 0.0, 0.4)]),
    dict(at="que dorme embaixo da escada.", bg=armario_escada(), actors=[A("harry_c", "entediado", 540, 2050, 2.6, no_gesture=True, expr2="sad")], fg=stamp("QUARTO?", VM, 540, 480, 120, -8), fg_delay=0.3,
         cam="punch", fx="dust", sfx=[("carimbo", 0.3, 0.45)]),
    dict(at="No aniversário de onze anos,", bg=contador_card("11", "ANOS", cor=LJ, sub="ANIVERSÁRIO"), actors=[BOLO(820, 1520, 0.9, 0.2)], fg="", cam="in",
         fx="confetti", sfx=[("tick", 0.0, 0.3), ("ding", 0.4, 0.4)]),
    dict(at="um gigante chamado Hagrid", bg=porta_casa(aberta=True, night=True), actors=[A("hagrid_c", "orgulhoso", 540, 1700, 2.1, pose="hips")], fg=label("HAGRID", 330, 180, VD), fg_delay=0.1,
         cam="up", shake=True, sfx=[("boom", 0.0, 0.5), ("passos", 0.3, 0.4)]),
    dict(at="derruba a porta", bg=porta_casa(aberta=True, night=True), actors=[A("hagrid_c", "gritando", 540, 1600, 1.8, anim="pula")], fg=stamp("BAM!", VM, 540, 480, 170, -10), fg_delay=0.2,
         cam="punch", shake=True, flash=True, sfx=[("impact", 0.1, 0.5), ("queda", 0.3, 0.4)]),
    dict(at="e avisa: você é um bruxo.", bg=armario_escada(), actors=[A("hagrid_c", "rindo", 300, 1650, 1.6, pose="point"), A("harry_c", "encantado", 800, s=1.3, flip=True, pose="both_up"), CARTA(800, 820, 0.8, 0.5)],
         fg=say(380, 560, "VOCÊ É UM BRUXO!", 470, 150, 46), fg_delay=0.3, cam="pan_r", fx="sparkle", sfx=[("magia", 0.4, 0.45), ("paper", 0.6, 0.35)]),
    dict(at="Na escola de magia,", bg=castelo(night=True), actors=[A("harry_c", "encantado", 540, 1560, 1.5, anim="flutua")], fg=label("ESCOLA", 330, 150, AM) + label("DE MAGIA", 470, 120, BR), fg_delay=0.1,
         cam="orbit", fx="stars", sfx=[("harpa", 0.0, 0.4), ("sininhos", 0.5, 0.3)]),
    dict(at="o Harry ganha dois amigos,", musica="03_aventura_epica", bg=salao_magico(), actors=[A("rony_c", "rindo", 260, s=1.3, pose="wave"), A("harry_c", "happy", 540, s=1.35, pose="arms_wide"), A("hermione_c", "orgulhoso", 820, s=1.3, flip=True, pose="hips")],
         fg="", cam="pan_l", fx="hearts", sfx=[("aplauso", 0.2, 0.3)]),
    dict(at="o Rony", bg=salao_magico(), actors=[A("rony_c", "gargalhada", 540, 2050, 2.6, no_gesture=True)], fg=label("RONY", 330, 190, AM), fg_delay=0.0,
         cam="punch", sfx=[("pop", 0.0, 0.4)]),
    dict(at="e a Hermione.", bg=salao_magico(), actors=[A("hermione_c", "convencido", 540, s=1.7, pose="count")], fg=label("HERMIONE", 330, 160, RX), fg_delay=0.0,
         cam="dolly", sfx=[("pop", 0.0, 0.4), ("ding", 0.4, 0.3)]),
    dict(at="E um inimigo:", bg=salao_magico(), actors=[A("harry_c", "desconfiado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("INIMIGO", VM, 540, 480, 140, -8), fg_delay=0.2,
         cam="in", tint="red", sfx=[("sting", 0.0, 0.4)]),
    dict(at="o professor Snape,", bg=castelo(night=True), actors=[A("snape_c", "desconfiado", 540, s=1.7, pose="cross")], fg=label("SNAPE", 330, 190, RX), fg_delay=0.0,
         cam="up", tint="blue", sfx=[("vento", 0.0, 0.35), ("pizz", 0.3, 0.35)]),
    dict(at="que olha pra ele com raiva.", bg=castelo(night=True), actors=[A("snape_c", "furioso", 540, 2050, 2.6, no_gesture=True), P(f'<g transform="translate(110,110)">{icon_angry(0, 0, 1.4)}</g>', 820, 600, 220, 220, "float", enter="pop", t_in=0.4)],
         fg="", cam="punch", shake=True, sfx=[("rugido", 0.3, 0.3), ("impact", 0.4, 0.35)]),
    dict(at="Os três descobrem", bg=castelo(night=True), actors=[A("rony_c", "apavorado", 260, 1560, 1.2, anim="panico"), A("harry_c", "surprised", 540, s=1.25, pose="scared"), A("hermione_c", "apavorado", 820, s=1.2, flip=True, pose="head_hold")],
         fg=qm(540, 520, 260), fg_delay=0.3, cam="pan_r", sfx=[("susto", 0.2, 0.4)]),
    dict(at="que um cachorro de três cabeças", bg=castelo(night=True), actors=[CAO(540, 1050, 1.25, 0.0)], fg=label("3 CABEÇAS!", 330, 140, VM), fg_delay=0.3,
         cam="zoom_out_fast", shake=True, flash=True, sfx=[("latido", 0.0, 0.5), ("rugido", 0.3, 0.45)]),
    dict(at="guarda um segredo:", bg=castelo(night=True), actors=[CAO(540, 1000, 1.35, 0.0)], fg=qm(880, 520, 240), fg_delay=0.4,
         cam="in", tint="blue", sfx=[("latido", 0.2, 0.35), ("rufo", 0.5, 0.35)]),
    dict(at="a Pedra Filosofal,", bg=sala_espelho(), actors=[PEDRA(540, 950, 1.6, 0.0)], fg=label("PEDRA", 330, 160, VM) + label("FILOSOFAL", 470, 120, BR), fg_delay=0.2,
         cam="orbit", fx="sparkle", flash=True, sfx=[("magia", 0.0, 0.5), ("coro", 0.2, 0.35)]),
    dict(at="que dá vida eterna.", bg=contador_card("∞", "VIDA ETERNA", cor=VM, sub="QUEM TEM, NÃO MORRE"), actors=[PEDRA(300, 1560, 0.6, 0.1), PEDRA(780, 1560, 0.6, 0.6)], fg=stamp("PRA SEMPRE", VM, 540, 1250, 90, -8), fg_delay=0.9, cam="dolly",
         sfx=[("sparkle", 0.1, 0.4), ("pop", 0.6, 0.35), ("carimbo", 0.9, 0.4)]),
    dict(at="Num jogo de quadribol,", bg=campo_voo(), actors=[A("harry_c", "orgulhoso", 540, 1300, 1.3, anim="flutua", vel=(-60, 0)), VAS(540, 1360, 1.0, 0.0)], fg=label("QUADRIBOL", 330, 140, AM), fg_delay=0.1,
         cam="pan_l", fx="speed", sfx=[("apito", 0.0, 0.4), ("aplauso", 0.3, 0.3)]),
    dict(at="a vassoura do Harry enlouquece.", bg=campo_voo(), actors=[A("harry_c", "gritando", 540, 1300, 1.3, anim="gira"), VAS(540, 1360, 1.0, 0.0)], fg=stamp("SOCORRO!", VM, 540, 480, 130, -8), fg_delay=0.3,
         cam="orbit", shake=True, sfx=[("tontura", 0.0, 0.45), ("susto", 0.4, 0.35)]),
    dict(at="A Hermione vê o Snape murmurando.", bg=campo_voo(), actors=[A("hermione_c", "desconfiado", 280, s=1.4, pose="point"), A("snape_c", "pensativo", 820, 1500, 1.0, flip=True)],
         fg=say(820, 700, "mmm... mmm...", 340, 130, 46), fg_delay=0.4, cam="pan_r", sfx=[("pizz", 0.2, 0.35), ("duvida", 0.6, 0.3)]),
    dict(at="Pronto: é ele.", bg=castelo(night=True), actors=[A("snape_c", "evil", 540, 2050, 2.6, no_gesture=True)], fg=stamp("É ELE!", VM, 540, 480, 160, -10), fg_delay=0.2,
         cam="punch", shake=True, tint="red", sfx=[("carimbo", 0.2, 0.5)]),
    # RE-GANCHO
    dict(at="Aí vem a parte que ninguém esperava.", musica="11_terror", bg=sala_planta(), actors=[A("harry_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=label("PERA AÍ...", 330, 150, AM),
         fg_delay=0.2, cam="zoom_out_fast", flash=True, trans="glitch", sfx=[("glitch", 0.0, 0.45), ("heartbeat", 0.3, 0.4)]),
    dict(at="Os três descem por um alçapão,", bg=sala_planta(), actors=[A("harry_c", "gritando", 540, 1300, 1.2, anim="cai"), A("rony_c", "apavorado", 260, 1200, 1.0, anim="cai"), A("hermione_c", "gritando", 820, 1250, 1.0, anim="cai")],
         fg=label("ALÇAPÃO", 1700, 120, VD), fg_delay=0.3, cam="up", sfx=[("swoosh_down", 0.0, 0.45), ("queda", 0.6, 0.4)]),
    dict(at="passam por uma planta", bg=sala_planta(), actors=[A("rony_c", "suplicante", 330, s=1.35, pose="head_hold"), A("hermione_c", "furioso", 780, s=1.35, flip=True, pose="arms_wide")],
         fg=stamp("SOLTA!", VD, 540, 480, 130, -8), fg_delay=0.3, cam="pan_l", fx="leaves", sfx=[("vento", 0.0, 0.35), ("mola", 0.4, 0.35)]),
    dict(at="e por um xadrez gigante,", bg=xadrez_gigante(), actors=[PECA(300, 1250, 1.4, 0.0, "cavalo", "#f4f0e4"), A("rony_c", "convencido", 680, s=1.35, pose="point_up")], fg=label("XADREZ", 330, 170, BR), fg_delay=0.2,
         cam="dolly", sfx=[("click", 0.0, 0.4), ("timpano", 0.3, 0.4)]),
    dict(at="onde o Rony se sacrifica.", bg=xadrez_gigante(), actors=[A("rony_c", "tonto", 540, 1560, 1.5, anim="cai"), PECA(860, 1250, 1.3, 0.2, "rei")], fg=stamp("XEQUE!", VM, 540, 480, 150, -8), fg_delay=0.4,
         cam="punch", shake=True, auto_sfx=False, sfx=[("impact", 0.2, 0.45), ("queda", 0.5, 0.35)]),
    dict(at="O Harry chega sozinho.", bg=sala_espelho(), actors=[A("harry_c", "pensativo", 540, 1560, 1.5, anim="corre", vel=(-90, 0))], fg=label("SOZINHO", 330, 160, LJ), fg_delay=0.2,
         cam="pan_r", tint="blue", sfx=[("passos", 0.0, 0.45)]),
    dict(at="E quem está lá não é o Snape.", bg=mito_verdade_card("O vilão é o Snape", False), actors=[A("harry_c", "surprised", 830, 1640, 0.9, flip=True, pose="scared")], fg="", cam="in",
         sfx=[("rufo", 0.0, 0.4), ("carimbo", 0.8, 0.45)]),
    dict(at="É o Quirrell,", bg=sala_espelho(), actors=[A("quirrell_c", "evil", 540, s=1.7, pose="hips")], fg=label("QUIRRELL", 330, 170, AM), fg_delay=0.0,
         cam="zoom_out_fast", flash=True, shake=True, sfx=[("boom", 0.0, 0.5), ("trovao", 0.2, 0.35)]),
    dict(at="o professor gago e medroso.", bg=salao_magico(), actors=[A("quirrell_c", "envergonhado", 540, 2050, 2.6, no_gesture=True)], fg=say(780, 600, "O-o-oi...", 320, 140, 60), fg_delay=0.2,
         cam="punch", sfx=[("risadinha", 0.3, 0.3)]),
    dict(at="Ele tira o turbante.", bg=sala_espelho(), actors=[A("quirrell_sem_c", "convencido", 540, 1560, 1.6, anim="gira")], fg=stamp("TURBANTE", LJ, 540, 480, 110, -8), fg_delay=0.3,
         cam="orbit", sfx=[("whoosh", 0.0, 0.45), ("swoosh_down", 0.4, 0.35)]),
    dict(at="Na nuca dele, tem um rosto:", bg=sala_espelho(), actors=[A("quirrell_sem_c", "evil", 330, 1600, 1.4, flip=True, pose="cross"), ROSTO(760, 820, 1.2, 0.3)], fg="",
         cam="pan_l", shake=True, tint="night", sfx=[("sting", 0.3, 0.5), ("heartbeat", 0.5, 0.35)]),
    dict(at="Voldemort.", bg=sala_espelho(), actors=[ROSTO(540, 950, 1.9, 0.0)], fg=label("VOLDEMORT", 330, 150, VM), fg_delay=0.0,
         cam="punch", flash=True, shake=True, sfx=[("trovao", 0.0, 0.5), ("boom", 0.1, 0.4)]),
    dict(at="O Snape estava protegendo o Harry.", musica="08_heroico", bg=antes_depois_card("VILÃO?", "PROTETOR", c1=VM, c2=VD), actors=[A("snape_c", "orgulhoso", 760, 1640, 0.9, flip=True, pose="cross")], fg="",
         cam="in", sfx=[("harpa", 0.0, 0.4), ("ding", 0.6, 0.4)]),
    dict(at="E quando o Quirrell encosta no garoto,", bg=sala_espelho(), actors=[A("quirrell_sem_c", "furioso", 330, s=1.35, pose="reach"), A("harry_c", "furioso", 780, s=1.3, flip=True, pose="fist_up"), PEDRA(780, 1000, 0.6, 0.2)],
         fg=label("ENCOSTOU", 330, 150, AM), fg_delay=0.3, cam="pan_r", shake=True, fx="sparkle", sfx=[("magia", 0.0, 0.45), ("impact", 0.5, 0.4)]),
    dict(at="vira pó.", bg=sala_espelho(), actors=[CINZA(400, 1100, 1.2, 0.0), A("harry_c", "aliviado", 800, s=1.3, flip=True, pose="tired")], fg=stamp("PÓ!", AM, 400, 480, 170, -8), fg_delay=0.2,
         cam="zoom_out_fast", flash=True, fx="dust", sfx=[("prato", 0.0, 0.45), ("vento", 0.3, 0.35)]),
    dict(at="Você confiaria no Snape", bg=versus_card("SNAPE", "QUIRRELL", c1=RX, c2=LJ, sub1="O BRAVO", sub2="O MEDROSO"), fg="", cam="in",
         sfx=[("whoosh", 0.0, 0.4), ("pop", 0.6, 0.35)]),
    dict(at="ou no Quirrell?", bg=salao_magico(), actors=[A("snape_c", "desconfiado", 300, s=1.35, pose="cross"), A("quirrell_c", "piscadinha", 780, s=1.35, flip=True, pose="wave")],
         fg=label("E VOCÊ?", 330, 160, AM), fg_delay=0.1, cam="pan_l", sfx=[("ding", 0.1, 0.4)]),
    dict(at="Porque o professor medroso", bg=salao_magico(), actors=[A("quirrell_c", "envergonhado", 540, 2050, 2.6, no_gesture=True, expr2="evil")], fg="", cam="punch",
         sfx=[("pizz", 0.0, 0.4), ("sting", 0.6, 0.35)]),
    dict(at="era o vilão.", bg=sala_espelho(), actors=[ROSTO(700, 760, 1.15, 0.0), A("quirrell_sem_c", "evil", 700, 1560, 1.5, pose="arms_wide"), A("harry_c", "apavorado", 230, 1600, 1.2, anim="panico")],
         fg=label("HARRY POTTER", 200, 112, AM), fg_delay=0.0, cam="zoom_out_fast", flash=True, sfx=[("boom", 0.0, 0.5)]),
]
