"""Capa 1080x1920 no estilo do canal (papel, foto em cartão, título grande, logo) e carimbo da capa no começo do vídeo.

    python3 capa.py FOTO "LINHA 1|LINHA 2|LINHA 3" [SELO]      → out/capa.jpg   (FOTO = nome em fotos/ok)
    python3 capa.py --carimba out/video.mp4 out/capa.jpg out/final.mp4
"""
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import kit as K


def _texto(d, xy, txt, f, cor, contorno=12):
    d.text(xy, txt, font=f, fill=cor + (255,), anchor="mm", stroke_width=contorno, stroke_fill=(16, 12, 10, 255))


def fazer(foto_nome, linhas, selo=None, saida=None):
    W, H = 1080, 1920
    s = K.Seg("capa", 0, 1, (W, H))
    base = K.fundo(s).convert("RGBA")
    # escurece as bordas para o texto saltar
    gx, gy = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H))
    v = np.clip((np.sqrt(gx ** 2 + (gy * 0.9) ** 2) - 0.45) * 0.9, 0, 0.75)
    base.alpha_composite(Image.fromarray((np.dstack([np.zeros((H, W, 3)), v * 255])).astype(np.uint8)))
    # foto
    p = K.foto(foto_nome)
    if p.suffix == ".png":
        im = K.PC.recorte(p, larg=940, semente=3, sepia=K.TEMA.get("sepia", True))
    else:
        im = K.cartao(foto_nome, 900, sem=5, fitas=((0.25, -10), (0.75, 9)))
    im = im.rotate(-3, expand=True, resample=Image.BICUBIC)
    if im.height > 900:
        im = im.resize((round(im.width * 900 / im.height), 900), Image.LANCZOS)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 150), (0, 0), im.split()[3])
    sh = sh.filter(ImageFilter.GaussianBlur(16))
    x, y = (W - im.width) // 2, 300 + max(0, (820 - im.height) // 2)
    base.alpha_composite(sh, (x + 10, y + 24))
    base.alpha_composite(im, (x, y))
    # logo
    lg = Image.open(K.AQUI / "marcas" / f"{K.CANAL}.png").resize((190, 190), Image.LANCZOS)
    base.alpha_composite(lg, (W // 2 - 95, 70))
    # título
    d = ImageDraw.Draw(base)
    ys = 1240
    for i, ln in enumerate(linhas):
        ln = ln.upper()
        corpo = 132
        while True:
            f = K.fonte("ArchivoBlack-Regular.ttf", corpo)
            if f.getlength(ln) <= 980 or corpo <= 70:
                break
            corpo -= 4
        cor = tuple(K.TEMA["destaque"]) if i == len(linhas) - 1 else (250, 246, 236)
        _texto(d, (W // 2, ys), ln, f, cor)
        ys += int(corpo * 1.12)
    if selo:
        c = K.PC.carimbo(selo, corpo=110, semente=9, cor=K.CANETA).rotate(8, expand=True, resample=Image.BICUBIC)
        c = c.resize((int(c.width * 0.75), int(c.height * 0.75)), Image.LANCZOS)
        base.alpha_composite(c, (W - c.width - 40, y + im.height - c.height // 2 - 40))
    out = saida or str(K.OUT / "capa.jpg")
    base.convert("RGB").save(out, quality=92)
    print("capa:", out)
    return out


def carimba(video, capa, saida):
    """a capa ocupa os 2 primeiros quadros (as redes usam o 1º quadro como miniatura)"""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", capa, "-filter_complex",
                    "[1:v]scale=1080:1920,setsar=1[c];[0:v][c]overlay=enable='lt(n\\,2)'[v]", "-map", "[v]",
                    "-map", "0:a?", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p",
                    "-c:a", "copy", "-movflags", "+faststart", saida], check=True)


if __name__ == "__main__":
    if sys.argv[1] == "--carimba":
        carimba(*sys.argv[2:5])
    else:
        fazer(sys.argv[1], sys.argv[2].split("|"), sys.argv[3] if len(sys.argv) > 3 else None)
