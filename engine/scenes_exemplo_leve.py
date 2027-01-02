import math
from scene_base import *
from bg33 import rua_bairro
from bg47 import ginasio, ginasio_com_rede, sala_tv, jogador_tv, bola_volei, placar

LEVE = True          # sem edição forçada, mas a cena ANDA: algo acontece na história a cada ~1,5 s (ajuste do Bruno, 01/01/2027)
LOOK = "vivo"
TVJ = B(lambda t: jogador_tv(t), 540, 960, w=1080, h=1920)
QUICA = B(lambda t: bola_volei(0, -300 * abs(math.sin(t * 4.2)), .55, t=t), 760, 1420, w=260, h=900)
SAQUE = B(lambda t: bola_volei(-420 + 900 * ((t * .9) % 1), -900 * math.sin(math.pi * ((t * .9) % 1)), .6, t=t), 620, 1300, w=1300, h=1500)
PLACAR = B(lambda t: placar(0, int(max(2, min(25, 2 + t * 13)))), 540, 450, w=640, h=240)

SCENES = [
    # 1 — rosto dele; a câmera abre logo na 1ª palavra e todo mundo em volta é muito maior
    dict(at="Nessa escola,", musica="09_escola", bg=ginasio_com_rede("jogo"),
         actors=[A("capitao_volei_c", "desconfiado", 190, 1500, 1.5, acoes=[("menor do time", dict(expr="rindo", pose="point")), ("maior atacante", dict(expr="surprised", pose="cross"))]),
                 A("rei_quadra_c", "entediado", 890, 1500, 1.58, flip=True, pose="hips", acoes=[("menor do time", dict(expr="convencido", pose="point")), ("maior atacante", dict(expr="rindo", pose="hips"))]),
                 A("baixinho_c", "determined", 540, 1500, 1.08, acoes=[("menor do time", dict(expr="envergonhado", pose="stand")), ("quer ser", dict(expr="furioso", pose="fist_up")), ("maior atacante", dict(expr="orgulhoso", pose="hips"))])],
         camera=[(0, 2.1, 540, 1190), ("o menor do time", 1.0, 540, 960, .8)], sfx=[("apito", 0.1, 0.15)]),
    # 2 — a altura dele e o pulo
    dict(at="Ele tem um metro", bg=ginasio("treino"),
         actors=[SAQUE, A("baixinho_c", "suplicante", 420, 1500, 1.25, pose="reach", acoes=[("e sessenta", dict(expr="sad", pose="shrug")), ("o sonho dele", dict(expr="encantado", pose="open")), ("voar", dict(expr="happy", pose="both_up"))])],
         camera=[(0, 1.0, 540, 960), ("o sonho dele", 1.45, 440, 1120, .8)]),
    # 3 — infância: ele já está colado na TV
    dict(at="Ainda criança,", trans="fade", bg=sala_tv(), look="vintage",
         actors=[TVJ, A("baixinho_kid_c", "smile", 540, 1560, 1.0, acoes=[("vê na", dict(expr="surprised", pose="reach")), ("um jogador baixinho", dict(expr="encantado", pose="open")), ("de vôlei", dict(pose="point"))])],
         camera=[(0, 1.0, 540, 960), ("um jogador baixinho", 1.35, 540, 1020, .8)]),
    dict(at="apelidado de", bg=sala_tv(), look="vintage",
         actors=[TVJ, A("baixinho_kid_c", "encantado", 540, 1560, 1.3, acoes=[("gigante,", dict(expr="happy", pose="fist_up")), ("saltando", dict(expr="rindo", pose="both_up")), ("todo mundo", dict(expr="orgulhoso", pose="hips"))])],
         camera=[(0, 1.5, 540, 1230), ("saltando", 1.0, 540, 960, .8)], sfx=[("aplauso", 1.2, 0.12)]),
    # 4 — sozinho no ginásio vazio
    dict(at="No fundamental,", trans="fade", bg=ginasio(vazio=True),
         actors=[A("baixinho_c", "happy", 300, 1500, 1.1, pose="wave", acoes=[("o clube", dict(expr="confuso", pose="shrug", flip=True)), ("só tem ele", dict(expr="sad", pose="stand", flip=False))])],
         camera=[(0, 1.5, 320, 1130), ("o clube", 1.0, 540, 960, .8)], auto_sfx=False),
    dict(at="Treina sozinho", bg=ginasio(vazio=True),
         actors=[QUICA, A("baixinho_c", "determined", 480, 1500, 1.35, pose="reach", acoes=[("sozinho", dict(pose="both_up", expr="gritando")), ("três anos", dict(pose="fist_up", expr="determined"))])],
         camera=[(0, 1.15, 540, 1020), ("três anos", 1.5, 500, 1120, .7)]),
    # 5 — pede ajuda: já chega falando
    dict(at="No último ano,", trans="fade", bg=rua_bairro("day"),
         actors=[A("leo", "entediado", 620, 1500, 1.3, flip=True, acoes=[("um time", dict(expr="confuso", pose="shrug")), ("emprestado", dict(expr="rindo", pose="open"))]), A("caio", "desconfiado", 900, 1500, 1.3, flip=True, pose="cross", acoes=[("emprestado", dict(expr="smile", pose="hips"))]),
                 A("baixinho_c", "suplicante", 140, 1500, 1.1, acoes=[(0, dict(ir=320, dur=.7, pose="open")), ("emprestado", dict(expr="happy", pose="both_up"))])],
         camera=[(0, 1.0, 540, 960), ("um time", 1.3, 520, 1080, .8)], auto_sfx=False),
    # 6 — o jogo: entra o rei
    dict(at="e cai logo no primeiro jogo,", musica="06_tensao", bg=ginasio_com_rede("jogo"),
         actors=[A("rei_quadra_c", "determined", 1200, 1500, 1.58, flip=True, acoes=[("contra", dict(ir=790, dur=.9)), ("mais temido", dict(expr="convencido", pose="cross")), ("o tal rei", dict(pose="point", expr="rindo"))]),
                 A("baixinho_c", "determined", 270, 1500, 1.1, acoes=[("contra", dict(expr="surprised", pose="stand")), ("mais temido", dict(expr="apavorado", pose="scared")), ("o tal rei", dict(expr="furioso", pose="fist_up"))])],
         camera=[(0, 1.4, 330, 1120), ("contra", 1.0, 540, 960, .8), ("o tal rei", 1.5, 780, 1050, .8)], auto_sfx=False, sfx=[("timpano", 1.4, 0.25)]),
    dict(at="Perde feio.", bg=ginasio_com_rede("jogo"),
         actors=[PLACAR, A("baixinho_c", "sad", 540, 1500, 1.3, pose="head_hold", acoes=[("E jura", dict(expr="furioso", pose="fist_up"))])],
         camera=[(0, 1.0, 540, 960), ("E jura", 1.5, 540, 1130, .6)], auto_sfx=False),
    dict(at="Aí vem a virada:", trans="fade", bg=ginasio(), actors=[A("baixinho_c", "encantado", 540, 1500, 1.15)]),
]
