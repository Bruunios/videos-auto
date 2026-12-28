from scene_base import *
from bg5 import stamp
from bg10 import say, icon_angry, broken_heart
from bg28 import contador_card, versus_card, lista_card, antes_depois_card, timeline_card
from bg36 import furacao
from bg39 import cafe_chuva, escola_piscina, estacao_trem, praia_amanhecer, tubarao, buque, pino, motosserra, explosao, corrente

LOOK = "neon"
AM, VM, VD, AZ, RS, LJ, RX, BR, TQ = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a", "#c08aff", "#f8f4ec", "#2ac0b8"

EXP = lambda cx, cy, s=1.0: B(lambda t: explosao(0, 0, s, t=t), cx, cy, w=int(700 * s), h=int(700 * s))
TUB = lambda cx, cy, s=1.0, vx=0: B(lambda t: tubarao(vx * t, 0, s, t=t), cx, cy, w=int(760 * s) + abs(vx) * 3, h=int(520 * s))
PINO = lambda cx, cy, s=0.8, br=True, t_in=0.2: propP(pino(0, 0, s, brilho=br), cx, cy, int(420 * s), int(460 * s), "float", enter="pop", t_in=t_in)
SERRA = lambda cx, cy, s=0.8, rot=-15, t_in=0.1: B(lambda t: motosserra(0, 0, s, rot, ligada=True, t=t), cx, cy, w=int(760 * s), h=int(420 * s), enter="pop", t_in=t_in)
FLOR = lambda cx, cy, s=1.0, murcho=False, t_in=0.2: propP(buque(0, 0, s, murcho=murcho), cx, cy, int(320 * s), int(560 * s), "float", enter="pop", t_in=t_in)
RATO = lambda cx, cy, s=0.8: B(lambda t: mouse_mammal(0, 0, s, t=t), cx, cy, w=int(300 * s), h=int(260 * s))
CORR = lambda cx, cy, s=1.0, rot=0, t_in=0.2: propP(corrente(0, 0, s, rot), cx, cy, int(520 * s), int(160 * s), "float", enter="pop", t_in=t_in)

# fichas (iguais do início ao fim; versão NOSSA, nada do design oficial):
# Denji = cabelo azul-escuro bagunçado, jaqueta LARANJA; marca: motosserra laranja de corrente azul
# Reze = cabelo verde-água comprido, avental vinho; marca: pingente de anel-pino prateado no cordão rosa
# Makima = cabelo dourado comprido, casaco preto; marca: os ratinhos | tubarão = turquesa de barriga creme
SCENES = [
    # GANCHO — quadro 0: a garota do café no momento da virada, explosão atrás e o pino brilhando
    dict(at="A garota do café", musica="03_lofi_noite", bg=cafe_chuva(True, True), actors=[EXP(800, 560, 0.8), A("reze_c", "convencido", 540, s=1.6, pose="hips"), PINO(540, 1110, 0.4, True, 0.0)],
         fg=label("CHAINSAW MAN", 190, 110, LJ) + label("A REVIRAVOLTA", 290, 72, BR) + stamp("SPOILER", VM, 830, 1840, 80, -10),
         fg_delay=0, fg_enter=False, cam="in", flash=True, shake=True, trans="cut", sfx=[("boom", 0.0, 0.55), ("sting", 0.3, 0.4)]),
    dict(at="era uma bomba.", bg=cafe_chuva(True, True), actors=[A("reze_c", "piscadinha", 540, 2050, 2.6, no_gesture=True), PINO(780, 1250, 0.6, True, 0.1)], fg=stamp("BOMBA!", VM, 540, 480, 170, -8),
         fg_delay=0.2, cam="punch", shake=True, sfx=[("impact", 0.2, 0.5)]),
    dict(at="E o alvo dela", bg=contador_card("ALVO", "", cor=VM, sub="O CORAÇÃO DO DENJI"), actors=[A("denji_c", "confuso", 830, 1640, 0.9, flip=True, pose="shrug")], fg="", cam="in",
         sfx=[("tick", 0.0, 0.3), ("heartbeat", 0.3, 0.4)]),
    dict(at="era o coração do Denji.", bg=city("night"), actors=[A("denji_c", "apavorado", 540, s=1.6, pose="head_hold")], fg=label("DENJI", 330, 190, LJ) + label("versão animada do Studio Anime Flash", 1840, 36, BR) + heart(860, 900, 1.0, VM),
         fg_delay=0.0, cam="dolly", sfx=[("heartbeat", 0.0, 0.45)]),
    dict(at="Denji é o Chainsaw Man,", bg=city("night"), actors=[A("denji_c", "orgulhoso", 540, s=1.55, pose="flex"), SERRA(330, 620, 0.55, 30, 0.2), SERRA(760, 620, 0.55, -30, 0.3)],
         fg=label("CHAINSAW MAN", 1720, 120, LJ), fg_delay=0.1, cam="up", flash=True, fx="embers", sfx=[("motor", 0.1, 0.45), ("impact", 0.3, 0.35)]),
    dict(at="o rapaz com motosserras na cabeça.", bg=city("night"), actors=[A("denji_c", "gargalhada", 540, 2050, 2.6, no_gesture=True), SERRA(300, 560, 0.7, 30, 0.0), SERRA(790, 560, 0.7, -30, 0.1)],
         fg="", cam="punch", shake=True, sfx=[("motor", 0.0, 0.5)]),
    dict(at="Num dia de chuva,", bg=cafe_chuva(True), actors=[A("denji_c", "entediado", 300, s=1.35, pose="tired")], fg=label("CHUVA", 330, 170, AZ), fg_delay=0.2, cam="pan_r", fx="rain",
         sfx=[("chuva", 0.0, 0.4), ("trovao", 0.5, 0.3)]),
    dict(at="ele conhece Reze.", bg=cafe_chuva(True), actors=[A("denji_c", "encantado", 300, s=1.3, pose="stand"), A("reze_c", "rindo", 760, s=1.3, flip=True, pose="wave"), PINO(760, 1090, 0.3, False, 0.3)],
         fg=label("REZE", 330, 190, TQ), fg_delay=0.0, cam="dolly", fx="rain", sfx=[("sininhos", 0.0, 0.4)]),
    dict(at="Ela trabalha num café", bg=lanchonete(), actors=[A("reze_c", "happy", 540, s=1.6, pose="open"), propP(coffee(0, 0, 1.0), 860, 1150, 300, 300, "float", enter="pop", t_in=0.3)],
         fg=label("O CAFÉ", 330, 170, AM), fg_delay=0.2, cam="orbit", sfx=[("ding", 0.2, 0.4)]),
    dict(at="e parece perfeita.", bg=antes_depois_card("FOFA", "PERFEITA?", c1=RS, c2=TQ), actors=[A("reze_c", "piscadinha", 540, 1640, 0.95, pose="shy")], fg=qm(860, 900, 200), fg_delay=0.6,
         cam="in", sfx=[("whoosh", 0.0, 0.4), ("duvida", 0.6, 0.35)]),
    dict(at="Ela leva ele pra escola à noite", bg=escola_piscina(), actors=[A("reze_c", "rindo", 380, s=1.2, pose="walk", vel=(70, 0)), A("denji_c", "encantado", 700, s=1.2, pose="walk", vel=(70, 0))],
         fg=label("ESCOLA", 330, 170, RX), fg_delay=0.2, cam="pan_l", fx="fireflies", sfx=[("passos", 0.0, 0.35), ("sino", 0.5, 0.3)]),
    dict(at="e ensina ele a nadar.", bg=escola_piscina(), actors=[A("denji_c", "apavorado", 540, 1650, 1.4, anim="flutua"), A("reze_c", "gargalhada", 860, 1600, 1.0, flip=True, pose="point")],
         fg=stamp("SPLASH!", AZ, 540, 480, 140, -8), fg_delay=0.3, cam="orbit", fx="bubbles", sfx=[("splash", 0.2, 0.5), ("risadinha", 0.6, 0.35)]),
    dict(at="Denji se apaixona.", bg=escola_piscina(), actors=[A("denji_c", "apaixonado", 540, 2050, 2.6, no_gesture=True)], fg=heart(300, 600, 1.2, RS) + heart(800, 520, 0.9, RS), fg_delay=0.1,
         cam="punch", fx="hearts", sfx=[("harpa", 0.0, 0.45)]),
    dict(at="Só que ela sabia", bg=escola_piscina(), actors=[A("reze_c", "desconfiado", 540, s=1.6, pose="think"), PINO(540, 1110, 0.38, True, 0.3)], fg=label("ELA SABIA", 330, 160, VM), fg_delay=0.2,
         cam="dolly", sfx=[("rufo", 0.0, 0.4)]),
    dict(at="exatamente quem ele era.", bg=contador_card("100%", "SABIA", cor=VM, sub="QUE ELE ERA O CHAINSAW MAN"), actors=[A("reze_c", "convencido", 830, 1640, 0.9, flip=True, pose="cross")], fg="", cam="in",
         sfx=[("tick", 0.0, 0.3), ("sting", 0.5, 0.4)]),
    # RE-GANCHO
    dict(at="E aí tudo explode.", musica="06_batalha", bg=city("night"), actors=[EXP(540, 900, 1.3)], fg=stamp("BUM!", AM, 540, 480, 200, -8), fg_delay=0.0, cam="zoom_out_fast", flash=True, shake=True,
         trans="glitch", sfx=[("boom", 0.0, 0.6), ("glitch", 0.2, 0.35)]),
    dict(at="Literalmente.", bg=city("night"), actors=[A("denji_c", "tonto", 540, 1560, 1.4, anim="gira"), EXP(250, 700, 0.6), EXP(850, 800, 0.6)], fg="", cam="punch", shake=True,
         sfx=[("boom", 0.0, 0.45), ("tontura", 0.4, 0.35)]),
    dict(at="Reze é a Demônio Bomba,", bg=city("night"), actors=[EXP(540, 820, 1.2), A("reze_c", "furioso", 540, s=1.6, pose="both_up"), PINO(540, 1110, 0.4, True, 0.0)],
         fg=label("DEMÔNIO", 330, 170, RS) + label("BOMBA", 480, 150, AM), fg_delay=0.1, cam="up", flash=True, fx="embers", sfx=[("rugido", 0.1, 0.35), ("boom", 0.3, 0.45)]),
    dict(at="uma arma secreta de experimentos soviéticos.", bg=timeline_card([("1", "LABORATÓRIO"), ("2", "EXPERIMENTO"), ("3", "ARMA SECRETA")], 2, cor=RS), actors=[A("reze_c", "entediado", 830, 1640, 0.85, flip=True, pose="cross")],
         fg="", cam="dolly", sfx=[("tick", 0.0, 0.3), ("tick", 0.5, 0.3), ("sting", 1.0, 0.4)]),
    dict(at="A missão:", bg=lista_card("A MISSÃO", ["ACHAR O DENJI", "GANHAR CONFIANÇA", "ARRANCAR O CORAÇÃO"], 0, cor=VM), actors=[A("reze_c", "piscadinha", 830, 1640, 0.85, flip=True, pose="point_down")], fg="",
         cam="in", sfx=[("rufo", 0.0, 0.4)]),
    dict(at="arrancar o coração do Chainsaw Man.", bg=lista_card("A MISSÃO", ["ACHAR O DENJI", "GANHAR CONFIANÇA", "ARRANCAR O CORAÇÃO"], 2, cor=VM), actors=[A("denji_c", "apavorado", 830, 1640, 0.85, flip=True, pose="scared")],
         fg=broken_heart(300, 1500, 1.0), fg_delay=0.5, cam="punch", shake=True, sfx=[("ding", 0.2, 0.4), ("susto", 0.6, 0.4)]),
    dict(at="A cidade vira guerra.", bg=city("night"), actors=[EXP(250, 800, 0.8), EXP(820, 650, 1.0), A("denji_c", "furioso", 540, s=1.5, pose="fist_up")], fg=label("GUERRA", 330, 190, VM), fg_delay=0.2,
         cam="pan_r", shake=True, tint="red", fx="embers", sfx=[("boom", 0.0, 0.5), ("boom", 0.6, 0.4)]),
    dict(at="Explosão,", bg=city("night"), actors=[EXP(540, 900, 1.4)], fg="", cam="zoom_out_fast", flash=True, shake=True, sfx=[("boom", 0.0, 0.55)]),
    dict(at="tufão,", bg=city("night"), actors=[B(lambda t: furacao(0, 0, 1.2, giro=t * 500), 540, 900, w=900, h=1000), A("denji_c", "apavorado", 300, 1560, 1.1, anim="gira")], fg=stamp("TUFÃO!", AZ, 540, 480, 140, -8),
         fg_delay=0.0, cam="orbit", fx="leaves", sfx=[("vento", 0.0, 0.55)]),
    dict(at="e um tubarão do lado do Denji.", bg=fundo_mar(), actors=[TUB(540, 1000, 1.1, 0), A("denji_c", "gargalhada", 540, 1280, 0.8, anim="flutua")], fg=label("TUBARÃO!", 330, 170, TQ), fg_delay=0.1,
         cam="pan_l", fx="bubbles", sfx=[("splash", 0.0, 0.45), ("bolhas", 0.4, 0.35)]),
    dict(at="Denji prende ela com correntes", bg=city("night"), actors=[A("reze_c", "furioso", 540, s=1.6, pose="scared"), CORR(540, 980, 1.3, -10, 0.2), CORR(540, 1150, 1.3, 10, 0.4)], fg=stamp("PRESA!", AM, 540, 480, 150, -8),
         fg_delay=0.5, cam="punch", shake=True, sfx=[("click", 0.2, 0.4), ("carimbo", 0.5, 0.45)]),
    dict(at="e afunda os dois no mar.", bg=fundo_mar(), actors=[A("denji_c", "dormindo", 380, 1500, 1.1, anim="cai"), A("reze_c", "dormindo", 720, 1500, 1.1, flip=True, anim="cai")], fg="",
         cam="up", fx="bubbles", sfx=[("splash", 0.0, 0.5), ("bolhas", 0.4, 0.4)]),
    dict(at="Na praia,", musica="07_emocional", bg=praia_amanhecer(), actors=[A("denji_c", "aliviado", 300, s=1.3, pose="tired"), A("reze_c", "pensativo", 780, s=1.3, flip=True, pose="think")],
         fg=label("AMANHECER", 330, 140, AM), fg_delay=0.2, cam="dolly", sfx=[("mar", 0.0, 0.4)]),
    dict(at="em vez de odiar,", bg=praia_amanhecer(), actors=[A("denji_c", "encantado", 540, 2050, 2.6, no_gesture=True)], fg=broken_heart(860, 560, 0.9), fg_delay=0.2, cam="in",
         sfx=[("harpa", 0.1, 0.35)]),
    dict(at="ele convida: vamos fugir juntos?", bg=praia_amanhecer(), actors=[A("denji_c", "suplicante", 320, s=1.35, pose="reach"), A("reze_c", "envergonhado", 780, s=1.3, flip=True, pose="shy")],
         fg=say(320, 640, "VAMOS FUGIR?", 440, 150, 54), fg_delay=0.3, cam="pan_r", fx="sparkle", sfx=[("pop", 0.3, 0.4)]),
    dict(at="Ela recusa", bg=praia_amanhecer(), actors=[A("reze_c", "sad", 540, 2050, 2.6, no_gesture=True)], fg=stamp("NÃO.", VM, 540, 480, 170, -8), fg_delay=0.1, cam="punch",
         sfx=[("carimbo", 0.1, 0.45)]),
    dict(at="e vai pra estação de trem.", bg=estacao_trem(), actors=[A("reze_c", "sad", 540, s=1.4, pose="walk", vel=(150, 0))], fg=label("ESTAÇÃO", 1720, 140, AZ), fg_delay=0.2, cam="pan_l",
         sfx=[("passos", 0.0, 0.35), ("apito", 0.6, 0.35)]),
    dict(at="Mas muda de ideia.", bg=estacao_trem(), actors=[A("reze_c", "pensativo", 540, 2050, 2.6, no_gesture=True, expr2="aliviado")], fg=qm(860, 560, 220), fg_delay=0.2, cam="in",
         sfx=[("duvida", 0.1, 0.4), ("ding", 0.6, 0.4)]),
    dict(at="E corre de volta pro café.", bg=cafe_chuva(False), actors=[A("reze_c", "rindo", 540, s=1.4, pose="run1", anim="corre", vel=(-240, 0))], fg=stamp("VOLTA!", TQ, 540, 480, 140, -8), fg_delay=0.2,
         cam="pan_r", fx="speed", sfx=[("passos", 0.0, 0.45), ("whoosh", 0.3, 0.35)]),
    dict(at="Só que Makima,", musica="10_sombrio", bg=cafe_chuva(False, True), actors=[A("makima_c", "convencido", 540, s=1.6, pose="cross"), RATO(240, 1430, 0.8), RATO(840, 1440, 0.8)],
         fg=label("MAKIMA", 330, 190, BR), fg_delay=0.0, cam="up", tint="night", sfx=[("sting", 0.0, 0.45)]),
    dict(at="a chefe do Denji,", bg=contador_card("CHEFE", "", cor=BR, sub="A CHEFE DO DENJI"), actors=[A("makima_c", "piscadinha", 830, 1640, 0.9, flip=True, pose="hips"), RATO(260, 1500, 0.6)], fg="",
         cam="dolly", sfx=[("tick", 0.0, 0.3), ("miado", 0.5, 0.2)]),
    dict(at="esperava no caminho.", bg=cafe_chuva(False, True), actors=[A("makima_c", "convencido", 540, 2050, 2.6, no_gesture=True), RATO(220, 1450, 1.0), RATO(860, 1450, 1.0)], fg="", cam="punch",
         tint="night", sfx=[("heartbeat", 0.0, 0.4)]),
    dict(at="E Reze nunca chega.", bg=cafe_chuva(True, True), actors=[PINO(540, 1250, 0.9, False, 0.2)], fg=stamp("NUNCA", VM, 540, 480, 160, -8), fg_delay=0.5, cam="in", tint="gray", fx="rain",
         auto_sfx=False, sfx=[("chuva", 0.0, 0.4), ("sting", 0.5, 0.35)]),
    dict(at="Denji fica lá, sozinho,", bg=lanchonete(), actors=[A("denji_c", "sad", 540, s=1.55, pose="tired")], fg=label("SOZINHO", 330, 170, AZ), fg_delay=0.2, cam="dolly", auto_sfx=False,
         sfx=[("tick", 0.0, 0.3), ("tick", 0.8, 0.3)]),
    dict(at="com um buquê de flores.", bg=lanchonete(), actors=[A("denji_c", "cry", 540, 2050, 2.6, no_gesture=True), FLOR(800, 1300, 1.1, True, 0.2)], fg="", cam="punch", fx="leaves",
         sfx=[("harpa", 0.0, 0.35)]),
    dict(at="Ela gostava dele de verdade", bg=versus_card("AMOR", "MISSÃO", c1=RS, c2=VM, sub1="DE VERDADE", sub2="SÓ TRABALHO"), actors=[A("reze_c", "apaixonado", 270, 1640, 0.85, pose="shy")],
         fg=qm(820, 1000, 220), fg_delay=0.6, cam="in", sfx=[("whoosh", 0.0, 0.4), ("duvida", 0.6, 0.35)]),
    dict(at="ou era só a missão?", bg=cafe_chuva(True), actors=[A("reze_c", "desconfiado", 540, 2050, 2.6, no_gesture=True), PINO(800, 1300, 0.5, True, 0.2)], fg=label("E VOCÊ?", 330, 170, AM), fg_delay=0.1,
         cam="pan_l", fx="rain", sfx=[("ding", 0.1, 0.4)]),
    dict(at="Responde aí. Porque o Denji nunca soube", bg=lanchonete(), actors=[A("denji_c", "confuso", 540, s=1.55, pose="shrug"), FLOR(820, 1250, 0.9, False, 0.1)], fg=qm(300, 600, 220), fg_delay=0.2,
         cam="dolly", sfx=[("duvida", 0.2, 0.4)]),
    dict(at="que a garota do café", bg=cafe_chuva(True, True), actors=[EXP(800, 560, 0.8), A("reze_c", "convencido", 540, s=1.6, pose="hips"), PINO(540, 1110, 0.4, True, 0.0)],
         fg=label("CHAINSAW MAN", 190, 110, LJ), fg_delay=0.0, cam="in", flash=True, sfx=[("boom", 0.0, 0.45)]),
    dict(at="era uma bomba.", bg=cafe_chuva(True, True), actors=[A("reze_c", "piscadinha", 540, 2050, 2.6, no_gesture=True), PINO(780, 1250, 0.6, True, 0.1)], fg=stamp("BOMBA!", VM, 540, 480, 170, -8),
         fg_delay=0.1, cam="punch", shake=True, sfx=[("impact", 0.1, 0.5)]),
]
