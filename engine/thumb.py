"""Gera a capa (thumb) 1080x1920 de um vídeo.
Uso em Python (dentro da pasta de trabalho):
    from thumb import make_thumb
    make_thumb("out/capa.jpg", bg_svg, ["PRESO 4 ANOS", "NUMA ILHA"],
               actors=[("cooper", "surprised", "scared")], accent="#f2c94c")
- bg_svg: string SVG de um cenário (ex.: bg17.starfield() ou paper_bg("#120e14") do scenes.py)
- title: 1 a 3 linhas CURTAS em MAIÚSCULAS (máx ~14 caracteres por linha)
- actors: até 2 tuplas (kind, expr, pose) desenhadas grandes
- accent: cor da palavra/linha de destaque (a última linha)
"""
import hashlib, os, subprocess
from chars import character, OL

W, H = 1080, 1920


def _svg(bg_svg, title, actors, accent, badge):
    g = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">', bg_svg,
         f'<rect width="{W}" height="{H}" fill="#000" opacity="0.18"/>']
    n = len(actors)
    for i, (kind, expr, pose) in enumerate(actors):
        s = 2.3 if n == 1 else 1.75
        cx = 540 if n == 1 else (300 if i == 0 else 780)
        x, y = cx - 150 * s, 1880 - 445 * s
        g.append(f'<g transform="translate({x},{y}) scale({s})">{character(kind, expr, 0, 0, 1.0, pose=pose, flip=(n == 2 and i == 1))}</g>')
    # faixa escura atrás do título
    g.append(f'<rect x="0" y="120" width="{W}" height="{120 + 170 * len(title)}" fill="#0a0810" opacity="0.55"/>')
    for k, line in enumerate(title):
        fs = 150 if len(line) <= 10 else (124 if len(line) <= 13 else 104)
        col = accent if k == len(title) - 1 else "#f8f4ec"
        y = 300 + k * 170
        g.append(f'<text x="540" y="{y}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{fs}" '
                 f'fill="{col}" stroke="{OL}" stroke-width="18" paint-order="stroke" letter-spacing="2">{line}</text>')
    if badge:
        bw = max(330, int(len(badge) * 36 + 70)); bx = 1040 - bw  # badge longo ("QUAL É O ANIME?") cresce para a esquerda
        g.append(f'<g transform="rotate(-8 860 820)"><rect x="{bx}" y="770" width="{bw}" height="100" rx="20" fill="#e5383b" stroke="{OL}" stroke-width="8"/>'
                 f'<text x="{bx + bw / 2:.0f}" y="842" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="58" fill="#fff">{badge}</text></g>')
    g.append("</svg>")
    return "".join(g)


def make_thumb(out, bg_svg, title, actors=(), accent="#f2c94c", badge=None):
    svg = _svg(bg_svg, [t.upper() for t in title], list(actors)[:2], accent, badge)
    tmp = "/tmp/_thumb.svg"
    open(tmp, "w").write(svg)
    png = "/tmp/_thumb.png"
    subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), tmp, "-o", png], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", png, "-q:v", "2", out], check=True)
    return out


def stamp_first_frame(video, capa, out):
    """Coloca a capa como 1º frame do vídeo (sugere ao YouTube usá-la como capa)."""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", capa, "-filter_complex",
                    "[1:v]scale=1080:1920[c];[0:v][c]overlay=0:0:enable='lt(n\\,2)'", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "23", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", out], check=True)
    return out
