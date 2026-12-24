from scene_base import *
from bg29 import *

LOOK = "vivo"
AM, VM, VD, AZ, RS, LJ, RX = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a", "#9a6aff"
KIDS = ("gohan_c", "gohan_super_c", "cell_jr_c")


def Ak(kind, expr="neutral", cx=540, feet=FEET, s=1.5, **kw):
    return dict(kind=kind, expr=expr, x=cx - 150 * s, y=feet - 418 * s, s=s, **kw)


def ev(svg, t_in):
    return P(svg, 0, 0, 1080, 1920, "float", enter="pop", t_in=t_in)


RG = ringue_torneio()
RGD = ringue_torneio(True, "dusk")

SCENES = [
    # GANCHO: o personagem no momento da virada
    dict(at="O herói desiste", bg=RG, actors=[A("goku_super_c", "happy", 320, s=1.65, pose="shrug"), Ak("gohan_c", "scared", 800, s=1.5, flip=True, pose="scared")],
         fg=label("DRAGON BALL Z", 270, 120, AM) + label("O HERÓI DESISTE", 400, 100, VM) + say(330, 560, "eu desisto", 360, 140, 64),
         fg_delay=0, fg_enter=False, cam="zoom_out_fast", flash=True, shake=True, fx="dust", trans="cut", sfx=[("boom", 0.0, 0.55), ("pop", 0.6, 0.4)]),
    dict(at="e manda o filho lutar.", bg=RG, actors=[Ak("gohan_c", "scared", 540, 2050, 2.6, no_gesture=True)],
         fg=label("O FILHO?", 380, 160, AZ), fg_delay=0.0, cam="punch", sfx=[("impact", 0.0, 0.45)]),
    dict(at="E o mundo inteiro", bg=viewers_tv(), actors=[A("kenji", "surprised", 300, s=1.3, pose="head_hold"), A("dani", "scared", 780, s=1.3, flip=True, pose="scared")],
         fg=label("O MUNDO TODO", 400, 92, AM), fg_delay=0.0, cam="pan_r", sfx=[("tick", 0.0, 0.3)]),
    dict(at="está assistindo.", bg=viewers_tv(), actors=[A("dani", "surprised", 540, 2050, 2.6, no_gesture=True)],
         fg=label("AO VIVO", 400, 130, VM), fg_delay=0.0, cam="punch", sfx=[("ding", 0.0, 0.3)]),
    dict(at="Um monstro chamado Cell", bg=domain_bg("#120a1a", "#5a2a6a"), actors=[A("cell_c", "evil", 540, s=1.6, pose="hips")],
         fg=label("CELL", 360, 230, RX), fg_delay=0.0, cam="up", glow=True, sfx=[("boom", 0.0, 0.5)]),
    dict(at="absorveu dois androides e ficou perfeito.", bg=domain_bg("#120a1a", "#5a2a6a"), actors=[ev(label("100%", 1350, 140, RX), 1.1), A("cell_c", "evil", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("PERFEITO", RX, 540, 520, 140, -8), fg_delay=0.5, cam="in", fx="sparkle", sfx=[("glitch", 0.0, 0.4), ("impact", 0.6, 0.45)]),
    dict(at="Pra se exibir, ele cria um torneio:", bg=RG, actors=[ev(stamp("AO VIVO", VM, 820, 1500, 90, -8), 1.0), A("cell_c", "happy", 540, s=1.5, pose="arms_wide")],
         fg=label("TORNEIO", 330, 170, AM), fg_delay=0.2, cam="orbit", fx="confetti", sfx=[("whoosh", 0.1, 0.4), ("ding", 0.8, 0.35)]),
    dict(at="os Jogos de Cell.", bg=lista_card("JOGOS DE CELL", ["Arena de pedra", "Valendo a Terra", "Sem regras"], 1, cor=RX), actors=[ev(stamp("VALENDO A TERRA", VM, 540, 1500, 90, -8), 0.7)], fg="", cam="punch",
         sfx=[("impact", 0.0, 0.45)]),
    dict(at="Se ninguém vencer, ele destrói a Terra.", bg=terra_parada(estado="normal"), actors=[A("cell_c", "evil", 880, 1900, 0.8, flip=True, pose="point")], fg=stamp("DESTRUIR", VM, 540, 1450, 140, -10), fg_delay=0.5,
         cam="dolly", tint="#3a0a0a", shake=True, sfx=[("heartbeat", 0.0, 0.45), ("boom", 0.7, 0.5)]),
    dict(at="Goku luta primeiro,", bg=RG, actors=[A("goku_c", "determined", 540, s=1.6, pose="fist_up")],
         fg=label("GOKU", 360, 230, AZ), fg_delay=0.0, cam="in", sfx=[("whoosh", 0.0, 0.4), ("impact", 0.5, 0.4)]),
    dict(at="e é a luta mais forte", bg=RG + aura(300, FEET, 820, "#e8f4ff", 0.45), actors=[A("goku_super_c", "angry", 300, s=1.35, pose="point"), A("cell_c", "angry", 780, s=1.35, flip=True, pose="fist_up")],
         fg=punch_burst(540, 880, 1.2), fg_delay=0.2, cam="punch", flash=True, shake=True, fx="dust", sfx=[("impact", 0.2, 0.5), ("impact", 0.6, 0.5)]),
    dict(at="que alguém já viu.", bg=speed_lines("#f8f4ec", "#2a5aa8"), actors=[A("goku_super_c", "angry", 540, 2050, 2.6, no_gesture=True)],
         fg=label("POW!", 360, 200, AM), fg_delay=0.0, cam="zoom_out_fast", shake=True, sfx=[("boom", 0.0, 0.5)]),
    dict(at="Até que ele para, sorri", bg=RG, actors=[ev(label("...", 560, 160, AM), 0.9), A("goku_super_c", "happy", 540, 2050, 2.6, no_gesture=True)],
         fg=qm(860, 700, 220, AM), fg_delay=0.2, cam="in", sfx=[("pop", 0.2, 0.4)]),
    dict(at="e diz: eu desisto.", bg=RG, actors=[A("goku_super_c", "happy", 330, s=1.4, pose="shrug"), A("cell_c", "surprised", 780, s=1.4, flip=True, pose="stand")],
         fg=say(330, 620, "eu desisto.", 380, 140, 62) + stamp("DESISTIU", VM, 540, 1700, 110, -8), fg_delay=0.1, cam="pan_l",
         sfx=[("pop", 0.1, 0.4), ("boing", 0.7, 0.4)]),
    dict(at="Agora é a vez do Gohan.", bg=RG, actors=[Ak("gohan_c", "surprised", 540, s=1.7, pose="point_down")],
         fg=label("GOHAN", 360, 220, VD), fg_delay=0.0, cam="up", flash=True, sfx=[("impact", 0.0, 0.5)]),
    dict(at="Só que o Gohan ainda é um menino,", bg=RG, actors=[ev(stamp("CRIANÇA", AZ, 780, 820, 90, -8), 1.0), A("goku_c", "happy", 300, s=1.4, pose="point"), Ak("gohan_c", "sad", 780, s=1.15, flip=True, pose="shy")],
         fg=label("UM MENINO", 330, 140, AZ), fg_delay=0.1, cam="dolly", sfx=[("pop", 0.1, 0.35)]),
    dict(at="e odeia brigar.", bg=paper_bg("#141826"), actors=[Ak("gohan_c", "sad", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("ODEIA BRIGAR", AZ, 540, 520, 110, -8), fg_delay=0.1, cam="punch", fx="rain", sfx=[("swoosh_down", 0.1, 0.4)]),
    dict(at="Cell decide provocar:", bg=RG, actors=[A("cell_c", "evil", 540, s=1.6, pose="point")],
         fg=say(540, 520, "vai ficar olhando?", 480, 140, 58), fg_delay=0.1, cam="in", sfx=[("pop", 0.1, 0.4)]),
    dict(at="solta umas cópias pequenas dele", bg=RG, actors=[ev(label("x7", 1300, 160, RX), 1.0), Ak("cell_jr_c", "evil", 220, s=1.0, pose="both_up"), Ak("cell_jr_c", "evil", 540, s=1.0, pose="flex"),
         Ak("cell_jr_c", "evil", 860, s=1.0, flip=True, pose="both_up")], fg=label("MINI CELLS", 330, 140, RX), fg_delay=0.1, cam="pan_r",
         sfx=[("pop", 0.1, 0.35), ("pop", 0.4, 0.35), ("pop", 0.7, 0.35)]),
    dict(at="pra bater nos amigos do garoto.", bg=RG, actors=[Ak("cell_jr_c", "evil", 280, s=1.05, pose="fist_up"),
         A("kenji", "scared", 600, s=1.2, flip=True, pose="scared"), A("rocky", "scared", 870, s=1.2, flip=True, pose="head_hold")],
         fg=punch_burst(430, 900, 0.8, VM), fg_delay=0.3, cam="punch", shake=True, sfx=[("impact", 0.3, 0.45), ("impact", 0.8, 0.4)]),
    # RE-GANCHO
    dict(at="E aí a luta muda de dono.", bg=paper_bg("#2a0e14"), actors=[ev(stamp("VIRADA", RX, 540, 1500, 120, -8), 1.0), Ak("gohan_c", "angry", 540, 2050, 2.6, no_gesture=True)],
         fg=label("A LUTA", 360, 160, AM) + label("MUDA DE DONO", 500, 100, VM), fg_delay=0.0, cam="punch", flash=True, shake=True, trans="glitch",
         sfx=[("glitch", 0.0, 0.4), ("boom", 0.5, 0.45)]),
    dict(at="O androide dezesseis,", bg=floresta_magica(), actors=[A("androide_c", "neutral", 540, s=1.6, pose="stand")],
         fg=label("ANDROIDE 16", 380, 120, VD), fg_delay=0.0, cam="up", fx="fireflies", sfx=[("ding", 0.0, 0.4)]),
    dict(at="que só queria proteger os passarinhos,", bg=floresta_magica(), actors=[ev(label("♪ ♪", 900, 120, AM), 1.0), A("androide_c", "happy", 540, 2050, 2.6, no_gesture=True)],
         fg=heart(860, 640, 1.2) + label("♪", 220, 700, AM), fg_delay=0.2, cam="in", fx="leaves", sfx=[("sparkle", 0.2, 0.4)]),
    dict(at="é destruído na frente do Gohan.", bg=paper_bg("#0a0608"), actors=[ev(label("NÃO!", 380, 200, VM), 0.8), Ak("gohan_c", "scared", 540, 2050, 2.6, no_gesture=True)],
         fg="", fg_delay=0.0, cam="punch", flash=True, shake=True, tint="#3a0a0a", sfx=[("boom", 0.0, 0.55), ("heartbeat", 0.7, 0.4)]),
    dict(at="O menino explode de raiva", bg=RGD + aura(540, FEET, 1000, "#9ae8ff", 0.55), actors=[ev(stamp("FÚRIA", VM, 540, 520, 120, -8), 1.0), Ak("gohan_super_c", "angry", 540, s=1.7, pose="both_up")],
         fg=label("RAIVA", 360, 220, VM), fg_delay=0.0, cam="zoom_out_fast", flash=True, shake=True, fx="embers", glow=True, sfx=[("boom", 0.0, 0.6), ("glitch", 0.6, 0.4)]),
    dict(at="e vira Super Saiyajin dois.", bg=RGD + aura(540, 2050, 1400, "#9ae8ff", 0.5), actors=[ev(label("SUPER!", 1500, 130, AZ), 1.0), Ak("gohan_super_c", "determined", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("NÍVEL 2", AZ, 540, 520, 150, -8), fg_delay=0.2, cam="orbit", glow=True, fx="sparkle", sfx=[("sparkle", 0.1, 0.45), ("impact", 0.3, 0.45)]),
    dict(at="Cell apanha tanto", bg=RGD, actors=[Ak("gohan_super_c", "angry", 300, s=1.25, pose="point"), A("cell_c", "scared", 780, s=1.35, flip=True, pose="head_hold")],
         fg=punch_burst(640, 860, 1.0), fg_delay=0.1, cam="punch", shake=True, sfx=[("impact", 0.1, 0.5), ("impact", 0.5, 0.5)]),
    dict(at="que decide se explodir junto com o planeta.", bg=domain_bg("#2a0a0a", "#e8783a"), actors=[ev(label("7... 6... 5...", 700, 90, VM), 1.3), A("cell_c", "evil", 540, 2050, 2.6, no_gesture=True)],
         fg=label("VAI EXPLODIR", 430, 110, VM) + label("10... 9... 8...", 570, 90, AM), fg_delay=0.2, cam="in", shake=True,
         sfx=[("riser", 0.0, 0.6), ("tick", 0.8, 0.3), ("tick", 1.2, 0.3)]),
    dict(at="Goku teletransporta o Cell pra longe", bg=planetinha(), actors=[ev(stamp("ZAP!", AZ, 540, 520, 120, -8), 1.2), A("goku_c", "determined", 330, s=1.25, pose="salute"), A("cell_c", "surprised", 760, s=1.25, flip=True, pose="scared")],
         fg=label("PRA LONGE", 330, 140, AZ), fg_delay=0.1, cam="pan_l", flash=True, fx="stars", sfx=[("whoosh", 0.0, 0.5), ("ding", 0.6, 0.3)]),
    dict(at="e se sacrifica.", bg=planetinha(), actors=[A("goku_c", "closed", 540, 2050, 2.6, no_gesture=True)],
         fg=explosion(540, 700, 1.6) + stamp("SACRIFÍCIO", VM, 540, 1450, 110, -8), fg_delay=0.3, cam="punch", flash=True, shake=True,
         sfx=[("boom", 0.3, 0.6)]),
    dict(at="Só que o Cell volta,", bg=RGD, actors=[A("cell_c", "evil", 540, s=1.6, pose="arms_wide")],
         fg=label("ELE VOLTOU", 330, 130, RX), fg_delay=0.0, cam="up", flash=True, glow=True, sfx=[("boom", 0.0, 0.5)]),
    dict(at="ainda mais forte.", bg=RGD + aura(540, 2050, 1400, "#c88ae8", 0.5), actors=[A("cell_c", "evil", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("MAIS FORTE", RX, 540, 520, 130, -10), fg_delay=0.1, cam="punch", shake=True, sfx=[("impact", 0.1, 0.5)]),
    dict(at="Com um braço só,", bg=RGD + aura(540, 2050, 1400, "#9ae8ff", 0.5), actors=[Ak("gohan_super_c", "determined", 540, 2050, 2.6, no_gesture=True)],
         fg=label("UM BRAÇO SÓ", 330, 120, AZ), fg_delay=0.0, cam="in", fx="embers", sfx=[("heartbeat", 0.0, 0.45)]),
    dict(at="Gohan solta o Kamehameha", bg=RGD, actors=[ev(stamp("PAI + FILHO", AM, 540, 1500, 100, -8), 1.1), Ak("gohan_super_c", "angry", 230, s=1.2, pose="point")],
         fg=raio_energia(330, 1000, 1150, 900, AZ, 90) + label("KAMEHAMEHA", 330, 110, AZ), fg_delay=0.3, cam="pan_r", flash=True, shake=True, glow=True,
         sfx=[("riser", 0.0, 0.4), ("boom", 0.4, 0.6)]),
    dict(at="e sente o pai do lado dele.", bg=RGD + aura(380, FEET, 900, "#f8f4ec", 0.35), actors=[ev(heart(540, 640, 1.1), 1.0), A("goku_c", "happy", 380, s=1.35, pose="point"), Ak("gohan_super_c", "determined", 720, s=1.2, pose="fist_up")],
         fg=label("O PAI DO LADO", 330, 110, AM), fg_delay=0.2, cam="dolly", fx="sparkle", sfx=[("sparkle", 0.1, 0.45)]),
    dict(at="Cell desaparece.", bg=RGD, actors=[], fg=raio_energia(-100, 1000, 1180, 760, AZ, 160) + stamp("FIM DO CELL", VD, 540, 1450, 120, -8), fg_delay=0.0,
         cam="zoom_out_fast", flash=True, shake=True, sfx=[("boom", 0.0, 0.6)]),
    dict(at="Goku ou Gohan:", bg=versus_card("GOKU", "GOHAN", c1="#2a5aa8", c2="#3a8a6a", sub1="O PAI", sub2="O FILHO"), actors=[ev(qm(540, 700, 220, AM), 0.7)], fg="", cam="in",
         sfx=[("impact", 0.0, 0.45), ("impact", 0.5, 0.45)]),
    dict(at="quem é o mais forte de verdade?", bg=RG, actors=[ev(stamp("COMENTA", VD, 540, 1500, 100, -8), 0.9), A("goku_c", "happy", 330, s=1.4, pose="hips"), Ak("gohan_c", "happy", 780, s=1.25, flip=True, pose="victory")],
         fg=qm(540, 640, 260, AM), fg_delay=0.1, cam="orbit", sfx=[("pop", 0.1, 0.4), ("ding", 0.6, 0.3)]),
    # LOOP
    dict(at="Porque tudo começou quando", bg=RG, actors=[ev(say(330, 600, "eu desisto", 340, 130, 60), 0.8), A("goku_super_c", "happy", 540, 2050, 2.6, no_gesture=True)],
         fg=label("TUDO COMEÇOU...", 330, 100, AM) + label("versão animada do Studio Anime Flash", 1700, 40, "#f8f4ec"), fg_delay=0.0, cam="punch",
         sfx=[("riser", 0.0, 0.6)]),
]
