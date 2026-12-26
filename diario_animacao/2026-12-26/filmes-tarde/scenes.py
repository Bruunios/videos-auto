from scene_base import *
from bg5 import stamp
from bg28 import contador_card, versus_card, timeline_card, antes_depois_card, mito_verdade_card, lista_card, festa, castelo, escritorio, rua_chuva_neon
from bg35 import cidade_bichos, muro_clima, mercado_escondido
from bichos import lince, cobra, quepe, gravata_b, forma, P_, E_, G_
from bg33 import R_
import math

LOOK = "quente"
AM, VM, VD, AZ, RS, LJ, RX, BR = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8", "#f29a3a", "#c08aff", "#f8f4ec"

# fichas (versão NOSSA, cores e marcas próprias):
# Judy = coelha creme + QUEPE AZUL com estrela (marca); Nick = raposa + GRAVATA-BORBOLETA ROXA (marca);
# Pawbert = lince bege + CACHECOL AZUL-PISCINA (marca; olhos vermelhos quando mostra quem é); família Lynxley = linces mais escuros, cachecol dourado;
# Gary = cobra verde de barriga amarela, segurando o DIÁRIO; Agnes = cobra lilás (bisavó). Caneta da dupla = caneta roxa nossa.
FE = 1490


def JUDY(cx, feet=FE, s=1.0, expr="normal", t_in=0.0, flip=False, vx=0, hop=False):
    def f(t):
        dy = -abs(60 * math.sin(2 * math.pi * 1.6 * t)) if hop else 0
        return G_(rabbit(vx * t, dy, 1, expr=expr, t=t) + quepe(vx * t, -100 + dy, .65), 0, 0, s * k, 0, flip)
    k = 1.4 if feet >= 1900 else 2.2
    return B(f, cx, feet - 110 * s * k, w=int(700 * s * k), h=int(640 * s * k), t_in=t_in)


def NICK(cx, feet=FE, s=1.0, expr="normal", t_in=0.0, flip=False, run=0, vx=0):
    k = 1.3 if feet >= 1900 else 2.0
    return B(lambda t: G_(fox(vx * t, 0, 1, expr=expr, t=t, run=run) + gravata_b(86 + vx * t, -6, 1.0), 0, 0, s * k, 0, flip),
             cx, feet - 110 * s * k, w=int(900 * s * k), h=int(640 * s * k), t_in=t_in)


def PAW(cx, feet=FE, s=1.0, expr="normal", mau=False, t_in=0.0, flip=False, run=0, vx=0, cc="#3ab0c8", cor="#d9b27a"):
    k = 1.3 if feet >= 1900 else 2.0
    return B(lambda t: G_(lince(vx * t, 0, 1, cor=cor, expr=expr, t=t, run=run, mau=mau, cachecol=cc), 0, 0, s * k, 0, flip),
             cx, feet - 110 * s * k, w=int(900 * s * k), h=int(720 * s * k), t_in=t_in)


def GARY(cx, cy, s=1.0, expr="normal", t_in=0.0, flip=False, livro=False, cor="#6ac84a", vx=0):
    lv = forma("M-60,-50 H60 V50 H-60 Z", "#8a5a36", '<path d="M-60,-50 H-44 V50 H-60 Z" fill="#5a3a22"/><path d="M-20,-10 q20,-30 40,0 q-20,30 -40,0" stroke="#f2c94c" stroke-width="6" fill="none"/>', 6)
    return B(lambda t: G_(cobra(vx * t, 0, 1, cor=cor, expr=expr, t=t) + (G_(lv, 160 + vx * t, -30, .9, -12) if livro else ""), 0, 0, s * 1.9, 0, flip),
             cx, cy, w=int(800 * s * 1.9), h=int(520 * s * 1.9), t_in=t_in)


def ev(svg, t_in):
    return P(svg, 0, 0, 1080, 1920, "float", enter="pop", t_in=t_in)


def pr(svg, cx, cy, w, h, t_in=0.3, anim="float"):
    return propP(svg, cx, cy, w, h, anim, enter="pop", t_in=t_in)


def caneta(quebrada=False):
    if not quebrada:
        return forma("M-120,-18 H100 L130,0 L100,18 H-120 Z", "#8a4ac8", '<path d="M-120,-18 H100 V-6 H-120 Z" fill="#a87ae0"/>', 6) + E_(-60, 0, 14, 14, "#e5383b", 5)
    return G_(forma("M-120,-18 H-10 L0,0 L-10,18 H-120 Z", "#8a4ac8", "", 6), -20, 0, 1, -18) + G_(forma("M10,-18 L0,0 L10,18 H100 L130,0 L100,-18 Z", "#8a4ac8", "", 6), 30, 10, 1, 22)


def antidoto():
    return forma("M-90,-22 H70 V22 H-90 Z", "#e8f6ff", '<path d="M-90,-22 H20 V22 H-90 Z" fill="#5ad07a"/>', 6) + R_(70, -10, 50, 20, "#9aa4b8", 4, 5) + P_("M-60,-6 h40", w=4, c="#fff")


GRADE = "".join(R_(x, 0, 30, 1920, "#5a6070", 6, 6) for x in range(40, 1080, 150)) + R_(-20, 500, 1120, 40, "#5a6070", 0, 6)

SCENES = [
    # GANCHO — o lince "bonzinho" com o antídoto na pata, a coelha caída, nome do filme escrito
    dict(at="O lince bonzinho", musica="01_suspense_pulsante", bg=cidade_bichos("night"), actors=[PAW(700, 1500, 1.25, mau=True), JUDY(260, 1520, 0.85, expr="fechado"), pr(antidoto(), 560, 1320, 280, 90, 0.0)],
         fg=label("ZOOTOPIA 2", 220, 120, AM) + label("O VILÃO ERA ELE", 330, 76, BR) + stamp("SPOILER", VM, 820, 1780, 80, -10),
         fg_delay=0, fg_enter=False, cam="in", flash=True, shake=True, tint="red", trans="cut", sfx=[("boom", 0.0, 0.55), ("trovao", 0.4, 0.35)]),
    dict(at="era o vilão", bg=cidade_bichos("night"), actors=[PAW(540, 2000, 2.4, mau=True)], fg=stamp("VILÃO", VM, 540, 480, 160, -8), fg_delay=0.1, cam="punch", shake=True, sfx=[("impact", 0.0, 0.5)]),
    dict(at="o tempo todo.", bg=antes_depois_card("BONZINHO", "VILÃO", c1=AZ, c2=VM), actors=[PAW(820, 1620, 0.7, mau=False)], fg="", cam="zoom_out_fast", trans="glitch", sfx=[("glitch", 0.0, 0.4)]),
    dict(at="E quase matou", bg=muro_clima(True), actors=[JUDY(540, 1520, 1.3, expr="fechado")], fg=stamp("VENENO", RX, 540, 480, 140, -8), fg_delay=0.3, cam="dolly", tint="red",
         auto_sfx=False, sfx=[("heartbeat", 0.0, 0.5)]),
    dict(at="a coelha que confiou nele.", bg=cidade_bichos(), actors=[JUDY(300, 1500, 0.9, expr="feliz"), PAW(760, 1500, 0.8, expr="feliz", flip=True)], fg=label("versão animada do Filme em Minutos", 1840, 36, BR),
         fg_delay=0.0, cam="pan_r", fx="hearts", sfx=[("harpa", 0.0, 0.35)]),
    dict(at="Em Zootopia 2,", musica="03_aventura_epica", bg=cidade_bichos(), actors=[JUDY(320, 1500, 0.9, expr="feliz", hop=True), NICK(760, 1500, 0.8, flip=True)], fg=label("ZOOTOPIA 2", 330, 150, AM), fg_delay=0.0,
         cam="zoom_out_fast", fx="confetti", sfx=[("fanfarra", 0.0, 0.4)]),
    dict(at="Judy e Nick", bg=cidade_bichos(), actors=[JUDY(300, 1500, 0.9), NICK(770, 1500, 0.8, flip=True, t_in=0.6)], fg=label("JUDY", 1050, 150, AZ) + label("NICK", 1180, 150, LJ), fg_delay=0.0, cam="dolly",
         sfx=[("pop", 0.0, 0.4), ("pop", 0.6, 0.4)]),
    dict(at="acabaram de virar parceiros", bg=escritorio(), actors=[JUDY(320, 1500, 0.9, expr="feliz"), NICK(770, 1500, 0.8, expr="feliz", flip=True)], fg=stamp("PARCEIROS", VD, 540, 480, 120, -8), fg_delay=0.6,
         cam="pan_l", sfx=[("carimbo", 0.6, 0.45)]),
    dict(at="na polícia,", bg=escritorio(), actors=[JUDY(540, 2000, 2.2, expr="feliz")], fg=stamp("POLÍCIA", AZ, 540, 480, 140, -8), fg_delay=0.1, cam="punch", sfx=[("apito", 0.1, 0.4)]),
    dict(at="e já brigam por tudo.", bg=escritorio(), actors=[JUDY(300, 1500, 0.9, expr="surpreso"), NICK(780, 1500, 0.8, flip=True)], fg=say(300, 700, "FOCO!", 260, 130, 60) + say(780, 760, "RELAXA!", 300, 130, 56),
         fg_delay=0.2, cam="orbit", shake=True, sfx=[("buzina", 0.2, 0.3), ("impact", 0.6, 0.35)]),
    dict(at="Até que Judy acha", bg=floresta("night"), actors=[JUDY(540, 1500, 1.1, expr="surpreso")], fg=label("JUDY", 330, 180, AZ), fg_delay=0.0, cam="dolly", fx="fireflies", sfx=[("passos", 0.0, 0.35)]),
    dict(at="pele de cobra", bg=floresta("night"), actors=[JUDY(540, 2000, 2.2, expr="surpreso"), pr(P_("M-200,20 C-100,-60 0,80 100,0 C160,-40 200,10 220,0", w=40, c="#c8d8a8"), 540, 1500, 480, 200, 0.2)],
         fg=stamp("PELE DE COBRA?!", VD, 540, 480, 100, -8), fg_delay=0.3, cam="punch", sfx=[("susto", 0.2, 0.45)]),
    dict(at="na cidade, onde não se vê cobra há décadas.", bg=cidade_bichos(), actors=[NICK(540, 1500, 1.0, expr="surpreso"), ev(qm(820, 760, 260), 0.4)], fg=label("CADÊ AS COBRAS?", 330, 96, VD), fg_delay=0.4,
         cam="zoom_out_fast", sfx=[("duvida", 0.4, 0.4)]),
    dict(at="Na festa dos cem anos", bg=festa(), actors=[PAW(300, 1500, 0.75, expr="feliz", cc="#f2c94c", cor="#a8845a"), PAW(780, 1500, 0.75, expr="feliz", flip=True, cc="#f2c94c", cor="#b8946a")],
         fg=stamp("100 ANOS", AM, 540, 480, 130, -8), fg_delay=0.2, cam="pan_r", fx="confetti", sfx=[("aplauso", 0.0, 0.4)]),
    dict(at="de Zootopia, aparece Gary,", bg=festa(), actors=[GARY(540, 1300, 1.0, expr="normal", vx=60)], fg=label("GARY", 330, 200, VD), fg_delay=0.5, cam="punch", flash=True,
         sfx=[("susto", 0.0, 0.45), ("sting", 0.5, 0.4)]),
    dict(at="uma víbora,", bg=festa(), actors=[GARY(540, 1100, 1.6, expr="surpreso")], fg=stamp("VÍBORA", VD, 540, 480, 150, -8), fg_delay=0.1, cam="punch", shake=True, sfx=[("impact", 0.1, 0.45)]),
    dict(at="e rouba um diário antigo", bg=castelo(True), actors=[GARY(480, 1250, 1.1, livro=True, vx=50)], fg=label("O DIÁRIO", 330, 150, AM), fg_delay=0.2, cam="pan_l", fx="speed",
         sfx=[("whoosh", 0.0, 0.45), ("paper", 0.3, 0.4)]),
    dict(at="da família Lynxley, os linces mais poderosos.", bg=castelo(True), actors=[PAW(270, 1500, 0.7, expr="surpreso", cc="#f2c94c", cor="#a8845a"), PAW(540, 1500, 0.8, expr="surpreso", cc="#f2c94c", cor="#b8946a"), PAW(820, 1500, 0.65, expr="surpreso", flip=True)],
         fg=label("FAMÍLIA LYNXLEY", 330, 96, AM), fg_delay=0.1, cam="dolly", sfx=[("rufo", 0.0, 0.35), ("prato", 1.0, 0.35)]),
    dict(at="E a culpa cai em quem?", musica="06_tensao", bg=festa(), actors=[PAW(540, 2000, 2.2, expr="normal", cc="#f2c94c", cor="#a8845a"), ev(qm(860, 700, 240), 0.3)], fg="", cam="punch", tint="red",
         sfx=[("duvida", 0.3, 0.4)]),
    dict(at="Nos dois policiais.", bg=festa(), actors=[JUDY(320, 1500, 0.9, expr="surpreso"), NICK(770, 1500, 0.8, expr="surpreso", flip=True)], fg=stamp("CULPADOS?!", VM, 540, 520, 120, -8), fg_delay=0.2,
         cam="zoom_out_fast", shake=True, flash=True, sfx=[("carimbo", 0.2, 0.5)]),
    dict(at="Agora Judy e Nick são procurados.", bg=rua_chuva_neon(), actors=[ev(R_(240, 520, 600, 760, "#f4ecd8", 14, 8), 0.0), JUDY(400, 1180, 0.6), NICK(680, 1180, 0.55, flip=True)],
         fg=label("PROCURADOS", 600, 90, VM) + stamp("PROCURADOS", VM, 540, 1450, 110, -8), fg_delay=0.5, cam="punch", fx="rain", sfx=[("apito", 0.0, 0.4), ("carimbo", 0.5, 0.45)]),
    dict(at="Eles fogem,", bg=rua_chuva_neon(), actors=[NICK(420, 1500, 0.9, run=1, vx=110), JUDY(160, 1500, 0.8, hop=True, vx=110)], fg=stamp("FUGA!", LJ, 540, 480, 150, -8), fg_delay=0.1, cam="pan_r", fx="speed",
         sfx=[("whoosh", 0.0, 0.45), ("passos", 0.1, 0.4)]),
    dict(at="acham um mercado escondido", bg=mercado_escondido(), actors=[JUDY(320, 1520, 0.85, expr="surpreso"), NICK(760, 1520, 0.8, flip=True)], fg=label("MERCADO SECRETO", 330, 96, VD), fg_delay=0.2,
         cam="dolly", fx="fireflies", sfx=[("sininhos", 0.2, 0.35)]),
    dict(at="de répteis,", bg=mercado_escondido(), actors=[GARY(300, 1350, 0.8, cor="#8ad86a"), B(lambda t: turtle(0, 0, 1.3, t=t), 780, 1350, 420, 300)], fg=stamp("RÉPTEIS", VD, 540, 480, 140, -8), fg_delay=0.1,
         cam="pan_l", sfx=[("pop", 0.1, 0.4)]),
    dict(at="e brigam tanto", bg=mercado_escondido(), actors=[JUDY(320, 1520, 0.9, expr="surpreso"), NICK(770, 1520, 0.85, flip=True, expr="fechado")], fg=say(320, 700, "CHEGA!", 280, 130, 60) + say(780, 760, "TÁ BOM!", 300, 130, 56),
         fg_delay=0.1, cam="orbit", shake=True, sfx=[("impact", 0.3, 0.4)]),
    dict(at="que a caneta gravador", bg=mercado_escondido(), actors=[pr(caneta(), 540, 1000, 560, 120, 0.0)], fg=label("A CANETA DA DUPLA", 330, 80, RX), fg_delay=0.1, cam="punch", sfx=[("click", 0.1, 0.4)]),
    dict(at="da dupla quebra.", bg=mercado_escondido(), actors=[pr(caneta(True), 540, 1000, 600, 200, 0.0), NICK(780, 1520, 0.8, flip=True, expr="fechado")], fg=stamp("CRACK", VM, 540, 520, 150, -8), fg_delay=0.2,
         cam="zoom_out_fast", flash=True, sfx=[("queda", 0.2, 0.45)]),
    dict(at="Mas o pior ainda vem.", bg=muro_clima(True), actors=[JUDY(540, 2000, 2.2, expr="surpreso")], fg=stamp("O PIOR", VM, 540, 480, 150, -8), fg_delay=0.3, cam="punch", trans="whip_v", tint="red",
         shake=True, auto_sfx=False, sfx=[("heartbeat", 0.0, 0.45), ("impact", 0.3, 0.45)]),
    dict(at="O diário revela que quem inventou", musica="07_investigacao", bg=castelo(True), actors=[GARY(540, 1250, 1.2, livro=True)], fg=label("O SEGREDO", 330, 150, AM), fg_delay=0.2, cam="dolly", fx="sparkle",
         sfx=[("paper", 0.0, 0.4), ("magia", 0.5, 0.4)]),
    dict(at="os muros de clima da cidade", bg=muro_clima(), actors=[NICK(300, 1520, 0.7, expr="surpreso")], fg=label("MUROS DE CLIMA", 1050, 100, AZ), fg_delay=0.1, cam="up", fx="snow", sfx=[("vento", 0.0, 0.4)]),
    dict(at="foi Agnes, a bisavó da cobra.", bg=timeline_card([("ANTES", "AGNES INVENTA"), ("HOJE", "GARY DESCOBRE")], 0, cor=RX), actors=[GARY(780, 1500, 0.55, cor="#9a8ad8", t_in=0.15), ev(stamp("A INVENTORA", RX, 540, 1450, 100, -8), 0.5)], fg=label("AGNES", 1700, 120, RX),
         fg_delay=0.3, cam="in", shake=True, sfx=[("harpa", 0.0, 0.4), ("carimbo", 1.0, 0.45)]),
    dict(at="Os linces roubaram a invenção", bg=castelo(True), actors=[PAW(540, 1500, 1.1, expr="normal", mau=True, cc="#f2c94c", cor="#a8845a")], fg=stamp("ROUBO", VM, 540, 480, 150, -8), fg_delay=0.5,
         cam="punch", tint="red", sfx=[("sting", 0.0, 0.4), ("carimbo", 0.5, 0.45)]),
    dict(at="e expulsaram os répteis.", bg=muro_clima(), actors=[GARY(540, 1300, 1.0, expr="fechado", vx=-140)], fg=stamp("EXPULSOS", VM, 540, 480, 130, -8), fg_delay=0.3, cam="pan_l",
         sfx=[("fracasso", 0.3, 0.4)]),
    dict(at="Aí Pawbert,", bg=floresta("night"), actors=[PAW(540, 1500, 1.1, expr="feliz")], fg=label("PAWBERT", 330, 170, AZ), fg_delay=0.0, cam="dolly", fx="fireflies", sfx=[("pop", 0.0, 0.4)]),
    dict(at="o lince caçula e gentil,", bg=floresta("night"), actors=[PAW(540, 2000, 2.2, expr="feliz")], fg=stamp("GENTIL", RS, 540, 480, 150, -8), fg_delay=0.3, cam="punch", fx="hearts", sfx=[("sparkle", 0.3, 0.4)]),
    dict(at="salva Judy,", bg=floresta("night"), actors=[JUDY(320, 1500, 0.9, expr="feliz"), PAW(760, 1500, 0.85, expr="feliz", flip=True)], fg=stamp("SALVA!", VD, 540, 480, 140, -8), fg_delay=0.1, cam="zoom_out_fast",
         sfx=[("fanfarra", 0.1, 0.35)]),
    dict(at="e trai.", musica="01_suspense_pulsante", bg=floresta("night"), actors=[PAW(540, 2000, 2.4, mau=True)], fg=stamp("TRAIDOR", VM, 540, 480, 140, -8), fg_delay=0.0, cam="punch", flash=True, shake=True, tint="red",
         sfx=[("boom", 0.0, 0.5)]),
    dict(at="Ele aplica veneno de cobra nela", bg=muro_clima(True), actors=[PAW(700, 1500, 1.0, mau=True, flip=True), JUDY(280, 1520, 0.85, expr="fechado")], fg=stamp("VENENO", RX, 300, 700, 120, -8), fg_delay=0.6,
         cam="dolly", tint="red", auto_sfx=False, sfx=[("heartbeat", 0.0, 0.45), ("sting", 0.6, 0.4)]),
    dict(at="e rouba o antídoto.", bg=muro_clima(True), actors=[PAW(400, 1500, 1.0, mau=True, run=1, vx=80), pr(antidoto(), 640, 900, 280, 90, 0.2)], fg=stamp("ANTÍDOTO", VD, 540, 480, 120, -8), fg_delay=0.2,
         cam="pan_r", fx="speed", sfx=[("whoosh", 0.0, 0.45)]),
    dict(at="Nick foge da prisão,", bg=escritorio(), actors=[NICK(360, 1500, 1.0, run=1, vx=110), ev(GRADE, 0.0)], fg=label("NICK", 330, 190, LJ), fg_delay=0.0, cam="pan_r", fx="speed",
         sfx=[("queda", 0.0, 0.4), ("passos", 0.3, 0.4)]),
    dict(at="briga no alto do muro", bg=muro_clima(True), actors=[NICK(320, 1500, 0.85, run=1), PAW(760, 1500, 0.85, mau=True, flip=True, run=1)], fg=stamp("VS", AM, 540, 520, 160, -8), fg_delay=0.2, cam="orbit",
         shake=True, fx="snow", sfx=[("impact", 0.2, 0.45), ("impact", 0.8, 0.45)]),
    dict(at="e joga o antídoto", bg=muro_clima(True), actors=[NICK(300, 1500, 0.85), P(f'<g transform="translate(140,45)">{antidoto()}</g>', 300, 900, 280, 90, "fall", enter="pop", t_in=0.0, dist=-600)],
         fg=say(540, 600, "PEGA!", 260, 130, 64), fg_delay=0.2, cam="up", sfx=[("whoosh", 0.0, 0.45)]),
    dict(at="pra cobra,", bg=muro_clima(True), actors=[GARY(540, 1300, 1.1, expr="surpreso"), pr(antidoto(), 760, 900, 280, 90, 0.0)], fg=label("GARY", 330, 200, VD), fg_delay=0.0, cam="punch", sfx=[("click", 0.2, 0.4)]),
    dict(at="que salva Judy.", bg=cidade_bichos(), actors=[JUDY(320, 1500, 0.9, expr="feliz", hop=True), NICK(760, 1500, 0.8, flip=True, expr="feliz"), GARY(540, 1100, 0.6)],
         fg=stamp("SALVA!", VD, 540, 480, 150, -8), fg_delay=0.2, cam="zoom_out_fast", fx="confetti", sfx=[("fanfarra", 0.2, 0.45)]),
    dict(at="Você confiaria no Pawbert", bg=versus_card("PAWBERT", "GARY", c1=AZ, c2=VD), fg="", cam="dolly", sfx=[("whoosh", 0.0, 0.4), ("pop", 0.6, 0.35)]),
    dict(at="ou no Gary?", bg=cidade_bichos(), actors=[PAW(300, 1500, 0.75, expr="feliz"), GARY(780, 1300, 0.75)], fg=label("E VOCÊ?", 330, 160, AM), fg_delay=0.1, cam="pan_l", sfx=[("ding", 0.1, 0.4)]),
    dict(at="Porque ninguém percebeu que", bg=cidade_bichos("night"), actors=[PAW(540, 2000, 2.4, expr="feliz")], fg="", cam="punch", sfx=[("sting", 0.0, 0.45)]),
]
