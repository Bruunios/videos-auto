import math
from scene_base import *
from bg5 import stamp
from bg33 import rua_bairro
from bg47 import ginasio, ginasio_com_rede, sala_tv, jogador_tv, bola_volei, placar

LEVE = True          # ritmo leve: cenas longas, a atuação e a câmera contam a história
LOOK = "vivo"
TVJ = B(lambda t: jogador_tv(t), 540, 960, w=1080, h=1920)
# bola quicando no chão, ao lado dele
QUICA = B(lambda t: bola_volei(0, -260 * abs(math.sin(t * 2.6)), .55, t=t * .5), 760, 1420, w=260, h=900)
PLACAR = B(lambda t: placar(0, int(max(2, min(25, 2 + (t - 1.5) * 6.2)))), 540, 450, w=640, h=240)   # o placar sobe enquanto ele perde

SCENES = [
    # 1 — começa no rosto dele e abre devagar: todo mundo em volta é muito maior
    dict(at="Nessa escola,", musica="09_escola", bg=ginasio_com_rede("jogo"),
         actors=[A("capitao_volei_c", "neutral", 190, 1500, 1.5, acoes=[("maior atacante", dict(expr="desconfiado", pose="cross"))]),
                 A("rei_quadra_c", "entediado", 890, 1500, 1.58, flip=True, pose="hips", acoes=[("Ele tem um metro", dict(expr="convencido", pose="point")), ("o sonho dele", dict(expr="desconfiado", pose="cross"))]),
                 A("baixinho_c", "determined", 540, 1500, 1.08, acoes=[("quer ser", dict(expr="orgulhoso", pose="fist_up")), ("Ele tem um metro", dict(expr="envergonhado", pose="stand")), ("o sonho dele", dict(expr="encantado", pose="open")), ("voar", dict(pose="both_up"))])],
         camera=[(0, 2.1, 540, 1190), ("o menor do time", 1.0, 540, 960, 2.0), ("o sonho dele", 1.55, 540, 1100, 1.8)], sfx=[("apito", 0.1, 0.15)]),
    # 2 — infância: ele e a TV, uma cena só
    dict(at="Ainda criança,", trans="fade", bg=sala_tv(), look="vintage",
         actors=[TVJ, A("baixinho_kid_c", "smile", 540, 1560, 1.0, acoes=[("um jogador baixinho", dict(expr="surprised", pose="reach")), ("apelidado", dict(expr="encantado", pose="open")), ("saltando", dict(expr="happy", pose="both_up"))])],
         camera=[(0, 1.0, 540, 960), ("um jogador baixinho", 1.22, 540, 1010, 2.0), ("saltando", 1.5, 540, 1230, 1.8)], sfx=[("aplauso", 3.2, 0.12)]),
    # 3 — sozinho no ginásio vazio
    dict(at="No fundamental,", trans="fade", bg=ginasio(vazio=True),
         actors=[QUICA, A("baixinho_c", "neutral", 250, 1500, 1.1, acoes=[(0.3, dict(ir=540, dur=1.8)), ("só tem ele", dict(expr="sad", pose="shrug")), ("Treina sozinho", dict(expr="determined", pose="fist_up"))])],
         camera=[(0, 1.0, 540, 960), ("Treina sozinho", 1.5, 560, 1130, 2.0)], auto_sfx=False, sfx=[("passos", 0.3, 0.2)]),
    # 4 — atravessa a rua para pedir ajuda
    dict(at="No último ano,", trans="fade", bg=rua_bairro("day"),
         actors=[A("leo", "entediado", 620, 1500, 1.3, flip=True, acoes=[("emprestado", dict(expr="confuso", pose="shrug"))]), A("caio", "neutral", 900, 1500, 1.3, flip=True, pose="cross", acoes=[("emprestado", dict(expr="smile", pose="hips"))]),
                 A("baixinho_c", "smile", -60, 1500, 1.1, acoes=[(0, dict(ir=300, dur=1.6)), ("monta um time", dict(expr="suplicante", pose="open"))])],
         camera=[(0, 1.12, 480, 1000), ("monta um time", 1.3, 560, 1080, 1.8)], auto_sfx=False, sfx=[("passos", 0.0, 0.2)]),
    # 5 — o jogo: a câmera vai do medo dele até o rei, e volta para a derrota
    dict(at="e cai logo no primeiro jogo,", musica="06_tensao", bg=ginasio_com_rede("jogo"),
         actors=[PLACAR, A("rei_quadra_c", "determined", 1250, 1500, 1.58, flip=True, acoes=[("contra o levantador", dict(ir=800, dur=2.2)), ("o tal rei", dict(expr="convencido", pose="cross"))]),
                 A("baixinho_c", "determined", 270, 1500, 1.1, acoes=[("contra o levantador", dict(expr="surprised", pose="stand")), ("o tal rei", dict(expr="apavorado", pose="scared")), ("Perde feio", dict(expr="sad", pose="head_hold")), ("vingança", dict(expr="furioso", pose="fist_up"))])],
         camera=[(0, 1.35, 330, 1120), ("contra o levantador", 1.0, 540, 960, 2.0), ("o tal rei", 1.5, 780, 1050, 1.5), ("Perde feio", 1.75, 320, 1130, 1.1)],
         auto_sfx=False, sfx=[("timpano", 1.4, 0.25)]),
    dict(at="Aí vem a virada:", trans="fade", bg=ginasio(), actors=[A("baixinho_c", "encantado", 540, 1500, 1.15)]),
]
