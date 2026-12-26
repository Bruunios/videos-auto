from scene_base import *
from bg5 import stamp
from bg28 import contador_card, versus_card, timeline_card, antes_depois_card, mito_verdade_card, lista_card, fazenda_dia, laboratorio
from bg34 import amazonia, rios_voadores, represa, soja, torneira, gota, aura

LOOK = "quente"
AM, VM, VD, AZ, RS, LJ, VF = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a", "#3f9a3c"


def ev(svg, t_in):
    return P(svg, 0, 0, 1080, 1920, "float", enter="pop", t_in=t_in)


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


TOR = lambda cx, cy, s=1.0, t=0.2, pinga=0: pr(torneira(0, 0, s, pinga), cx, cy, int(420 * s), int(420 * s), t)
GOT = lambda cx, cy, s=1.0, t=0.2: pr(gota(0, 0, s), cx, cy, int(160 * s), int(220 * s), t, "fall")

# ficha: Iara = tranças, óculos, colete verde (a cientista, a mesma o vídeo todo)
SCENES = [
    # GANCHO — a Amazônia já seca na tela + torneira seca + E SE?
    dict(at="A Amazônia secou.", musica="tensao", bg=amazonia(True), actors=[A("iara_c", "apavorado", 330, 1560, 1.45, pose="head_hold"), TOR(800, 1250, 1.0, 0.0)],
         fg=label("E SE A AMAZÔNIA", 230, 92, AM) + label("SECASSE?", 360, 140, VM) + stamp("E SE?", VM, 830, 1760, 100, -10),
         fg_delay=0, fg_enter=False, cam="zoom_out_fast", flash=True, shake=True, fx="dust", trans="cut", sfx=[("boom", 0.0, 0.55), ("vento", 0.3, 0.35)]),
    dict(at="E a sua torneira", bg=amazonia(True), actors=[TOR(540, 1000, 1.8, 0.0)], fg=stamp("SECOU?!", VM, 540, 520, 150, -8), fg_delay=0.1, cam="punch", shake=True,
         sfx=[("impact", 0.1, 0.45)]),
    dict(at="também.", bg=city("day"), actors=[A("seu_tonho", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=say(780, 560, "CADÊ A ÁGUA?", 380, 150, 54), fg_delay=0.0,
         cam="punch", sfx=[("fracasso", 0.0, 0.35)]),
    dict(at="As árvores viraram galho seco.", bg=antes_depois_card("VERDE", "SECA", c1=VF, c2=LJ), actors=[ev(stamp("SECOU", "#141826", 540, 1200, 120, -8), 0.5)],
         fg=label("versão animada do ImaginaSó", 1840, 40, "#f8f4ec"), fg_delay=0.0, cam="in", sfx=[("whoosh", 0.0, 0.4), ("carimbo", 0.5, 0.4)]),
    dict(at="Isso é um \"e se\",", bg=amazonia(False), actors=[A("iara_c", "piscadinha", 540, s=1.7, pose="point_up")], fg=label("IARA", 330, 190, VD) + say(800, 600, "É UM E SE!", 360, 150, 56),
         fg_delay=0.1, cam="dolly", fx="leaves", sfx=[("pop", 0.1, 0.4)]),
    dict(at="mas cientistas brasileiros levam a sério.", bg=laboratorio(), actors=[A("prof_zeca", "pensativo", 330, s=1.35, pose="think"), A("iara_c", "orgulhoso", 760, s=1.35, flip=True, pose="hips")],
         fg=stamp("SÉRIO", AZ, 540, 470, 140, -8), fg_delay=0.6, cam="pan_r", sfx=[("carimbo", 0.6, 0.45)]),
    dict(at="Funciona assim:", musica="07_maravilha", bg=amazonia(False), actors=[A("iara_c", "encantado", 540, 2050, 2.6, no_gesture=True)], fg="", cam="punch", sfx=[("ding", 0.0, 0.4)]),
    dict(at="cada árvore da Amazônia", bg=amazonia(False), actors=[A("iara_c", "happy", 280, s=1.3, pose="point")], fg=label("CADA ÁRVORE", 330, 130, VD), fg_delay=0.1, cam="orbit",
         fx="leaves", sfx=[("passarinho", 0.1, 0.35)]),
    dict(at="é uma bomba de água.", bg=amazonia(False), actors=[GOT(400, 900, 1.2, 0.1), GOT(680, 820, 1.0, 0.3), GOT(540, 700, 0.9, 0.5)], fg=stamp("BOMBA DE ÁGUA", AZ, 540, 470, 78, -8),
         fg_delay=0.2, cam="up", sfx=[("bolhas", 0.1, 0.45)]),
    dict(at="Ela puxa água do chão", bg=amazonia(False), actors=[A("tiago_kid", "surprised", 540, s=1.6, anim="pula")], fg=label("PUXA DO CHÃO", 330, 120, AZ), fg_delay=0.1, cam="down",
         sfx=[("subida", 0.0, 0.4)]),
    dict(at="e solta no ar.", bg=rios_voadores(True), actors=[GOT(300, 1100, 0.8, 0.0), GOT(760, 1000, 0.7, 0.2)], fg=label("SOLTA NO AR", 330, 120, "#f8f4ec"), fg_delay=0.1, cam="up",
         sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="Juntas, as árvores jogam no céu", bg=rios_voadores(True), actors=[A("iara_c", "encantado", 540, 1560, 1.5, anim="flutua")], fg="", cam="orbit", fx="stars",
         sfx=[("sparkle", 0.1, 0.4)]),
    dict(at="uns vinte bilhões de toneladas", bg=contador_card("20 BI", "TONELADAS", cor=AZ, sub="DE ÁGUA POR DIA"), actors=[ev(stamp("POR DIA!", VM, 540, 1450, 120, -8), 0.7)], fg="",
         cam="zoom_out_fast", sfx=[("tick", 0.0, 0.3), ("tick", 0.3, 0.3), ("ding", 0.7, 0.4)]),
    dict(at="de água por dia.", bg=rios_voadores(True), actors=[A("vovo_lu", "gargalhada", 540, 2050, 2.6, no_gesture=True)], fg="", cam="punch", sfx=[("splash", 0.0, 0.4)]),
    dict(at="É mais do que o próprio rio Amazonas", bg=versus_card("ÁRVORES", "O RIO", c1=VF, c2=AZ, sub1="~20 BI T/DIA", sub2="~17 BI T/DIA"), actors=[ev(stamp("MAIS ÁGUA!", VD, 540, 560, 100, -8), 0.5), GOT(300, 1150, 0.8, 0.9), GOT(780, 1250, 0.7, 1.3), ev(stamp("QUE O RIO", AZ, 540, 1450, 90, 6), 1.7)], fg="", cam="dolly",
         sfx=[("whoosh", 0.0, 0.4), ("pop", 0.6, 0.35)]),
    dict(at="despeja no mar.", bg=beach_day(), actors=[A("surfista", "surprised", 540, s=1.6, pose="arms_wide")], fg=stamp("PERDEU!", VM, 540, 480, 140, -8), fg_delay=0.2,
         cam="pan_l", sfx=[("mar", 0.0, 0.35), ("carimbo", 0.2, 0.4)]),
    dict(at="Esse vapor forma rios invisíveis no céu,", bg=rios_voadores(True), actors=[A("iara_c", "apaixonado", 300, s=1.35, pose="point_up")], fg=label("RIOS NO CÉU", 1000, 120, AZ),
         fg_delay=0.3, cam="pan_r", sfx=[("harpa", 0.3, 0.4)]),
    dict(at="os rios voadores.", bg=rios_voadores(True), actors=[A("tiago_kid", "encantado", 540, 1550, 1.55, anim="flutua")], fg=stamp("RIOS VOADORES", AZ, 540, 480, 84, -8),
         fg_delay=0.2, cam="up", fx="sparkle", sfx=[("magia", 0.2, 0.4)]),
    dict(at="E eles viajam milhares de quilômetros", bg=timeline_card([("1º", "FLORESTA"), ("2º", "ANDES"), ("3º", "SUDESTE")], 1, cor=AZ),
         fg="", cam="pan_r", sfx=[("whoosh", 0.0, 0.4), ("tick", 0.6, 0.3)]),
    dict(at="até virar chuva", bg=city("day"), actors=[A("joana", "aliviado", 540, s=1.6, pose="both_up")], fg=label("CHUVA!", 330, 170, AZ), fg_delay=0.1, cam="orbit", fx="rain",
         sfx=[("chuva", 0.0, 0.4)]),
    dict(at="no Centro-Oeste, no Sudeste e no Sul.", bg=lista_card("A CHUVA CHEGA NO", ["CENTRO-OESTE", "SUDESTE", "SUL"], 2, cor=AZ), actors=[A("joana", "orgulhoso", 830, 1600, 1.0, flip=True, pose="count")],
         fg="", cam="in", fx="rain", sfx=[("tick", 0.0, 0.3), ("tick", 0.5, 0.3), ("ding", 1.0, 0.4)]),
    dict(at="Mas o pior ainda vem.", musica="suspense_pulsante", bg=amazonia(True), actors=[ev(stamp("O PIOR", VM, 540, 520, 150, -8), 0.3)], fg="", cam="zoom_out_fast", flash=True, shake=True,
         trans="flash", sfx=[("rufo", 0.0, 0.4), ("impact", 0.3, 0.5)]),
    dict(at="Se a floresta perder árvore demais,", bg=amazonia(False), actors=[A("fazendeiro", "convencido", 300, s=1.35, pose="hips"), A("iara_c", "furioso", 780, s=1.35, flip=True, pose="point")],
         fg=say(780, 560, "PARA!", 300, 150, 80), fg_delay=0.5, cam="pan_l", sfx=[("vento", 0.0, 0.35), ("pop", 0.5, 0.35)]),
    dict(at="pesquisadores calculam", bg=laboratorio(), actors=[A("prof_zeca", "pensativo", 540, 2050, 2.6, no_gesture=True)], fg=label("CÁLCULO", 330, 150, AM), fg_delay=0.1, cam="punch",
         sfx=[("pencil", 0.0, 0.4)]),
    dict(at="que ela pode passar de um ponto sem volta", bg=contador_card("20-24%", "DESMATADO", cor=VM, sub="+ CALOR = SEM VOLTA"), actors=[A("iara_c", "apavorado", 830, 1600, 1.0, flip=True, pose="scared", expr2="gritando"), ev(stamp("CUIDADO", AM, 540, 300, 90, 6), 0.4), ev(stamp("SEM VOLTA", VM, 540, 1450, 120, -8), 1.0), ev(stamp("!!!", VM, 250, 1250, 120, -8), 1.6)],
         fg="", cam="in", sfx=[("heartbeat", 0.0, 0.4), ("pop", 0.4, 0.35), ("impact", 1.0, 0.45), ("pop", 1.6, 0.35)]),
    dict(at="e virar savana seca.", bg=antes_depois_card("FLORESTA", "SAVANA", c1=VF, c2=LJ), actors=[A("iara_c", "sad", 830, 1600, 1.0, flip=True, pose="tired")], fg="", cam="dolly",
         sfx=[("swoosh_down", 0.0, 0.4)]),
    dict(at="Aí o rio voador enfraquece.", bg=rios_voadores(False), actors=[A("tiago_kid", "sad", 540, 1550, 1.5, anim="cai")], fg=label("ENFRAQUECE", 330, 130, LJ), fg_delay=0.2,
         cam="down", sfx=[("fracasso", 0.2, 0.35)]),
    dict(at="A chuva que enche as represas de São Paulo", bg=represa(0.9), actors=[A("dani", "happy", 300, s=1.35, pose="wave")], fg=label("SÃO PAULO", 330, 140, AZ), fg_delay=0.1,
         cam="pan_r", sfx=[("splash", 0.1, 0.35)]),
    dict(at="diminui.", bg=represa(0.15), actors=[A("dani", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("BAIXOU!", VM, 540, 480, 140, -8), fg_delay=0.1, cam="punch", shake=True,
         sfx=[("impact", 0.1, 0.5)]),
    dict(at="A soja do Mato Grosso sofre.", bg=soja(True), actors=[A("fazendeiro", "suplicante", 540, s=1.6, pose="head_hold")], fg=label("SOJA", 330, 180, AM) + stamp("SECA", VM, 820, 560, 100, 10),
         fg_delay=0.3, cam="dolly", fx="dust", sfx=[("vento", 0.0, 0.35), ("carimbo", 0.3, 0.4)]),
    dict(at="O café de Minas também.", bg=fazenda_dia(), actors=[A("vovo_lu", "sad", 330, s=1.35, pose="tired"), pr(coffee(0, 0, 1.2), 780, 1150, 300, 300, 0.2)],
         fg=label("CAFÉ", 330, 180, LJ), fg_delay=0.1, cam="pan_l", sfx=[("pop", 0.2, 0.35)]),
    dict(at="E o calor sobe pra todo mundo.", bg=city("day"), actors=[A("leo", "tonto", 260, s=1.3, anim="panico"), A("malu", "gritando", 560, s=1.3, pose="head_hold"), A("caio", "entediado", 860, s=1.3, flip=True, pose="tired")],
         fg=label("CALOR!", 330, 170, VM), fg_delay=0.1, cam="zoom_out_fast", tint="red", shake=True, fx="embers", sfx=[("fogo", 0.0, 0.4)]),
    dict(at="A boa notícia:", musica="01_curioso_marimba", bg=amazonia(False), actors=[A("iara_c", "orgulhoso", 540, 1550, 1.6, anim="pula")], fg=stamp("BOA NOTÍCIA", VD, 540, 480, 90, -8), fg_delay=0.1,
         cam="punch", fx="confetti", sfx=[("fanfarra", 0.1, 0.4)]),
    dict(at="ainda dá tempo de evitar.", bg=mito_verdade_card("Ainda dá tempo de evitar", True), actors=[A("iara_c", "aliviado", 820, 1600, 1.0, flip=True, pose="victory")], fg="", cam="in",
         sfx=[("carimbo", 0.3, 0.45)]),
    dict(at="Você prefere mais floresta", bg=versus_card("FLORESTA", "PASTO", c1=VF, c2=LJ, sub1="RIO VOADOR", sub2="MAIS BOI"), fg="", cam="dolly", sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="ou mais pasto?", bg=fazenda_dia(), actors=[B(lambda t: cow(0, 0, 1.6, t=t), 700, 1300, w=700, h=600), A("tiago_kid", "confuso", 260, s=1.4, pose="shrug")],
         fg=label("E VOCÊ?", 330, 160, AM), fg_delay=0.1, cam="pan_r", sfx=[("ding", 0.1, 0.4)]),
    dict(at="Porque se o ponto sem volta chegar,", bg=amazonia(True), actors=[A("iara_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg="", cam="punch", auto_sfx=False,
         sfx=[("heartbeat", 0.0, 0.5)]),
    dict(at="a Amazônia secou.", bg=amazonia(True), actors=[A("iara_c", "gritando", 330, 1560, 1.45, pose="head_hold")], fg=label("SECOU", 330, 170, VM), fg_delay=0.0, cam="zoom_out_fast",
         flash=True, fx="dust", sfx=[("boom", 0.0, 0.5)]),
    dict(at="E a sua torneira também.", bg=amazonia(True), actors=[TOR(540, 1000, 1.8, 0.0)], fg=label("E SE A AMAZÔNIA", 230, 92, AM) + label("SECASSE?", 360, 140, VM), fg_delay=0.1,
         cam="punch", sfx=[("impact", 0.1, 0.45)]),
]
