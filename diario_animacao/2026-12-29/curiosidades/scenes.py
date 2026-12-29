from scene_base import *
from bg5 import stamp
from bg10 import say
from bg28 import contador_card, versus_card, mito_verdade_card, timeline_card, escritorio
from bg40 import (bola_fogo, estilhacos, meteorito_ferro, telescopio, avenida_sp, cidade_neve_rastro, cratera_vista,
                  museu_meteorito, observatorio)

LOOK = "quente"
AM, VM, VD, AZ, RS, LJ, RX, BR = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f28a2a", "#c08aff", "#f8f4ec"


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


FOGO = lambda cx, cy, s=1.0, vx=300, vy=180: B(lambda t: bola_fogo(-200 + vx * t, -120 + vy * t, s, t=t), cx, cy, w=1300, h=1100)
VIDRO = lambda cx, cy, s=1.0, seed=3: B(lambda t: estilhacos(0, 0, s, t=t, seed=seed), cx, cy, w=1000, h=1000)
PEDRA = lambda cx, cy, s=1.0, t=0.2: pr(meteorito_ferro(0, 0, s), cx, cy, int(600 * s), int(360 * s), t)
TEL = lambda cx, cy, s=1.0, t=0.2: pr(telescopio(0, 0, s), cx, cy, int(360 * s), int(560 * s), t)

# fichas: Lucas do Telescópio = cachos pretos, óculos, camisa azul (marca: o telescópio) | Sergei = gorro azul, cachecol
# branco, casaco vermelho | Pri, Gui, Vovó Lu, Seu Tonho = elenco fixo do canal
SCENES = [
    # GANCHO — a consequência já acontecendo: bola de fogo sobre a avenida
    dict(at="Uma bola de fogo", musica="08_espaco", bg=avenida_sp("day", fogo=True), actors=[FOGO(560, 820, 1.7, 160, 100), A("lucas_tel_c", "apavorado", 250, 1500, 1.25, pose="point_up")],
         fg=label("E SE...?", 330, 150, AM) + label("UM METEORO", 460, 100, BR) + label("CAÍSSE EM SP", 570, 90, BR), fg_delay=0, fg_enter=False, cam="punch", flash=True, shake=True, trans="cut",
         sfx=[("boom", 0.0, 0.5), ("fogo", 0.1, 0.4)]),
    dict(at="cruzou o céu da Avenida Paulista.", bg=avenida_sp("day", fogo=True), actors=[FOGO(540, 650, 0.8, 520, 260), B(lambda t: car_p(-400 + t * 520, 0, 1.2, giro=t * 600), 540, 1440, w=1300, h=400)],
         fg=label("AV. PAULISTA", 330, 110, BR), fg_delay=0.1, cam="pan_r", fx="embers", sfx=[("whoosh", 0.0, 0.5), ("buzina", 0.5, 0.3)]),
    dict(at="E o estrondo ainda nem chegou.", bg=avenida_sp("day", fogo=True), actors=[A("lucas_tel_c", "surprised", 540, 2050, 2.6, no_gesture=True)], fg=label("SILÊNCIO...", 330, 120, AZ), fg_delay=0.3,
         cam="in", sfx=[("heartbeat", 0.2, 0.4)]),
    dict(at="É uma hipótese,", bg=observatorio(), actors=[A("lucas_tel_c", "pensativo", 300, s=1.35, pose="think"), TEL(780, 1250, 1.0, 0.2)],
         fg=stamp("HIPÓTESE", AZ, 540, 480, 120, -8) + label("versão animada do ImaginaSó", 1840, 36, BR), fg_delay=0.3, cam="dolly", sfx=[("carimbo", 0.3, 0.45)]),
    dict(at="mas já aconteceu de verdade.", bg=mito_verdade_card("Já aconteceu", True), actors=[A("lucas_tel_c", "orgulhoso", 830, 1640, 0.9, flip=True, pose="point")], fg="", cam="in",
         sfx=[("rufo", 0.0, 0.35), ("carimbo", 0.8, 0.45)]),
    dict(at="Em dois mil e treze,", bg=contador_card("2013", "RÚSSIA", cor=AZ, sub="15 DE FEVEREIRO"), actors=[], fg="", cam="zoom_out_fast", trans="whip_v",
         sfx=[("tick", 0.0, 0.3), ("ding", 0.5, 0.35)]),
    dict(at="uma pedra do tamanho de um prédio", bg=cidade_neve_rastro(), actors=[PEDRA(540, 760, 1.3, 0.1)], fg=label("UM PRÉDIO", 330, 140, AM), fg_delay=0.3,
         cam="up", fx="snow", sfx=[("rugido", 0.0, 0.3), ("pop", 0.3, 0.35)]),
    dict(at="explodiu no céu de Tcheliabinsk, na Rússia.", bg=cidade_neve_rastro(), actors=[A("sergei_c", "apavorado", 540, s=1.6, pose="head_hold")],
         fg=label("SERGEI", 330, 170, AZ) + label("RÚSSIA", 470, 110, BR), fg_delay=0.1, cam="orbit", flash=True, shake=True, fx="snow", sfx=[("boom", 0.0, 0.55), ("trovao", 0.3, 0.35)]),
    dict(at="O estrago veio do estrondo:", bg=cidade_neve_rastro(), actors=[A("sergei_c", "tonto", 540, 2050, 2.6, no_gesture=True)], fg=stamp("BUUUM!", VM, 540, 480, 160, -8), fg_delay=0.2,
         cam="punch", shake=True, sfx=[("impact", 0.2, 0.5)]),
    dict(at="janelas estouraram,", bg=cidade_neve_rastro(), actors=[VIDRO(540, 800, 1.2, 4)], fg=stamp("CRASH!", AZ, 540, 480, 150, -8), fg_delay=0.1,
         cam="zoom_out_fast", shake=True, sfx=[("prato", 0.0, 0.5), ("queda", 0.3, 0.3)]),
    dict(at="e cerca de mil e quinhentas pessoas", bg=contador_card("1.500", "FERIDOS", cor=VM, sub="QUASE TODOS POR VIDRO"), actors=[VIDRO(540, 1560, 0.6, 13), A("sergei_c", "apavorado", 880, 1780, 0.6, anim="panico")], fg=stamp("VIDRO!", AZ, 540, 470, 110, -8), fg_delay=0.9, cam="in",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.4, 0.3), ("ding", 0.8, 0.35)]),
    dict(at="se machucaram com vidro.", bg=cidade_neve_rastro(), actors=[A("sergei_c", "sad", 540, s=1.6, pose="tired", bandage=True)], fg=label("AI!", 330, 190, VM), fg_delay=0.3,
         cam="dolly", auto_sfx=False, sfx=[("fracasso", 0.2, 0.3)]),
    dict(at="Imagina isso em São Paulo,", bg=avenida_sp("day"), actors=[A("pri", "happy", 300, s=1.35, pose="walk"), A("gui", "rindo", 780, s=1.35, flip=True, pose="wave")],
         fg=label("EM SP", 330, 190, AM), fg_delay=0.1, cam="pan_l", sfx=[("buzina", 0.0, 0.3), ("passarinho", 0.4, 0.25)]),
    dict(at="lotada de prédios espelhados.", bg=avenida_sp("day"), actors=[], fg=label("VIDRO", 330, 180, AZ) + label("POR TODO LADO", 470, 90, BR), fg_delay=0.2,
         cam="up", fx="sparkle", sfx=[("sininhos", 0.0, 0.35), ("pop", 0.2, 0.3)]),
    dict(at="Primeiro, o clarão,", bg=avenida_sp("day", fogo=True), actors=[A("pri", "apavorado", 300, s=1.35, pose="head_hold"), A("gui", "gritando", 780, s=1.35, flip=True, pose="scared")],
         fg=label("CLARÃO!", 330, 170, AM), fg_delay=0.1, cam="zoom_out_fast", flash=True, tint="red", sfx=[("riser", 0.0, 0.4), ("sting", 0.2, 0.4)]),
    dict(at="mais forte que o Sol.", bg=avenida_sp("day", fogo=True), actors=[FOGO(540, 800, 1.3, 120, 60)], fg=label("MAIS QUE", 330, 140, BR) + label("O SOL", 470, 160, AM), fg_delay=0.2,
         cam="in", fx="embers", sfx=[("fogo", 0.0, 0.45)]),
    dict(at="Todo mundo corre pra janela", bg=escritorio(), actors=[A("vovo_lu", "encantado", 300, 1500, 1.3, anim="corre", vel=(120, 0)), A("seu_tonho", "surprised", 760, 1500, 1.3, anim="corre", vel=(60, 0))],
         fg=label("JANELA!", 330, 160, AM), fg_delay=0.2, cam="pan_r", fx="speed", sfx=[("passos", 0.0, 0.45), ("whoosh", 0.3, 0.3)]),
    dict(at="pra filmar.", bg=escritorio(), actors=[A("pri", "encantado", 540, 1500, 1.6, pose="both_up")], fg=say(540, 560, "VOU FILMAR!", 420, 140, 54), fg_delay=0.2,
         cam="punch", sfx=[("camera", 0.2, 0.45)]),
    dict(at="E esse é o erro.", bg=escritorio(), actors=[A("gui", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("ERRO!", VM, 540, 480, 180, -10), fg_delay=0.2,
         cam="punch", shake=True, tint="red", sfx=[("carimbo", 0.2, 0.5), ("fracasso", 0.4, 0.25)]),
    dict(at="Depois chega a onda de choque,", bg=avenida_sp("day", fogo=True), actors=[A("vovo_lu", "gritando", 540, 1500, 1.4, anim="cai")], fg=stamp("ONDA!", LJ, 540, 480, 160, -8), fg_delay=0.1,
         cam="orbit", shake=True, flash=True, fx="speed", sfx=[("boom", 0.0, 0.55), ("vento", 0.2, 0.4)]),
    dict(at="e o vidro vira chuva.", bg=avenida_sp("day", fogo=True), actors=[VIDRO(300, 700, 1.0, 7), VIDRO(800, 600, 1.0, 11)], fg=label("CHUVA", 330, 170, AZ) + label("DE VIDRO", 470, 130, BR), fg_delay=0.2,
         cam="up", shake=True, sfx=[("prato", 0.0, 0.45), ("chuva", 0.2, 0.35)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem:", musica="04_e_se_futurista", bg=observatorio(), actors=[A("lucas_tel_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=label("MAS...", 330, 170, VM),
         fg_delay=0.2, cam="zoom_out_fast", flash=True, trans="glitch", sfx=[("glitch", 0.0, 0.45), ("heartbeat", 0.3, 0.4)]),
    dict(at="o Brasil já levou uma pancada muito maior.", bg=cratera_vista(), actors=[], fg=stamp("PANCADA", VM, 540, 480, 140, -8), fg_delay=0.5,
         cam="orbit", shake=True, sfx=[("impact", 0.5, 0.5), ("rufo", 0.0, 0.3)]),
    dict(at="Entre Mato Grosso e Goiás", bg=cratera_vista(), actors=[], fg=label("MT", 330, 180, AM) + label("E GO", 480, 150, VD), fg_delay=0.1,
         cam="pan_l", sfx=[("pop", 0.1, 0.4), ("pop", 0.7, 0.4)]),
    dict(at="existe uma cratera", bg=cratera_vista(), actors=[FOGO(540, 800, 0.8, 400, 260)], fg=label("CRATERA", 330, 160, LJ), fg_delay=0.2, cam="zoom_out_fast", shake=True,
         sfx=[("whoosh", 0.0, 0.4), ("impact", 0.6, 0.45)]),
    dict(at="de quarenta quilômetros,", bg=contador_card("40 km", "DE LARGURA", cor=LJ, sub="CRATERA DE IMPACTO"), actors=[A("lucas_tel_c", "surprised", 860, 1760, 0.6, anim="pula")], fg=stamp("ENORME", VM, 540, 470, 120, -8), fg_delay=0.7, cam="in",
         sfx=[("tick", 0.0, 0.3), ("timpano", 0.4, 0.4), ("carimbo", 0.7, 0.4)]),
    dict(at="o Domo de Araguainha.", bg=cratera_vista(), actors=[], fg=label("ARAGUAINHA", 330, 120, AM), fg_delay=0.0, cam="dolly", fx="sparkle",
         sfx=[("harpa", 0.0, 0.4)]),
    dict(at="Ela tem uns duzentos e cinquenta milhões de anos,", bg=timeline_card([("250 mi", "A PANCADA"), ("66 mi", "FIM DOS DINOS"), ("HOJE", "TEM CIDADE")], ativo=0, cor=LJ),
         actors=[B(lambda t: trex(0, 0, 0.9, t=t), 820, 1450, w=520, h=520)], fg="", cam="in", sfx=[("tick", 0.0, 0.3), ("rugido", 0.6, 0.3)]),
    dict(at="e hoje tem cidade lá dentro.", bg=cratera_vista(), actors=[A("seu_tonho", "gargalhada", 540, 1500, 1.5, anim="pula")], fg=label("TEM CIDADE!", 330, 110, AM), fg_delay=0.2,
         cam="zoom_out_fast", fx="confetti", sfx=[("aplauso", 0.2, 0.35)]),
    dict(at="Na Bahia acharam o Bendegó,", bg=museu_meteorito(), actors=[A("lucas_tel_c", "encantado", 260, s=1.2, pose="point")], fg=label("BENDEGÓ", 330, 140, AM), fg_delay=0.2,
         cam="pan_r", sfx=[("sino", 0.0, 0.35), ("pop", 0.2, 0.35)]),
    dict(at="uma pedra de ferro de mais de cinco toneladas.", bg=contador_card("5 t", "DE FERRO", cor=AM, sub="O MAIOR ACHADO NO BRASIL"), actors=[PEDRA(540, 1500, 0.7, 0.5), A("seu_tonho", "apavorado", 180, 1780, 0.6, anim="pula")], fg=stamp("PESADO!", VM, 540, 470, 120, -8), fg_delay=1.4, cam="dolly",
         sfx=[("queda", 0.4, 0.45), ("impact", 0.5, 0.35), ("carimbo", 1.4, 0.4)]),
    dict(at="A boa notícia:", musica="07_maravilha", bg=observatorio(), actors=[A("lucas_tel_c", "aliviado", 540, s=1.6, pose="arms_wide")], fg=label("UFA!", 330, 190, VD), fg_delay=0.1,
         cam="up", fx="stars", sfx=[("harpa", 0.0, 0.4)]),
    dict(at="os cientistas vigiam o céu,", bg=observatorio(), actors=[A("cientista", "pensativo", 300, s=1.3, pose="point_up"), TEL(760, 1200, 1.1, 0.2)], fg=label("DE OLHO", 330, 160, AZ), fg_delay=0.2,
         cam="pan_l", fx="stars", sfx=[("click", 0.2, 0.35), ("sininhos", 0.5, 0.3)]),
    dict(at="e pedra assim é rara.", bg=mito_verdade_card("Pedra assim é comum", False), actors=[A("lucas_tel_c", "convencido", 830, 1640, 0.9, flip=True, pose="count")], fg="", cam="in",
         sfx=[("rufo", 0.0, 0.3), ("carimbo", 0.7, 0.45)]),
    dict(at="Se visse o clarão,", bg=avenida_sp("day", fogo=True), actors=[FOGO(540, 700, 1.0)], fg=qm(540, 600, 260), fg_delay=0.3, cam="punch", flash=True,
         sfx=[("sting", 0.0, 0.4)]),
    dict(at="você corria pra janela", bg=versus_card("JANELA", "LONGE", c1=AZ, c2=VD, sub1="PRA FILMAR", sub2="PRA SE SALVAR"), actors=[], fg="", cam="in",
         sfx=[("whoosh", 0.0, 0.4), ("pop", 0.6, 0.35)]),
    dict(at="ou pra longe dela?", bg=avenida_sp("day"), actors=[A("lucas_tel_c", "piscadinha", 540, 1500, 1.4, anim="corre", vel=(-160, 0))], fg=label("E VOCÊ?", 330, 160, AM), fg_delay=0.1,
         cam="pan_l", sfx=[("ding", 0.1, 0.4), ("passos", 0.2, 0.35)]),
    dict(at="Pensa rápido, porque", bg=avenida_sp("day", fogo=True), actors=[FOGO(540, 700, 1.0, 260, 160), A("pri", "apavorado", 780, 1500, 1.3, flip=True, pose="point_up")],
         fg=label("RÁPIDO!", 330, 160, VM), fg_delay=0.1, cam="dolly", sfx=[("tick", 0.0, 0.35), ("tick", 0.4, 0.35), ("riser", 0.6, 0.35)]),
]
