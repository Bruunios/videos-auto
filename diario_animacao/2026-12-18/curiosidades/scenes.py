from scene_base import *

DARK = "#1a1630"
NOITE = "#141826"
AM, VM, VD = "#f2c94c", "#e5383b", "#5ad07a"


def ceu_lua(lua=True):
    return sky("#0b1030", "#2a3a6a") + stars(80, 1400, 12) + (moon_lit(540, 620, 200) if lua else "") + buildings(1450, night=True, lit=0.5, seed=3) + \
        f'<rect y="1450" width="{W}" height="{H-1450}" fill="#1a1a26"/>'


def mar_sol():
    return sky("#8ad0f0", "#e0f2fa") + sun_char(540, 560, 200, "smile") + sea(1200)


def calor():
    return sky("#f2884a", "#f8c878") + sun(800, 380, 150, "#ffe27a") + f'<rect y="1450" width="{W}" height="{H-1450}" fill="#d8a860"/>'


def txt(s, fs=120, c="#f2c94c"):
    return f'<text x="0" y="{fs*0.35:.0f}" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="{fs}" fill="{c}" stroke="{OL}" stroke-width="12" paint-order="stroke">{s}</text>'


SCENES = [
    # GANCHO
    dict(at="E se a Lua sumisse", bg=night_beach(True), actors=[A("bia", "surprised", 540, s=1.35, pose="scared")],
         fg=label("E SE A LUA", 640, 130) + label("SUMISSE?", 790, 140, AM), fg_delay=0, fg_enter=False,
         cam="punch", flash=True, sfx=[("boom", 0.0, 0.5)]),
    dict(at="do céu hoje à noite", bg=night_beach(False), actors=[A("bia", "surprised", 540, 2050, 2.6, no_gesture=True)],
         fg=qm(820, 460, 260, AM), fg_delay=0.3, cam="punch", sfx=[("glitch", 0.0, 0.4), ("boing", 0.3, 0.3)]),
    dict(at="A primeira coisa que você notaria", bg=ceu_lua(False), actors=[A("bia", "neutral", 540, s=1.6, pose="think")],
         fg=label("1ª COISA:", 520, 130, AM), fg_delay=0.4, cam="in", sfx=[("pop", 0.4, 0.35)]),
    dict(at="é o escuro", bg=night_beach(False, True), actors=[A("bia", "scared" if False else "surprised", 540, s=1.5, pose="scared")],
         fg=label("ESCURO", 520, 170, "#9aa6c8"), fg_delay=0.1, cam="punch", tint="night", sfx=[("swoosh_down", 0.1, 0.45)]),
    dict(at="Sem a Lua, as noites", bg=ceu_lua(False), fg=moon_dark(540, 620, 200) + stamp("SEM LUA", VM, 540, 1000, 130, -8),
         fg_delay=0.3, cam="in", sfx=[("impact", 0.3, 0.45)]),
    dict(at="ficam muito mais pretas", bg=dark_room(), actors=[A("bia", "surprised", 540, 2050, 2.6, no_gesture=True)],
         cam="punch", tint="night", sfx=[("heartbeat", 0.2, 0.4)]),
    dict(at="Ótimo pra ver estrelas", bg=starfield(), actors=[A("theo", "happy", 540, s=1.6, pose="both_up")],
         fg=icon_star(220, 520, 1.4) + icon_star(860, 640, 1.1), fg_delay=0.3, cam="in", fx="sparkle", sfx=[("sparkle", 0.3, 0.4)]),
    dict(at="Péssimo pra quem volta pra casa a pé", bg=night_street(), actors=[A("seu_ze", "surprised", 540, s=1.55, pose="scared")],
         fg=flashlight_beam(400, 1100, -40, 600) + stamp("PÉSSIMO", VM, 540, 460, 130, -8), fg_delay=0.9, cam="in", tint="night",
         sfx=[("impact", 0.9, 0.45)]),
    dict(at="No mar, a mudança seria enorme", bg=island_sea(night=True), actors=[propP(fish(0, 0, 1.6), 300, 1250, 300, 200, t_in=0.3), propP(txt("ENORME", 130, "#e5383b"), 600, 900, 800, 200, t_in=0.62)], fg=label("NO MAR", 520, 160, AM), fg_delay=0.1, cam="out",
         sfx=[("whoosh", 0.1, 0.35)]),
    dict(at="As marés ficariam", bg=tide_card(1.0), actors=[A("dra_ana", "neutral", 300, s=1.3, pose="point")],
         fg=label("MARÉ HOJE", 420, 110, "#1e3a64"), fg_delay=0.2, cam="in", sfx=[("pop", 0.2, 0.35)]),
    dict(at="com menos da metade do tamanho de hoje", bg=tide_card(0.45, 1.0),
         fg=label("MENOS DA", 420, 120, VM) + label("METADE", 560, 140, VM), fg_delay=0.6, cam="punch", shake=True,
         sfx=[("swoosh_down", 0.3, 0.4), ("impact", 0.6, 0.45)]),
    dict(at="Ainda sobraria a maré do Sol", bg=mar_sol(), fg=label("MARÉ DO SOL", 960, 120, AM), fg_delay=0.4, cam="in",
         fx="sparkle", sfx=[("ding", 0.4, 0.35)]),
    dict(at="mas fraquinha", bg=tide_card(0.3, 1.0), fg=stamp("FRAQUINHA", VM, 540, 500, 120, -8), fg_delay=0.1, cam="punch",
         sfx=[("boing", 0.1, 0.35)]),
    dict(at="Praias, mangues", bg=island_sea(), fg=label("PRAIAS", 420, 140, AM) + label("MANGUES", 580, 140, VD), fg_delay=0.0,
         cam="in", sfx=[("pop", 0.0, 0.35), ("pop", 0.5, 0.35)]),
    dict(at="e os bichos que vivem", bg=island_sea(), fg=shrimp(380, 1300, 1.8) + fish(760, 1250, 1.4, "#e5566b", True), fg_delay=0.1,
         cam="punch", sfx=[("pop", 0.1, 0.35)]),
    dict(at="entre a maré alta e a baixa", bg=ocean_section(),
         fg=fish(320, 900, 1.3) + fish(760, 1100, 1.0, "#e5566b", True) + shrimp(540, 1300, 1.2), fg_delay=0.2, cam="in",
         fx="bubbles", sfx=[("pop", 0.2, 0.3), ("pop", 0.8, 0.3)]),
    dict(at="iam sofrer muito", bg=ocean_section(), fg=fish(540, 900, 2.0, "#8a9aa8") + broken_heart(540, 560, 1.4),
         fg_delay=0.2, cam="punch", tint="gray", sfx=[("glitch", 0.2, 0.4)]),
    dict(at="Filhotes de tartaruga", bg=night_beach(True, sea_y=950, shore=1250), fg=turtle(320, 1400, 1.1, -20) + turtle(700, 1450, 1.3, 10),
         fg_delay=0.1, cam="in", sfx=[("pop", 0.1, 0.35), ("pop", 0.5, 0.35)]),
    dict(at="usam a luz da Lua", bg=night_beach(True, sea_y=950, shore=1250), fg=turtle(540, 1420, 1.6, -5) + label("LUZ DA LUA", 780, 110, AM),
         fg_delay=0.2, cam="up", glow=True, fx="sparkle", sfx=[("sparkle", 0.2, 0.4)]),
    dict(at="pra achar o caminho até o mar", bg=night_beach(True, sea_y=950, shore=1250), actors=[propP(txt("ATÉ O MAR", 110), 540, 760, 800, 200, t_in=0.45), propP(icon_star(0, 0, 1.2), 860, 560, 200, 200, t_in=0.75)],
         fg=turtle(300, 1440, 1.0, -30) + turtle(560, 1400, 1.0, -10) + turtle(820, 1460, 1.0, 5) +
         f'<path d="M540,1300 L540,1120" stroke="{AM}" stroke-width="22" stroke-linecap="round"/><path d="M490,1160 L540,1090 L590,1160" fill="none" stroke="{AM}" stroke-width="22" stroke-linecap="round"/>',
         fg_delay=0.3, cam="in", sfx=[("whoosh", 0.3, 0.3)]),
    dict(at="Sem ela, muitos se perderiam", bg=night_beach(False, True, sea_y=950, shore=1250), actors=[propP(txt("PERDIDOS", 120, "#e5383b"), 540, 420, 800, 200, t_in=0.55)],
         fg=turtle(360, 1420, 1.3, 160) + turtle(740, 1450, 1.2, -120) + qm(540, 800, 260, AM), fg_delay=0.4, cam="punch",
         tint="night", sfx=[("boing", 0.4, 0.35)]),
    dict(at="Mariposas também se orientam pela Lua", bg=ceu_lua(True), fg=moth(300, 900, 1.3) + moth(760, 1000, 1.0) + moth(560, 1180, 0.8),
         fg_delay=0.2, cam="in", fx="sparkle", sfx=[("sparkle", 0.2, 0.3)]),
    dict(at="E os predadores que caçam à noite", bg=jungle(night=True), actors=[propP(txt("CAÇADORES", 110), 540, 560, 800, 200, t_in=0.3), propP(moon_lit(0, 0, 90), 860, 820, 260, 260, t_in=0.62)], fg=fox(540, 1450, 2.0), fg_delay=0.1, cam="in",
         sfx=[("click", 0.3, 0.4)]),
    dict(at="Ficariam perdidos no escuro", bg=jungle(night=True), fg=fox(540, 1450, 2.2, sad=True) + qm(820, 700, 220, AM),
         fg_delay=0.2, cam="punch", tint="night", sfx=[("boing", 0.2, 0.35)]),
    dict(at="Mas o pior vem devagar", bg=paper_bg(NOITE), fg=hourglass(540, 900, 1.6, 0.6) + label("O PIOR", 520, 140, VM),
         fg_delay=0.2, cam="in", sfx=[("tick", 0.2, 0.4), ("tick", 0.6, 0.4), ("tick", 1.0, 0.4)]),
    dict(at="A Lua segura a inclinação da Terra", bg=earth_tilt(23.5), actors=[propP(txt("A LUA SEGURA", 110), 540, 380, 900, 200, t_in=0.15), propP(txt("INCLINAÇÃO", 110, "#5ad07a"), 540, 1300, 900, 200, t_in=0.5), propP(icon_star(0, 0, 1.0), 200, 1150, 200, 200, t_in=0.8)], cam="in", sfx=[("whoosh", 0.4, 0.3)]),
    dict(at="de vinte e três graus e meio", bg=earth_tilt(23.5), fg=label("23,5°", 1520, 170, AM), fg_delay=0.1, cam="punch",
         sfx=[("ding", 0.1, 0.4)]),
    dict(at="bem firme", bg=earth_tilt(23.5), fg=stamp("FIRME", VD, 540, 460, 150, -8), fg_delay=0.1, cam="punch",
         sfx=[("impact", 0.1, 0.45)]),
    dict(at="Sem ela, ao longo de milhões de anos", bg=paper_bg(NOITE), fg=hourglass(540, 950, 1.6, 0.2) + label("MILHÕES", 460, 150, AM) + label("DE ANOS", 600, 110),
         fg_delay=0.3, cam="in", sfx=[("tick", 0.3, 0.4), ("tick", 0.8, 0.4), ("tick", 1.3, 0.4)]),
    dict(at="a Terra começaria a balançar", bg=earth_tilt(40, True, False), fg=stamp("BALANÇA!", VM, 540, 1450, 120, -8),
         fg_delay=0.5, cam="punch", shake=True, sfx=[("boing", 0.2, 0.4), ("impact", 0.5, 0.45)]),
    dict(at="Os cientistas acham que", bg=library(), actors=[A("cientista", "neutral", 540, s=1.6, pose="think")],
         fg=label("HIPÓTESE", 440, 130, AM), fg_delay=0.3, cam="in", sfx=[("pop", 0.3, 0.35)]),
    dict(at="as estações poderiam ficar extremas", bg=season_split(), actors=[A("bia", "surprised", 540, s=1.6, pose="shrug")],
         fg=label("EXTREMAS", 420, 150, VM), fg_delay=0.6, cam="in", sfx=[("impact", 0.6, 0.45)]),
    dict(at="verões muito mais quentes", bg=calor(), actors=[A("bia", "angry", 380, s=1.55, pose="head_hold")],
         fg=thermometer(760, 1080, 0.95, "", 1.0) + label("CALORÃO", 420, 140, VM), fg_delay=0.2, cam="in", tint="red", fx="embers",
         sfx=[("riser", 0.2, 0.35)]),
    dict(at="e invernos brutais", bg=city("day", snow=True), actors=[A("bia", "sad", 380, s=1.55, anim="shiver")],
         fg=thermometer(760, 1080, 0.08, "", 1.0) + label("FRIO BRUTAL", 420, 120, "#8fd0f0"), fg_delay=0.1, cam="punch", fx="snow", tint="blue",
         sfx=[("whoosh", 0.1, 0.4)]),
    dict(at="Ou seja, a Lua parece", bg=ceu_lua(True), actors=[A("bia", "smile", 540, s=1.6, pose="point_up")], cam="in",
         fx="sparkle", sfx=[("sparkle", 0.3, 0.35)]),
    dict(at="só um enfeite no céu", bg=ceu_lua(True), fg=stamp("ENFEITE?", AM, 540, 1000, 130, -8), fg_delay=0.2, cam="punch",
         sfx=[("boing", 0.2, 0.35)]),
    dict(at="Mas ela segura", bg=ceu_lua(True), actors=[A("bia", "surprised", 540, 2050, 2.6, no_gesture=True)], cam="punch",
         sfx=[("riser", 0.0, 0.35)]),
    dict(at="o nosso planeta no lugar", bg=space(120, 9) + earth_char(540, 860, 260, "happy") + moon_lit(860, 1300, 110),
         fg=label("SEGURA A TERRA", 400, 110, AM), fg_delay=0.3, cam="in", glow=True, sfx=[("ding", 0.8, 0.4)]),
    dict(at="Você sentiria falta dela", bg=night_beach(True), actors=[A("bia", "smile", 540, 2050, 2.6, pose="point")],
         fg=label("E VOCÊ?", 520, 160, AM), fg_delay=0.0, cam="punch", beats=False, sfx=[("impact", 0.0, 0.4)]),
]
