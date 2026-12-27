from scene_base import *
from bg5 import stamp
from bg28 import contador_card, versus_card, mito_verdade_card, lista_card
from bg35 import amazonia
from bg37 import (vulcao_minas, cafezal, aeroporto, mapa_placa, coluna_cinza, aviao)
from bichos import car_p, cow

LOOK = "quente"
AM, VM, VD, AZ, RS, LJ, RX, LI, CZ = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a", "#c08aff", "#d8d0f0", "#9a9aa4"


def ev(svg, t_in):
    return P(svg, 0, 0, 1080, 1920, "float", enter="pop", t_in=t_in)


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


CINZA = lambda cx, cy, s=1.0, t=0.2: pr(coluna_cinza(0, 300, s), cx, cy, int(700 * s), int(1100 * s), t)
AVIAO = lambda cx, cy, s=1.0, t=0.2: pr(aviao(0, 0, s), cx, cy, int(520 * s), int(260 * s), t)

# fichas: Bia Rocha (geóloga nossa) = tranças, faixa vermelha na cabeça, colete laranja, calça verde-oliva — o vídeo inteiro
SCENES = [
    # GANCHO — a consequência absurda já acontecendo: vulcão em erupção atrás da igrejinha mineira
    dict(at="Um vulcão acordou", musica="06_tensao", bg=vulcao_minas(2), actors=[A("geo_c", "apavorado", 540, 1560, 1.5, anim="panico")],
         fg=label("E SE...?", 200, 150, AM) + label("VULCÃO EM MINAS", 330, 90, "#f8f4ec"),
         fg_delay=0, fg_enter=False, cam="in", flash=True, shake=True, fx="embers", trans="cut", sfx=[("boom", 0.0, 0.6), ("trovao", 0.3, 0.4)]),
    dict(at="no meio de Minas Gerais.", bg=vulcao_minas(2), actors=[A("vovo_lu", "gritando", 300, 1560, 1.2, anim="corre", vel=(-240, 0)), A("gui", "apavorado", 780, 1560, 1.2, anim="corre", vel=(240, 0), flip=True)],
         fg=stamp("MINAS GERAIS", VM, 540, 480, 100, -6), fg_delay=0.1, cam="zoom_out_fast", shake=True, fx="embers", sfx=[("carimbo", 0.1, 0.45), ("passos", 0.0, 0.3)]),
    dict(at="É hipótese,", bg=mito_verdade_card("Isso já aconteceu", False), actors=[A("geo_c", "piscadinha", 830, 1650, 0.9, flip=True, pose="point_up")], fg="", cam="dolly",
         sfx=[("carimbo", 0.3, 0.45)]),
    dict(at="mas a cidade é real.", bg=vulcao_minas(0), actors=[A("geo_c", "orgulhoso", 540, s=1.6, pose="point")], fg=label("BIA ROCHA", 330, 130, LJ) + label("GEÓLOGA", 450, 80, "#f8f4ec"),
         fg_delay=0.0, cam="pan_r", sfx=[("pop", 0.0, 0.4)]),
    dict(at="Poços de Caldas foi construída", musica="02_lofi_curioso", bg=vulcao_minas(0), actors=[A("joana", "happy", 300, s=1.2, pose="wave"), A("fazendeiro", "rindo", 780, s=1.2, flip=True, pose="wave")],
         fg=label("POÇOS", 330, 170, AM) + label("DE CALDAS", 480, 110, AM), fg_delay=0.2, cam="up", fx="leaves", sfx=[("passarinho", 0.0, 0.35), ("ding", 0.3, 0.35)]),
    dict(at="dentro da boca de um vulcão extinto,", bg=vulcao_minas(0), actors=[A("geo_c", "encantado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("VULCÃO EXTINTO", VD, 540, 480, 90, -8),
         fg_delay=0.3, cam="punch", sfx=[("carimbo", 0.3, 0.45)]),
    dict(at="com dezenas de quilômetros.", bg=contador_card("DEZENAS", "DE KM", cor=AM, sub="A CRATERA ANTIGA"), actors=[A("geo_c", "orgulhoso", 830, 1650, 0.9, flip=True, pose="arms_wide")], fg="",
         cam="zoom_out_fast", sfx=[("tick", 0.0, 0.3), ("ding", 0.6, 0.35)]),
    dict(at="E o Brasil não tem nenhum vulcão ativo", bg=praca(), actors=[A("geo_c", "convencido", 330, s=1.35, pose="count"), A("tiago_kid", "confuso", 790, s=1.2, flip=True, pose="shrug")], fg=stamp("ZERO ATIVOS", AZ, 540, 480, 110, -8),
         fg_delay=0.5, cam="pan_l", sfx=[("duvida", 0.0, 0.35), ("carimbo", 0.5, 0.4)]),
    dict(at="por um motivo:", bg=praca(), actors=[A("tiago_kid", "pensativo", 540, 2050, 2.6, no_gesture=True)], fg=qm(860, 700, 220, AM), fg_delay=0.1, cam="in",
         sfx=[("duvida", 0.1, 0.35)]),
    dict(at="a gente fica no meio da placa Sul-Americana,", bg=mapa_placa(), actors=[A("geo_c", "pensativo", 830, 1700, 0.8, flip=True, pose="point")], fg="", cam="dolly",
         sfx=[("whoosh", 0.0, 0.4), ("pop", 0.6, 0.35)]),
    dict(at="longe das bordas,", bg=mapa_placa(), actors=[A("geo_c", "convencido", 830, 1700, 0.8, flip=True, pose="point", t_in=0.4)], fg=stamp("LONGE!", VM, 300, 1500, 110, -8), fg_delay=0.1, cam="pan_l",
         sfx=[("carimbo", 0.1, 0.45)]),
    dict(at="onde a terra racha.", bg=montanha_neve(), actors=[A("surfista", "apavorado", 540, 1560, 1.4, anim="panico")], fg=stamp("RACHA!", VM, 540, 480, 140, -8), fg_delay=0.2,
         cam="orbit", shake=True, sfx=[("queda", 0.0, 0.45), ("impact", 0.2, 0.4)]),
    dict(at="Imagina que ele acorda.", musica="11_terror", bg=vulcao_minas(1), actors=[A("geo_c", "desconfiado", 540, s=1.6, pose="think")], fg=label("IMAGINA...", 330, 150, AM), fg_delay=0.2,
         cam="in", sfx=[("rufo", 0.0, 0.4)]),
    dict(at="Tremores,", bg=sala_estar(), actors=[A("nanda", "apavorado", 540, 1560, 1.5, anim="panico")], fg=stamp("TREMOR!", VM, 540, 480, 140, -8), fg_delay=0.0,
         cam="punch", shake=True, sfx=[("trovao", 0.0, 0.4), ("queda", 0.3, 0.35)]),
    dict(at="depois uma coluna de cinza", bg=vulcao_minas(1), actors=[CINZA(540, 600, 0.8, 0.0)], fg=label("CINZA", 330, 180, CZ), fg_delay=0.3, cam="up",
         sfx=[("boom", 0.0, 0.45), ("vento", 0.4, 0.35)]),
    dict(at="subindo quilômetros.", bg=contador_card("+10", "KM", cor=CZ, sub="DE ALTURA (HIPÓTESE)"), actors=[A("geo_c", "apavorado", 830, 1700, 0.85, flip=True, pose="point_up", t_in=0.15), CINZA(220, 1300, 0.35, 0.5)], fg="", cam="zoom_out_fast",
         sfx=[("subida", 0.0, 0.45)]),
    dict(at="A cinza é pó de pedra e vidro.", bg=lista_card("A CINZA É", ["PÓ DE PEDRA", "PÓ DE VIDRO", "NÃO É FUMAÇA"], 2, cor=CZ), actors=[A("geo_c", "convencido", 830, 1650, 0.9, flip=True, pose="count")],
         fg="", cam="dolly", sfx=[("tick", 0.0, 0.3), ("ding", 0.8, 0.35)]),
    dict(at="Cai no telhado,", bg=rua_bairro(), tint="gray", actors=[A("prof_zeca", "nojo", 540, s=1.6, pose="head_hold")], fg=stamp("CINZA!", CZ, 540, 480, 140, -8), fg_delay=0.2,
         cam="pan_r", fx="snow", sfx=[("splash", 0.2, 0.3)]),
    dict(at="entope motor,", bg=city("day"), tint="gray", actors=[B(lambda t: car_p(-300 + t * 300, 0, 1.4, giro=t * 300), 540, 1420, w=1300, h=420), A("malu", "furioso", 820, s=1.2, flip=True, pose="cross")],
         fg=stamp("ENTUPIU", VM, 540, 480, 130, -8), fg_delay=0.4, cam="dolly", fx="snow", sfx=[("motor", 0.0, 0.4), ("fracasso", 0.6, 0.35)]),
    dict(at="cobre a plantação.", bg=cafezal(True), actors=[A("fazendeiro", "cry", 330, s=1.3, pose="head_hold"), B(lambda t: cow(0, 0, 1.1, t=t, expr="normal"), 800, 1330, w=520, h=440)],
         fg=label("PLANTAÇÃO", 330, 130, CZ), fg_delay=0.2, cam="pan_l", fx="snow", sfx=[("vento", 0.0, 0.35)]),
    dict(at="Em dois mil e dez,", bg=contador_card("2010", "ISLÂNDIA", cor=AZ, sub="CASO REAL"), actors=[A("geo_c", "pensativo", 830, 1700, 0.85, flip=True, pose="think", t_in=0.2), AVIAO(250, 1500, 0.6, 0.55)], fg="", cam="zoom_out_fast",
         sfx=[("tick", 0.0, 0.3), ("sino", 0.4, 0.35)]),
    dict(at="um vulcão da Islândia", bg=montanha_neve(), actors=[CINZA(540, 600, 0.7, 0.0), A("geo_c", "apavorado", 300, s=1.2, pose="point_up")], fg=label("ISLÂNDIA", 330, 150, AZ),
         fg_delay=0.2, cam="up", fx="snow", sfx=[("boom", 0.0, 0.4)]),
    dict(at="fechou o céu da Europa por dias,", bg=city("day"), tint="gray", actors=[AVIAO(540, 700, 1.3, 0.0)], fg=stamp("CÉU FECHADO", VM, 540, 1200, 100, -8), fg_delay=0.4,
         cam="pan_r", sfx=[("motor", 0.0, 0.35), ("carimbo", 0.4, 0.45)]),
    dict(at="cancelando milhares de voos.", bg=aeroporto(True), actors=[A("caio", "furioso", 300, s=1.2, pose="cross"), A("pri", "cry", 780, s=1.2, flip=True, pose="tired")], fg=label("MILHARES", 330, 150, VM),
         fg_delay=0.3, cam="dolly", sfx=[("fracasso", 0.3, 0.35)]),
    dict(at="Aqui, São Paulo e Rio ficariam sem voos.", bg=aeroporto(True), actors=[A("geo_c", "confuso", 540, 2050, 2.6, no_gesture=True)], fg=stamp("SP E RIO: PARADOS", VM, 540, 480, 80, -8), fg_delay=0.5,
         cam="punch", sfx=[("carimbo", 0.5, 0.45)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem.", bg=vulcao_minas(2), actors=[A("geo_c", "gritando", 540, 2050, 2.6, no_gesture=True)], fg=stamp("O PIOR VEM", VM, 540, 480, 120, -8),
         fg_delay=0.2, cam="zoom_out_fast", flash=True, shake=True, trans="glitch", fx="embers", sfx=[("boom", 0.0, 0.5), ("trovao", 0.3, 0.35)]),
    dict(at="Quando o Pinatubo explodiu nas Filipinas,", bg=beach_day(), tint="gray", actors=[CINZA(700, 600, 0.8, 0.0), A("ravi", "apavorado", 300, 1560, 1.3, anim="corre", vel=(-200, 0))],
         fg=label("PINATUBO", 330, 150, LJ), fg_delay=0.2, cam="pan_l", shake=True, sfx=[("boom", 0.0, 0.45), ("passos", 0.3, 0.3)]),
    dict(at="em mil novecentos e noventa e um,", bg=contador_card("1991", "FILIPINAS", cor=LJ, sub="CASO REAL"), actors=[A("ravi", "apavorado", 830, 1700, 0.85, flip=True, pose="scared", t_in=0.15), CINZA(220, 1300, 0.35, 0.5)], fg="", cam="dolly",
         sfx=[("tick", 0.0, 0.3), ("sino", 0.5, 0.35)]),
    dict(at="a Terra inteira esfriou cerca de meio grau.", bg=espaco(True), actors=[A("geo_c", "surprised", 540, 1560, 1.5, anim="flutua")],
         fg=stamp("-0,5 °C", AZ, 540, 480, 150, -8), fg_delay=0.5, cam="orbit", fx="snow", sfx=[("magia", 0.0, 0.35), ("carimbo", 0.5, 0.45)]),
    dict(at="Com o nosso,", musica="07_maravilha", bg=vulcao_minas(2), actors=[A("geo_c", "pensativo", 540, s=1.6, pose="think")], fg=label("E O NOSSO?", 330, 140, AM), fg_delay=0.1,
         cam="in", fx="embers", sfx=[("duvida", 0.0, 0.35)]),
    dict(at="o verão podia ficar mais frio,", bg=beach_day(), tint="blue", actors=[A("surfista", "tonto", 540, s=1.6, pose="tired")], fg=stamp("VERÃO FRIO?", AZ, 540, 480, 110, -8), fg_delay=0.3,
         cam="pan_r", fx="snow", sfx=[("vento", 0.0, 0.35), ("carimbo", 0.3, 0.4)]),
    dict(at="e o café ia sofrer.", bg=cafezal(True), actors=[A("fazendeiro", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg=stamp("CAFÉ EM PERIGO", VM, 540, 480, 90, -8), fg_delay=0.2,
         cam="punch", fx="snow", sfx=[("fracasso", 0.2, 0.35)]),
    dict(at="E mais:", bg=floresta(), actors=[A("geo_c", "piscadinha", 540, s=1.6, pose="point_up")], fg=label("E MAIS:", 330, 160, VD), fg_delay=0.0, cam="dolly",
         sfx=[("ding", 0.0, 0.4)]),
    dict(at="o mais antigo vulcão já achado no mundo", bg=floresta(), actors=[A("geo_c", "encantado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("O MAIS ANTIGO", AM, 540, 480, 96, -8), fg_delay=0.3,
         cam="in", fx="fireflies", sfx=[("rufo", 0.0, 0.4), ("carimbo", 0.3, 0.45)]),
    dict(at="é brasileiro:", bg=praca(), actors=[A("geo_c", "orgulhoso", 540, 1560, 1.6, anim="pula")], fg=stamp("BRASILEIRO!", VD, 540, 480, 110, -8), fg_delay=0.1,
         cam="zoom_out_fast", fx="confetti", sfx=[("fanfarra", 0.0, 0.45)]),
    dict(at="na Amazônia,", bg=amazonia(), actors=[A("geo_c", "encantado", 330, s=1.3, pose="arms_wide")], fg=label("AMAZÔNIA", 330, 150, VD), fg_delay=0.1, cam="pan_l",
         fx="leaves", sfx=[("passarinho", 0.0, 0.4)]),
    dict(at="com quase dois bilhões de anos.", bg=contador_card("1,89", "BILHÃO DE ANOS", cor=VD, sub="O MAIS ANTIGO JÁ ACHADO"), actors=[A("geo_c", "encantado", 830, 1700, 0.85, flip=True, pose="arms_wide", t_in=0.15), A("tiago_kid", "surprised", 220, 1700, 0.8, pose="both_up", t_in=0.5)], fg="", cam="dolly",
         sfx=[("tick", 0.0, 0.3), ("ding", 0.6, 0.4)]),
    dict(at="E você: moraria perto de um vulcão", bg=versus_card("MORARIA", "NEM PENSAR", c1=LJ, c2=AZ, sub1="PERTO DO VULCÃO", sub2="BEM LONGE"), actors=[A("geo_c", "convencido", 250, 1750, 0.8, pose="hips", t_in=0.2), A("gui", "nojo", 830, 1250, 0.8, flip=True, pose="cross", t_in=0.5)], fg=label("E VOCÊ?", 1500, 110, AM), fg_delay=0.75, cam="zoom_out_fast",
         sfx=[("whoosh", 0.0, 0.4), ("pop", 0.6, 0.35)]),
    dict(at="ou nem pensar?", bg=vulcao_minas(1), actors=[A("geo_c", "convencido", 300, s=1.35, pose="point"), A("gui", "nojo", 780, s=1.35, flip=True, pose="cross")], fg=label("E VOCÊ?", 330, 160, AM),
         fg_delay=0.1, cam="pan_r", sfx=[("ding", 0.1, 0.4)]),
    dict(at="Porque ninguém espera que,", bg=vulcao_minas(1), actors=[A("geo_c", "desconfiado", 540, 2050, 2.6, no_gesture=True)], fg="", cam="punch",
         sfx=[("heartbeat", 0.0, 0.4)]),
    dict(at="um dia,", bg=vulcao_minas(2), actors=[A("geo_c", "apavorado", 540, 1560, 1.5, anim="panico")], fg=label("E SE...?", 300, 150, AM), fg_delay=0.0, cam="zoom_out_fast", flash=True, fx="embers",
         sfx=[("boom", 0.0, 0.5)]),
]
