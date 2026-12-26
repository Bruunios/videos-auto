from scene_base import *
from bg5 import stamp
from bg28 import contador_card, versus_card, timeline_card, antes_depois_card, mito_verdade_card
from bg34 import juke_fora, juke_dentro, clube_90, violao, morcego, aura

LOOK = "vintage"
AM, VM, VD, AZ, RS, LJ, CR = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a", "#e8d8b0"


def ev(svg, t_in):
    return P(svg, 0, 0, 1080, 1920, "float", enter="pop", t_in=t_in)


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


VIO = lambda cx, cy, s=1.0, t=0.2: pr(violao(0, 0, s, -18), cx, cy, int(320 * s), int(640 * s), t)
BAT = lambda cx, cy, t=0.2: pr(morcego(0, 0, 1.4), cx, cy, 380, 160, t)

# fichas (iguais do começo ao fim): Smoke = chapéu ESCURO + camisa azul; Stack = chapéu CREME + camisa vinho + brinco;
# Sammie = camisa branca + violão; Remmick = ruivo, casaco verde, cachecol; vampiros com olhos vermelhos (ghoul).
SCENES = [
    # GANCHO — o irmão vampiro, olhos vermelhos, sem envelhecer; nome do filme escrito + SPOILER
    dict(at="O irmão virou", musica="terror", bg=clube_90(), actors=[A("stack_vamp_c", "creepy", 540, 1560, 1.75, pose="hips", ghoul="both"), BAT(820, 700, 0.0), BAT(250, 820, 0.0)],
         fg=label("PECADORES", 220, 140, VM) + label("O IRMÃO VAMPIRO", 340, 76, CR) + stamp("SPOILER", VM, 830, 1760, 90, -10),
         fg_delay=0, fg_enter=False, cam="zoom_out_fast", flash=True, shake=True, fx="embers", trans="cut", sfx=[("boom", 0.0, 0.55), ("susto", 0.3, 0.35)]),
    dict(at="vampiro e", bg=clube_90(), actors=[A("stack_vamp_c", "evil", 540, 2050, 2.6, no_gesture=True, ghoul="both"), BAT(800, 560, 0.1), BAT(260, 700, 0.3)],
         fg=stamp("VAMPIRO", VM, 540, 480, 140, -8), fg_delay=0.0, cam="punch", tint="red", sfx=[("impact", 0.0, 0.45)]),
    dict(at="nunca mais envelheceu.", bg=antes_depois_card("ANOS 30", "ANOS 90", c1=CR, c2=VM), actors=[A("stack_vamp_c", "convencido", 800, 1560, 1.05, pose="cross", ghoul="both"),
         ev(stamp("MESMA CARA", "#141826", 540, 1180, 100, -8), 0.5)], fg="", cam="in", sfx=[("whoosh", 0.0, 0.4), ("carimbo", 0.5, 0.4)]),
    dict(at="Mississippi,", bg=juke_fora("dawn"), actors=[A("smoke_c", "desconfiado", 330, s=1.35, pose="hips"), A("stack_c", "convencido", 760, s=1.3, flip=True, pose="lean")],
         fg=label("MISSISSIPPI", 330, 120, AM) + label("versão animada do Filme em Minutos", 1840, 38, "#f8f4ec"), fg_delay=0.0, cam="pan_r", fx="dust", sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="anos trinta.", bg=timeline_card([("1930", "OS GÊMEOS"), ("1930", "A NOITE"), ("1990", "O BAR")], 0, cor=CR), fg="", cam="up",
         sfx=[("tick", 0.0, 0.3), ("ding", 0.5, 0.35)]),
    dict(at="Os gêmeos Smoke", bg=juke_fora("dawn"), actors=[A("smoke_c", "orgulhoso", 540, 2050, 2.6, no_gesture=True)],
         fg=label("SMOKE", 330, 190, AZ), fg_delay=0.0, cam="punch", sfx=[("pop", 0.0, 0.4)]),
    dict(at="e Stack", bg=juke_fora("dawn"), actors=[A("stack_c", "piscadinha", 540, 2050, 2.6, no_gesture=True)],
         fg=label("STACK", 330, 190, VM), fg_delay=0.0, cam="punch", sfx=[("pop", 0.0, 0.4)]),
    dict(at="voltam com dinheiro sujo", bg=versus_card("SMOKE", "STACK", c1=AZ, c2=VM, sub1="CHAPÉU ESCURO", sub2="CHAPÉU CREME"),
         actors=[billP(200, 1250, -20, 0.2), billP(700, 1300, 15, 0.4), billP(450, 1200, 5, 0.6), billP(300, 1000, 10, 0.95), ev(stamp("DINHEIRO SUJO", "#141826", 540, 1500, 80, 6), 1.2)], fg=stamp("$$$", VD, 540, 1650, 150, -8), fg_delay=0.5, cam="dolly",
         sfx=[("moeda", 0.2, 0.4), ("moeda", 0.6, 0.35)]),
    dict(at="e um plano:", bg=juke_fora("dawn"), actors=[A("smoke_c", "pensativo", 330, s=1.4, pose="think"), A("stack_c", "rindo", 760, s=1.35, flip=True, pose="point")],
         fg=say(760, 560, "UM PLANO!", 380, 150, 60), fg_delay=0.2, cam="dolly", sfx=[("pop", 0.2, 0.35)]),
    dict(at="abrir um bar de blues", bg=juke_fora("night"), actors=[A("stack_c", "encantado", 540, 1530, 1.5, anim="pula")],
         fg=label("BAR DE BLUES", 330, 120, AM), fg_delay=0.1, cam="orbit", fx="fireflies", sfx=[("sparkle", 0.1, 0.4)]),
    dict(at="num galpão velho.", bg=juke_fora("night"), actors=[A("smoke_c", "convencido", 300, s=1.3, pose="arms_wide")], fg=stamp("ABERTO", VD, 700, 520, 130, 8), fg_delay=0.4,
         cam="pan_l", sfx=[("carimbo", 0.4, 0.45)]),
    dict(at="Pra tocar, chamam o primo Sammie,", musica="drama_piano", bg=juke_dentro(), actors=[A("sammie_c", "envergonhado", 540, s=1.7, pose="shy"), VIO(860, 1200, 0.8, 0.3)],
         fg=label("SAMMIE", 330, 190, "#f8f4ec"), fg_delay=0.1, cam="in", sfx=[("pop", 0.1, 0.4), ("harpa", 0.4, 0.3)]),
    dict(at="filho de pastor,", bg=juke_dentro(), actors=[A("sammie_c", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg=stamp("FILHO DE PASTOR", AM, 540, 480, 90, -6),
         fg_delay=0.2, cam="punch", sfx=[("sino", 0.2, 0.35)]),
    dict(at="com um violão que parece encantado.", bg=juke_dentro(), actors=[VIO(540, 1050, 1.5, 0.0), ev(aura(540, 1050, 380, "#ffcf6a"), 0.3)],
         fg=label("ENCANTADO", 330, 140, AM), fg_delay=0.3, cam="orbit", fx="sparkle", sfx=[("magia", 0.3, 0.45)]),
    dict(at="Casa cheia,", bg=juke_dentro(), actors=[A("leo", "rindo", 200, s=1.2, anim="danca"), A("malu", "gargalhada", 540, s=1.25, anim="danca"), A("rock_star", "encantado", 870, s=1.2, anim="pula", flip=True)],
         fg=label("CASA CHEIA", 330, 130, AM), fg_delay=0.0, cam="pan_r", fx="confetti", sfx=[("aplauso", 0.0, 0.35)]),
    dict(at="dança, bebida.", bg=juke_dentro(), actors=[A("sammie_c", "rindo", 540, 1530, 1.55, anim="danca"), VIO(820, 1150, 0.7, 0.2)], fg=say(300, 600, "♪ ♪ ♪", 300, 140, 70),
         fg_delay=0.1, cam="dolly", sfx=[("pizz", 0.1, 0.35)]),
    dict(at="Mas a música do Sammie", bg=juke_dentro(), actors=[A("sammie_c", "encantado", 540, 2050, 2.6, no_gesture=True), ev(aura(540, 900, 420, "#ffcf6a"), 0.2)],
         fg="", cam="punch", fx="sparkle", sfx=[("magia", 0.1, 0.4)]),
    dict(at="é tão forte que chama", bg=juke_fora("night"), actors=[ev(aura(540, 800, 520, "#ffcf6a", 4), 0.0)], fg=label("TÃO FORTE", 330, 140, AM) + label("QUE CHAMA...", 470, 110, "#f8f4ec"),
         fg_delay=0.2, cam="zoom_out_fast", fx="fireflies", sfx=[("riser", 0.0, 0.45)]),
    dict(at="quem não devia.", bg=juke_fora("night"), actors=[A("remmick_c", "creepy", 540, 1560, 1.6, anim="flutua", ghoul="both")], fg="", cam="in", tint="red",
         flash=True, trans="glitch", sfx=[("sting", 0.0, 0.5)]),
    dict(at="Três estranhos batem na porta", musica="tensao", bg=juke_fora("night"), actors=[A("remmick_c", "creepy", 300, s=1.3, pose="hips", ghoul="both"), A("seu_tonho", "creepy", 560, s=1.25, ghoul="both"), A("pri", "creepy", 810, s=1.25, ghoul="both", flip=True)],
         fg=stamp("TOC TOC", AM, 540, 470, 130, -8), fg_delay=0.5, cam="dolly", sfx=[("click", 0.5, 0.5), ("click", 0.7, 0.5)]),
    dict(at="pedindo pra entrar.", bg=juke_fora("night"), actors=[A("remmick_c", "suplicante", 540, 2050, 2.6, no_gesture=True, ghoul="both")], fg=say(760, 560, "POSSO ENTRAR?", 400, 160, 54),
         fg_delay=0.2, cam="punch", sfx=[("pop", 0.2, 0.35)]),
    dict(at="Sorriem demais", bg=juke_fora("night"), actors=[A("seu_tonho", "rindo", 330, s=1.4, ghoul="both"), A("pri", "piscadinha", 760, s=1.4, ghoul="both", flip=True)],
         fg=label("SORRISO DEMAIS", 330, 100, RS), fg_delay=0.1, cam="pan_l", sfx=[("risadinha", 0.1, 0.4)]),
    dict(at="e só entram se alguém convidar.", bg=mito_verdade_card("Vampiro entra sem ser convidado", False), actors=[A("smoke_c", "desconfiado", 820, 1600, 1.0, flip=True, pose="cross", expr2="furioso"), ev(stamp("SÓ COM CONVITE", AM, 540, 1250, 80, -6), 0.8)],
         fg="", cam="in", sfx=[("carimbo", 0.2, 0.45)]),
    dict(at="São vampiros.", bg=juke_fora("night"), actors=[A("remmick_c", "evil", 540, 1560, 1.8, pose="arms_wide", ghoul="both"), BAT(220, 520, 0.1), BAT(860, 640, 0.25), BAT(540, 420, 0.4)],
         fg=stamp("VAMPIROS!", VM, 540, 1720, 130, -8), fg_delay=0.1, cam="zoom_out_fast", flash=True, shake=True, tint="red", sfx=[("boom", 0.0, 0.5), ("trovao", 0.3, 0.35)]),
    dict(at="E o líder, Remmick,", bg=juke_fora("night"), actors=[A("remmick_c", "convencido", 540, 2050, 2.6, no_gesture=True, ghoul="both")], fg=label("REMMICK", 330, 180, VD),
         fg_delay=0.3, cam="punch", sfx=[("sting", 0.3, 0.4)]),
    dict(at="quer o Sammie e a música dele.", bg=juke_dentro(True), actors=[A("remmick_c", "apaixonado", 300, s=1.35, pose="reach", ghoul="both"), A("sammie_c", "apavorado", 790, s=1.35, flip=True, pose="scared"), VIO(950, 1180, 0.6, 0.3)],
         fg=say(300, 560, "SUA MÚSICA...", 380, 150, 54), fg_delay=0.2, cam="pan_r", sfx=[("heartbeat", 0.0, 0.45)]),
    dict(at="Mas o pior ainda vem.", bg=contador_card("1", "NOITE", cor=VM, sub="PRA SOBREVIVER"), actors=[ev(stamp("O PIOR", VM, 540, 1450, 140, -8), 0.6)], fg="",
         cam="punch", shake=True, trans="flash", sfx=[("rufo", 0.0, 0.4), ("impact", 0.6, 0.5)]),
    dict(at="Um por um, os amigos são mordidos", bg=juke_dentro(True), actors=[A("leo", "apavorado", 260, s=1.3, anim="panico"), A("malu", "gritando", 560, s=1.3, anim="corre", vel=(-160, 0)), A("seu_tonho", "evil", 860, s=1.3, pose="reach", ghoul="both", flip=True)],
         fg=stamp("NHAC!", VM, 760, 520, 150, 10), fg_delay=0.6, cam="pan_l", shake=True, fx="speed", sfx=[("mordida", 0.6, 0.5)]),
    dict(at="e passam pro outro lado.", bg=juke_dentro(True), actors=[A("leo", "creepy", 330, s=1.35, ghoul="both", pose="hips"), A("malu", "creepy", 760, s=1.35, ghoul="both", flip=True)],
         fg=label("OUTRO LADO", 330, 130, VM), fg_delay=0.1, cam="orbit", tint="red", sfx=[("glitch", 0.0, 0.4)]),
    dict(at="Até o Stack.", bg=juke_dentro(True), actors=[A("stack_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("ATÉ ELE", VM, 540, 480, 140, -8), fg_delay=0.1,
         cam="punch", flash=True, shake=True, sfx=[("boom", 0.0, 0.5)]),
    dict(at="O próprio irmão do Smoke", bg=juke_dentro(True), actors=[A("smoke_c", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg=label("SEU IRMÃO", 330, 150, AZ),
         fg_delay=0.1, cam="punch", auto_sfx=False, sfx=[("heartbeat", 0.0, 0.5)]),
    dict(at="vira um deles.", bg=juke_dentro(True), actors=[A("stack_vamp_c", "evil", 540, 1550, 1.8, anim="gira", ghoul="both")], fg=stamp("VAMPIRO", VM, 540, 480, 140, -8),
         fg_delay=0.3, cam="zoom_out_fast", tint="red", trans="glitch", sfx=[("susto", 0.0, 0.45)]),
    dict(at="No amanhecer,", musica="heroico", bg=juke_fora("dawn"), actors=[A("smoke_c", "furioso", 540, s=1.6, pose="fist_up")], fg=label("AMANHECER", 330, 140, LJ), fg_delay=0.0,
         cam="up", fx="embers", sfx=[("timpano", 0.0, 0.45)]),
    dict(at="Smoke enfrenta Remmick,", bg=juke_fora("dawn"), actors=[A("smoke_c", "furioso", 280, s=1.45, pose="fist_up", anim="corre", vel=(120, 0)), A("remmick_c", "furioso", 800, s=1.45, flip=True, ghoul="both", pose="arms_wide")],
         fg=stamp("POW!", AM, 540, 600, 160, -8), fg_delay=0.5, cam="pan_r", shake=True, sfx=[("impact", 0.5, 0.5)]),
    dict(at="e o sol termina o serviço.", bg=juke_fora("dawn"), actors=[A("remmick_c", "gritando", 540, 1560, 1.7, anim="cai", ghoul="both")], fg=stamp("SOL!", LJ, 540, 480, 160, -8),
         fg_delay=0.2, cam="punch", flash=True, shake=True, fx="embers", sfx=[("fogo", 0.0, 0.45), ("boom", 0.2, 0.4)]),
    dict(at="Sammie escapa vivo,", bg=juke_fora("dawn"), actors=[A("sammie_c", "aliviado", 540, 1530, 1.5, anim="corre", vel=(-200, 0)), VIO(800, 1200, 0.6, 0.2)],
         fg=label("VIVO!", 330, 170, VD), fg_delay=0.1, cam="pan_l", fx="leaves", sfx=[("passos", 0.0, 0.4)]),
    dict(at="agarrado ao violão.", bg=juke_fora("dawn"), actors=[A("sammie_c", "aliviado", 380, 2050, 2.4, no_gesture=True), VIO(820, 1150, 1.0, 0.2)], fg="", cam="punch",
         sfx=[("harpa", 0.2, 0.4)]),
    dict(at="Sessenta anos depois,", bg=contador_card("60", "ANOS", cor=CR, sub="DEPOIS"), actors=[ev(stamp("1992", AZ, 540, 1450, 140, -8), 0.6)], fg="",
         cam="zoom_out_fast", trans="zoom", sfx=[("tick", 0.0, 0.3), ("tick", 0.3, 0.3), ("ding", 0.6, 0.4)]),
    dict(at="já velhinho,", bg=clube_90(), actors=[A("sammie_velho_c", "pensativo", 540, s=1.7, pose="lean")], fg=label("SAMMIE", 330, 180, "#f8f4ec") + label("1992", 470, 100, AZ),
         fg_delay=0.0, cam="dolly", sfx=[("pop", 0.0, 0.35)]),
    dict(at="ele toca blues num bar.", bg=clube_90(), actors=[A("sammie_velho_c", "encantado", 380, s=1.5, anim="danca"), VIO(780, 1150, 0.8, 0.2)], fg=say(780, 560, "♪ BLUES ♪", 360, 150, 60),
         fg_delay=0.2, cam="orbit", fx="fireflies", sfx=[("pizz", 0.2, 0.4)]),
    dict(at="E quem entra pela porta?", bg=clube_90(), actors=[A("sammie_velho_c", "confuso", 540, 2050, 2.6, no_gesture=True)], fg=qm(860, 640, 260), fg_delay=0.2, cam="punch",
         sfx=[("click", 0.0, 0.5), ("duvida", 0.2, 0.4)]),
    dict(at="Stack, com a mesma cara", musica="terror", bg=clube_90(), actors=[A("stack_vamp_c", "convencido", 540, 1560, 1.8, pose="hips", ghoul="both")], fg=label("STACK", 330, 190, VM),
         fg_delay=0.0, cam="zoom_out_fast", flash=True, shake=True, tint="red", sfx=[("sting", 0.0, 0.5)]),
    dict(at="de sessenta anos antes.", bg=antes_depois_card("1930", "1992", c1=CR, c2=VM), actors=[A("stack_vamp_c", "piscadinha", 800, 1560, 1.05, ghoul="both"),
         ev(stamp("IGUALZINHO", "#141826", 540, 1180, 100, -8), 0.4)], fg="", cam="in", sfx=[("carimbo", 0.4, 0.45)]),
    dict(at="Você aceitaria viver pra sempre", bg=versus_card("VIVER", "ENVELHECER", c1=VM, c2=CR, sub1="PRA SEMPRE", sub2="COMO O SAMMIE"), actors=[ev(stamp("PRA SEMPRE?", VM, 540, 560, 90, -8), 0.5), ev(stamp("OU VELHINHO?", "#141826", 540, 1350, 80, 6), 1.0)], fg="", cam="dolly",
         sfx=[("whoosh", 0.0, 0.4), ("pop", 0.6, 0.35)]),
    dict(at="ou envelheceria como o Sammie?", bg=clube_90(), actors=[A("stack_vamp_c", "convencido", 300, s=1.35, ghoul="both", pose="point"), A("sammie_velho_c", "desconfiado", 780, s=1.35, flip=True, pose="cross")],
         fg=label("E VOCÊ?", 330, 160, AM), fg_delay=0.1, cam="pan_r", sfx=[("ding", 0.1, 0.4)]),
    dict(at="Porque naquela noite,", bg=juke_fora("night"), actors=[A("smoke_c", "sad", 330, s=1.35, pose="tired"), A("stack_c", "apavorado", 760, s=1.35, flip=True, pose="scared")],
         fg=label("NAQUELA NOITE", 330, 110, CR), fg_delay=0.0, cam="orbit", fx="fireflies", sfx=[("vento", 0.0, 0.4)]),
    dict(at="o irmão virou vampiro", bg=juke_dentro(True), actors=[A("stack_vamp_c", "evil", 540, 2050, 2.6, no_gesture=True, ghoul="both")], fg=stamp("VAMPIRO", VM, 540, 480, 140, -8),
         fg_delay=0.1, cam="punch", flash=True, tint="red", sfx=[("impact", 0.1, 0.5)]),
    dict(at="e nunca mais envelheceu.", bg=clube_90(), actors=[A("stack_vamp_c", "creepy", 540, 1560, 1.75, pose="hips", ghoul="both"), BAT(800, 560, 0.2)],
         fg=label("PECADORES", 220, 140, VM), fg_delay=0.1, cam="zoom_out_fast", fx="embers", sfx=[("boom", 0.1, 0.45)]),
]
