from scene_base import *
from bg5 import stamp
from bg10 import say
from bg28 import contador_card, versus_card, mito_verdade_card, antes_depois_card, supermercado, laboratorio, escritorio
from bg32 import tela_noticia
from bg37 import cafezal, aeroporto
from bg38 import padaria, xicara, saca_cafe

LOOK = "pastel"
AM, VM, VD, AZ, RS, LJ, RX, BR, CF = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a", "#c08aff", "#f8f4ec", "#a8643a"


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


XIC = lambda cx, cy, s=1.0, t=0.2, cheia=False: pr(xicara(0, 60, s, cheia), cx, cy, int(420 * s), int(460 * s), t)
SACA = lambda cx, cy, s=1.0, t=0.2, txt="CAFÉ": pr(saca_cafe(0, 170, s, txt), cx, cy, int(320 * s), int(380 * s), t)

# fichas (iguais do início ao fim): Dani do Café (barista_c) = black power, avental marrom (protagonista nova);
# Seu Bento (cafeicultor_c) = chapéu de palha, camisa vermelha, bigode; Gui = "você"; cientista; Dona Cida no mercado
SCENES = [
    # GANCHO — a consequência já acontecendo: a padaria sem café, xícara vazia
    dict(at="O café do Brasil acabou.", musica="10_sambinha", bg=padaria(), actors=[A("barista_c", "gritando", 300, 1600, 1.3, pose="head_hold", enter=None), XIC(760, 1080, 1.2, 0.0)],
         fg=label("E SE O CAFÉ", 200, 104, CF) + label("ACABASSE?", 320, 110, VM), fg_delay=0, fg_enter=False, cam="in", flash=True, shake=True, trans="cut",
         sfx=[("boom", 0.0, 0.55), ("fracasso", 0.3, 0.35)]),
    dict(at="E a sua xícara", bg=padaria(), actors=[XIC(540, 1000, 1.9, 0.0)], fg=stamp("VAZIA!", VM, 540, 480, 150, -8), fg_delay=0.3,
         cam="punch", sfx=[("carimbo", 0.3, 0.45)]),
    dict(at="ficou vazia.", bg=padaria(), actors=[A("gui", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg=label("VOCÊ", 330, 180, AZ), fg_delay=0.0,
         cam="dolly", sfx=[("duvida", 0.1, 0.4)]),
    dict(at='É um "e se",', bg=mito_verdade_card("Isso tem base em estudo", True), actors=[A("barista_c", "pensativo", 830, 1640, 0.9, flip=True, pose="think")], fg="", cam="in",
         sfx=[("rufo", 0.0, 0.35), ("carimbo", 0.6, 0.45)]),
    dict(at="mas com base em estudo.", bg=padaria(), actors=[A("barista_c", "convencido", 540, s=1.6, pose="count")], fg=label("DANI", 330, 190, CF) + label("versão animada do ImaginaSó", 1840, 36, BR), fg_delay=0.0,
         cam="pan_r", sfx=[("pop", 0.0, 0.4)]),
    dict(at="O Brasil é o maior produtor", bg=cafezal(), actors=[A("cafeicultor_c", "orgulhoso", 420, s=1.5, pose="hips"), SACA(850, 1300, 0.9, 0.3)], fg=label("SEU BENTO", 330, 150, VM), fg_delay=0.1,
         cam="zoom_out_fast", sfx=[("passarinho", 0.0, 0.3), ("pop", 0.3, 0.35)]),
    dict(at="e exportador de café do mundo.", bg=contador_card("Nº 1", "DO MUNDO", cor=CF, sub="PRODUTOR E EXPORTADOR"), actors=[SACA(830, 1560, 0.6, 0.2)], fg="", cam="dolly",
         fx="confetti", sfx=[("fanfarra", 0.2, 0.4)]),
    dict(at="Só que o café arábica,", bg=cafezal(), actors=[A("cafeicultor_c", "pensativo", 540, s=1.6, pose="think")], fg=label("ARÁBICA", 330, 180, VD), fg_delay=0.1,
         cam="pan_l", fx="leaves", sfx=[("vento", 0.0, 0.3)]),
    dict(at="o mais plantado aqui, é sensível:", bg=cafezal(), actors=[A("cafeicultor_c", "desconfiado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("SENSÍVEL", LJ, 540, 480, 120, -8), fg_delay=0.5,
         cam="punch", sfx=[("carimbo", 0.5, 0.45)]),
    dict(at="calor e seca estragam a flor.", bg=cafezal(cinza=True), actors=[A("cafeicultor_c", "apavorado", 540, 1560, 1.5, anim="panico")], fg=label("CALOR + SECA", 330, 120, VM), fg_delay=0.2,
         cam="up", tint="red", fx="dust", sfx=[("fogo", 0.0, 0.35), ("susto", 0.4, 0.35)]),
    dict(at="Um relatório do Rabobank diz que,", musica="03_ciencia_ukulele", bg=tela_noticia("CAFÉ EM RISCO", "RELATÓRIO DO RABOBANK", VM), fg="", cam="in",
         sfx=[("camera", 0.0, 0.35), ("paper", 0.4, 0.35)]),
    dict(at="até dois mil e cinquenta,", bg=contador_card("2050", "O PRAZO", cor=AZ, sub="FALTAM 24 ANOS"), actors=[A("barista_c", "apavorado", 830, 1640, 0.9, flip=True, pose="scared")], fg="", cam="dolly",
         sfx=[("tick", 0.0, 0.35), ("tick", 0.5, 0.3)]),
    dict(at="um quinto das áreas de arábica do mundo", bg=contador_card("1/5", "DAS ÁREAS", cor=VM, sub="DO MUNDO"), actors=[SACA(830, 1560, 0.55, 0.3)], fg=stamp("DO MUNDO", VM, 300, 1560, 80, 8), fg_delay=0.8, cam="in",
         sfx=[("timpano", 0.0, 0.4), ("pop", 0.3, 0.3), ("carimbo", 0.8, 0.4)]),
    dict(at="pode não servir mais.", bg=cafezal(cinza=True), actors=[A("cafeicultor_c", "sad", 540, 2050, 2.6, no_gesture=True)], fg=stamp("NÃO SERVE", VM, 540, 480, 110, -8), fg_delay=0.3,
         cam="punch", fx="dust", sfx=[("fracasso", 0.3, 0.4)]),
    dict(at="E um estudo brasileiro calcula que", bg=laboratorio(), actors=[A("cientista", "pensativo", 540, s=1.6, pose="point_up")], fg=label("ESTUDO", 330, 160, AZ) + label("BRASILEIRO", 470, 110, VD), fg_delay=0.1,
         cam="pan_r", fx="sparkle", sfx=[("click", 0.0, 0.35), ("ding", 0.5, 0.35)]),
    dict(at="de trinta e cinco a setenta e cinco por cento", bg=contador_card("75%", "DAS LAVOURAS", cor=LJ, sub="ENTRE 35% E 75%"), actors=[A("cientista", "surprised", 830, 1640, 0.9, flip=True, pose="scared")], fg="",
         cam="zoom_out_fast", sfx=[("tick", 0.0, 0.3), ("sting", 0.7, 0.4)]),
    dict(at="das lavouras de arábica daqui", bg=cafezal(cinza=True), actors=[A("cafeicultor_c", "suplicante", 420, s=1.45, pose="open")], fg="", fg_delay=0.2,
         cam="pan_l", fx="dust", sfx=[("vento", 0.0, 0.35)]),
    dict(at="podem dar prejuízo até o fim do século.", bg=cafezal(cinza=True), actors=[A("cafeicultor_c", "cry", 540, 2050, 2.6, no_gesture=True)], fg=stamp("PREJUÍZO", VM, 540, 480, 120, -8), fg_delay=0.3,
         cam="punch", shake=True, sfx=[("moeda", 0.1, 0.35), ("fracasso", 0.4, 0.4)]),
    # RE-GANCHO
    dict(at="Agora imagina sem café de vez.", musica="06_divertido", bg=padaria(), actors=[A("barista_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=label("IMAGINA...", 330, 160, AM),
         fg_delay=0.2, cam="zoom_out_fast", flash=True, trans="glitch", sfx=[("glitch", 0.0, 0.45), ("riser", 0.2, 0.35)]),
    dict(at="No primeiro dia,", bg=quarto(), actors=[A("gui", "tonto", 540, 1560, 1.5, anim="cai")], fg=label("DIA 1", 330, 190, AZ), fg_delay=0.0,
         cam="up", sfx=[("despertador", 0.0, 0.45)]),
    dict(at="milhões com dor de cabeça", bg=escritorio(), actors=[A("gui", "furioso", 540, 2050, 2.6, no_gesture=True, expr2="tonto")], fg=stamp("AI!", VM, 540, 480, 170, -8), fg_delay=0.3,
         cam="punch", shake=True, sfx=[("tontura", 0.2, 0.4), ("impact", 0.3, 0.35)]),
    dict(at="e sono.", bg=escritorio(), actors=[A("gui", "dormindo", 300, s=1.3, pose="tired"), A("dona_cida", "dormindo", 780, s=1.3, flip=True, pose="tired")], fg=label("ZZZ", 330, 190, RX), fg_delay=0.1,
         cam="pan_r", tint="gray", sfx=[("ronco", 0.0, 0.45)]),
    dict(at="A padaria troca o cafezinho por chá.", bg=padaria(), actors=[A("barista_c", "convencido", 360, s=1.45, pose="point"), XIC(800, 1100, 1.0, 0.3)], fg=say(380, 600, "SÓ TEM CHÁ!", 420, 150, 54), fg_delay=0.3,
         cam="dolly", sfx=[("sino", 0.0, 0.35), ("badumtss", 0.8, 0.35)]),
    dict(at="E o país perde um dinheirão:", bg=cafezal(cinza=True), actors=[A("cafeicultor_c", "furioso", 540, s=1.6, pose="fist_up")], fg=stamp("DINHEIRÃO", VM, 540, 480, 110, -8), fg_delay=0.3,
         cam="orbit", sfx=[("moeda", 0.1, 0.4), ("carimbo", 0.3, 0.4)]),
    dict(at="em dois mil e vinte e cinco,", bg=contador_card("2025", "O ANO", cor=AZ, sub="EXPORTAÇÃO DE CAFÉ"), actors=[A("cafeicultor_c", "pensativo", 830, 1640, 0.9, flip=True, pose="count")], fg="", cam="dolly",
         sfx=[("tick", 0.0, 0.35), ("ding", 0.6, 0.35)]),
    dict(at="o café rendeu um recorde", bg=contador_card("15 BI", "DE DÓLARES", cor=VD, sub="RECORDE EM 2025"), actors=[SACA(830, 1560, 0.6, 0.2), SACA(250, 1560, 0.6, 0.6)],
         fg=stamp("RECORDE", VD, 540, 1250, 100, -8), fg_delay=0.9, cam="in", fx="confetti", sfx=[("moeda", 0.0, 0.4), ("moeda", 0.6, 0.35), ("fanfarra", 0.9, 0.35)]),
    dict(at="de quinze bilhões de dólares lá fora.", bg=aeroporto(parado=False), actors=[SACA(300, 1250, 0.9, 0.0), SACA(560, 1250, 0.9, 0.2), SACA(820, 1250, 0.9, 0.4)], fg=label("LÁ FORA", 330, 170, AM), fg_delay=0.2,
         cam="pan_l", sfx=[("motor", 0.0, 0.35), ("pop", 0.4, 0.3)]),
    dict(at="O preço já deu uma prévia:", bg=supermercado(), actors=[A("dona_cida", "surprised", 540, s=1.6, pose="head_hold")], fg=label("DONA CIDA", 330, 150, RS), fg_delay=0.1,
         cam="up", sfx=[("susto", 0.2, 0.4)]),
    dict(at="a saca custou mais que o dobro", bg=antes_depois_card("2023", "2025", c1=VD, c2=VM), actors=[SACA(810, 1500, 0.8, 0.3, "x2")], fg=stamp("x2", VM, 540, 1000, 220, -8), fg_delay=0.8,
         cam="dolly", sfx=[("whoosh", 0.0, 0.4), ("pop", 0.3, 0.3), ("carimbo", 0.8, 0.45)]),
    dict(at="de dois mil e vinte e três.", bg=supermercado(), actors=[A("dona_cida", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=stamp("CARO!", VM, 540, 480, 160, -8), fg_delay=0.3,
         cam="punch", shake=True, sfx=[("carimbo", 0.3, 0.45), ("moeda", 0.6, 0.3)]),
    dict(at="E aí vem a parte boa.", musica="07_maravilha", bg=cafezal(), actors=[A("barista_c", "rindo", 540, 1560, 1.6, anim="pula")], fg=label("PARTE BOA", 330, 160, VD),
         fg_delay=0.1, cam="zoom_out_fast", flash=True, fx="sparkle", sfx=[("ding", 0.0, 0.45), ("aplauso", 0.3, 0.3)]),
    dict(at="Café plantado na sombra de árvores", bg=floresta("day"), actors=[A("cafeicultor_c", "encantado", 540, s=1.6, pose="arms_wide")], fg=label("NA SOMBRA", 330, 160, VD), fg_delay=0.2,
         cam="pan_r", fx="leaves", sfx=[("passarinho", 0.0, 0.35)]),
    dict(at="pode salvar até três quartos das lavouras", bg=contador_card("3/4", "DAS LAVOURAS", cor=VD, sub="PODEM SER SALVAS"), actors=[A("cafeicultor_c", "orgulhoso", 830, 1640, 0.9, flip=True, pose="victory")], fg="",
         cam="in", sfx=[("subida", 0.0, 0.4), ("ding", 0.8, 0.4)]),
    dict(at="até dois mil e cinquenta.", bg=cafezal(), actors=[A("cafeicultor_c", "gargalhada", 540, 1560, 1.6, anim="danca")], fg=stamp("SALVO!", VD, 540, 480, 150, -8), fg_delay=0.3,
         cam="orbit", fx="confetti", sfx=[("fanfarra", 0.2, 0.45)]),
    dict(at="Você trocaria por chá", bg=versus_card("CHÁ", "CHIMARRÃO", c1=LJ, c2=VD, sub1="DA PADARIA", sub2="DO SUL"), fg="", cam="in",
         sfx=[("whoosh", 0.0, 0.4), ("pop", 0.6, 0.35)]),
    dict(at="ou por chimarrão?", bg=padaria(), actors=[A("barista_c", "piscadinha", 300, s=1.35, pose="point"), A("gui", "confuso", 780, s=1.35, flip=True, pose="shrug")],
         fg=label("E VOCÊ?", 330, 160, AM), fg_delay=0.1, cam="pan_l", sfx=[("ding", 0.1, 0.4)]),
    dict(at='Porque nesse "e se",', bg=padaria(), actors=[A("gui", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg="", cam="punch",
         sfx=[("heartbeat", 0.0, 0.35)]),
    dict(at="o café do Brasil acabou.", bg=padaria(), actors=[A("barista_c", "gritando", 300, 1600, 1.3, pose="head_hold"), XIC(760, 1080, 1.2, 0.0)],
         fg=label("E SE O CAFÉ", 200, 104, CF) + label("ACABASSE?", 320, 110, VM), fg_delay=0.0, cam="zoom_out_fast", flash=True, sfx=[("boom", 0.0, 0.5)]),
]
