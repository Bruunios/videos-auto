"""Motor de movimento fluido: interpolação de poses, ciclo de caminhada/corrida, balanço ocioso, fala."""
import math
from chars import POSES, LEG_ROT

TW = 0.30      # duração da transição entre poses (s)
STEP = 1 / 30  # pose nova em todo quadro (25/12/2026: movimento fluido)


def resolve(name):
    p = POSES.get(name, POSES["stand"])
    legs = p.get("legs", "stand")
    return dict(L=tuple(p["L"]), R=tuple(p["R"]), legs=LEG_ROT.get(legs, (0, 0)) if isinstance(legs, str) else legs,
                tilt=p.get("tilt", 0), knees=tuple(p.get("knees", (0, 0))), foot=(0, 0), look=tuple(p.get("look", (0, 0))), fist=bool(p.get("fist")), front=bool(p.get("front")))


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
    for c_ in ("knees", "foot", "look"):
        out[c_] = (_l(p[c_][0], q[c_][0], ka), _l(p[c_][1], q[c_][1], ka))
    out["fist"] = q["fist"] if ka > 0.5 else p["fist"]
    out["front"] = q["front"] if ka > 0.5 else p["front"]
    return out


def quant(p):
    r = lambda v, st: round(round(v / st) * st, 2)
    q = lambda c, st: (r(p[c][0], st), r(p[c][1], st))
    return dict(L=q("L", 1.5), R=q("R", 1.5), legs=q("legs", 1.5), knees=q("knees", 2), foot=q("foot", 3), look=q("look", 1),
                tilt=r(p["tilt"], 0.5), fist=p["fist"], front=p["front"])


def key_of(p):
    return (p["L"], p["R"], p["legs"], p["knees"], p["foot"], p["look"], p["tilt"], p["fist"], p["front"])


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
    # joelhos acompanham a respiração e a troca de pose; o olhar passeia de leve
    emp = math.sin(math.pi * max(0.0, min(1.0, (lt - t_i) / TW))) if i > 0 else 0.0
    kn = 3 + 3 * sw + 16 * emp
    p["legs"] = (p["legs"][0] - kn * 0.5, p["legs"][1] - kn * 0.5)
    p["knees"] = (p["knees"][0] + kn, p["knees"][1] + kn)
    s_ = math.sin(lt * 1.1 + ph) + 0.6 * math.sin(lt * 2.7 + ph * 2)
    gx = 7 * (1 if s_ > 0.55 else (-1 if s_ < -0.55 else s_ / 0.55))
    p["look"] = (p["look"][0] + gx, p["look"][1] + 2 * math.sin(lt * 0.9 + ph * 3))
    return p


def walk_mix(p, w, phase, run=False):
    """sobrepõe ciclo de passada com intensidade w (0..1)"""
    if w <= 0.01:
        return p
    A = 26 if run else 20
    s = math.sin(phase)
    p = dict(p)
    p["legs"] = (_l(p["legs"][0], A * s, w), _l(p["legs"][1], -A * s, w))
    c = math.cos(phase)
    K = 34 if run else 22
    p["knees"] = (_l(p["knees"][0], K * (0.55 + c) if c > -0.55 else 0, w), _l(p["knees"][1], K * (0.55 - c) if c < 0.55 else 0, w))
    p["foot"] = (_l(p["foot"][0], 10 * s, w), _l(p["foot"][1], -10 * s, w))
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


# ---------- movimentos de corpo inteiro (anim= na cena): devolvem (pose, ângulo do corpo, dx, dy)
CORPO = ("flutua", "panico", "corre", "cai", "gira", "danca", "pula")


def corpo(anim, t, ph=0.0, ang=0.0):
    a = 2 * math.pi * {"flutua": 1.1, "panico": 3.0, "corre": 3.2, "cai": 3.1, "gira": 2.0, "danca": 2.0, "pula": 1.9}[anim] * t + ph
    s, c = math.sin(a), math.cos(a)
    b = dict(fist=False, front=False, foot=(14 * s, -14 * s), look=(8 * math.sin(a * .4), 5 * math.sin(a * .3)))
    if anim == "flutua":   # sem gravidade: braços e pernas soltos
        return dict(b, L=(88 + 34 * s, -18 + 30 * math.sin(a - .9)), R=(88 + 34 * math.sin(a + 1.9), -18 + 30 * math.sin(a + 1)), legs=(10 + 22 * math.sin(a + .6), -10 + 22 * math.sin(a + 3.5)),
                    knees=(26 + 26 * math.sin(a - .3), 26 + 26 * math.sin(a + 2.6)), tilt=9 * math.sin(a * .7 + .5)), ang + 16 * math.sin(t * 1.9 + ph), 16 * math.sin(t * 2.3 + ph), 26 * math.sin(t * 2.9 + ph)
    if anim in ("panico", "cai", "gira"):   # debatendo; cai = de cabeça para baixo; gira = rodopio
        p = dict(b, L=(128 + 30 * s, 14 + 26 * math.sin(a - .9)), R=(128 + 30 * math.sin(a + 2.3), 14 + 26 * math.sin(a + 1.4)), legs=(6 + 30 * s, -6 - 30 * s), knees=(34 + 32 * math.sin(a - 1), 34 - 32 * math.sin(a - 1)), tilt=8 * math.sin(a * .5))
        r = {"panico": 5 * math.sin(a * .5), "cai": 172 + 16 * math.sin(t * 11), "gira": t * 300}[anim]
        return p, ang + r, 8 * math.sin(t * 17), (-10 * abs(s) if anim == "panico" else 10 * math.sin(t * 9))
    if anim == "corre":    # corrida no lugar (a câmera/cenário anda)
        return dict(b, L=(40 + 32 * s, 72 + 14 * s), R=(40 - 32 * s, 72 - 14 * s), legs=(34 * s, -34 * s), knees=(28 + 30 * c, 28 - 30 * c), tilt=5 * s), ang + 5, 0, -20 * abs(s)
    if anim == "danca":
        return dict(b, L=(70 + 60 * s, 40 + 40 * c), R=(70 - 60 * s, 40 - 40 * c), legs=(14 * s, 14 * s), knees=(14 + 14 * c, 14 - 14 * c), tilt=12 * s), ang + 5 * s, 22 * s, -14 * abs(c)
    h = abs(s)             # pula
    return dict(b, L=(60 + 90 * h, 10), R=(60 + 90 * h, 10), legs=(-14 * (1 - h), -14 * (1 - h)), knees=(34 * (1 - h) + 10 * h, 34 * (1 - h) + 10 * h), foot=(12 * h, 12 * h), tilt=4 * math.sin(a)), ang, 0, -120 * h
