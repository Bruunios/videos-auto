"""Cenas de Interestelar — elenco e cenários originais."""
from bg17 import *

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


DARK = "#05060f"


def propP(svg, cx, cy, w, h, anim="float", enter="pop", t_in=0.1, **kw):
    return P(f'<g transform="translate({w/2},{h/2})">{svg}</g>', cx - w / 2, cy - h / 2, w, h, anim, enter=enter, t_in=t_in, **kw)


def shipP(cx, cy, s=1.0, rot=0, anim="drift", t_in=0.0, enter="pop"):
    return propP(ship(0, 0, s, rot), cx, cy, 560 * s, 400 * s, anim=anim, enter=enter, t_in=t_in)


SCENES = [
    dict(at="E se você saísse pra uma viagem", bg=corn_farm(), actors=[A("cooper", "smile", 330, s=1.4, pose="wave"), A("murph_kid", "smile", 760, s=1.5, flip=True)], cam="in"),
    dict(at="e quando voltasse", bg=starfield(), actors=[shipP(540, 900, 1.2)], cam="in", sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="sua filha fosse mais velha que você", bg=paper_bg(DARK), actors=[A("cooper_astro", "surprised", 300, s=1.35, no_gesture=True), A("murph_velha", "smile", 770, s=1.35, flip=True)], cam="punch", sfx=[("boom", 0.0, 0.45)]),
    dict(at="Esse é Interestelar", bg=starfield() + black_hole(540, 860, 0.9), fg=label("INTERESTELAR", 1400, 120, "#f8f4ec"), cam="in", glow=True, sfx=[("riser", 0.0, 0.35)]),
    dict(at="uma das histórias mais emocionantes", bg=starfield() + black_hole(540, 860, 1.0), cam="in", fx="sparkle"),
    dict(at="No futuro, a Terra está morrendo", bg=dust_storm(), cam="in", fx="dust", sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="Tempestades de poeira cobrem tudo", bg=dust_storm(), actors=[A("homem", "surprised", 540, s=1.5, pose="head_hold")], cam="punch", fx="dust", shake=True),
    dict(at="as plantações não crescem mais", bg=corn_farm(dust=True), cam="in", fx="dust"),
    dict(at="e a humanidade está ficando sem comida", bg=paper_bg("#d8b878"), actors=[A("mae_t", "sad", 330, s=1.4, pose="shrug"), A("menino", "sad", 740, s=1.4, flip=True)], cam="in", tint="sepia"),
    dict(at="Cooper é um ex-piloto", bg=corn_farm(), actors=[A("cooper", "determined", 540, s=1.7, pose="hips")], cam="in"),
    dict(at="Ele mora com o filho", bg=corn_farm(), actors=[A("tom_kid", "smile", 220, s=1.25), A("cooper", "smile", 540, s=1.4), A("murph_kid", "happy", 860, s=1.25, flip=True, pose="wave")], cam="in"),
    dict(at="E a Murph jura que tem um fantasma", bg=bookshelf_room(), actors=[A("murph_kid", "surprised", 820, s=1.3, pose="scared")], cam="in", sfx=[("heartbeat", 0.0, 0.4)]),
    dict(at="derrubando livros da estante", bg=bookshelf_room(falling=True), cam="punch", shake=True, sfx=[("impact", 0.0, 0.4), ("pop", 0.2, 0.4)]),
    dict(at="Até que um dia", bg=bookshelf_room(dust_lines=True), actors=[A("cooper", "surprised", 820, s=1.25, pose="think")], cam="in", fx="dust"),
    dict(at="Não é fantasma", bg=binary_card(), cam="punch", sfx=[("glitch", 0.0, 0.35)]),
    dict(at="Coordenadas", bg=binary_card(), cam="punch", flash=True, sfx=[("ding", 0.0, 0.4)]),
    dict(at="Cooper segue as coordenadas", bg=corn_farm(), actors=[propP(car_p(0, 0, 1.4, "#5a7a9a"), 540, 1440, 560, 300, anim="drift", enter="slide_l", t_in=0.0)], cam="in", sfx=[("whoosh", 0.0, 0.4)]),
    dict(at="e encontra uma base secreta", bg=nasa_base(), actors=[A("cooper", "surprised", 180, s=1.1, no_gesture=True)], cam="in", glow=True),
    dict(at="Lá, ele descobre o plano", bg=nasa_base(), actors=[A("professor", "neutral", 330, s=1.4, pose="point"), A("cooper", "neutral", 770, s=1.4, flip=True)], cam="in"),
    dict(at="perto de Saturno apareceu um buraco", bg=space_saturn(), cam="in", fx="sparkle", sfx=[("riser", 0.0, 0.35)]),
    dict(at="Uma passagem pra outra galáxia", bg=starfield() + wormhole(540, 880, 1.6), cam="in", glow=True),
    dict(at="E eles precisam de um piloto", bg=nasa_base(), actors=[A("cooper", "determined", 540, s=1.7, pose="fist_up")], cam="punch", sfx=[("impact", 0.0, 0.4)]),
    dict(at="A Murph implora pro pai não ir", bg=bookshelf_room(), actors=[A("cooper", "sad", 330, s=1.4), A("murph_kid", "cry", 760, s=1.4, flip=True, pose="head_hold")], cam="in"),
    dict(at="Mas ele promete", bg=paper_bg("#2a2238"), actors=[A("cooper", "sad", 540, 2050, 2.6, pose="open")], fg=say(540, 520, "eu vou voltar.", 560, 160, 58), fg_delay=0.3, cam="in"),
    dict(at="A nave atravessa a passagem", bg=starfield() + wormhole(540, 900, 1.4), actors=[shipP(540, 900, 0.8, anim="drift", enter="slide_l")], cam="in", glow=True, sfx=[("whoosh", 0.0, 0.5), ("riser", 0.2, 0.3)]),
    dict(at="E o primeiro planeta é coberto de água", bg=water_planet(), actors=[A("cooper_astro", "neutral", 360, 1400, 1.2), A("astronauta2", "neutral", 720, 1400, 1.2, flip=True)], cam="in"),
    dict(at="Só que ele fica perto de um buraco negro", bg=starfield() + black_hole(540, 860, 1.2), cam="in", glow=True),
    dict(at="cada hora equivale a sete anos", bg=paper_bg(DARK), fg=label("1 HORA", 820, 170, "#f8f4ec") + label("= 7 ANOS", 1060, 170, "#ffd88a"), cam="punch", flash=True, sfx=[("boom", 0.0, 0.45)]),
    dict(at="Eles pousam", bg=water_planet(), actors=[A("cooper_astro", "neutral", 540, 1400, 1.4)], cam="in"),
    dict(at="enfrentam ondas do tamanho de montanhas", bg=water_planet(wave=True), actors=[A("cooper_astro", "surprised", 540, 1440, 1.0, pose="scared")], cam="out", shake=True, sfx=[("riser", 0.0, 0.45)]),
    dict(at="e quando voltam pra nave", bg=ship_cockpit(), actors=[A("cooper_astro", "surprised", 540, 1560, 1.4, no_gesture=True)], cam="in"),
    dict(at="se passaram vinte e três anos", bg=counter_card("23", "ANOS", "#ff4a4a", "#05060f"), cam="punch", shake=True, sfx=[("boom", 0.0, 0.55)]),
    dict(at="Cooper assiste às mensagens", bg=message_screen(), actors=[A("homem", "smile", 540, 1000, 1.0, no_gesture=True)], cam="in"),
    dict(at="O filho cresceu", bg=message_screen(), actors=[A("homem", "smile", 540, 1000, 1.0, pose="wave")], cam="in"),
    dict(at="E a Murph", bg=message_screen(), actors=[A("murph", "angry", 540, 1000, 1.0, no_gesture=True)], cam="in"),
    dict(at="agora tem a mesma idade que ele", bg=paper_bg(DARK), actors=[A("cooper_astro", "cry", 330, s=1.4, no_gesture=True), A("murph", "sad", 760, s=1.4, flip=True, no_gesture=True)], cam="in", tint="blue"),
    dict(at="E acha que foi abandonada", bg=bookshelf_room(), actors=[A("murph", "cry", 540, s=1.7, pose="cross")], cam="punch", tint="blue"),
    dict(at="E as coisas pioram", bg=ship_cockpit(), actors=[A("astronauta2", "surprised", 540, 1560, 1.4, pose="head_hold")], cam="in", sfx=[("heartbeat", 0.0, 0.5)]),
    dict(at="era uma mentira", bg=paper_bg("#0a0608"), fg=stamp("MENTIRA", "#b8323a", 540, 900, 150), cam="punch", shake=True, sfx=[("impact", 0.0, 0.5)]),
    dict(at="Ninguém lá ia ser salvo", bg=dust_storm(), cam="out", tint="gray", fx="dust"),
    dict(at="Sem combustível pra voltar", bg=starfield() + black_hole(540, 860, 1.0), actors=[shipP(540, 1360, 0.7, anim="drift")], cam="in", glow=True),
    dict(at="Cooper toma uma decisão", bg=ship_cockpit(), actors=[A("cooper_astro", "determined", 540, 1560, 1.5, pose="fist_up")], cam="punch"),
    dict(at="Ele se solta da nave", bg=starfield() + black_hole(540, 760, 1.3), actors=[A("cooper_astro", "neutral", 540, 1250, 0.9, anim="float", no_gesture=True, pose="both_up")], cam="in", glow=True, sfx=[("swoosh_down", 0.0, 0.5)]),
    dict(at="e cai dentro do buraco negro", bg=paper_bg("#000000"), cam="punch", flash=True, sfx=[("boom", 0.0, 0.55)]),
    dict(at="E lá dentro", bg=tesseract(), actors=[A("cooper_astro", "surprised", 540, 1500, 1.2, anim="float", no_gesture=True)], cam="in", glow=True, sfx=[("riser", 0.0, 0.35)]),
    dict(at="Por trás da estante", bg=tesseract(), actors=[A("cooper_astro", "cry", 540, 1500, 1.3, pose="reach")], cam="in", glow=True),
    dict(at="O fantasma", bg=bookshelf_room(falling=True), actors=[A("murph_kid", "surprised", 820, s=1.3, no_gesture=True)], cam="in", sfx=[("pop", 0.0, 0.4)]),
    dict(at="era ele", bg=paper_bg(DARK), actors=[A("cooper_astro", "cry", 540, 2050, 2.6, no_gesture=True)], cam="punch", glow=True, fx="sparkle", sfx=[("impact", 0.0, 0.45)]),
    dict(at="Ele envia pra Murph os dados", bg=paper_bg("#1a1410"), actors=[propP(watch(0, 0, 1.6), 540, 880, 420, 720, t_in=0.0)], cam="in", fx="sparkle", sfx=[("tick", 0.0, 0.5), ("tick", 0.3, 0.5), ("tick", 0.6, 0.5)]),
    dict(at="E ela, já adulta", bg=bookshelf_room(), actors=[A("murph", "happy", 540, s=1.7, pose="both_up")], cam="punch", fx="sparkle", sfx=[("sparkle", 0.0, 0.4)]),
    dict(at="Cooper é resgatado", bg=station(), actors=[A("cooper", "smile", 540, s=1.6, pose="wave")], cam="in"),
    dict(at="E reencontra a filha", bg=hospital_room(), actors=[A("cooper", "cry", 330, s=1.4), L("murph_velha", "smile", 760, 1330, 1.2, rot=0)], cam="in", glow=True),
    dict(at="Ele continua jovem", bg=hospital_room(), actors=[A("cooper", "sad", 540, s=1.7, no_gesture=True)], cam="in"),
    dict(at="Ela, com quase cem anos", bg=hospital_room(), actors=[A("murph_velha", "smile", 540, s=1.7, no_gesture=True)], cam="in", tint="sepia"),
    dict(at="Ele cumpriu a promessa", bg=paper_bg("#2a2238"), actors=[A("cooper", "smile", 330, s=1.4), A("murph_velha", "happy", 760, s=1.4, flip=True)], cam="in", fx="sparkle"),
    dict(at="Ele voltou", bg=paper_bg("#2a2238"), actors=[A("cooper", "cry", 540, 2050, 2.6, no_gesture=True)], cam="punch", glow=True, fx="sparkle"),
    dict(at="E você", bg=starfield() + black_hole(540, 760, 0.8), fg=qm(540, 1300, 260), fg_delay=0.5, cam="in", beats=False),
]
