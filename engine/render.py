import os
"""Renderiza o vídeo: cenas animadas + legendas karaokê + áudio."""
import json, math, os, random, re, subprocess, sys, hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
from chars import character, PAPER_DEFS
from scenes import SCENES
import scenes as _SCN
LOOK = os.environ.get("LOOK") or getattr(_SCN, "LOOK", None)
LEVE = bool(getattr(_SCN, "LEVE", False))   # ritmo leve (Bruno, 01/01/2027): cenas longas, atuação dentro da cena, sem edição forçada
TRANS = getattr(_SCN, "TRANS", None)   # lista de transições a revezar (opcional)
from collections import OrderedDict
import motion as MO

FPS = 30
OW, OH = 1080, 1920
SC = 1.2                      # supersample do canvas para permitir zoom
CW, CH = int(OW * SC), int(OH * SC)
os.makedirs("cache", exist_ok=True)
PREVIEW = "--preview" in sys.argv

words = json.load(open("audio/words.json"))
audio_dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "audio/voice.wav"]))
TOTAL = audio_dur + 0.6


def norm(s):
    return re.sub(r"[^\wÀ-ú]+", " ", s.lower()).strip()

# ---------- tempos das cenas ----------
joined, starts = "", []
for i, w in enumerate(words):
    starts.append(len(joined))
    joined += norm(w["w"]) + " "
pos = 0
for sc in SCENES:
    key = norm(sc["at"])
    k = joined.find(key, pos)
    if k < 0:
        raise SystemExit(f"cena não encontrada: {sc['at']}")
    wi = max(i for i, st in enumerate(starts) if st <= k)
    sc["t0"] = 0.0 if not SCENES.index(sc) else words[wi]["s"] - 0.05
    pos = k + 1
for i, sc in enumerate(SCENES):
    sc["t1"] = SCENES[i + 1]["t0"] if i + 1 < len(SCENES) else TOTAL



def quando(sc, trecho):
    """segundos, dentro da cena, em que o trecho da fala começa (número = o próprio tempo)"""
    if isinstance(trecho, (int, float)):
        return float(trecho)
    k0 = starts[next(i for i, w in enumerate(words) if w["s"] >= sc["t0"] - 0.01)]
    k = joined.find(norm(trecho), k0)
    if k < 0:
        raise SystemExit(f"trecho não encontrado: {trecho}")
    wi = max(i for i, st in enumerate(starts) if st <= k)
    if words[wi]["s"] >= sc["t1"]:
        raise SystemExit(f"o trecho cai depois do fim da cena: {trecho}")
    return max(0.0, words[wi]["s"] - sc["t0"])


# ---------- legendas ----------
cap_words = []
i = 0
merge = [(["setenta", "e", "cinco"], "75"), (["mil", "novecentos", "e", "quarenta", "e", "cinco,"], "1945,")]
while i < len(words):
    done = False
    for seq, rep in merge:
        if [w["w"].lower() for w in words[i:i + len(seq)]] == seq:
            cap_words.append({"w": rep, "s": words[i]["s"], "e": words[i + len(seq) - 1]["e"]})
            i += len(seq); done = True; break
    if not done:
        cap_words.append(dict(words[i])); i += 1
segs, cur = [], []
for w in cap_words:
    cur.append(w)
    txt = " ".join(x["w"] for x in cur)
    if w["w"][-1] in ".,:?!" or len(cur) >= 3 or len(txt) > 16:
        segs.append(cur); cur = []
if cur:
    segs.append(cur)
for k, sg in enumerate(segs):
    sg_end = segs[k + 1][0]["s"] if k + 1 < len(segs) else TOTAL
    for w in sg:
        w["seg"] = k
    segs[k] = dict(words=sg, s=sg[0]["s"], e=min(sg_end, sg[-1]["e"] + 0.6))

_FP = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
if not os.path.exists(_FP):
    _FP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts", "Poppins-Bold.ttf")
FONT = ImageFont.truetype(_FP, 84)
_capcache = {}


def caption_img(k, active):
    key = (k, active)
    if key in _capcache:
        return _capcache[key]
    sg = segs[k]["words"]
    toks = [w["w"] for w in sg]
    space = FONT.getlength(" ")
    widths = [FONT.getlength(t) for t in toks]
    tw = sum(widths) + space * (len(toks) - 1)
    img = Image.new("RGBA", (int(tw) + 60, 150), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    x = 30
    for j, t in enumerate(toks):
        col = (255, 214, 64) if j == active else (255, 255, 255)
        d.text((x, 20), t, font=FONT, fill=col, stroke_width=9, stroke_fill=(29, 23, 32))
        x += widths[j] + space
    # leve sombra
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 110), (0, 0), img.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    out = Image.new("RGBA", (img.width, img.height + 8), (0, 0, 0, 0))
    out.alpha_composite(sh, (0, 8)); out.alpha_composite(img, (0, 0))
    if out.width > 1020:
        f = 1020 / out.width
        out = out.resize((1020, int(out.height * f)), Image.LANCZOS)
    _capcache[key] = out
    return out

# ---------- rasterização SVG ----------


def rsvg(svg, w, h):
    hsh = hashlib.md5((svg + f"{w}x{h}").encode()).hexdigest()
    p = f"cache/{hsh}.png"
    if not os.path.exists(p):
        p_ = f"{p}.{os.getpid()}.tmp"      # grava à parte e troca de uma vez: 2 processos não se atropelam
        subprocess.run(["rsvg-convert", "-w", str(w), "-h", str(h), "-o", p_], input=svg.encode(), check=True)
        os.replace(p_, p)
    return Image.open(p).convert("RGBA")


def full_svg(body, transparent=False):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{OW}" height="{OH}" viewBox="0 0 {OW} {OH}">'
            + ("" if transparent else "") + body + "</svg>")


PADX, PADY = 90, 60


def rsvg_mem(svg, w, h):
    """como rsvg(), sem gravar em disco (poses que mudam a cada quadro)"""
    import io
    p = subprocess.run(["rsvg-convert", "-w", str(w), "-h", str(h)], input=svg.encode(), stdout=subprocess.PIPE, check=True).stdout
    return Image.open(io.BytesIO(p)).convert("RGBA")


def sombreia(im):
    """cel shading + luz de recorte: sombra fria embaixo/direita, brilho quente em cima/esquerda (OpenCV, meia resolução)"""
    import cv2
    a = np.asarray(im)
    h, w = a.shape[:2]
    if a[:, :, 3].max() == 0:
        return im
    d = max(4, int(im.width / 40))
    al = a[:, :, 3].astype(np.float32) / 255.0
    q = cv2.resize(al, (max(1, w // 2), max(1, h // 2)), interpolation=cv2.INTER_AREA)
    mv = lambda dx, dy: cv2.warpAffine(q, np.float32([[1, 0, dx / 2], [0, 1, dy / 2]]), (q.shape[1], q.shape[0]))
    luz = cv2.GaussianBlur(np.clip(q - mv(d, d), 0, 1), (0, 0), max(.5, d * 0.2))
    som = cv2.GaussianBlur(np.clip(q - mv(-2 * d, -2 * d), 0, 1), (0, 0), max(.5, d * 0.4))
    luz = (cv2.resize(luz, (w, h)) * al * 0.22)[:, :, None]
    som = (cv2.resize(som, (w, h)) * al * 0.30)[:, :, None]
    rgb = a[:, :, :3].astype(np.float32) * (1 - 0.10 * np.linspace(0, 1, h, dtype=np.float32)[:, None, None])
    rgb = rgb * (1 - som) + np.float32([40, 30, 90]) * som + np.float32([255, 236, 200]) * luz
    return Image.fromarray(np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), a[:, :, 3]]), "RGBA")


def gradua(im):
    """luz de cena no cenário: brilho quente vindo de cima, sombra embaixo, névoa leve de profundidade"""
    import numpy as _np
    a = _np.asarray(im.convert("RGB")).astype(_np.float32)
    h, w = a.shape[:2]
    yy, xx = _np.mgrid[0:h, 0:w]
    luz = _np.exp(-(((xx - w * 0.25) / (w * 0.7)) ** 2 + ((yy - h * 0.05) / (h * 0.5)) ** 2))
    a = a * (0.86 + 0.22 * luz[:, :, None]) + _np.array([255, 220, 170]) * 0.08 * luz[:, :, None]
    nev = _np.clip((yy / h - 0.35) * 1.4, 0, 1) * _np.clip(1 - (yy / h - 0.55) * 3, 0, 1)
    a = a * (1 - 0.10 * nev[:, :, None]) + _np.array([230, 235, 245]) * 0.10 * nev[:, :, None]
    a = a * (1 - 0.18 * _np.clip(yy / h - 0.7, 0, 1)[:, :, None] * 3.3)
    return Image.fromarray(_np.clip(a, 0, 255).astype(_np.uint8)).convert("RGBA")


MX, MY = 150, 70      # sobra das camadas do cenário (para o parallax não mostrar borda)


def _com_alfa(im, f):
    al = im.split()[3]
    out = f(im).convert("RGBA")
    out.putalpha(al)
    return out


def camadas_de(sc):
    """camadas do cenário (bg33.Cen) rasterizadas sob demanda: [(img, profundidade, anim)], frente"""
    if "_cam" in sc:
        return sc["_cam"]
    w, h = OW + 2 * MX, OH + 2 * MY
    def rz(b, luz=True):
        im = rsvg(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{-MX} {-MY} {w} {h}">{b}</svg>', int(w * SC), int(h * SC))
        return _com_alfa(_com_alfa(im, gradua) if luz else im, lambda x: aplica_look(x, sc.get("look")))
    bg = sc["bg"]
    m = sc.get("main")
    fr = bg.frente if (m is None or m["a"]["s"] <= 2.0) else ""     # close: sem folhagem na frente
    sc["_cam"] = ([(rz(b), d, an) for b, d, an in bg.camadas if b], rz(fr) if fr else None)
    return sc["_cam"]


def actor_img(a, expr):
    kw = {k: a[k] for k in ("pose", "flip", "bandage", "medal") if k in a}
    body = character(a["kind"], expr, 0, 0, 1.0, **kw)
    s = a["s"] * SC
    vb = f"{-PADX} {-PADY} {300+2*PADX} {520+2*PADY}"
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{(300+2*PADX)*s:.0f}" height="{(520+2*PADY)*s:.0f}" viewBox="{vb}">{body}</svg>'
    im = sombreia(rsvg(svg, int((300 + 2 * PADX) * s), int((520 + 2 * PADY) * s)))
    if a.get("lying"):
        im = im.rotate(a.get("rot", 90), expand=True, resample=Image.BICUBIC)
    return im


_DYN = OrderedDict()


def actor_dyn(a, expr, p, blink=False, talk=0.0):
    key = (id(a), expr, MO.key_of(p), blink, talk)
    im = _DYN.get(key)
    if im is not None:
        _DYN.move_to_end(key)
        return im
    kw = {k: a[k] for k in ("flip", "bandage", "medal", "ghoul") if k in a}
    body = character(a["kind"], expr, 0, 0, 1.0, pose=p, blink=blink, talk=talk, **kw)
    s = a["s"] * SC
    vb = f"{-PADX} {-PADY} {300+2*PADX} {520+2*PADY}"
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{(300+2*PADX)*s:.0f}" height="{(520+2*PADY)*s:.0f}" viewBox="{vb}">{body}</svg>'
    im = sombreia(rsvg_mem(svg, int((300 + 2 * PADX) * s), int((520 + 2 * PADY) * s)))
    _DYN[key] = im
    if len(_DYN) > 40:
        _DYN.popitem(last=False)
    return im


OPEN = {"neutral", "smile", "surprised", "sad", "angry", "determined", "creepy", "cry", "evil",
        "piscadinha", "desconfiado", "entediado", "pensativo", "confuso", "apavorado", "gritando", "furioso", "envergonhado", "nojo", "convencido", "suplicante"}

GEST = {"smile": ["stand", "point", "open", "wave"], "happy": ["both_up", "wave", "open", "stand"],
        "surprised": ["scared", "stand", "head_hold"], "sad": ["stand", "head_hold", "shrug"],
        "angry": ["hips", "cross", "fist_up", "point"], "determined": ["fist_up", "hips", "point", "cross"],
        "neutral": ["stand", "think", "point", "shrug"], "creepy": ["stand", "open", "hips"], "cry": ["head_hold", "stand", "shrug"], "evil": ["cross", "point", "hips", "fist_up"],
        "apaixonado": ["open", "both_up", "stand"], "encantado": ["both_up", "open", "wave"], "rindo": ["open", "hips", "both_up"], "gargalhada": ["head_hold", "both_up", "open"],
        "piscadinha": ["point", "wave", "hips"], "desconfiado": ["cross", "think", "hips"], "entediado": ["cross", "stand", "shrug"], "pensativo": ["think", "stand", "cross"],
        "confuso": ["shrug", "think", "head_hold"], "tonto": ["head_hold", "open", "stand"], "apavorado": ["scared", "head_hold", "both_up"], "gritando": ["head_hold", "both_up", "scared"],
        "furioso": ["fist_up", "hips", "point", "both_up"], "envergonhado": ["stand", "think", "shrug"], "orgulhoso": ["hips", "cross", "fist_up"], "nojo": ["scared", "open", "stand"],
        "dormindo": ["stand"], "aliviado": ["stand", "open", "hips"], "convencido": ["cross", "hips", "point"], "suplicante": ["stand", "open", "think"]}


def pose_frames(a, pose):
    b = dict(a); b["pose"] = pose
    im = actor_img(b, b["expr"])
    bl = actor_img(b, "closed") if b["expr"] in OPEN else None
    return im, bl

# overlay papel + vinheta
ov = rsvg(f'<svg xmlns="http://www.w3.org/2000/svg" width="{OW}" height="{OH}"><defs>{PAPER_DEFS}</defs>'
          f'<rect width="{OW}" height="{OH}" filter="url(#paper)"/><rect width="{OW}" height="{OH}" fill="url(#vig)"/></svg>', OW, OH)


def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


LOOKS = {  # (multiplicador RGB, soma RGB, saturação) — muda o "clima" do vídeo inteiro
    "quente": ((1.06, 1.0, 0.90), (12, 4, -6), 1.05),
    "frio": ((0.92, 1.0, 1.08), (-6, 2, 14), 0.95),
    "pastel": ((0.92, 0.92, 0.92), (26, 24, 30), 0.80),
    "noir": ((1.0, 1.0, 1.0), (0, 0, 0), 0.25),
    "neon": ((1.04, 0.92, 1.10), (6, -4, 16), 1.30),
    "vintage": ((1.04, 0.98, 0.84), (14, 8, -4), 0.75),
    "vivo": ((1.0, 1.0, 1.0), (0, 0, 0), 1.25),
}


def aplica_look(im, look=None):
    look = look or LOOK
    if not look or look not in LOOKS:
        return im
    (mr, mg, mb), (ar, ag, ab), sat = LOOKS[look]
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    g = a.mean(axis=2, keepdims=True)
    a = g + (a - g) * sat
    a = a * np.array([mr, mg, mb]) + np.array([ar, ag, ab])
    out = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    return out


def prepare(sc):
    sc["cen"] = hasattr(sc["bg"], "camadas")
    sc["bg_img"] = None if sc["cen"] else aplica_look(gradua(rsvg(full_svg(sc["bg"]), CW, CH)), sc.get("look"))
    sc["fg_img"] = rsvg(full_svg(sc["fg"]), CW, CH) if sc.get("fg") else None
    acts = []
    for a in sc.get("actors", []):
        if "svg" in a:
            w, h = a["w"], a["h"]
            im = rsvg(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*SC:.0f}" height="{h*SC:.0f}" viewBox="0 0 {w} {h}">{a["svg"]}</svg>', int(w * SC), int(h * SC))
            acts.append(dict(a=a, im=im, blink=None, x=a["x"] * SC, y=a["y"] * SC, ph=random.random() * 6, blinks=[]))
            continue
        im = actor_img(a, a["expr"])
        blink = actor_img(a, "closed") if a["expr"] in OPEN else None
        if a.get("lying"):
            x, y = a["cx"] * SC - im.width / 2, a["cy"] * SC - im.height / 2
        else:
            x, y = (a["x"] - PADX * a["s"]) * SC, (a["y"] - PADY * a["s"]) * SC
        acts.append(dict(a=a, im=im, blink=blink, x=x, y=y, ph=random.random() * 6,
                         blinks=[random.uniform(0.6, 1.8)] + [random.uniform(2.2, 3.5)]))
    # ator principal = maior escala (personagem)
    chars_ = [ac for ac in acts if "svg" not in ac["a"]]
    sc["main"] = max(chars_, key=lambda ac: ac["a"]["s"]) if chars_ else None
    # agenda de poses (gestos) para cada personagem
    dur_ = sc["t1"] - sc["t0"]
    ws_ = [w["s"] - sc["t0"] for w in words if sc["t0"] <= w["s"] < sc["t1"]]
    rnd = random.Random(hash(sc["at"]) & 0xfff)
    for ac in chars_:
        a = ac["a"]
        if a.get("anim") in MO.CORPO:
            continue
        if a.get("lying") or a.get("pose") == "pray":
            continue
        if a.get("no_gesture"):      # sem gestos, mas respira, pisca e olha em volta
            if a.get("pose") != "pray":
                ac["keys"] = [(0.0, MO.resolve(a.get("pose") or "stand"))]
            continue
        if a.get("anim") in ("run_left", "run_right"):
            ac["run"] = True
            ac["keys"] = [(0.0, MO.resolve("stand"))]
            continue
        opts = GEST.get(a["expr"], ["stand"])
        if a.get("pose") not in (None, "stand"):
            seq = [a["pose"]]
        else:
            seq = opts[:]
            rnd.shuffle(seq)
            if seq[0] != "stand" and ac is not sc["main"]:
                seq.insert(0, "stand")
        times = [0.0]
        if ac is sc["main"]:
            last = 0.0
            for w in ws_:
                if w - last >= (1.3 if LEVE else 0.8) and w < dur_ - 0.45:   # gesto a cada palavra forte (regra de dinâmica)
                    times.append(w); last = w
        elif LEVE:                          # quem ouve também reage, a cada ~2 s, fora do compasso do principal
            t_ = rnd.uniform(0.7, 1.4)
            while t_ < dur_ - 0.4:
                times.append(t_); t_ += rnd.uniform(1.6, 2.4)
        elif dur_ > 1.6:
            times.append(dur_ * rnd.uniform(0.4, 0.6))
        ac["keys"] = [(t, MO.resolve(seq[i % len(seq)])) for i, t in enumerate(times)]
    # ações dirigidas: acoes=[("trecho da fala", dict(expr=, pose=, ir=x, dur=s, flip=))] — a cena dura e o personagem atua
    for ac in chars_:
        a = ac["a"]
        if not a.get("acoes"):
            continue
        keys = [(0.0, MO.resolve(a.get("pose") or "stand"))]
        ac["exprs"], ac["movs"], ac["flips"] = [(0.0, a["expr"])], [], [(0.0, a)]
        cx_ = a["x"] + 150 * a["s"] if "x" in a else 540
        for tr, o in sorted(((quando(sc, tr), o) for tr, o in a["acoes"]), key=lambda q: q[0]):
            if o.get("expr"):
                ac["exprs"].append((tr, o["expr"]))
            if "ir" in o:
                d_ = o.get("dur", max(0.5, abs(o["ir"] - cx_) / 520))
                ac["movs"].append((tr, d_, o["ir"] - cx_)); cx_ = o["ir"]
            if "flip" in o:
                b_ = dict(ac["flips"][-1][1]); b_["flip"] = o["flip"]; ac["flips"].append((tr, b_))
            if o.get("pose"):
                keys.append((tr, MO.resolve(o["pose"])))
        ac["keys"] = keys
    # entradas automáticas (pop / slide pelo lado / drop) com atraso escalonado
    for i, ac in enumerate(acts):
        a = ac["a"]
        if "enter" in a:
            ac["enter"] = a["enter"]
        elif LEVE:                          # ritmo leve: o personagem já está na cena (entrada só se pedir com enter=)
            ac["enter"] = None
        elif a.get("anim") in ("run_left", "run_right", "fall", "rise", "drift", "lower", "down") + MO.CORPO:
            ac["enter"] = None
        elif len(acts) == 1 or a.get("lying") or a.get("s", 1) > 2.0:
            ac["enter"] = "pop"
        else:
            cxa = ac["x"] + ac["im"].width / 2
            ac["enter"] = "slide_l" if cxa < CW * 0.4 else ("slide_r" if cxa > CW * 0.6 else "slide_up")
        ac["delay"] = (a["t_in"] * (sc["t1"] - sc["t0"])) if "t_in" in a else (0.04 + 0.07 * i)
        if a.get("expr2"):
            ac["im2"] = actor_img(a, a["expr2"])
        if ac["enter"] in ("slide_l", "slide_r") and "keys" in ac:
            ac["enter"] = "walk_l" if ac["enter"] == "slide_l" else "walk_r"
        ac["blinks"] = [random.uniform(0.5, 1.6)]
        while ac["blinks"][-1] < sc["t1"] - sc["t0"]:
            ac["blinks"].append(ac["blinks"][-1] + random.uniform(2.0, 3.6))
    # palavras dentro da cena (para "bounce" no ritmo da fala)
    sc["wstarts"] = [w["s"] - sc["t0"] for w in words if sc["t0"] <= w["s"] < sc["t1"]]
    sc["wspans"] = [(w["s"] - sc["t0"], w["e"] - sc["t0"]) for w in words if sc["t0"] <= w["s"] < sc["t1"]]
    # corte de batida: cenas longas ganham um segundo enquadramento no meio
    dur = sc["t1"] - sc["t0"]
    sc["beat"] = None
    sc["marcas"] = [(quando(sc, m[0]),) + tuple(m[1:]) for m in sc.get("camera", [])]
    if sc.get("beats", not LEVE) and dur > 2.3 and sc.get("cam") not in ("up", "down"):
        mids = [x for x in sc["wstarts"] if 0.9 < x < dur - 0.8]
        if mids:
            sc["beat"] = min(mids, key=lambda x: abs(x - dur / 2)) - 0.03
    # ponto de foco para o close (rosto do ator principal ou centro)
    m = sc["main"]
    if m is not None and not m["a"].get("lying"):
        sa = m["a"]["s"] * SC
        sc["focus"] = (m["x"] + (150 + PADX) * sa, m["y"] + (170 + PADY) * sa)
    elif m is not None:
        sc["focus"] = (m["x"] + m["im"].width / 2, m["y"] + m["im"].height / 2)
    else:
        sc["focus"] = (CW / 2, CH * 0.45)
    sc["acts"] = acts
    r = random.Random(hash(sc["at"]) & 0xffff)
    sc["parts"] = [dict(x=r.uniform(0, OW), y=r.uniform(0, OH), v=r.uniform(20, 70), sz=r.uniform(4, 11), ph=r.uniform(0, 6)) for _ in range(28)]


def particles(frame, sc, t):
    fx = sc.get("fx")
    if not fx:
        return
    d = ImageDraw.Draw(frame, "RGBA")
    for p in sc["parts"]:
        if fx == "embers":
            y = (p["y"] - t * p["v"] * 2.2) % OH
            x = p["x"] + math.sin(t * 1.5 + p["ph"]) * 20
            a = int(140 + 100 * math.sin(t * 4 + p["ph"]))
            d.ellipse([x - p["sz"] / 2, y - p["sz"] / 2, x + p["sz"] / 2, y + p["sz"] / 2], fill=(255, 150, 60, max(0, a)))
        elif fx == "dust":
            y = (p["y"] - t * p["v"] * 0.6) % OH
            x = (p["x"] + t * 15) % OW
            d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 240, 200, 90))
        elif fx == "snow":
            y = (p["y"] + t * p["v"] * 2.5) % OH
            x = (p["x"] + math.sin(t * 1.2 + p["ph"]) * 30) % OW
            r_ = p["sz"] * 0.8
            d.ellipse([x - r_, y - r_, x + r_, y + r_], fill=(255, 255, 255, 210))
        elif fx == "bubbles":
            y = (p["y"] - t * p["v"] * 2.0) % OH
            x = p["x"] + math.sin(t * 2 + p["ph"]) * 14
            r_ = p["sz"]
            d.ellipse([x - r_, y - r_, x + r_, y + r_], outline=(200, 235, 255, 170), width=3)
        elif fx == "rain":
            y = (p["y"] + t * 1400 + p["ph"] * 300) % OH
            x = (p["x"] - t * 80) % OW
            d.line([x, y, x - 10, y + 50], fill=(190, 210, 255, 150), width=3)
        elif fx == "revival":
            y = (p["y"] - t * p["v"] * 1.6) % OH
            x = p["x"] + math.sin(t * 2 + p["ph"]) * 30
            wv = abs(math.sin(t * 9 + p["ph"])) * p["sz"] * 1.6 + 3
            col = (120, 200, 255, 200)
            d.ellipse([x - wv - 2, y - p["sz"], x - 2, y + p["sz"] * 0.5], fill=col)
            d.ellipse([x + 2, y - p["sz"], x + wv + 2, y + p["sz"] * 0.5], fill=col)
        elif fx == "confetti":
            y = (p["y"] + t * p["v"] * 3.0) % OH
            x = (p["x"] + math.sin(t * 2.2 + p["ph"]) * 40) % OW
            ang = t * 5 + p["ph"]
            w_, h_ = p["sz"] * 1.6, p["sz"] * 0.8 * abs(math.cos(ang))
            col = [(229, 86, 107), (242, 201, 76), (90, 208, 122), (106, 208, 255), (200, 138, 232)][int(p["ph"] * 10) % 5]
            d.rectangle([x - w_, y - h_ - 1, x + w_, y + h_ + 1], fill=col + (230,))
        elif fx == "leaves":
            y = (p["y"] + t * p["v"] * 1.6) % OH
            x = (p["x"] + math.sin(t * 1.4 + p["ph"]) * 60 + t * 30) % OW
            r_ = p["sz"] * 1.4
            col = [(200, 134, 42), (180, 80, 40), (220, 170, 60)][int(p["ph"] * 10) % 3]
            d.ellipse([x - r_, y - r_ * 0.55, x + r_, y + r_ * 0.55], fill=col + (220,))
        elif fx == "fireflies":
            x = p["x"] + math.sin(t * 0.9 + p["ph"]) * 50
            y = p["y"] + math.cos(t * 0.7 + p["ph"] * 1.3) * 40
            tw = (math.sin(t * 4 + p["ph"] * 5) + 1) / 2
            r_ = 3 + 3 * tw
            d.ellipse([x - r_ * 4, y - r_ * 4, x + r_ * 4, y + r_ * 4], fill=(200, 255, 140, int(30 * tw)))
            d.ellipse([x - r_, y - r_, x + r_, y + r_], fill=(220, 255, 160, int(120 + 130 * tw)))
        elif fx == "stars":
            y = (p["y"] + t * p["v"] * 0.3) % OH
            tw = (math.sin(t * 5 + p["ph"] * 4) + 1) / 2
            r_ = 1.5 + 2.5 * tw
            d.ellipse([p["x"] - r_, y - r_, p["x"] + r_, y + r_], fill=(255, 255, 255, int(100 + 150 * tw)))
        elif fx == "speed":
            ang = p["ph"] * 1.05 + t * 0.2
            r1 = 420 + ((t * 1200 + p["v"] * 30) % 700)
            cx_, cy_ = OW / 2, OH * 0.45
            d.line([cx_ + math.cos(ang) * r1, cy_ + math.sin(ang) * r1, cx_ + math.cos(ang) * (r1 + 160), cy_ + math.sin(ang) * (r1 + 160)],
                   fill=(255, 255, 255, 120), width=5)
        elif fx in ("sparkle", "hearts"):
            y = (p["y"] - t * p["v"] * 0.8) % OH
            x = p["x"] + math.sin(t + p["ph"]) * 15
            tw = (math.sin(t * 3 + p["ph"] * 3) + 1) / 2
            s = p["sz"] * (0.6 + tw)
            col = (255, 230, 120, int(80 + 150 * tw)) if fx == "sparkle" else (240, 110, 130, int(80 + 150 * tw))
            d.polygon([(x, y - s * 1.8), (x + s * 0.45, y - s * 0.45), (x + s * 1.8, y), (x + s * 0.45, y + s * 0.45),
                       (x, y + s * 1.8), (x - s * 0.45, y + s * 0.45), (x - s * 1.8, y), (x - s * 0.45, y - s * 0.45)], fill=col)


def back_out(x):
    """ease-out com overshoot (efeito "pulo")"""
    x = max(0.0, min(1.0, x))
    c1 = 1.9
    return 1 + (c1 + 1) * (x - 1) ** 3 + c1 * (x - 1) ** 2


def scaled(im, sx, sy):
    w, h = max(1, int(im.width * sx)), max(1, int(im.height * sy))
    return im.resize((w, h), Image.BILINEAR)


def quick_blur(frame, amt):
    """desfoque rápido (transição): amt 0..1"""
    if amt <= 0.02:
        return frame
    small = frame.resize((OW // 8, OH // 8), Image.BILINEAR).filter(ImageFilter.GaussianBlur(1 + 3 * amt))
    big = small.resize((OW, OH), Image.BILINEAR)
    return Image.blend(frame, big, min(1.0, amt))


def impact_burst(frame, lt, cx=OW / 2, cy=OH * 0.45):
    if lt > 0.28:
        return
    k = lt / 0.28
    d = ImageDraw.Draw(frame, "RGBA")
    a = int(230 * (1 - k))
    for i in range(18):
        ang = i / 18 * 2 * math.pi + 0.2
        r1 = 260 + 500 * k
        r2 = r1 + 260
        d.line([cx + math.cos(ang) * r1, cy + math.sin(ang) * r1, cx + math.cos(ang) * r2, cy + math.sin(ang) * r2], fill=(255, 255, 255, a), width=10)


night_layer = Image.new("RGBA", (OW, OH), (30, 40, 110, 70))
blue_layer = Image.new("RGBA", (OW, OH), (40, 120, 255, 70))
red_layer = Image.new("RGBA", (OW, OH), (160, 20, 40, 60))


_SC_CACHE = {}


def _sombra_contato(w, h):
    k = (w // 8, h // 8)
    if k not in _SC_CACHE:
        im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
        ImageDraw.Draw(im).ellipse([20, 20, 20 + w, 20 + h], fill=(25, 15, 35, 95))
        _SC_CACHE[k] = im.filter(ImageFilter.GaussianBlur(max(4, h // 4)))
    return _SC_CACHE[k]


def _graos():
    import numpy as _np
    out = []
    for k in range(4):
        r = _np.random.default_rng(11 + k)
        v = (r.random((OH // 2, OW // 2)) - 0.5)
        a = _np.zeros((OH // 2, OW // 2, 4), _np.uint8)
        a[:, :, :3] = _np.where(v[:, :, None] > 0, 255, 0)
        a[:, :, 3] = (_np.abs(v) * 2 * 22).astype(_np.uint8)
        out.append(Image.fromarray(a, "RGBA").resize((OW, OH), Image.NEAREST))
    return out


GRAOS = _graos()


def chicote(fr, desloc, borrao):
    import numpy as _np, cv2 as _cv
    a = _np.asarray(fr.convert("RGB"))
    a = _np.roll(a, int(desloc), axis=1)
    if borrao > 2:
        a = _cv.blur(a, (int(borrao), 1))
    return Image.fromarray(a)


def chicote_v(fr, desloc, borrao):
    import numpy as _np, cv2 as _cv
    a = _np.asarray(fr.convert("RGB"))
    a = _np.roll(a, int(desloc), axis=0)
    if borrao > 2:
        a = _cv.blur(a, (1, int(borrao)))
    return Image.fromarray(a)


def zoom_trans(fr, p_):
    """zoom com borrão radial simples: p_ 0..1"""
    if p_ <= 0.01:
        return fr
    z = 1 + 0.45 * p_
    w, h = int(OW / z), int(OH / z)
    x0, y0 = (OW - w) // 2, (OH - h) // 2
    big = fr.crop((x0, y0, x0 + w, y0 + h)).resize((OW, OH), Image.BILINEAR)
    z2 = 1 + 0.25 * p_
    w2, h2 = int(OW / z2), int(OH / z2)
    mid = fr.crop(((OW - w2) // 2, (OH - h2) // 2, (OW - w2) // 2 + w2, (OH - h2) // 2 + h2)).resize((OW, OH), Image.BILINEAR)
    out = Image.blend(big, mid, 0.5)
    return quick_blur(out.convert("RGBA"), p_ * 0.6).convert("RGB")


def glitch_trans(fr, p_):
    import numpy as _np
    if p_ <= 0.02:
        return fr
    a = _np.asarray(fr.convert("RGB")).copy()
    sh = int(40 * p_)
    a[:, :, 0] = _np.roll(a[:, :, 0], sh, axis=1)
    a[:, :, 2] = _np.roll(a[:, :, 2], -sh, axis=1)
    r = random.Random(int(p_ * 1000))
    for _ in range(int(10 * p_)):
        y = r.randint(0, OH - 80); hh = r.randint(20, 80)
        a[y:y + hh] = _np.roll(a[y:y + hh], r.randint(-120, 120), axis=1)
    return Image.fromarray(a)


TRANS_AUTO = ["whip_h", "zoom", "whip_v", "whip_h", "glitch", "zoom", "whip_v"]


def trans_of(i):
    """transição na entrada da cena i (cena pode pedir com trans=...)"""
    sc = SCENES[i]
    if sc.get("trans"):
        return sc["trans"]
    if LEVE and not TRANS:
        return "cut"
    lst = TRANS or TRANS_AUTO
    return lst[(i * 5 + 3) % len(lst)] if i > 0 else "whip_h"


def aplica_trans(fr, kind, p_, saindo):
    """p_ 0..1 = intensidade; saindo = fim da cena anterior"""
    sgn = -1 if saindo else 1
    if kind == "whip_v":
        return chicote_v(fr, sgn * p_ * 600, p_ * 300)
    if kind == "zoom":
        return zoom_trans(fr, p_)
    if kind == "glitch":
        return glitch_trans(fr, p_)
    if kind == "flash":
        f2 = fr.convert("RGBA"); f2.alpha_composite(Image.new("RGBA", (OW, OH), (255, 255, 255, int(255 * p_)))); return f2.convert("RGB")
    if kind in ("cut", "fade"):
        return fr
    return chicote(fr, sgn * p_ * 420, p_ * 260)


def cola(base, im, x, y):
    """alpha_composite que aceita posição negativa (personagem saindo do quadro)"""
    x, y = int(x), int(y)
    sx, sy = max(0, -x), max(0, -y)
    if sx < im.width and sy < im.height and x < base.width and y < base.height:
        base.alpha_composite(im, (max(0, x), max(0, y)), (sx, sy))


def camera(sc, lt, u, dur):
    # câmera
    cam = sc.get("cam", "in")
    cx, cy = CW / 2, CH / 2
    if sc.get("marcas"):
        # câmera dirigida: camera=[("trecho", zoom, x, y[, duração])] — desliza entre os enquadramentos, sem cortar
        m0 = sc["marcas"][0]
        z, cx, cy = m0[1], m0[2] * SC, m0[3] * SC
        for m in sc["marcas"][1:]:
            k = ease((lt - m[0]) / (m[4] if len(m) > 4 else 0.9))
            z, cx, cy = z + (m[1] - z) * k, cx + (m[2] * SC - cx) * k, cy + (m[3] * SC - cy) * k
        return z + 0.03 * ease(u), cx, cy
    if LEVE and cam in ("punch", "zoom_out_fast"):
        cam = "in"
    if cam == "in":
        z = 1.0 + 0.10 * ease(u)
    elif cam == "out":
        z = 1.12 - 0.12 * ease(u)
    elif cam == "punch":
        z = 1.0 + 0.16 * (1 - ease(lt / 0.35)) + 0.05 * u
    elif cam in ("pan_l", "pan_r"):
        z = 1.2
        span = (CW - CW / z) / 2
        k = ease(u)
        cx = CW / 2 + (span * (1 - 2 * k) if cam == "pan_l" else span * (2 * k - 1)) * 0.95
    elif cam == "dolly":
        z = 1.0 + 0.24 * ease(u)
        cx = CW / 2 + CW * 0.03 * math.sin(u * math.pi)
    elif cam == "zoom_out_fast":
        z = 1.0 + 0.30 * (1 - ease(lt / 0.5))
    elif cam == "orbit":
        z = 1.14
        cx = CW / 2 + (CW - CW / z) / 2 * 0.6 * math.sin(u * math.pi * 1.2 - 0.6)
        cy = CH / 2 + (CH - CH / z) / 2 * 0.5 * math.cos(u * math.pi * 1.2)
    elif cam in ("up", "down"):
        z = 1.18
        span = (CH - CH / z) / 2
        k = ease(u)
        cy = CH / 2 + (span * (1 - 2 * k) if cam == "up" else span * (2 * k - 1)) * 0.95
    else:
        z = 1.0
    beat = sc.get("beat")
    if beat is not None and lt >= beat:
        # segundo enquadramento: câmera desliza suave até o close (sem corte seco)
        ub = (lt - beat) / max(dur - beat, 0.01)
        z1 = 1.30 + 0.05 * ease(ub)
        fx_, fy_ = sc["focus"]
        fy_ = min(fy_ + CH * 0.08, CH)
        kb = ease((lt - beat) / 0.55)
        z = z + (z1 - z) * kb
        cx = cx + (fx_ - cx) * kb
        cy = cy + (fy_ - cy) * kb
    return z, cx, cy


def render_frame(sc, t, leg=True):
    lt = t - sc["t0"]
    dur = sc["t1"] - sc["t0"]
    u = lt / max(dur, 0.01)
    cam_z, cam_x, cam_y = camera(sc, lt, u, dur)
    if sc["cen"]:
        cams, frente = camadas_de(sc)
        base = Image.new("RGBA", (CW, CH), (0, 0, 0, 255))
        for im_, d_, an_ in cams:
            ox = (cam_x - CW / 2 + 26 * SC * math.sin(t * 0.8)) * (1 - d_)
            oy = (cam_y - CH / 2) * (1 - d_) * 0.5
            if an_ == "nuvem":
                ox += 16 * SC * lt
            elif an_ == "balanco":
                oy += 14 * SC * math.sin(t * 1.5)
            ox = max(-MX * SC, min(MX * SC, ox)); oy = max(-MY * SC, min(MY * SC, oy))
            sx0, sy0 = int(MX * SC - ox), int(MY * SC - oy)
            base.alpha_composite(im_, (0, 0), (sx0, sy0, sx0 + CW, sy0 + CH))
    else:
        base = sc["bg_img"].copy()
    for ac in sc["acts"]:
        a = ac["a"]
        dx = dy = 0.0
        anim = a.get("anim")
        if anim == "run_left":
            dx = -420 * SC * ease(u)
            dy = -abs(math.sin(lt * 9)) * 18 * SC
        elif anim == "run_right":
            dx = 380 * SC * ease(u)
            dy = -abs(math.sin(lt * 9)) * 18 * SC
        elif anim == "down":
            dy = 380 * SC * ease(u)
        elif anim == "lower":
            dy = 520 * SC * u
        elif anim == "rise":
            dy = -a.get("dist", 320) * SC * ease(u)
        elif anim == "fall":
            dy = a.get("dist", 700) * SC * u
            dx = math.sin(lt * 3 + ac["ph"]) * 40 * SC
        elif anim == "drift":
            dx = a.get("dist", 500) * SC * u
            dy = -a.get("dist", 500) * 0.35 * SC * u
        elif anim == "float":
            dy = math.sin(lt * 1.6 + ac["ph"]) * 18 * SC
        elif anim == "still":
            dy = 0
        elif anim == "shiver":
            dx = math.sin(lt * 60) * 6 * SC
        elif anim == "lunge":
            k = ease(min(1, max(0, (lt - 0.3) / 0.25)))
            dx = a.get("dist", -300) * SC * k
            dy = -40 * SC * math.sin(math.pi * k)
        else:
            dy = math.sin(lt * 2.4 + ac["ph"]) * 5 * SC   # respiração
        im = ac["im"]
        blink_im = ac["blink"]
        giro_ = 0.0
        if "fn" in a:                       # B(): animal/objeto redesenhado a cada quadro
            w_, h_ = a["w"], a["h"]
            im = ac["im"] = sombreia(rsvg_mem(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w_*SC:.0f}" height="{h_*SC:.0f}" viewBox="0 0 {w_} {h_}"><g transform="translate({w_/2},{h_/2})">{a["fn"](lt)}</g></svg>', int(w_ * SC), int(h_ * SC)))
        pose_bounce = 0.0
        if "keys" in ac and len(ac["keys"]) > 1 and not a.get("lying"):
            tk_ = max((tq for tq, _ in ac["keys"] if tq <= lt), default=0.0)
            dk = lt - tk_
            if tk_ > 0 and 0 <= dk < 0.26:
                pose_bounce = 0.045 * math.sin(math.pi * dk / 0.26) * (1 if dk > 0.07 else -0.6)
        blinking = any(bb <= lt < bb + 0.12 for bb in ac["blinks"])
        en = ac.get("enter")
        walk_w = 0.0; walk_ph = 0.0; walk_dx = 0.0
        if en in ("walk_l", "walk_r"):
            WT = 0.85
            te = (lt - ac["delay"]) / WT
            if te <= 0:
                continue
            if te < 1:
                side = -1 if en == "walk_l" else 1
                dist = (ac["x"] + ac["im"].width + 30) if side < 0 else (CW - ac["x"] + 30)
                e = 1 - (1 - te) ** 2.2
                walk_dx = side * dist * (1 - e)
                walk_w = min(1.0, (1 - te) * 2.2)
                walk_ph = te * WT * 2 * math.pi * 2.2
                dy -= abs(math.sin(walk_ph)) * 12 * SC * walk_w
        if "keys" in ac:
            lq = math.floor(lt / MO.STEP) * MO.STEP
            p = MO.pose_at(ac["keys"], lq, ac["ph"])
            if ac.get("run"):
                p = MO.walk_mix(p, 1.0, lq * 2 * math.pi * 3.2, run=True)
                dy = -abs(math.sin(lq * 2 * math.pi * 3.2)) * 18 * SC
            elif walk_w > 0:
                p = MO.walk_mix(p, walk_w, math.floor(walk_ph / 0.55) * 0.55)
            p = MO.quant(p)
            expr = a["expr"]
            if "exprs" in ac:
                expr = [e_ for t_, e_ in ac["exprs"] if t_ <= lt][-1]
                a = [q_ for t_, q_ in ac["flips"] if t_ <= lt][-1]
                for t_, d_, dist_ in ac["movs"]:
                    k_ = (lt - t_) / d_
                    dx += dist_ * SC * ease(k_)
                    if 0 < k_ < 1:          # anda até o lugar, com passos de verdade
                        w_ = min(1.0, 5 * k_, 5 * (1 - k_)); f_ = (lt - t_) * 2 * math.pi * 1.7
                        p = MO.quant(MO.walk_mix(p, w_, f_)); dy -= abs(math.sin(f_)) * 9 * SC * w_
            if a.get("expr2") and sc.get("beat") and lt >= sc["beat"]:
                expr = a["expr2"]
            tk = 0.0
            if ac is sc.get("main") and a.get("talk", True) and expr not in ("closed", "pray", "dormindo", "gritando") and walk_w == 0:
                tk = MO.talk_k(sc["wspans"], lq)
            im = ac["im"] = actor_dyn(a, expr, p, blinking and expr in OPEN, tk)
        else:
            if "im2" in ac and sc.get("beat") and lt >= sc["beat"]:
                im = ac["im2"]
            elif blink_im is not None and blinking:
                im = blink_im
        if anim in MO.CORPO and "svg" not in a:
            p, giro_, dx, dy = MO.corpo(anim, lt, ac["ph"], a.get("ang", 0))
            vx_, vy_ = a.get("vel", (0, 0))          # deslocamento em px/s
            dx, dy = (dx + vx_ * lt) * SC, (dy + vy_ * lt) * SC
            tk = MO.talk_k(sc["wspans"], lt) if ac is sc.get("main") and a["expr"] not in ("closed", "pray", "dormindo", "gritando") else 0.0
            im = actor_dyn(a, a["expr"], MO.quant(p), blinking and a["expr"] in OPEN, tk)
            if abs(giro_) > 0.5:
                w0, h0 = im.width, im.height
                im = im.rotate(-giro_, expand=True, resample=Image.BICUBIC)
                dx -= (im.width - w0) / 2; dy -= (im.height - h0) / 2
        x, y = ac["x"] + dx + walk_dx, ac["y"] + dy
        # entrada
        te = (lt - ac["delay"]) / 0.32
        if en and en not in ("walk_l", "walk_r") and te < 1:
            if te <= 0:
                continue
            e = back_out(te)
            if en == "pop":
                sx_ = sy_ = max(0.05, e)
                w0, h0 = im.width, im.height
                im = scaled(im, sx_, sy_)
                x += (w0 - im.width) / 2
                y += (h0 - im.height) * (0.5 if a.get("lying") or "svg" in a else 1.0)
            elif en == "slide_l":
                x -= (1 - e) * 900 * SC
            elif en == "slide_r":
                x += (1 - e) * 900 * SC
            elif en == "slide_up":
                y += (1 - e) * 1100 * SC
            elif en == "drop":
                y -= (1 - e) * 1400 * SC
        elif abs(pose_bounce) > 0.004:
            w0, h0 = im.width, im.height
            im = scaled(im, 1 - pose_bounce * 0.45, 1 + pose_bounce)
            x += (w0 - im.width) / 2
            y += h0 - im.height
        # "bounce" no ritmo das palavras (ator principal)
        elif ac is sc.get("main") and not a.get("lying") and not LEVE:
            sq = 0.0
            for wsx in sc["wstarts"]:
                k = lt - wsx
                if 0 <= k < 0.16:
                    sq = 0.02 * (1 - k / 0.16)
            if sq > 0.004:
                w0, h0 = im.width, im.height
                im = scaled(im, 1 - sq * 0.6, 1 + sq)
                x += (w0 - im.width) / 2
                y += h0 - im.height
        # rastro de movimento em ações rápidas
        if anim in ("run_left", "run_right", "fall", "down"):
            vx = {"run_left": -1, "run_right": 1}.get(anim, 0)
            vy = 1 if anim in ("fall", "down") else 0
            ghost = im.copy()
            ghost.putalpha(ghost.split()[3].point(lambda p: p * 0.28))
            for g in (2, 1):
                cola(base, ghost, x - vx * g * 40 * SC, y - vy * g * 40 * SC)
        if "svg" not in a and not a.get("lying") and anim not in ("float", "fall", "rise", "drift", "flutua", "panico", "cai", "gira"):
            sw_ = 150 * a["s"] * SC
            fx_ = x + im.width / 2
            fy_ = ac["y"] + (PADY + 438) * a["s"] * SC
            if fy_ < CH:
                sh_ = _sombra_contato(int(sw_ * 2), int(sw_ * 0.32))
                base.alpha_composite(sh_, (int(fx_ - sh_.width / 2), int(fy_ - sh_.height / 2)))
        cola(base, im, x, y)
    if sc["cen"] and frente is not None:
        ox = (cam_x - CW / 2 + 26 * SC * math.sin(t * 0.8)) * -0.3
        ox = max(-MX * SC, min(MX * SC, ox)); sx0, sy0 = int(MX * SC - ox), int(MY * SC)
        base.alpha_composite(frente, (0, 0), (sx0, sy0, sx0 + CW, sy0 + CH))
    if sc["fg_img"] is not None:
        tf = (lt - sc.get("fg_delay", 0.05)) / 0.3
        if tf < 1 and sc.get("fg_enter", True):
            if tf > 0 or False:
                e = back_out(tf)
                fim = scaled(sc["fg_img"], max(0.05, e), max(0.05, e))
                fx_, fy_ = sc["focus_fg"] if "focus_fg" in sc else (CW / 2, CH * 0.47)
                base.alpha_composite(fim, (int(fx_ - fim.width * fx_ / CW), int(fy_ - fim.height * fy_ / CH)))
        else:
            if sc.get("fg_float", True):
                base.alpha_composite(sc["fg_img"], (0, int(math.sin(lt * 2.6) * 5 * SC)))
            else:
                base.alpha_composite(sc["fg_img"])
    z, cx, cy = cam_z, cam_x, cam_y
    vw, vh = CW / z, CH / z
    # mostra 1/1.0 do canvas em z=1 (canvas inteiro); zoom recorta
    sx = sy = 0.0
    sx += SC * 7 * (math.sin(t * 1.31) * .6 + math.sin(t * 0.73 + 1.3) * .4)
    sy += SC * 7 * (math.sin(t * 1.17 + 2.1) * .6 + math.sin(t * 0.59 + .4) * .4)
    if sc.get("shake") and lt < 0.6:
        amp = 16 * SC * (1 - lt / 0.6)
        sx += random.uniform(-amp, amp); sy += random.uniform(-amp, amp)
    x0 = min(max(cx - vw / 2 + sx, 0), CW - vw)
    y0 = min(max(cy - vh / 2 + sy, 0), CH - vh)
    frame = base.crop((int(x0), int(y0), int(x0 + vw), int(y0 + vh))).resize((OW, OH), Image.BILINEAR)
    tint = sc.get("tint")
    if tint == "night":
        frame.alpha_composite(night_layer)
    elif tint == "blue":
        frame.alpha_composite(blue_layer)
    elif tint == "red":
        frame.alpha_composite(red_layer)
    elif tint == "sepia":
        g = ImageEnhance.Color(frame.convert("RGB")).enhance(0.2).convert("RGBA")
        g.alpha_composite(Image.new("RGBA", (OW, OH), (150, 100, 40, 60)))
        frame = g
    elif tint == "gray":
        g = ImageEnhance.Color(frame.convert("RGB")).enhance(0.35).convert("RGBA")
        frame = g
    if sc.get("glow"):
        if "glow_img" not in sc:
            gl = Image.new("RGBA", (OW, OH), (0, 0, 0, 0))
            dd = ImageDraw.Draw(gl)
            dd.ellipse([OW / 2 - 500, 500, OW / 2 + 500, 1500], fill=(255, 220, 140, 70))
            sc["glow_img"] = gl.filter(ImageFilter.GaussianBlur(120))
        frame.alpha_composite(sc["glow_img"])
    # transição: desfoque rápido no início da cena e na batida
    gi = GRAOS[int(t * FPS) % 4]
    frame.alpha_composite(gi)
    if sc.get("shake"):
        impact_burst(frame, lt)
    particles(frame, sc, lt)
    frame.alpha_composite(ov)
    if sc.get("flash") and lt < 0.3:
        frame.alpha_composite(Image.new("RGBA", (OW, OH), (255, 255, 255, int(255 * (1 - lt / 0.3)))))
    if leg:
        desenha_legenda(frame, t)
    return frame


def desenha_legenda(frame, t):
    for k, sg in enumerate(segs):
        if sg["s"] <= t < sg["e"]:
            act = 0
            for j, w in enumerate(sg["words"]):
                if t >= w["s"]:
                    act = j
            ci = caption_img(k, act)
            # pop-in
            pop = ease((t - sg["s"]) / 0.08)
            if pop < 1:
                ci = ci.resize((max(1, int(ci.width * (0.85 + 0.15 * pop))), max(1, int(ci.height * (0.85 + 0.15 * pop)))))
            frame.alpha_composite(ci, (int(OW / 2 - ci.width / 2), int(1590 - ci.height / 2)))
            break
    # marca d'água discreta
    return frame


# ---------- som automático (25/12/2026): cada bicho, movimento, expressão e clima tem o seu
SOM_BICHO = dict(dog="latido", cat="miado", cow="mugido", chicken="galo", trex="rugido", sperm_whale="baleia", car_p="motor", bus="buzina", flying_car="motor", fish="bolhas", shrimp="bolhas", turtle="bolhas",
                 butterfly="sininhos", fox="pizz", rabbit="mola", mouse_mammal="pizz")
SOM_ANIM = dict(corre="passos", run_left="passos", run_right="passos", danca="marimba", pula="mola", cai="queda", gira="queda", flutua="harpa", panico="tontura")
SOM_EXPR = dict(apaixonado="harpa", encantado="magia", rindo="risadinha", gargalhada="risadinha", piscadinha="triangulo", desconfiado="duvida", pensativo="duvida", confuso="duvida", tonto="tontura", apavorado="susto",
                gritando="susto", furioso="timpano", envergonhado="pizz", orgulhoso="fanfarra", nojo="fracasso", dormindo="ronco", aliviado="sininhos", convencido="marimba", suplicante="pizz", cry="fracasso")
SOM_FX = dict(rain="chuva", snow="vento", confetti="aplauso", hearts="harpa", stars="magia", sparkle="sininhos", speed="whoosh", embers="fogo", leaves="vento")


def sfx_auto():
    """no máx. 3 por cena; nunca por cima de um efeito escolhido na cena; sem repetir o mesmo som em menos de 2,5 s.
    Cena com auto_sfx=False desliga. (nome, tempo, volume, duração máxima)"""
    ev, ult = [], {}
    for sc in SCENES:
        if sc.get("auto_sfx") is False:
            continue
        t0, d = sc["t0"], sc["t1"] - sc["t0"]
        usados = {n for n, _, _ in sc.get("sfx", [])}
        c = []
        for a in sc.get("actors", []):
            if "fn" in a:
                c += [(SOM_BICHO[n], .12, .30) for n in a["fn"].__code__.co_names if n in SOM_BICHO]
            elif a.get("anim") in SOM_ANIM:
                c.append((SOM_ANIM[a["anim"]], .05, .22))
            if a.get("expr") in SOM_EXPR:
                c.append((SOM_EXPR[a["expr"]], min(.35, d * .25), .20))
            if a.get("expr2") in SOM_EXPR:
                c.append((SOM_EXPR[a["expr2"]], d * .5, .20))
        if sc.get("fx") in SOM_FX:
            c.append((SOM_FX[sc["fx"]], 0, .13))
        n = 0
        for nome, off, vol in c:
            t = t0 + off
            if n >= (1 if LEVE else 3) or nome in usados or t - ult.get(nome, -9) < 2.5:
                continue
            ev.append((nome, t + n * .12, vol, max(.5, d - off + .25))); ult[nome] = t; usados.add(nome); n += 1
    return ev


def sfx_events():
    ev = []
    for i, sc in enumerate(SCENES):
        t0 = sc["t0"]
        if i > 0 and not sc.get("no_whoosh"):
            tk = trans_of(i)
            if not (LEVE and tk in ("cut", "fade")):
                ev.append(({"glitch": "glitch", "zoom": "swoosh_down"}.get(tk, "whoosh"), t0 - 0.12, 0.22))
        if sc.get("beat") is not None:
            ev.append(("whoosh", t0 + sc["beat"] - 0.08, 0.14))
        for ac in sc["acts"]:
            if ac.get("enter") == "pop" and "t_in" in ac["a"]:
                ev.append(("pop", t0 + ac["delay"], 0.35))
            elif ac.get("enter") == "pop" and ac is sc.get("main"):
                ev.append(("pop", t0 + ac["delay"], 0.18))
        if sc.get("shake"):
            ev.append(("impact", t0, 0.55))
        if sc.get("flash"):
            ev.append(("boom", t0, 0.6))
        for name, off, vol in sc.get("sfx", []):
            ev.append((name, t0 + off, vol))
    return ev + sfx_auto()


_ULT = []


def _quadro(f):
    """um quadro final (rgb24), independente dos outros: roda em paralelo"""
    t = f / FPS
    random.seed(f)
    si = max([i for i, q in enumerate(SCENES) if q["t0"] <= t], default=0)
    if si not in _ULT:                       # guarda só as camadas das 2 últimas cenas
        _ULT.append(si)
        if len(_ULT) > 2:
            SCENES[_ULT.pop(0)].pop("_cam", None)
    fr = render_frame(SCENES[si], t, leg=False).convert("RGB")
    WT = 0.2
    sc_ = SCENES[si]
    fade_ = lambda i: i < len(SCENES) and trans_of(i) == "fade"
    if si > 0 and fade_(si) and t < sc_["t0"] + 0.5:      # fusão suave: muda de lugar ou de tempo
        ant = render_frame(SCENES[si - 1], t, leg=False).convert("RGB")
        fr = Image.blend(ant, fr, ease((t - sc_["t0"]) / 0.5))
    elif fade_(si + 1) and t > sc_["t1"] - WT:
        pass
    elif si + 1 < len(SCENES) and t > sc_["t1"] - WT:
        p_ = ((t - (sc_["t1"] - WT)) / WT) ** 3
        fr = aplica_trans(fr, trans_of(si + 1), p_, True)
    elif si > 0 and t < sc_["t0"] + WT:
        p_ = (1 - (t - sc_["t0"]) / WT) ** 3
        fr = aplica_trans(fr, trans_of(si), p_, False)
    fr = fr.convert("RGBA"); desenha_legenda(fr, t)
    return fr.convert("RGB").tobytes()


def main():
    random.seed(7)
    for sc in SCENES:
        prepare(sc)
    if "--sfx" in sys.argv:
        import numpy as np
        from sfx import make, save, SR
        out = np.zeros(int((TOTAL + 2) * SR), np.float32)
        cache = {}
        evs = sfx_events()
        rv = random.Random(5)
        for name, t, vol, *mx in evs:
            x = cache.setdefault(name, make(name))
            k = rv.uniform(0.94, 1.07)                     # leve variação de tom: o mesmo efeito nunca soa idêntico
            x = np.interp(np.arange(0, len(x) - 1, k), np.arange(len(x)), x).astype(np.float32)
            if mx and len(x) > mx[0] * SR:                 # não invade a próxima cena
                x = x[:int(mx[0] * SR)]; f_ = min(len(x), int(.15 * SR)); x[-f_:] *= np.linspace(1, 0, f_)
            i0 = max(0, int(t * SR))
            seg = x[: len(out) - i0] * vol
            out[i0:i0 + len(seg)] += seg
        import json
        json.dump([(sc["t0"], sc["musica"]) for sc in SCENES if sc.get("musica")], open("audio/musicas.json", "w"))
        save(np.clip(out, -1, 1), "audio/sfx.wav")
        print("sfx ok", len(evs), "efeitos,", len({e[0] for e in evs}), "tipos")
        return
    if PREVIEW:
        os.makedirs("preview", exist_ok=True)
        for i, sc in enumerate(SCENES):
            for j, u_ in enumerate((0.05, 0.35, 0.65, 0.95) if LEVE else (0.6,)):      # cena longa: 4 momentos
                t = sc["t0"] + (sc["t1"] - sc["t0"]) * u_
                render_frame(sc, t).convert("RGB").resize((360, 640)).save(f"preview/{i:02d}{'abcd'[j] if LEVE else ''}.jpg", quality=85)
            sc.pop("_cam", None)
        print("preview ok")
        return
    n = int(TOTAL * FPS)
    for arg in sys.argv:
        if arg.startswith("--demo="):
            n = int(float(arg.split("=")[1]) * FPS)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                           "-i", "audio/mix.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", os.environ.get("OUT", "out/video.mp4")], stdin=subprocess.PIPE)
    import multiprocessing as mp
    with mp.get_context("fork").Pool(max(1, min(4, os.cpu_count() or 1)), maxtasksperchild=25) as pool:
        for f, b in enumerate(pool.imap(_quadro, range(n), chunksize=12)):
            ff.stdin.write(b)
            if f % 300 == 0:
                print(f"{f}/{n}", flush=True)
    ff.stdin.close(); ff.wait()
    print("done")


if __name__ == "__main__":
    main()
