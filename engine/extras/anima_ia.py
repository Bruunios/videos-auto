"""Animação estilo 2 (ilustração IA + câmera/parallax/efeitos nossos).
Uso: python3 anima_ia.py cenas.py voice.wav words.json saida.mp4 [trilha.mp3]
cenas.py define CENAS = [dict(img, t0, t1, cam=[(t_rel, cx, cy, zoom), ...], par=0.05, txt=[(t, linhas, y, cor)],
fx=[...], sfx=[(t, nome, ganho)], shake=[t,...], flash=[t,...])]  (cx, cy normalizados 0..1)."""
import importlib.util
import json
import math
import os
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 28
AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get("REPO", "/home/claude/videos-auto")
FONTE = f"{REPO}/engine/fonts/Poppins-Bold.ttf"
FONTE_BLACK = FONTE
CACHE = "cache_ia"
os.makedirs(CACHE, exist_ok=True)


def ease(x):
    x = min(1, max(0, x))
    return x * x * (3 - 2 * x)


def ease_out(x):
    x = min(1, max(0, x))
    return 1 - (1 - x) ** 3


# ------------------------------------------------------------------ camadas (fundo + recorte do personagem)
def camadas(path):
    base = os.path.join(CACHE, os.path.basename(path).rsplit(".", 1)[0])
    if os.path.exists(base + "_fg.png"):
        return (cv2.imread(base + "_bg.jpg"), cv2.imread(base + "_fg.png", cv2.IMREAD_UNCHANGED))
    im = Image.open(path).convert("RGB")
    s = max(W * 1.0 / im.width, H * 1.0 / im.height) * 1.12          # folga para a câmera andar
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    rgb = np.asarray(im)[:, :, ::-1].copy()
    from rembg import remove, new_session
    sess = new_session("isnet-general-use")
    cut = np.asarray(remove(im, session=sess))
    a = cut[:, :, 3]
    if a.mean() / 255 > 0.55 or a.mean() / 255 < 0.01:                 # recorte ruim: sem parallax
        a = np.zeros_like(a)
    a = cv2.GaussianBlur(a, (5, 5), 0)
    fg = np.dstack([rgb, a])
    # fundo: tapa o buraco do personagem (inpaint em resolução menor)
    m = cv2.dilate((a > 40).astype(np.uint8) * 255, np.ones((25, 25), np.uint8))
    sm = 0.35
    small = cv2.resize(rgb, None, fx=sm, fy=sm)
    msm = cv2.resize(m, (small.shape[1], small.shape[0]))
    inp = cv2.inpaint(small, msm, 9, cv2.INPAINT_TELEA)
    inp = cv2.resize(inp, (rgb.shape[1], rgb.shape[0]))
    mm = (cv2.GaussianBlur(m, (31, 31), 0) / 255.0)[:, :, None]
    bg = (rgb * (1 - mm) + inp * mm).astype(np.uint8)
    cv2.imwrite(base + "_bg.jpg", bg, [cv2.IMWRITE_JPEG_QUALITY, 95])
    cv2.imwrite(base + "_fg.png", fg)
    return bg, fg


def warp(img, cx, cy, z, dx=0, dy=0, rot=0):
    """leva o ponto (cx, cy) da imagem (pixels) ao centro da tela com zoom z"""
    s = z * max(W / img.shape[1], H / img.shape[0]) / 1.12 * 1.12
    M = cv2.getRotationMatrix2D((cx, cy), rot, s)
    M[0, 2] += W / 2 - cx + dx
    M[1, 2] += H / 2 - cy + dy
    flags = cv2.INTER_LINEAR
    if img.shape[2] == 4:
        return cv2.warpAffine(img, M, (W, H), flags=flags, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    return cv2.warpAffine(img, M, (W, H), flags=flags, borderMode=cv2.BORDER_REFLECT)


# ------------------------------------------------------------------ texto grande
_txt = {}


def texto(linhas, cor=(255, 214, 64), corpo=118):
    k = (tuple(linhas), cor, corpo)
    if k in _txt:
        return _txt[k]
    f = ImageFont.truetype(FONTE_BLACK, corpo)
    hs = [f.getbbox(l) for l in linhas]
    w = max(b[2] - b[0] for b in hs) + 80
    h = sum(b[3] - b[1] for b in hs) + 40 * len(linhas) + 60
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    y = 30
    for i, (l, b) in enumerate(zip(linhas, hs)):
        lw = b[2] - b[0]
        c = cor if i == len(linhas) - 1 else (255, 255, 255)
        x = (w - lw) / 2 - b[0]
        for ox, oy in ((8, 10),):
            d.text((x + ox, y - b[1] + oy), l, font=f, fill=(0, 0, 0, 150))
        d.text((x, y - b[1]), l, font=f, fill=c + (255,), stroke_width=12, stroke_fill=(15, 12, 20, 255))
        y += b[3] - b[1] + 40
    arr = np.asarray(im)[:, :, [2, 1, 0, 3]].copy()
    _txt[k] = arr
    return arr


def cola(dst, src, x, y, esc=1.0, alpha=1.0):
    if esc != 1.0:
        src = cv2.resize(src, None, fx=esc, fy=esc, interpolation=cv2.INTER_LINEAR)
    h, w = src.shape[:2]
    x0, y0 = int(x - w / 2), int(y - h / 2)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xa >= xb or ya >= yb:
        return
    s = src[ya - y0:yb - y0, xa - x0:xb - x0]
    a = s[:, :, 3:4] / 255.0 * alpha
    dst[ya:yb, xa:xb] = (dst[ya:yb, xa:xb] * (1 - a) + s[:, :, :3] * a).astype(np.uint8)


# ------------------------------------------------------------------ efeitos
VIG = None


def vinheta():
    global VIG
    if VIG is None:
        yy, xx = np.mgrid[0:H, 0:W]
        r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.45) / (H * 0.62)) ** 2)
        VIG = (1 - 0.42 * np.clip(r - 0.55, 0, 1) ** 1.4)[:, :, None].astype(np.float32)
    return VIG


rng = np.random.default_rng(3)
PART = rng.random((70, 4))


def particulas(fr, t, tipo):
    for i, (px, py, ps, ph) in enumerate(PART):
        if tipo == "poeira":
            x = (px * W + 25 * math.sin(t * 0.7 + ph * 6)) % W
            y = (py * H - t * (20 + 30 * ps)) % H
            cv2.circle(fr, (int(x), int(y)), int(2 + 3 * ps), (235, 240, 255), -1, cv2.LINE_AA)
        elif tipo == "brilho":
            a = 0.5 + 0.5 * math.sin(t * 5 + ph * 9)
            if a > 0.75 and i % 2 == 0:
                x, y = int(px * W), int(py * H * 0.7)
                L = int(10 + 18 * ps * a)
                cv2.line(fr, (x - L, y), (x + L, y), (220, 250, 255), 3, cv2.LINE_AA)
                cv2.line(fr, (x, y - L), (x, y + L), (220, 250, 255), 3, cv2.LINE_AA)


def cam_em(cam, tr, dur, iw, ih):
    """interpola os pontos de câmera (t_rel, cx, cy, zoom)"""
    pts = [(t if t >= 0 else dur + t, cx, cy, z) for t, cx, cy, z in cam]
    if tr <= pts[0][0]:
        p = pts[0]
    elif tr >= pts[-1][0]:
        p = pts[-1]
    else:
        for a, b in zip(pts, pts[1:]):
            if a[0] <= tr <= b[0]:
                k = ease((tr - a[0]) / max(1e-6, b[0] - a[0]))
                p = (tr, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k, a[3] + (b[3] - a[3]) * k)
                break
    return p[1] * iw, p[2] * ih, p[3]


def quadro(sc, t, L):
    bg, fg = L
    tr = t - sc["t0"]
    dur = sc["t1"] - sc["t0"]
    ih, iw = bg.shape[:2]
    cx, cy, z = cam_em(sc["cam"], tr, dur, iw, ih)
    # punch-in na entrada da cena
    z *= 1 + 0.07 * (1 - ease_out(tr / 0.3))
    # deriva contínua (nunca parado)
    z *= 1 + 0.015 * tr / max(dur, 1)
    dx = dy = 0
    for ts in sc.get("shake", []):
        u = tr - ts
        if 0 <= u < 0.45:
            amp = 26 * (1 - u / 0.45)
            dx += amp * math.sin(u * 90)
            dy += amp * math.cos(u * 77)
    par = sc.get("par", 0.05)
    p = tr / max(dur, 1)
    fr = warp(bg, cx, cy, z * (1 - par * 0.4 * p), dx * 0.7, dy * 0.7)
    if fg[:, :, 3].max() > 0:
        f2 = warp(fg, cx, cy, z * (1 + par * p), dx, dy)
        a = f2[:, :, 3:4] / 255.0
        fr = (fr * (1 - a) + f2[:, :, :3] * a).astype(np.uint8)
    # tremulação de luz (TV etc.)
    if "tv" in sc.get("fx", []):
        k = 0.92 + 0.08 * math.sin(t * 31) * math.sin(t * 7.3)
        fr = np.clip(fr * k, 0, 255).astype(np.uint8)
    for tipo in ("poeira", "brilho"):
        if tipo in sc.get("fx", []):
            particulas(fr, t, tipo)
    if "rec" in sc.get("fx", []) and int(t * 2) % 2 == 0:
        cv2.circle(fr, (W - 120, 330), 18, (40, 40, 230), -1, cv2.LINE_AA)
        cv2.putText(fr, "REC", (W - 95, 343), cv2.FONT_HERSHEY_DUPLEX, 1.2, (255, 255, 255), 2, cv2.LINE_AA)
    # textos
    for (tt, linhas, y, cor, *opt) in sc.get("txt", []):
        u = tr - tt
        if u >= 0:
            esc = 0.55 + 0.45 * ease_out(u / 0.18) + 0.06 * math.sin(min(u, 0.5) * 12) * (1 - min(u / 0.5, 1))
            cola(fr, texto(linhas, cor, opt[0] if opt else 118), W // 2, y, esc)
    fr = (fr * vinheta()).astype(np.uint8)
    for tf in sc.get("flash", []):
        u = tr - tf
        if 0 <= u < 0.2:
            a = 0.85 * (1 - u / 0.2)
            fr = (fr * (1 - a) + 255 * a).astype(np.uint8)
    return fr


def transicao(a, b, k):
    """chicote: a sai pra esquerda, b entra da direita, com borrão de movimento"""
    off = int(W * ease(k))
    out = np.zeros_like(a)
    out[:, :W - off] = a[:, off:]
    out[:, W - off:] = b[:, :off]
    kx = int(4 + 90 * math.sin(math.pi * k))
    return cv2.blur(out, (kx, 1))


def main():
    cenas_py, voice, words, saida = sys.argv[1:5]
    trilha = sys.argv[5] if len(sys.argv) > 5 else None
    spec = importlib.util.spec_from_file_location("cenas", cenas_py)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    CENAS = mod.CENAS
    dur = CENAS[-1]["t1"]
    Ls = [camadas(c["img"]) for c in CENAS]
    tmp = saida + ".mudo.mp4"
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                           "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    TR = 0.18
    n = int(round(dur * FPS))
    for i in range(n):
        t = i / FPS
        k = next(j for j, c in enumerate(CENAS) if c["t0"] <= t < c["t1"] or j == len(CENAS) - 1)
        fr = quadro(CENAS[k], t, Ls[k])
        if k + 1 < len(CENAS) and CENAS[k]["t1"] - t < TR / 2 and CENAS[k + 1].get("entra", "chicote") == "chicote":
            nb = quadro(CENAS[k + 1], CENAS[k + 1]["t0"], Ls[k + 1])
            fr = transicao(fr, nb, 0.5 - (CENAS[k]["t1"] - t) / TR)
        elif k > 0 and t - CENAS[k]["t0"] < TR / 2 and CENAS[k].get("entra", "chicote") == "chicote":
            pa = quadro(CENAS[k - 1], CENAS[k]["t0"] - 0.001, Ls[k - 1])
            fr = transicao(pa, fr, 0.5 + (t - CENAS[k]["t0"]) / TR)
        ff.stdin.write(fr.tobytes())
    ff.stdin.close()
    ff.wait()
    # som: voz + efeitos + trilha
    sys.path.insert(0, f"{REPO}/engine")
    import sfx as SF
    SR = 44100
    tot = np.zeros(int((dur + 0.5) * SR), np.float32)
    evs = []
    for k, c in enumerate(CENAS):
        if k > 0 and c.get("entra", "chicote") == "chicote":
            evs.append((c["t0"] - 0.12, "whoosh", 0.35))
        for ts in c.get("shake", []):
            evs.append((c["t0"] + ts, "impact", 0.45))
        for tt, *_ in c.get("txt", []):
            evs.append((c["t0"] + tt, "pop", 0.35))
        for tt, nome, g in c.get("sfx", []):
            evs.append((c["t0"] + tt, nome, g))
    for tt, nome, g in evs:
        s = np.asarray(SF.make(nome), np.float32)
        if s.ndim > 1:
            s = s.mean(1)
        s = s / (np.abs(s).max() + 1e-9) * g
        i0 = max(0, int(tt * SR))
        j = min(len(tot), i0 + len(s))
        tot[i0:j] += s[: j - i0]
    import wave
    with wave.open(saida + ".sfx.wav", "wb") as wv:
        wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR)
        wv.writeframes((np.clip(tot, -1, 1) * 32767 * 0.5).astype(np.int16).tobytes())
    filt = (f"[1:a]atrim=0:{dur},afade=t=out:st={dur-0.4}:d=0.4,loudnorm=I=-15:TP=-1.5,aresample=48000,apad=whole_dur={dur}[v];"
            f"[v]asplit[v1][v2];[2:a]aresample=48000,volume=0.8[s];")
    ins = ["-i", voice, "-i", saida + ".sfx.wav"]
    if trilha:
        ins += ["-stream_loop", "-1", "-i", trilha]
        filt += (f"[3:a]aresample=48000,atrim=0:{dur},loudnorm=I=-27:TP=-3,afade=t=out:st={dur-1.2}:d=1.2[m];"
                 f"[m][v2]sidechaincompress=threshold=0.05:ratio=4:attack=25:release=450[md];"
                 f"[v1][md][s]amix=inputs=3:normalize=0:duration=first,alimiter=limit=0.9[o]")
    else:
        filt += "[v1][s]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.9[o]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp] + ins + ["-filter_complex", filt, "-map", "0:v",
                    "-map", "[o]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(dur), saida + ".som.mp4"],
                   check=True)
    # legenda karaokê
    ws = [w for w in json.load(open(words)) if w["s"] < dur - 0.05]
    json.dump(ws, open(saida + ".words.json", "w"))
    subprocess.run([sys.executable, f"{REPO}/colagem/legenda_karaoke.py", saida + ".words.json", saida + ".som.mp4",
                    saida], check=True)
    print("ok", saida)


if __name__ == "__main__":
    main()
