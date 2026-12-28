from scene_base import *
from bg5 import stamp
from bg10 import say, icon_angry, broken_heart
from bg28 import contador_card, versus_card, lista_card, antes_depois_card, timeline_card, mito_verdade_card, ranking_card
from bg35 import mercadinho
from bg39 import celular, wifi_cortado, praia_futuro, mar_cabos, caixa_eletronico, cabo

LOOK = "vivo"
AM, VM, VD, AZ, RS, LJ, RX, BR, TQ = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a", "#c08aff", "#f8f4ec", "#3ac8b8"

CEL = lambda cx, cy, s=1.0, modo="lanterna", t_in=0.1: B(lambda t: celular(0, 0, s, modo, t=t), cx, cy, w=int(700 * s), h=int(1300 * s) if modo == "lanterna" else int(620 * s), enter="pop", t_in=t_in)
WIFI = lambda cx, cy, s=1.0, t_in=0.2: propP(wifi_cortado(0, 0, s), cx, cy, int(460 * s), int(420 * s), "float", enter="pop", t_in=t_in)
NOTA = lambda cx, cy, t_in=0.2: propP(f'<g>{bill(0, 0, -8)}</g>', cx, cy, 240, 160, "float", enter="pop", t_in=t_in)

# fichas: Bia do Celular = rabo de cavalo castanho-escuro, blusa turquesa, fone ROSA (marca: o celular na mão)
# Seu Lauro = padeiro careca de bigode, chapéu de chef | vovo_lu, seu_tonho, caio = vizinhos
SCENES = [
    # GANCHO — quadro 0: o celular só acende a lanterna, sem rede nenhuma
    dict(at="Seu celular vira", musica="05_eletronico_divertido", bg=quarto(True), actors=[A("bia_cel_c", "apavorado", 380, s=1.5, pose="scared"), CEL(780, 980, 0.9, "lanterna", 0.0)],
         fg=label("E SE A", 170, 100, AM) + label("INTERNET CAÍSSE?", 280, 92, BR) + stamp("E SE?", VM, 830, 1840, 90, -10),
         fg_delay=0, fg_enter=False, cam="in", flash=True, shake=True, trans="cut", sfx=[("glitch", 0.0, 0.5), ("susto", 0.2, 0.4)]),
    dict(at="só uma lanterna cara.", bg=quarto(True), actors=[CEL(540, 1000, 1.2, "lanterna", 0.0)], fg=stamp("SÓ LUZ!", AM, 540, 420, 140, -8), fg_delay=0.2, cam="punch",
         sfx=[("click", 0.0, 0.4), ("fracasso", 0.4, 0.35)]),
    dict(at="E isso no Brasil inteiro,", bg=city("night"), actors=[WIFI(540, 700, 1.2, 0.1)], fg=label("BRASIL INTEIRO", 330, 110, VD), fg_delay=0.1, cam="zoom_out_fast", tint="night",
         sfx=[("whoosh", 0.0, 0.4), ("glitch", 0.3, 0.35)]),
    dict(at="por uma semana.", bg=contador_card("7", "DIAS", cor=AM, sub="SEM INTERNET"), actors=[A("bia_cel_c", "suplicante", 830, 1640, 0.9, flip=True, pose="head_hold")], fg="", cam="in",
         sfx=[("tick", 0.0, 0.3), ("timpano", 0.5, 0.4)]),
    dict(at="Mais de noventa por cento dos brasileiros", bg=contador_card("90%", "USAM", cor=TQ, sub="DOS BRASILEIROS (IBGE)"), actors=[A("bia_cel_c", "orgulhoso", 830, 1640, 0.9, flip=True, pose="count")],
         fg=label("BIA", 1760, 100, TQ), fg_delay=0.3, cam="dolly", sfx=[("tick", 0.0, 0.3), ("ding", 0.6, 0.4)]),
    dict(at="usam a internet, segundo o IBGE.", bg=praca(), actors=[A("bia_cel_c", "rindo", 300, s=1.25, pose="walk", vel=(80, 0)), A("caio", "encantado", 760, s=1.25, flip=True, pose="stand"),
         CEL(300, 980, 0.3, "zap", 0.2)], fg=label("versão animada do ImaginaSó", 1840, 36, BR), fg_delay=0.0, cam="pan_r", sfx=[("passarinho", 0.0, 0.3), ("pop", 0.4, 0.35)]),
    dict(at="Agora imagina que ela cai.", bg=praca(), actors=[A("bia_cel_c", "confuso", 540, 2050, 2.6, no_gesture=True)], fg=qm(860, 560, 240), fg_delay=0.2, cam="punch",
         sfx=[("duvida", 0.1, 0.4)]),
    dict(at="Tudo de uma vez.", bg=city("night"), actors=[WIFI(300, 700, 0.8, 0.0), WIFI(780, 900, 0.8, 0.2), WIFI(500, 1250, 0.8, 0.4)], fg=stamp("CAIU!", VM, 540, 480, 170, -8), fg_delay=0.3,
         cam="orbit", shake=True, flash=True, sfx=[("glitch", 0.0, 0.45), ("boom", 0.3, 0.45)]),
    dict(at="Hipótese.", bg=mito_verdade_card("É SÓ UMA HIPÓTESE", True), actors=[A("prof_zeca", "pensativo", 830, 1640, 0.9, flip=True, pose="think")], fg="", cam="in",
         sfx=[("ding", 0.2, 0.4)]),
    dict(at="Primeiro minuto:", bg=timeline_card([("1 MIN", "ZAP MUDO"), ("1 H", "PIX PARA"), ("3 DIAS", "SEM DELIVERY"), ("7 DIAS", "VOLTA")], 0, cor=TQ),
         actors=[A("bia_cel_c", "desconfiado", 830, 1640, 0.85, flip=True, pose="point_down")], fg="", cam="dolly", sfx=[("tick", 0.0, 0.35)]),
    dict(at="o WhatsApp não manda nada.", bg=sala_estar(), actors=[A("bia_cel_c", "furioso", 380, s=1.45, pose="fist_up"), CEL(800, 1050, 0.6, "sem_sinal", 0.1)], fg=say(380, 560, "ENVIA!!!", 400, 140, 60), fg_delay=0.3,
         cam="pan_r", shake=True, sfx=[("click", 0.1, 0.35), ("click", 0.4, 0.35), ("fracasso", 0.8, 0.35)]),
    dict(at="O grupo da família fica mudo.", bg=sala_estar(), actors=[A("vovo_lu", "entediado", 300, s=1.25, pose="tired"), A("seu_tonho", "dormindo", 780, s=1.25, flip=True, pose="cross"), CEL(540, 1150, 0.45, "zap", 0.2)],
         fg=label("SILÊNCIO", 330, 160, AZ), fg_delay=0.3, cam="dolly", sfx=[("ronco", 0.4, 0.3), ("tick", 0.0, 0.3)]),
    dict(at="Primeira hora: o Pix para.", bg=mercadinho(), actors=[A("bia_cel_c", "apavorado", 540, s=1.55, pose="head_hold"), CEL(840, 1050, 0.45, "sem_sinal", 0.3)], fg=stamp("PIX PAROU", VM, 540, 760, 120, -8), fg_delay=0.4,
         cam="punch", shake=True, sfx=[("carimbo", 0.4, 0.5), ("susto", 0.6, 0.35)]),
    dict(at="Neste mês ele bateu recorde:", bg=lista_card("RECORDE DO PIX", ["18 DE DEZEMBRO", "UM DIA SÓ", "MAIS DE 330 MILHÕES"], 0, cor=VD), actors=[A("caio", "orgulhoso", 830, 1640, 0.85, flip=True, pose="victory")], fg="",
         cam="in", sfx=[("rufo", 0.0, 0.4), ("fanfarra", 0.8, 0.35)]),
    dict(at="mais de trezentos e trinta milhões de transferências num dia.", bg=contador_card("330", "MILHÕES", cor=VD, sub="DE PIX NUM DIA (BC)"), actors=[NOTA(240, 1500, 0.2), NOTA(840, 1480, 0.5)],
         fg=stamp("RECORDE!", AM, 540, 300, 110, -8), fg_delay=1.0, cam="dolly", fx="confetti", sfx=[("moeda", 0.2, 0.4), ("moeda", 0.6, 0.4), ("carimbo", 1.0, 0.45)]),
    dict(at="Sem Pix, a padaria", musica="02_lofi_curioso", bg=lanchonete(), actors=[A("padeiro_c", "convencido", 540, s=1.6, pose="cross")], fg=label("SEU LAURO", 330, 150, LJ), fg_delay=0.1, cam="up",
         sfx=[("sino", 0.0, 0.4)]),
    dict(at="só aceita dinheiro vivo.", bg=lanchonete(), actors=[A("padeiro_c", "desconfiado", 540, 2050, 2.6, no_gesture=True), NOTA(820, 1300, 0.2)], fg=say(540, 560, "SÓ DINHEIRO!", 460, 150, 56), fg_delay=0.2,
         cam="punch", sfx=[("moeda", 0.2, 0.4)]),
    dict(at="E quase ninguém tem.", bg=lanchonete(), actors=[A("bia_cel_c", "envergonhado", 380, s=1.35, pose="shrug"), A("padeiro_c", "nojo", 800, s=1.3, flip=True, pose="hips")], fg=stamp("R$ 0,00", VM, 540, 480, 130, -8),
         fg_delay=0.3, cam="pan_l", sfx=[("fracasso", 0.2, 0.45), ("carimbo", 0.4, 0.35)]),
    dict(at="Fila no caixa eletrônico,", bg=caixa_eletronico(), actors=[A("seu_tonho", "entediado", 150, s=1.0, pose="tired"), A("vovo_lu", "furioso", 400, s=1.0, pose="hips"), A("caio", "tonto", 650, s=1.0, pose="lean"),
         A("bia_cel_c", "suplicante", 900, s=1.0, pose="cross")], fg=label("FILA", 1720, 170, AM), fg_delay=0.1, cam="pan_r", sfx=[("passos", 0.0, 0.35), ("buzina", 0.6, 0.25)]),
    dict(at="que também depende da rede.", bg=caixa_eletronico(), actors=[A("vovo_lu", "gritando", 540, 2050, 2.6, no_gesture=True), WIFI(840, 700, 0.6, 0.3)], fg=stamp("FORA DO AR", VM, 540, 480, 110, -8),
         fg_delay=0.4, cam="punch", shake=True, sfx=[("glitch", 0.3, 0.4), ("carimbo", 0.5, 0.4)]),
    # RE-GANCHO
    dict(at="E aí vem a parte que ninguém imagina.", musica="04_e_se_futurista", bg=fundo_mar(), actors=[A("bia_cel_c", "encantado", 540, 1560, 1.4, anim="flutua")], fg=label("SEGREDO", 330, 180, RX),
         fg_delay=0.2, cam="zoom_out_fast", flash=True, trans="glitch", fx="bubbles", sfx=[("riser", 0.0, 0.45), ("bolhas", 0.4, 0.35)]),
    dict(at="Quase noventa por cento dos dados que chegam de fora", bg=contador_card("90%", "DOS DADOS", cor=AM, sub="QUE CHEGAM DE FORA"), actors=[A("prof_zeca", "orgulhoso", 830, 1640, 0.9, flip=True, pose="count")], fg="",
         cam="in", sfx=[("tick", 0.0, 0.3), ("ding", 0.6, 0.4)]),
    dict(at="passam por uma única praia:", bg=praia_futuro(False), actors=[A("surfista", "confuso", 540, s=1.5, pose="shrug")], fg=qm(860, 560, 240), fg_delay=0.3, cam="pan_l",
         sfx=[("mar", 0.0, 0.4), ("duvida", 0.4, 0.35)]),
    dict(at="a Praia do Futuro,", bg=praia_futuro(True), actors=[A("surfista", "encantado", 760, s=1.3, flip=True, pose="point_down")], fg=label("PRAIA DO", 300, 140, AM) + label("FUTURO", 440, 150, BR), fg_delay=0.1,
         cam="up", fx="sparkle", sfx=[("sparkle", 0.1, 0.45), ("mar", 0.0, 0.3)]),
    dict(at="em Fortaleza.", bg=praia_futuro(True), actors=[A("surfista", "orgulhoso", 540, 2050, 2.6, no_gesture=True)], fg=stamp("FORTALEZA", LJ, 540, 480, 120, -8), fg_delay=0.1,
         cam="punch", sfx=[("carimbo", 0.1, 0.45)]),
    dict(at="São dezesseis cabos no fundo do mar", bg=mar_cabos(), actors=[B(lambda t: fish(-300 + t * 300, 0, 0.9, t=t), 540, 800, w=1200, h=300)], fg=label("16 CABOS", 330, 170, AM), fg_delay=0.2,
         cam="pan_r", fx="bubbles", sfx=[("bolhas", 0.0, 0.4), ("baleia", 0.6, 0.25)]),
    dict(at="ligando a gente ao mundo.", bg=lista_card("O CABO LIGA A GENTE", ["À EUROPA", "À ÁFRICA", "ÀS AMÉRICAS"], 2, cor=TQ), actors=[A("prof_zeca", "encantado", 830, 1640, 0.85, flip=True, pose="arms_wide")], fg="",
         cam="dolly", sfx=[("tick", 0.0, 0.3), ("ding", 0.5, 0.4)]),
    dict(at="No terceiro dia,", bg=timeline_card([("1 MIN", "ZAP MUDO"), ("1 H", "PIX PARA"), ("3 DIAS", "SEM DELIVERY"), ("7 DIAS", "VOLTA")], 2, cor=TQ),
         actors=[A("bia_cel_c", "entediado", 830, 1640, 0.85, flip=True, pose="tired")], fg="", cam="in", sfx=[("tick", 0.0, 0.35)]),
    dict(at="somem o aplicativo de transporte", bg=rua_bairro("tarde"), actors=[A("caio", "furioso", 300, s=1.3, pose="wave"), B(lambda t: car_p(200 + t * 500, 0, 0.9), 540, 1450, w=1500, h=320)],
         fg=stamp("SEM CARRO", VM, 540, 480, 120, -8), fg_delay=0.5, cam="pan_l", fx="speed", sfx=[("motor", 0.0, 0.35), ("carimbo", 0.5, 0.4)]),
    dict(at="e o delivery.", bg=quarto(False), actors=[A("bia_cel_c", "suplicante", 540, s=1.5, pose="both_up"), propP(pizza(0, 0, 0.9), 820, 800, 340, 340, "float", enter="pop", t_in=0.1)],
         fg=stamp("CANCELADO", VM, 540, 480, 110, -8), fg_delay=0.4, cam="orbit", sfx=[("mordida", 0.0, 0.3), ("fracasso", 0.4, 0.4)]),
    dict(at="O mercado volta a anotar fiado no caderno.", bg=mercadinho(), actors=[A("seu_tonho", "piscadinha", 540, s=1.55, pose="count")], fg=say(540, 560, "FIADO, HEIN!", 440, 150, 56) + label("FIADO", 1720, 140, LJ),
         fg_delay=0.2, cam="dolly", sfx=[("pencil", 0.2, 0.45), ("risadinha", 0.8, 0.3)]),
    dict(at="No sétimo dia,", musica="10_sambinha", bg=timeline_card([("1 MIN", "ZAP MUDO"), ("1 H", "PIX PARA"), ("3 DIAS", "SEM DELIVERY"), ("7 DIAS", "VOLTA")], 3, cor=VD),
         actors=[A("bia_cel_c", "encantado", 830, 1640, 0.85, flip=True, pose="victory")], fg="", cam="in", sfx=[("tick", 0.0, 0.35)]),
    dict(at="a internet volta.", bg=quarto(False), actors=[A("bia_cel_c", "gargalhada", 540, 1560, 1.5, anim="pula"), CEL(840, 1000, 0.45, "zap", 0.1)], fg=stamp("VOLTOU!", VD, 540, 480, 150, -8), fg_delay=0.2,
         cam="zoom_out_fast", flash=True, fx="confetti", sfx=[("fanfarra", 0.1, 0.45)]),
    dict(at="E todo mundo descobre", bg=praca(), actors=[A("vovo_lu", "rindo", 300, s=1.3, pose="open"), A("caio", "encantado", 760, s=1.3, flip=True, pose="wave")], fg=label("DESCOBERTA", 330, 140, RX), fg_delay=0.2,
         cam="pan_r", fx="leaves", sfx=[("passarinho", 0.0, 0.35)]),
    dict(at="que o vizinho sabe conversar.", bg=praca(), actors=[A("seu_tonho", "gargalhada", 360, s=1.35, pose="arms_wide"), A("bia_cel_c", "rindo", 760, s=1.3, flip=True, pose="open")],
         fg=say(360, 620, "BOM DIA!", 360, 130, 56), fg_delay=0.2, cam="orbit", fx="confetti", sfx=[("risadinha", 0.2, 0.4), ("aplauso", 0.6, 0.3)]),
    dict(at="Você aguentaria a semana inteira", bg=versus_card("AGUENTO", "DESISTO", c1=VD, c2=VM, sub1="A SEMANA TODA", sub2="NO 1º DIA"), actors=[A("bia_cel_c", "desconfiado", 270, 1640, 0.85, pose="think")],
         fg=qm(820, 1000, 220), fg_delay=0.6, cam="in", sfx=[("whoosh", 0.0, 0.4), ("duvida", 0.6, 0.35)]),
    dict(at="ou desistiria no primeiro dia?", bg=quarto(True), actors=[A("bia_cel_c", "suplicante", 540, 2050, 2.6, no_gesture=True)], fg=label("E VOCÊ?", 330, 170, AM), fg_delay=0.1, cam="punch",
         sfx=[("ding", 0.1, 0.4)]),
    dict(at="Comenta. Porque sem internet,", bg=city("night"), actors=[WIFI(540, 800, 1.1, 0.1)], fg="", cam="dolly", tint="night", sfx=[("glitch", 0.1, 0.4)]),
    dict(at="seu celular vira", bg=quarto(True), actors=[A("bia_cel_c", "apavorado", 380, s=1.5, pose="scared"), CEL(780, 980, 0.9, "lanterna", 0.0)], fg=label("E SE A", 170, 100, AM) + label("INTERNET CAÍSSE?", 280, 92, BR),
         fg_delay=0.0, cam="in", shake=True, sfx=[("susto", 0.0, 0.4)]),
    dict(at="só uma lanterna cara.", bg=quarto(True), actors=[CEL(540, 1000, 1.2, "lanterna", 0.0)], fg=stamp("SÓ LUZ!", AM, 540, 420, 140, -8), fg_delay=0.1, cam="punch", flash=True,
         sfx=[("click", 0.0, 0.4), ("fracasso", 0.3, 0.35)]),
]
