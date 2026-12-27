from scene_base import *
from bg5 import stamp
from bg28 import contador_card, versus_card, mito_verdade_card, lista_card, timeline_card
from bg34 import aura
from bg37 import (palco_kpop, torre_noite, microfone, barreira, lagrima_demonio)

LOOK = "neon"
AM, VM, VD, AZ, RS, LJ, RX, LI = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a", "#b07aff", "#d8d0f0"


def ev(svg, t_in):
    return P(svg, 0, 0, 1080, 1920, "float", enter="pop", t_in=t_in)


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


MIC = lambda cx, cy, s=1.0, t=0.2, c=RX: pr(microfone(0, 0, s, c), cx, cy, int(160 * s), int(320 * s), t)
MARCAS = lambda cx, cy, s=1.0, t=0.2: pr(lagrima_demonio(0, 0, s), cx, cy, int(340 * s), int(340 * s), t)
BARR = lambda t=0.0, q=False: ev(barreira(540, 1350, 620, AM, quebrada=q), t)
AURA_R = lambda cx, cy, r=320, t=0.0: ev(aura(cx, cy, r, RX), t)     # marca da Rumi: brilho LILÁS
AURA_G = lambda cx, cy, r=320, t=0.0: ev(aura(cx, cy, r, LJ), t)     # Gwi-Ma: chamas laranja
AURA_J = lambda cx, cy, r=300, t=0.0: ev(aura(cx, cy, r, VM), t)     # Jinu demônio: brilho vermelho

# fichas (iguais do início ao fim; versão NOSSA, não a oficial):
# Rumi = rabo de cavalo preto, jaqueta branca com faixa lilás, microfone lilás; marcas lilás quando o segredo aparece
# Mira = alta, loira platinada, jaqueta verde-limão; Zoey = cachos castanhos, jaqueta laranja, fone laranja
# Jinu = cabelo prateado, jaqueta vinho, brinco vermelho; Gwi-Ma = pele vinho, cabelo de chamas, aura laranja
SCENES = [
    # GANCHO — Rumi no palco com as marcas brilhando
    dict(at="A heroína é metade demônio,", musica="06_tensao", bg=palco_kpop(True), actors=[AURA_R(540, 1150, 520), A("rumi_marcas_c", "apavorado", 540, 2050, 2.6, no_gesture=True), MARCAS(780, 1300, 1.0, 0.0)],
         fg=label("GUERREIRAS", 200, 120, RS) + label("DO K-POP", 320, 120, "#f8f4ec") + stamp("SPOILER", VM, 830, 1840, 80, -10),
         fg_delay=0, fg_enter=False, cam="in", flash=True, shake=True, fx="sparkle", trans="cut", sfx=[("boom", 0.0, 0.55), ("glitch", 0.2, 0.35)]),
    dict(at="e ninguém sabe.", bg=palco_kpop(), actors=[A("rumi_c", "desconfiado", 540, s=1.6, pose="shy"), MIC(800, 1000, 0.9, 0.0)], fg=stamp("SEGREDO", RX, 540, 480, 130, -8),
         fg_delay=0.1, cam="pan_r", sfx=[("carimbo", 0.1, 0.45)]),
    dict(at="Rumi canta", bg=palco_kpop(), actors=[A("rumi_c", "rindo", 540, 1560, 1.6, anim="danca"), MIC(760, 1000, 0.8, 0.0)], fg=label("RUMI", 330, 200, RX) + label("versão animada do Filme em Minutos", 1840, 36, "#f8f4ec"),
         fg_delay=0.0, cam="dolly", fx="stars", sfx=[("aplauso", 0.0, 0.35)]),
    dict(at="no grupo de K-pop mais famoso,", bg=contador_card("Nº 1", "DO K-POP", cor=RS, sub="SHOWS LOTADOS"), actors=[A("rumi_c", "orgulhoso", 830, 1650, 0.9, flip=True, pose="victory")], fg="",
         cam="zoom_out_fast", sfx=[("fanfarra", 0.0, 0.4)]),
    dict(at="com Mira e Zoey.", bg=palco_kpop(), actors=[A("mira_c", "convencido", 220, s=1.3, pose="hips"), A("rumi_c", "happy", 540, s=1.3, pose="wave"), A("zoey_c", "gargalhada", 860, s=1.3, flip=True, pose="arms_wide")],
         fg=label("MIRA", 330, 120, VD) + label("ZOEY", 470, 120, LJ), fg_delay=0.1, cam="in", fx="confetti", sfx=[("pop", 0.0, 0.4), ("pop", 0.4, 0.4)]),
    dict(at="De dia, shows.", bg=palco_kpop(), actors=[A("zoey_c", "rindo", 300, 1560, 1.3, anim="pula"), A("mira_c", "rindo", 780, 1560, 1.3, anim="danca", flip=True)], fg=stamp("DE DIA: SHOW", AM, 540, 480, 96, -6),
         fg_delay=0.2, cam="pan_l", sfx=[("aplauso", 0.0, 0.4), ("carimbo", 0.2, 0.35)]),
    dict(at="De noite, caçam demônios.", bg=city("night"), actors=[A("rumi_c", "furioso", 540, 1540, 1.5, anim="corre", vel=(-300, 0))], fg=stamp("DE NOITE: CAÇA", VM, 540, 480, 90, -6),
         fg_delay=0.2, cam="dolly", fx="speed", tint="blue", sfx=[("whoosh", 0.0, 0.45), ("carimbo", 0.3, 0.35)]),
    dict(at="As vozes delas mantêm de pé o Honmoon,", bg=torre_noite(), actors=[BARR(0.2), A("mira_c", "orgulhoso", 230, s=1.1, pose="point_up"), A("rumi_c", "encantado", 540, s=1.1, pose="both_up"), A("zoey_c", "orgulhoso", 850, s=1.1, flip=True, pose="point_up")],
         fg=label("HONMOON", 330, 140, AM), fg_delay=0.4, cam="zoom_out_fast", fx="sparkle", sfx=[("magia", 0.2, 0.45), ("coro", 0.4, 0.3)]),
    dict(at="uma barreira mágica", bg=torre_noite(), actors=[BARR(0.0), A("rumi_c", "encantado", 540, 2050, 2.6, no_gesture=True)], fg=label("BARREIRA", 330, 140, AM), fg_delay=0.1,
         cam="up", fx="sparkle", sfx=[("harpa", 0.0, 0.4)]),
    dict(at="que protege as pessoas", bg=city("night"), actors=[BARR(0.0), A("gui", "aliviado", 300, s=1.2, pose="wave"), A("malu", "happy", 760, s=1.2, flip=True), heartP(540, 700, 1.2, 0.3)], fg=label("PROTEGIDOS", 330, 120, AM),
         fg_delay=0.3, cam="pan_r", sfx=[("ding", 0.3, 0.35)]),
    dict(at="do rei demônio Gwi-Ma.", bg=palco_kpop(True), actors=[AURA_G(540, 1100, 520), A("gwima_c", "evil", 540, 2050, 2.6, no_gesture=True)], fg=label("GWI-MA", 330, 160, LJ) + stamp("REI DEMÔNIO", VM, 540, 1700, 90, -6),
         fg_delay=0.1, cam="punch", shake=True, fx="embers", tint="red", sfx=[("rugido", 0.0, 0.45), ("trovao", 0.3, 0.35)]),
    dict(at="Só que Rumi esconde marcas estranhas na pele.", bg=quarto(True), actors=[A("rumi_marcas_c", "envergonhado", 360, s=1.5, pose="shy"), MARCAS(800, 1000, 1.1, 0.3)],
         fg=qm(820, 600, 220, RX), fg_delay=0.5, cam="in", sfx=[("heartbeat", 0.0, 0.35), ("susto", 0.5, 0.3)]),
    dict(at="A mentora dela ensinou:", bg=sala_estar(True), actors=[A("mentora_c", "desconfiado", 330, s=1.5, pose="point"), A("rumi_c", "sad", 780, s=1.25, flip=True, pose="tired")], fg=label("A MENTORA", 330, 120, AZ),
         fg_delay=0.1, cam="pan_l", sfx=[("pop", 0.1, 0.35)]),
    dict(at="demônio é mau.", bg=sala_estar(True), actors=[A("mentora_c", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=stamp("DEMÔNIO = MAU", VM, 540, 480, 96, -8), fg_delay=0.1,
         cam="punch", shake=True, sfx=[("carimbo", 0.1, 0.5)]),
    dict(at="Aí surge uma boy band nova,", musica="04_comedia_sombria", bg=palco_kpop(), actors=[A("jinu_c", "convencido", 540, s=1.4, pose="hips"), A("kenji", "piscadinha", 230, s=1.2, pose="cross"), A("theo", "convencido", 850, s=1.2, flip=True, pose="cross")],
         fg=label("BOY BAND NOVA", 330, 100, RS), fg_delay=0.2, cam="dolly", fx="stars", sfx=[("whoosh", 0.0, 0.4), ("aplauso", 0.3, 0.35)]),
    dict(at="os Saja Boys.", bg=versus_card("HUNTRIX", "SAJA BOYS", c1=RX, c2=VM, sub1="AS CAÇADORAS", sub2="OS NOVATOS"), fg="", cam="zoom_out_fast",
         sfx=[("whoosh", 0.0, 0.4), ("ding", 0.4, 0.35)]),
    dict(at="Lindos,", bg=palco_kpop(), actors=[A("jinu_c", "piscadinha", 540, 2050, 2.6, no_gesture=True), heartP(250, 700, 1.0, 0.0), heartP(830, 650, 0.8, 0.3)], fg=label("LINDOS", 330, 160, RS), fg_delay=0.0,
         cam="in", fx="hearts", sfx=[("sparkle", 0.0, 0.4)]),
    dict(at="e todos demônios disfarçados.", bg=palco_kpop(True), actors=[AURA_J(540, 1100, 480), A("jinu_demonio_c", "evil", 540, s=1.6, pose="arms_wide")], fg=stamp("DEMÔNIOS!", VM, 540, 480, 130, -8),
         fg_delay=0.2, cam="orbit", trans="glitch", flash=True, shake=True, sfx=[("glitch", 0.0, 0.45), ("sting", 0.2, 0.4)]),
    dict(at="O líder, Jinu,", bg=torre_noite(), actors=[A("jinu_c", "pensativo", 540, s=1.6, pose="lean")], fg=label("JINU", 330, 200, VM), fg_delay=0.0, cam="pan_r",
         sfx=[("pop", 0.0, 0.4)]),
    dict(at="descobre o segredo da Rumi.", bg=torre_noite(), actors=[A("jinu_c", "surprised", 260, s=1.3, pose="point"), A("rumi_marcas_c", "apavorado", 780, s=1.3, flip=True, pose="scared"), MARCAS(780, 900, 0.8, 0.3)],
         fg=stamp("DESCOBRIU!", VM, 540, 480, 120, -8), fg_delay=0.4, cam="in", shake=True, sfx=[("susto", 0.0, 0.4), ("carimbo", 0.4, 0.4)]),
    dict(at="Mas não entrega.", bg=torre_noite(), actors=[A("jinu_c", "piscadinha", 540, 2050, 2.6, no_gesture=True)], fg=say(790, 600, "TÁ SALVO!", 400, 150, 60), fg_delay=0.2,
         cam="punch", sfx=[("risadinha", 0.2, 0.3)]),
    dict(at="Ele também já foi humano:", bg=lista_card("JINU", ["JÁ FOI HUMANO", "FEZ UM PACTO", "VIROU DEMÔNIO"], 0, cor=VM),
         actors=[A("jinu_c", "sad", 830, 1650, 0.9, flip=True, pose="tired")], fg="", cam="dolly", sfx=[("tick", 0.0, 0.3), ("ding", 0.6, 0.35)]),
    dict(at="há mais de quatrocentos anos,", bg=contador_card("400", "ANOS", cor=AM, sub="ATRÁS"), actors=[A("jinu_c", "pensativo", 830, 1700, 0.85, flip=True, pose="think", expr2="sad"), P(stamp("+400", VM, 300, 1500, 110, -8), 0, 0, 1080, 1920, "float", enter="pop", t_in=0.6)], fg="", cam="zoom_out_fast", look="vintage",
         sfx=[("tick", 0.0, 0.3), ("sino", 0.4, 0.35)]),
    dict(at="trocou a própria família por fama.", bg=rua_bairro(), look="vintage", actors=[A("jinu_c", "convencido", 700, 1560, 1.3, anim="corre", vel=(200, 0)), A("vovo_lu", "cry", 220, s=1.15, pose="reach")],
         fg=stamp("FAMA > FAMÍLIA", VM, 540, 480, 90, -6) + "", fg_delay=0.4, cam="pan_r", tint="sepia", sfx=[("passos", 0.0, 0.35), ("fracasso", 0.6, 0.3)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem.", musica="01_suspense_pulsante", bg=palco_kpop(True), actors=[AURA_G(540, 1100, 520), A("gwima_c", "gargalhada", 540, 2050, 2.6, no_gesture=True)], fg=stamp("O PIOR VEM", VM, 540, 480, 120, -8),
         fg_delay=0.2, cam="zoom_out_fast", flash=True, shake=True, trans="glitch", fx="embers", sfx=[("boom", 0.0, 0.5), ("rugido", 0.3, 0.3)]),
    dict(at="Jinu volta pro lado do Gwi-Ma,", bg=palco_kpop(True), actors=[AURA_G(780, 1100, 380), A("gwima_c", "convencido", 780, s=1.5, pose="cross", flip=True), A("jinu_demonio_c", "envergonhado", 300, s=1.3, pose="shy")],
         fg=label("TRAIÇÃO", 330, 150, VM), fg_delay=0.3, cam="pan_l", tint="red", sfx=[("sting", 0.2, 0.45)]),
    dict(at="e as marcas da Rumi aparecem", bg=palco_kpop(True), actors=[AURA_R(540, 1100, 480), A("rumi_marcas_c", "gritando", 540, 2050, 2.6, no_gesture=True), MARCAS(820, 1200, 1.1, 0.2)],
         fg=stamp("EXPOSTA!", RX, 540, 480, 130, -8), fg_delay=0.2, cam="punch", flash=True, shake=True, sfx=[("glitch", 0.0, 0.4), ("impact", 0.2, 0.45)]),
    dict(at="na frente das amigas.", bg=palco_kpop(True), actors=[A("mira_c", "apavorado", 220, s=1.25, pose="scared"), A("rumi_marcas_c", "cry", 540, s=1.25, pose="head_hold"), A("zoey_c", "nojo", 860, s=1.25, flip=True, pose="scared")],
         fg=qm(220, 700, 160, VD) + qm(860, 700, 160, LJ), fg_delay=0.3, cam="in", sfx=[("susto", 0.0, 0.4), ("duvida", 0.4, 0.35)]),
    dict(at="O grupo racha,", bg=palco_kpop(True), actors=[A("mira_c", "furioso", 180, 1560, 1.2, anim="corre", vel=(-260, 0)), A("rumi_marcas_c", "cry", 540, s=1.25, pose="tired"), A("zoey_c", "furioso", 900, 1560, 1.2, anim="corre", vel=(260, 0), flip=True)],
         fg=stamp("RACHOU", VM, 540, 520, 130, -8), fg_delay=0.2, cam="zoom_out_fast", shake=True, sfx=[("fracasso", 0.1, 0.4), ("passos", 0.0, 0.3)]),
    dict(at="a barreira cai,", bg=torre_noite(True), actors=[BARR(0.0, True)], fg=stamp("A BARREIRA CAIU", VM, 540, 1000, 90, -8), fg_delay=0.3, cam="orbit", shake=True, flash=True, trans="glitch",
         sfx=[("glitch", 0.0, 0.45), ("queda", 0.3, 0.45)]),
    dict(at="e os fãs são atraídos pra um show à meia-noite.", bg=torre_noite(True), actors=[A("gui", "tonto", 230, 1560, 1.1, anim="flutua"), A("malu", "tonto", 540, 1560, 1.1, anim="flutua"), A("ravi", "tonto", 850, 1560, 1.1, anim="flutua"), AURA_G(540, 500, 260, 0.3)],
         fg=label("MEIA-NOITE", 330, 130, VM), fg_delay=0.5, cam="up", tint="red", fx="embers", sfx=[("sino", 0.0, 0.4), ("tontura", 0.5, 0.35)]),
    dict(at="Rumi sobe no palco", musica="08_heroico", bg=palco_kpop(), actors=[A("rumi_marcas_c", "orgulhoso", 540, 1560, 1.6, anim="pula"), MIC(780, 1000, 1.0, 0.2)], fg=label("RUMI", 330, 200, RX),
         fg_delay=0.1, cam="dolly", fx="stars", sfx=[("subida", 0.0, 0.4)]),
    dict(at="sem esconder mais nada,", bg=palco_kpop(), actors=[AURA_R(540, 1100, 460), A("rumi_marcas_c", "aliviado", 540, 2050, 2.6, no_gesture=True), MARCAS(820, 1250, 1.0, 0.3)], fg=stamp("SEM MEDO", RX, 540, 480, 130, -8),
         fg_delay=0.3, cam="in", fx="sparkle", sfx=[("carimbo", 0.3, 0.4), ("magia", 0.0, 0.35)]),
    dict(at="e canta.", bg=palco_kpop(), actors=[BARR(0.2), A("rumi_marcas_c", "gritando", 540, s=1.6, pose="both_up"), MIC(780, 950, 1.0, 0.0)], fg="", cam="zoom_out_fast", flash=True, fx="stars",
         sfx=[("coro", 0.0, 0.45), ("magia", 0.3, 0.35)]),
    dict(at="Mira e Zoey voltam.", bg=palco_kpop(), actors=[A("mira_c", "orgulhoso", 200, 1560, 1.2, anim="corre", vel=(160, 0)), A("rumi_marcas_c", "rindo", 540, s=1.25, pose="arms_wide"), A("zoey_c", "orgulhoso", 880, 1560, 1.2, anim="corre", vel=(-160, 0), flip=True)],
         fg=label("JUNTAS!", 330, 150, AM), fg_delay=0.3, cam="pan_r", fx="confetti", sfx=[("aplauso", 0.2, 0.4), ("fanfarra", 0.4, 0.35)]),
    dict(at="Jinu se sacrifica por ela.", bg=torre_noite(True), actors=[AURA_J(540, 1000, 420), A("jinu_c", "aliviado", 540, 1500, 1.6, anim="flutua", vel=(0, -60), expr2="dormindo")], fg=stamp("SACRIFÍCIO", AM, 540, 480, 120, -8),
         fg_delay=0.4, cam="in", flash=True, auto_sfx=False, fx="sparkle", sfx=[("sting", 0.0, 0.35), ("harpa", 0.5, 0.35)]),
    dict(at="Rumi derrota Gwi-Ma,", bg=palco_kpop(True), actors=[AURA_G(780, 1100, 380), A("gwima_c", "apavorado", 780, 1560, 1.4, anim="cai", flip=True), AURA_R(300, 1100, 320), A("rumi_marcas_c", "furioso", 300, s=1.4, pose="fist_up")],
         fg=stamp("DERROTADO!", AM, 540, 480, 120, -8), fg_delay=0.3, cam="orbit", shake=True, flash=True, sfx=[("impact", 0.0, 0.5), ("boom", 0.3, 0.45)]),
    dict(at="e as marcas agora brilham.", bg=palco_kpop(), actors=[AURA_R(540, 1100, 540), A("rumi_marcas_c", "encantado", 540, 2050, 2.6, no_gesture=True), MARCAS(820, 1250, 1.2, 0.1)], fg=label("BRILHAM", 330, 160, RX),
         fg_delay=0.2, cam="up", fx="sparkle", sfx=[("sparkle", 0.0, 0.45), ("coro", 0.3, 0.3)]),
    dict(at="E aí, quem é o herói de verdade:", bg=versus_card("RUMI", "JINU", c1=RX, c2=VM, sub1="A CAÇADORA", sub2="O DEMÔNIO"), actors=[A("rumi_marcas_c", "convencido", 250, 1750, 0.8, pose="flex", t_in=0.3) , A("jinu_c", "piscadinha", 830, 1250, 0.8, flip=True, pose="point", expr2="convencido")], fg=label("QUEM?", 1500, 120, AM), fg_delay=0.7, cam="dolly",
         sfx=[("whoosh", 0.0, 0.4), ("pop", 0.6, 0.35)]),
    dict(at="Rumi ou Jinu?", bg=torre_noite(), actors=[A("rumi_marcas_c", "convencido", 300, s=1.35, pose="flex"), A("jinu_c", "piscadinha", 780, s=1.35, flip=True, pose="point")],
         fg=label("E VOCÊ?", 330, 160, AM), fg_delay=0.1, cam="pan_l", sfx=[("ding", 0.1, 0.4)]),
    dict(at="Porque no fim,", bg=palco_kpop(True), actors=[A("rumi_c", "desconfiado", 540, s=1.6, pose="shy"), MIC(800, 1000, 0.9, 0.0)], fg="", cam="punch",
         sfx=[("heartbeat", 0.0, 0.4)]),
    dict(at="a verdade é uma só:", bg=palco_kpop(True), actors=[AURA_R(540, 1150, 480), A("rumi_marcas_c", "apavorado", 540, 2050, 2.6, no_gesture=True), MARCAS(780, 1300, 1.0, 0.2)],
         fg=label("GUERREIRAS", 300, 120, RS) + label("DO K-POP", 420, 120, "#f8f4ec"), fg_delay=0.0, cam="zoom_out_fast", flash=True, sfx=[("boom", 0.0, 0.5), ("glitch", 0.3, 0.35)]),
]
