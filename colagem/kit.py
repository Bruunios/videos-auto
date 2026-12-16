"""Kit de colagem dos canais INEXPLICÁVEL, ARQUIVO e PSIQUE, sobre o motor do Edit Labs AI.

Um vídeo é uma lista de segmentos (cada um com o seu mundo de papel), escritos em `cenas.py` na pasta de trabalho.
Cada segmento sai num MP4 sem legenda; depois junta, põe efeitos, voz e a legenda karaokê (legenda_karaoke.py).
Exemplo completo: colagem/exemplos/arquivo_exercito_fantasma.py
"""
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

MOTOR = os.environ.get("EDITLABS_MOTOR", "/tmp/edit-labs-ai/plugins/edit-labs-ai/motor/colagem")
sys.path.insert(0, MOTOR)
import motor as M   # noqa: E402
import pecas as PC  # noqa: E402
import cena as C    # noqa: E402

AQUI = Path(__file__).resolve().parent
TRAB = Path(os.environ.get("TRAB", os.getcwd()))          # pasta de trabalho do vídeo
FOT = TRAB / "fotos" / "ok"
OUT = TRAB / "out"
OUT.mkdir(parents=True, exist_ok=True)
_cfg = json.load(open(AQUI.parent / "config.json"))
CANAL = os.environ.get("CANAL") or json.load(open(TRAB / "video.json"))["canal"]
TEMA = _cfg["canais"][CANAL]["tema"]
TEMA = {k: (tuple(v) if isinstance(v, list) else v) for k, v in TEMA.items()}
CANETA = TEMA["caneta"]               # cor da caneta, carimbos, círculos, setas
TINTA = PC.TINTA
ANO_COR = TEMA["ano"]                 # cor dos anos e letras grandes
PC.VERMELHO = CANETA                  # o que o motor lê na hora da chamada (círculo etc.)

WORDS = json.load(open(TRAB / "audio" / "words.json"))
DUR = round((WORDS[-1]["e"] + 1.6) * 4) / 4            # fim do vídeo: voz + respiro, múltiplo de 0,25 s
REG = (60, 270, 1020, 1250)          # região do assunto na tela (a legenda fica em ~1395)


# ------------------------------------------------------------------ tempo das palavras
def _norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9 ]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


TOK = [_norm(w["w"]) for w in WORDS]


def acha(frase, de=0):
    alvo = _norm(frase).split()
    for i in range(de, len(TOK) - len(alvo) + 1):
        if TOK[i:i + len(alvo)] == alvo:
            return i
    raise KeyError(f"frase não está na narração depois da palavra {de}: {frase!r}")


def t_de(frase, de=0, fim=False):
    i = acha(frase, de)
    j = i + len(_norm(frase).split()) - 1
    return WORDS[j]["e"] if fim else WORDS[i]["s"]


def foto(*nomes):
    for n in nomes:
        for ext in (".jpg", ".png"):
            p = FOT / (n + ext)
            if p.exists():
                return p
    raise FileNotFoundError(f"nenhuma destas fotos em fotos/ok: {nomes}")


def abre(*nomes):
    return Image.open(foto(*nomes))


# ------------------------------------------------------------------ peças
def fonte(nome, corpo, peso=None):
    f = PC.fonte(nome, corpo)
    if peso:
        try:
            f.set_variation_by_axes([peso])
        except Exception:
            pass
    return f


def documento(titulo, linhas, larg=860, semente=5, corpo=44):
    """folha datilografada (relatório, telegrama, ficha, citação)"""
    ft = fonte("ArchivoBlack-Regular.ttf", 54)
    fl = fonte("IBMPlexMono-Medium.ttf", corpo)
    alt = 150 + len(linhas) * int(corpo * 1.55) + 70
    im = PC.textura_papel(larg, alt, (236, 226, 200), semente)
    d = ImageDraw.Draw(im)
    d.text((48, 40), titulo, font=ft, fill=TINTA + (255,))
    d.line((48, 118, larg - 48, 118), fill=TINTA + (200,), width=4)
    y = 150
    for ln in linhas:
        d.text((48, y), ln, font=fl, fill=(52, 44, 36, 255))
        y += int(corpo * 1.55)
    out = PC.rasgar(im, amp=3, passo=16, semente=semente)
    out.info["texto_px"] = corpo
    out.info["texto_min"] = 40
    return out


def mapa_rio(nome_rio="Rio", larg=1700, alt=2100, semente=8):
    """mapa de papel com grade, um rio sinuoso e rosa dos ventos. Devolve (imagem, x_do_rio(y))."""
    im = PC.textura_papel(larg, alt, (228, 214, 180), semente)
    d = ImageDraw.Draw(im)
    for x in range(0, larg, 120):
        d.line((x, 0, x, alt), fill=(120, 100, 70, 60), width=2)
    for y in range(0, alt, 120):
        d.line((0, y, larg, y), fill=(120, 100, 70, 60), width=2)
    rng = np.random.default_rng(semente)
    ys = np.linspace(-40, alt + 40, 60)
    xs = larg * 0.47 + 150 * np.sin(ys / 330.0) + 60 * np.sin(ys / 97.0 + 1) + np.cumsum(rng.normal(0, 3, len(ys)))
    pts = list(zip(xs, ys))
    d.line(pts, fill=(78, 98, 104, 255), width=46, joint="curve")
    d.line(pts, fill=(118, 140, 140, 255), width=22, joint="curve")
    fi = fonte("PlayfairDisplay-Italic[wght].ttf", 70, 700)
    lbl = Image.new("RGBA", (620, 120), (0, 0, 0, 0))
    ImageDraw.Draw(lbl).text((10, 10), nome_rio, font=fi, fill=(60, 74, 80, 255))
    lbl = lbl.rotate(80, expand=True, resample=Image.BICUBIC)
    im.alpha_composite(lbl, (int(larg * 0.47 + 120), int(alt * 0.36)))
    fn = fonte("ArchivoBlack-Regular.ttf", 64)
    d.text((larg - 150, 50), "N", font=fn, fill=TINTA + (255,))
    d.line((larg - 125, 140, larg - 125, 260), fill=TINTA + (255,), width=8)
    d.polygon([(larg - 150, 160), (larg - 125, 115), (larg - 100, 160)], fill=TINTA + (255,))
    out = PC.rasgar(im, amp=5, passo=18, semente=semente)
    return out, (lambda y: float(np.interp(y, ys, xs)))


def visor(rotulo="RECON", rec=True):
    """visor de câmera/reconhecimento por cima da tela (camada de tela)"""
    im = Image.new("RGBA", (M.W, M.H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = (245, 238, 220, 235)
    x0, y0, x1, y1 = 110, 330, 970, 1190
    L = 90
    for (x, y, sx, sy) in ((x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)):
        d.line((x, y, x + sx * L, y), fill=c, width=8)
        d.line((x, y, x, y + sy * L), fill=c, width=8)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    for a, b in (((cx - 60, cy), (cx - 18, cy)), ((cx + 18, cy), (cx + 60, cy)), ((cx, cy - 60), (cx, cy - 18)),
                 ((cx, cy + 18), (cx, cy + 60))):
        d.line(a + b, fill=c, width=5)
    fm = fonte("IBMPlexMono-Medium.ttf", 38)
    d.text((x0 + 10, y0 - 60), rotulo, font=fm, fill=c)
    if rec:
        d.text((x1 - 200, y1 + 18), "REC ●", font=fm, fill=(200, 60, 50, 235))
    return im


def etq(linhas, sem=4, corpo=(48, 32)):
    if len(linhas) == 1:
        return PC.etiqueta(linhas, corpo=(corpo[0],), fontes=("ArchivoBlack-Regular.ttf",), semente=sem)
    return PC.etiqueta(linhas, corpo=corpo, semente=sem)


ET = dict(sombra=(4, 8, 0.2), boil="paper")


def cartao(nome_foto, larg, sem=21, **kw):
    """foto em cartão (borda branca, fitas). Fotos sempre em P&B/sépia no estilo do canal."""
    kw.setdefault("sepia", TEMA.get("sepia", True))
    im = abre(*([nome_foto] if isinstance(nome_foto, str) else nome_foto))
    if not kw["sepia"]:
        im = im.convert("L").convert("RGB")
    return PC.cartao(im, larg, semente=sem, **kw)


def recorte(nome_png, sem=12, **kw):
    kw.setdefault("sepia", TEMA.get("sepia", True))
    return PC.recorte(foto(nome_png), semente=sem, **kw)


# ------------------------------------------------------------------ segmento
class Seg:
    """um trecho do vídeo, do segundo t0 ao t1 da narração, num mundo de papel de tamanho 'mundo'.
    Tempos locais em quadros de desenho (24 por segundo; sempre pares). s.q("frase") = quando a frase começa."""

    def __init__(self, nome, t0, t1, mundo):
        self.nome, self.t0, self.t1, self.mundo = nome, t0, t1, mundo
        self.n = int(round((t1 - t0) * 24))
        self.c, self.trans, self.sfx_extra = [], [], []
        self.cam = None
        self._i0 = next((i for i, w in enumerate(WORDS) if w["s"] >= t0 - 0.3), 0)

    def q(self, frase, desloc=0.0, fim=False):
        t = t_de(frase, self._i0, fim) - self.t0 + desloc
        v = int(round(t * 24))
        return max(0, min(self.n - 2, v - v % 2))

    def add(self, *ls):
        for L in ls:
            if isinstance(L, list):
                self.c += L
            else:
                self.c.append(L)

    def som(self, cls, q, ganho=0.0):
        """efeito extra: 'ar', 'obturador', 'levanta', 'impacto', 'whoosh', 'subida', 'brilho', 'grave', 'toque',
        'papel', 'relogio' (sfx_col.EXTRA)"""
        self.sfx_extra.append((cls, q, ganho))

    # atalhos -------------------------------------------------------
    def cai(self, nome, img, q, x, y, rot=0, **kw):
        self.add(C.cai(nome, img, q, x, y, rot=rot, **kw))

    def etiqueta(self, nome, linhas, q, x, y, rot=0, sem=4, corpo=(56, 30), **kw):
        self.add(C.cai(nome, etq(linhas, sem, corpo), q, x, y, rot=rot, **ET, **kw))

    def carimbo(self, nome, txt, q, x, y, rot=-6, esc=0.6, raj=True, corpo=128):
        self.add(C.carimbo("c_" + nome, PC.carimbo(txt, corpo=corpo, semente=len(txt) + 3, cor=CANETA), q, x, y, rot,
                           esc=esc))
        if raj:
            self.add(C.rajada("RAJ_" + nome, x, y, q, raio=300 * esc / 0.6, cor=TEMA.get("rajada", (246, 238, 220))))
        self.som("impacto", q, -3)                     # soco grave por baixo do carimbo

    def traco(self, nome, pontos, q0, q1, esp=24, **kw):
        kw.setdefault("cor", CANETA)
        T = C.Traco(nome, pontos, q0, q1, espessura=esp, **kw)
        self.add(T.camada)
        return T

    def xis(self, nome, cx, cy, w, h, q, esp=32):
        a, b = (cx - w / 2, cy - h / 2), (cx + w / 2, cy + h / 2)
        self.traco(nome + "1", [a, b], q, q + 8, esp)
        self.traco(nome + "2", [(b[0], a[1]), (a[0], b[1])], q + 6, q + 14, esp)

    def circulo(self, nome, cx, cy, rx, ry, q, esp=16):
        self.add(C.circulo(nome, cx, cy, rx, ry, q, q + 10, espessura=esp))

    def letras(self, nome, txt, q, x, y, corpo=300, cor=None, italico=True):
        self.add(C.letras(nome, txt, q, x, y, corpo=corpo, cor=cor or ANO_COR, mundo=True, passo=2,
                          fonte_nome="PlayfairDisplay-Italic[wght].ttf" if italico else "ArchivoBlack-Regular.ttf"))
        self.som("whoosh", q, -7)

    def contador(self, nome, q, total, fmt, x, y, corpo=72, dur=16, ref=None):
        self.add(C.contador(nome, q, q + dur, 10 ** 6, total, fmt, x=x, y=y, corpo=corpo, mundo=True,
                            largura_ref=ref or fmt(total)))

    def ondas(self, nome, x, y, q0, q1, raio=480, n=3):
        self.add(C.ondas(nome, x, y, q0, q1, raio=raio, n=n, espessura=13, periodo=13, cor=CANETA))

    def tela(self, nome, img, q0, q1=None):
        """imagem fixa na tela (visor etc.) com entrada suave"""
        self.add(M.Camada(nome, img, q0, q1 or self.n, mundo=False, boil=None, chaves={
            "op": C.k((q0, 0.0, "lin"), (q0 + 4, 1.0, "segura"))}))

    def camera(self, planos):
        """planos: lista de (quadro, caixa_do_mundo|plano_pronto, curva). Caixa = (x0, y0, x1, y1)."""
        cam = C.Camera()
        for q, cx, cv in planos:
            cam.plano(q, Q(cx) if len(cx) == 4 else cx, cv)
        self.cam = cam.montar()


def Q(caixa, reg=REG, f=0.86):
    """plano de câmera que enquadra a caixa do mundo (f<1 aproxima um pouco)"""
    x0, y0, x1, y1 = caixa
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    hw, hh = (x1 - x0) / 2 * f, (y1 - y0) / 2 * f
    return C.quadro((mx - hw, my - hh, mx + hw, my + hh), regiao=reg)


def deriva(z, f=1.04):
    """o mesmo plano, um pouco mais perto (movimento lento entre os eventos)"""
    return (z[0] * f,) + tuple(z[1:])


def caixa(cx, cy, w, h=None):
    h = h or w * 1.05
    return (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)


# ------------------------------------------------------------------ fundo
def recorte_jornal(rng, w, h):
    im = PC.textura_papel(w, h, TEMA["recorte"], int(rng.integers(1000)))
    d = ImageDraw.Draw(im)
    y = 26
    linha = TEMA.get("recorte_linha", (95, 84, 70))
    if rng.random() < 0.6:
        d.rectangle((24, y, w - 24, y + 34), fill=linha + (150,)); y += 58
    ncol = 2 if w > 360 else 1
    cw = (w - 48 - (ncol - 1) * 20) / ncol
    for c in range(ncol):
        yy = y
        x0 = 24 + c * (cw + 20)
        while yy < h - 30:
            ln = cw * (0.6 if rng.random() < 0.12 else 1.0)
            d.line((x0, yy, x0 + ln, yy), fill=linha + (120,), width=5)
            yy += 15
    return PC.rasgar(im, amp=4, passo=14, semente=int(rng.integers(1000)))


def fundo(s):
    base = PC.papel_mundo(*s.mundo, tom=TEMA["papel"]).convert("RGBA")
    rng = np.random.default_rng(len(s.nome) * 31 + int(s.t0))
    W0, H0 = s.mundo
    for _ in range(int(W0 * H0 / 330000)):
        w, h = int(rng.integers(240, 520)), int(rng.integers(260, 620))
        im = recorte_jornal(rng, w, h).rotate(float(rng.uniform(-14, 14)), expand=True, resample=Image.BICUBIC)
        a = np.asarray(im).astype(np.float32); a[..., 3] *= TEMA.get("recorte_op", 0.5)
        base.alpha_composite(Image.fromarray(a.astype(np.uint8)),
                             (int(rng.integers(-100, W0 - 100)), int(rng.integers(-100, H0 - 100))))
        if rng.random() < 0.35:
            t = PC.fita(150, 46, float(rng.uniform(-30, 30)), int(rng.integers(100)))
            base.alpha_composite(t, (int(rng.integers(0, W0 - 200)), int(rng.integers(0, H0 - 80))))
    return base.convert("RGB")


def montar(seg):
    seg.add(C.vinheta(seg.n))
    assert seg.cam is not None, f"{seg.nome}: falta s.camera([...])"
    return seg


def rota(s, paradas, aproxima=1.07, soco=True):
    """câmera de área em área: paradas = [(quadro, caixa_do_mundo), ...] (a 1ª em 0). Entre as paradas o plano
    deriva (aproxima devagar); 8 quadros antes da próxima parada ele viaja rápido até ela (com 'whoosh') e, com
    soco=True, chega um pouco mais perto e assenta (punch-in) — deixa o vídeo mais dinâmico."""
    cam = C.Camera()
    for i, (q, cx) in enumerate(paradas):
        z = Q(cx)
        if soco and q == 0:                             # abre já em movimento (puxa de perto)
            cam.plano(0, deriva(z, 1.15), "out")
            cam.plano(8, z, "io")
        elif soco and q > 0:
            cam.plano(q, deriva(z, 1.08), "out")
            cam.plano(min(q + 6, s.n - 2), z, "io")
            s.som("whoosh", max(0, q - 6), -9)
        else:
            cam.plano(q, z, "lin")
        prox = paradas[i + 1][0] if i + 1 < len(paradas) else None
        if prox is None:
            cam.plano(s.n, deriva(z, aproxima + 0.02), "segura")
        else:
            cam.plano(max(q + 10, prox - 8), deriva(z, aproxima), "io")
    s.cam = cam.montar()


def abertura(s, foto_nome, linhas, cx, cy, selo=None, larg=980, sem=91):
    """GANCHO do 1º segundo: foto forte grande + frase em letras grandes JÁ no quadro 0, selo logo depois,
    e som de impacto. A câmera do segmento deve começar em gancho_cam(...). Devolve (largura, altura) da foto."""
    ft = cartao(foto_nome, larg, sem, fitas=((0.5, -5),))
    fw, fh = ft.size
    s.add(C.fixo("ABRE_FOTO", ft, cx, cy, rot=-2))
    y = cy - fh / 2 - 40
    for i, ln in enumerate(linhas):
        s.add(C.fixo(f"ABRE_T{i}", etq([ln], sem + i, corpo=(120, 30)), cx + (-30 if i % 2 else 30),
                     y + i * 175 - (len(linhas) - 1) * 175, rot=(-3, 2, -2)[i % 3], boil="paper",
                     sombra=(4, 8, 0.2)))
    if selo:
        s.carimbo("abre_selo", selo, 8, cx + fw * 0.18, cy + fh * 0.3, rot=-9, esc=0.8)
    s.som("grave", 0, -2)
    s.som("impacto", 0, -1)
    return fw, fh


def gancho_cam(cx, cy, fw, fh, linhas=2):
    """caixa da abertura: foto + frase (para usar como 1ª parada de rota)"""
    return (cx - 560, cy - fh / 2 - 80 - linhas * 175, cx + 560, cy + fh / 2 + 40)
