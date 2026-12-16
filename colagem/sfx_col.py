"""Trilha só de efeitos para o vídeo inteiro: os eventos nascem das cenas (som_auto) + extras de cada segmento."""
import numpy as np
import som as S
import som_auto as SA
import sons_sint as SS

SR = SA.SR
# nível de pico de cada classe (dBFS) — a voz fica por cima, a música mais baixa
PICO = {"pouso": -20, "desliza": -22, "vira": -20, "levanta": -18, "janela": -20, "descasca": -20, "giro": -24,
        "estilhaco": -20, "mergulho": -20, "iris": -24, "rasgo": -19, "empurra": -21, "flash": -21, "chicote": -25,
        "caneta": -24, "tique": -24, "carimbo": -14}
EXTRA = {"ar": "ar", "obturador": "obturador", "levanta": "levanta", "impacto": "baque", "whoosh": "ar",
         "subida": "reverso", "brilho": "brilho", "grave": "grave", "toque": "toque", "papel": "papel",
         "relogio": "relogio"}


def _pos(sfx, s, t, modo, pico_db):
    ref = SA.instante(s, modo)
    pk = np.abs(s).max() + 1e-9
    s = s / pk * 10 ** (pico_db / 20)
    i0 = int(round((t - ref) * SR))
    if i0 < 0:
        s, i0 = s[-i0:], 0
    j = min(len(sfx), i0 + len(s))
    if j > i0:
        sfx[i0:j] += s[: j - i0]


def gerar(segs, dur, saida):
    rng = np.random.default_rng(11)
    rod = SA.Rodizio()
    sfx = np.zeros((int(dur * SR), 2), np.float32)
    n = 0
    for s in segs:
        ev = SA.filtrar(SA.eventos_da_cena(s.c, s.cam, s.trans, s.n))
        for e in ev:
            res = SA.sintetizar(e, rng, rod)
            _pos(sfx, res[0], s.t0 + e["t"], res[1], PICO.get(e["cls"], -22))
            n += 1
        for cls, q, g in s.sfx_extra:
            t = s.t0 + q / 24
            if cls == "levanta":
                res = SA.sintetizar({"cls": "levanta"}, rng, rod)
                _pos(sfx, res[0], t, res[1], -17 + g)
            else:
                x = SS.amostra(EXTRA[cls], rng)
                x = x if x.ndim == 2 else np.stack([x, x], 1)
                _pos(sfx, x.astype(np.float32), t, "inicio", -18 + g)
            n += 1
        if s.t0 > 0:                                   # corte entre segmentos: um ar curto
            x = SA.fade(SA.reamostrar(SA.carregar(rod.pega("ar")), 1.15)[: int(0.5 * SR)], 0.01, 0.2)
            _pos(sfx, x, s.t0, "pico", -23)
    S.gravar(sfx, saida)
    print("efeitos:", n)
