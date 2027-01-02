"""Funções auxiliares para escrever scenes.py: from scene_base import *"""
from bg24 import *
from bg33 import *        # cenários em camadas (parallax)
from bichos import *      # animais e carros novos
from comidas import *     # comidas novas
from bg48 import rua_de_cima, janela_de_fora, corredor_escola, casa_cortada, quintal, ponto_onibus, quarto_detalhado, biblioteca_antiga, terraco   # cenários detalhados

FEET = 1490
KIDS = ()


def A(kind, expr="neutral", cx=540, feet=FEET, s=1.5, **kw):
    foot = 418 if kind in KIDS else 445
    return dict(kind=kind, expr=expr, x=cx - 150 * s, y=feet - foot * s, s=s, **kw)


def L(kind, expr="closed", cx=540, cy=1400, s=1.4, rot=90, **kw):
    return dict(kind=kind, expr=expr, lying=True, cx=cx, cy=cy, s=s, rot=rot, **kw)


def P(svg, x, y, w, h, anim=None, **kw):
    return dict(svg=svg, x=x, y=y, w=w, h=h, anim=anim, **kw)


def paper_bg(c="#f3e3c8"):
    return f'<rect width="{W}" height="{H}" fill="{c}"/>'


def label(t, y=1000, fs=200, c="#f8f4ec"):
    return f'<text x="540" y="{y}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{fs}" fill="{c}" stroke="{OL}" stroke-width="14" paint-order="stroke">{t}</text>'


def qm(x, y, fs=300, c="#e02a2a"):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{fs}" fill="{c}" stroke="{OL}" stroke-width="12" paint-order="stroke">?</text>'


def heartP(x, y, s=1.0, t_in=0.2, color="#e5566b"):
    return P(f'<g transform="translate(100,100)">{heart(0, 0, s, color)}</g>', x, y, 200, 200, "float", enter="pop", t_in=t_in)


def twigP(cx, cy, broken=False, t_in=0.1, s=1.0):
    b = int(330 * s * 2)
    return P(f'<g transform="translate({b/2},{b/2})">{wish_twig(0, 0, s, broken, glow=broken)}</g>', cx - b / 2, cy - b / 2, b, b, "float", enter="pop", t_in=t_in)


def billP(x, y, rot, t_in, dist=900):
    return P(f'<g transform="translate(110,70)">{bill(0, 0, rot)}</g>', x, y, 220, 140, "fall", enter="pop", t_in=t_in, dist=dist)




def propP(svg, cx, cy, w, h, anim="float", enter="pop", t_in=0.1, **kw):
    return P(f'<g transform="translate({w/2},{h/2})">{svg}</g>', cx - w / 2, cy - h / 2, w, h, anim, enter=enter, t_in=t_in, **kw)


# ---------- animais/objetos vivos: B(lambda t: dog(0, 0, 1, t=t, run=1), 540, 1300) redesenha a cada quadro
def B(fn, x, y, w=520, h=420, **kw):
    """fn(t) devolve SVG centrado em (0,0); x, y = centro na tela. Ex.: B(lambda t: cat(0,0,1.2,t=t), 760, 1380)"""
    return dict(fn=fn, svg=f'<g transform="translate({w/2},{h/2})">{fn(0.0)}</g>', x=x - w / 2, y=y - h / 2, w=w, h=h, anim=kw.pop("anim", "still"), **kw)
