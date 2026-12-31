import math
from scene_base import *
from bg5 import stamp
from bg10 import say
from bg28 import contador_card, versus_card, timeline_card, mito_verdade_card, fazenda_dia
from bg44 import (avenida_sp, predios_balanco, gelatina, copo, mapa_placas, sismografo, tunel_metro, casinha_sertao, mesa, ondas_chao, placa_proibido)

LOOK = "frio"
AM, VM, VD, AZ, RS, LJ, RX, BR = "#ffd23a", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ab0", "#ff8a1e", "#b07aff", "#f8f4ec"

# fichas: ravi (camisa clara de gola vermelha, trabalha na avenida) = protagonista | pri (vestido rosa) | seu_tonho (morador do sertão, careca grisalho)
EIS = stamp("E SE...?", AM, 540, 1810, 80, -4)
PB = lambda cx, feet, s=1.0, amp=1.0, noite=False: B(lambda t: predios_balanco(0, 640 * s, s, t=t, amp=amp, noite=noite), cx, feet - 640 * s, w=int(1100 * s), h=int(1400 * s))
GEL = lambda cx, cy, s=1.0, amp=1.0: B(lambda t: gelatina(0, 110 * s, s, t=t, amp=amp), cx, cy, w=int(460 * s), h=int(320 * s))
SIS = lambda cx, cy, s=1.0, forte=1.0: B(lambda t: sismografo(0, 0, s, t=t, forte=forte), cx, cy, w=int(860 * s), h=int(700 * s))
ONDA = lambda cy, t0=0: B(lambda t: ondas_chao(0, 0, 1, t=t), 540, cy, w=1200, h=200)
COPO = lambda cx, cy, s=1.0: B(lambda t: copo(0, 120 * s, s, t=t), cx, cy, w=int(220 * s), h=int(300 * s))

SCENES = [
    # GANCHO — a consequência absurda já acontecendo
    dict(at="Os prédios da Paulista", musica="01_suspense_pulsante", bg=avenida_sp(), actors=[PB(540, 1260, .95, amp=1.6), A("ravi", "apavorado", 540, 1560, 1.1, anim="panico")],
         fg=label("TERREMOTO", 300, 140, VM) + EIS, fg_delay=0, fg_enter=False, cam="punch", flash=True, shake=True, trans="cut", sfx=[("boom", 0.0, 0.5), ("trovao", 0.2, 0.35)]),
    dict(at="balançando como gelatina.", bg=avenida_sp(), actors=[PB(540, 1260, .85, amp=1.4), GEL(540, 1150, 1.7, 1.5)], fg=label("GELATINA", 300, 150, RS), fg_delay=0.1, cam="in", shake=True,
         sfx=[("mola", 0.0, 0.4), ("boing", 0.6, 0.3)]),
    dict(at="E se um terremoto", bg=avenida_sp(), actors=[SIS(540, 900, 1.0, 1.8)], fg=label("E SE...?", 300, 170, AM) + label("versão animada do ImaginaSó", 1840, 34, BR), fg_delay=0.05, cam="dolly", shake=True,
         sfx=[("impact", 0.0, 0.4)]),
    dict(at="atingisse São Paulo?", bg=city(), actors=[A("ravi", "confuso", 540, 2050, 2.6, no_gesture=True)], fg=label("SÃO PAULO", 300, 150, AZ), fg_delay=0.1, cam="zoom_out_fast", trans="whip_v",
         sfx=[("buzina", 0.0, 0.3)]),
    dict(at="É só uma hipótese.", bg=mito_verdade_card("HIPÓTESE: NÃO ESTÁ ACONTECENDO", True), actors=[A("ravi", "aliviado", 820, 1720, .75, flip=True)], fg="", cam="in", sfx=[("ding", 0.0, 0.35)]),
    # por que o Brasil quase não treme
    dict(at="O Brasil fica bem no meio", musica="02_misterio_pizzicato", bg=mapa_placas(), actors=[], fg=label("NO MEIO", 200, 140, AM), fg_delay=0.1, cam="in", trans="zoom", sfx=[("pizz", 0.0, 0.35)]),
    dict(at="da placa Sul-Americana,", bg=mapa_placas(), actors=[], fg=label("A PLACA", 270, 150, VD), fg_delay=0.1, cam="pan_l", sfx=[("marimba", 0.0, 0.35)]),
    dict(at="longe das bordas,", bg=mapa_placas(), actors=[], fg=stamp("LONGE", AZ, 700, 1300, 110, 8), fg_delay=0.2, cam="zoom_out_fast", sfx=[("whoosh", 0.0, 0.3), ("carimbo", 0.3, 0.3)]),
    dict(at="onde nascem os grandes tremores.", bg=mapa_placas(), actors=[SIS(640, 1250, .55, 1.6)], fg=label("TREMORES", 200, 140, VM), fg_delay=0.1, cam="orbit", shake=True, sfx=[("trovao", 0.0, 0.35)]),
    dict(at="Aqui, um tremor de magnitude cinco", bg=contador_card("5", "MAGNITUDE", cor=AM), actors=[A("pri", "pensativo", 820, 1720, .7, flip=True, anim="pula", expr2="desconfiado"), SIS(540, 330, .45, 1.0)], fg=stamp("MÉDIO", AM, 540, 1350, 100, -6), fg_delay=0.9, cam="punch", sfx=[("tick", 0.0, 0.3), ("ding", 0.4, 0.3), ("carimbo", 0.9, 0.3)]),
    dict(at="acontece a cada cinco anos.", bg=city(), actors=[A("pri", "entediado", 540, 1500, 1.4, pose="tired")], fg=label("A CADA", 340, 140, AM) + label("5 ANOS", 490, 140, BR), fg_delay=0.1, cam="dolly",
         sfx=[("ronco", 0.2, 0.25)]),
    dict(at="No Chile, toda semana.", bg=versus_card("BRASIL", "CHILE", c1=VD, c2=VM, sub1="5 ANOS", sub2="1 SEMANA"), actors=[], fg=stamp("TODA SEMANA", VM, 540, 560, 90, 6), fg_delay=0.5, cam="punch",
         sfx=[("whoosh", 0.0, 0.3), ("carimbo", 0.5, 0.35)]),
    # o sete embaixo de SP
    dict(at="Agora imagina um sete", musica="06_tensao", bg=contador_card("7", "MAGNITUDE", cor=VM), actors=[], fg=stamp("SETE!", VM, 540, 300, 120, -8), fg_delay=0.4, cam="punch", flash=True, shake=True,
         sfx=[("rufo", 0.0, 0.35), ("boom", 0.4, 0.45)]),
    dict(at="embaixo da maior cidade do país.", bg=avenida_sp(), actors=[PB(540, 1260, .9, amp=.4), ONDA(1500)], fg=label("EMBAIXO", 300, 150, LJ), fg_delay=0.1, cam="up", sfx=[("vento", 0.0, 0.35)]),
    dict(at="O chão começa a ondular.", bg=avenida_sp(), actors=[ONDA(1420), A("ravi", "tonto", 540, 1500, 1.4, anim="cai")], fg=stamp("ONDULANDO", AM, 540, 520, 110, -6), fg_delay=0.2, cam="orbit", shake=True,
         sfx=[("tontura", 0.0, 0.4), ("trovao", 0.3, 0.3)]),
    dict(at="Copos caem,", bg=kitchen(), actors=[COPO(380, 1200, 1.5), COPO(700, 1220, 1.3)], fg=stamp("CRASH!", VM, 540, 560, 130, 8), fg_delay=0.4, cam="punch", shake=True,
         sfx=[("queda", 0.3, 0.45)]),
    dict(at="alarmes dos carros disparam,", bg=rua_bairro(), actors=[B(lambda t: car_p(0, 0, 1.5, farol=int(t * 6) % 2 == 0), 540, 1420, w=1300, h=420)], fg=say(540, 700, "BIIIIP!", 420, 140, 64),
         fg_delay=0.1, cam="dolly", shake=True, sfx=[("buzina", 0.0, 0.45), ("buzina", 0.5, 0.35)]),
    dict(at="o metrô para no meio do túnel.", bg=tunel_metro(False), actors=[A("pri", "apavorado", 540, 1560, 1.1, pose="scared")], fg=stamp("PAROU", VM, 540, 520, 130, -8), fg_delay=0.3, cam="in", tint="night",
         sfx=[("motor", 0.0, 0.3), ("carimbo", 0.3, 0.35)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem.", bg=avenida_sp("night"), actors=[PB(540, 1260, .95, amp=1.2, noite=True)], fg=label("O PIOR...", 300, 160, VM), fg_delay=0.1, cam="zoom_out_fast", flash=True, trans="glitch",
         sfx=[("trovao", 0.0, 0.45), ("sting", 0.3, 0.35)]),
    dict(at="Cada ponto a mais na escala", bg=contador_card("+1", "PONTO NA ESCALA", cor=AZ), actors=[A("ravi", "pensativo", 820, 1720, .7, flip=True, anim="pula", expr2="apavorado")], fg=stamp("+ FORTE", LJ, 540, 300, 110, -6), fg_delay=0.8, cam="punch", shake=True, sfx=[("tick", 0.0, 0.3), ("tick", 0.5, 0.3), ("carimbo", 0.8, 0.3)]),
    dict(at="solta umas trinta e duas vezes mais energia.", bg=contador_card("32x", "MAIS ENERGIA", cor=LJ), actors=[], fg=stamp("32 VEZES", LJ, 540, 300, 100, -6), fg_delay=0.6, cam="dolly",
         sfx=[("subida", 0.0, 0.35), ("carimbo", 0.6, 0.35)]),
    dict(at="Um sete", bg=versus_card("SETE", "CINCO", c1=VM, c2=AZ), actors=[], fg="", cam="punch", sfx=[("whoosh", 0.0, 0.35)]),
    dict(at="solta mil vezes mais energia que um cinco.", bg=contador_card("1000x", "MAIS ENERGIA", cor=VM), actors=[A("ravi", "gritando", 820, 1720, .7, flip=True, anim="panico")],
         fg=stamp("MIL VEZES", VM, 540, 300, 110, 6), fg_delay=0.5, cam="zoom_out_fast", shake=True, flash=True, sfx=[("boom", 0.5, 0.45)]),
    # já aconteceu aqui
    dict(at="E isso já aconteceu aqui.", musica="05_drama_piano", bg=casinha_sertao(False), actors=[A("seu_tonho", "desconfiado", 820, 1500, 1.2, flip=True)], fg=stamp("JÁ ACONTECEU", AM, 540, 520, 96, -6), fg_delay=0.3,
         cam="in", trans="whip_v", sfx=[("carimbo", 0.3, 0.35)]),
    dict(at="Em mil novecentos e oitenta e seis,", bg=timeline_card([("1955", "6,2"), ("1986", "5,1"), ("HOJE", "?")], 1, AM), actors=[A("seu_tonho", "pensativo", 820, 1720, .7, flip=True, anim="corre", vel=(-120, 0), expr2="desconfiado")], fg=stamp("1986", AM, 700, 1150, 110, 8), fg_delay=0.9, cam="pan_r", sfx=[("tick", 0.0, 0.3), ("ding", 0.5, 0.3), ("carimbo", 0.9, 0.3)]),
    dict(at="um tremor de cinco ponto um", bg=contador_card("5,1", "MAGNITUDE", cor=LJ), actors=[SIS(540, 330, .5, 1.2), A("seu_tonho", "apavorado", 820, 1720, .7, flip=True, anim="panico")], fg=stamp("TREMEU", VM, 540, 1350, 110, -8), fg_delay=0.8, cam="punch", shake=True, sfx=[("impact", 0.0, 0.4), ("carimbo", 0.8, 0.3)]),
    dict(at="em João Câmara,", bg=casinha_sertao(False), actors=[A("seu_tonho", "feliz", 760, 1500, 1.3, flip=True, pose="salute")], fg=label("JOÃO CÂMARA", 300, 110, AM), fg_delay=0.1, cam="zoom_out_fast",
         sfx=[("passarinho", 0.0, 0.3)]),
    dict(at="no Rio Grande do Norte,", bg=casinha_sertao(False), actors=[A("seu_tonho", "pensativo", 540, 2050, 2.6, no_gesture=True)], fg=label("RIO GRANDE", 300, 130, LJ) + label("DO NORTE", 440, 110, BR), fg_delay=0.1,
         cam="dolly", sfx=[("vento", 0.0, 0.3)]),
    dict(at="derrubou casas,", bg=casinha_sertao(True), actors=[A("seu_tonho", "apavorado", 820, 1500, 1.2, flip=True, anim="panico")], fg=stamp("RACHOU!", VM, 540, 520, 130, -8), fg_delay=0.2, cam="punch",
         shake=True, flash=True, sfx=[("queda", 0.0, 0.45), ("carimbo", 0.3, 0.3)]),
    dict(at="e muita gente vendeu tudo barato", bg=casinha_sertao(True), actors=[A("seu_tonho", "suplicante", 760, 1500, 1.3, flip=True, pose="reach")], fg=placa_proibido(300, 1250, 1.0, "VENDE-SE"), fg_delay=0.2,
         cam="in", sfx=[("moeda", 0.2, 0.35)]),
    dict(at="e foi embora.", bg=fazenda_dia(), actors=[A("seu_tonho", "suplicante", 400, 1500, 1.2, anim="corre", vel=(260, 0))], fg=label("FOI EMBORA", 300, 130, AZ), fg_delay=0.1, cam="pan_r",
         auto_sfx=False, sfx=[("passos", 0.0, 0.35)]),
    # o maior
    dict(at="O maior do Brasil?", bg=fazenda_dia(), actors=[A("pri", "curioso" if False else "pensativo", 540, 2050, 2.6, no_gesture=True)], fg=label("O MAIOR?", 300, 160, AM) + qm(880, 700, 220), fg_delay=0.1, cam="in",
         sfx=[("duvida", 0.0, 0.35)]),
    dict(at="Seis ponto dois,", bg=contador_card("6,2", "O MAIOR DO BRASIL", cor=VM), actors=[], fg=stamp("RECORDE", VM, 540, 300, 110, -6), fg_delay=0.5, cam="punch", shake=True,
         sfx=[("rufo", 0.0, 0.3), ("carimbo", 0.5, 0.35)]),
    dict(at="em Mato Grosso,", bg=fazenda_dia(), actors=[SIS(540, 1100, .8, 1.4)], fg=label("MATO", 300, 160, VD) + label("GROSSO", 460, 160, BR), fg_delay=0.1, cam="zoom_out_fast", shake=True, sfx=[("trovao", 0.0, 0.35)]),
    dict(at="em mil novecentos e cinquenta e cinco.", bg=timeline_card([("1955", "6,2"), ("1986", "5,1"), ("HOJE", "?")], 0, VM), actors=[], fg="", cam="pan_l", sfx=[("tick", 0.0, 0.3)]),
    # pergunta (2 opções) e loop
    dict(at="E você:", musica="03_aventura_epica", bg=avenida_sp(), actors=[A("ravi", "desconfiado", 540, 2050, 2.6, no_gesture=True)], fg="", cam="punch", flash=True, sfx=[("ding", 0.0, 0.35)]),
    dict(at="correria pra rua,", bg=avenida_sp(), actors=[A("ravi", "apavorado", 300, 1540, 1.2, anim="corre", vel=(300, 0))], fg=label("RUA?", 300, 180, AM), fg_delay=0.1, cam="pan_r", sfx=[("passos", 0.0, 0.4)]),
    dict(at="ou ficaria embaixo da mesa?", bg=sala_estar(), actors=[A("pri", "envergonhado", 540, 1500, 1.0, pose="shy")], fg=mesa(540, 1540, 1.4) + label("OU MESA?", 300, 160, AZ), fg_delay=0.1, cam="in",
         sfx=[("pop", 0.0, 0.35)]),
    dict(at="Porque, se um dia a terra tremer,", bg=avenida_sp(), actors=[SIS(540, 900, 1.0, 1.6), ONDA(1500)], fg="", cam="dolly", shake=True, sfx=[("trovao", 0.0, 0.4)]),
    dict(at="vão ser os prédios da Paulista", bg=avenida_sp(), actors=[PB(540, 1260, .95, amp=1.5)], fg=label("OS PRÉDIOS", 300, 140, BR), fg_delay=0.1, cam="up", shake=True, sfx=[("boom", 0.0, 0.4)]),
    dict(at="balançando como gelatina.", bg=avenida_sp(), actors=[PB(540, 1260, .85, amp=1.6), GEL(540, 1150, 1.7, 1.6)], fg=EIS, fg_delay=0.1, cam="punch", shake=True,
         sfx=[("mola", 0.0, 0.4)]),
]
