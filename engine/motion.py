"""Motor de movimento fluido: interpolação de poses, ciclo de caminhada/corrida, balanço ocioso, fala."""
import math
from chars import POSES, LEG_ROT

TW = 0.30      # duração da transição entre poses (s)
STEP = 1 / 15  # animação "em dois" (15 poses/s), padrão de desenho animado


def resolve(name):
    p = POSES.get(name, POSES["stand"])
    legs = p.get("legs", "stand")
    return dict(L=tuple(p["L"]), R=tuple(p["R"]), legs=LEG_ROT.get(legs, (0, 0)) if isinstance(legs, str) else legs,
                tilt=p.get("tilt", 0), fist=bool(p.get("fist")), front=bool(p.get("front")))


def back_soft(x, s=1.25):
    x = max(0.0, min(1.0, x))
    x -= 1
    return x * x * ((s + 1) * x + s) + 1


def _l(a, b, k):
    return a + (b - a) * k


def blend(p, q, ka, kf):
    """ka = progresso do braço, kf = antebraço (atrasado: follow-through)"""
    out = {}
    for s in ("L", "R"):
        out[s] = (_l(p[s][0], q[s][0], ka), _l(p[s][1], q[s][1], kf))
    out["legs"] = (_l(p["legs"][0], q["legs"][0], ka), _l(p["legs"][1], q["legs"][1], ka))
    out["tilt"] = _l(p["tilt"], q["tilt"], ka)
    out["fist"] = q["fist"] if ka > 0.5 else p["fist"]
    out["front"] = q["front"] if ka > 0.5 else p["front"]
    return out


def quant(p):
    r = lambda v, st: round(v / st) * st
    return dict(L=(r(p["L"][0], 3), r(p["L"][1], 3)), R=(r(p["R"][0], 3), r(p["R"][1], 3)),
                legs=(r(p["legs"][0], 3), r(p["legs"][1], 3)), tilt=r(p["tilt"], 1), fist=p["fist"], front=p["front"])


def key_of(p):
    return (p["L"], p["R"], p["legs"], p["tilt"], p["fist"], p["front"])


def pose_at(keys, lt, ph):
    """keys = [(t, pose_resolvida)] ; devolve pose interpolada + balanço"""
    i = 0
    for j, (t, _) in enumerate(keys):
        if t <= lt:
            i = j
    t_i, cur = keys[i]
    if i > 0:
        prev = keys[i - 1][1]
        ka = back_soft((lt - t_i) / TW)
        kf = back_soft((lt - t_i - 0.06) / TW, 1.6)
        p = blend(prev, cur, ka, kf)
    else:
        p = dict(cur)
    # balanço ocioso suave (nunca fica parado)
    sw = math.sin(lt * 2.1 + ph)
    sw2 = math.sin(lt * 1.3 + ph * 1.7)
    p["L"] = (p["L"][0] + 3.5 * sw, p["L"][1] + 5 * math.sin(lt * 2.1 + ph + 0.8))
    p["R"] = (p["R"][0] + 3.5 * math.sin(lt * 2.1 + ph + 1.9), p["R"][1] + 5 * math.sin(lt * 2.1 + ph + 2.7))
    p["tilt"] = p["tilt"] + 2.5 * sw2
    return p


def walk_mix(p, w, phase, run=False):
    """sobrepõe ciclo de passada com intensidade w (0..1)"""
    if w <= 0.01:
        return p
    A = 26 if run else 20
    s = math.sin(phase)
    p = dict(p)
    p["legs"] = (_l(p["legs"][0], A * s, w), _l(p["legs"][1], -A * s, w))
    armA = 40 if run else 24
    base = 30 if run else 12
    p["L"] = (_l(p["L"][0], base - armA * s, w), _l(p["L"][1], (-60 if run else -10) - 10 * s, w))
    p["R"] = (_l(p["R"][0], base + armA * s, w), _l(p["R"][1], (-60 if run else -10) + 10 * s, w))
    p["tilt"] = _l(p["tilt"], 3 * s, w)
    return p


def talk_k(wlist, lt):
    """abertura da boca (0, .5, 1) durante as palavras"""
    for ws, we in wlist:
        if ws <= lt < we - 0.03:
            x = (lt - ws) / 0.13
            v = abs(math.sin(x * math.pi))
            return 1.0 if v > 0.66 else (0.5 if v > 0.25 else 0.0)
    return 0.0
