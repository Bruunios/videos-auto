from scene_base import *
from bg32 import *

LOOK = "quente"
AM, VM, VD, AZ, RS, LJ, VE = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a", "#7ab0a0"


def ev(svg, t_in):
    return P(svg, 0, 0, 1080, 1920, "float", enter="pop", t_in=t_in)


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


SCENES = [
    # GANCHO — o garoto já adulto, transformado, de frente para a Pitou; nome do anime
    dict(at="O herói criança virou", bg=floresta_quimera(True), actors=[A("gon_adulto_c", "angry", 350, 2000, 2.15, pose="fist_up"), A("pitou_c", "scared", 820, 1820, 1.35, flip=True, pose="scared")],
         fg=label("HUNTER X HUNTER", 210, 100, AM) + label("A REVIRAVOLTA", 320, 80, "#f8f4ec") + stamp("SPOILER", VM, 830, 1840, 80, -10),
         fg_delay=0, fg_enter=False, cam="zoom_out_fast", flash=True, shake=True, fx="embers", trans="cut", sfx=[("boom", 0.0, 0.55), ("whoosh", 0.4, 0.4)]),
    dict(at="um monstro por vingança.", bg=floresta_quimera(True, 9), actors=[A("gon_adulto_c", "angry", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("VINGANÇA", VM, 540, 480, 130, -8), fg_delay=0.2, cam="punch", shake=True, tint="red", sfx=[("impact", 0.2, 0.5)]),
    dict(at="E pagou", bg=floresta_quimera(True, 4), actors=[A("gon_c", "sad", 540, 2050, 2.6, no_gesture=True)], fg=stamp("PAGOU CARO", AM, 540, 480, 120, -8),
         fg_delay=0.1, cam="punch", shake=True, sfx=[("impact", 0.1, 0.45)]),
    dict(at="com o próprio futuro.", bg=antes_depois_card("CRIANÇA", "ADULTO", c1=AZ, c2=VM), actors=[A("gon_c", "sad", 830, 1900, 0.95, flip=True, pose="tired"),
         ev(stamp("SEM FUTURO", "#141826", 540, 1150, 110, -8), 0.4)], fg="", cam="in", sfx=[("whoosh", 0.0, 0.4), ("impact", 0.4, 0.4)]),
    dict(at="O Gon só queria achar o pai.", bg=fazenda_dia(), actors=[A("gon_c", "happy", 540, s=1.8, pose="point_up")],
         fg=label("GON", 330, 200, VD) + say(800, 620, "CADÊ MEU PAI?", 380, 150, 54), fg_delay=0.0, cam="dolly", fx="leaves", sfx=[("sparkle", 0.0, 0.4), ("pop", 0.5, 0.3)]),
    dict(at="No caminho, ele conhece o Kite,", bg=floresta_magica(), actors=[A("gon_c", "surprised", 300, s=1.5, pose="arms_wide"), A("kite_c", "neutral", 780, s=1.4, flip=True, pose="lean")],
         fg=label("KITE", 330, 190, VE), fg_delay=0.5, cam="pan_r", fx="fireflies", sfx=[("whoosh", 0.0, 0.4), ("pop", 0.5, 0.3)]),
    dict(at="um caçador que vira o mestre dele.", bg=floresta_magica(), actors=[A("kite_c", "happy", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("MESTRE", AM, 540, 500, 140, -8), fg_delay=0.4, cam="punch", sfx=[("impact", 0.4, 0.4)]),
    dict(at="Até que surgem as Formigas Quimera,", bg=palacio_formigas(), actors=[A("rei_formiga_c", "angry", 540, s=1.7, pose="arms_wide")],
         fg=label("FORMIGAS QUIMERA", 430, 85, VD), fg_delay=0.0, cam="zoom_out_fast", flash=True, trans="glitch", fx="dust", sfx=[("glitch", 0.0, 0.4), ("boom", 0.2, 0.5)]),
    dict(at="monstros que devoram gente.", bg=palacio_formigas(3), actors=[A("rei_formiga_c", "angry", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("PERIGO", VM, 540, 480, 150, -8), fg_delay=0.3, cam="punch", shake=True, tint="red", sfx=[("impact", 0.3, 0.5)]),
    dict(at="O Kite manda o Gon e o Killua fugirem.", bg=floresta_quimera(True), actors=[A("gon_c", "scared", 220, s=1.3, pose="run1"), A("killua_c", "scared", 470, s=1.3, pose="run2"),
         A("kite_c", "determined", 820, s=1.45, flip=True, pose="point")], fg=say(800, 560, "FUJAM!", 360, 160, 80) + label("KILLUA", 1200, 110, AZ), fg_delay=0.3,
         cam="pan_l", fx="speed", sfx=[("whoosh", 0.0, 0.5), ("pop", 0.3, 0.3)]),
    dict(at="E fica para trás, sozinho,", bg=floresta_quimera(True, 7), actors=[A("kite_c", "determined", 540, s=1.6, pose="cross")],
         fg=label("SOZINHO", 330, 160, AM), fg_delay=0.0, cam="dolly", fx="fireflies", tint="night", sfx=[("swoosh_down", 0.0, 0.4)]),
    dict(at="contra a Pitou,", bg=floresta_quimera(True, 2), actors=[A("pitou_c", "happy", 540, 2050, 2.6, no_gesture=True)],
         fg=label("PITOU", 330, 190, VE), fg_delay=0.0, cam="punch", flash=True, shake=True, trans="flash", sfx=[("boom", 0.0, 0.5)]),
    dict(at="a guarda real do Rei.", bg=palacio_formigas(), actors=[A("pitou_c", "neutral", 330, s=1.4, pose="salute"), A("rei_formiga_c", "neutral", 780, s=1.55, flip=True, pose="cross")],
         fg=stamp("GUARDA REAL", AM, 540, 520, 110, -8), fg_delay=0.4, cam="orbit", sfx=[("impact", 0.4, 0.4)]),
    dict(at="Quando o Gon volta,", bg=floresta_quimera(False, 5), actors=[A("gon_c", "surprised", 540, s=1.7, pose="run1")], fg=label("ELE VOLTA", 330, 150, LJ), fg_delay=0.0,
         cam="pan_r", fx="leaves", sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="o Kite não está mais vivo.", bg=floresta_quimera(False, 5), actors=[A("gon_c", "sad", 540, 2050, 2.6, no_gesture=True), pr(broken_heart(0, 0, 1.5), 840, 700, 300, 300, 0.5)],
         fg="", cam="down", flash=True, tint="night", fx="rain", sfx=[("swoosh_down", 0.0, 0.5), ("impact", 0.5, 0.5)]),
    dict(at="Pior: o corpo dele virou boneco de treino.", bg=palacio_formigas(5), actors=[A("pitou_c", "happy", 330, s=1.4, pose="point"), A("kite_c", "closed", 780, s=1.35, flip=True, pose="tired")],
         fg=stamp("BONECO", VM, 540, 520, 150, -8), fg_delay=1.0, cam="dolly", tint="red", sfx=[("glitch", 0.0, 0.35), ("impact", 1.0, 0.45)]),
    dict(at="O Gon jura acabar com a Pitou.", bg=floresta_quimera(True, 11), actors=[A("gon_c", "angry", 540, s=1.7, pose="fist_up")], fg=stamp("EU JURO", VM, 540, 500, 140, -8), fg_delay=0.6,
         cam="in", fx="embers", sfx=[("riser", 0.0, 0.5), ("impact", 0.6, 0.45)]),
    # RE-GANCHO
    dict(at="E aí tudo vira de cabeça para baixo.", bg=palacio_formigas(8), fg=label("E AÍ TUDO", 1100, 120, AM) + label("VIRA DO AVESSO", 1240, 100, VM), fg_delay=0.1,
         actors=[A("gon_c", "angry", 540, 1720, 1.1, pose="cross"), ev(stamp("REVIRAVOLTA", RS, 540, 1830, 90, -8), 0.5)], cam="orbit", shake=True, trans="whip_v",
         sfx=[("glitch", 0.0, 0.45), ("boom", 0.5, 0.45)]),
    dict(at="Ele acha a Pitou curando uma menina,", bg=quarto_tabuleiro(), actors=[A("pitou_c", "sad", 330, s=1.4, pose="reach"), L("komugi_c", "closed", 760, 1400, 1.2)],
         fg=label("CURANDO?", 330, 150, VD), fg_delay=0.8, cam="pan_l", fx="sparkle", sfx=[("sparkle", 0.2, 0.45), ("pop", 0.8, 0.3)]),
    dict(at="e espera, frio,", bg=quarto_tabuleiro(), actors=[A("gon_c", "neutral", 540, 2050, 2.6, no_gesture=True)], fg=stamp("FRIO", AZ, 540, 480, 170, -8), fg_delay=0.3,
         cam="punch", tint="night", sfx=[("heartbeat", 0.0, 0.5), ("impact", 0.3, 0.45)]),
    dict(at="sem nenhuma emoção.", bg=contador_card("0", "EMOÇÃO", cor=AZ, sub="NO ROSTO DO GON"), actors=[A("gon_c", "neutral", 840, 1900, 0.9, flip=True, pose="cross"), ev(stamp("GELO", "#e5383b", 300, 1300, 110, -8), 0.5)],
         fg="", cam="in", sfx=[("tick", 0.0, 0.3), ("impact", 0.5, 0.35)]),
    dict(at="Nem o Killua reconhece o amigo.", bg=palacio_formigas(4), actors=[A("killua_c", "scared", 330, s=1.45, pose="shy"), A("gon_c", "neutral", 780, s=1.45, flip=True, pose="cross"),
         pr(qm(0, 0, 260, AM), 330, 700, 200, 260, 0.5)], fg=label("QUEM É VOCÊ?", 330, 120, AZ), fg_delay=0.0, cam="orbit", sfx=[("pop", 0.5, 0.35)]),
    dict(at="Então o Gon faz um pacto:", bg=magic_circle(540, 960, 2.2, VM) if False else floresta_quimera(True, 13), actors=[A("gon_c", "determined", 540, s=1.7, pose="arms_wide")],
         fg=stamp("O PACTO", VM, 540, 500, 150, -8), fg_delay=0.6, cam="up", fx="embers", sfx=[("riser", 0.0, 0.5), ("boom", 0.6, 0.45)]),
    dict(at="troca todo o poder que teria na vida inteira", bg=versus_card("VIDA TODA", "1 MOMENTO", c1=AZ, c2=VM, sub1="de poder", sub2="agora"),
         actors=[A("gon_c", "determined", 830, 1900, 0.95, flip=True, pose="point"), ev(stamp("TUDO", "#141826", 300, 760, 120, -8), 0.5), ev(stamp("AGORA", "#141826", 760, 1250, 110, 8), 1.2)],
         fg="", cam="in", sfx=[("tick", 0.0, 0.3), ("impact", 0.5, 0.35), ("impact", 1.2, 0.4)]),
    dict(at="por um único momento.", bg=contador_card("1", "MOMENTO", cor=VM, sub="E NADA DEPOIS"), fg="", cam="punch", sfx=[("boom", 0.2, 0.45)]),
    dict(at="O corpo dele cresce", bg=floresta_quimera(True, 13), actors=[A("gon_c", "angry", 540, s=1.4, pose="flex")], fg=label("CRESCE...", 330, 150, AM), fg_delay=0.0,
         cam="zoom_out_fast", flash=True, shake=True, fx="embers", sfx=[("riser", 0.0, 0.5)]),
    dict(at="e vira adulto.", bg=floresta_quimera(True, 13), actors=[A("gon_adulto_c", "angry", 540, s=1.8, pose="victory")], fg=stamp("ADULTO", VM, 540, 500, 160, -8), fg_delay=0.2,
         cam="punch", flash=True, shake=True, fx="embers", trans="flash", sfx=[("boom", 0.0, 0.6), ("impact", 0.2, 0.45)]),
    dict(at="Ele derrota a Pitou", bg=floresta_quimera(True, 3), actors=[A("gon_adulto_c", "angry", 330, s=1.55, pose="point"), A("pitou_c", "scared", 790, s=1.4, flip=True, pose="scared")],
         fg="", cam="pan_r", shake=True, fx="speed", sfx=[("whoosh", 0.0, 0.4), ("impact", 0.4, 0.5)]),
    dict(at="sem dar chance.", bg=floresta_quimera(True, 3), actors=[A("gon_adulto_c", "angry", 540, 2050, 2.6, no_gesture=True)], fg=stamp("SEM CHANCE", VM, 540, 480, 120, -8),
         fg_delay=0.2, cam="punch", flash=True, shake=True, tint="red", sfx=[("boom", 0.0, 0.5)]),
    dict(at="Mas perde um braço", bg=floresta_quimera(True, 6), actors=[A("gon_adulto_c", "sad", 540, s=1.6, pose="tired", bandage=True)], fg=stamp("O PREÇO", VM, 540, 500, 150, -8),
         fg_delay=0.3, cam="down", flash=True, tint="night", sfx=[("swoosh_down", 0.0, 0.5), ("impact", 0.3, 0.5)]),
    dict(at="e quase morre.", bg=hospital_room(True), actors=[L("gon_c", "closed", 560, 1350, 1.4)], fg=label("QUASE MORRE", 330, 120, VM), fg_delay=0.0, cam="dolly",
         tint="night", sfx=[("heartbeat", 0.0, 0.6)]),
    dict(at="Só a irmã do Killua,", bg=hospital_room(True), actors=[A("killua_c", "determined", 330, s=1.45, pose="reach"), A("alluka_c", "neutral", 770, s=1.45, flip=True, pose="shy")],
         fg=label("A IRMÃ", 330, 160, RS), fg_delay=0.0, cam="pan_l", sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="a Alluka,", bg=hospital_room(True), actors=[A("alluka_c", "happy", 540, 2050, 2.6, no_gesture=True)], fg=label("ALLUKA", 330, 180, RS), fg_delay=0.0, cam="punch",
         fx="sparkle", sfx=[("sparkle", 0.0, 0.45)]),
    dict(at="consegue salvar ele.", bg=hospital_room(False), actors=[A("gon_c", "happy", 330, s=1.45, pose="victory"), A("killua_c", "happy", 760, s=1.45, flip=True, pose="arms_wide"), heartP(540, 640, 1.3, 0.4)],
         fg=stamp("SALVO", VD, 540, 520, 150, -8), fg_delay=0.5, cam="orbit", fx="sparkle", sfx=[("sparkle", 0.0, 0.4), ("impact", 0.5, 0.4)]),
    dict(at="Você faria o pacto", bg=versus_card("PACTO", "DEIXAR", c1=VM, c2=VD, sub1="vingança", sub2="futuro"),
         actors=[A("gon_c", "neutral", 830, 1900, 0.95, flip=True, pose="think")], fg="", cam="in", sfx=[("tick", 0.0, 0.3), ("tick", 0.5, 0.3)]),
    dict(at="ou deixaria a vingança para lá?", bg=floresta_magica(), actors=[A("killua_c", "surprised", 540, 2050, 2.6, no_gesture=True), pr(qm(0, 0, 260, AM), 860, 700, 200, 260, 0.3)],
         fg=label("COMENTA", 330, 160, AM), fg_delay=0.0, cam="punch", fx="fireflies", sfx=[("pop", 0.3, 0.4)]),
    dict(at="Porque às vezes,", bg=floresta_quimera(True), actors=[A("gon_c", "angry", 540, s=1.6, pose="fist_up")], fg="", cam="dolly", fx="embers", sfx=[("riser", 0.0, 0.5)]),
    dict(at="o herói criança...", bg=floresta_quimera(True), actors=[A("gon_adulto_c", "angry", 350, 2000, 2.15, pose="fist_up"), A("pitou_c", "scared", 820, 1820, 1.35, flip=True, pose="scared")],
         fg=label("HUNTER X HUNTER", 210, 100, AM), fg_delay=0.0, cam="in", fx="embers", sfx=[("whoosh", 0.0, 0.4)]),
]
