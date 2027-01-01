import math
from scene_base import *
from bg5 import stamp
from bg10 import say, broken_heart
from bg28 import contador_card, versus_card, lista_card, festa
from bg33 import sala_estar, espaco
from bichos import dog
from bg47 import (ilha_tropical, lab_nave, abrigo_animais, mar_fundo, bichinho_azul, nave_caindo, cientista_alien, agente_olho, onda)

LOOK = "pastel"
AM, VM, VD, AZ, RS, LJ, RX, BR, AG = "#ffd23a", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ab0", "#ff8a1e", "#b07aff", "#f8f4ec", "#2ad0b0"

# fichas (versão NOSSA, iguais do início ao fim):
# menina = menina_ilha_c (marias-chiquinhas castanhas, FLOR AMARELA = marca, vestido verde-água)
# irmã = irma_ilha_c (cacheado preto, regata coral, FAIXA TURQUESA = marca) | assistente social = assistente_c (terno cinza, gravata vinho)
# bichinho = bola de pelo AZUL-CÉU, barriga creme, 1 antena com bolinha amarela, orelhas redondas pequenas (nosso)
# cientista = grandalhão LARANJA de jaleco verde e óculos de solda | agente = magrelo LILÁS de UM OLHO SÓ (disfarce: peruca loira, camisa rosa)
SELO = stamp("QUAL É O FILME?", VM, 540, 1820, 62, -4)
BI = lambda cx, feet, s=1.0, expr="feliz", corre=False, flip=False, vx=0, mol=False: B(lambda t: bichinho_azul(vx * t - vx * .5, 250 * s, s, t=t, expr=expr, corre=corre, flip=flip, molhado=mol), cx, feet - int(250 * s), w=int(520 * s) + int(abs(vx) * 2), h=int(560 * s))
CI = lambda cx, feet, s=1.0, expr="feliz", flip=False: B(lambda t: cientista_alien(0, 380 * s, s, t=t, expr=expr, flip=flip), cx, feet - int(380 * s), w=int(560 * s), h=int(800 * s))
AG1 = lambda cx, feet, s=1.0, expr="feliz", flip=False, per=False: B(lambda t: agente_olho(0, 380 * s, s, t=t, expr=expr, flip=flip, peruca=per), cx, feet - int(380 * s), w=int(400 * s), h=int(800 * s))
NAVE = lambda cx, cy, s=1.0, vx=300, vy=260: B(lambda t: nave_caindo(vx * t - vx * .6, vy * t - vy * .6, s, t=t), cx, cy, w=int(700 * s) + int(abs(vx) * 2), h=int(400 * s) + int(abs(vy) * 2))
ONDA = lambda cx, cy, s=1.0: B(lambda t: onda(0, 0, s, t=t), cx, cy, w=int(900 * s), h=int(400 * s))
CASINHA = B(lambda t: f'<g transform="rotate({6 * math.sin(t * 8):.1f})"><rect x="-140" y="-90" width="280" height="180" rx="14" fill="#c8844a" stroke="#221c22" stroke-width="8"/><path d="M-170,-80 L0,-190 L170,-80 Z" fill="#8a5a2a" stroke="#221c22" stroke-width="8"/><text x="0" y="40" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="60" fill="#f8f4ec">AU?</text></g>', 760, 1300, w=420, h=420)

SCENES = [
    # GANCHO — a menina abraça o "cachorro" (o bichinho azul do espaço)
    dict(at="Nessa ilha,", musica="09_comedia", bg=ilha_tropical(), actors=[A("menina_ilha_c", "apaixonado", 360, 1560, 1.45, pose="arms_wide"), BI(740, 1560, 1.25, "feliz", vx=0)],
         fg=label("CACHORRO?", 300, 150, AM) + SELO, fg_delay=0, fg_enter=False, cam="punch", flash=True, fx="hearts", trans="cut", sfx=[("boom", 0.0, 0.4), ("latido", 0.3, 0.3)]),
    dict(at="uma menina adota um alienígena", bg=ilha_tropical(), actors=[A("menina_ilha_c", "rindo", 540, 2050, 2.4, no_gesture=True)], fg=label("versão animada do Filme em Minutos", 1840, 34, BR) + label("ALIENÍGENA", 300, 120, VD), fg_delay=0.1, cam="in",
         sfx=[("sparkle", 0.0, 0.3)]),
    dict(at="achando que é cachorro.", bg=ilha_tropical(), actors=[BI(540, 1560, 1.5, "feliz", corre=True)], fg=stamp("AU AU?", LJ, 540, 480, 140, -6), fg_delay=0.2, cam="up", sfx=[("latido", 0.0, 0.35), ("risadinha", 0.5, 0.3)]),
    dict(at="Ela só não sabe", bg=ilha_tropical("dusk"), actors=[A("menina_ilha_c", "encantado", 330, 1560, 1.3), BI(760, 1560, 1.0, "bravo")], fg=label("ELA NÃO SABE", 300, 110, BR), fg_delay=0.1, cam="pan_r", sfx=[("duvida", 0.2, 0.3)]),
    dict(at="que ele foi criado pra destruir.", bg=ilha_tropical("dusk"), actors=[BI(540, 1600, 1.9, "bravo")], fg=stamp("DESTRUIR", VM, 540, 420, 130, 8), fg_delay=0.3, cam="punch", shake=True, tint="night", sfx=[("rugido", 0.0, 0.35), ("carimbo", 0.4, 0.3)]),
    # o laboratório
    dict(at="Num laboratório no espaço,", bg=espaco(), actors=[NAVE(540, 900, 1.2, 80, 0)], fg=label("NO ESPAÇO", 300, 140, AZ), fg_delay=0.1, cam="zoom_out_fast", trans="whip_v", fx="stars", sfx=[("whoosh", 0.0, 0.35)]),
    dict(at="um cientista maluco", bg=lab_nave(), actors=[CI(540, 1560, 1.3, "feliz")], fg=label("O CIENTISTA", 300, 120, LJ) + label("MALUCO", 450, 130, BR), fg_delay=0.1, cam="in", sfx=[("risadinha", 0.0, 0.35), ("magia", 0.4, 0.3)]),
    dict(at="cria um bichinho azul,", bg=lab_nave(), actors=[CI(230, 1560, .9, "feliz"), BI(700, 1560, 1.2, "feliz")], fg=stamp("AZUL", AZ, 540, 480, 140, -6), fg_delay=0.2, cam="dolly", fx="sparkle", flash=True, sfx=[("sparkle", 0.0, 0.35), ("pop", 0.5, 0.3)]),
    dict(at="quase indestrutível,", bg=lab_nave(), actors=[BI(540, 1560, 1.5, "bravo"), propP(stamp("INDESTRUTÍVEL", VM, 0, 0, 80, -4), 540, 500, 900, 260, "float", t_in=0.2)], fg="", cam="punch", shake=True, sfx=[("impact", 0.0, 0.4)]),
    dict(at="forte, rápido e muito bagunceiro.", bg=lista_card("ELE É", ["FORTE", "RÁPIDO", "BAGUNCEIRO"], ativo=2, cor=AZ), actors=[BI(840, 1760, .5, "feliz", corre=True)], fg="", cam="pan_l",
         sfx=[("tick", 0.0, 0.3), ("tick", 0.5, 0.3), ("ding", 1.0, 0.3)]),
    dict(at="Ele é condenado ao exílio,", bg=lab_nave(), actors=[AG1(300, 1560, 1.1, "bravo"), BI(760, 1560, 1.1, "bravo")], fg=stamp("EXÍLIO", VM, 540, 480, 140, 6), fg_delay=0.3, cam="orbit", sfx=[("carimbo", 0.3, 0.4)]),
    dict(at="mas rouba uma nave e foge.", bg=espaco(), actors=[NAVE(540, 900, 1.3, 500, 100)], fg=stamp("FUGIU!", AM, 540, 480, 140, -6), fg_delay=0.3, cam="pan_r", fx="speed", sfx=[("motor", 0.0, 0.4), ("whoosh", 0.5, 0.35)]),
    dict(at="A nave cai numa ilha tropical,", bg=ilha_tropical(), actors=[NAVE(540, 700, 1.0, 300, 400)], fg=label("CAIU!", 300, 170, VM), fg_delay=0.1, cam="up", shake=True, sfx=[("queda", 0.0, 0.4), ("boom", 0.6, 0.45)]),
    dict(at="no meio do mar.", bg=ilha_tropical(), actors=[ONDA(540, 1300, 1.2), BI(540, 1250, .8, "susto")], fg=stamp("MAR", AZ, 540, 480, 150, 6), fg_delay=0.2, cam="zoom_out_fast", sfx=[("splash", 0.0, 0.4), ("mar", 0.3, 0.3)]),
    # a menina
    dict(at="Lá vive uma menina esquisita,", bg=ilha_tropical(), actors=[A("menina_ilha_c", "convencido", 540, 1560, 1.5, pose="hips")], fg=label("A MENINA", 300, 150, AM), fg_delay=0.1, cam="in", sfx=[("passarinho", 0.0, 0.3)]),
    dict(at="que perdeu os pais", bg=sala_estar(True), actors=[A("menina_ilha_c", "suplicante", 540, 2050, 2.4, no_gesture=True)], fg=broken_heart(880, 700, 1.0), fg_delay=0.3, cam="in", auto_sfx=False, tint="night",
         sfx=[("harpa", 0.0, 0.25)]),
    dict(at="e mora só com a irmã mais velha.", bg=sala_estar(), actors=[A("irma_ilha_c", "aliviado", 700, 1500, 1.5, pose="arms_wide"), A("menina_ilha_c", "aliviado", 330, 1500, 1.1)], fg=label("A IRMÃ", 300, 150, LJ), fg_delay=0.1,
         cam="dolly", fx="hearts", sfx=[("pop", 0.0, 0.3)]),
    dict(at="A irmã trabalha o dia inteiro,", bg=ilha_tropical(), actors=[A("irma_ilha_c", "tonto", 540, 1500, 1.5, anim="corre", vel=(220, 0))], fg=stamp("TRABALHA", LJ, 540, 480, 120, -6), fg_delay=0.2, cam="pan_r",
         sfx=[("despertador", 0.0, 0.35), ("passos", 0.4, 0.3)]),
    dict(at="e uma assistente social", bg=sala_estar(), actors=[A("assistente_c", "desconfiado", 540, 1500, 1.55, pose="cross")], fg=label("ASSISTENTE", 300, 120, BR) + label("SOCIAL", 440, 130, BR), fg_delay=0.1, cam="punch",
         sfx=[("sting", 0.0, 0.35)]),
    dict(at="ameaça levar a menina embora.", bg=sala_estar(), actors=[A("assistente_c", "furioso", 300, 1500, 1.45, pose="point"), A("menina_ilha_c", "apavorado", 700, 1500, 1.05, flip=True, pose="scared"), A("irma_ilha_c", "suplicante", 900, 1500, 1.3, flip=True, pose="pray")],
         fg=stamp("LEVAR EMBORA", VM, 540, 480, 90, 6), fg_delay=0.4, cam="orbit", sfx=[("carimbo", 0.4, 0.35), ("susto", 0.8, 0.3)]),
    # o abrigo
    dict(at="No abrigo de animais,", bg=abrigo_animais(), actors=[A("menina_ilha_c", "encantado", 540, 1560, 1.35), B(lambda t: dog(0, 0, 1.0, t=t, expr="feliz"), 200, 1400, w=500, h=420)], fg=label("ABRIGO", 300, 160, AM), fg_delay=0.1,
         cam="zoom_out_fast", sfx=[("latido", 0.0, 0.3), ("miado", 0.6, 0.3)]),
    dict(at="a menina escolhe o bicho mais estranho", bg=abrigo_animais(), actors=[A("menina_ilha_c", "apaixonado", 300, 1560, 1.25, pose="point"), BI(760, 1560, 1.0, "feliz")], fg=stamp("ESSE!", AM, 540, 480, 150, -6), fg_delay=0.5,
         cam="pan_l", sfx=[("ding", 0.4, 0.35)]),
    dict(at="de todos.", bg=abrigo_animais(), actors=[BI(540, 1600, 1.8, "feliz")], fg=label("ESTRANHO", 300, 150, RX), fg_delay=0.1, cam="punch", sfx=[("boing", 0.0, 0.35)]),
    dict(at="Ele finge ser cachorro,", bg=sala_estar(), actors=[BI(400, 1560, 1.0, "feliz", corre=True, vx=120), CASINHA], fg=stamp("AU?", LJ, 540, 480, 150, 6), fg_delay=0.3, cam="in", sfx=[("latido", 0.2, 0.35)]),
    dict(at="mas destrói a casa,", bg=sala_estar(), actors=[BI(540, 1560, 1.3, "bravo", corre=True, vx=300), A("irma_ilha_c", "gritando", 860, 1500, 1.3, flip=True, anim="panico")], fg=stamp("A CASA", VM, 540, 480, 130, -6), fg_delay=0.2, cam="punch", shake=True,
         sfx=[("queda", 0.1, 0.4), ("impact", 0.5, 0.35)]),
    dict(at="a festa", bg=festa(), actors=[BI(540, 1560, 1.2, "feliz", corre=True, vx=-260), A("rock_star", "apavorado", 200, 1500, 1.1, anim="panico")], fg=stamp("A FESTA", RX, 540, 480, 130, 6), fg_delay=0.1, cam="pan_r", fx="confetti",
         sfx=[("prato", 0.0, 0.4)]),
    dict(at="e o emprego da irmã.", bg=ilha_tropical(), actors=[A("irma_ilha_c", "furioso", 540, 2050, 2.5, no_gesture=True)], fg=stamp("DEMITIDA", VM, 540, 480, 120, -8), fg_delay=0.3, cam="in", sfx=[("fracasso", 0.2, 0.35)]),
    dict(at="Fofo por fora,", bg=contador_card("100%", "FOFO", cor=RS), actors=[BI(540, 1760, .55, "feliz")], fg="", cam="punch", sfx=[("sininhos", 0.0, 0.3)]),
    dict(at="um furacão por dentro.", bg=sala_estar(), actors=[B(lambda t: bichinho_azul(0, 250, 1.1, t=t * 2, expr="bravo", corre=True), 540, 1300, w=600, h=600)], fg=stamp("FURACÃO", VM, 540, 480, 130, -6), fg_delay=0.2, cam="orbit", shake=True,
         sfx=[("vento", 0.0, 0.4), ("tontura", 0.5, 0.3)]),
    # re-gancho: os caçadores
    dict(at="Mas o pior ainda vem.", musica="06_tensao", bg=espaco(), actors=[CI(540, 1560, 1.3, "bravo")], fg=label("O PIOR", 300, 160, VM), fg_delay=0.1, cam="in", trans="glitch", tint="night", sfx=[("timpano", 0.0, 0.4)]),
    dict(at="O cientista que criou ele", bg=ilha_tropical(), actors=[CI(540, 1560, 1.35, "bravo")], fg=label("O CIENTISTA", 300, 130, LJ), fg_delay=0.1, cam="zoom_out_fast", sfx=[("passos", 0.0, 0.3)]),
    dict(at="e um agente de um olho só", bg=ilha_tropical(), actors=[AG1(540, 1560, 1.35, "feliz")], fg=label("1 OLHO SÓ", 300, 150, RX), fg_delay=0.1, cam="punch", sfx=[("boing", 0.0, 0.3), ("risadinha", 0.5, 0.25)]),
    dict(at="chegam disfarçados de turistas", bg=ilha_tropical(), actors=[CI(300, 1560, 1.1, "feliz"), AG1(760, 1560, 1.1, "feliz", flip=True, per=True)], fg=stamp("TURISTAS", AM, 540, 480, 120, 6), fg_delay=0.3, cam="pan_l",
         sfx=[("camera", 0.2, 0.35), ("badumtss", 0.8, 0.3)]),
    dict(at="pra caçar o bicho.", bg=ilha_tropical("dusk"), actors=[BI(300, 1560, 1.0, "susto", corre=True, vx=200), CI(800, 1560, 1.1, "bravo", flip=True)], fg=stamp("CAÇADA", VM, 540, 480, 130, -6), fg_delay=0.2, cam="dolly",
         sfx=[("passos", 0.0, 0.35), ("sting", 0.5, 0.3)]),
    # o mar
    dict(at="Num acidente no mar,", bg=ilha_tropical("dusk"), actors=[ONDA(540, 1250, 1.5)], fg=label("ACIDENTE", 300, 150, VM), fg_delay=0.1, cam="up", shake=True, flash=True, sfx=[("splash", 0.0, 0.45), ("mar", 0.3, 0.35)]),
    dict(at="a menina afunda.", bg=mar_fundo(), actors=[A("menina_ilha_c", "apavorado", 540, 1400, 1.2, anim="cai")], fg=stamp("AFUNDOU", AZ, 540, 480, 130, 6), fg_delay=0.2, cam="in", fx="bubbles", auto_sfx=False, sfx=[("bolhas", 0.0, 0.4)]),
    dict(at="O bichinho, que nem sabe nadar,", bg=ilha_tropical("dusk"), actors=[BI(540, 1560, 1.5, "susto")], fg=stamp("NÃO NADA", VM, 540, 480, 120, -6), fg_delay=0.3, cam="punch", sfx=[("duvida", 0.0, 0.3)]),
    dict(at="mergulha e salva ela.", bg=mar_fundo(), actors=[BI(400, 1300, 1.0, "bravo", mol=True, vx=120), A("menina_ilha_c", "aliviado", 720, 1400, 1.0, flip=True, anim="flutua")], fg=stamp("SALVOU!", VD, 540, 480, 140, 6), fg_delay=0.4,
         cam="orbit", fx="bubbles", sfx=[("splash", 0.0, 0.4), ("fanfarra", 0.6, 0.3)]),
    # final
    dict(at="E aprende a frase que ela sempre repete:", musica="05_drama_piano", bg=ilha_tropical("dusk"), actors=[A("menina_ilha_c", "aliviado", 330, 1560, 1.25, pose="arms_wide"), BI(720, 1560, .95, "feliz", mol=True), A("irma_ilha_c", "rindo", 940, 1500, 1.3, flip=True)],
         fg=label("A FRASE", 300, 150, AM), fg_delay=0.1, cam="dolly", fx="fireflies", sfx=[("harpa", 0.0, 0.35)]),
    dict(at="família quer dizer", bg=ilha_tropical("dusk"), actors=[A("menina_ilha_c", "apaixonado", 540, 2050, 2.4, no_gesture=True)], fg=label("FAMÍLIA", 300, 160, RS), fg_delay=0.1, cam="in", fx="hearts", sfx=[("sininhos", 0.0, 0.3)]),
    dict(at="ninguém fica pra trás.", bg=ilha_tropical("dusk"), actors=[A("irma_ilha_c", "aliviado", 240, 1500, 1.3), A("menina_ilha_c", "rindo", 540, 1560, 1.15), BI(820, 1560, 1.0, "feliz")], fg=stamp("NINGUÉM FICA", VD, 540, 480, 100, -6) , fg_delay=0.3,
         cam="zoom_out_fast", fx="hearts", sfx=[("carimbo", 0.3, 0.3)]),
    dict(at="E aí, descobriu qual é o filme?", bg=ilha_tropical(), actors=[A("menina_ilha_c", "pensativo", 330, 1560, 1.3, pose="think"), BI(760, 1560, 1.1, "feliz")],
         fg=label("QUAL É", 520, 160, AM) + label("O FILME?", 690, 150, BR) + qm(880, 1000, 220), fg_delay=0.1, cam="up", fx="sparkle", sfx=[("rufo", 0.0, 0.35), ("ding", 0.8, 0.3)]),
]
