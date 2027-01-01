import math
from scene_base import *
from bg5 import stamp
from bg10 import say, broken_heart
from bg28 import contador_card, versus_card, antes_depois_card
from bg33 import sala_aula, rua_bairro
from bg47 import ginasio, ginasio_com_rede, sala_tv, jogador_tv, bola_volei, placar

LOOK = "vivo"
AM, VM, VD, AZ, RS, LJ, RX, BR, AG = "#ffd23a", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ab0", "#ff8a1e", "#b07aff", "#f8f4ec", "#2ad0b0"

# fichas (versão NOSSA, iguais do início ao fim):
# baixinho = baixinho_c (cabelo castanho-claro bagunçado, uniforme VINHO, FAIXA AMARELA na testa = marca) — sempre menor (s ~1.15)
# rei da quadra = rei_quadra_c (alto, cabelo azul-petróleo undercut, EMBLEMA dourado = marca, cara fechada) — s ~1.5
# capitão = capitao_volei_c (careca de barba, braçadeira branca) | colegas emprestados = leo, caio, tiago_kid | ex-colegas do rei = gui, theo
# bola = amarela, azul e branca | time dos corvos = vinho com selo preto de corvo
SELO = stamp("QUAL É O ANIME?", VM, 540, 1820, 62, -4)
BOLA = lambda cx, cy, s=1.0, vx=0, vy=0, r=False: B(lambda t: bola_volei(vx * t - vx * .5, vy * t - vy * .5 + 0 * t, s, t=t, rastro=r), cx, cy, w=int(300 * s) + int(abs(vx) * 2), h=int(300 * s) + int(abs(vy) * 2))
TVJ = B(lambda t: jogador_tv(t), 540, 960, w=1080, h=1920)
PLAC = lambda a, b: propP(placar(a, b), 540, 520, 640, 240, "float", t_in=0.1)
CORVO = ('<g><path d="M-120,20 C-60,-60 40,-70 90,-20 L150,-40 L110,0 C80,60 -20,70 -120,20 Z" fill="#141418" stroke="#f8f4ec" stroke-width="6"/>'
         '<path d="M-40,-20 C-20,-90 40,-110 60,-80 C40,-60 20,-30 -40,-20 Z" fill="#2a2a34" stroke="#f8f4ec" stroke-width="5"/><circle cx="70" cy="-24" r="8" fill="#ffd23a"/></g>')
CORVOS = lambda cx, cy, s=1.0: B(lambda t: f'<g transform="translate({-200 + 400 * t:.0f},{-40 * math.sin(t * 3):.0f}) rotate({-8 * math.sin(t * 6):.1f}) scale({s})">{CORVO}</g>', cx, cy, w=int(900 * s), h=int(400 * s))

SCENES = [
    # GANCHO — o menor do time voando por cima da rede
    dict(at="Nessa escola,", musica="09_escola", bg=ginasio_com_rede("jogo"), actors=[A("baixinho_c", "gritando", 540, 1050, 1.5, anim="pula", pose="victory"), BOLA(780, 620, .9, 200, -100, True)],
         fg=label("O MENOR", 300, 160, AM) + SELO, fg_delay=0, fg_enter=False, cam="punch", flash=True, fx="speed", trans="cut", sfx=[("boom", 0.0, 0.45), ("apito", 0.2, 0.3)]),
    dict(at="o menor do time", bg=ginasio(), actors=[A("capitao_volei_c", "convencido", 200, 1500, 1.45), A("baixinho_c", "orgulhoso", 540, 1500, 1.1, pose="hips"), A("rei_quadra_c", "entediado", 880, 1500, 1.5, flip=True, pose="cross")],
         fg=label("versão animada do Studio Anime Flash", 1840, 34, BR), fg_delay=0.1, cam="pan_r", sfx=[("pop", 0.0, 0.3)]),
    dict(at="quer ser o maior atacante.", bg=ginasio_com_rede(), actors=[A("baixinho_c", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=label("MAIOR", 300, 160, VM) + label("ATACANTE", 450, 140, BR), fg_delay=0.1, cam="in",
         sfx=[("sting", 0.0, 0.35)]),
    dict(at="Ele tem um metro e sessenta e pouco,", bg=contador_card("1,6", "METRO E POUCO", cor=AM), actors=[A("baixinho_c", "envergonhado", 280, 1720, .6, pose="shy"), A("rei_quadra_c", "convencido", 800, 1720, .82, flip=True)], fg="", cam="punch",
         sfx=[("tick", 0.0, 0.3), ("boing", 0.7, 0.3)]),
    dict(at="e o sonho dele é voar.", bg=ginasio_com_rede(), actors=[A("baixinho_c", "encantado", 540, 1300, 1.2, anim="flutua", pose="arms_wide")], fg=stamp("VOAR", AZ, 540, 480, 150, -6), fg_delay=0.3, cam="up", fx="stars",
         sfx=[("whoosh", 0.0, 0.35), ("sparkle", 0.5, 0.3)]),
    # infância
    dict(at="Ainda criança,", bg=sala_tv(), actors=[TVJ, A("baixinho_kid_c", "encantado", 540, 1560, 1.0)], fg=label("CRIANÇA", 300, 150, AM), fg_delay=0.1, cam="zoom_out_fast", trans="whip_v", look="vintage",
         sfx=[("click", 0.0, 0.3)]),
    dict(at="ele vê na TV", bg=sala_tv(), actors=[A("baixinho_kid_c", "desconfiado", 540, 2050, 2.4, no_gesture=True)], fg=label("NA TV", 300, 160, AZ), fg_delay=0.1, cam="punch", look="vintage", sfx=[("click", 0.0, 0.3)]),
    dict(at="um jogador baixinho de vôlei,", bg=sala_tv(), actors=[TVJ], fg=stamp("NA TV", RX, 540, 1200, 110, 6), fg_delay=0.3, cam="in", look="vintage", sfx=[("apito", 0.2, 0.3), ("aplauso", 0.6, 0.25)]),
    dict(at="apelidado de pequeno gigante,", bg=sala_tv(), actors=[TVJ, A("baixinho_kid_c", "apaixonado", 540, 1560, 1.0, anim="pula")], fg=label("PEQUENO", 300, 140, AM) + label("GIGANTE", 440, 150, BR), fg_delay=0.1, cam="punch", look="vintage",
         fx="sparkle", sfx=[("fanfarra", 0.0, 0.3)]),
    dict(at="saltando mais alto que todo mundo.", bg=sala_tv(), actors=[TVJ, A("baixinho_kid_c", "gargalhada", 540, 1560, 1.0, anim="pula", pose="victory")], fg=stamp("QUE PULO!", VD, 540, 1250, 100, -6), fg_delay=0.3, cam="up", look="vintage",
         sfx=[("mola", 0.0, 0.35), ("aplauso", 0.5, 0.3)]),
    # fundamental sozinho
    dict(at="No fundamental,", bg=ginasio(vazio=True), actors=[A("baixinho_c", "pensativo", 540, 1500, 1.2, pose="think")], fg=label("FUNDAMENTAL", 300, 120, AM), fg_delay=0.1, cam="dolly", sfx=[("passos", 0.0, 0.3)]),
    dict(at="o clube de vôlei só tem ele.", bg=contador_card("1", "JOGADOR NO CLUBE", cor=VM), actors=[A("baixinho_c", "entediado", 540, 1720, .7, anim="pula"), propP(stamp("SÓ ELE", VM, 0, 0, 100, -6), 540, 1380, 600, 240, "float", t_in=0.5), BOLA(860, 1500, .6, -200, 0)], fg="", cam="punch",
         sfx=[("tick", 0.0, 0.3), ("carimbo", 0.5, 0.3), ("fracasso", 1.0, 0.3)]),
    dict(at="Treina sozinho por três anos.", bg=ginasio(vazio=True), actors=[A("baixinho_c", "furioso", 540, 1300, 1.15, anim="pula"), BOLA(760, 800, .8, 0, 400)], fg=stamp("3 ANOS", AM, 540, 480, 130, -6), fg_delay=0.4, cam="orbit",
         sfx=[("impact", 0.2, 0.3), ("impact", 0.7, 0.3)]),
    dict(at="No último ano,", bg=contador_card("9º", "ÚLTIMO ANO", cor=LJ), actors=[A("baixinho_c", "pensativo", 540, 1720, .7, pose="count")], fg="", cam="in", sfx=[("tick", 0.0, 0.3)]),
    dict(at="monta um time emprestado", bg=rua_bairro("day"), actors=[A("baixinho_c", "suplicante", 240, 1500, 1.1, pose="pray"), A("leo", "confuso", 540, 1500, 1.25, flip=True), A("caio", "desconfiado", 850, 1500, 1.25, flip=True, pose="cross")],
         fg=label("EMPRESTADO", 300, 120, LJ), fg_delay=0.1, cam="pan_l", sfx=[("duvida", 0.3, 0.3)]),
    dict(at="e cai logo no primeiro jogo,", bg=ginasio_com_rede("jogo"), actors=[A("baixinho_c", "apavorado", 540, 1500, 1.2, anim="cai")], fg=stamp("1º JOGO", VM, 540, 480, 130, 6), fg_delay=0.2, cam="punch", shake=True,
         sfx=[("queda", 0.2, 0.35)]),
    dict(at="contra o levantador mais temido da região,", musica="06_tensao", bg=ginasio_com_rede("jogo"), actors=[A("rei_quadra_c", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=label("O TEMIDO", 300, 150, RX), fg_delay=0.1, cam="in", tint="night",
         sfx=[("timpano", 0.0, 0.4)]),
    dict(at="o tal rei da quadra.", bg=ginasio_com_rede("jogo"), actors=[A("rei_quadra_c", "convencido", 540, 1500, 1.55, pose="hips")], fg=stamp("REI DA QUADRA", AM, 540, 480, 96, -6), fg_delay=0.2, cam="zoom_out_fast", fx="sparkle",
         sfx=[("fanfarra", 0.0, 0.3), ("carimbo", 0.3, 0.3)]),
    dict(at="Perde feio.", bg=ginasio(), actors=[PLAC(0, 25), A("baixinho_c", "suplicante", 540, 1560, 1.2, pose="tired")], fg="", cam="punch", auto_sfx=False, sfx=[("fracasso", 0.1, 0.4)]),
    dict(at="E jura vingança.", bg=ginasio(vazio=True), actors=[A("baixinho_c", "furioso", 540, 2050, 2.6, no_gesture=True)], fg=stamp("VINGANÇA", VM, 540, 520, 120, -8), fg_delay=0.2, cam="in", shake=True, sfx=[("trovao", 0.0, 0.3)]),
    # virada
    dict(at="Aí vem a virada:", bg=sala_aula(), actors=[A("baixinho_c", "encantado", 540, 1500, 1.15, anim="corre", vel=(240, 0))], fg=label("A VIRADA", 300, 150, AM), fg_delay=0.1, cam="pan_r", trans="glitch", sfx=[("whoosh", 0.0, 0.35)]),
    dict(at="no ensino médio,", bg=contador_card("1º", "DIA NO MÉDIO", cor=AZ), actors=[A("baixinho_c", "orgulhoso", 800, 1720, .6, flip=True, pose="salute")], fg="", cam="in", sfx=[("tick", 0.0, 0.3), ("ding", 0.5, 0.3)]),
    dict(at="o primeiro que ele encontra no ginásio", bg=ginasio(), actors=[A("baixinho_c", "rindo", 300, 1500, 1.15, anim="corre", vel=(120, 0)), A("rei_quadra_c", "entediado", 800, 1500, 1.5, flip=True, pose="lean")], fg=label("NO GINÁSIO", 300, 120, BR),
         fg_delay=0.1, cam="dolly", sfx=[("passos", 0.0, 0.3)]),
    dict(at="é justamente o rei.", bg=ginasio(), actors=[A("baixinho_c", "apavorado", 300, 1500, 1.15, pose="scared"), A("rei_quadra_c", "desconfiado", 800, 1500, 1.5, flip=True, pose="cross")], fg=stamp("O REI?!", VM, 540, 480, 140, 8), fg_delay=0.2,
         cam="punch", flash=True, sfx=[("susto", 0.0, 0.4)]),
    dict(at="Agora, no mesmo time.", bg=ginasio(), actors=[A("baixinho_c", "confuso", 330, 1500, 1.15), A("rei_quadra_c", "nojo", 760, 1500, 1.5, flip=True)], fg=label("MESMO TIME", 300, 130, AM), fg_delay=0.1, cam="up", sfx=[("badumtss", 0.2, 0.3)]),
    dict(at="Os dois se odeiam.", bg=versus_card("O BAIXINHO", "O REI", c1=AM, c2=RX), actors=[A("baixinho_c", "furioso", 260, 1720, .62, pose="fist_up"), A("rei_quadra_c", "furioso", 820, 1720, .8, flip=True)], fg="", cam="punch", shake=True,
         sfx=[("impact", 0.0, 0.35), ("rugido", 0.4, 0.25)]),
    dict(at="Brigam tanto que são expulsos do treino.", bg=ginasio(), actors=[A("capitao_volei_c", "furioso", 540, 1500, 1.5, pose="point"), A("baixinho_c", "tonto", 200, 1500, 1.0, anim="cai"), A("rei_quadra_c", "envergonhado", 880, 1500, 1.35, flip=True)],
         fg=stamp("FORA!", VM, 540, 480, 160, -6), fg_delay=0.5, cam="orbit", sfx=[("apito", 0.0, 0.4), ("carimbo", 0.5, 0.35)]),
    # re-gancho: o passado do rei
    dict(at="Mas o pior ainda vem:", bg=ginasio(vazio=True), actors=[A("rei_quadra_c", "pensativo", 540, 2050, 2.6, no_gesture=True)], fg=label("O PIOR", 300, 160, VM), fg_delay=0.1, cam="in", tint="night", sfx=[("sting", 0.0, 0.4)]),
    dict(at="o rei é tão mandão que,", bg=ginasio_com_rede("jogo"), actors=[A("rei_quadra_c", "gritando", 540, 1500, 1.5, pose="point"), A("gui", "entediado", 180, 1500, 1.2), A("theo", "nojo", 900, 1500, 1.2, flip=True)],
         fg=label("MANDÃO", 300, 160, RX), fg_delay=0.1, cam="pan_l", look="noir", sfx=[("apito", 0.2, 0.3)]),
    dict(at="no colégio antigo,", bg=ginasio_com_rede("jogo"), actors=[A("rei_quadra_c", "furioso", 540, 1500, 1.5, pose="reach"), BOLA(760, 800, .8, 200, -200)], fg=label("COLÉGIO", 300, 140, BR) + label("ANTIGO", 440, 140, BR), fg_delay=0.1,
         cam="dolly", look="noir", sfx=[("whoosh", 0.0, 0.3)]),
    dict(at="o time inteiro largou ele sozinho em quadra.", bg=ginasio(vazio=True), actors=[A("rei_quadra_c", "suplicante", 540, 1500, 1.45, pose="tired"), A("gui", "entediado", 160, 1500, 1.1, anim="corre", vel=(-200, 0)), A("theo", "desconfiado", 920, 1500, 1.1, flip=True, anim="corre", vel=(200, 0)), BOLA(760, 1420, .8, 0, 0)],
         fg=stamp("SOZINHO", VM, 540, 480, 130, -6), fg_delay=0.6, cam="zoom_out_fast", look="noir", auto_sfx=False, sfx=[("passos", 0.0, 0.3), ("fracasso", 0.8, 0.3)]),
    # a jogada
    dict(at="Então nasce a jogada mais maluca do vôlei:", musica="08_treino", bg=ginasio_com_rede(), actors=[A("baixinho_c", "convencido", 330, 1500, 1.15, pose="count"), A("rei_quadra_c", "orgulhoso", 770, 1500, 1.5, flip=True, pose="point")],
         fg=label("A JOGADA", 300, 150, AM), fg_delay=0.1, cam="up", trans="flash", sfx=[("riser", 0.0, 0.35)]),
    dict(at="o baixinho pula de olhos fechados,", bg=ginasio_com_rede("jogo"), actors=[A("baixinho_c", "dormindo", 540, 1250, 1.2, anim="pula", pose="victory")], fg=stamp("OLHOS FECHADOS", RX, 540, 480, 86, -6), fg_delay=0.3, cam="in",
         fx="speed", sfx=[("mola", 0.0, 0.35), ("whoosh", 0.4, 0.3)]),
    dict(at="e o rei põe a bola na mão dele.", bg=ginasio_com_rede("jogo"), actors=[A("rei_quadra_c", "convencido", 300, 1500, 1.45, pose="arms_wide"), BOLA(560, 900, 1.0, 500, -300, True), A("baixinho_c", "orgulhoso", 840, 1200, 1.1, flip=True, anim="pula")],
         fg=stamp("NA MÃO", AM, 540, 480, 130, 6), fg_delay=0.5, cam="pan_r", sfx=[("swoosh_down", 0.0, 0.4), ("impact", 0.6, 0.4)]),
    dict(at="Ninguém consegue bloquear.", bg=ginasio_com_rede("jogo"), actors=[BOLA(540, 1200, 1.6, 0, 600, True), A("leo", "apavorado", 250, 1500, 1.3, pose="scared"), A("caio", "tonto", 830, 1500, 1.3, flip=True)],
         fg=stamp("NINGUÉM!", VM, 540, 480, 130, -8), fg_delay=0.2, cam="punch", shake=True, flash=True, sfx=[("boom", 0.2, 0.45), ("aplauso", 0.6, 0.35)]),
    # final
    dict(at="E o time dos corvos,", musica="08_heroico", bg=ginasio("jogo"), actors=[CORVOS(540, 520, 1.2), A("capitao_volei_c", "orgulhoso", 540, 1500, 1.45, pose="salute")], fg=label("OS CORVOS", 300, 150, BR), fg_delay=0.1, cam="zoom_out_fast",
         sfx=[("fanfarra", 0.0, 0.35)]),
    dict(at="que todo mundo chamava de decadente,", bg=ginasio("jogo"), actors=[A("capitao_volei_c", "envergonhado", 540, 2050, 2.6, no_gesture=True)], fg=stamp("DECADENTE", VM, 540, 520, 110, -6), fg_delay=0.3, cam="in",
         sfx=[("carimbo", 0.3, 0.35), ("risadinha", 0.6, 0.25)]),
    dict(at="volta a voar.", bg=ginasio_com_rede("jogo"), actors=[CORVOS(540, 480, 1.4), A("baixinho_c", "gargalhada", 330, 1250, 1.15, anim="pula", pose="victory"), A("rei_quadra_c", "aliviado", 770, 1500, 1.5, flip=True, pose="fist_up")],
         fg=stamp("VOOU!", VD, 540, 900, 150, 6), fg_delay=0.3, cam="up", fx="confetti", sfx=[("aplauso", 0.0, 0.4), ("fanfarra", 0.4, 0.3)]),
    dict(at="E aí, descobriu qual é o anime?", bg=ginasio(), actors=[A("baixinho_c", "pensativo", 330, 1500, 1.15, pose="think"), A("rei_quadra_c", "desconfiado", 770, 1500, 1.5, flip=True, pose="think")],
         fg=label("QUAL É", 520, 160, AM) + label("O ANIME?", 690, 150, BR) + qm(880, 1000, 220), fg_delay=0.1, cam="zoom_out_fast", fx="sparkle", sfx=[("rufo", 0.0, 0.35), ("ding", 0.8, 0.3)]),
]
