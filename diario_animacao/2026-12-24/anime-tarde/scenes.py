from scene_base import *
from bg30 import *

LOOK = "neon"
AM, VM, VD, AZ, RS, LJ, RX, BR = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a", "#9a6aff", "#f8f4ec"
KIDS = ("kafka_kid_c", "mina_kid_c")


def Ak(kind, expr="neutral", cx=540, feet=FEET, s=1.5, **kw):
    return dict(kind=kind, expr=expr, x=cx - 150 * s, y=feet - 418 * s, s=s, **kw)


def ev(svg, t_in):
    return P(svg, 0, 0, 1080, 1920, "float", enter="pop", t_in=t_in)


BA = base_defesa(ataque=True)
BD = base_defesa()
CK = cidade_kaiju()
BK = bomba_kaijus()

SCENES = [
    # GANCHO: o personagem no momento da virada, com o nome do anime
    dict(at="Ele virou o monstro", bg=BA + aura(540, FEET, 980, "#f29a3a", 0.5), actors=[A("kafka_kaiju_c", "angry", 540, s=1.7, pose="fist_up")],
         fg=label("KAIJU Nº 8", 260, 130, AM) + label("ELE É O MONSTRO", 400, 92, VM), fg_delay=0, fg_enter=False,
         cam="zoom_out_fast", flash=True, shake=True, fx="embers", trans="cut", sfx=[("boom", 0.0, 0.6), ("impact", 0.5, 0.45)]),
    dict(at="que devia caçar.", bg=BA, actors=[A("kafka_kaiju_c", "angry", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("CAÇADOR = MONSTRO", VM, 540, 560, 80, -8), fg_delay=0.1, cam="punch", glow=True, sfx=[("impact", 0.1, 0.45)]),
    dict(at="E agora o exército", bg=BA, actors=[A("reno_c", "scared", 220, s=1.15, pose="scared"), A("hoshina_c", "surprised", 540, s=1.15, pose="reach"),
         A("mina_c", "determined", 860, s=1.15, flip=True, pose="point")], fg=label("O EXÉRCITO", 380, 140, AZ), fg_delay=0.0, cam="pan_r",
         sfx=[("whoosh", 0.0, 0.35), ("pop", 0.4, 0.3)]),
    dict(at="inteiro está vendo.", bg=BA, actors=[A("reno_c", "scared", 540, 2050, 2.6, no_gesture=True)], fg=label("TODOS VIRAM", 380, 130, AM), fg_delay=0.0,
         cam="in", sfx=[("ding", 0.0, 0.3), ("impact", 0.5, 0.4)]),
    dict(at="Kafka Hibino", bg=rua_limpeza(), actors=[A("kafka_c", "happy", 540, s=1.6, pose="salute")], fg=label("KAFKA", 330, 200, LJ) + label("versão animada do Studio Anime Flash", 1300, 40, BR), fg_delay=0.0,
         cam="up", flash=True, sfx=[("impact", 0.0, 0.45)]),
    dict(at="limpa os restos", bg=rua_limpeza(), actors=[A("kafka_c", "tired", 380, s=1.45, pose="lean"), A("seu_ze", "neutral", 820, s=1.3, flip=True, pose="point")],
         fg=say(380, 560, "que cheiro...", 400, 130, 56), fg_delay=0.2, cam="pan_l", fx="dust", sfx=[("pop", 0.2, 0.35), ("boing", 0.8, 0.3)]),
    dict(at="de monstros gigantes.", bg=rua_limpeza(), actors=[A("kafka_c", "sad", 540, 2050, 2.6, no_gesture=True)], fg=stamp("FAXINEIRO", AZ, 540, 560, 120, -8),
         fg_delay=0.2, cam="punch", sfx=[("impact", 0.2, 0.4)]),
    dict(at="Quando era criança,", bg=praca("dusk") if False else praca(), actors=[Ak("kafka_kid_c", "happy", 320, s=1.3, pose="point_up"), Ak("mina_kid_c", "happy", 760, s=1.3, flip=True, pose="victory")],
         fg=label("CRIANÇAS", 330, 140, RS), fg_delay=0.0, cam="dolly", fx="leaves", trans="whip_v", sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="prometeu pra amiga Mina", bg=praca(), actors=[Ak("mina_kid_c", "happy", 540, 2050, 2.4, no_gesture=True)], fg=label("MINA", 330, 200, BR), fg_delay=0.0,
         cam="in", fx="sparkle", sfx=[("sparkle", 0.0, 0.4)]),
    dict(at="que os dois iam combater os kaijus juntos.", bg=CK, actors=[Ak("kafka_kid_c", "determined", 320, s=1.2, pose="fist_up"), Ak("mina_kid_c", "determined", 760, s=1.2, flip=True, pose="fist_up")],
         fg=say(540, 520, "juntos!", 300, 130, 66) + stamp("PROMESSA", AM, 540, 1300, 100, -6), fg_delay=0.4, cam="orbit",
         sfx=[("pop", 0.4, 0.35), ("impact", 1.4, 0.4)]),
    dict(at="Ela virou capitã", bg=BD, actors=[A("mina_c", "determined", 540, s=1.65, pose="salute")], fg=label("CAPITÃ MINA", 330, 130, AZ), fg_delay=0.0,
         cam="up", flash=True, sfx=[("ding", 0.0, 0.35), ("impact", 0.5, 0.4)]),
    dict(at="da Força de Defesa.", bg=BD, actors=[A("mina_c", "happy", 300, s=1.3, pose="point"), A("hoshina_c", "neutral", 560, s=1.25, pose="cross"), A("reno_c", "happy", 820, s=1.25, flip=True, pose="salute")],
         fg=label("FORÇA DE DEFESA", 380, 100, AM), fg_delay=0.0, cam="pan_r", sfx=[("whoosh", 0.0, 0.35)]),
    dict(at="Ele ficou no esfregão.", bg=rua_limpeza(), actors=[A("kafka_c", "cry", 540, 2050, 2.6, no_gesture=True)], fg=stamp("ESFREGÃO", LJ, 540, 560, 130, -8),
         fg_delay=0.1, cam="punch", fx="dust", sfx=[("boing", 0.1, 0.4)]),
    dict(at="Até que um bichinho estranho,", bg=hospital_room(night=True), actors=[ev(bichinho_asas(780, 760, 1.4), 0.0), A("kafka_c", "surprised", 360, s=1.45, pose="scared")],
         fg=qm(780, 560, 160, VD), fg_delay=0.3, cam="dolly", sfx=[("pop", 0.0, 0.35), ("boing", 0.5, 0.35)]),
    dict(at="com asas,", bg=hospital_room(night=True), actors=[ev(bichinho_asas(540, 900, 2.6), 0.0)], fg=label("ASAS?", 360, 170, VD), fg_delay=0.0, cam="orbit",
         sfx=[("whoosh", 0.0, 0.35)]),
    dict(at="entra na boca dele.", bg=hospital_room(night=True), actors=[ev(bichinho_asas(560, 940, 0.6), 0.0), A("kafka_c", "surprised", 540, 2050, 2.6, no_gesture=True)],
         fg=label("GLUP!", 380, 200, AM), fg_delay=0.2, cam="punch", shake=True, sfx=[("pop", 0.2, 0.4), ("boing", 0.4, 0.4)]),
    dict(at="E o Kafka vira um kaiju.", bg=domain_bg("#08141a", "#1e6a6a") + aura(540, FEET, 980, "#f29a3a", 0.5), actors=[A("kafka_kaiju_c", "angry", 540, s=1.7, pose="flex")],
         fg=label("KAIJU!", 360, 220, LJ), fg_delay=0.0, cam="zoom_out_fast", flash=True, shake=True, fx="embers", trans="glitch",
         sfx=[("glitch", 0.0, 0.4), ("boom", 0.3, 0.6)]),
    dict(at="Tão forte que ganha nome:", bg=lista_card("KAIJUS COM NÚMERO", ["Nº 1 ... Nº 7", "Nº 8 = ???", "Nº 9, Nº 10"], 1, cor=LJ), actors=[], fg="", cam="in",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.4, 0.3), ("ding", 0.8, 0.35)]),
    dict(at="Kaiju Número Oito.", bg=contador_card("Nº 8", "", cor=LJ, sub="KAIJU"), actors=[ev(stamp("PROCURADO", VM, 540, 1300, 110, -8), 0.4)], fg="", cam="punch",
         shake=True, sfx=[("boom", 0.0, 0.5), ("impact", 0.4, 0.45)]),
    dict(at="Ele esconde o segredo,", bg=apartment(night=True), actors=[A("kafka_c", "scared", 540, s=1.6, pose="shy")], fg=say(560, 560, "ninguém pode saber", 480, 130, 52),
         fg_delay=0.1, cam="dolly", sfx=[("pop", 0.1, 0.35)]),
    dict(at="tenta a prova de novo", bg=sala_aula_futuro(), actors=[ev(stamp("2ª CHANCE", AM, 800, 700, 90, 8), 0.5), A("kafka_farda_c", "determined", 380, s=1.5, pose="count")],
         fg=label("A PROVA", 330, 150, AZ), fg_delay=0.0, cam="pan_r", sfx=[("whoosh", 0.0, 0.35), ("impact", 0.5, 0.4)]),
    dict(at="e entra na Força de Defesa,", bg=BD, actors=[A("kafka_farda_c", "happy", 540, s=1.65, pose="victory")], fg=stamp("APROVADO", VD, 540, 560, 130, -8),
         fg_delay=0.2, cam="up", fx="confetti", sfx=[("sparkle", 0.2, 0.4), ("ding", 0.6, 0.3)]),
    dict(at="onde o vice-capitão Hoshina", bg=BD, actors=[A("hoshina_c", "neutral", 540, s=1.65, pose="hips")], fg=label("HOSHINA", 330, 190, VD), fg_delay=0.0,
         cam="in", flash=True, sfx=[("impact", 0.0, 0.45)]),
    dict(at="não tira o olho dele.", bg=BD, actors=[ev(qm(820, 720, 200, VD), 0.4), A("hoshina_c", "angry", 300, s=1.4, pose="point"), A("kafka_farda_c", "scared", 780, s=1.35, flip=True, pose="scared")],
         fg=say(300, 560, "tô de olho", 330, 130, 60), fg_delay=0.1, cam="pan_l", sfx=[("pop", 0.1, 0.35), ("pop", 0.4, 0.35)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem.", bg=domain_bg("#120a1a", "#5a1a2a"), actors=[A("kafka_farda_c", "scared", 540, 2050, 2.6, no_gesture=True)],
         fg=label("O PIOR...", 340, 200, VM), fg_delay=0.0, cam="zoom_out_fast", shake=True, trans="zoom", sfx=[("glitch", 0.0, 0.4), ("boom", 0.5, 0.45)]),
    dict(at="A base de Tachikawa", bg=BA, actors=[A("reno_c", "scared", 540, s=1.3, pose="run1")], fg=label("BASE TACHIKAWA", 300, 100, AM), fg_delay=0.0, cam="dolly", tint="#3a0a0a",
         sfx=[("whoosh", 0.0, 0.4), ("heartbeat", 0.5, 0.4)]),
    dict(at="é atacada.", bg=BA, actors=[ev(punch_burst(540, 900, 1.3, VM), 0.0)], fg=stamp("ATAQUE", VM, 540, 560, 150, -10), fg_delay=0.1, cam="punch",
         flash=True, shake=True, fx="embers", sfx=[("boom", 0.0, 0.6)]),
    dict(at="O Hoshina fica preso", bg=CK, actors=[A("hoshina_c", "scared", 540, 1300, 0.9, pose="scared")], fg=label("PRESO!", 300, 180, VM), fg_delay=0.0,
         cam="up", shake=True, sfx=[("impact", 0.0, 0.5), ("heartbeat", 0.5, 0.4)]),
    dict(at="nas garras de um monstro,", bg=CK, actors=[A("hoshina_c", "scared", 540, 2050, 2.6, no_gesture=True)], fg=stamp("SOCORRO", AM, 540, 560, 120, -8),
         fg_delay=0.2, cam="punch", fx="embers", sfx=[("impact", 0.2, 0.45)]),
    dict(at="e kaijus voadores", bg=BA, actors=[], fg=label("VOADORES", 300, 160, RX), fg_delay=0.0, cam="pan_r", sfx=[("whoosh", 0.0, 0.35), ("whoosh", 0.4, 0.35)]),
    dict(at="formam uma bomba gigante", bg=BK, actors=[], fg=label("UMA BOMBA", 1150, 160, AM), fg_delay=0.1, cam="zoom_out_fast", glow=True,
         sfx=[("riser", 0.0, 0.7)]),
    dict(at="no céu.", bg=BK, actors=[A("reno_c", "scared", 540, 2050, 2.6, no_gesture=True)], fg=label("NO CÉU", 380, 150, VM), fg_delay=0.0, cam="punch", shake=True,
         sfx=[("heartbeat", 0.0, 0.45)]),
    dict(at="O Kafka não pensa duas vezes.", bg=BA, actors=[A("kafka_farda_c", "determined", 540, 2050, 2.6, no_gesture=True)], fg=label("SEM PENSAR", 380, 140, LJ),
         fg_delay=0.0, cam="in", sfx=[("impact", 0.0, 0.45), ("whoosh", 1.0, 0.4)]),
    dict(at="Na frente da divisão inteira,", bg=BA, actors=[A("reno_c", "surprised", 220, s=1.15, pose="head_hold"), A("hoshina_c", "surprised", 540, s=1.15, pose="scared"),
         A("mina_c", "surprised", 860, s=1.15, flip=True, pose="reach")], fg=label("TODOS OLHANDO", 380, 110, AZ), fg_delay=0.0, cam="pan_l",
         sfx=[("whoosh", 0.0, 0.35)]),
    dict(at="ele se transforma", bg=BA + aura(540, FEET, 980, "#f29a3a", 0.6), actors=[A("kafka_kaiju_c", "angry", 540, s=1.75, pose="both_up")],
         fg=label("TRANSFORMOU!", 300, 130, LJ), fg_delay=0.0, cam="zoom_out_fast", flash=True, shake=True, fx="embers", trans="flash",
         sfx=[("boom", 0.0, 0.6), ("glitch", 0.3, 0.4)]),
    dict(at="e manda a bomba pro alto", bg=BK, actors=[ev(punch_burst(540, 900, 1.5), 0.3), A("kafka_kaiju_c", "angry", 540, 1900, 1.3, pose="fist_up")],
         fg=label("PRO ALTO!", 1150, 150, AM), fg_delay=0.2, cam="up", fx="speed", sfx=[("whoosh", 0.0, 0.4), ("impact", 0.3, 0.5)]),
    dict(at="com um soco.", bg=speed_lines("#f8f4ec", "#f29a3a"), actors=[A("kafka_kaiju_c", "angry", 540, 2050, 2.6, no_gesture=True)], fg=label("POW!", 360, 240, VM),
         fg_delay=0.0, cam="punch", flash=True, shake=True, sfx=[("boom", 0.0, 0.6)]),
    dict(at="Todo mundo sobrevive.", bg=BD, actors=[A("reno_c", "happy", 300, s=1.35, pose="victory"), A("hoshina_c", "happy", 780, s=1.35, flip=True, pose="arms_wide")],
         fg=stamp("SALVOS", VD, 540, 560, 140, -8), fg_delay=0.2, cam="orbit", fx="confetti", sfx=[("sparkle", 0.2, 0.4)]),
    dict(at="E a Mina prende ele na hora.", bg=handcuffs(), actors=[A("mina_c", "sad", 540, s=1.6, pose="point")], fg=stamp("PRESO", VM, 540, 520, 150, -10), fg_delay=0.5,
         cam="punch", shake=True, sfx=[("click", 0.5, 0.4), ("impact", 0.6, 0.45)]),
    dict(at="O chefe da Força decide:", bg=cela_contencao(), actors=[A("chefe_forca_c", "angry", 540, s=1.65, pose="cross")], fg=label("O CHEFE", 360, 170, VM),
         fg_delay=0.0, cam="up", sfx=[("boom", 0.0, 0.5)]),
    dict(at="em vez de executar,", bg=mito_verdade_card("Ele vai ser executado", False), actors=[], fg="", cam="in", sfx=[("impact", 0.3, 0.4)]),
    dict(at="vai usar o Kafka como arma.", bg=cela_contencao(), actors=[A("kafka_kaiju_c", "determined", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("ARMA SECRETA", LJ, 540, 560, 100, -8), fg_delay=0.4, cam="dolly", glow=True, sfx=[("riser", 0.0, 0.4), ("impact", 0.5, 0.45)]),
    dict(at="Kafka ou Mina:", bg=versus_card("KAFKA", "MINA", c1=LJ, c2=AZ), actors=[], fg="", cam="punch", sfx=[("pop", 0.0, 0.35), ("pop", 0.5, 0.35)]),
    dict(at="quem você queria do seu lado?", bg=BD, actors=[A("kafka_farda_c", "happy", 300, s=1.4, pose="point"), A("mina_c", "happy", 780, s=1.4, flip=True, pose="salute")],
         fg=say(540, 560, "comenta!", 300, 130, 62), fg_delay=0.1, cam="pan_r", sfx=[("pop", 0.1, 0.35)]),
    # LOOP
    dict(at="Porque, no fim daquela noite,", bg=BA, actors=[A("kafka_farda_c", "scared", 540, 2050, 2.6, no_gesture=True)], fg=label("NAQUELA NOITE...", 380, 110, AM),
         fg_delay=0.0, cam="in", sfx=[("riser", 0.0, 0.5)]),
]
