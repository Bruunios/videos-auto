from scene_base import *
from bg5 import stamp
from bg28 import contador_card, versus_card, mito_verdade_card, lista_card
from bg34 import aura, fantasma
from bg36 import (tunel_assombrado, predio_ovni, gato_sorte, talisma, alien, disco_voador, mascara_dentes)

LOOK = "neon"
AM, VM, VD, AZ, RS, LJ, RX, LI = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a", "#c08aff", "#d8d0f0"


def ev(svg, t_in):
    return P(svg, 0, 0, 1080, 1920, "float", enter="pop", t_in=t_in)


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


GATO = lambda cx, cy, s=1.0, t=0.2, bravo=False, brilho=False: pr(gato_sorte(0, 0, s, bravo=bravo, brilho=brilho), cx, cy, int(560 * s), int(560 * s), t)
TAL = lambda cx, cy, s=1.0, t=0.2, fogo=False: pr(talisma(0, 0, s, queimando=fogo, rot=8), cx, cy, int(200 * s), int(380 * s), t)
ALI = lambda cx, cy, s=1.0, t=0.2, bravo=False: pr(alien(0, 0, s, bravo=bravo), cx, cy, int(260 * s), int(520 * s), t)
FAN = lambda cx, cy, s=1.0, t=0.2: pr(fantasma(0, 0, s), cx, cy, int(260 * s), int(300 * s), t)
OVNI = lambda cx, cy, s=1.0, t=0.2: pr(disco_voador(0, 0, s, raio=False), cx, cy, int(560 * s), int(220 * s), t)
MASC = lambda cx, cy, s=1.0, t=0.2: pr(mascara_dentes(0, 0, s), cx, cy, int(340 * s), int(260 * s), t)
AURA_M = lambda cx, cy, r=320, t=0.0: ev(aura(cx, cy, r, AM), t)      # marca da Momo: aura DOURADA
AURA_V = lambda cx, cy, r=320, t=0.0: ev(aura(cx, cy, r, RX), t)      # marca da Vovó Turbo: aura lilás

# fichas (iguais do início ao fim; versão NOSSA, não a oficial):
# Momo = ruiva ondulada, jaqueta coral, calça azul, brincos, aura DOURADA quando usa o poder
# Okarun = cabelo azul-escuro com franja, óculos redondos, suéter mostarda; turbo = cabelo branco arrepiado, marcas vermelhas, máscara de dentes nossa
# Vovó Turbo = espírito lilás, coque branco, xale roxo, aura lilás; avó da Momo = coque grisalho, óculos, roupa verde
SCENES = [
    # GANCHO — o momento da virada: o espírito preso no gato da sorte, com a Momo e o talismã
    dict(at="O fantasma", musica="10_sombrio", bg=tunel_assombrado(), actors=[AURA_V(680, 1000, 480), GATO(680, 1000, 1.5, 0.0, bravo=True, brilho=True), A("momo_c", "convencido", 250, 1600, 1.3, pose="point", enter=None), TAL(400, 820, 0.9, 0.0, fogo=True)],
         fg=label("DANDADAN", 210, 120, RS) + label("A REVIRAVOLTA", 320, 80, "#f8f4ec") + stamp("SPOILER", VM, 830, 1840, 80, -10),
         fg_delay=0, fg_enter=False, cam="in", flash=True, shake=True, fx="sparkle", trans="cut", sfx=[("boom", 0.0, 0.55), ("miado", 0.3, 0.4)]),
    dict(at="mais rápido do Japão", bg=tunel_assombrado(), actors=[A("vovo_turbo_c", "gargalhada", 540, 1540, 1.5, anim="corre", vel=(-260, 0)), AURA_V(540, 1100, 360)], fg=stamp("100 KM/H", RX, 540, 480, 130, -8),
         fg_delay=0.1, cam="pan_l", fx="speed", sfx=[("whoosh", 0.0, 0.45)]),
    dict(at="virou um gatinho", bg=tunel_assombrado(), actors=[GATO(540, 1050, 1.6, 0.0, bravo=True)], fg=say(780, 560, "ME TIRA DAQUI!", 420, 150, 46), fg_delay=0.2,
         cam="punch", shake=True, sfx=[("pop", 0.0, 0.45), ("miado", 0.2, 0.4)]),
    dict(at="da sorte.", bg=lista_card("DANDADAN", ["FANTASMA", "ALIENÍGENA", "GATO DA SORTE"], 2, cor=RS), actors=[GATO(830, 1550, 0.6, 0.2, bravo=True)], fg="", cam="zoom_out_fast",
         sfx=[("sininhos", 0.0, 0.4)]),
    dict(at="Começa com uma aposta.", bg=versus_card("FANTASMA", "ALIENÍGENA", c1=RX, c2=VD, sub1="ELA ACREDITA", sub2="ELE ACREDITA"), fg=label("A APOSTA", 1700, 120, AM), fg_delay=0.3, cam="dolly",
         sfx=[("whoosh", 0.0, 0.4), ("ding", 0.3, 0.4)]),
    dict(at="A Momo acredita em fantasma,", bg=sala_aula(), actors=[A("momo_c", "orgulhoso", 400, s=1.6, pose="hips"), FAN(820, 900, 1.0, 0.4)],
         fg=label("MOMO", 330, 200, RS) + label("versão animada do Studio Anime Flash", 1840, 36, "#f8f4ec"), fg_delay=0.0, cam="pan_r", sfx=[("pop", 0.0, 0.4), ("susto", 0.4, 0.3)]),
    dict(at="mas não em alienígena.", bg=sala_aula(), actors=[A("momo_c", "desconfiado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("ALIEN? NÃO!", VM, 540, 480, 96, -8), fg_delay=0.2,
         cam="punch", sfx=[("carimbo", 0.2, 0.45)]),
    dict(at="O Okarun,", bg=sala_aula(), actors=[A("okarun_c", "envergonhado", 540, s=1.7, pose="shy")], fg=label("OKARUN", 330, 190, AM), fg_delay=0.0, cam="dolly",
         sfx=[("pop", 0.0, 0.4)]),
    dict(at="um garoto tímido de óculos,", bg=sala_aula(), actors=[A("okarun_c", "envergonhado", 540, 2050, 2.6, no_gesture=True)], fg=say(800, 560, "O-oi...", 300, 140, 60), fg_delay=0.3,
         cam="in", sfx=[("risadinha", 0.3, 0.3)]),
    dict(at="acredita em alienígena,", bg=sala_aula(), actors=[A("okarun_c", "encantado", 330, s=1.45, pose="point_up"), ALI(800, 1000, 1.0, 0.3)], fg="",
         cam="pan_l", fx="stars", sfx=[("magia", 0.3, 0.4)]),
    dict(at="mas não em fantasma.", bg=sala_aula(), actors=[A("okarun_c", "convencido", 540, 2050, 2.6, no_gesture=True)], fg=stamp("FANTASMA? NÃO!", VM, 540, 480, 78, -8), fg_delay=0.2,
         cam="punch", sfx=[("carimbo", 0.2, 0.45)]),
    dict(at="Ela vai a um lugar", musica="04_misterio_taiko", bg=city("night"), actors=[A("momo_c", "convencido", 540, s=1.6, pose="point_up")], fg=say(780, 600, "ALIEN NÃO EXISTE!", 440, 150, 44), fg_delay=0.2,
         cam="in", sfx=[("pop", 0.2, 0.35)]),
    dict(at="famoso por discos voadores.", bg=predio_ovni(True), actors=[A("momo_c", "convencido", 540, 1560, 1.35, anim="corre", vel=(-120, 0))],
         fg=label("DISCOS VOADORES", 1700, 84, VD), fg_delay=0.5, cam="up", fx="stars", sfx=[("passos", 0.0, 0.4), ("magia", 0.5, 0.35)]),
    dict(at="Ele entra num túnel assombrado.", bg=tunel_assombrado(), actors=[A("okarun_c", "apavorado", 540, 1560, 1.35, anim="panico")], fg=label("TÚNEL ASSOMBRADO", 1700, 80, RX), fg_delay=0.3,
         cam="dolly", tint="blue", sfx=[("vento", 0.0, 0.4), ("susto", 0.6, 0.35)]),
    dict(at="E os dois estavam certos.", bg=mito_verdade_card("Fantasmas e alienígenas existem", True), actors=[A("momo_c", "apavorado", 230, 1620, 0.9, pose="both_up"), A("okarun_c", "apavorado", 850, 1620, 0.9, flip=True, pose="both_up")],
         fg="", cam="in", shake=True, sfx=[("sting", 0.0, 0.45), ("carimbo", 0.5, 0.45)]),
    dict(at="A Momo é levada por alienígenas.", bg=predio_ovni(True), actors=[A("momo_c", "gritando", 540, 1300, 1.3, anim="flutua", vel=(0, -90)), ALI(200, 1250, 0.9, 0.3, bravo=True), ALI(880, 1250, 0.9, 0.5, bravo=True)],
         fg=stamp("SOCORRO!", VM, 540, 1700, 110, -6), fg_delay=0.6, cam="zoom_out_fast", shake=True, sfx=[("magia", 0.0, 0.45), ("susto", 0.3, 0.35)]),
    dict(at="O Okarun encontra a Vovó Turbo,", bg=tunel_assombrado(), actors=[AURA_V(700, 1100, 380), A("vovo_turbo_c", "evil", 720, s=1.5, pose="cross", flip=True), A("okarun_c", "apavorado", 270, s=1.3, anim="panico")],
         fg=label("VOVÓ TURBO", 330, 128, RX), fg_delay=0.2, cam="pan_r", tint="blue", sfx=[("sting", 0.2, 0.45)]),
    dict(at="um espírito que corre a cem por hora.", bg=contador_card("100", "KM/H", cor=RX, sub="CORRE MAIS QUE CARRO"), actors=[A("vovo_turbo_c", "gargalhada", 540, 1700, 0.9, anim="corre", vel=(-500, 0))],
         fg="", cam="zoom_out_fast", fx="speed", sfx=[("tick", 0.0, 0.3), ("whoosh", 0.3, 0.45)]),
    dict(at="Ela amaldiçoa o garoto", bg=tunel_assombrado(), actors=[AURA_V(540, 1100, 460), A("vovo_turbo_c", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=stamp("MALDIÇÃO!", RX, 540, 480, 130, -8),
         fg_delay=0.3, cam="punch", shake=True, tint="blue", sfx=[("trovao", 0.0, 0.4), ("impact", 0.3, 0.4)]),
    dict(at="e rouba algo muito precioso dele.", bg=tunel_assombrado(), actors=[A("okarun_c", "envergonhado", 540, 2050, 2.6, no_gesture=True, expr2="apavorado")], fg=stamp("ROUBADO!", VM, 540, 520, 120, -8) + qm(880, 900, 260),
         fg_delay=0.4, cam="in", sfx=[("badumtss", 0.5, 0.35)]),
    dict(at="Aí a Momo descobre que herdou da avó", musica="05_cotidiano_flauta", bg=sala_estar(), actors=[A("vovo_momo_c", "orgulhoso", 300, s=1.35, pose="point_up"), A("momo_c", "surprised", 760, s=1.35, flip=True)],
         fg=label("A AVÓ DA MOMO", 330, 92, VD), fg_delay=0.1, cam="dolly", sfx=[("harpa", 0.1, 0.35)]),
    dict(at="um poder espiritual:", bg=sala_estar(True), actors=[AURA_M(540, 1100, 460), A("momo_c", "encantado", 540, 1560, 1.6, anim="flutua")], fg=label("PODER ESPIRITUAL", 330, 82, AM), fg_delay=0.2,
         cam="up", fx="sparkle", sfx=[("magia", 0.0, 0.45)]),
    dict(at="ela segura as coisas sem encostar.", bg=predio_ovni(False), actors=[AURA_M(330, 1100, 360), A("momo_c", "furioso", 330, s=1.4, pose="arms_wide"), AURA_M(800, 900, 220, 0.3), ALI(800, 900, 0.9, 0.0, bravo=True)],
         fg=stamp("SEM ENCOSTAR!", AM, 540, 480, 84, -8), fg_delay=0.5, cam="pan_r", shake=True, sfx=[("magia", 0.0, 0.4), ("impact", 0.5, 0.4)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem.", musica="06_batalha", bg=city("night"), actors=[AURA_V(540, 1100, 520), A("vovo_turbo_c", "gargalhada", 540, 2050, 2.6, no_gesture=True)], fg=stamp("O PIOR VEM", VM, 540, 480, 120, -8),
         fg_delay=0.2, cam="zoom_out_fast", flash=True, shake=True, trans="glitch", sfx=[("boom", 0.0, 0.5), ("rugido", 0.3, 0.3)]),
    dict(at="A Vovó Turbo toma o corpo do Okarun.", bg=tunel_assombrado(), actors=[AURA_V(540, 1100, 480), A("okarun_c", "apavorado", 540, 1560, 1.6, anim="gira", expr2="tonto")], fg=label("POSSUÍDO!", 330, 160, RX),
         fg_delay=0.3, cam="orbit", trans="glitch", shake=True, sfx=[("glitch", 0.0, 0.45), ("tontura", 0.4, 0.4)]),
    dict(at="Cabelo branco,", bg=city("night"), actors=[AURA_V(540, 900, 460), A("okarun_turbo_c", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=label("CABELO BRANCO", 330, 110, "#f8f4ec"), fg_delay=0.0,
         cam="punch", flash=True, sfx=[("impact", 0.0, 0.45)]),
    dict(at="máscara de dentes", bg=city("night"), actors=[A("okarun_turbo_c", "furioso", 300, s=1.35, pose="fist_up"), MASC(780, 900, 1.3, 0.1)], fg=stamp("GRRR!", VM, 780, 1250, 120, 8), fg_delay=0.3,
         cam="pan_l", sfx=[("rugido", 0.1, 0.4), ("mordida", 0.4, 0.4)]),
    dict(at="e a velocidade dela.", bg=city("night"), actors=[A("okarun_turbo_c", "gritando", 540, 1560, 1.5, anim="corre", vel=(-520, 0))], fg=label("TURBO!", 330, 180, RX), fg_delay=0.1,
         cam="dolly", fx="speed", sfx=[("whoosh", 0.0, 0.5), ("motor", 0.2, 0.3)]),
    dict(at="E esse poder fica com ele.", bg=predio_ovni(False), actors=[AURA_V(540, 1100, 420), A("okarun_turbo_c", "orgulhoso", 540, s=1.7, pose="victory")], fg=stamp("PODER DELE", VD, 540, 480, 120, -8),
         fg_delay=0.3, cam="zoom_out_fast", fx="sparkle", sfx=[("fanfarra", 0.3, 0.4)]),
    dict(at="No fim, a Momo tem um plano.", musica="02_acao_rock", bg=lista_card("O PLANO DA MOMO", ["UM TALISMÃ", "UM GATO DA SORTE", "PUXAR O ESPÍRITO"], 0, cor=AM),
         actors=[A("momo_c", "convencido", 830, 1600, 1.0, flip=True, pose="count")], fg="", cam="in", sfx=[("tick", 0.0, 0.3), ("ding", 0.8, 0.4)]),
    dict(at="Com um talismã,", bg=tunel_assombrado(), actors=[A("momo_c", "furioso", 330, s=1.45, pose="point"), TAL(800, 950, 1.3, 0.1)], fg=label("TALISMÃ", 330, 160, AM), fg_delay=0.2,
         cam="pan_r", sfx=[("paper", 0.1, 0.45), ("magia", 0.4, 0.35)]),
    dict(at="ela puxa o espírito da vovó", bg=tunel_assombrado(), actors=[AURA_M(300, 1100, 320), A("momo_c", "gritando", 300, s=1.35, pose="reach"), AURA_V(780, 1000, 340), A("vovo_turbo_c", "apavorado", 780, 1500, 1.25, anim="flutua", vel=(-60, -40), flip=True)],
         fg=stamp("PUXA!", AM, 540, 480, 140, -8), fg_delay=0.3, cam="orbit", shake=True, fx="sparkle", sfx=[("subida", 0.0, 0.45), ("impact", 0.6, 0.4)]),
    dict(at="pra dentro de um boneco de gato da sorte.", bg=tunel_assombrado(), actors=[TAL(380, 900, 0.9, 0.0, fogo=True), GATO(660, 1050, 1.3, 0.4, brilho=True)], fg=stamp("PRESA!", RS, 540, 480, 140, -8),
         fg_delay=0.8, cam="punch", flash=True, sfx=[("fogo", 0.0, 0.35), ("boom", 0.4, 0.5), ("sininhos", 0.8, 0.4)]),
    dict(at="E ela fica lá presa,", bg=sala_estar(), actors=[GATO(540, 1000, 1.7, 0.0, bravo=True)], fg=label("VOVÓ GATO", 330, 160, RX), fg_delay=0.2, cam="in",
         sfx=[("miado", 0.2, 0.45)]),
    dict(at="xingando todo mundo.", bg=sala_estar(), actors=[A("momo_c", "gargalhada", 230, s=1.2, pose="arms_wide"), GATO(540, 1100, 0.9, 0.0, bravo=True), A("okarun_c", "rindo", 850, s=1.2, flip=True, pose="shrug")],
         fg=say(540, 620, "#@$%!", 400, 150, 70), fg_delay=0.2, cam="zoom_out_fast", fx="confetti", sfx=[("risadinha", 0.2, 0.4), ("badumtss", 0.7, 0.35)]),
    dict(at="Quem você chamaria pra uma briga:", bg=versus_card("MOMO", "OKARUN", c1=RS, c2=AM, sub1="PODER ESPIRITUAL", sub2="VELOCIDADE TURBO"), fg="", cam="dolly",
         sfx=[("whoosh", 0.0, 0.4), ("pop", 0.6, 0.35)]),
    dict(at="Momo ou Okarun?", bg=city("night"), actors=[AURA_M(300, 1100, 300), A("momo_c", "convencido", 300, s=1.35, pose="flex"), A("okarun_turbo_c", "convencido", 780, s=1.35, flip=True, pose="fist_up")],
         fg=label("E VOCÊ?", 330, 160, AM), fg_delay=0.1, cam="pan_l", sfx=[("ding", 0.1, 0.4)]),
    dict(at="Porque o fantasma mais rápido do Japão", bg=tunel_assombrado(), actors=[AURA_V(540, 1100, 460), A("vovo_turbo_c", "gargalhada", 540, 1540, 1.6, anim="corre", vel=(-300, 0))], fg="", cam="punch",
         fx="speed", sfx=[("whoosh", 0.0, 0.45)]),
    dict(at="virou um gatinho da sorte.", bg=tunel_assombrado(), actors=[AURA_V(700, 1050, 420), GATO(700, 1050, 1.2, 0.0, bravo=True, brilho=True), A("momo_c", "convencido", 270, 1560, 1.25, pose="point")],
         fg=label("DANDADAN", 210, 120, RS), fg_delay=0.0, cam="zoom_out_fast", flash=True, sfx=[("boom", 0.0, 0.5), ("miado", 0.3, 0.35)]),
]
