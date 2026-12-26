from scene_base import *
from bg5 import stamp
from bg28 import contador_card, versus_card, timeline_card, antes_depois_card, mito_verdade_card, lista_card, supermercado, escritorio, metro, rua_chuva_neon, festa
from bg34 import aura
from bg35 import mercadinho

LOOK = "vivo"
AM, VM, VD, AZ, RS, LJ, RX = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a", "#c08aff"


def ev(svg, t_in):
    return P(svg, 0, 0, 1080, 1920, "float", enter="pop", t_in=t_in)


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


# fichas (versão NOSSA): Sakamoto gordo = avental laranja + FAIXA VERMELHA na testa (marca dele, nos 2 visuais);
# Sakamoto lendário = terno vinho + faixa vermelha; Aoi = ruiva, uniforme verde-água; Hana = vestido amarelo;
# Shin = camisa azul-céu + FONE (marca: lê mentes); Lu = coque roxo, roupa coral; velha amiga = chapéu e óculos escuros.
SCENES = [
    # GANCHO: o assassino lendário atrás do caixa do mercadinho
    dict(at="O maior assassino", musica="11_citypop", bg=supermercado(), actors=[A("sakamoto_c", "convencido", 540, 1600, 1.7, pose="hips"), billP(200, 900, -12, 0.3), billP(780, 820, 10, 0.5)],
         fg=label("SAKAMOTO DAYS", 230, 100, AM) + label("A REVIRAVOLTA", 330, 76, "#f8f4ec") + say(780, 640, "VIROU CAIXA", 380, 140, 54) + stamp("LENDA", VM, 230, 1700, 90, -10),
         fg_delay=0, fg_enter=False, cam="in", flash=True, shake=True, trans="cut", sfx=[("boom", 0.0, 0.5), ("moeda", 0.4, 0.4)]),
    dict(at="do mundo", bg=rua_chuva_neon(), actors=[A("sakamoto_lenda_c", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=stamp("Nº 1", VM, 540, 480, 160, -8), fg_delay=0.1,
         cam="punch", shake=True, sfx=[("impact", 0.0, 0.5)]),
    dict(at="virou caixa.", bg=supermercado(), actors=[A("sakamoto_c", "piscadinha", 540, 2050, 2.6, no_gesture=True)], fg=stamp("CAIXA", AM, 540, 480, 150, 8), fg_delay=0.1,
         cam="zoom_out_fast", sfx=[("ding", 0.1, 0.45)]),
    dict(at="De mercadinho.", bg=mercadinho(), actors=[A("sakamoto_c", "happy", 540, s=1.5, pose="wave")], fg=label("versão animada do Studio Anime Flash", 1840, 36, "#f8f4ec"), fg_delay=0.0,
         cam="dolly", fx="confetti", sfx=[("sininhos", 0.0, 0.4)]),
    dict(at="Em Sakamoto Days,", bg=mercadinho(), actors=[A("sakamoto_c", "orgulhoso", 540, 2050, 2.6, no_gesture=True)], fg=label("SAKAMOTO", 1050, 160, VM), fg_delay=0.0, cam="punch",
         sfx=[("pop", 0.0, 0.4)]),
    dict(at="Taro Sakamoto era uma lenda:", bg=rua_chuva_neon(), actors=[A("sakamoto_lenda_c", "convencido", 540, s=1.75, pose="cross")],
         fg=label("O LENDÁRIO", 330, 120, VM), fg_delay=0.1, cam="up", tint="red", fx="rain", sfx=[("sting", 0.0, 0.45)]),
    dict(at="ninguém escapava dele.", bg=rua_chuva_neon(), actors=[A("matador_c", "apavorado", 760, 1560, 1.4, anim="corre", vel=(260, 0)), A("sakamoto_lenda_c", "furioso", 300, s=1.4, pose="point")],
         fg=stamp("FIM!", VM, 760, 620, 140, -8), fg_delay=0.5, cam="pan_r", fx="speed", shake=True, sfx=[("whoosh", 0.0, 0.4), ("impact", 0.5, 0.45)]),
    dict(at="Até que ele se apaixonou", musica="01_emocional_piano", bg=supermercado(), actors=[A("sakamoto_lenda_c", "apaixonado", 300, s=1.35, pose="shy"), A("aoi_c", "happy", 780, s=1.35, flip=True, pose="wave")],
         fg="", cam="dolly", fx="hearts", sfx=[("harpa", 0.0, 0.4)]),
    dict(at="pela moça do caixa, Aoi.", bg=supermercado(), actors=[A("aoi_c", "encantado", 540, 2050, 2.6, no_gesture=True)], fg=label("AOI", 330, 200, AZ), fg_delay=0.1, cam="punch",
         fx="sparkle", sfx=[("sparkle", 0.1, 0.4)]),
    dict(at="Ela fez uma única exigência:", bg=supermercado(), actors=[A("aoi_c", "desconfiado", 540, s=1.7, pose="point_up")], fg=say(540, 560, "SÓ UMA COISA...", 520, 150, 56), fg_delay=0.2,
         cam="in", sfx=[("duvida", 0.2, 0.35)]),
    dict(at="nunca mais matar.", bg=mito_verdade_card("Ele nunca mais vai matar", True), actors=[A("aoi_c", "furioso", 830, 1600, 1.0, flip=True, pose="point")], fg="", cam="zoom_out_fast",
         sfx=[("carimbo", 0.4, 0.5)]),
    dict(at="Ele aceitou.", bg=supermercado(), actors=[A("sakamoto_lenda_c", "apaixonado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("PROMETO", VD, 540, 480, 140, -8), fg_delay=0.1,
         cam="punch", fx="hearts", sfx=[("ding", 0.1, 0.4)]),
    dict(at="Casou, teve uma filha, a Hana,", bg=sala_estar(), actors=[A("sakamoto_lenda_c", "rindo", 260, s=1.3, pose="arms_wide"), A("aoi_c", "happy", 560, s=1.3, pose="wave"), A("hana_c", "rindo", 830, s=1.25, anim="pula")],
         fg=label("HANA", 330, 180, AM), fg_delay=0.9, cam="pan_r", fx="confetti", sfx=[("sino", 0.0, 0.35), ("boing", 0.9, 0.35)]),
    dict(at="abriu uma lojinha de conveniência", bg=mercadinho(), actors=[A("sakamoto_lenda_c", "orgulhoso", 300, s=1.35, pose="point"), A("aoi_c", "happy", 780, s=1.35, flip=True, pose="victory")],
         fg=stamp("ABERTO", VD, 540, 1050, 130, -8), fg_delay=0.5, cam="zoom_out_fast", sfx=[("fanfarra", 0.4, 0.4)]),
    dict(at="e trocou o terno por um avental.", bg=antes_depois_card("TERNO", "AVENTAL", c1="#5a1e2e", c2=LJ), actors=[A("sakamoto_c", "happy", 820, 1600, 1.0, flip=True, pose="salute")], fg="",
         cam="in", trans="glitch", sfx=[("whoosh", 0.0, 0.4), ("pop", 0.6, 0.4)]),
    dict(at="E engordou.", bg=supermercado(), actors=[A("sakamoto_c", "envergonhado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("GORDINHO", AM, 540, 480, 130, -8), fg_delay=0.2,
         cam="punch", sfx=[("mola", 0.2, 0.45)]),
    dict(at="Muito.", bg=supermercado(), actors=[A("sakamoto_c", "rindo", 540, s=1.9, pose="arms_wide"), pr(hot_dog(0, 0, 1.2), 840, 1000, 300, 220, 0.0), pr(pizza(0, 0, 1.0), 240, 1050, 300, 300, 0.2)],
         fg="", cam="zoom_out_fast", shake=True, sfx=[("mordida", 0.1, 0.45)]),
    dict(at="Anos depois, aparece Shin,", bg=mercadinho(), actors=[A("shin_c", "convencido", 540, 1560, 1.6, anim="corre", vel=(-120, 0))],
         fg=label("SHIN", 1050, 200, AZ), fg_delay=0.3, cam="pan_l", sfx=[("passos", 0.0, 0.4), ("sting", 0.3, 0.4)]),
    dict(at="um ex-parceiro que lê mentes,", bg=escritorio(), actors=[A("shin_c", "pensativo", 540, 2050, 2.6, no_gesture=True), ev(aura(540, 700, 300, AZ), 0.2)], fg=stamp("LÊ MENTES", AZ, 540, 480, 110, -8),
         fg_delay=0.3, cam="punch", fx="sparkle", sfx=[("magia", 0.2, 0.4)]),
    dict(at="mandado pra acabar com ele.", bg=supermercado(), actors=[A("shin_c", "furioso", 300, s=1.4, pose="point"), A("sakamoto_c", "entediado", 780, s=1.45, flip=True, pose="cross")],
         fg=stamp("VS", VM, 540, 600, 150, -8), fg_delay=0.4, cam="dolly", tint="red", sfx=[("rufo", 0.0, 0.4), ("impact", 0.4, 0.45)]),
    dict(at="Shin lê cada pensamento do Sakamoto", musica="06_batalha", bg=supermercado(), actors=[A("shin_c", "confuso", 540, 2050, 2.6, no_gesture=True)],
         fg=say(300, 560, "ESQUERDA!", 320, 140, 50) + say(780, 700, "DIREITA?!", 320, 140, 50), fg_delay=0.1, cam="orbit", sfx=[("tick", 0.1, 0.35), ("tick", 0.5, 0.35)]),
    dict(at="e mesmo assim perde.", bg=supermercado(), actors=[A("shin_c", "tonto", 540, 1560, 1.6, anim="gira"), A("sakamoto_c", "convencido", 880, s=1.3, flip=True, pose="victory")],
         fg=stamp("K.O.", VM, 540, 520, 160, -8), fg_delay=0.4, cam="zoom_out_fast", shake=True, flash=True, sfx=[("boom", 0.4, 0.5)]),
    dict(at="E vira funcionário da loja.", bg=mercadinho(), actors=[A("shin_c", "aliviado", 300, s=1.35, pose="salute"), A("sakamoto_c", "happy", 780, s=1.4, flip=True, pose="wave")],
         fg=label("FUNCIONÁRIO", 1050, 110, VD), fg_delay=0.2, cam="pan_r", fx="confetti", sfx=[("aplauso", 0.2, 0.35)]),
    dict(at="Aí tudo vira de cabeça pra baixo.", bg=mercadinho("night"), actors=[A("sakamoto_c", "apavorado", 540, 1500, 1.5, anim="gira")], fg=stamp("VIROU!", VM, 540, 1000, 150, -8),
         fg_delay=0.3, cam="zoom_out_fast", trans="whip_v", shake=True, sfx=[("tontura", 0.0, 0.4), ("impact", 0.3, 0.4)]),
    dict(at="Alguém coloca um prêmio", bg=escritorio(), actors=[A("rion_c", "convencido", 540, s=1.7, pose="cross")], fg=label("???", 330, 220, VM), fg_delay=0.1, cam="dolly", tint="red",
         sfx=[("sting", 0.0, 0.45)]),
    dict(at="de um bilhão de ienes", bg=contador_card("1 BI", "DE IENES", cor=AM, sub="PELA CABEÇA DELE"), actors=[billP(150, 300, -10, 0.2), billP(800, 250, 12, 0.5)], fg="",
         cam="in", sfx=[("moeda", 0.2, 0.4), ("moeda", 0.5, 0.4)]),
    dict(at="pela cabeça do Sakamoto.", bg=mercadinho("night"), actors=[A("sakamoto_c", "apavorado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("PROCURADO", VM, 540, 1000, 120, -8), fg_delay=0.2,
         cam="punch", shake=True, sfx=[("carimbo", 0.2, 0.5)]),
    dict(at="Agora todo assassino do Japão", bg=metro(), actors=[A("matador_c", "furioso", 220, s=1.25, anim="corre", vel=(120, 0)), A("rocky", "furioso", 540, s=1.3, pose="fist_up"), A("vilao", "evil", 860, s=1.25, flip=True, pose="cross")],
         fg=label("TODO MUNDO", 330, 120, VM), fg_delay=0.2, cam="pan_l", fx="speed", sfx=[("motor", 0.0, 0.35), ("whoosh", 0.3, 0.4)]),
    dict(at="quer entrar naquele mercadinho.", bg=mercadinho("night"), actors=[A("matador_c", "furioso", 300, s=1.4, anim="corre", vel=(160, 0)), A("vilao", "gritando", 760, s=1.4, flip=True, pose="arms_wide")],
         fg=stamp("INVASÃO", VM, 540, 1000, 130, -8), fg_delay=0.5, cam="dolly", shake=True, sfx=[("buzina", 0.0, 0.35), ("impact", 0.5, 0.45)]),
    dict(at="Ele luta com o que estiver por perto,", bg=supermercado(), actors=[A("sakamoto_c", "furioso", 540, 1560, 1.6, anim="pula"), pr(banana(0, 0, 1.2), 240, 900, 260, 200, 0.2), pr(sorvete(0, 0, 1.0), 840, 860, 220, 320, 0.5)],
         fg=say(540, 520, "PEGA A BANANA!", 480, 140, 50), fg_delay=0.3, cam="orbit", fx="speed", sfx=[("boing", 0.2, 0.4), ("splash", 0.6, 0.35)]),
    dict(at="protege a família", bg=sala_estar(), actors=[A("sakamoto_c", "orgulhoso", 300, s=1.45, pose="arms_wide"), A("aoi_c", "aliviado", 640, s=1.3, flip=True), A("hana_c", "happy", 860, s=1.2, flip=True, pose="wave")],
         fg=label("FAMÍLIA", 330, 160, AM), fg_delay=0.2, cam="pan_r", fx="hearts", sfx=[("harpa", 0.2, 0.35)]),
    dict(at="e não quebra a promessa:", bg=supermercado(), actors=[A("sakamoto_c", "pensativo", 540, 2050, 2.6, no_gesture=True)], fg=stamp("PROMESSA", VD, 540, 480, 120, -8), fg_delay=0.3, cam="punch",
         sfx=[("carimbo", 0.3, 0.45)]),
    dict(at="ninguém morre.", bg=lista_card("REGRAS DO SAKAMOTO", ["PROTEGER A FAMÍLIA", "NINGUÉM MORRE", "NÃO FECHAR A LOJA"], 1, cor=VD), actors=[A("sakamoto_c", "happy", 830, 1600, 1.0, flip=True, pose="count")],
         fg="", cam="in", sfx=[("tick", 0.0, 0.3), ("ding", 0.6, 0.4)]),
    dict(at="A loja ganha mais uma funcionária, a Lu,", bg=mercadinho(), actors=[A("lu_c", "convencido", 540, s=1.7, pose="hips")], fg=label("LU", 1050, 220, RS), fg_delay=0.6,
         cam="zoom_out_fast", fx="sparkle", sfx=[("sininhos", 0.0, 0.35), ("pop", 0.6, 0.4)]),
    dict(at="filha de um chefão do crime.", bg=escritorio(), actors=[A("lu_c", "piscadinha", 540, 2050, 2.6, no_gesture=True)], fg=stamp("FILHA DO CHEFÃO", RS, 540, 480, 90, -8), fg_delay=0.2,
         cam="punch", sfx=[("badumtss", 0.2, 0.35)]),
    dict(at="E quem colocou o prêmio?", musica="10_sombrio", bg=rua_chuva_neon(), actors=[A("sakamoto_c", "desconfiado", 540, s=1.7, pose="think"), ev(qm(860, 760, 260), 0.3)], fg="", cam="dolly", fx="rain",
         auto_sfx=False, sfx=[("heartbeat", 0.0, 0.45), ("duvida", 0.3, 0.35)]),
    dict(at="Uma velha amiga dele,", bg=rua_chuva_neon(), actors=[A("rion_c", "convencido", 540, 1560, 1.6, anim="corre", vel=(0, 0))], fg=label("VELHA AMIGA", 330, 120, VM), fg_delay=0.2, cam="up", tint="red",
         fx="rain", sfx=[("sting", 0.2, 0.45)]),
    dict(at="sumida havia oito anos.", bg=timeline_card([("-8 ANOS", "SUMIU"), ("HOJE", "O PRÊMIO")], 1, cor=VM), actors=[A("rion_c", "piscadinha", 830, 1600, 1.0, flip=True, pose="point")], fg="",
         cam="in", trans="glitch", sfx=[("glitch", 0.0, 0.4), ("tick", 0.6, 0.35)]),
    dict(at="Essa é só a primeira peça.", bg=rua_chuva_neon(), actors=[A("rion_c", "gargalhada", 540, 2050, 2.6, no_gesture=True)], fg=stamp("CONTINUA...", RX, 540, 480, 110, -8), fg_delay=0.4, cam="punch",
         shake=True, sfx=[("trovao", 0.0, 0.45)]),
    dict(at="Você prefere o Sakamoto gordinho", bg=versus_card("GORDINHO", "LENDÁRIO", c1=LJ, c2=VM, sub1="AVENTAL", sub2="TERNO"),
         actors=[A("sakamoto_c", "happy", 270, 1700, 0.9, pose="wave", t_in=0.3), A("sakamoto_lenda_c", "convencido", 810, 1700, 0.9, flip=True, pose="cross", t_in=0.65)], fg="", cam="dolly",
         sfx=[("whoosh", 0.0, 0.4), ("pop", 0.7, 0.35), ("pop", 1.45, 0.35)]),
    dict(at="ou o lendário?", bg=supermercado(), actors=[A("sakamoto_c", "happy", 300, s=1.35, pose="victory"), A("sakamoto_lenda_c", "convencido", 780, s=1.35, flip=True, pose="cross")],
         fg=label("E VOCÊ?", 330, 160, AM), fg_delay=0.1, cam="pan_l", sfx=[("ding", 0.1, 0.4)]),
    dict(at="Porque, no fim das contas,", bg=supermercado(), actors=[A("sakamoto_c", "convencido", 540, 2050, 2.6, no_gesture=True)], fg="", cam="punch", sfx=[("moeda", 0.0, 0.45)]),
]
