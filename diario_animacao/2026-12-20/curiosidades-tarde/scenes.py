from scene_base import *
from bg21 import _earth

NOITE = "#10142a"
ESC = "#14182a"
AM, VM, VD, AZ, RS = "#f2c94c", "#e5383b", "#5ad07a", "#6ad0ff", "#ff7ac8"


def atom(cx, cy, s=1.0, t_in=0.1):
    svg = (f'<g transform="scale({s})">'
           f'<ellipse cx="0" cy="0" rx="230" ry="80" fill="none" stroke="{AZ}" stroke-width="12"/>'
           f'<ellipse cx="0" cy="0" rx="230" ry="80" fill="none" stroke="{AZ}" stroke-width="12" transform="rotate(60)"/>'
           f'<ellipse cx="0" cy="0" rx="230" ry="80" fill="none" stroke="{AZ}" stroke-width="12" transform="rotate(-60)"/>'
           f'<circle cx="0" cy="0" r="46" fill="{VM}" stroke="{OL}" stroke-width="8"/>'
           f'<circle cx="230" cy="0" r="20" fill="{AM}" stroke="{OL}" stroke-width="5"/></g>')
    return propP(svg, cx, cy, 520 * s, 520 * s, "float", t_in=t_in)


def scale_icon(cx, cy, tilt=0, s=1.0, t_in=0.1, left="", right=""):
    svg = (f'<g transform="scale({s})"><rect x="-14" y="-160" width="28" height="300" fill="#8a8a96" stroke="{OL}" stroke-width="6"/>'
           f'<rect x="-120" y="130" width="240" height="40" rx="10" fill="#6a6a76" stroke="{OL}" stroke-width="6"/>'
           f'<g transform="rotate({tilt})"><rect x="-260" y="-176" width="520" height="22" rx="8" fill="#b8b8c4" stroke="{OL}" stroke-width="6"/>'
           f'<path d="M-330,-80 Q-240,-20 -150,-80 Z" fill="#d8d8e0" stroke="{OL}" stroke-width="6"/>'
           f'<path d="M150,-80 Q240,-20 330,-80 Z" fill="#d8d8e0" stroke="{OL}" stroke-width="6"/>'
           f'<path d="M-240,-160 L-320,-80 M-240,-160 L-160,-80 M240,-160 L160,-80 M240,-160 L320,-80" stroke="{OL}" stroke-width="4"/>'
           f'{left}{right}</g></g>')
    return propP(svg, cx, cy, 760 * s, 420 * s, "float", t_in=t_in)


def pin(cx, cy, s=1.0, t_in=0.1):
    svg = (f'<g transform="scale({s})"><path d="M0,120 C-40,40 -90,0 -90,-50 A90,90 0 1,1 90,-50 C90,0 40,40 0,120 Z" fill="{VM}" stroke="{OL}" stroke-width="8"/>'
           f'<circle cx="0" cy="-50" r="34" fill="#f8f4ec" stroke="{OL}" stroke-width="6"/></g>')
    return propP(svg, cx, cy, 220 * s, 280 * s, "fall", t_in=t_in, dist=600)


def fireworks():
    out = ""
    for x, y, c in ((230, 420, AM), (820, 360, RS), (540, 250, AZ)):
        for i in range(12):
            a = i * 30
            out += f'<line x1="{x}" y1="{y}" x2="{x+90}" y2="{y}" stroke="{c}" stroke-width="10" stroke-linecap="round" transform="rotate({a} {x} {y})"/>'
        out += f'<circle cx="{x}" cy="{y}" r="16" fill="#fff"/>'
    return out


def arrows_up_down():
    return (f'<path d="M330,1100 V720 L260,800 M330,720 L400,800" fill="none" stroke="{VD}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M750,720 V1100 L680,1020 M750,1100 L820,1020" fill="none" stroke="{VM}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>')


def popstamp(text, c, cx, cy, fs=120, rot=-8, t_in=0.5):
    w = max(360, len(text) * fs * 0.95 + 160)
    return propP(stamp(text, c, 0, fs * 0.35, fs, rot), cx, cy, w, fs * 1.6, "float", t_in=t_in)


PULO = [A("rafa", "happy", 220, s=1.15, pose="both_up"), A("bia", "happy", 420, s=1.15, pose="fist_up"),
        A("jorge", "surprised", 640, s=1.15, pose="both_up"), A("duda", "happy", 860, s=1.15, flip=True, pose="both_up")]

SCENES = [
    # GANCHO
    dict(at="Oito bilhões de pessoas", bg=world_dots(70), actors=[A("rafa", "surprised", 540, s=1.5, pose="both_up")],
         fg=label("8 BILHÕES", 330, 150, AM) + label("PULANDO JUNTOS", 470, 100), fg_delay=0, fg_enter=False,
         cam="punch", flash=True, shake=True, sfx=[("boom", 0.0, 0.5)]),
    dict(at="pulam no mesmo segundo", bg=city("day"), actors=PULO, fg=label("E SE TODO MUNDO", 400, 80, AM) + label("PULASSE JUNTO?", 500, 80),
         fg_delay=0.0, cam="up", shake=True, sfx=[("whoosh", 0.0, 0.4), ("impact", 0.6, 0.45)]),
    dict(at="E a Terra responde", bg=space(), fg=earth_char(540, 900, 300, "surprised"), fg_delay=0.1, cam="punch", glow=True,
         sfx=[("riser", 0.0, 0.4), ("boing", 0.5, 0.35)]),
    dict(at="Daqui a onze dias", bg=paper_bg(NOITE), actors=[A("rafa", "smile", 540, 2050, 2.6, pose="point_up")],
         fg=bignum("11", 520, 320, AM) + label("DIAS", 640, 110), fg_delay=0.2, cam="in", sfx=[("tick", 0.2, 0.4), ("pop", 0.6, 0.35)]),
    dict(at="no Réveillon", bg=night_beach(), fg=fireworks() + label("RÉVEILLON", 760, 150, AM), fg_delay=0.1, cam="out", fx="sparkle",
         sfx=[("sparkle", 0.1, 0.4), ("pop", 0.4, 0.35)]),
    dict(at="muita gente vai pular sete ondas", bg=night_beach(), actors=[A("bia", "happy", 380, s=1.5, pose="both_up"),
         A("kenji", "happy", 760, s=1.3, flip=True, pose="wave")], fg=bignum("7", 640, 300, AZ) + label("ONDAS", 760, 100),
         fg_delay=0.5, cam="in", fx="sparkle", sfx=[("whoosh", 0.0, 0.4), ("pop", 0.5, 0.35)]),
    dict(at="Agora imagina", bg=paper_bg("#1e1a34"), actors=[A("rafa", "neutral", 540, 2050, 2.6, pose="think")],
         fg=qm(860, 560, 220, AM), fg_delay=0.3, cam="in", sfx=[("ding", 0.3, 0.3)]),
    dict(at="e se o mundo inteiro pulasse junto", bg=world_dots(90), fg=label("O MUNDO INTEIRO", 300, 100, AM) + stamp("JUNTO", VM, 540, 1420, 150, -8),
         fg_delay=0.4, cam="out", shake=True, sfx=[("riser", 0.0, 0.4), ("impact", 0.4, 0.45)]),
    dict(at="Primeiro, onde", bg=space(), fg=qm(540, 900, 520, AM) + label("ONDE?", 1300, 150), fg_delay=0.1, cam="punch",
         sfx=[("boing", 0.1, 0.35)]),
    dict(at="Espalhados pelo planeta", bg=world_dots(140, False), fg=label("ESPALHADOS", 330, 130, AZ), fg_delay=0.2, cam="out",
         sfx=[("pop", 0.0, 0.3), ("pop", 0.3, 0.3), ("pop", 0.6, 0.3)]),
    dict(at="um pulo cancela o outro", bg=paper_bg(ESC), fg=arrows_up_down() + stamp("CANCELA", AM, 540, 1350, 140, -6), fg_delay=0.5,
         cam="in", sfx=[("whoosh", 0.0, 0.4), ("impact", 0.5, 0.4)]),
    dict(at="e não acontece nada", bg=city("day"), actors=[A("rafa", "neutral", 540, 2050, 2.6, pose="shrug")],
         fg=stamp("NADA", VM, 540, 500, 170, -10), fg_delay=0.5, cam="punch", sfx=[("boing", 0.0, 0.35), ("impact", 0.5, 0.4)]),
    dict(at="Então vamos juntar todo mundo", bg=city("day"), actors=[A("bia", "happy", 260, s=1.2, pose="walk"),
         A("jorge", "smile", 540, s=1.2, pose="walk"), A("duda", "happy", 820, s=1.2, flip=True, pose="walk")],
         fg=label("JUNTA TODO MUNDO", 420, 80, AM), fg_delay=0.3, cam="in", sfx=[("whoosh", 0.0, 0.4), ("pop", 0.3, 0.35)]),
    dict(at="num lugar só", bg=world_dots(0, False), actors=[pin(540, 760, 1.4, 0.1)], fg=label("1 LUGAR SÓ", 1350, 130, AM),
         fg_delay=0.4, cam="punch", sfx=[("swoosh_down", 0.0, 0.4), ("impact", 0.2, 0.45)]),
    dict(at="Ombro com ombro", bg=paper_bg("#2a2440") + crowd_row(1650, 1.1, 7, 3), actors=[A("rafa", "surprised", 380, s=1.4, pose="scared"),
         A("lia", "smile", 640, s=1.4, flip=True, pose="cross")], fg=label("OMBRO COM OMBRO", 420, 84, AM), fg_delay=0.2, cam="in",
         sfx=[("pop", 0.2, 0.35)]),
    dict(at="a humanidade inteira cabe", bg=paper_bg("#2a2440") + crowd_row(900, 0.8, 8, 5) + crowd_row(1300, 1.0, 7, 6) + crowd_row(1750, 1.2, 6, 7),
         fg=stamp("CABE", VD, 540, 520, 160, -8), fg_delay=0.6, cam="out", sfx=[("whoosh", 0.0, 0.35), ("impact", 0.6, 0.4)]),
    dict(at="numa área do tamanho", bg=paper_bg("#2a2440"), actors=[A("jorge", "surprised", 540, 2050, 2.6, pose="open")],
         fg=label("DO TAMANHO DE...", 420, 90, AM), fg_delay=0.2, cam="punch", sfx=[("riser", 0.0, 0.35), ("pop", 0.2, 0.35)]),
    dict(at="de uma cidade grande", bg=buildings(1500, False, 0.6, 7) + crowd_row(1720, 0.7, 9, 2),
         fg=label("1 CIDADE GRANDE", 440, 96, AM), fg_delay=0.2, cam="up", sfx=[("impact", 0.2, 0.4)]),
    dict(at="Juntos, a gente pesa", bg=paper_bg(ESC), actors=[scale_icon(540, 900, 0, 1.2, 0.1)], fg=label("QUANTO PESA?", 420, 120, AM),
         fg_delay=0.3, cam="in", sfx=[("click", 0.1, 0.4), ("ding", 0.3, 0.3)]),
    dict(at="mais de trezentos bilhões de quilos", bg=counter_card("300 BI", "QUILOS", AM, "#141a2a"), actors=[popstamp("PESADO!", VD, 540, 1350, 120, 6, 0.5)],
         fg=stamp("MAIS DE", VM, 540, 520, 120, -8),
         fg_delay=0.2, cam="punch", shake=True, sfx=[("impact", 0.0, 0.45), ("impact", 0.2, 0.4), ("impact", 0.9, 0.4)]),
    dict(at="Contagem regressiva", bg=countdown(["3", "2", "1"], AM), actors=[A("rafa", "determined", 860, s=1.0, flip=True, pose="fist_up")],
         cam="in", sfx=[("tick", 0.0, 0.4), ("tick", 0.4, 0.4)]),
    dict(at="três, dois", bg=paper_bg("#0a0a0e"), fg=bignum("3", 760, 520, AM) + bignum("2", 1260, 380, RS), fg_delay=0.0, cam="punch",
         sfx=[("tick", 0.0, 0.45), ("tick", 0.45, 0.45)]),
    dict(at="um... Pula", bg=city("day"), actors=PULO, fg=label("PULA!", 520, 260, AM), fg_delay=0.25, cam="up", flash=True, shake=True,
         sfx=[("boom", 0.25, 0.5), ("whoosh", 0.0, 0.4)]),
    dict(at="E aí vem a surpresa", bg=paper_bg("#1e1a34"), actors=[A("rafa", "surprised", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("SURPRESA", AM, 540, 520, 140, -8), fg_delay=0.5, cam="punch", sfx=[("riser", 0.0, 0.4), ("impact", 0.5, 0.45)]),
    dict(at="A Terra se mexe, sim", bg=space(), actors=[popstamp("SE MEXE!", AM, 540, 420, 130, -8, 0.25), popstamp("SIM", VD, 800, 1380, 120, 8, 0.6)],
         fg=earth_char(540, 900, 320, "surprised"), fg_delay=0.0, cam="shake", shake=True,
         sfx=[("boing", 0.2, 0.4), ("impact", 0.4, 0.4), ("pop", 1.0, 0.4)]),
    dict(at="Mas menos que a largura", bg=paper_bg(ESC), actors=[A("rafa", "neutral", 540, 2050, 2.6, pose="point")],
         fg=label("MENOS QUE", 420, 140, AZ), fg_delay=0.2, cam="in", sfx=[("pop", 0.2, 0.35)]),
    dict(at="de um átomo de hidrogênio", bg=paper_bg("#0e1222"), actors=[atom(540, 860, 1.4, 0.1)],
         fg=label("1 ÁTOMO", 1340, 140, AM) + label("de hidrogênio", 1460, 70), fg_delay=0.3, cam="punch", glow=True,
         sfx=[("sparkle", 0.1, 0.4), ("ding", 0.4, 0.3)]),
    dict(at="É que o planeta é trilhões de vezes", bg=space(), fg=_earth(540, 900, 380) + f'<circle cx="980" cy="420" r="8" fill="{VM}"/>'
         + label("TRILHÕES DE VEZES", 1450, 100, AM), fg_delay=0.3, cam="out",
         actors=[popstamp("NÓS", VM, 900, 520, 90, 8, 0.4), popstamp("TERRA", AZ, 360, 1250, 100, -6, 0.68)],
         sfx=[("riser", 0.0, 0.4), ("pop", 0.3, 0.35), ("pop", 0.9, 0.35), ("impact", 1.5, 0.35)]),
    dict(at="mais pesado que todos nós", bg=paper_bg(ESC), actors=[scale_icon(540, 900, -14, 1.2, 0.05,
         right=_earth(240, -170, 110), left=f'<circle cx="-240" cy="-100" r="18" fill="{VM}" stroke="{OL}" stroke-width="4"/>')],
         fg=label("MAIS PESADO", 420, 130, AM), fg_delay=0.4, cam="punch", sfx=[("swoosh_down", 0.0, 0.4), ("impact", 0.4, 0.45)]),
    # RE-GANCHO
    dict(at="Mas o pior ainda vem", bg=paper_bg("#1a0a10"), actors=[A("rafa", "scared", 540, 2050, 2.6, no_gesture=True)],
         fg=stamp("O PIOR", VM, 540, 500, 160, -8) + label("AINDA VEM", 680, 110), fg_delay=0.3, cam="punch", tint="red",
         sfx=[("heartbeat", 0.0, 0.45), ("impact", 0.3, 0.5)]),
    dict(at="Na volta, oito bilhões de pés", bg=city("day"), actors=[A("jorge", "scared", 260, s=1.2, pose="scared"),
         A("rafa", "surprised", 540, s=1.2, pose="scared"), A("bia", "scared", 820, s=1.2, flip=True, pose="scared")],
         fg=label("8 BILHÕES DE PÉS", 420, 84, AM), fg_delay=0.2, cam="down", sfx=[("swoosh_down", 0.0, 0.45)]),
    dict(at="batem no chão ao mesmo tempo", bg=city("day"), fg=stamp("BUM!", VM, 540, 800, 260, -10), fg_delay=0.1, cam="shake",
         actors=[popstamp("8 BILHÕES", AM, 540, 440, 110, 6, 0.38), popstamp("TUM!", AZ, 820, 1200, 130, 10, 0.68)],
         flash=True, shake=True, fx="dust", sfx=[("boom", 0.1, 0.55), ("impact", 0.8, 0.4), ("boom", 1.4, 0.4)]),
    dict(at="Um estrondo ensurdecedor", bg=paper_bg("#1e1a34"), actors=[A("rafa", "scared", 540, 2050, 2.6, pose="head_hold")],
         fg=sound_waves(220, 700) + sound_waves(860, 700), fg_delay=0.1, cam="shake", shake=True,
         sfx=[("boom", 0.0, 0.45), ("glitch", 0.5, 0.3)]),
    dict(at="e o chão treme ali perto", bg=buildings(1500, False, 0.6, 9), fg=stamp("TREME", AM, 540, 560, 160, 8), fg_delay=0.3,
         cam="shake", shake=True, fx="dust", sfx=[("impact", 0.3, 0.45), ("boom", 0.8, 0.3)]),
    dict(at="Mas nenhum prédio cai", bg=buildings(1500, False, 0.6, 9), actors=[A("lia", "smile", 540, s=1.4, pose="hips")],
         fg=stamp("NENHUM PRÉDIO CAI", VD, 540, 480, 90, -6), fg_delay=0.3, cam="in", sfx=[("ding", 0.3, 0.35)]),
    dict(at="e não tem tsunami", bg=sky("#5aa8e0", "#bfe0f2") + sea(1100), fg=stamp("SEM TSUNAMI", VD, 540, 700, 120, 6), fg_delay=0.3, cam="out",
         sfx=[("whoosh", 0.0, 0.35), ("impact", 0.3, 0.4)]),
    dict(at="E depois", bg=paper_bg("#1e1a34"), actors=[A("rafa", "neutral", 540, 2050, 2.6, pose="think")],
         fg=qm(860, 540, 240, AM), fg_delay=0.2, cam="punch", sfx=[("boing", 0.2, 0.35)]),
    dict(at="Oito bilhões de pessoas precisam", bg=paper_bg("#1e1a34") + crowd_row(1700, 1.1, 7, 4), actors=[A("bia", "scared", 540, s=1.5, pose="head_hold")],
         fg=label("8 BILHÕES", 420, 130, AM), fg_delay=0.1, cam="in", sfx=[("pop", 0.1, 0.35)]),
    dict(at="voltar pra casa", bg=crossing_chaos(), fg=label("VOLTAR PRA CASA", 430, 84, AM),
         fg_delay=0.3, cam="out", shake=True, sfx=[("whoosh", 0.0, 0.35), ("pop", 0.3, 0.35), ("boing", 1.0, 0.3)]),
    dict(at="do mesmo lugar", bg=world_dots(0, False), actors=[pin(540, 760, 1.4, 0.05)], fg=stamp("TODO MUNDO", VM, 540, 1350, 110, -6)
         + label("DAQUI", 380, 110, AM), fg_delay=0.3, cam="punch", sfx=[("impact", 0.3, 0.45)]),
    dict(at="Imagina a fila", bg=bus_inside(), actors=[A("jorge", "angry", 330, s=1.3, pose="cross"), A("rafa", "sad", 740, s=1.3, flip=True, pose="head_hold")],
         fg=label("A FILA...", 330, 140, AM) + icon_angry(830, 560, 1.0), fg_delay=0.3, cam="in", sfx=[("boing", 0.3, 0.35)]),
    # PERGUNTA (2 opções)
    dict(at="Você pularia no meio da multidão", bg=paper_bg("#2a2440") + crowd_row(1700, 1.1, 7, 8), actors=[A("rafa", "happy", 540, s=1.5, pose="both_up")],
         fg=label("PULAR NO MEIO", 330, 110, AM), fg_delay=0.2, cam="in", sfx=[("pop", 0.2, 0.35)]),
    dict(at="ou assistiria de longe", bg=sky("#5aa8e0", "#bfe0f2") + buildings(1500, False, 0.6, 3), actors=[A("lia", "smile", 540, 2050, 2.6, pose="think")],
         fg=label("OU ASSISTIR?", 330, 120, AZ), fg_delay=0.2, cam="punch", sfx=[("pop", 0.2, 0.35), ("ding", 0.7, 0.3)]),
    # LOOP
    dict(at="Agora imagina se, à meia-noite", bg=night_beach(), actors=PULO, fg=fireworks() + label("MEIA-NOITE", 760, 140, AM),
         fg_delay=0.2, cam="up", fx="sparkle", sfx=[("sparkle", 0.0, 0.4), ("riser", 0.4, 0.4)]),
]
