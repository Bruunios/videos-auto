"""Legenda karaokê por cima do vídeo pronto, a 28 qps (o mesmo estilo dos vídeos animados: Poppins Bold, branco,
a palavra falada em amarelo, entrada com pop). Vem depois das cenas, então o tempo é exato por quadro.
    python3 legenda_karaoke.py words.json entrada.mp4 saida.mp4 [cor_destaque R,G,B]"""
import json
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONTE = str(__import__("pathlib").Path(__file__).resolve().parent.parent / "engine" / "fonts" / "Poppins-Bold.ttf")
W, H, FPS = 1080, 1920, 28
Y = 1395                      # centro da legenda (acima da interface do Reels/TikTok/Shorts)
ANTECIPA = 0.06               # a palavra acende um pouco antes do som (o olho precisa desse adianto)
F = ImageFont.truetype(FONTE, 84)
DESTAQUE = (255, 214, 64)


def grupos(words, total):
    segs, cur = [], []
    for w in words:
        cur.append(w)
        txt = " ".join(x["w"] for x in cur)
        if w["w"][-1] in ".,:?!" or len(cur) >= 3 or len(txt) > 16:
            segs.append(cur); cur = []
    if cur:
        segs.append(cur)
    out = []
    for k, sg in enumerate(segs):
        fim = segs[k + 1][0]["s"] if k + 1 < len(segs) else total
        out.append({"words": sg, "s": sg[0]["s"] - ANTECIPA, "e": min(fim, sg[-1]["e"] + 0.5) - ANTECIPA})
    return out


_cache = {}


def img(k, sg, ativa):
    if (k, ativa) in _cache:
        return _cache[(k, ativa)]
    toks = [w["w"] for w in sg["words"]]
    esp = F.getlength(" ")
    lw = [F.getlength(t) for t in toks]
    im = Image.new("RGBA", (int(sum(lw) + esp * (len(toks) - 1)) + 60, 150), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = 30
    for j, t in enumerate(toks):
        d.text((x, 20), t, font=F, fill=DESTAQUE if j == ativa else (255, 255, 255), stroke_width=9,
               stroke_fill=(29, 23, 32))
        x += lw[j] + esp
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 110), (0, 0), im.split()[3])
    out = Image.new("RGBA", (im.width, im.height + 8), (0, 0, 0, 0))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), (0, 8)); out.alpha_composite(im)
    if out.width > 1020:
        out = out.resize((1020, int(out.height * 1020 / out.width)), Image.LANCZOS)
    _cache[(k, ativa)] = out
    return out


def aplicar(words_json, ent, sai, destaque=None, t0=0.0):
    global DESTAQUE
    if destaque:
        DESTAQUE = tuple(destaque)
    words = json.load(open(words_json))
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", ent],
                               capture_output=True, text=True).stdout)
    segs = grupos(words, t0 + dur)
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", ent, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-i", ent, "-map", "0:v", "-map", "1:a?", "-c:a", "copy",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p",
                            "-movflags", "+faststart", sai], stdin=subprocess.PIPE)
    n = 0
    while True:
        buf = dec.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            break
        t = t0 + n / FPS
        fr = Image.frombuffer("RGB", (W, H), buf, "raw", "RGB", 0, 1)
        for k, sg in enumerate(segs):
            if sg["s"] <= t < sg["e"]:
                ativa = max([j for j, w in enumerate(sg["words"]) if t >= w["s"] - ANTECIPA] or [0])
                ci = img(k, sg, ativa)
                p = min(1.0, (t - sg["s"]) / 0.08)
                if p < 1:
                    f = 0.85 + 0.15 * (1 - (1 - p) ** 2)
                    ci = ci.resize((max(1, int(ci.width * f)), max(1, int(ci.height * f))))
                fr = fr.copy()
                fr.paste(ci, (int(W / 2 - ci.width / 2), int(Y - ci.height / 2)), ci)
                break
        enc.stdin.write(fr.tobytes())
        n += 1
    enc.stdin.close(); enc.wait()
    print("legenda ok", n, "quadros")


if __name__ == "__main__":
    aplicar(sys.argv[1], sys.argv[2], sys.argv[3],
            [int(v) for v in sys.argv[4].split(",")] if len(sys.argv) > 4 else None)
